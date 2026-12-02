# Experiment plan

Complete before inspecting final outcomes. Public maintainer: Dom the Developer.

## Question and claim

State the question, expected direction if any, primary metric and the exact claim a positive/negative result would support. Distinguish an exploratory comparison from a frozen final evaluation.

## Design

| Element | Required decision |
| --- | --- |
| Baseline/candidate | Exact method/configuration versions |
| Data | Source, permission, data kind, version and hash |
| Split | Train/development/test assignment before tuning; leakage exclusions |
| Unit | Example, task, participant or pod; dependencies/clustering |
| Metric | Formula, denominator, invalid/abstention handling and tolerance |
| Variants | Full planned set, selection rule and final held-out evaluation |
| Resources | Environment, repetition count, seed, cost ceiling |
| Stop rule | Completion, error, resource ceiling or invalid-data condition |

## Procedure

Run the baseline and candidate on the same fixed inputs. Preserve raw predictions, exact configuration and all evaluated variants. Use distinct run identities. Record failures rather than overwriting them. Separate measured timing from simulated input durations.

## Analysis and limitations

Report denominators, uncertainty where appropriate, missing/excluded cases and failure categories. Name alternative explanations and the populations/tasks not tested. Synthetic data validate this pipeline only. Real human inputs follow the reviewed protocol and stay private.

## Reproduction

Record exact command, environment, expected output/tolerance, hashes and reviewer instructions. Freeze the plan/commit before the final run. Log later deviations with reason and effect on interpretation.
