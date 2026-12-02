# Release verification record

**Release:** 1.0.0\
**Recorded:** December 2, 2026\
**Public byline:** Dom the Developer\
**Scope:** Software, synthetic reference experiments and research-preparation kit.

## Executed locally

| Check | Observed result |
| --- | --- |
| Python runtime | Python 3.12.16; SQLite 3.53.1 |
| Automated numerical, data, workflow and local-server tests | **52 tests passed** |
| Reference experiment release | **6 pods executed**; fixtures, predictions, reports and manifests generated |
| Proposal traceability | **22 recovered/operational requirements** mapped to concrete files |
| Public artifact verification | **40 files** covered by the release SHA-256 manifest |
| Static structure | HTML IDs/anchors/assets and JavaScript element references checked |
| JavaScript syntax | `node --check site/app.js` passed |
| External paid services used by reference suite | **0 API calls; $0 API cost** |

Commands:

```bash
python -m unittest discover -s tests -v
python tools/build_release.py
python tools/check_repository.py
node --check site/app.js
python -m labbox doctor
```

Tests cover known metric values, classification/retrieval edge cases, same-seed
determinism, non-finite rejection, held-out separation, dirty-row accounting,
paired/marginal denominators, attrition, private-data gates, small-cell suppression,
exact-cent budgets, approval-record fields, saved-model comparisons, scaffold
execution, artifact corruption, exports, archive allowlists, loopback routing and
CSRF-protected local execution.

## Inspectable reference results

All values below are **synthetic fixture outcomes**, not NU student findings or
benchmarks of deployed AI systems. See [the full artifacts](../examples/README.md).

| Pod | Executed scope | Illustrative result at seed 42 |
| --- | --- | --- |
| Grounded QA | 24 fictional-campus questions | Scripted exact match 0.50; extractive baseline 0.8333 |
| Retrieval | 14 documents, 14 queries | Both baselines achieve MRR 1.0 and recall@3 1.0; this saturated fixture does **not** show BM25 superiority |
| Feature fusion | 90 train / 45 disjoint test examples | Text accuracy 0.7556; numeric-feature accuracy 0.8444; fusion 0.8667 |
| HCI | 24 paired simulated participants | Baseline/guided completion 0.6667/0.875; descriptive simulated comparison only |
| Data curation | 66 raw synthetic rows | 53 valid unique retained rows; complete row audit |
| Engagement | 24 simulated cohort members | 22 complete pairs, with missing follow-up explicitly counted |

The separate study-command fixture intentionally has 24 complete pairs across
six pods. It tests the survey-analysis workflow and differs from the engagement
pod's missingness example. Synthetic values demonstrate arithmetic and software
behavior; they cannot establish intervention effectiveness.

## GitHub CI confirmed

The [implementation CI run](https://github.com/DomTheDeveloper/lab-in-a-box/actions/runs/46857675459)
completed successfully for commit `00e27e020ff4e8bc5b345e79d90ed724699abc92`.
All five jobs passed:

- Python 3.11 on Linux.
- Python 3.12 on Linux.
- Python 3.13 on Linux.
- Python 3.12 on Windows.
- Desktop and mobile Chromium integration checks.

Each Python job ran the 52-test suite, repository checks, fresh demo, validation,
archive creation and JavaScript syntax check. The browser job exercised all six
pod views, search, meaningful default metrics, study summaries, JSON downloads,
dialog focus, local demo execution, mobile navigation, missing-data handling and
responsive overflow at 1440, 768, 390 and 360 pixels. These are actual observed CI
results, separate from the local environment limitations below.

## Environment limits and provided checks

This workspace had no working Chromium binary. Installing the Playwright browser
was blocked by a network 403 response, so **no local graphical browser pass is
claimed**. `tools/browser_smoke.py` and the browser CI job cover search, all six
metric views, dialogs, downloads, local execution, 1440/768/390/360-pixel overflow,
mobile navigation, focus behavior, missing data and JavaScript exceptions.
Consult the actual [Actions runs](https://github.com/DomTheDeveloper/lab-in-a-box/actions)
for the remote result; configuration alone is not a passed check.

CI additionally targets Python 3.11, 3.12 and 3.13 on Linux and Python 3.12 on
Windows. Docker, Codespaces/devcontainer, screen-reader use and real participant
accessibility sessions were not executed locally. The accessibility guide
includes the remaining manual review procedure.

## Reproduction boundaries

Deterministic fixtures and model outputs reproduce for unchanged source and
seed. Source fingerprints distinguish changed implementations. Elapsed times,
timestamps and platform records vary. Manifests detect accidental edits but are
not signed attestations. Public checks verify source freshness and file
integrity, not the truth of arbitrary user-supplied data labels.

## Activities not represented as complete

Institutional determination, consent, recruitment, real student projects,
collaboration-tool pilots with people, actual expenditures, grant report
submission and real study outcomes require actual authorized human activity.
The historical reporting dates and up-to-$5,000 award are preserved as recovered
context. This release does not backdate or fabricate those activities.
