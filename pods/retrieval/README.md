# Evidence retrieval

**Reference pod · synthetic demonstration · by Dom the Developer**

## Research question

How does BM25 compare with token overlap on a small, fully inspectable corpus?

## Run it

From the repository root, with Python 3.11 or later:

```bash
python -m labbox run --pod retrieval --seed 42 --workspace workspace
```

The runner requires no API key, paid service, downloaded dataset, or third-party Python package. The CLI records the run and its artifacts in the selected workspace. Read the root README for the dashboard, full demonstration, and export commands. `config.json` is a portable reference manifest; the command above passes its pod and seed explicitly.

## Dataset and unit of analysis

14 original fictional/research-practice documents and 14 labeled queries, including multi-document relevance judgments.

## Method

Unique-token overlap and BM25 with fixed k1=1.5 and b=0.75. Both use the same lowercase alphanumeric tokenizer and stop-word list. Ties use document ID.

This is a corpus-search evaluation, not supervised training. The seed alters irrelevant filler length and query order. Relevance judgments remain fixed. All documents are ranked for every query.

## Outcomes and definitions

MRR is the average reciprocal rank of the first relevant result; a miss scores zero. Recall@3 averages the fraction of relevant documents retrieved in the first three positions. Top-1 accuracy counts queries whose first result is relevant.

## Inspect the evidence

Read the full ranked document IDs and scores for every query. For multi-document questions, a first relevant hit can coexist with incomplete recall. Inspect length effects and rare-term weighting instead of reporting only aggregate MRR.

The full result contains input data, a SHA-256 digest of its canonical JSON, model/condition identifiers, per-example outputs, aggregate metrics, seed, method, and explicit limitations. Runner-level metadata adds execution environment and timing. External API calls and API costs are zero; local timing is not a hosted-model latency benchmark.

## Student activity

1. Run the fixture and explain the unit of analysis and each denominator.
2. Inspect at least three individual outputs, including a failure or missing-value case where present.
3. Form one falsifiable question about a change to the method or data.
4. Register the change, baseline, seed set, and primary metric before running it.
5. Preserve the original baseline and report all prespecified runs, including null or worse results.
6. Complete the model/data cards, contribute a reproducibility review, and prepare a poster or demo that states its limitations.

## Extension to a real research pod

Create a new, separately reviewed relevance set and compare a new retriever against the same two baselines. Prespecify k and scoring. With real documents, record rights, redactions, corpus version, and relevance adjudication before importing.

## Interpretation boundary

The fixture is intentionally small and lexical. Its results do not establish semantic search quality or search performance on institutional documents.

No output from this starter is evidence that a National University student study has occurred. Human-participant collection, identifiable data, approvals, and paid expenditures are operational responsibilities documented in the project handbook.

## Pod deliverable checklist

- Reproducible run with source/configuration/data hashes and original outputs.
- Baseline comparison with documented metric denominators and failures.
- Completed [model card](model-card.md) and [data card](data-card.md).
- Written limitations and a clearly labeled synthetic or approved-data status.
- A concise poster, demo, or report with contribution attribution and review record.

Implementation: [experiments.py](../../labbox/experiments.py); metric definitions: [metrics.py](../../labbox/metrics.py).
