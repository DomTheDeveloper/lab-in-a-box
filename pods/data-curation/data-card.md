# Reference data card: Auditable data curation

**Maintainer:** Dom the Developer\
**Version:** 1.0\
**Classification:** Public synthetic teaching fixture; no real persons or institutional records.

## Origin and license

Original 60-row seeded sensor fixture; defects are deliberately injected at documented indexes before shuffling. IDs are SYN-SENSOR-NNN. No personal or institutional data appears.

The fixture is original project material distributed under the repository license. There are no third-party dataset downloads, images, student submissions, consent records, private messages, or identifying details.

## Scope and size

66 input rows made from 60 original synthetic sensor records and six inserted duplicates, with missing values, out-of-range readings, invalid categories, and numeric strings.

## Schema

Input `raw_records`: sample_id, temperature_c, category. Schema records accepted values. Output artifacts include cleaned records and audit rows: source_row, sample_id, action, reason; rule version 1.0.

## Collection and preprocessing

No data was collected from people. Calling `run_pod("data-curation", seed)` regenerates the fixture locally. Validate sample ID syntax, coerce numeric strings, reject non-finite/out-of-range temperatures, require a known category, then retain the first valid row for each sample ID. Every input row gets exactly one audit decision.

## Quality and missingness

Join the audit log to the original source-row index. Review every drop reason and normalization. Confirm retained IDs are unique, temperatures are finite and in [-20,60], and no source row disappears without a logged decision.

## Permitted interpretation

The curated output meets its programmed rules by construction. First-valid deduplication is a teaching policy; it may be inappropriate for real conflicting observations.

Synthetic identifiers use the `SYN-` prefix. These values must never be joined to actual student identities. Distinguish simulator assumptions from measured properties when publishing a demonstration.

## Reproducibility and retention

The complete input is included in each result under `dataset`; `dataset_digest` is SHA-256 of UTF-8 canonical JSON using sorted keys and compact separators. Keep the seed and source version with the exported data. Synthetic fixtures can be regenerated; private real-study retention must follow its separately approved management plan.

## Replacing this fixture

Add a documented real-domain schema and provenance requirements. Review whether dropping invalid rows disproportionately removes a subgroup or class. Define a conflict-resolution policy for duplicate IDs and compare downstream results before asserting that cleaning helps a model.

A real dataset needs its own data card, rights/consent documentation when applicable, access rules, exclusions, version, and review. Do not edit this card to imply the synthetic fixture was collected from students.
