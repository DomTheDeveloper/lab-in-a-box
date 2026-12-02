# Reference data card: Virtual research engagement

**Maintainer:** Dom the Developer\
**Version:** 1.0\
**Classification:** Public synthetic teaching fixture; no real persons or institutional records.

## Origin and license

Seeded ordinal starting scores and bounded changes, two predetermined missing post responses, seeded activity counts/attendance, and paired noisy ordinal artifact ratings. No student records are used.

The fixture is original project material distributed under the repository license. There are no third-party dataset downloads, images, student submissions, consent records, private messages, or identifying details.

## Scope and size

24 synthetic participants in six pods of four, eight weeks of activity (192 rows), 22 complete survey pairs, two missing post responses, and 18 double-rated artifacts.

## Schema

`participants`: synthetic participant/pod IDs, confidence/belonging pre/post, synthetic marker. `weekly_activity`: week, contributions, peer_reviews, meeting_attended. `artifact_ratings`: synthetic artifact ID, rater_a, rater_b. `survey_scale` labels the items unvalidated.

## Collection and preprocessing

No data was collected from people. Calling `run_pod("engagement", seed)` regenerates the fixture locally. Use the same 22 complete cases for both survey phases; do not impute missing post responses. Activity uses all 24 synthetic participants. Compute per-pod average changes and an equal-weight mean across pods. No independent-student significance test is run.

## Quality and missingness

Check denominators: survey pairs 22, activity cohort 24, pods six, rated artifacts 18. Inspect pod-specific change and missing-response patterns. Kappa can be undefined if ratings have no variation; do not replace undefined agreement with a perfect score.

## Permitted interpretation

Every survey/activity/rating record is fabricated for demonstration. Pre/post change is not causal evidence, and six pods are a feasibility cohort rather than a powered efficacy trial. Unweighted kappa ignores the distance between ordinal categories.

Synthetic identifiers use the `SYN-` prefix. These values must never be joined to actual student identities. Distinguish simulator assumptions from measured properties when publishing a demonstration.

## Reproducibility and retention

The complete input is included in each result under `dataset`; `dataset_digest` is SHA-256 of UTF-8 canonical JSON using sorted keys and compact separators. Keep the seed and source version with the exported data. Synthetic fixtures can be regenerated; private real-study retention must follow its separately approved management plan.

## Replacing this fixture

Use the study protocol to finalize justified survey instruments, analysis units, consent, access control, and a prespecified analysis plan. Replace this fixture only with appropriately governed data. Keep identifiable records and free-text diaries outside public Git; publish aggregate results after review.

A real dataset needs its own data card, rights/consent documentation when applicable, access rules, exclusions, version, and review. Do not edit this card to imply the synthetic fixture was collected from students.
