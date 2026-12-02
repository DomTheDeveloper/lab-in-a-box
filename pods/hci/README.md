# Usability measurement

**Reference pod · synthetic demonstration · by Dom the Developer**

## Research question

What do paired task-completion summaries reveal in a simulated interface comparison?

## Run it

From the repository root, with Python 3.11 or later:

```bash
python -m labbox run --pod hci --seed 42 --workspace workspace
```

The runner requires no API key, paid service, downloaded dataset, or third-party Python package. The CLI records the run and its artifacts in the selected workspace. Read the root README for the dashboard, full demonstration, and export commands. `config.json` is a portable reference manifest; the command above passes its pod and seed explicitly.

## Dataset and unit of analysis

24 simulated participants, each attempting one synthetic submission task in both baseline and guided conditions (48 trials).

## Method

Descriptive task summaries for two simulated interface conditions. There is no learned model and no actual interface/user evaluation in this fixture.

Order alternates across participants: 12 receive guided first and 12 baseline first. The generator shares a participant difficulty multiplier across both conditions and includes a small second-attempt practice effect. All trial times, including incomplete attempts, are retained.

## Outcomes and definitions

Completion rate; arithmetic mean and median time; mean errors; trial count. Paired changes are guided minus baseline seconds. The seeded percentile bootstrap resamples whole participant pairs. Negative time change means guided attempts were faster in the simulation.

## Inspect the evidence

Check one record per condition per participant, both order positions, and incomplete attempts. Inspect completion alongside timing; a shorter failed attempt is not necessarily better usability. Read the simulation parameters before interpreting the direction of change.

The full result contains input data, a SHA-256 digest of its canonical JSON, model/condition identifiers, per-example outputs, aggregate metrics, seed, method, and explicit limitations. Runner-level metadata adds execution environment and timing. External API calls and API costs are zero; local timing is not a hosted-model latency benchmark.

## Student activity

1. Run the fixture and explain the unit of analysis and each denominator.
2. Inspect at least three individual outputs, including a failure or missing-value case where present.
3. Form one falsifiable question about a change to the method or data.
4. Register the change, baseline, seed set, and primary metric before running it.
5. Preserve the original baseline and report all prespecified runs, including null or worse results.
6. Complete the model/data cards, contribute a reproducibility review, and prepare a poster or demo that states its limitations.

## Extension to a real research pod

Prepare task scripts and think-aloud/diary instruments, obtain the applicable institutional determination, pilot the procedure, and collect consented data outside this public repository. Prespecify primary outcomes, counterbalancing, handling of failures, and the unit of resampling before replacing the fixture.

## Interpretation boundary

The generator assumes baseline mean time 96 seconds versus 78 for guided and completion probabilities 0.75 versus 0.88. An apparent benefit is an input assumption, not an empirical discovery.

No output from this starter is evidence that a National University student study has occurred. Human-participant collection, identifiable data, approvals, and paid expenditures are operational responsibilities documented in the project handbook.

## Pod deliverable checklist

- Reproducible run with source/configuration/data hashes and original outputs.
- Baseline comparison with documented metric denominators and failures.
- Completed [model card](model-card.md) and [data card](data-card.md).
- Written limitations and a clearly labeled synthetic or approved-data status.
- A concise poster, demo, or report with contribution attribution and review record.

Implementation: [experiments.py](../../labbox/experiments.py); metric definitions: [metrics.py](../../labbox/metrics.py).
