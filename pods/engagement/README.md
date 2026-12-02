# Virtual research engagement

**Reference pod · synthetic demonstration · by Dom the Developer**

## Research question

How can a small cohort report participation and paired surveys without overstating evidence?

## Run it

From the repository root, with Python 3.11 or later:

```bash
python -m labbox run --pod engagement --seed 42 --workspace workspace
```

The runner requires no API key, paid service, downloaded dataset, or third-party Python package. The CLI records the run and its artifacts in the selected workspace. Read the root README for the dashboard, full demonstration, and export commands. `config.json` is a portable reference manifest; the command above passes its pod and seed explicitly.

## Dataset and unit of analysis

24 synthetic participants in six pods of four, eight weeks of activity (192 rows), 22 complete survey pairs, two missing post responses, and 18 double-rated artifacts.

## Method

Matched descriptive pre/post survey summaries plus week-one/week-eight activity summaries. These are analysis conditions, not prediction models or a randomized comparison.

Use the same 22 complete cases for both survey phases; do not impute missing post responses. Activity uses all 24 synthetic participants. Compute per-pod average changes and an equal-weight mean across pods. No independent-student significance test is run.

## Outcomes and definitions

Mean confidence/belonging (unvalidated five-point demonstration items), active participation (at least one contribution in the selected week), contributions, peer reviews, meeting attendance, paired/cohort counts, missingness, raw reviewer agreement, and unweighted Cohen kappa.

## Inspect the evidence

Check denominators: survey pairs 22, activity cohort 24, pods six, rated artifacts 18. Inspect pod-specific change and missing-response patterns. Kappa can be undefined if ratings have no variation; do not replace undefined agreement with a perfect score.

The full result contains input data, a SHA-256 digest of its canonical JSON, model/condition identifiers, per-example outputs, aggregate metrics, seed, method, and explicit limitations. Runner-level metadata adds execution environment and timing. External API calls and API costs are zero; local timing is not a hosted-model latency benchmark.

## Student activity

1. Run the fixture and explain the unit of analysis and each denominator.
2. Inspect at least three individual outputs, including a failure or missing-value case where present.
3. Form one falsifiable question about a change to the method or data.
4. Register the change, baseline, seed set, and primary metric before running it.
5. Preserve the original baseline and report all prespecified runs, including null or worse results.
6. Complete the model/data cards, contribute a reproducibility review, and prepare a poster or demo that states its limitations.

## Extension to a real research pod

Use the study protocol to finalize justified survey instruments, analysis units, consent, access control, and a prespecified analysis plan. Replace this fixture only with appropriately governed data. Keep identifiable records and free-text diaries outside public Git; publish aggregate results after review.

## Interpretation boundary

Every survey/activity/rating record is fabricated for demonstration. Pre/post change is not causal evidence, and six pods are a feasibility cohort rather than a powered efficacy trial. Unweighted kappa ignores the distance between ordinal categories.

No output from this starter is evidence that a National University student study has occurred. Human-participant collection, identifiable data, approvals, and paid expenditures are operational responsibilities documented in the project handbook.

## Pod deliverable checklist

- Reproducible run with source/configuration/data hashes and original outputs.
- Baseline comparison with documented metric denominators and failures.
- Completed [model card](model-card.md) and [data card](data-card.md).
- Written limitations and a clearly labeled synthetic or approved-data status.
- A concise poster, demo, or report with contribution attribution and review record.

Implementation: [experiments.py](../../labbox/experiments.py); metric definitions: [metrics.py](../../labbox/metrics.py).
