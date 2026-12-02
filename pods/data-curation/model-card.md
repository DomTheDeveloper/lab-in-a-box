# Reference model and analysis card: Auditable data curation

**Maintainer:** Dom the Developer\
**Version:** 1.0\
**Status:** Completed synthetic reference; no deployment or human-study effectiveness claim.

## Purpose and intended users

This reference gives student researchers and mentors an inspectable baseline for the question: Which quality defects are removed by explicit, logged validation rules?

## System definition

Raw-table quality diagnostics and a deterministic validation/normalization/deduplication pipeline. No model training is performed.

## Data and fitting

66 input rows made from 60 original synthetic sensor records and six inserted duplicates, with missing values, out-of-range readings, invalid categories, and numeric strings.

Validate sample ID syntax, coerce numeric strings, reject non-finite/out-of-range temperatures, require a known category, then retain the first valid row for each sample ID. Every input row gets exactly one audit decision.

## Evaluation

Row count; valid fraction under the explicit rules; unique-ID fraction; completeness across three required fields; duplicate count; retained fraction relative to the original input. These are schema-quality metrics, not scientific truth or model accuracy.

Run the command in [README.md](README.md) to obtain the current seed-specific values. The machine-readable result is the authoritative evidence; this card does not freeze a result across seeds. Every model/condition exports per-example predictions or observations so aggregates can be checked independently.

## Resources

Python standard library only; CPU execution; no external service calls or paid API use. Timing is measured by the outer runner, and it covers this small local reference workload. Local resource consumption is not literally zero, even though paid API expenditure is zero.

## Limitations and appropriate interpretation

The curated output meets its programmed rules by construction. First-valid deduplication is a teaching policy; it may be inappropriate for real conflicting observations.

Join the audit log to the original source-row index. Review every drop reason and normalization. Confirm retained IDs are unique, temperatures are finite and in [-20,60], and no source row disappears without a logged decision.

## Oversight and extension

A mentor reviews assumptions, leakage, exclusions, denominators, and error cases before a student claims a result. An institution determines whether a proposed human-participant extension may proceed. Updating model behavior requires a new run and a contribution/review record. Never present a scripted or synthetic baseline as an evaluated commercial model.

## Reproduction

Implementation: `labbox/experiments.py`, runner `data-curation`. Seed 42 is the reference default; preserve the chosen seed, exported dataset, dataset hash, source hash, and environment record with each report. Review the [data card](data-card.md) for provenance.
