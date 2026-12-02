# Reference model and analysis card: Evidence retrieval

**Maintainer:** Dom the Developer\
**Version:** 1.0\
**Status:** Completed synthetic reference; no deployment or human-study effectiveness claim.

## Purpose and intended users

This reference gives student researchers and mentors an inspectable baseline for the question: How does BM25 compare with token overlap on a small, fully inspectable corpus?

## System definition

Unique-token overlap and BM25 with fixed k1=1.5 and b=0.75. Both use the same lowercase alphanumeric tokenizer and stop-word list. Ties use document ID.

## Data and fitting

14 original fictional/research-practice documents and 14 labeled queries, including multi-document relevance judgments.

This is a corpus-search evaluation, not supervised training. The seed alters irrelevant filler length and query order. Relevance judgments remain fixed. All documents are ranked for every query.

## Evaluation

MRR is the average reciprocal rank of the first relevant result; a miss scores zero. Recall@3 averages the fraction of relevant documents retrieved in the first three positions. Top-1 accuracy counts queries whose first result is relevant.

Run the command in [README.md](README.md) to obtain the current seed-specific values. The machine-readable result is the authoritative evidence; this card does not freeze a result across seeds. Every model/condition exports per-example predictions or observations so aggregates can be checked independently.

## Resources

Python standard library only; CPU execution; no external service calls or paid API use. Timing is measured by the outer runner, and it covers this small local reference workload. Local resource consumption is not literally zero, even though paid API expenditure is zero.

## Limitations and appropriate interpretation

The fixture is intentionally small and lexical. Its results do not establish semantic search quality or search performance on institutional documents.

Read the full ranked document IDs and scores for every query. For multi-document questions, a first relevant hit can coexist with incomplete recall. Inspect length effects and rare-term weighting instead of reporting only aggregate MRR.

## Oversight and extension

A mentor reviews assumptions, leakage, exclusions, denominators, and error cases before a student claims a result. An institution determines whether a proposed human-participant extension may proceed. Updating model behavior requires a new run and a contribution/review record. Never present a scripted or synthetic baseline as an evaluated commercial model.

## Reproduction

Implementation: `labbox/experiments.py`, runner `retrieval`. Seed 42 is the reference default; preserve the chosen seed, exported dataset, dataset hash, source hash, and environment record with each report. Review the [data card](data-card.md) for provenance.
