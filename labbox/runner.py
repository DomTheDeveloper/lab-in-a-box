"""Orchestrate the reproducible local reference suite."""
from __future__ import annotations

from pathlib import Path
import time

from .common import LabboxError, read_json, write_json, write_text
from .store import export_public, record_run, validate_workspace
from .study import analyze_study, generate_example


def run_one(pod_id: str, seed: int, workspace: Path) -> dict:
    from .experiments import run_pod
    started = time.perf_counter()
    result = run_pod(pod_id, seed)
    return record_run(result, (time.perf_counter() - started) * 1000, workspace)


def run_demo(workspace: Path, seed: int = 42) -> dict:
    from .experiments import PODS
    existing = workspace / "study-report.json"
    if existing.exists() and read_json(existing).get("data_kind") != "synthetic":
        raise LabboxError("Demo cannot overwrite a non-synthetic study report; choose a new workspace")
    records = [run_one(pod["id"], seed, workspace) for pod in PODS]
    source = workspace / "synthetic-engagement.csv"
    generate_example(source, seed)
    study = analyze_study(source, seed)
    write_json(workspace / "study-report.json", study)
    summary = export_public(workspace, workspace / "data.json")
    memo = ["# Synthetic evaluation memo", "", "By Dom the Developer", "",
            "## What was evaluated", "",
            "The six local reference pods and the engagement-analysis pipeline ran on generated or hand-authored "
            "synthetic data. This demonstrates software execution and artifact generation. "
            "It does not establish student learning, engagement benefits, LLM capability, or grant completion.", "",
            "## Software evidence", "", f"- {len(records)} reference pods executed for seed {seed}.",
            f"- {summary['validation']['runs_checked']} stored runs passed integrity checks.",
            "- External API calls and paid compute charges: zero in this reference execution.",
            f"- Synthetic study: {study['baseline_n']} baseline, {study['followup_n']} follow-up, "
            f"{study['paired_n']} matched observations across {study['pod_count']} pods.", "",
            "## Interpretation", "",
            "Inspect each run's report, full predictions, exported fixture and SHA-256 manifest in `runs/`. "
            "Timing is a single local observation. Deterministic results and dataset hashes reproduce; "
            "timestamps, platform metadata and measured elapsed time are expected to differ.", "",
            "## Next operational steps", "",
            "Complete institutional determination and funding-period confirmation, appoint mentors and "
            "student workers, freeze the protocol, then recruit under the approved process. "
            "Use the separate final-report template to report actual study outcomes.", ""]
    write_text(workspace / "evaluation-memo.md", "\n".join(memo))
    return {"ok": True, "runs": len(records), "workspace": str(workspace),
            "run_ids": [record["run_id"] for record in records], "validation": validate_workspace(workspace),
            "data_kind": "synthetic", "data_url": "/data.json"}
