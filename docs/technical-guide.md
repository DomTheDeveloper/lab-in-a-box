# Technical guide

## Architecture and reproducibility

The reference runtime is Python 3.11+ with standard-library modules only. A pure
experiment engine produces serializable results; a separate runner measures
elapsed wall time and records them. The tracker writes four artifacts per run:
`result.json`, `dataset.json`, `predictions.csv` and `report.md`, then a manifest.
A SQLite index maps run IDs to artifact paths. It contains no accounts or student
roster. The static showcase consumes a generated public JSON summary.

```mermaid
flowchart TD
  A["Pod question and seed"] --> B["Synthetic experiment engine"]
  B --> C["Result and fixture"]
  C --> D["Artifact store and SQLite index"]
  D --> E["Hash validation"]
  E --> F["Synthetic public export"]
  E --> G["Reproducibility archive"]
  F --> H["Static or local dashboard"]
```

Run identity is SHA-256 over the deterministic engine result, toolkit source
fingerprint and version, truncated to 20 hexadecimal characters for filenames.
The full deterministic-result fingerprint is also retained. Recorded timestamps,
environment and observed timing are outside that identity. Repeated unchanged
runs reuse the original verified record. Any source change creates a new run ID.
This is convenient local tracking, not externally signed provenance or a proof
that a source label is truthful.

## Commands

| Command | Purpose |
| --- | --- |
| `doctor` | Check Python, SQLite, resource availability and zero-key setup |
| `list` | Show six reference pod definitions |
| `demo` | Execute six pods, generate synthetic survey analysis and evaluation memo |
| `run --pod ID` | Execute one reference pod |
| `validate` | Verify artifact hashes, run identity, fixture equality and index coverage |
| `study` | Validate and analyze paired/marginal survey observations |
| `evaluate` | Score saved model outputs with explicit cost assumptions |
| `ratings` | Analyze two independently assigned artifact ratings |
| `budget` | Validate exact-cent planning allocations and ledger states |
| `init` | Generate an independently runnable student starter directory |
| `export` | Write a synthetic-only public showcase JSON file |
| `pack` | Archive the explicit allowlist of verified synthetic run artifacts |
| `serve` | Serve the dashboard on loopback with local experiment execution |

Use `python -m labbox COMMAND --help` for flags. Exit code 0 means success, 1
means a validation result failed, and 2 means an invalid input or execution error.
JSON output uses `null` for undefined metrics and never accepts NaN/Infinity.

## Local dashboard boundary

`serve` binds only to `127.0.0.1`. It serves known static files from `site/` and
never exposes the repository root, SQLite, raw records or private directories.
`GET /data.json` returns synthetic summaries; `GET /api/status` provides a local
session token. `POST /api/demo` accepts only a bounded integer seed, requires the
token in `X-CSRF-Token`, checks the local Host/Origin and serializes runs.

The server is single-user development software. Deploying a multi-user human-data
service would require a separately designed authentication, access-control,
storage and institutional review process. Static publication includes only the
reviewed `site/` directory and has no executable experiment API.

## Extending experiments

Start with `init` to get a complete six-example classification baseline. Extend
its question, fixture, scoring and cards while preserving the original baseline.
Use `evaluate` for saved predictions from an authorized model; real provider
calls and billing are outside the bundled implementation.

To add a reusable reference pod, extend `PODS` and the dispatch in
`labbox/experiments.py`, preserve the `run_pod` return contract, document the
fixture and method, and add independent expected-value tests. Keep datasets and
predictions in the result; use finite numeric or null scalar metrics. Any custom
extension to the public reference store must remain synthetic. Human-derived
artifacts require a separate reviewed publication process.

## Public release regeneration

```bash
python tools/build_release.py
python tools/check_repository.py
python -m unittest discover -s tests -v
node --check site/app.js
```

The release builder creates a fresh temporary workspace, executes the suite,
copies completed reference artifacts to `examples/`, generates synthetic CLI
fixtures and builds `site/data.json`. It replaces the generated `examples/runs/`
directory, so keep original work elsewhere. The repository check validates 22
requirements' file coverage, local Markdown links, HTML/JavaScript references,
synthetic labels and public artifact hashes.

## Browser verification

Optional development commands:

```bash
python -m pip install -r requirements-browser.txt
python -m playwright install chromium
python tools/browser_smoke.py
```

This checks desktop/mobile overflow, pod search, all six result views, dialogs,
downloads, local execution, mobile navigation and JavaScript exceptions. The
browser package is pinned separately and is not a runtime dependency. Browser
installation requires access to Playwright's download service. See the release
verification record for whether the checks actually ran in a given environment.

## Containers and other platforms

`docker build -t nu-ai-foundry .` and `docker run --rm nu-ai-foundry` execute the
offline demo as an unprivileged user. The Dockerfile demonstrates reproducible
runtime packaging; no public container service is deployed. Its Python base tag
is not an immutable digest, so record the actual image digest for a cohort.
The devcontainer offers Python 3.12. Standard commands work without either tool;
do not assume container or Codespaces execution was tested unless recorded.

## Sources for platform behavior

- [GitHub Pages custom workflows](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages)
- [GitHub Pages publishing source](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)
- [Playwright browser installation](https://playwright.dev/python/docs/browsers)

Platform documentation checked December 2, 2026. Action revisions are pinned in
the workflows; inspect and deliberately update them when maintaining the kit.
