# Synthetic feature fusion

**Reference pod · synthetic demonstration · by Dom the Developer**

## Research question

Does combining text with simulated visual measurements improve this synthetic classifier?

## Run it

From the repository root, with Python 3.11 or later:

```bash
python -m labbox run --pod multimodal --seed 42 --workspace workspace
```

The runner requires no API key, paid service, downloaded dataset, or third-party Python package. The CLI records the run and its artifacts in the selected workspace. Read the root README for the dashboard, full demonstration, and export commands. `config.json` is a portable reference manifest; the command above passes its pod and seed explicitly.

## Dataset and unit of analysis

90 training and 45 held-out examples, stratified equally across woodland, waterfront, and townscape.

## Method

Three nearest-centroid classifiers: text-only; simulated numeric visual features only; concatenated text-plus-visual features. Text vectors are L2 normalized; three numeric dimensions are centered/scaled using training data and divided by sqrt(3).

Vocabulary, numeric means/scales, and class centroids are fitted only on training rows. Test IDs are disjoint from training IDs. The three classifiers evaluate the same test examples. No hyperparameter search is performed.

## Outcomes and definitions

Accuracy and macro precision, recall, and F1 over the union of true and predicted classes. A class with no predicted positives has precision zero. Both train/test counts are recorded.

## Inspect the evidence

Inspect test errors and compare modalities per example. Review `fitted_parameters.training_ids`, vocabulary, scaling, and centroids to verify split provenance. One split is a smoke test; report multiple prespecified seeds for a sensitivity exercise.

The full result contains input data, a SHA-256 digest of its canonical JSON, model/condition identifiers, per-example outputs, aggregate metrics, seed, method, and explicit limitations. Runner-level metadata adds execution environment and timing. External API calls and API costs are zero; local timing is not a hosted-model latency benchmark.

## Student activity

1. Run the fixture and explain the unit of analysis and each denominator.
2. Inspect at least three individual outputs, including a failure or missing-value case where present.
3. Form one falsifiable question about a change to the method or data.
4. Register the change, baseline, seed set, and primary metric before running it.
5. Preserve the original baseline and report all prespecified runs, including null or worse results.
6. Complete the model/data cards, contribute a reproducibility review, and prepare a poster or demo that states its limitations.

## Extension to a real research pod

Collect or license an appropriate multimodal dataset, replace the synthetic feature generator, maintain patient/person/source grouping when splitting, and freeze the test set before model selection. Compare against a simple single-modality baseline and record feature extraction cost.

## Interpretation boundary

Visual features are simulated numbers, not real images or outputs of a vision model. The generator embeds class signal in both modalities, so success demonstrates the code path and the assumed distribution only.

No output from this starter is evidence that a National University student study has occurred. Human-participant collection, identifiable data, approvals, and paid expenditures are operational responsibilities documented in the project handbook.

## Pod deliverable checklist

- Reproducible run with source/configuration/data hashes and original outputs.
- Baseline comparison with documented metric denominators and failures.
- Completed [model card](model-card.md) and [data card](data-card.md).
- Written limitations and a clearly labeled synthetic or approved-data status.
- A concise poster, demo, or report with contribution attribution and review record.

Implementation: [experiments.py](../../labbox/experiments.py); metric definitions: [metrics.py](../../labbox/metrics.py).
