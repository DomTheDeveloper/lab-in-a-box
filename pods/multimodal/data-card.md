# Reference data card: Synthetic feature fusion

**Maintainer:** Dom the Developer\
**Version:** 1.0\
**Classification:** Public synthetic teaching fixture; no real persons or institutional records.

## Origin and license

A seeded generator draws class-associated words with 28% cross-class text substitution and clipped Gaussian numeric features (standard deviation 0.24) around documented class centers. All rows are newly generated; no external data is downloaded.

The fixture is original project material distributed under the repository license. There are no third-party dataset downloads, images, student submissions, consent records, private messages, or identifying details.

## Scope and size

90 training and 45 held-out examples, stratified equally across woodland, waterfront, and townscape.

## Schema

`train` and `test`: synthetic unique id, short text, three numeric visual features, and class label. Feature names are green fraction, blue fraction, and edge density.

## Collection and preprocessing

No data was collected from people. Calling `run_pod("multimodal", seed)` regenerates the fixture locally. Vocabulary, numeric means/scales, and class centroids are fitted only on training rows. Test IDs are disjoint from training IDs. The three classifiers evaluate the same test examples. No hyperparameter search is performed.

## Quality and missingness

Inspect test errors and compare modalities per example. Review `fitted_parameters.training_ids`, vocabulary, scaling, and centroids to verify split provenance. One split is a smoke test; report multiple prespecified seeds for a sensitivity exercise.

## Permitted interpretation

Visual features are simulated numbers, not real images or outputs of a vision model. The generator embeds class signal in both modalities, so success demonstrates the code path and the assumed distribution only.

Synthetic identifiers use the `SYN-` prefix. These values must never be joined to actual student identities. Distinguish simulator assumptions from measured properties when publishing a demonstration.

## Reproducibility and retention

The complete input is included in each result under `dataset`; `dataset_digest` is SHA-256 of UTF-8 canonical JSON using sorted keys and compact separators. Keep the seed and source version with the exported data. Synthetic fixtures can be regenerated; private real-study retention must follow its separately approved management plan.

## Replacing this fixture

Collect or license an appropriate multimodal dataset, replace the synthetic feature generator, maintain patient/person/source grouping when splitting, and freeze the test set before model selection. Compare against a simple single-modality baseline and record feature extraction cost.

A real dataset needs its own data card, rights/consent documentation when applicable, access rules, exclusions, version, and review. Do not edit this card to imply the synthetic fixture was collected from students.
