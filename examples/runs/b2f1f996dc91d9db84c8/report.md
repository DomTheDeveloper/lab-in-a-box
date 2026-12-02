# Synthetic feature fusion

**Synthetic demonstration — no student study results.**

Run: `b2f1f996dc91d9db84c8` · Seed: 42 · Dataset SHA-256: `1d3057aa7b4cc2cd076fa744036e5b91fd8cb8e8570b71fd840f45f8214dd870`

Does combining text with simulated visual measurements improve this synthetic classifier?

## Results

| Model | Metric | Value |
| --- | --- | ---: |
| Text-only nearest centroid | accuracy | 0.7555555555555555 |
| Text-only nearest centroid | macro_precision | 0.7555555555555555 |
| Text-only nearest centroid | macro_recall | 0.7555555555555555 |
| Text-only nearest centroid | macro_f1 | 0.7555555555555555 |
| Text-only nearest centroid | sample_count | 45 |
| Text-only nearest centroid | training_count | 90 |
| Text-only nearest centroid | test_count | 45 |
| Text-only nearest centroid | external_api_calls | 0 |
| Text-only nearest centroid | api_cost_usd | 0.0 |
| Simulated visual nearest centroid | accuracy | 0.8444444444444444 |
| Simulated visual nearest centroid | macro_precision | 0.8504594820384295 |
| Simulated visual nearest centroid | macro_recall | 0.8444444444444444 |
| Simulated visual nearest centroid | macro_f1 | 0.8398818020183808 |
| Simulated visual nearest centroid | sample_count | 45 |
| Simulated visual nearest centroid | training_count | 90 |
| Simulated visual nearest centroid | test_count | 45 |
| Simulated visual nearest centroid | external_api_calls | 0 |
| Simulated visual nearest centroid | api_cost_usd | 0.0 |
| Text + simulated visual fusion | accuracy | 0.8666666666666667 |
| Text + simulated visual fusion | macro_precision | 0.8684766214177979 |
| Text + simulated visual fusion | macro_recall | 0.8666666666666667 |
| Text + simulated visual fusion | macro_f1 | 0.8648809523809524 |
| Text + simulated visual fusion | sample_count | 45 |
| Text + simulated visual fusion | training_count | 90 |
| Text + simulated visual fusion | test_count | 45 |
| Text + simulated visual fusion | external_api_calls | 0 |
| Text + simulated visual fusion | api_cost_usd | 0.0 |

## Interpretation limits

- Visual features are generated numbers, not measurements from real images.
- The data generator deliberately gives both modalities information; gains reflect its assumptions.
- A single synthetic train/test split cannot establish generalization or real-world multimodal performance.

Local elapsed time is a single environment-specific observation, not an API/provider benchmark.

By Dom the Developer.
