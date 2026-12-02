# Reference data card: Evidence retrieval

**Maintainer:** Dom the Developer\
**Version:** 1.0\
**Classification:** Public synthetic teaching fixture; no real persons or institutional records.

## Origin and license

Original fictional campus/research-process text is embedded in the runner. Seed adds zero to three generic filler sentences per document and shuffles query order.

The fixture is original project material distributed under the repository license. There are no third-party dataset downloads, images, student submissions, consent records, private messages, or identifying details.

## Scope and size

14 original fictional/research-practice documents and 14 labeled queries, including multi-document relevance judgments.

## Schema

`documents`: id, title, text. `queries`: synthetic query id, query, relevant document IDs. Predictions retain the complete document ranking and numeric scores.

## Collection and preprocessing

No data was collected from people. Calling `run_pod("retrieval", seed)` regenerates the fixture locally. This is a corpus-search evaluation, not supervised training. The seed alters irrelevant filler length and query order. Relevance judgments remain fixed. All documents are ranked for every query.

## Quality and missingness

Read the full ranked document IDs and scores for every query. For multi-document questions, a first relevant hit can coexist with incomplete recall. Inspect length effects and rare-term weighting instead of reporting only aggregate MRR.

## Permitted interpretation

The fixture is intentionally small and lexical. Its results do not establish semantic search quality or search performance on institutional documents.

Synthetic identifiers use the `SYN-` prefix. These values must never be joined to actual student identities. Distinguish simulator assumptions from measured properties when publishing a demonstration.

## Reproducibility and retention

The complete input is included in each result under `dataset`; `dataset_digest` is SHA-256 of UTF-8 canonical JSON using sorted keys and compact separators. Keep the seed and source version with the exported data. Synthetic fixtures can be regenerated; private real-study retention must follow its separately approved management plan.

## Replacing this fixture

Create a new, separately reviewed relevance set and compare a new retriever against the same two baselines. Prespecify k and scoring. With real documents, record rights, redactions, corpus version, and relevance adjudication before importing.

A real dataset needs its own data card, rights/consent documentation when applicable, access rules, exclusions, version, and review. Do not edit this card to imply the synthetic fixture was collected from students.
