# Model / method card

**Template.** Identify the actual method and version before publication. A deterministic rule or canned-response baseline should be called that; do not describe it as a trained LLM.

| Field | Required content |
| --- | --- |
| Name/version/owner | Exact identifier, commit and approved contact |
| Method type | Rules, retrieval, trained model, external service or other |
| Intended use | Research question and permitted context |
| Excluded use | Unsupported populations/tasks and consequential uses |
| Inputs/outputs | Schema, units, required preprocessing and error behavior |
| Training | Data/procedure/version, or “not trained” when accurate |
| Evaluation | Dataset provenance/split, metrics, sample sizes and failures |
| Human review | Rating procedure, independent agreement and limitations |
| Resources | Environment, actual/simulated latency distinction and cost assumptions |
| Data/rights | License, permitted uses, privacy and publication status |
| Limitations | Distribution shifts, known failures, missing tests and uncertainty |

## Interpretation

Explain what the result demonstrates and what it does not. Synthetic results do not establish production performance. An external model's identity/version and provider conditions must be recorded when used. Include evaluation command and hashes, AI assistance disclosure, review date and maintenance owner.
