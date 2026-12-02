# Evaluation methods for the reference pods

The six reference experiments make the end-to-end workflow inspectable. They use synthetic inputs and simple baselines, so their outputs validate implementation behavior rather than production AI or educational effectiveness.

## Match the metric to the question

| Pod | Question family | Appropriate evidence | Main limitation to report |
| --- | --- | --- | --- |
| `llm-evaluation` | How reliably are labeled outputs evaluated? | Classification/error counts, ratings, latency and recorded token costs | Synthetic or canned output is not a benchmark of an actual LLM |
| `retrieval` | Does a retrieval rule return relevant items? | Ranked results, fixed query relevance labels and retrieval metrics | Tiny synthetic corpora do not establish real retrieval quality |
| `multimodal` | Does combining feature sources change classification? | Fixed splits, single-modality baselines, fusion result and errors | Generated features are not real images/audio or production multimodal models |
| `hci` | How do interface/task conditions differ? | Task completion, errors and durations under defined conditions | Simulated sessions are not observed human usability evidence |
| `data-curation` | Can quality rules detect known data problems? | Duplicate/missing/invalid counts and explicit transformation audit | Rules can miss contextual or semantic defects |
| `engagement` | Can cohort data be validated and summarized? | Paired records, missingness, pod-aware descriptive summaries | Synthetic change does not show student improvement |

Read the exact metric names and definitions emitted by the implementation; do not rename a metric in a report without preserving its calculation.

## Classification and latency

For classification, report the number correct and total evaluated; expose class counts and a confusion matrix where relevant. Accuracy alone can hide poor minority-class performance. State how unknown labels, abstentions and invalid outputs are handled before analysis. Use per-class measures only when their denominators are defined.

For latency, identify the timed boundary, unit, environment, warm-up policy and number of repetitions. A duration column in synthetic input is **simulated latency**, not a measured benchmark. Separate model/service time from network and preprocessing time. Do not compare times measured on materially different hardware as if they were controlled.

## Cost

Record input/output token counts and the explicit price assumptions. The evaluate command accepts price parameters:

```bash
python -m labbox evaluate --input data/examples/predictions.csv --output workspace/prediction-report.json --input-price 0 --output-price 0
```

Both price arguments use **USD per million tokens**. Zero prices describe the local reference example, not a universal provider price. A calculated cost estimate is not a bill and does not authorize spending. Record actual approved charges separately in the fiscal ledger.

## Experimental control

Use a fixed input version and a declared split. Never tune on final evaluation examples. Keep the baseline and candidate on the same input and metric implementation. Change one main factor at a time for an interpretable comparison. Record random seeds, environment, exact command and failure cases. If many variants are explored, distinguish exploratory selection from the frozen final evaluation.

## Human evaluation

Use the [error taxonomy](../templates/error-taxonomy.md), [artifact rubric](../templates/artifact-rubric.md) and [two-rater workflow](../templates/rating-workflow.md). Blind raters to method labels when practical. Keep original ratings before discussion. A consensus score is useful for a final decision but cannot replace independent agreement evidence.

```bash
python -m labbox ratings --input data/examples/ratings.csv --output workspace/ratings-report.json
```

The CSV uses `artifact_id,rater_id,criterion,score,data_kind`, exactly two raters and integer scores 0–3. Missing pairs are counted/excluded; undefined kappa stays null. Human ratings require a real determination record with scope `artifact-ratings`, passed with `--approval`, and a private output path.

Use real human subjects only under the reviewed protocol. A colleague checking that a synthetic reference runs is a software reproducibility review; a systematically collected study of that person's behavior may require institutional review depending on purpose and design.

## Failure analysis

Classify each failure using a stable taxonomy, retain the example ID and describe whether it changes the conclusion. Report unsupported, ambiguous and out-of-scope cases separately. Select examples by a declared rule or describe them as illustrative; do not imply handpicked examples estimate failure prevalence.

## Release evidence

A final artifact should include its question, baseline, dataset/model cards, experiment plan, exact environment/command, input/configuration hashes, complete results, limitations and independent reproduction record. The [experiment plan](../templates/experiment-plan.md) provides a compact starting point.
