"""Pre/post feasibility analysis with pairing, attrition and pod-level uncertainty.

Study-specific items are not validated psychometric scales. Human inputs remain
private; only synthetic reports may enter the public showcase.
"""
from __future__ import annotations

import csv
from datetime import date
from pathlib import Path
import random
import re
import statistics

from .common import LabboxError, file_digest, read_json

FIELDS = ["participant_id", "pod_id", "timepoint", "confidence", "belonging",
          "contributions", "data_kind"]


def check_approval(path: Path | None, scope: str = "engagement-study") -> dict:
    if path is None:
        raise LabboxError("Human data requires --approval pointing to a private institutional determination record")
    record = read_json(path)
    if not isinstance(record, dict):
        raise LabboxError("Approval record must be a JSON object")
    if not isinstance(record.get("status"), str) or record.get("status") not in {"approved", "exempt", "not-human-subjects"}:
        raise LabboxError("Institutional determination is pending or unsupported")
    reference = record.get("reference")
    if record.get("scope") != scope or not isinstance(reference, str) or not reference.strip():
        raise LabboxError(f"Approval record must identify a reference and scope '{scope}'")
    try:
        issued = date.fromisoformat(record["issued_on"])
        expires = date.fromisoformat(record["expires_on"]) if record.get("expires_on") else None
    except (KeyError, TypeError, ValueError) as exc:
        raise LabboxError("Approval dates must use YYYY-MM-DD") from exc
    if issued > date.today() or (expires is not None and expires < date.today()):
        raise LabboxError("Approval record is not currently valid")
    return record


def _integer(text: str, label: str, lower: int, upper: int) -> int:
    if not re.fullmatch(r"\d+", text or ""):
        raise LabboxError(f"{label} must be an integer in {lower}..{upper}")
    number = int(text)
    if not lower <= number <= upper:
        raise LabboxError(f"{label} must be in {lower}..{upper}")
    return number


def load_rows(path: Path) -> list[dict]:
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != FIELDS:
            raise LabboxError("Survey headers must be exactly: " + ",".join(FIELDS))
        rows, seen, member_pods = [], set(), {}
        for line, raw in enumerate(reader, 2):
            if None in raw or any(value is None for value in raw.values()):
                raise LabboxError(f"Malformed CSV row {line}")
            row = {key: value.strip() for key, value in raw.items()}
            for key in ["participant_id", "pod_id"]:
                if not re.fullmatch(r"[A-Za-z0-9_-]{1,48}", row[key]):
                    raise LabboxError(f"Row {line}: use pseudonymous letters/numbers in {key}")
            if row["timepoint"] not in {"pre", "post"}:
                raise LabboxError(f"Row {line}: timepoint must be pre or post")
            if row["data_kind"] not in {"synthetic", "human"}:
                raise LabboxError(f"Row {line}: data_kind must be synthetic or human")
            key = (row["participant_id"], row["timepoint"])
            if key in seen:
                raise LabboxError(f"Duplicate participant/timepoint at row {line}")
            seen.add(key)
            old_pod = member_pods.setdefault(row["participant_id"], row["pod_id"])
            if old_pod != row["pod_id"]:
                raise LabboxError(f"Row {line}: participant changed pod; resolve before analysis")
            for field in ["confidence", "belonging"]:
                row[field] = _integer(row[field], f"Row {line} {field}", 1, 5)
            row["contributions"] = _integer(row["contributions"], f"Row {line} contributions", 0, 100000)
            rows.append(row)
    if not rows:
        raise LabboxError("Survey input has no observations")
    if len({row["data_kind"] for row in rows}) != 1:
        raise LabboxError("Do not mix synthetic and human observations")
    return rows


def _quantile(values: list[float], p: float) -> float:
    ordered = sorted(values)
    position = (len(ordered) - 1) * p
    low = int(position)
    high = min(low + 1, len(ordered) - 1)
    return ordered[low] + (ordered[high] - ordered[low]) * (position - low)


def _marginal_summary(observations: dict, metric: str, kind: str, min_cell: int) -> dict:
    """Describe all valid observations in one phase, including unpaired rows.

    Human summaries remain private. For a small phase, retain only its n; when
    one ordinal category is small, suppress the entire frequency partition.
    """
    values = [row[metric] for row in observations.values()]
    suppressed = kind == "human" and len(values) < min_cell
    summary = {"n": len(values), "suppressed": suppressed,
               "mean": statistics.mean(values) if values and not suppressed else None,
               "median": statistics.median(values) if values and not suppressed else None}
    if suppressed:
        summary["reason"] = "Fewer than minimum observations at this timepoint"
    if metric in {"confidence", "belonging"}:
        distribution = {str(score): values.count(score) for score in range(1, 6)}
        distribution_suppressed = suppressed or (
            kind == "human" and any(0 < count < min_cell for count in distribution.values()))
        summary["distribution"] = None if distribution_suppressed else distribution
        summary["distribution_suppressed"] = distribution_suppressed
    else:
        summary["min"] = min(values) if values and not suppressed else None
        summary["max"] = max(values) if values and not suppressed else None
    return summary


