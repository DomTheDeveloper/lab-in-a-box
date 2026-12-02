"""Evaluate saved model predictions without sending data to an external service."""
from __future__ import annotations

import csv
from decimal import Decimal, DecimalException
from pathlib import Path
import re
import statistics

from .common import LabboxError, file_digest, finite_number
from .study import check_approval

FIELDS = ["sample_id", "model", "expected", "predicted", "latency_ms", "input_tokens",
          "output_tokens", "data_kind"]


def evaluate_predictions(path: Path, input_price: str = "0", output_price: str = "0",
                         approval: Path | None = None) -> dict:
    try:
        prices = [Decimal(input_price), Decimal(output_price)]
    except (DecimalException, TypeError, ValueError) as exc:
        raise LabboxError("Token prices must be nonnegative dollars per million tokens") from exc
    if any(not price.is_finite() or price < 0 for price in prices):
        raise LabboxError("Token prices must be finite and nonnegative")
    groups, kinds, truths = {}, set(), {}
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != FIELDS:
            raise LabboxError("Prediction headers must be exactly: " + ",".join(FIELDS))
        for line, row in enumerate(reader, 2):
            if None in row or any(value is None for value in row.values()):
                raise LabboxError(f"Malformed prediction row {line}")
            row["sample_id"] = row["sample_id"].strip()
            row["model"] = row["model"].strip()
            if not row["sample_id"] or not row["model"] or not row["expected"].strip():
                raise LabboxError(f"Row {line} needs sample_id, model and expected")
            if row["data_kind"] not in {"synthetic", "human", "public"}:
                raise LabboxError(f"Row {line}: data_kind must be synthetic, human or public")
            kinds.add(row["data_kind"])
            truth = truths.setdefault(row["sample_id"], row["expected"])
            if truth != row["expected"]:
                raise LabboxError("The same sample must have identical ground truth for every model")
            group = groups.setdefault(row["model"], {})
            if row["sample_id"] in group:
                raise LabboxError(f"Duplicate sample/model at row {line}")
            for field in ["input_tokens", "output_tokens"]:
                if not re.fullmatch(r"[0-9]+", row[field]):
                    raise LabboxError(f"Row {line}: {field} must be a nonnegative integer")
                try:
                    row[field] = int(row[field])
                except ValueError as exc:
                    raise LabboxError(f"Row {line}: {field} is outside the supported integer range") from exc
            row["latency_ms"] = finite_number(row["latency_ms"], "latency_ms", 0)
            group[row["sample_id"]] = row
    if not groups or len(kinds) != 1:
        raise LabboxError("Input needs observations of exactly one data kind")
    kind = next(iter(kinds))
    if kind == "human":
        check_approval(approval, "prediction-evaluation")
    common = set.intersection(*(set(rows) for rows in groups.values()))
    models = []
    for model, sample_rows in sorted(groups.items()):
        rows = list(sample_rows.values())
        labels = sorted({row["expected"] for row in rows} | {row["predicted"] for row in rows})
        f1s = []
        for label in labels:
            tp = sum(row["expected"] == label == row["predicted"] for row in rows)
            fp = sum(row["predicted"] == label and row["expected"] != label for row in rows)
            fn = sum(row["expected"] == label and row["predicted"] != label for row in rows)
            f1s.append(2 * tp / (2 * tp + fp + fn) if 2 * tp + fp + fn else 0.0)
        token_in = sum(row["input_tokens"] for row in rows)
        token_out = sum(row["output_tokens"] for row in rows)
        try:
            estimated_cost = (token_in * prices[0] + token_out * prices[1]) / Decimal(1000000)
            estimated_cost = finite_number(estimated_cost, "estimated cost", 0)
        except (DecimalException, OverflowError) as exc:
            raise LabboxError("Estimated cost is outside the supported numeric range") from exc
        models.append({
            "id": model, "label": model, "n": len(rows),
            "metrics": {
                "accuracy": sum(row["expected"] == row["predicted"] for row in rows) / len(rows),
                "macro_f1": statistics.mean(f1s),
                "common_sample_accuracy": (sum(sample_rows[s]["expected"] == sample_rows[s]["predicted"]
                                               for s in common) / len(common)) if common else None,
                "mean_latency_ms": statistics.mean(row["latency_ms"] for row in rows),
                "median_latency_ms": statistics.median(row["latency_ms"] for row in rows),
                "input_tokens": token_in, "output_tokens": token_out,
                "estimated_cost_usd": estimated_cost,
            }})
    return {"schema_version": 1, "data_kind": kind, "input_sha256": file_digest(path),
            "common_sample_n": len(common), "sample_coverage_equal": all(set(rows) == common for rows in groups.values()),
            "models": models,
            "notes": ["Exact case-sensitive label matching; no implicit normalization.",
                      "Compare common_sample_accuracy when model coverage differs; full-set metrics use different denominators.",
                      "Latency and token use are supplied observations, not verified provider measurements.",
                      "Cost is an estimate at explicitly supplied USD per-million-token prices; no API calls occur."]}
