# Reference data card: Grounded answer evaluation

**Maintainer:** Dom the Developer\
**Version:** 1.0\
**Classification:** Public synthetic teaching fixture; no real persons or institutional records.

## Origin and license

Eight fictional Sequoia Campus facts and 24 original questions are authored in the runner. No statement is a National University policy. Seed controls order only.

The fixture is original project material distributed under the repository license. There are no third-party dataset downloads, images, student submissions, consent records, private messages, or identifying details.

## Scope and size

24 authored questions: 16 answerable, eight with no supplied answer; eight fictional-campus source facts.

## Schema

`facts`: id, topic, lexical terms, answer, original text. `questions`: synthetic question id, question, gold fact id or null, expected answer. `abstention_answer`: exact sentinel used for abstentions.

## Collection and preprocessing

No data was collected from people. Calling `run_pod("llm-evaluation", seed)` regenerates the fixture locally. No training is required. The seed permutes the fixed questions. The difficult paraphrases and unknown questions are retained so that keyword extraction is visibly imperfect.

## Quality and missingness

Inspect `gold_fact_id`, `expected_answer`, each predicted answer, `source_id`, `abstained`, and correctness. Separate retrieval failure, unsupported question, wrong-topic answer, and acceptable paraphrase before discussing changes.

## Permitted interpretation

This is an evaluation-harness demonstration, not an LLM benchmark. It does not test adversarial attacks, unsafe generation, or model alignment.

Synthetic identifiers use the `SYN-` prefix. These values must never be joined to actual student identities. Distinguish simulator assumptions from measured properties when publishing a demonstration.

## Reproducibility and retention

The complete input is included in each result under `dataset`; `dataset_digest` is SHA-256 of UTF-8 canonical JSON using sorted keys and compact separators. Keep the seed and source version with the exported data. Synthetic fixtures can be regenerated; private real-study retention must follow its separately approved management plan.

## Replacing this fixture

Replace only the candidate-response production step with a documented model or a separately prepared response file, preserve the frozen questions, record model/version/prompt and measured token cost, and score the same gold answers. Keep API credentials outside Git. Extend questions before evaluating rather than tuning on held-out answers.

A real dataset needs its own data card, rights/consent documentation when applicable, access rules, exclusions, version, and review. Do not edit this card to imply the synthetic fixture was collected from students.
