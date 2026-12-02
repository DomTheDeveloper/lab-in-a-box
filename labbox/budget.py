"""Exact-cent planning and approval-aware ledger validation. No payment API."""
from __future__ import annotations

import csv
from decimal import Decimal, InvalidOperation, localcontext
from pathlib import Path
import re

from .common import LabboxError, read_json

CATEGORIES = {"student_labor", "compute", "accessibility", "participant_incentives", "dissemination"}
LEDGER_FIELDS = ["expense_id", "category", "amount_usd", "status", "approval_reference",
                 "participant_id", "payment_method"]


def cents(value, label: str = "amount") -> int:
    try:
        amount = Decimal(str(value))
        if not amount.is_finite() or amount < 0:
            raise LabboxError(f"{label} must be a nonnegative amount with at most two decimal places")
        if amount > Decimal("5000"):
            raise LabboxError(f"{label} exceeds the recovered $5,000 award ceiling")
        if amount and amount < Decimal("0.01"):
            raise LabboxError(f"{label} must be a nonnegative amount with at most two decimal places")
        # Decimal arithmetic uses a finite context. Increase precision before
        # scaling so a long fractional input cannot round into valid cents.
        with localcontext() as context:
            context.prec = max(28, len(amount.as_tuple().digits) + 2)
            scaled = amount * 100
            if scaled != scaled.to_integral_value():
                raise LabboxError(f"{label} must be a nonnegative amount with at most two decimal places")
            return int(scaled)
    except (InvalidOperation, TypeError, ValueError) as exc:
        raise LabboxError(f"Invalid {label}") from exc


def budget_report(config_path: Path, ledger_path: Path | None = None) -> dict:
    config = read_json(config_path)
    if not isinstance(config, dict):
        raise LabboxError("Budget configuration must be a JSON object")
    ceiling = cents(config.get("award_ceiling_usd"), "award ceiling")
    if ceiling > 500000:
        raise LabboxError("The recovered award ceiling is up to $5,000")
    allocations = config.get("allocations", [])
    if not isinstance(allocations, list) or not allocations:
        raise LabboxError("Budget must define a nonempty list of allocations")
    planned = {}
    for line in allocations:
        if not isinstance(line, dict):
            raise LabboxError("Each budget allocation must be a JSON object")
        category = line.get("category")
        if not isinstance(category, str) or category not in CATEGORIES or category in planned:
            raise LabboxError("Budget categories must be known and unique")
        planned[category] = cents(line.get("amount_usd"), category)
    if sum(planned.values()) > ceiling:
        raise LabboxError("Planned budget exceeds the recovered award ceiling")
    committed = {key: 0 for key in planned}
    paid = {key: 0 for key in planned}
    pending = {key: 0 for key in planned}
    incentive_totals, seen, row_count = {}, set(), 0
    if ledger_path is not None:
        with ledger_path.open(encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            if reader.fieldnames != LEDGER_FIELDS:
                raise LabboxError("Ledger headers must be exactly: " + ",".join(LEDGER_FIELDS))
            for index, row in enumerate(reader, 2):
                if None in row or any(value is None for value in row.values()):
                    raise LabboxError(f"Malformed ledger row {index}")
                row = {key: value.strip() for key, value in row.items()}
                if not row["expense_id"] or row["expense_id"] in seen:
                    raise LabboxError(f"Ledger row {index} needs a unique expense_id")
                seen.add(row["expense_id"])
                category = row["category"]
                if category not in planned:
                    raise LabboxError(f"Ledger row {index} has an unbudgeted category")
                amount = cents(row["amount_usd"], f"ledger row {index}")
                status = row["status"]
                if status not in {"pending", "approved", "paid", "rejected"}:
                    raise LabboxError(f"Unknown status at ledger row {index}")
                if status in {"approved", "paid"} and not row["approval_reference"]:
                    raise LabboxError(f"Ledger row {index}: CRI pre-approval reference required")
                if status in {"approved", "paid"} and not row["payment_method"]:
                    raise LabboxError(f"Ledger row {index}: payment mechanism must be recorded")
                method = row["payment_method"].lower().replace("-", "_").replace(" ", "_")
                if "gift" in method:
                    raise LabboxError("Gift cards are prohibited by the recovered award conditions")
                if category == "student_labor" and method != "student_worker":
                    raise LabboxError("Student labor must use the Student Worker mechanism")
                if category == "participant_incentives":
                    if not re.fullmatch(r"[A-Za-z0-9_-]{1,48}", row["participant_id"]):
                        raise LabboxError("Incentives require a private pseudonymous participant ID")
                    if amount > 3000:
                        raise LabboxError("An eligible incentive may not exceed $30")
                    if status != "rejected":
                        pid = row["participant_id"]
                        incentive_totals[pid] = incentive_totals.get(pid, 0) + amount
                        if incentive_totals[pid] > 3000:
                            raise LabboxError("Planning safeguard: cumulative incentives exceed $30 for one participant")
                if status == "paid":
                    paid[category] += amount
                elif status == "approved":
                    committed[category] += amount
                elif status == "pending":
                    pending[category] += amount
                row_count += 1
    for category in planned:
        if paid[category] + committed[category] + pending[category] > planned[category]:
            raise LabboxError(f"Recorded requests exceed the {category} allocation")
    return {
        "schema_version": 1, "data_kind": "planning", "currency": "USD",
        "award_ceiling_usd": ceiling / 100, "planned_usd": sum(planned.values()) / 100,
        "unallocated_plan_usd": (ceiling - sum(planned.values())) / 100,
        "recorded_paid_usd": sum(paid.values()) / 100,
        "recorded_approved_unpaid_usd": sum(committed.values()) / 100,
        "recorded_pending_usd": sum(pending.values()) / 100, "ledger_rows": row_count,
        "categories": [{"category": key, "planned_usd": planned[key] / 100,
                        "paid_usd": paid[key] / 100, "approved_unpaid_usd": committed[key] / 100,
                        "pending_usd": pending[key] / 100} for key in planned],
        "notes": ["New planning scenario, not the original proposal's line-item budget.",
                  "The ledger is user-maintained; zero recorded spending does not establish the current grant balance.",
                  "Every expense requires CRI pre-approval; this program cannot approve or pay expenses.",
                  "Historical AY26 award conditions must be reconfirmed for a later funding period."],
    }
