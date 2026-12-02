# Analysis plan and interpretation rules

**Plan status:** new operational design, version 1.0. Freeze this file and the instrument versions before viewing real outcome summaries. Record deviations separately. The bundled data are synthetic and support software validation only.

## Data validation

Check the expected columns, allowed values and provenance labels. Reject duplicate participant/timepoint records, invalid scale values and inconsistent pod membership. Do not treat invalid values as missing without a documented correction. Keep an untouched source copy and a change log in approved private storage.

Before computing paired changes, show the number of records, unique participants, pods, pre records, post records and complete pairs. A participant with only one timepoint contributes to the appropriate marginal descriptive summary but not to paired change. If strict import excludes missing-item records, retain and report those exclusions from the private preparation log.

## Primary feasibility summary

For each started pod, record whether an independent person reproduced its frozen artifact. Report successes divided by all started pods, plus the count of missing or unattempted reviews. With six pods, give exact counts such as 5/6 rather than implying precision from a long decimal percentage. Present artifact completion and reproduction separately.

Record time to first valid run, total mentor hours and approved actual cost as operational measures. Missing expense records do not mean zero spending. Planned costs are not actual costs.

## Pre/post summaries

For confidence and belonging, report each 1–5 distribution, valid count, mean and median where available. For complete pairs define change as `post - pre`; the possible change is −4 to +4. Report the paired mean/median and numbers improved, unchanged and decreased. Do not pool confidence and belonging into one score.

For contributions, report observed counts using the same reference window and show median/range or another robust summary. Counts do not directly measure research quality, engagement or belonging.

## Pod clustering and uncertainty

Students in a pod share mentors, tasks and conditions; do not pretend they are independent replications of the entire intervention. The implemented study command uses a **pod-cluster bootstrap** for descriptive uncertainty: resample pods, retain complete paired observations within selected pods, and recompute the participant-weighted mean change. Record the seed and implementation settings from the output.

A bootstrap interval with only four to six pods can be unstable and does not remedy nonrandom selection, ordinal single-item measurement, dropout or confounding. Treat it as an exploratory description. If only one pod contributes, no meaningful between-pod uncertainty can be estimated. Zero variation is not proof of no uncertainty outside the sample. Do not call a bootstrap interval a guarantee or interpret whether it crosses zero as a prespecified efficacy test.

## Artifact ratings and agreement

Use independently assigned ratings from [rating-workflow.md](../templates/rating-workflow.md). Report exact agreement per dimension and the distribution of disagreements. Cohen's kappa may be reported for nominal category agreement when both raters have valid paired scores; undefined cases remain undefined. The 0–3 rubric is ordinal, so also show absolute rating differences rather than implying equal score intervals solve the measurement problem.

Keep original ratings and adjudicated ratings separate. Aggregate artifact scores may describe the completed artifacts; six artifacts do not justify subgroup significance claims.

## Qualitative analysis

Two reviewers first read a small common sample of diary or task notes, agree on code definitions and then code independently. Use the error taxonomy as a starting point but retain new codes when evidence requires them. Resolve disagreements with an audit note. Report recurring barriers and contrasting cases. A count of coded comments is not a prevalence estimate when responses are optional.

Quote actual participants only with the reviewed permission and after removing identifying details. Do not publish raw diary text by default, even when names have been removed.

## Privacy and export

The default minimum-cell setting is five for applicable human summaries. Suppressing a small cell does not by itself prevent inference through totals, linked tables, rare traits or quotations. Do not publish per-pod human summaries when pods contain three or four students. Avoid overlapping tables that reconstruct a suppressed value.

The public export command is for synthetic demonstration outputs. Human study reports stay private. Any later publication of reviewed human aggregates requires a separate disclosure review, recorded authorization and a careful check of the actual output; an `approved` flag alone is not sufficient.

## Permitted claims

Supported after actual observation: “Five of six started pods produced artifacts that an independent reviewer reproduced under the documented environment.” Supported from the demonstration now: “The software generates and analyzes a synthetic six-pod dataset.”

Unsupported from this design: “The kit caused higher research confidence,” “the intervention is proven effective,” “the survey is validated,” or “these synthetic results demonstrate NU student improvement.”

## Reproduction and reporting

Save input/configuration hashes, software commit, seed, environment and command. Preserve unrounded machine output; round only the narrative presentation. Use the [evaluation memo](../templates/evaluation-memo.md), state every denominator and include deviations, missingness, limitations and alternative explanations. A null or unfavorable outcome is a valid finding.
