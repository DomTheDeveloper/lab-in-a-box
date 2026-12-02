# Grounded answer evaluation

**Reference pod · synthetic demonstration · by Dom the Developer**

## Research question

How do answer accuracy, abstention, and source support differ between two local QA baselines?

## Run it

From the repository root, with Python 3.11 or later:

```bash
python -m labbox run --pod llm-evaluation --seed 42 --workspace workspace
```

The runner requires no API key, paid service, downloaded dataset, or third-party Python package. The CLI records the run and its artifacts in the selected workspace. Read the root README for the dashboard, full demonstration, and export commands. `config.json` is a portable reference manifest; the command above passes its pod and seed explicitly.

## Dataset and unit of analysis

24 authored questions: 16 answerable, eight with no supplied answer; eight fictional-campus source facts.

## Method

A topic-only scripted answerer and a lexical extractive answerer. The latter links each answer to its selected fact and abstains when no topic-plus-keyword match is found.

No training is required. The seed permutes the fixed questions. The difficult paraphrases and unknown questions are retained so that keyword extraction is visibly imperfect.

## Outcomes and definitions

Exact answer accuracy over all questions; answerable-only accuracy; abstention recall among unanswerable questions; incorrect-answer fraction among non-abstentions; citation coverage among non-abstentions. A citation can be present on a wrong answer.

## Inspect the evidence

Inspect `gold_fact_id`, `expected_answer`, each predicted answer, `source_id`, `abstained`, and correctness. Separate retrieval failure, unsupported question, wrong-topic answer, and acceptable paraphrase before discussing changes.

The full result contains input data, a SHA-256 digest of its canonical JSON, model/condition identifiers, per-example outputs, aggregate metrics, seed, method, and explicit limitations. Runner-level metadata adds execution environment and timing. External API calls and API costs are zero; local timing is not a hosted-model latency benchmark.

## Student activity

1. Run the fixture and explain the unit of analysis and each denominator.
2. Inspect at least three individual outputs, including a failure or missing-value case where present.
3. Form one falsifiable question about a change to the method or data.
4. Register the change, baseline, seed set, and primary metric before running it.
5. Preserve the original baseline and report all prespecified runs, including null or worse results.
6. Complete the model/data cards, contribute a reproducibility review, and prepare a poster or demo that states its limitations.

## Extension to a real research pod

Replace only the candidate-response production step with a documented model or a separately prepared response file, preserve the frozen questions, record model/version/prompt and measured token cost, and score the same gold answers. Keep API credentials outside Git. Extend questions before evaluating rather than tuning on held-out answers.

## Interpretation boundary

This is an evaluation-harness demonstration, not an LLM benchmark. It does not test adversarial attacks, unsafe generation, or model alignment.

No output from this starter is evidence that a National University student study has occurred. Human-participant collection, identifiable data, approvals, and paid expenditures are operational responsibilities documented in the project handbook.

## Pod deliverable checklist

- Reproducible run with source/configuration/data hashes and original outputs.
- Baseline comparison with documented metric denominators and failures.
- Completed [model card](model-card.md) and [data card](data-card.md).
- Written limitations and a clearly labeled synthetic or approved-data status.
- A concise poster, demo, or report with contribution attribution and review record.

Implementation: [experiments.py](../../labbox/experiments.py); metric definitions: [metrics.py](../../labbox/metrics.py).
