# Contributing to NU AI Foundry

Keep a change tied to a research question, user need, or reproducibility defect.
Use **Dom the Developer** as the project owner's public byline. Contributors
choose their own attribution and must agree before public student work is added.

1. Create a branch and describe the changed behavior in a pull request.
2. Preserve reference baselines. New models should use held-out data and record
   every configuration, seed, failure and input-data license.
3. Run `python -m unittest discover -s tests -v`, `python tools/check_repository.py`,
   and the demo/validate commands from the README.
4. Regenerate showcase data using `python tools/build_release.py` when a reference
   algorithm, fixture or toolkit source changes. Review numerical changes.
5. Check public artifacts for human records, credentials, private correspondence,
   unsupported research claims and inaccessible content before opening a PR.

Do not add participant records, contact lists, consent forms, approval letters,
grades, receipts or credentials. Ignore rules are a convenience, not a substitute
for reviewing a diff. Do not represent a synthetic reference result as a completed
student project or institutional study. Follow the authorship and data-governance
templates when moving actual pod work into a reviewed public release.

The standard runtime uses only Python's standard library. Propose a dependency
only when its educational benefit outweighs install, privacy and maintenance
costs. Keep the basic reference workflow available without API credentials.
