# NU AI Foundry · Lab-in-a-Box

**An online, student-focused research lab you can clone, run, and reuse.**\
By **[Dom the Developer](https://domthedeveloper.com)**.

This repository implements the recovered National University proposal **“NU AI
Foundry: An Online, Student-Focused Research Lab-in-a-Box.”** It contains six
working reference experiments, a reproducible experiment tracker, a local
dashboard, study-analysis tools, and an operating and research-preparation kit
for faculty, staff, mentors, and students.

**Release:** 1.0.0 · **Python:** 3.11+ · **Runtime dependencies:** none ·
**Reference-demo API spending:** $0.

> All included datasets and results are synthetic demonstrations. This build
> establishes working software and preparation materials. It does not establish
> human-study completion, IRB approval, paid expenses, student authorship, or
> empirical improvements in learning or engagement.

## Quick start

```bash
git clone https://github.com/DomTheDeveloper/lab-in-a-box.git
cd lab-in-a-box
python -m labbox doctor
python -m labbox demo --workspace workspace --seed 42
python -m labbox serve --workspace workspace
```

Open **http://127.0.0.1:8765**. The dashboard shows the six experiments, baseline
comparisons, dataset fingerprints, methods, and limitations. Its **Run all demos**
button executes the same local suite. Stop the server with Ctrl+C.

On systems that name Python 3 `python3`, substitute `python3` in these commands.
No model download, API key, package installation, account, or paid service is
needed. Optional editable CLI installation: `python -m pip install -e .`; use
this checkout because the kit includes repository-relative resources.

## Six runnable research pods

| Pod | Implemented experiment | What it teaches |
| --- | --- | --- |
| [LLM evaluation](pods/llm-evaluation/) | Scripted lexical and grounded extractive QA on a fictional campus knowledge base | Exact match, abstention and unsupported answers; these are **not live LLMs** |
| [Retrieval](pods/retrieval/) | Token overlap versus BM25 on a synthetic corpus | MRR, recall@3, relevance labels and retrieval errors |
| [Multimodal classification](pods/multimodal/) | Text classification versus fusion with simulated numeric visual features | Held-out evaluation, modality ablation and leakage prevention; **no real images** |
| [HCI and usability](pods/hci/) | Paired synthetic task completion, time and errors | Counterbalancing, paired comparisons and uncertainty |
| [Data curation](pods/data-curation/) | Auditable validation, deduplication and quarantine | Data quality, provenance and accounting for every record |
| [Virtual engagement](pods/engagement/) | Synthetic participation and pre/post summaries | Attrition, complete pairs and cautious interpretation |

Each pod includes a complete README, configuration, reference model card and
data card. Each run writes its fixture, predictions, metrics, report and SHA-256
manifest. The topics and six-pod choice operationalize the proposal; the exact
fixtures and eight-week implementation were created for this release.

```bash
python -m labbox list
python -m labbox run --pod retrieval --seed 42 --workspace workspace
python -m labbox validate --workspace workspace
python -m labbox pack --workspace workspace --output workspace/reproducibility.zip
```

## Start here for your role

| Role | Start with |
| --- | --- |
| Instructor or principal investigator | [Instructor onboarding](docs/instructor-onboarding.md), [proposal recovery](docs/recovered-proposal.md), [requirements matrix](docs/requirements-matrix.md) |
| Student or mentor | [Student onboarding](docs/student-onboarding.md), [eight-week playbook](docs/eight-week-playbook.md), [reference pods](pods/) |
| Research/data steward | [Documentation index](docs/README.md), [research templates](templates/), [input formats](data/README.md) |
| Contributor or reproducer | [Contributing](CONTRIBUTING.md), [technical guide](docs/technical-guide.md), [verification record](docs/verification.md) |

## Analyze your own work

Evaluate saved predictions without sending data to an external service. The
evaluator reports exact-match accuracy, macro F1, common-sample comparisons,
observed latency, token counts and cost estimates at prices you explicitly supply.

```bash
python -m labbox evaluate --input data/examples/predictions.csv --output workspace/prediction-report.json
python -m labbox study --input data/examples/engagement.csv --output workspace/study-report.json --seed 42
python -m labbox budget --config config/budget.json --ledger config/ledger.csv
python -m labbox init --name my-first-pod --output workspace/my-first-pod
python workspace/my-first-pod/experiment.py
```

The study analyzer validates pseudonymous identifiers, repeated observations,
scale ranges and data kinds. It reports pairing and attrition, suppresses
insufficient cells, and uses exploratory **pod-resampling** bootstrap intervals.
It does not claim causality. The example survey has 24 complete synthetic pairs;
the engagement pod separately demonstrates missing follow-up with 22 complete pairs.

Human-data analysis requires a private institutional determination record, and
outputs must remain under `private/`. Use the actual institutional decision,
approved instruments and authorized storage. Software validation of a record is
not institutional approval. Public export rejects human study reports and does
not read private expense ledgers.

## What is in the box

| Directory | Contents |
| --- | --- |
| `labbox/` | Local CLI, six experiments, metrics, tracking, analysis and server |
| `pods/` | Six documented reference projects |
| `config/` | New cohort plan, $5,000 planning scenario and empty expense ledger |
| `data/examples/` | Synthetic survey and prediction inputs |
| `docs/` | Proposal provenance, protocol, operating guides and verification |
| `templates/` | Consent/IRB drafts, data/model cards, rubrics and grant reports |
| `site/` | Accessible static showcase with generated synthetic results |
| `tests/`, `tools/` | Numerical/regression tests, repository checks and release preparation |
| `.github/` | CI, Pages publication and contribution templates |

`workspace/` is generated and ignored by Git. It contains SQLite tracking,
per-run artifacts, the synthetic evaluation memo and dashboard export. Human
records, consent forms, identity keys, receipts and credentials do not belong
in this public repository.

## Reproducibility and verification

```bash
python -m unittest discover -s tests -v
python tools/check_repository.py
python -m labbox demo --workspace workspace --seed 42
python -m labbox validate --workspace workspace
```

Run IDs combine deterministic results, the source fingerprint and toolkit
version. Repeating a seed with unchanged source reuses the verified result.
Changing the source creates a different identity. Dataset fingerprints and
substantive metrics reproduce; measured timing, platform metadata and timestamps
can differ. SHA-256 manifests detect accidental artifact changes; they are not
an externally signed attestation.

CI covers Python 3.11, 3.12 and 3.13, plus a Windows smoke run. No paid model
calls or research-participant data are used. See [the verification record](docs/verification.md)
for checks actually executed and checks provided for other environments.

## Showcase publication

The complete site lives in `site/`. Generate fresh results with:

```bash
python -m labbox export --workspace workspace --output site/data.json
```

The Pages workflow publishes only `site/`, never the repository root or
`workspace/`. Enable GitHub Pages with **GitHub Actions** as its source, then run
the **Publish showcase** workflow. Local running remains available without
Pages. Static hosting supports inspection, filtering and downloads; execution
requires the local server.

## Proposal and grant provenance

The proposal was recovered from a September 18, 2025 conversation and award
conditions supplied December 16, 2025. A standalone original proposal file was
not located; [the recovery document](docs/recovered-proposal.md) is a transparent
reconstruction, not a verbatim application. It distinguishes recovered
requirements from new implementation choices.

The award was described as **up to $5,000**. The repository's line items are a new
planning scenario, not approved spending or an available balance. Recorded AY26
reporting deadlines—March 6, May 7 and July 7, 2026—are historical. Confirm the
applicable funding period and any extension with CRI before incurring costs or
representing a report as submitted.

Research preparation follows NU's [IRB resources](https://resources.nu.edu/irb),
[Cayuse instructions](https://resources.nu.edu/irb/cayuseinstructions) and
[institutional determinations](https://resources.nu.edu/irb/determinations).
The templates support that process; they do not replace it.

## License and contribution

Code, original documentation and synthetic fixtures use the [MIT License](LICENSE).
This project does not assert institutional endorsement or rights to National
University's marks. See [CONTRIBUTING.md](CONTRIBUTING.md) for reproducible changes.
