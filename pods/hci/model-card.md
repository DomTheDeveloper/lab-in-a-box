# Reference model and analysis card: Usability measurement

**Maintainer:** Dom the Developer\
**Version:** 1.0\
**Status:** Completed synthetic reference; no deployment or human-study effectiveness claim.

## Purpose and intended users

This reference gives student researchers and mentors an inspectable baseline for the question: What do paired task-completion summaries reveal in a simulated interface comparison?

## System definition

Descriptive task summaries for two simulated interface conditions. There is no learned model and no actual interface/user evaluation in this fixture.

## Data and fitting

24 simulated participants, each attempting one synthetic submission task in both baseline and guided conditions (48 trials).

Order alternates across participants: 12 receive guided first and 12 baseline first. The generator shares a participant difficulty multiplier across both conditions and includes a small second-attempt practice effect. All trial times, including incomplete attempts, are retained.

## Evaluation

Completion rate; arithmetic mean and median time; mean errors; trial count. Paired changes are guided minus baseline seconds. The seeded percentile bootstrap resamples whole participant pairs. Negative time change means guided attempts were faster in the simulation.

Run the command in [README.md](README.md) to obtain the current seed-specific values. The machine-readable result is the authoritative evidence; this card does not freeze a result across seeds. Every model/condition exports per-example predictions or observations so aggregates can be checked independently.

## Resources

Python standard library only; CPU execution; no external service calls or paid API use. Timing is measured by the outer runner, and it covers this small local reference workload. Local resource consumption is not literally zero, even though paid API expenditure is zero.

## Limitations and appropriate interpretation

The generator assumes baseline mean time 96 seconds versus 78 for guided and completion probabilities 0.75 versus 0.88. An apparent benefit is an input assumption, not an empirical discovery.

Check one record per condition per participant, both order positions, and incomplete attempts. Inspect completion alongside timing; a shorter failed attempt is not necessarily better usability. Read the simulation parameters before interpreting the direction of change.

## Oversight and extension

A mentor reviews assumptions, leakage, exclusions, denominators, and error cases before a student claims a result. An institution determines whether a proposed human-participant extension may proceed. Updating model behavior requires a new run and a contribution/review record. Never present a scripted or synthetic baseline as an evaluated commercial model.

## Reproduction

Implementation: `labbox/experiments.py`, runner `hci`. Seed 42 is the reference default; preserve the chosen seed, exported dataset, dataset hash, source hash, and environment record with each report. Review the [data card](data-card.md) for provenance.
