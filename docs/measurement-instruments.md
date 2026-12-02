# Measurement instruments and data dictionary

These original project instruments operationalize recovered proposal aims. They are not represented as validated scales. Freeze wording, versions and windows before collecting actual study data. Use the institutionally reviewed consent and collection route.

## Core pre/post survey

Use the same wording at both timepoints. Explain that responses are optional, private and unrelated to grades or employment. A skipped response is missing, not zero.

| Field | Question or definition | Allowed value |
| --- | --- | --- |
| confidence | How confident are you that you can carry out a small, reproducible AI or computing research experiment? | 1 Not at all confident; 2 Slightly; 3 Moderately; 4 Very; 5 Extremely |
| belonging | How strongly do you feel that you belong in a computing research team? | 1 Not at all; 2 Slightly; 3 Moderately; 4 Very strongly; 5 Extremely strongly |
| contributions | Over the past 14 days, how many substantive research contributions did you complete? Use the definition below and count each once. | Nonnegative integer |

A contribution may be implementation, data annotation/curation, analysis, review, writing, accessibility, facilitation or reproduction. A single task with several commits is one contribution. The count is a rough process measure and should be interpreted with activity type and workload context.

For a newly formed pod, baseline can contain zero or prior research activity; explicitly state the reference context in the survey. Changing the context between pre and post invalidates a simple like-for-like comparison.

## Import schema

The `study` command accepts this exact header:

```csv
participant_id,pod_id,timepoint,confidence,belonging,contributions,data_kind
SYN-001,pod-01,pre,3,3,1,synthetic
SYN-001,pod-01,post,4,4,3,synthetic
```

| Column | Rules | Privacy notes |
| --- | --- | --- |
| participant_id | Stable coded ID; one row per ID and timepoint | No names, emails, student IDs or reversible name encoding |
| pod_id | Stable assigned pod identifier | Small pods can still enable re-identification |
| timepoint | `pre` or `post` | Do not infer from file order |
| confidence | Integer 1–5 when observed | No zero placeholder |
| belonging | Integer 1–5 when observed | Do not combine with confidence as a total scale |
| contributions | Nonnegative integer when observed | Count the same 14-day window definition |
| data_kind | `synthetic` or `human` | Never relabel human records as synthetic to use public export |

Use the CLI's validation rules for import. If optional survey answers are missing and cannot be represented in the strict import schema, preserve them in the private source record, document exclusions in the analysis log and create an import containing only valid observed values; never silently drop or fabricate responses. Report counts of excluded records and the missing fields. Preserve a reproducible transformation script in private storage if real data require one.

Synthetic demonstration:

```bash
python -m labbox study --input data/examples/engagement.csv --output workspace/study-report.json --seed 42
```

Human input requires an actual reviewed protocol and a private approval record passed through the command's `--approval` option. The record is a local process guard; it does not establish ethical approval. Consult `python -m labbox study --help` and the repository's approval example for the supported schema. Keep human output private.

## Weekly diary

Use [weekly-diary.md](../templates/weekly-diary.md). Ask four brief questions: what moved forward, what blocked progress, whether the participation route worked, and what should change next week. Make sensitive free-text responses optional and instruct participants not to identify other people. Use a minimal coding scheme: setup/tooling, research-method, coordination, access, workload, support or other. Preserve ambiguity rather than assigning a meaning that is not supported.

## Usability/think-aloud task

Use a non-sensitive synthetic task: find a pod's input, reproduce its run and explain one output. Ask a participant to describe what they are looking for; do not teach during a timed task except to prevent harm or resolve a stop condition. Record task completion, errors, requests for help and approximate time using the same start/stop definition. If the protocol does not authorize recording, take de-identified notes only. Record intervention and prior familiarity.

## Artifact and rater measures

The [artifact rubric](../templates/artifact-rubric.md) uses anchored 0–3 ratings for six dimensions. Independent raters score the same frozen artifact version before discussion. The [rating workflow](../templates/rating-workflow.md) defines calibration, agreement and adjudication. Agreement after consensus is not inter-rater reliability.

## Participation analytics

Collect only the approved minimum. Prefer student-confirmed contribution records and pod-level summaries over message contents, screen recordings or surveillance-style telemetry. Do not scrape private chats or infer individual effort from online status. Distinguish a missing log from zero participation.
