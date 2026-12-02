# Recovered proposal: provenance and implementation scope

**Project:** NU AI Foundry: An Online, Student-Focused Research Lab-in-a-Box\
**Public maintainer:** Dom the Developer\
**Reconstruction date:** December 2, 2026

## Status of this document

This is an explicit reconstruction from retrieved prior conversation evidence. It is **not a verbatim copy of the submitted application**, an award agreement, or an institutionally approved protocol. Searches did not locate an original proposal attachment. The source conversation contained an assistant-authored draft on September 18, 2025, and later user-provided award conditions on December 16, 2025. The recovered title, aims, methods and deliverables guide this implementation. Newly selected details are identified below.

The September draft used these application sections: **9. Project Narrative (500–750 words); 10. Relevance to CRI's Mission (at most 200 words); 11. Budget Overview; 12. Optional: Other Relevant Information.** This repository does not recreate wording that was not recovered.

## Recovered concept

Create an online, student-focused AI research foundry using small pods of students, faculty, and staff. Equip those pods with a reusable Lab-in-a-Box rather than requiring every team to invent its own research infrastructure. The kit covers institutional review preparation, data governance, model documentation, authorship, evaluation, repository scaffolding, experiment tracking, compute budgeting, and reproducibility.

The proposal envisaged **four to six pods**, with **three to six students and a mentor in each pod**. Recovered topic areas include LLM evaluation and safety, retrieval, multimodal classification, HCI, and data curation. The operation also evaluates virtual engagement and pilots collaboration tools so the model can improve and continue across terms.

## Recovered methods

- AI/system evaluation using accuracy, latency and cost, with error taxonomies and human ratings where appropriate.
- Inter-rater reliability when multiple people evaluate the same output.
- Usability, think-aloud or diary methods where the research question calls for them.
- Reproducible experiments and inspectable artifacts.
- Pre/post student confidence and belonging, participation analytics, and artifact rubrics for program evaluation.

The recovered record does not establish a validated survey instrument, an exact sample size, random assignment, a powered causal trial, named commercial collaboration tools, a specific cloud provider, or an exact itemized budget.

## Recovered deliverables

| Deliverable | Meaning in this repository |
| --- | --- |
| Lab-in-a-Box v1.0 | Reusable code, study materials, governance documents, teaching/operations guides and automated checks |
| Four to six pod artifacts | Six runnable synthetic reference pods and a path for actual student teams to produce their own artifacts |
| Virtual-engagement playbook | Eight-week cadence, participation practices, access alternatives and facilitator responsibilities |
| Evaluation memo | Reproducible demonstration outputs plus a template and analysis plan for subsequent observed study data |
| Showcase site | Public presentation of reference projects and approved artifacts |
| Cross-term scalability | Cohort creation, archival, maintenance and handoff procedures |

A reference pod is a worked example, not a claim that a student team completed a funded project. A demonstration output is not a preprint, poster, publication, or empirical educational finding.

## Historical plan and award information

The recovered original schedule spanned **August–September 2025 through June–August 2026**. The later award message described selection for an **AY26 CRI Seed Grant of up to $5,000**. Neither source establishes the current award balance, spending authority, extension status, or completion of any milestone. These historical dates have already passed as of this reconstruction.

The user-provided December 16, 2025 award instructions required:

- NU fiscal, ethical and research compliance, including applicable IRB requirements.
- CRI pre-approval of every expenditure, with description, cost and purpose.
- Student labor through the Student Worker mechanism.
- No gift cards.
- Eligible survey, research-subject or event participation incentives of no more than $30 under the stated conditions.
- Quarterly reports and a final report/deliverable package.

| Historical reporting interval | Historical due date |
| --- | --- |
| December 15, 2025–February 28, 2026 | March 6, 2026 |
| March 1–April 30, 2026 | May 7, 2026 |
| May 1–June 30, 2026 | July 7, 2026 |

Do not silently advance these dates into a new year. Confirm any current award period or extension directly with the grant administrator before incurring expenses or reporting a new cohort against the award.

## New implementation choices

The repository selects six reference pods: `llm-evaluation`, `retrieval`, `multimodal`, `hci`, `data-curation`, and `engagement`. It supplies an **eight-week feasibility and pre/post evaluation design**, with a target of six pods of three to six students (18–36 students if all pods enroll). These are operational defaults, not statements about actual enrollment or the exact original submitted design.

All included data and example results are synthetic. The code runs locally without requiring a paid model API. Reference baselines intentionally make the evaluation pipeline easy to inspect. Using a name such as LLM evaluation does not mean the bundled baseline is a trained large language model or that its scores predict a production model's performance.

The prepared templates include institutional review and expenditure requests, but the repository does not confer approval or submit those requests.

## Current institutional references

National University's current [IRB overview](https://resources.nu.edu/irb/about) describes when research review is needed. Its [submission instructions](https://resources.nu.edu/irb/cayuseinstructions) identify Cayuse as the current application route. Its [determinations page](https://resources.nu.edu/irb/determinations) places review-category determinations with the IRB. Consult those current pages when preparing an actual study; older references to IRBNet are not the operating instructions in this kit. Sources checked December 2, 2026.
