"""Two-rater agreement for artifact rubrics; no post-adjudication inflation."""
from __future__ import annotations

import csv
from pathlib import Path
import re

from .common import LabboxError, file_digest
from .metrics import cohen_kappa
from .study import check_approval

FIELDS = ["artifact_id", "rater_id", "criterion", "score", "data_kind"]


def analyze_ratings(path: Path, approval: Path | None = None) -> dict:
    cells, kinds, raters = {}, set(), set()
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != FIELDS:
            raise LabboxError("Rating headers must be exactly: " + ",".join(FIELDS))
        for line, row in enumerate(reader, 2):
            if None in row or any(value is None for value in row.values()):
                raise LabboxError(f"Malformed rating row {line}")
            for name in ["artifact_id", "rater_id", "criterion"]:
                if not re.fullmatch(r"[A-Za-z0-9_-]{1,48}", row[name]):
                    raise LabboxError(f"Row {line}: use pseudonymous IDs and simple criterion names")
            if row["score"] not in {"0", "1", "2", "3"}:
                raise LabboxError(f"Row {line}: rubric score must be an integer from 0 to 3")
            if row["data_kind"] not in {"synthetic", "human", "public"}:
                raise LabboxError(f"Row {line}: unknown data kind")
            key = (row["criterion"], row["artifact_id"])
            cell = cells.setdefault(key, {})
            if row["rater_id"] in cell:
                raise LabboxError(f"Row {line}: duplicate artifact/criterion/rater")
            cell[row["rater_id"]] = int(row["score"])
            raters.add(row["rater_id"])
            kinds.add(row["data_kind"])
    if len(kinds) != 1 or len(raters) != 2:
        raise LabboxError("Ratings need exactly one data kind and exactly two distinct raters")
    kind = next(iter(kinds))
    if kind == "human":
        check_approval(approval, "artifact-ratings")
    left, right = sorted(raters)
    outcomes = {}
    for criterion in sorted({key[0] for key in cells}):
        relevant = [cell for (name, _), cell in cells.items() if name == criterion]
        complete = [cell for cell in relevant if len(cell) == 2]
        a, b = [cell[left] for cell in complete], [cell[right] for cell in complete]
        outcome = {"paired_n": len(complete), "incomplete_n": len(relevant) - len(complete)}
        if kind == "human" and len(complete) < 5:
            outcome.update({"suppressed": True, "agreement": None, "cohen_kappa": None})
        else:
            outcome.update({"suppressed": False,
                            "agreement": sum(x == y for x, y in zip(a, b)) / len(a) if a else None,
                            "cohen_kappa": cohen_kappa(a, b)})
        outcomes[criterion] = outcome
    return {"schema_version": 1, "data_kind": kind, "input_sha256": file_digest(path),
            "criteria": outcomes,
            "notes": ["Unweighted Cohen kappa uses independently assigned original ratings.",
                      "Undefined agreement or kappa is null, never silently replaced with zero.",
                      "Incomplete pairs are counted and excluded; adjudicated scores must be stored separately.",
                      "This is a descriptive agreement check, not a validation of the rubric."]}
