# Reproducibility and release checklist

## What must be reproducible

A reader should be able to identify the question, obtain permitted inputs, execute the documented environment and command, and compare the result with the reported output. Reproducibility is conditional on the recorded environment and data; it is not a claim of external validity.

A seed alone is insufficient. Preserve software version, input/configuration hashes, environment, command, parameters, expected outputs and numerical tolerance. Explain any nondeterministic timing or service behavior. Do not compare timestamp fields as if they were scientific outcomes.

## Reference run

From a clean checkout, follow root installation instructions, then:

```bash
python -m labbox doctor
python -m labbox demo --workspace workspace --seed 42
python -m labbox validate --workspace workspace
python -m labbox pack --workspace workspace --output workspace/reproducibility.zip
```

Inspect the pack's contents before sharing. Public packs must contain only approved synthetic artifacts. Human data, consent/approval records, credentials and private logs never belong in a public archive.

## Independent reproduction

Give a reviewer the frozen commit and instructions without coaching them through undocumented steps. Record environment, start state, exact command, outcome and discrepancies. Compare deterministic metrics and hashes under the documented tolerance; elapsed time may vary. If reproduction fails, retain the failed attempt, fix the instructions or implementation, and repeat the affected step with the corrected version.

## Release gates

- [ ] Research question and baseline are explicit.
- [ ] Input provenance and redistribution permission are documented.
- [ ] Model/dataset cards identify limitations and intended use.
- [ ] Configuration, seeds, command and environment are recorded.
- [ ] Relevant tests and repository validation pass on the released version.
- [ ] Independent reproduction is completed or accurately marked unattempted/failed.
- [ ] Results distinguish synthetic, measured and planned information.
- [ ] Public files and generated bundles contain no private records or secrets.
- [ ] Contributor permissions, credit, license and AI-use disclosure are resolved.
- [ ] Documentation links, keyboard navigation and readable presentation are checked.
- [ ] Known limitations and unfinished work are documented.
- [ ] Maintainer, issue route and next-term handoff are clear.

Use [artifact-manifest.json](../templates/artifact-manifest.json) to inventory approved outputs. Fill actual hashes from files; do not type invented hashes or statuses. A release version is a software milestone, not proof of institutional approval or educational impact.

## Showcase export

```bash
python -m labbox export --workspace workspace --output site/data.json
```

The public export route is for synthetic demonstration outputs. Review the exact data before publishing the site. Do not alter provenance labels to bypass restrictions. Publication of any actual human-derived result requires its own approved disclosure review and a separate authorized route.
