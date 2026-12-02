# Student onboarding

Welcome to NU AI Foundry. Your pod will ask a small research question, compare methods, inspect evidence and produce an artifact someone else can reproduce. You do not need a paid AI account to run the reference projects.

## Your first session

Follow the root README's installation instructions. Ask for the supported shared/offline route if your device cannot run the required environment. From the repository root:

```bash
python -m labbox list
python -m labbox run --pod retrieval --workspace workspace --seed 42
python -m labbox validate --workspace workspace
```

Find the generated result, its input rows and its metric definition. Explain why the score does or does not answer the question. Read your selected pod's README and complete the [pod charter](../templates/pod-charter.md) with your teammates. Agree on one small task, one review task and an asynchronous check-in time.

A useful contribution is correcting instructions, reproducing a result, testing an edge case, explaining a failure, writing an accessible description, or reviewing an interpretation. Commit count alone does not measure contribution.

## What belongs in your project

Show the question, baseline, input provenance, exact command, evaluation, limitations and reproducible result. Use the [experiment plan](../templates/experiment-plan.md), [model card](../templates/model-card.md) and [dataset card](../templates/dataset-card.md) as applicable.

Keep run configurations and seeds with outputs. Give a changed parameter its own run identity. Do not overwrite an unfavorable run or choose a test set after seeing which examples make a method look best.

## What stays private

Do not commit participant names or emails, grades, consent forms, identifiable surveys, recordings, employment records, credentials or private datasets. Use only approved storage. Synthetic examples are labeled. Changing a name to an ID does not automatically make records anonymous.

If sensitive content enters a project, stop sharing it and notify the data steward privately. Removing a file from the latest commit does not remove its history.

## AI assistance

Use permitted tools to brainstorm, explain code, draft tests or improve wording, but verify every claim, citation and result. Never upload participant records, private institutional documents or secrets to a public AI service. Keep an [AI-use log](../templates/ai-use-log.csv) identifying the task, tool/version when known, what you verified and what you changed. AI systems are not credited as authors.

## Weekly update

- What question or task did I work on?
- What evidence did I produce or inspect?
- What is blocked or uncertain?
- What is the next smallest step, and what help do I need?

A written update, reviewed notebook or transcript-supported demonstration can replace live participation as agreed with the instructor. Ask early if timing, accessibility, bandwidth or device limits prevent participation.

## Research participation and grades

The learning activity and a study of that activity are separate. A real study needs its own reviewed information and consent process. Choosing not to join research must not reduce access to instruction, mentoring, course credit or normal activities. Use the approved private study contact for questions or withdrawal; do not publish consent choices in issues.

## Before your final demo

Ask another person to follow your instructions from a clean checkout. Show a failure case as well as a successful example. Include a limitations paragraph and recognize contributions using the agreed policy. Share only the version cleared for publication.
