"""Command line entry point. Run `python -m labbox --help`."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import platform
import sqlite3
import sys

from . import __version__
from .budget import budget_report
from .common import ROOT, LabboxError, write_json
from .evaluation import evaluate_predictions
from .runner import run_demo, run_one
from .ratings import analyze_ratings
from .scaffold import create_pod
from .store import export_public, pack_workspace, validate_workspace
from .study import analyze_study


def seed_value(text: str) -> int:
    try:
        value = int(text)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("Seed must be an integer") from exc
    if not 0 <= value <= 2**32 - 1:
        raise argparse.ArgumentTypeError("Seed must be between 0 and 4294967295")
    return value


def parser() -> argparse.ArgumentParser:
    app = argparse.ArgumentParser(description="NU AI Foundry · Lab-in-a-Box · local reproducible research")
    app.add_argument("--version", action="version", version=__version__)
    commands = app.add_subparsers(dest="command", required=True)
    commands.add_parser("list", help="List the six runnable reference pods")
    commands.add_parser("doctor", help="Check the local Python runtime")
    for name, help_text in [("demo", "Run all six synthetic pods and study analysis"),
                            ("run", "Run one synthetic reference pod"),
                            ("validate", "Verify run artifacts and manifests"),
                            ("export", "Export synthetic results for the static showcase"),
                            ("pack", "Package verified synthetic artifacts"),
                            ("serve", "Open the loopback-only dashboard")]:
        command = commands.add_parser(name, help=help_text)
        command.add_argument("--workspace", type=Path, default=Path("workspace"))
        if name in {"demo", "run"}:
            command.add_argument("--seed", type=seed_value, default=42)
        if name == "run":
            from .experiments import PODS
            command.add_argument("--pod", required=True, choices=[pod["id"] for pod in PODS])
        if name in {"export", "pack"}:
            command.add_argument("--output", type=Path, required=True)
        if name == "serve":
            command.add_argument("--port", type=int, default=8765)
    study = commands.add_parser("study", help="Analyze pseudonymous pre/post observations")
    study.add_argument("--input", type=Path, required=True)
    study.add_argument("--output", type=Path, required=True)
    study.add_argument("--seed", type=seed_value, default=42)
    study.add_argument("--approval", type=Path, help="Private institutional determination JSON for human data")
    evaluate = commands.add_parser("evaluate", help="Score a CSV of saved model predictions")
    evaluate.add_argument("--input", type=Path, required=True)
    evaluate.add_argument("--output", type=Path, required=True)
    evaluate.add_argument("--input-price", default="0", help="USD per million input tokens (explicit estimate)")
    evaluate.add_argument("--output-price", default="0", help="USD per million output tokens (explicit estimate)")
    evaluate.add_argument("--approval", type=Path)
    ratings = commands.add_parser("ratings", help="Compute independent two-rater artifact agreement")
    ratings.add_argument("--input", type=Path, required=True)
    ratings.add_argument("--output", type=Path, required=True)
    ratings.add_argument("--approval", type=Path)
    budget = commands.add_parser("budget", help="Validate a planning budget and optional private ledger")
    budget.add_argument("--config", type=Path, default=ROOT / "config/budget.json")
    budget.add_argument("--ledger", type=Path, default=ROOT / "config/ledger.csv")
    budget.add_argument("--output", type=Path)
    scaffold = commands.add_parser("init", help="Create a complete minimal student pod")
    scaffold.add_argument("--name", required=True)
    scaffold.add_argument("--output", type=Path, required=True)
    return app


def _save_report(output: Path, report: dict) -> None:
    if report.get("data_kind") == "human" and "private" not in output.resolve().parts:
        raise LabboxError("Human-data reports must be written under a directory named private")
    if report.get("data_kind") != "synthetic" and output.resolve().is_relative_to((ROOT / "site").resolve()):
        raise LabboxError("Only synthetic reference reports may be written into the public site")
    write_json(output, report)


def main(argv=None) -> int:
    args = parser().parse_args(argv)
    try:
        if args.command == "list":
            from .experiments import PODS
            result = {"pods": PODS}
        elif args.command == "doctor":
            result = {"ok": sys.version_info >= (3, 11), "python": platform.python_version(),
                      "sqlite": sqlite3.sqlite_version, "version": __version__,
                      "runtime_dependencies": [], "api_key_required": False,
                      "project_files_present": (ROOT / "config/budget.json").exists(),
                      "note": "Run commands from a checkout of this repository; no package install is required."}
        elif args.command == "demo":
            result = run_demo(args.workspace, args.seed)
        elif args.command == "run":
            record = run_one(args.pod, args.seed, args.workspace)
            result = {"run_id": record["run_id"], "pod_id": record["pod_id"], "data_kind": "synthetic",
                      "runtime_ms": record["runtime_ms"], "dataset_digest": record["dataset_digest"],
                      "path": str(args.workspace / "runs" / record["run_id"])}
        elif args.command == "validate":
            result = validate_workspace(args.workspace)
        elif args.command == "study":
            result = analyze_study(args.input, args.seed, args.approval)
            _save_report(args.output, result)
        elif args.command == "evaluate":
            result = evaluate_predictions(args.input, args.input_price, args.output_price, args.approval)
            _save_report(args.output, result)
        elif args.command == "ratings":
            result = analyze_ratings(args.input, args.approval)
            _save_report(args.output, result)
        elif args.command == "budget":
            result = budget_report(args.config, args.ledger)
            if args.output:
                _save_report(args.output, result)
        elif args.command == "init":
            result = create_pod(args.name, args.output)
        elif args.command == "export":
            summary = export_public(args.workspace, args.output)
            result = {"output": str(args.output), "runs": len(summary["runs"]), "data_kind": "synthetic"}
        elif args.command == "pack":
            result = pack_workspace(args.workspace, args.output)
        elif args.command == "serve":
            if not 1 <= args.port <= 65535:
                raise LabboxError("Port must be between 1 and 65535")
            from .server import serve
            serve(args.workspace, args.port)
            return 0
        else:
            raise LabboxError("Unknown command")
        print(json.dumps(result, indent=2, ensure_ascii=False, allow_nan=False))
        return 0 if result.get("valid", result.get("ok", True)) else 1
    except (LabboxError, OSError, sqlite3.Error, ValueError, KeyError) as exc:
        print(f"labbox: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
