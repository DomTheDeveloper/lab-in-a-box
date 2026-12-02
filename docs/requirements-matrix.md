# Proposal-to-implementation requirements matrix

This human-readable matrix links recovered requirements to operational materials. The repository's machine-readable traceability and automated validation provide the executable coverage record. A file's existence establishes implementation coverage, not completion of the corresponding real-world study activity.

| ID | Requirement | Implementation and evidence | Human execution still needed |
| --- | --- | --- | --- |
| R01 | Online student/faculty/staff research pods | [Operations](operations.md), [pod charter](../templates/pod-charter.md), [onboarding](instructor-onboarding.md) | Appoint actual mentors, recruit eligible students and establish access |
| R02 | Reusable Lab-in-a-Box | Runnable CLI, six reference pods, versioned configuration, [release checklist](reproducibility-and-release.md) | Adopt the kit for a real term |
| R03 | IRB preparation | [IRB guide](irb-preparation.md), [protocol](../templates/irb-protocol.md), [consent](../templates/consent.md), [recruitment](../templates/recruitment.md) | Obtain the institution's determination before covered activity |
| R04 | Data governance | [Data management](data-management.md), [data-management template](../templates/data-management-plan.md), [dataset card](../templates/dataset-card.md) | Provision approved private storage and record access decisions |
| R05 | Model cards | [Model-card template](../templates/model-card.md), reference project documentation | Complete cards for any actual deployed models |
| R06 | Authorship policy | [Authorship and AI use](authorship-and-ai-use.md), [contribution log](../templates/contribution-log.csv) | Confirm contribution and publication permissions |
| R07 | Evaluation harness | Runnable pod experiments and [methods guide](evaluation-methods.md) | Define actual research datasets and approved evaluations |
| R08 | Project scaffolds | [Pod charter](../templates/pod-charter.md), [experiment plan](../templates/experiment-plan.md), [artifact manifest](../templates/artifact-manifest.json) | Instantiate with actual pod details |
| R09 | Experiment tracking | Reproducible run outputs, [experiment record](../templates/experiment-record.json), [reproducibility guide](reproducibility-and-release.md) | Record each real experiment and variation |
| R10 | Compute budgeting | Budget command, [planning guide](budget-and-reporting.md), [expense request](../templates/expense-request.md), [ledger](../templates/expense-ledger.csv) | Obtain CRI pre-approval and document actual charges |
| R11 | Reproducibility | Tests, input/configuration hashes, [checklist](reproducibility-and-release.md) | Independent researcher reproduces the actual final artifact |
| R12 | Virtual-engagement evaluation | [Protocol](study-protocol.md), [instruments](measurement-instruments.md), [analysis plan](analysis-plan.md) | Conduct approved surveys and approved aggregate analysis |
| R13 | Collaboration-tool pilots | [Pilot procedure](../templates/collaboration-pilot.md), [diary](../templates/weekly-diary.md) | Run approved pilot sessions and evaluate findings |
| R14 | Faculty/staff operating roles | [Responsibility table](operations.md) | Assign named institutional owners privately |
| R15 | Scale across terms | [Cohort handoff](cohort-handoff.md), [handoff template](../templates/cohort-handoff.md) | Accept maintenance ownership and new term dates |
| R16 | Four to six pod artifacts | Six reference experiments: LLM evaluation, retrieval, multimodal, HCI, data curation, engagement | Student-produced artifacts remain separate from reference examples |
| R17 | Engagement playbook | [Eight-week playbook](eight-week-playbook.md), [student onboarding](student-onboarding.md) | Facilitate the actual cadence |
| R18 | Evaluation memo | Generated demonstration results, [evaluation memo](../templates/evaluation-memo.md) | Replace demonstration evidence with verified cohort findings when available |
| R19 | Showcase site | Static showcase and [publication checklist](reproducibility-and-release.md) | Obtain contributor permissions for real student artifacts |
| R20 | Grant and final reporting | [Quarterly report](../templates/quarterly-report.md), [final report](../templates/final-report.md), [budget guide](budget-and-reporting.md) | Submit accurate reports through the institution's required route |
| R21 | Human ratings and error taxonomies | [Rubric](../templates/artifact-rubric.md), [rating workflow](../templates/rating-workflow.md), [error taxonomy](../templates/error-taxonomy.md) | Conduct independent ratings and preserve disagreement |
| R22 | Accessibility and participation alternatives | [Accessibility guide](accessibility.md), asynchronous deliverables and text alternatives | Perform testing with the actual tools and accessibility supports |

## Acceptance sequence

1. Install and run the documented demonstration from a clean checkout.
2. Run repository validation and tests; record the commit and environment.
3. Confirm each reference pod produces inspectable outputs and an honest limitations statement.
4. Check the public showcase, links and keyboard operation.
5. Review every institutional template before real recruitment, data collection, tool procurement or publication.
6. Freeze a version for the cohort. Preserve the difference between generated reference evidence and actual study evidence.
