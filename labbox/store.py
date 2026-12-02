"""Content-addressed experiment tracking with a SQLite index and file manifests."""
from __future__ import annotations

import csv
from contextlib import closing
from datetime import datetime, timezone
import io
import json
from pathlib import Path
import platform
import sqlite3
import sys
import zipfile

from . import __version__
from .common import ROOT, LabboxError, digest, file_digest, read_json, safe_child, write_json, write_text


def source_fingerprint() -> str:
    return digest({path.name: file_digest(path) for path in sorted((ROOT / "labbox").glob("*.py"))})


def _connect(workspace: Path) -> sqlite3.Connection:
    workspace.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(workspace / "experiments.sqlite3", timeout=10)
    connection.execute("CREATE TABLE IF NOT EXISTS runs (run_id TEXT PRIMARY KEY, pod_id TEXT NOT NULL, "
                       "created_at TEXT NOT NULL, result_path TEXT NOT NULL)")
    return connection


def _check_manifest(directory: Path) -> list[str]:
    failures = []
    manifest = read_json(directory / "manifest.json")
    expected = {"result.json", "dataset.json", "predictions.csv", "report.md"}
    listed = [entry.get("path") for entry in manifest.get("files", [])]
    if set(listed) != expected or len(listed) != len(expected):
        failures.append(f"Manifest must list exactly the four expected artifacts: {directory.name}")
    if manifest.get("run_id") != directory.name:
        failures.append(f"Manifest run identity mismatch: {directory.name}")
    for entry in manifest.get("files", []):
        path = safe_child(directory, entry["path"])
        if not path.is_file() or file_digest(path) != entry["sha256"]:
            failures.append(f"Artifact failed SHA-256 check: {directory.name}/{entry['path']}")
    if not manifest.get("files"):
        failures.append(f"Empty manifest: {directory.name}")
    return failures


def record_run(result: dict, runtime_ms: float, workspace: Path) -> dict:
    if result.get("data_kind") != "synthetic":
        raise LabboxError("The reference run store accepts synthetic experiments only")
    fingerprint = source_fingerprint()
    identity = {"result": result, "source_sha256": fingerprint, "version": __version__}
    run_id = digest(identity)[:20]
    directory = workspace / "runs" / run_id
    if (directory / "manifest.json").exists():
        failures = _check_manifest(directory)
        if failures:
            raise LabboxError("; ".join(failures))
        record = read_json(directory / "result.json")
    else:
        directory.mkdir(parents=True, exist_ok=True)
        record = dict(result)
        record.update({
            "schema_version": 1, "run_id": run_id, "created_at": datetime.now(timezone.utc).isoformat(),
            "runtime_ms": round(runtime_ms, 6), "version": __version__, "source_sha256": fingerprint,
            "result_sha256": digest(result),
            "environment": {"python": platform.python_version(), "implementation": platform.python_implementation(),
                            "platform": sys.platform},
        })
        write_json(directory / "result.json", record)
        write_json(directory / "dataset.json", result.get("dataset"))
        predictions = io.StringIO(newline="")
        writer = csv.writer(predictions, lineterminator="\n")
        writer.writerow(["model", "row", "prediction_json"])
        for model in result["models"]:
            for index, prediction in enumerate(model.get("predictions", [])):
                writer.writerow([model["id"], index, json.dumps(prediction, ensure_ascii=False, allow_nan=False)])
        write_text(directory / "predictions.csv", predictions.getvalue())
        lines = [f"# {result['title']}", "", "**Synthetic demonstration — no student study results.**", "",
                 f"Run: `{run_id}` · Seed: {result['seed']} · Dataset SHA-256: `{result['dataset_digest']}`", "",
                 result["question"], "", "## Results", "", "| Model | Metric | Value |", "| --- | --- | ---: |"]
        for model in result["models"]:
            for metric, value in model["metrics"].items():
                lines.append(f"| {model['label']} | {metric} | {value} |")
        lines += ["", "## Interpretation limits", ""] + ["- " + value for value in result["limitations"]]
        lines += ["", "Local elapsed time is a single environment-specific observation, not an API/provider benchmark.",
                  "", "By Dom the Developer.", ""]
        write_text(directory / "report.md", "\n".join(lines))
        paths = ["result.json", "dataset.json", "predictions.csv", "report.md"]
        write_json(directory / "manifest.json", {"schema_version": 1, "run_id": run_id,
                   "files": [{"path": name, "sha256": file_digest(directory / name)} for name in paths]})
    with closing(_connect(workspace)) as connection:
        with connection:
            connection.execute("INSERT OR IGNORE INTO runs VALUES (?, ?, ?, ?)",
                               (run_id, record["pod_id"], record["created_at"], f"runs/{run_id}/result.json"))
    return record


def read_runs(workspace: Path) -> list[dict]:
    if not (workspace / "experiments.sqlite3").exists():
        return []
    with closing(_connect(workspace)) as connection:
        rows = connection.execute("SELECT result_path FROM runs ORDER BY created_at DESC, run_id").fetchall()
    return [read_json(safe_child(workspace, row[0])) for row in rows]


