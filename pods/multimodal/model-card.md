# Reference model and analysis card: Synthetic feature fusion

**Maintainer:** Dom the Developer\
**Version:** 1.0\
**Status:** Completed synthetic reference; no deployment or human-study effectiveness claim.

## Purpose and intended users

This reference gives student researchers and mentors an inspectable baseline for the question: Does combining text with simulated visual measurements improve this synthetic classifier?

## System definition

Three nearest-centroid classifiers: text-only; simulated numeric visual features only; concatenated text-plus-visual features. Text vectors are L2 normalized; three numeric dimensions are centered/scaled using training data and divided by sqrt(3).

## Data and fitting

90 training and 45 held-out examples, stratified equally across woodland, waterfront, and townscape.

Vocabulary, numeric means/scales, and class centroids are fitted only on training rows. Test IDs are disjoint from training IDs. The three classifiers evaluate the same test examples. No hyperparameter search is performed.

## Evaluation

Accuracy and macro precision, recall, and F1 over the union of true and predicted classes. A class with no predicted positives has precision zero. Both train/test counts are recorded.

Run the command in [README.md](README.md) to obtain the current seed-specific values. The machine-readable result is the authoritative evidence; this card does not freeze a result across seeds. Every model/condition exports per-example predictions or observations so aggregates can be checked independently.

## Resources

Python standard library only; CPU execution; no external service calls or paid API use. Timing is measured by the outer runner, and it covers this small local reference workload. Local resource consumption is not literally zero, even though paid API expenditure is zero.

## Limitations and appropriate interpretation

Visual features are simulated numbers, not real images or outputs of a vision model. The generator embeds class signal in both modalities, so success demonstrates the code path and the assumed distribution only.

Inspect test errors and compare modalities per example. Review `fitted_parameters.training_ids`, vocabulary, scaling, and centroids to verify split provenance. One split is a smoke test; report multiple prespecified seeds for a sensitivity exercise.

## Oversight and extension

A mentor reviews assumptions, leakage, exclusions, denominators, and error cases before a student claims a result. An institution determines whether a proposed human-participant extension may proceed. Updating model behavior requires a new run and a contribution/review record. Never present a scripted or synthetic baseline as an evaluated commercial model.

## Reproduction

Implementation: `labbox/experiments.py`, runner `multimodal`. Seed 42 is the reference default; preserve the chosen seed, exported dataset, dataset hash, source hash, and environment record with each report. Review the [data card](data-card.md) for provenance.
