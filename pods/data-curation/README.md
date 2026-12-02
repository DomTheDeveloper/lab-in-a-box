# Auditable data curation

**Reference pod · synthetic demonstration · by Dom the Developer**

## Research question

Which quality defects are removed by explicit, logged validation rules?

## Run it

From the repository root, with Python 3.11 or later:

```bash
python -m labbox run --pod data-curation --seed 42 --workspace workspace
```

The runner requires no API key, paid service, downloaded dataset, or third-party Python package. The CLI records the run and its artifacts in the selected workspace. Read the root README for the dashboard, full demonstration, and export commands. `config.json` is a portable reference manifest; the command above passes its pod and seed explicitly.

## Dataset and unit of analysis

66 input rows made from 60 original synthetic sensor records and six inserted duplicates, with missing values, out-of-range readings, invalid categories, and numeric strings.

## Method

Raw-table quality diagnostics and a deterministic validation/normalization/deduplication pipeline. No model training is performed.

Validate sample ID syntax, coerce numeric strings, reject non-finite/out-of-range temperatures, require a known category, then retain the first valid row for each sample ID. Every input row gets exactly one audit decision.

## Outcomes and definitions

Row count; valid fraction under the explicit rules; unique-ID fraction; completeness across three required fields; duplicate count; retained fraction relative to the original input. These are schema-quality metrics, not scientific truth or model accuracy.

## Inspect the evidence

Join the audit log to the original source-row index. Review every drop reason and normalization. Confirm retained IDs are unique, temperatures are finite and in [-20,60], and no source row disappears without a logged decision.

The full result contains input data, a SHA-256 digest of its canonical JSON, model/condition identifiers, per-example outputs, aggregate metrics, seed, method, and explicit limitations. Runner-level metadata adds execution environment and timing. External API calls and API costs are zero; local timing is not a hosted-model latency benchmark.

## Student activity

1. Run the fixture and explain the unit of analysis and each denominator.
2. Inspect at least three individual outputs, including a failure or missing-value case where present.
3. Form one falsifiable question about a change to the method or data.
4. Register the change, baseline, seed set, and primary metric before running it.
5. Preserve the original baseline and report all prespecified runs, including null or worse results.
6. Complete the model/data cards, contribute a reproducibility review, and prepare a poster or demo that states its limitations.

## Extension to a real research pod

Add a documented real-domain schema and provenance requirements. Review whether dropping invalid rows disproportionately removes a subgroup or class. Define a conflict-resolution policy for duplicate IDs and compare downstream results before asserting that cleaning helps a model.

## Interpretation boundary

The curated output meets its programmed rules by construction. First-valid deduplication is a teaching policy; it may be inappropriate for real conflicting observations.

No output from this starter is evidence that a National University student study has occurred. Human-participant collection, identifiable data, approvals, and paid expenditures are operational responsibilities documented in the project handbook.

## Pod deliverable checklist

- Reproducible run with source/configuration/data hashes and original outputs.
- Baseline comparison with documented metric denominators and failures.
- Completed [model card](model-card.md) and [data card](data-card.md).
- Written limitations and a clearly labeled synthetic or approved-data status.
- A concise poster, demo, or report with contribution attribution and review record.

Implementation: [experiments.py](../../labbox/experiments.py); metric definitions: [metrics.py](../../labbox/metrics.py).
