# Reference data card: Usability measurement

**Maintainer:** Dom the Developer\
**Version:** 1.0\
**Classification:** Public synthetic teaching fixture; no real persons or institutional records.

## Origin and license

Seeded difficulty multipliers, Gaussian timings/errors, Bernoulli completions, and alternating order. No real participant or application telemetry is used.

The fixture is original project material distributed under the repository license. There are no third-party dataset downloads, images, student submissions, consent records, private messages, or identifying details.

## Scope and size

24 simulated participants, each attempting one synthetic submission task in both baseline and guided conditions (48 trials).

## Schema

`trials`: synthetic participant id, condition, task id, order, completion seconds, completed boolean, and error count. `simulation_parameters` records the central timing and completion probabilities.

## Collection and preprocessing

No data was collected from people. Calling `run_pod("hci", seed)` regenerates the fixture locally. Order alternates across participants: 12 receive guided first and 12 baseline first. The generator shares a participant difficulty multiplier across both conditions and includes a small second-attempt practice effect. All trial times, including incomplete attempts, are retained.

## Quality and missingness

Check one record per condition per participant, both order positions, and incomplete attempts. Inspect completion alongside timing; a shorter failed attempt is not necessarily better usability. Read the simulation parameters before interpreting the direction of change.

## Permitted interpretation

The generator assumes baseline mean time 96 seconds versus 78 for guided and completion probabilities 0.75 versus 0.88. An apparent benefit is an input assumption, not an empirical discovery.

Synthetic identifiers use the `SYN-` prefix. These values must never be joined to actual student identities. Distinguish simulator assumptions from measured properties when publishing a demonstration.

## Reproducibility and retention

The complete input is included in each result under `dataset`; `dataset_digest` is SHA-256 of UTF-8 canonical JSON using sorted keys and compact separators. Keep the seed and source version with the exported data. Synthetic fixtures can be regenerated; private real-study retention must follow its separately approved management plan.

## Replacing this fixture

Prepare task scripts and think-aloud/diary instruments, obtain the applicable institutional determination, pilot the procedure, and collect consented data outside this public repository. Prespecify primary outcomes, counterbalancing, handling of failures, and the unit of resampling before replacing the fixture.

A real dataset needs its own data card, rights/consent documentation when applicable, access rules, exclusions, version, and review. Do not edit this card to imply the synthetic fixture was collected from students.
