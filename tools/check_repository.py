"""Dependency-free checks of proposal coverage, links, assets and public hashes."""
from __future__ import annotations

from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from labbox.common import file_digest, read_json, safe_child
from labbox.store import source_fingerprint


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.anchors, self.assets = [], [], []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if tag == "a" and attrs.get("href", "").startswith("#"):
            self.anchors.append(attrs["href"][1:])
        if tag in {"script", "link", "img"}:
            source = attrs.get("src") or attrs.get("href")
            if source and not urlsplit(source).scheme:
                self.assets.append(source)


def main() -> int:
    errors = []
    trace = read_json(ROOT / "docs/proposal-traceability.json")
    for requirement in trace["requirements"]:
        for relative in requirement["paths"]:
            if not safe_child(ROOT, relative).exists():
                errors.append(f"{requirement['id']}: missing {relative}")
    markdown = [ROOT / "README.md", ROOT / "CONTRIBUTING.md", ROOT / "SECURITY.md"]
    for name in ["docs", "templates", "pods", "data", "examples"]:
        markdown.extend((ROOT / name).rglob("*.md"))
    for path in markdown:
        text = path.read_text(encoding="utf-8")
        # Exclude code blocks before examining Markdown links.
        text = re.sub(r"```[\s\S]*?```", "", text)
        for target in re.findall(r"\[[^\]]*\]\(([^\s)]+)(?:\s+[^)]*)?\)", text):
            if urlsplit(target).scheme or target.startswith("#"):
                continue
            relative = unquote(target.split("#")[0])
            if relative and not (path.parent / relative).exists():
                errors.append(f"Broken local link in {path.relative_to(ROOT)}: {target}")
    page = Page()
    page.feed((ROOT / "site/index.html").read_text(encoding="utf-8"))
    if len(page.ids) != len(set(page.ids)):
        errors.append("Duplicate HTML element IDs")
    for anchor in page.anchors:
        if anchor not in page.ids:
            errors.append(f"Missing HTML anchor: {anchor}")
    for source in page.assets:
        if not (ROOT / "site" / source).is_file():
            errors.append(f"Missing static asset: {source}")
    javascript = (ROOT / "site/app.js").read_text(encoding="utf-8")
    for identifier in re.findall(r'\$\("([\w-]+)"\)', javascript):
        if identifier not in page.ids:
            errors.append(f"JavaScript references missing element: {identifier}")
    manifest = read_json(ROOT / "examples/manifest.json")
    for record in manifest["files"]:
        path = safe_child(ROOT, record["path"])
        if not path.is_file() or file_digest(path) != record["sha256"]:
            errors.append(f"Public artifact hash mismatch: {record['path']}")
    site = read_json(ROOT / "site/data.json")
    if site.get("data_kind") != "synthetic" or any(run.get("data_kind") != "synthetic" for run in site.get("runs", [])):
        errors.append("Public showcase must contain only synthetic runs")
    if len({run["pod_id"] for run in site["runs"]}) != 6:
        errors.append("Public showcase must cover all six reference pods")
    if any(run.get("source_sha256") != source_fingerprint() for run in site["runs"]):
        errors.append("Public reference artifacts are stale; run python tools/build_release.py")
    result = {"valid": not errors, "requirements_checked": len(trace["requirements"]),
              "markdown_files_checked": len(markdown), "html_ids_checked": len(page.ids),
              "public_artifacts_checked": len(manifest["files"]), "errors": errors}
    print(json.dumps(result, indent=2))
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
