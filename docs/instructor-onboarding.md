# Instructor onboarding

## Before inviting students

Read the [proposal reconstruction](recovered-proposal.md) and decide whether the cohort is instructional practice, program improvement or research intended for publication/generalizable knowledge. The institutional determination belongs with NU's process; see [IRB preparation](irb-preparation.md). Preparing software with synthetic data can proceed while the actual study materials are reviewed.

Choose actual term dates, mentors and a private institutional storage location. Complete the [cohort handoff/start record](../templates/cohort-handoff.md). The eight-week schedule is an implementation default; do not reuse historical grant deadlines as current dates.

## Technical preparation

Run from the repository root:

```bash
python -m labbox doctor
python -m labbox demo --workspace workspace --seed 42
python -m labbox validate --workspace workspace
python -m labbox serve --workspace workspace --port 8765
```

Follow the local address printed by the server. Inspect all six pod results, then stop the server with Ctrl+C. Compare one metric with the underlying rows and explain its numerator and denominator. Follow the root README for installation and supported Python versions.

Create an instructor copy of the [pod charter](../templates/pod-charter.md), [experiment plan](../templates/experiment-plan.md) and [artifact rubric](../templates/artifact-rubric.md). Check private-data exclusions before giving access. A Git ignore rule reduces accidental commits; it is not an access control.

Success means someone other than the developer can execute the path and explain where the results come from. If a reference run fails, preserve its command and public-safe error in an issue.

## Operational preparation

| Decision | Default | Record before launch |
| --- | --- | --- |
| Pod size | 3–6 students | Actual roster in private storage |
| Number of pods | Six reference topics available | Actual selected pods and assigned mentors |
| Time commitment | Start with a locally agreed 2–3 hours/week; adjust for course/workload requirements | Actual approved expectation, separate from research consent |
| Working cadence | Short weekly session plus equivalent asynchronous participation | Time-zone-compatible schedule and fallback |
| Data | Synthetic reference fixtures | Approved real dataset provenance if replacing them |
| Human-study enrollment | Separate opt-in after required determination | Approved consent route |
| Compensation | None assumed | Institutional approval and exact terms if introduced |
| Publishing | Maintainer review of public-safe artifacts | Contributor permissions and license decisions |

## Launch sequence

Give every student the same technical access and learning opportunity regardless of research participation. Where instructors grade the students, have an independent coordinator manage consent and withhold participation status from graders as specified in the reviewed protocol. Study records must not influence grades, employment or access to mentoring.

During week 1, demonstrate one experiment end to end, then have students reproduce it in pairs. Explain the difference between an evaluation metric and a research claim. Ask every pod to submit a small charter by the end of the week. Provide feedback within a stated turnaround.

Assign a backup mentor, data steward and escalation route. Keep actual staff contact details in approved institutional channels and publish only approved role contacts.

## Readiness review

- Installation and independent demonstration completed.
- Actual dates, workload, roles, accessibility supports and communication routes agreed.
- Student-worker/fiscal arrangements resolved before labor is charged or costs incurred.
- Required determination received before covered recruitment or collection.
- Instrument versions frozen before collection.
- Private storage, access and retention decisions documented.
- First-week tasks fit available resources.
- Public byline and contributor permissions are clear.

No checkmark in this repository is institutional approval. Record actual approval references privately and expose only cleared status information.
