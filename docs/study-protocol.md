# Study protocol: virtual research-pod feasibility

**Version:** 1.0, December 2, 2026\
**Status:** proposed operational design; not an approved human-subject protocol\
**Public maintainer:** Dom the Developer

## Purpose and design

Evaluate whether an online Lab-in-a-Box can support small student research pods that produce reproducible artifacts and participate through accessible synchronous and asynchronous workflows. This first implementation is an **eight-week feasibility study with descriptive pre/post measures**, not a powered randomized efficacy trial.

The operational target is six pods of three to six students each: 18–36 students if all six pods enroll. The software demonstration uses **24 synthetic participants across six synthetic pods**. These generated records test the pipeline and are not recruited students.

## Research questions

1. Can pods complete and independently reproduce a scoped research artifact within eight weeks?
2. Where do setup, data, tool access, coordination or accessibility problems obstruct progress?
3. How do consenting students' self-reported confidence and belonging change from baseline to follow-up?
4. What participation patterns and collaboration practices are feasible for online students?
5. Can faculty and staff operate the kit within the documented time and approved resource limits?

Questions 3 and 4 are descriptive. Without random assignment and a credible comparison group, observed changes cannot establish that the kit caused an improvement.

## Eligibility and access

Proposed eligibility: adult students aged 18 or older participating in the approved cohort and able to access an accommodated participation route. Restrict this first protocol to adults; involving minors requires a revised protocol and institutional determination. No eligibility decision should use research consent as a condition of instruction or mentoring.

An independent coordinator handles recruitment and consent where instructors also grade or supervise students. Keep participation status inaccessible to graders during the relevant assessment period as specified in the approved protocol. Record any necessary institutional permissions before contacting potential participants.

## Activities and burden

The research kit's instructional work and its evaluation are separate. The proposed evaluation burden is a short baseline survey, a short follow-up survey and up to eight optional weekly diary entries; optional usability sessions require separate scheduling and explicit reviewed terms. Suggested preparation estimates are 3–5 minutes per survey, 2–3 minutes per diary entry and 20 minutes for an optional usability session. These are planning estimates to be verified in a dry run, not measured durations.

No research recording is assumed by default. Prefer written task notes. Audio/video or screen recording, if later proposed, requires an explicit protocol change, participant choice and approved storage/deletion rules.

| Time | Activity | Record | Study use |
| --- | --- | --- | --- |
| Before launch | Institutional determination; instrument freeze; storage setup | Private readiness/approval record | Authorization and traceability |
| Week 1 | Consent; baseline survey; setup task | Coded pre record; access issue counts | Baseline and feasibility |
| Weeks 1–8 | Pod work, weekly reflection, approved aggregate participation tracking | Minimal diary and activity summaries | Process evaluation |
| Weeks 4–5 | Optional collaboration workflow comparison | Task observations and comments | Descriptive usability evidence |
| Weeks 6–7 | Independent reproduction and artifact review | Checklist and independent ratings | Primary feasibility evidence |
| Week 8 | Follow-up survey; final artifact and handoff | Coded post record; release record | Descriptive change and completion |
| After close | Data review, analysis and approved dissemination | Memo, deviations and aggregate findings | Transparent reporting |

## Outcomes and operational definitions

**Primary feasibility outcome:** number of started pods with an independently reproduced final artifact divided by the number of started pods. A pod is started when it has an assigned mentor, at least one participating student and a completed charter. A reproducible artifact has a frozen version, documented environment/input provenance/command, successful independent execution and a result consistent with its stated tolerance. Missing or unattempted reproduction is not counted as success; report its reason separately.

**Additional feasibility outcomes:** onboarding completion, time to first valid reference run, final artifact completion, unresolved access barriers, mentor hours, approved actual cost and deviation counts. Record denominator and missingness for each. Suggested progression criterion is at least five of six started pods independently reproducible, with no unresolved data-handling incident and an achievable staffing plan. This is a new management target, not a validated effectiveness threshold.

**Exploratory pre/post outcomes:** confidence and belonging each use one clearly worded 1–5 item defined in [measurement instruments](measurement-instruments.md). They are original project items, not validated psychological scales. Report distributions and paired changes. Do not combine them into an unvalidated total score.

**Participation:** a contribution is a substantive documented contribution to code, analysis, review, annotation, design, accessibility, facilitation, writing or reproduction. Count unique contributions over the same 14-day reference window at pre and post. This is a descriptive process measure; do not treat volume as quality or use it to grade individuals.

**Artifact quality:** use the anchored rubric with two independent raters and preserve both original ratings. Agreement is reported before adjudication.

## Analysis and missingness

Freeze the [analysis plan](analysis-plan.md) before inspecting real outcomes. Analyze complete pre/post pairs for change; report unmatched records and exclusions. Do not fill absent follow-up with baseline or invented values. The descriptive analysis accounts for pod clustering through pod-level bootstrap resampling, while explicitly warning that only four to six pods provide limited uncertainty information. No confirmatory significance test or causal efficacy claim is specified.

Do not report small-group human results publicly. The public exporter in this kit is reserved for synthetic runs. Human analysis outputs remain private even when they contain aggregate statistics. A minimum cell threshold of five is an added safeguard, not proof of anonymity.

## Risks, privacy and withdrawal

Foreseeable risks include perceived instructor pressure, discomfort in evaluating one's confidence/belonging, accidental identification in a small cohort, time burden and tool-access exclusion. Reduce these through independent recruitment, optional responses/withdrawal, equivalent instructional access, minimum data collection, restricted storage, careful reporting and accessible alternatives.

Participants may skip items or stop optional study activity. The final approved consent must specify a withdrawal cutoff and explain when already aggregated or disseminated information can no longer be isolated. Never promise removal that the technical process cannot deliver. Keep identity links and consent records separate from analysis files.

## Readiness and deviations

Before a live study, record actual investigator/contact details, institutional determination, recruitment/consent versions, data location/access, retention requirements, compensation terms, term dates and the analysis freeze. A programmatic approval flag cannot substitute for institutional authorization.

Log deviations with date, cause, affected records, decision-maker and impact. Examples include a revised task, missing logs, changed software, a new mentor or a pod withdrawing. Amend institutional materials when required. Preserve unfavorable and null results.

## Dissemination

Publish the software and synthetic examples immediately after technical verification. Publish real student work only with the appropriate rights and consent. An actual evaluation report must separate observations, limitations and proposed next iterations. Do not describe this preparation package as evidence that the study has been run.
