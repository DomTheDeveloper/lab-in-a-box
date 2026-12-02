"""Optional Chromium integration checks. Requires requirements-browser.txt."""
from __future__ import annotations

from pathlib import Path
import json
import re
import sys
import tempfile
import threading

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from labbox.runner import run_demo
from labbox.server import make_server


def main():
    from playwright.sync_api import sync_playwright, expect
    with tempfile.TemporaryDirectory(prefix="labbox-browser-") as folder:
        workspace = Path(folder)
        run_demo(workspace)
        server = make_server(workspace, 0)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            with sync_playwright() as playwright:
                browser = playwright.chromium.launch()
                context = browser.new_context(accept_downloads=True, reduced_motion="reduce")
                page = context.new_page()
                errors = []
                page.on("pageerror", lambda error: errors.append(str(error)))
                page.goto(f"http://127.0.0.1:{server.server_port}")
                expect(page.locator(".pod-card")).to_have_count(6)
                expect(page.locator("#stat-runs")).to_have_text("6")
                page.locator("#pod-search").fill("retrieval")
                expect(page.locator(".pod-card")).to_have_count(1)
                page.locator("#pod-search").fill("no-such-topic-xyz")
                expect(page.locator(".pod-card")).to_have_count(0)
                page.locator("#pod-search").fill("")
                metrics = {"llm-evaluation": "accuracy", "retrieval": "mrr",
                           "multimodal": "accuracy", "hci": "completion_rate",
                           "data-curation": "valid_fraction", "engagement": "active_participation_rate"}
                for pod, metric in metrics.items():
                    page.locator("#pod-select").select_option(pod)
                    expect(page.locator("#metric-select")).to_have_value(metric)
                    assert page.locator("#metrics-table tbody tr").count() > 1, pod
                    expect(page.locator("#run-hash")).to_have_text(re.compile(r"^[a-f0-9]{64}$"))
                    assert page.locator(".chart-row").count() >= 2, pod
                expect(page.locator("#study-demo-panel")).to_be_visible()
                expect(page.locator("#study-outcome-rows tr")).to_have_count(3)
                page.locator("#run-details").click()
                expect(page.locator("#details-dialog")).to_be_visible()
                page.keyboard.press("Escape")
                expect(page.locator("#details-dialog")).not_to_be_visible()
                expect(page.locator("#run-details")).to_be_focused()
                with page.expect_download() as download_info:
                    page.locator("#download-results").click()
                download = download_info.value
                assert download.suggested_filename.endswith(".json")
                exported = json.loads(Path(download.path()).read_text())
                assert exported["data_kind"] == "synthetic" and len(exported["runs"]) == 6
                with page.expect_response(lambda response: response.url.endswith("/api/demo")
                                          and response.request.method == "POST") as demo_response:
                    page.locator("#run-demo").click()
                response = demo_response.value
                assert response.status == 200, response.text()
                assert response.json()["ok"] is True
                expect(page.locator("#run-demo")).to_be_enabled(timeout=15000)
                expect(page.locator("#stat-runs")).to_have_text("6")
                expect(page.locator("#data-status")).not_to_have_class(re.compile("error-text"))
                screenshots = ROOT / "test-results"
                screenshots.mkdir(exist_ok=True)
                for width in [1440, 768, 390, 360]:
                    page.set_viewport_size({"width": width, "height": 900})
                    page.evaluate("window.scrollTo(0,0)")
                    assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth + 1"), f"Horizontal overflow at {width}px"
                    page.screenshot(path=str(screenshots / f"showcase-{width}.png"), full_page=True)
                menu = page.locator(".menu-toggle")
                menu.click()
                expect(menu).to_have_attribute("aria-expanded", "true")
                page.keyboard.press("Escape")
                expect(menu).to_have_attribute("aria-expanded", "false")
                expect(menu).to_be_focused()
                # A failed data refresh must not leave stale, exportable results.
                page.route("**/data.json", lambda route: route.fulfill(status=404, body="Not found"))
                page.reload()
                expect(page.locator("#download-results")).to_be_disabled()
                expect(page.locator("#stat-runs")).to_have_text("—")
                expect(page.locator("#run-details")).to_be_disabled()
                expect(page.locator("#data-status")).to_have_class(re.compile("error-text"))
                assert not errors, errors
                browser.close()
                print("Browser checks passed: six pods, filtering, meaningful metrics, study summary, dialog focus, export contents, confirmed local execution, responsive overflow, mobile navigation, empty state, no JS exceptions.")
        finally:
            server.shutdown()
            server.server_close()
            thread.join(2)


if __name__ == "__main__":
    main()
