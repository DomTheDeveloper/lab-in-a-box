# Auditable data curation

**Synthetic demonstration — no student study results.**

Run: `1b46189f74867e40f01f` · Seed: 42 · Dataset SHA-256: `edd3ae51a3b7ea20b4ea86946a4040bea160c3fc99345561a6faca580e252da2`

Which quality defects are removed by explicit, logged validation rules?

## Results

| Model | Metric | Value |
| --- | --- | ---: |
| Raw synthetic records | row_count | 66 |
| Raw synthetic records | valid_fraction | 0.8939393939393939 |
| Raw synthetic records | unique_fraction | 0.9090909090909091 |
| Raw synthetic records | completeness | 0.9848484848484849 |
| Raw synthetic records | duplicate_count | 6 |
| Raw synthetic records | retention_fraction | 1.0 |
| Raw synthetic records | external_api_calls | 0 |
| Raw synthetic records | api_cost_usd | 0.0 |
| Validated and deduplicated records | row_count | 53 |
| Validated and deduplicated records | valid_fraction | 1 |
| Validated and deduplicated records | unique_fraction | 1.0 |
| Validated and deduplicated records | completeness | 1.0 |
| Validated and deduplicated records | duplicate_count | 0 |
| Validated and deduplicated records | retention_fraction | 0.803030303030303 |
| Validated and deduplicated records | external_api_calls | 0 |
| Validated and deduplicated records | api_cost_usd | 0.0 |

## Interpretation limits

- Validity is defined by these explicit fixture rules, not by real-world sensor truth.
- Deleting invalid rows may introduce selection bias in actual data; inspect attrition before analysis.
- Deduplication retains the first valid occurrence; conflicting real duplicates require a domain policy.
- Quality improvements do not demonstrate improved downstream model accuracy.

Local elapsed time is a single environment-specific observation, not an API/provider benchmark.

By Dom the Developer.
