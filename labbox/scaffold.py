"""Create a usable, isolated student pod without modifying the reference pods."""
from __future__ import annotations

from pathlib import Path
import re

from .common import LabboxError, write_json, write_text


def create_pod(name: str, output: Path) -> dict:
    if not re.fullmatch(r"[a-z][a-z0-9-]{1,47}", name):
        raise LabboxError("Pod names must use 2–48 lowercase letters, numbers and dashes, starting with a letter")
    if output.exists():
        raise LabboxError("Scaffold destination already exists; select a new directory")
    output.mkdir(parents=True)
    write_json(output / "pod.json", {
        "schema_version": 1, "id": name, "data_kind": "synthetic", "seed": 42,
        "question": "Does a keyword rule outperform a constant baseline on this synthetic labeling task?",
        "institutional_review_status": "not-requested", "publication_status": "draft",
        "roles": {"mentor": "unassigned", "student_lead": "unassigned", "data_steward": "unassigned"},
    })
    write_text(output / "experiment.py", '''"""A complete minimal local experiment. Replace the fixture only after review."""
import json
from pathlib import Path

samples = [
    ("request lab access", "support"), ("report broken laptop", "support"),
    ("hello team", "social"), ("thank you all", "social"),
    ("laptop design discussion", "social"), ("need assistance", "support"),
]
models = {
    "constant": lambda text: "support",
    "keyword": lambda text: "support" if any(word in text for word in ["request", "broken", "assistance"]) else "social",
}
results = {name: sum(predict(text) == label for text, label in samples) / len(samples)
           for name, predict in models.items()}
report = {"data_kind": "synthetic", "n": len(samples), "accuracy": results,
          "limitation": "Tiny hand-authored fixture; no generalization claim."}
destination = Path(__file__).parent / "results.json"
destination.write_text(json.dumps(report, indent=2) + "\\n", encoding="utf-8")
print(json.dumps(report, indent=2))
''')
    write_text(output / "README.md", f"""# {name}

Created from NU AI Foundry Lab-in-a-Box by Dom the Developer.

## Run

Run `python experiment.py` from this directory. It compares two executable
baselines on six synthetic records and writes `results.json`. No network or
paid tools are needed. The fixture is a smoke test, not a meaningful benchmark.

## Start a research iteration

1. Assign the roles in `pod.json` and agree on an authorship record.
2. State one falsifiable question; define the metric and hold-out split before tuning.
3. Complete data/model cards and institutional review preparation where applicable.
4. Preserve the baseline, add a candidate, record seeds and failures, and run both.
5. Review errors with a second student and document limitations before publishing.

See the main repository's `templates/`, `docs/`, and `pods/` for complete examples.
Keep human records outside the public repository. This scaffold grants no research
approval and does not register the new pod in the reference demonstration suite.
""")
    write_text(output / ".gitignore", "private/\n.env\n__pycache__/\nresults.json\n")
    return {"name": name, "path": str(output), "files": 4, "data_kind": "synthetic"}
