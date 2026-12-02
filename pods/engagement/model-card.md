# Reference model and analysis card: Virtual research engagement

**Maintainer:** Dom the Developer\
**Version:** 1.0\
**Status:** Completed synthetic reference; no deployment or human-study effectiveness claim.

## Purpose and intended users

This reference gives student researchers and mentors an inspectable baseline for the question: How can a small cohort report participation and paired surveys without overstating evidence?

## System definition

Matched descriptive pre/post survey summaries plus week-one/week-eight activity summaries. These are analysis conditions, not prediction models or a randomized comparison.

## Data and fitting

24 synthetic participants in six pods of four, eight weeks of activity (192 rows), 22 complete survey pairs, two missing post responses, and 18 double-rated artifacts.

Use the same 22 complete cases for both survey phases; do not impute missing post responses. Activity uses all 24 synthetic participants. Compute per-pod average changes and an equal-weight mean across pods. No independent-student significance test is run.

## Evaluation

Mean confidence/belonging (unvalidated five-point demonstration items), active participation (at least one contribution in the selected week), contributions, peer reviews, meeting attendance, paired/cohort counts, missingness, raw reviewer agreement, and unweighted Cohen kappa.

Run the command in [README.md](README.md) to obtain the current seed-specific values. The machine-readable result is the authoritative evidence; this card does not freeze a result across seeds. Every model/condition exports per-example predictions or observations so aggregates can be checked independently.

## Resources

Python standard library only; CPU execution; no external service calls or paid API use. Timing is measured by the outer runner, and it covers this small local reference workload. Local resource consumption is not literally zero, even though paid API expenditure is zero.

## Limitations and appropriate interpretation

Every survey/activity/rating record is fabricated for demonstration. Pre/post change is not causal evidence, and six pods are a feasibility cohort rather than a powered efficacy trial. Unweighted kappa ignores the distance between ordinal categories.

Check denominators: survey pairs 22, activity cohort 24, pods six, rated artifacts 18. Inspect pod-specific change and missing-response patterns. Kappa can be undefined if ratings have no variation; do not replace undefined agreement with a perfect score.

## Oversight and extension

A mentor reviews assumptions, leakage, exclusions, denominators, and error cases before a student claims a result. An institution determines whether a proposed human-participant extension may proceed. Updating model behavior requires a new run and a contribution/review record. Never present a scripted or synthetic baseline as an evaluated commercial model.

## Reproduction

Implementation: `labbox/experiments.py`, runner `engagement`. Seed 42 is the reference default; preserve the chosen seed, exported dataset, dataset hash, source hash, and environment record with each report. Review the [data card](data-card.md) for provenance.
