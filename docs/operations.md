# How the foundry operates

## Roles and decisions

Each pod has three to six students and a faculty mentor. One person may hold several staff roles, but record who is accountable and provide a backup. Public materials use approved contributor names or handles; institutional personnel details stay in the private cohort record.

| Role | Owns | Weekly output | Decision authority |
| --- | --- | --- | --- |
| Project lead | Scope, institutional coordination, release and reporting | Decision log and status summary | Accepts scope changes; does not replace IRB or fiscal authority |
| Faculty mentor | Research question, methodological quality and student support | Feedback on experiment plan and artifacts | Approves technical readiness and escalates ethics concerns |
| Pod coordinator (rotating student) | Meeting agenda, task board and handoffs | Short written plan and blocker list | Coordinates work within the agreed charter |
| Data steward | Data classification, permitted use, private storage and release review | Data/access log and reviewed export | Stops an unsafe or unauthorized data release |
| Evaluation lead | Instruments, analysis plan, rater calibration and results review | Measurement quality review | Freezes analysis decisions before outcome inspection |
| Operations/fiscal liaison | Student-worker route, expense approval and reporting dates | Reconciled commitments and expense records | Routes requests to the actual institutional approver |
| Accessibility contact | Accessible materials and participation alternatives | Resolved access barriers or escalation | Coordinates approved support and equivalent participation |

## Weekly cadence

- **Before the week begins:** coordinator posts one research goal, a small testable milestone, task owners, expected time and dependencies. Mentor checks whether the goal still answers the registered question.
- **Weekly optional live working session:** a 30-minute agenda with five minutes for progress, fifteen for the current experiment, five for blockers and five for decisions. Provide a written summary. Attendance itself is not the quality metric.
- **Asynchronous update:** each member can contribute a short written update, code review, notebook, annotated output or recorded demonstration with transcript. Provide an equivalent route for time-zone, bandwidth and access constraints.
- **Mentor review:** one scheduled review of the evidence, not just a status slide. Ask what changed, what was measured and what could make the interpretation wrong.
- **End of week:** archive the run configuration and outputs, update the decision log and record the next smallest experiment.

## Task-board states

`Proposed → Ready → In progress → Review → Done` is sufficient. A Ready task has an owner, acceptance condition, expected artifact and data classification. A Done research task has inspectable evidence; a failed experiment can be Done when its failure is documented and informative. Keep a separate Blocked label with a named escalation owner.

Restrict work in progress to one main experiment per student pair. Rotate implementation, review and documentation duties so participation is not measured only by commits. Do not create public issues containing student grades, consent status, disability information, employment records, private datasets or research interviews.

## Decision and escalation rules

| Trigger | Immediate action | Owner |
| --- | --- | --- |
| A result cannot be reproduced | Preserve original run, compare hashes/configuration, open a technical issue with public-safe evidence | Mentor and pod |
| Missing or unexpected data | Stop that analysis; document missingness and provenance before continuing | Data steward |
| A student cannot use a required tool | Offer the text/offline route immediately; coordinate an equivalent accessible workflow | Accessibility contact |
| Proposed new personal data or recording | Pause that collection; update the protocol and obtain the required institutional determination | Project lead |
| Proposed paid API, cloud service or license | Prepare the full expense request and await the required pre-approval | Fiscal liaison |
| A participant withdraws | Follow the approved withdrawal process; restrict access to the request | Evaluation lead |
| Results appear stronger than the evidence supports | Revise the claim and add relevant limitations before publication | Mentor |
| A mentor or student leaves | Transfer current tasks, access ownership and minimal contextual notes without exporting private data | Project lead |

## Selecting a project

Use a one-page charter. A feasible pod question changes one factor and has an observable outcome. For example, compare two retrieval scoring rules on a fixed synthetic query set, or compare two interface workflows using a predefined task rubric. Freeze the dataset split before choosing the winning method. State a baseline, success criterion and failure interpretation before running the final evaluation.

The six bundled pods are reference projects; they are deliberately small enough to run without paid services. Teams may extend them after defining a new research question, permitted dataset and cost ceiling. A result from the synthetic reference dataset should be described as a software demonstration, not generalized to students or production AI systems.

Use the [meeting record](../templates/meeting-record.md) to capture decisions and action owners. If a student reports a personal or access issue, move the discussion to the appropriate private support channel and retain only the operational adjustment in the pod record.
