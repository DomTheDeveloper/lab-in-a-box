# Evidence retrieval

**Synthetic demonstration — no student study results.**

Run: `f7a862c5a8c0ca7b3f3e` · Seed: 42 · Dataset SHA-256: `92ec82ead14ad57b6d0e16d9b68a3f4595c9a24800f68218de53655bf8839c3f`

How does BM25 compare with token overlap on a small, fully inspectable corpus?

## Results

| Model | Metric | Value |
| --- | --- | ---: |
| Token-overlap baseline | mrr | 1.0 |
| Token-overlap baseline | recall_at_3 | 1.0 |
| Token-overlap baseline | top1_accuracy | 1 |
| Token-overlap baseline | query_count | 14 |
| Token-overlap baseline | document_count | 14 |
| Token-overlap baseline | external_api_calls | 0 |
| Token-overlap baseline | api_cost_usd | 0.0 |
| BM25 baseline | mrr | 1.0 |
| BM25 baseline | recall_at_3 | 1.0 |
| BM25 baseline | top1_accuracy | 1 |
| BM25 baseline | query_count | 14 |
| BM25 baseline | document_count | 14 |
| BM25 baseline | external_api_calls | 0 |
| BM25 baseline | api_cost_usd | 0.0 |

## Interpretation limits

- Relevance labels and documents are hand-authored synthetic fixtures.
- The small lexical corpus cannot establish performance on semantic or real university search.
- Parameters are fixed in advance; no test-query tuning or pretrained embeddings are used.

Local elapsed time is a single environment-specific observation, not an API/provider benchmark.

By Dom the Developer.
