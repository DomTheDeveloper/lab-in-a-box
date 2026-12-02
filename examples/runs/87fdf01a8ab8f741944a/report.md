# Grounded answer evaluation

**Synthetic demonstration — no student study results.**

Run: `87fdf01a8ab8f741944a` · Seed: 42 · Dataset SHA-256: `d63d462f328655bffe5ee18d892307abc66238e6cd4cd96f4bff8a6d906b1f41`

How do answer accuracy, abstention, and source support differ between two local QA baselines?

## Results

| Model | Metric | Value |
| --- | --- | ---: |
| Topic-only scripted baseline | accuracy | 0.5 |
| Topic-only scripted baseline | answerable_accuracy | 0.75 |
| Topic-only scripted baseline | abstention_recall | 0 |
| Topic-only scripted baseline | incorrect_answer_rate | 0.5 |
| Topic-only scripted baseline | citation_coverage | 0 |
| Topic-only scripted baseline | sample_count | 24 |
| Topic-only scripted baseline | external_api_calls | 0 |
| Topic-only scripted baseline | api_cost_usd | 0.0 |
| Lexical extractive baseline | accuracy | 0.8333333333333334 |
| Lexical extractive baseline | answerable_accuracy | 0.875 |
| Lexical extractive baseline | abstention_recall | 0.75 |
| Lexical extractive baseline | incorrect_answer_rate | 0.125 |
| Lexical extractive baseline | citation_coverage | 1 |
| Lexical extractive baseline | sample_count | 24 |
| Lexical extractive baseline | external_api_calls | 0 |
| Lexical extractive baseline | api_cost_usd | 0.0 |

## Interpretation limits

- No LLM, pretrained model, API, or generated natural-language model response is used.
- These fictional questions are a transparent harness fixture, not a realistic language benchmark.
- Lexical overlap can answer an unanswerable question incorrectly; a citation alone does not prove relevance.
- Exact matching treats paraphrases as different answers. Review error categories before interpreting accuracy.

Local elapsed time is a single environment-specific observation, not an API/provider benchmark.

By Dom the Developer.