def validate_workspace(workspace: Path) -> dict:
    errors, checked = [], 0
    try:
        runs = read_runs(workspace)
    except (OSError, ValueError, sqlite3.Error) as exc:
        return {"valid": False, "runs_checked": 0, "errors": [str(exc)], "checks": []}
    ids = {run.get("run_id") for run in runs}
    directories = list((workspace / "runs").glob("*/manifest.json")) if (workspace / "runs").exists() else []
    if not runs:
        errors.append("No experiment runs found. Run `python -m labbox demo` first.")
    for run in runs:
        try:
            directory = safe_child(workspace, f"runs/{run['run_id']}")
            errors.extend(_check_manifest(directory))
            if run.get("data_kind") != "synthetic":
                errors.append("Non-synthetic record found in public reference store")
            metadata = {"schema_version", "run_id", "created_at", "runtime_ms", "version",
                        "source_sha256", "result_sha256", "environment"}
            payload = {key: value for key, value in run.items() if key not in metadata}
            if digest(payload) != run.get("result_sha256"):
                errors.append(f"Result content fingerprint mismatch: {run['run_id']}")
            identity = {"result": payload, "source_sha256": run["source_sha256"], "version": run["version"]}
            if digest(identity)[:20] != run["run_id"]:
                errors.append(f"Run identity mismatch: {run['run_id']}")
            if read_json(directory / "dataset.json") != run.get("dataset"):
                errors.append(f"Exported fixture mismatch: {run['run_id']}")
            for model in run["models"]:
                for value in model["metrics"].values():
                    if value is not None and (not isinstance(value, (int, float)) or isinstance(value, bool)):
                        errors.append(f"Non-numeric metric in {run['run_id']}")
            digest(run)  # Strict JSON rejects NaN and Infinity.
            checked += 1
        except (OSError, KeyError, ValueError) as exc:
            errors.append(str(exc))
    for path in directories:
        if path.parent.name not in ids:
            errors.append(f"Unindexed run: {path.parent.name}")
    return {"valid": not errors, "runs_checked": checked, "errors": errors,
            "checks": ["SHA-256 artifact integrity", "SQLite index coverage", "synthetic data labels", "finite JSON metrics"]}


def public_summary(workspace: Path) -> dict:
    from .experiments import PODS
    runs = []
    for run in read_runs(workspace):
        if run.get("data_kind") != "synthetic":
            raise LabboxError("Only synthetic reference runs can be exported publicly")
        summary = {key: value for key, value in run.items() if key not in {"dataset", "models"}}
        summary["models"] = [{key: value for key, value in model.items() if key != "predictions"}
                             for model in run["models"]]
        runs.append(summary)
    study_path = workspace / "study-report.json"
    study = read_json(study_path) if study_path.exists() else {}
    if study and study.get("data_kind") != "synthetic":
        raise LabboxError("A human study report cannot be exported to the public showcase")
    # Use the public example plan. A private expense ledger is never read by export.
    from .budget import budget_report
    budget = budget_report(ROOT / "config/budget.json")
    return {
        "schema_version": 1,
        "project": {"name": "NU AI Foundry", "version": __version__, "byline": "Dom the Developer",
                    "repository": "https://github.com/DomTheDeveloper/lab-in-a-box"},
        "generated_at": datetime.now(timezone.utc).isoformat(), "data_kind": "synthetic",
        "pods": PODS, "runs": runs, "study": study, "budget": budget,
        "validation": validate_workspace(workspace),
    }


def export_public(workspace: Path, output: Path) -> dict:
    protected = {"experiments.sqlite3", "study-report.json", "synthetic-engagement.csv", "evaluation-memo.md"}
    if output.suffix.lower() != ".json" or output.resolve() in {(workspace / name).resolve() for name in protected}:
        raise LabboxError("Choose a .json export path that does not overwrite workspace inputs")
    if output.resolve().is_relative_to((workspace / "runs").resolve()):
        raise LabboxError("Export destination cannot overwrite a recorded experiment")
    summary = public_summary(workspace)
    if not summary["validation"]["valid"]:
        raise LabboxError("Refusing export: run validation failed")
    write_json(output, summary)
    return summary


def pack_workspace(workspace: Path, output: Path) -> dict:
    workspace = workspace.resolve()
    if output.suffix.lower() != ".zip":
        raise LabboxError("Reproducibility archives require a .zip destination")
    if output.resolve().is_relative_to((workspace / "runs").resolve()):
        raise LabboxError("Archive destination cannot overwrite a recorded experiment")
    validation = validate_workspace(workspace)
    if not validation["valid"]:
        raise LabboxError("Refusing archive: " + "; ".join(validation["errors"]))
    # Explicit allowlist: no private files, approval records, SQLite or arbitrary paths.
    files = []
    for run in read_runs(workspace):
        directory = safe_child(workspace, f"runs/{run['run_id']}")
        manifest = read_json(directory / "manifest.json")
        files.append(directory / "manifest.json")
        files.extend(safe_child(directory, item["path"]) for item in manifest["files"])
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("README.txt", "NU AI Foundry synthetic reproducibility package.\n"
                          "All examples are synthetic. Verify per-run SHA-256 manifests.\n"
                          "Source: https://github.com/DomTheDeveloper/lab-in-a-box\n")
        for path in sorted(files):
            archive.write(path, path.relative_to(workspace).as_posix())
    return {"path": str(output), "files": len(files) + 1, "sha256": file_digest(output), "data_kind": "synthetic"}
