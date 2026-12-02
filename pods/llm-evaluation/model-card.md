# Reference model and analysis card: Grounded answer evaluation

**Maintainer:** Dom the Developer\
**Version:** 1.0\
**Status:** Completed synthetic reference; no deployment or human-study effectiveness claim.

## Purpose and intended users

This reference gives student researchers and mentors an inspectable baseline for the question: How do answer accuracy, abstention, and source support differ between two local QA baselines?

## System definition

A topic-only scripted answerer and a lexical extractive answerer. The latter links each answer to its selected fact and abstains when no topic-plus-keyword match is found.

## Data and fitting

24 authored questions: 16 answerable, eight with no supplied answer; eight fictional-campus source facts.

No training is required. The seed permutes the fixed questions. The difficult paraphrases and unknown questions are retained so that keyword extraction is visibly imperfect.

## Evaluation

Exact answer accuracy over all questions; answerable-only accuracy; abstention recall among unanswerable questions; incorrect-answer fraction among non-abstentions; citation coverage among non-abstentions. A citation can be present on a wrong answer.

Run the command in [README.md](README.md) to obtain the current seed-specific values. The machine-readable result is the authoritative evidence; this card does not freeze a result across seeds. Every model/condition exports per-example predictions or observations so aggregates can be checked independently.

## Resources

Python standard library only; CPU execution; no external service calls or paid API use. Timing is measured by the outer runner, and it covers this small local reference workload. Local resource consumption is not literally zero, even though paid API expenditure is zero.

## Limitations and appropriate interpretation

This is an evaluation-harness demonstration, not an LLM benchmark. It does not test adversarial attacks, unsafe generation, or model alignment.

Inspect `gold_fact_id`, `expected_answer`, each predicted answer, `source_id`, `abstained`, and correctness. Separate retrieval failure, unsupported question, wrong-topic answer, and acceptable paraphrase before discussing changes.

## Oversight and extension

A mentor reviews assumptions, leakage, exclusions, denominators, and error cases before a student claims a result. An institution determines whether a proposed human-participant extension may proceed. Updating model behavior requires a new run and a contribution/review record. Never present a scripted or synthetic baseline as an evaluated commercial model.

## Reproduction

Implementation: `labbox/experiments.py`, runner `llm-evaluation`. Seed 42 is the reference default; preserve the chosen seed, exported dataset, dataset hash, source hash, and environment record with each report. Review the [data card](data-card.md) for provenance.