def analyze_study(path: Path, seed: int = 42, approval: Path | None = None,
                  min_cell: int = 5, bootstrap_samples: int = 2000) -> dict:
    if type(min_cell) is not int or type(bootstrap_samples) is not int or min_cell < 5 or bootstrap_samples < 100:
        raise LabboxError("Minimum cell size must be at least 5; bootstrap samples at least 100")
    if type(seed) is not int or not 0 <= seed <= 2**32 - 1:
        raise LabboxError("Seed must be an integer between 0 and 4294967295")
    rows = load_rows(path)
    kind = rows[0]["data_kind"]
    if kind == "human":
        check_approval(approval)
    pre = {row["participant_id"]: row for row in rows if row["timepoint"] == "pre"}
    post = {row["participant_id"]: row for row in rows if row["timepoint"] == "post"}
    paired = sorted(pre.keys() & post.keys())
    clusters = sorted({pre[pid]["pod_id"] for pid in paired})
    report = {
        "schema_version": 1, "data_kind": kind, "input_sha256": file_digest(path),
        "design": "Descriptive paired feasibility study; participants clustered in pods",
        "seed": seed, "baseline_n": len(pre), "followup_n": len(post),
        "paired_n": len(paired), "missing_followup_n": len(pre.keys() - post.keys()),
        "post_only_n": len(post.keys() - pre.keys()), "pod_count": len(clusters),
        "retention_rate": len(paired) / len(pre) if pre else None,
        "minimum_cell_size": min_cell, "outcomes": {}, "marginal": {},
        "limitations": [
            "Synthetic data tests the analysis pipeline; it is not evidence of student outcomes."
            if kind == "synthetic" else "Private aggregate report; publication requires separate disclosure review.",
            "No control group or causal attribution; complete-case estimates may be biased by attrition.",
            "Confidence and belonging are single study-specific ordinal items, not validated scales.",
            "Pod-resampling percentile intervals are exploratory, especially with only six pods.",
            "Small-cell suppression is a reporting safeguard, not a guarantee of anonymization.",
        ],
    }
    for metric in ["confidence", "belonging", "contributions"]:
        report["marginal"][metric] = {
            "pre": _marginal_summary(pre, metric, kind, min_cell),
            "post": _marginal_summary(post, metric, kind, min_cell),
        }
        if len(paired) < min_cell:
            report["outcomes"][metric] = {"suppressed": True, "reason": "Fewer than minimum paired observations"}
            continue
        before = [pre[pid][metric] for pid in paired]
        after = [post[pid][metric] for pid in paired]
        changes = [right - left for left, right in zip(before, after)]
        by_pod = {pod: [post[pid][metric] - pre[pid][metric] for pid in paired
                        if pre[pid]["pod_id"] == pod] for pod in clusters}
        interval = None
        if len(clusters) >= 2:
            rng = random.Random(seed)
            estimates = []
            for _ in range(bootstrap_samples):
                selected = rng.choices(clusters, k=len(clusters))
                values = [value for pod in selected for value in by_pod[pod]]
                estimates.append(statistics.mean(values))
            interval = [_quantile(estimates, 0.025), _quantile(estimates, 0.975)]
        counts = {"improved_n": sum(value > 0 for value in changes),
                  "unchanged_n": sum(value == 0 for value in changes),
                  "declined_n": sum(value < 0 for value in changes)}
        # Suppress the whole partition rather than one small cell: revealing
        # its complements would reconstruct the hidden count from paired_n.
        counts_suppressed = kind == "human" and any(0 < value < min_cell for value in counts.values())
        report["outcomes"][metric] = {
            "suppressed": False, "pre_mean": statistics.mean(before),
            "post_mean": statistics.mean(after), "mean_change": statistics.mean(changes),
            "median_change": statistics.median(changes), "ci95_pod_bootstrap": interval,
            "bootstrap_samples": bootstrap_samples if interval is not None else 0,
            **{key: None if counts_suppressed else value for key, value in counts.items()},
            "change_counts_suppressed": counts_suppressed,
        }
    return report


def generate_example(path: Path, seed: int = 42) -> None:
    """Generate synthetic observations with no real participant identities."""
    rng = random.Random(seed)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS, lineterminator="\n")
        writer.writeheader()
        for pod in range(1, 7):
            for student in range(1, 5):
                before = [rng.randint(2, 4), rng.randint(2, 4), rng.randint(1, 4)]
                changes = [rng.choice([-1, 0, 0, 1, 1, 2]) for _ in range(2)]
                after = [max(1, min(5, before[i] + changes[i])) for i in range(2)]
                after.append(max(0, before[2] + rng.randint(-1, 6)))
                for timepoint, values in [("pre", before), ("post", after)]:
                    writer.writerow(dict(zip(FIELDS, [f"S{pod:02d}{student:02d}", f"pod-{pod:02d}",
                                                       timepoint, *values, "synthetic"])))
