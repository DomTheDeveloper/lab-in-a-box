# Two-rater workflow

Freeze artifacts, rubric, criterion IDs and review set. Use exactly two independent raters per comparison. Give both the same evidence; obscure method labels when feasible. Calibrate on a separate practice artifact, resolve anchor interpretations, then freeze instructions before evaluation.

## Record independently

```csv
artifact_id,rater_id,criterion,score,data_kind
SYN-A01,R1,reproducibility,2,synthetic
SYN-A01,R2,reproducibility,3,synthetic
```

Scores are integers 0–3. Use pseudonymous IDs and `synthetic` or `human` data kind. One score per artifact/rater/criterion. Preserve unavailable ratings in notes; do not encode them as zero or duplicate a rater.

```bash
python -m labbox ratings --input data/examples/ratings.csv --output workspace/ratings-report.json
```

Human inputs require `--approval private/approval.json` with actual scope `artifact-ratings` and private output. See [data instructions](../data/README.md) for the exact approval-record schema. A local guard does not authenticate institutional authorization; never relabel human data synthetic.

## Interpret

Exact agreement is identical-score pairs divided by matched valid pairs. Unweighted Cohen's kappa is `(observed agreement - expected agreement) / (1 - expected agreement)`, with expected agreement derived from marginal score proportions. A zero denominator gives undefined/null kappa, not automatically one.

Missing pairs are counted and excluded. Report artifacts, criteria and pair counts. Show per-dimension disagreement and absolute score differences because the rubric is ordinal. Small-sample kappa does not establish universal reliability; category prevalence matters.

## Adjudicate afterward

Freeze independent scores and compute agreement before discussion. Record consensus separately with rationale and date; never overwrite originals or calculate reliability from consensus. Release-blocking governance issues remain separate from quality scores. Archive notes and decisions in the appropriate data class; human ratings stay private by default.
