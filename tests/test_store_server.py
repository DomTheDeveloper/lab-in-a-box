from __future__ import annotations

import http.client
import json
import os
from pathlib import Path
import tempfile
import threading
import unittest
import zipfile

from labbox.common import LabboxError, read_json, write_json
from labbox.runner import run_demo, run_one
from labbox.server import make_server
from labbox.store import export_public, pack_workspace, read_runs, validate_workspace


class StoreTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.workspace = Path(self.temp.name)

    def tearDown(self):
        self.temp.cleanup()

    def test_run_is_idempotent_and_fully_verified(self):
        first = run_one("retrieval", 42, self.workspace)
        second = run_one("retrieval", 42, self.workspace)
        self.assertEqual(first, second)
        self.assertEqual(len(read_runs(self.workspace)), 1)
        self.assertTrue(validate_workspace(self.workspace)["valid"])

    def test_corruption_is_detected_before_export_or_archive(self):
        run = run_one("retrieval", 42, self.workspace)
        (self.workspace / "runs" / run["run_id"] / "report.md").write_text("changed", encoding="utf-8")
        self.assertFalse(validate_workspace(self.workspace)["valid"])
        with self.assertRaises(LabboxError):
            export_public(self.workspace, self.workspace / "export.json")
        with self.assertRaises(LabboxError):
            pack_workspace(self.workspace, self.workspace / "archive.zip")

    def test_incomplete_manifest_is_invalid(self):
        run = run_one("retrieval", 42, self.workspace)
        path = self.workspace / "runs" / run["run_id"] / "manifest.json"
        content = read_json(path)
        content["files"] = content["files"][:1]
        write_json(path, content)
        self.assertFalse(validate_workspace(self.workspace)["valid"])

    def test_archive_is_explicitly_allowlisted(self):
        run_one("retrieval", 42, self.workspace)
        (self.workspace / "private").mkdir()
        (self.workspace / "private" / "roster.txt").write_text("must stay private", encoding="utf-8")
        output = self.workspace / "artifact.zip"
        pack_workspace(self.workspace, output)
        with zipfile.ZipFile(output) as archive:
            self.assertEqual(len(archive.namelist()), 6)
            self.assertFalse(any("private" in name or "sqlite" in name for name in archive.namelist()))

    def test_archive_accepts_relative_workspace_from_quickstart(self):
        previous = Path.cwd()
        try:
            os.chdir(self.workspace)
            run_one("retrieval", 42, Path("work"))
            result = pack_workspace(Path("work"), Path("bundle.zip"))
            self.assertEqual(result["files"], 6)
            with zipfile.ZipFile("bundle.zip") as archive:
                self.assertTrue(any(name.endswith("dataset.json") for name in archive.namelist()))
        finally:
            os.chdir(previous)

    def test_human_reports_are_not_exported_or_overwritten(self):
        run_one("retrieval", 42, self.workspace)
        write_json(self.workspace / "study-report.json", {"data_kind": "human"})
        with self.assertRaises(LabboxError):
            export_public(self.workspace, self.workspace / "export.json")
        with self.assertRaises(LabboxError):
            run_demo(self.workspace)
        self.assertEqual(read_json(self.workspace / "study-report.json")["data_kind"], "human")

    def test_demo_generates_all_proposal_examples(self):
        result = run_demo(self.workspace)
        self.assertEqual(result["runs"], 6)
        self.assertTrue(result["validation"]["valid"])
        data = read_json(self.workspace / "data.json")
        self.assertEqual(data["study"]["paired_n"], 24)
        self.assertEqual(len(data["pods"]), 6)
        self.assertTrue((self.workspace / "evaluation-memo.md").is_file())
        self.assertTrue(all("dataset" not in run for run in data["runs"]))


class ServerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.server = make_server(Path(self.temp.name), 0)
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.thread.join(2)
        self.temp.cleanup()

    def request(self, method, path, body=None, headers=None):
        connection = http.client.HTTPConnection("127.0.0.1", self.server.server_port, timeout=10)
        connection.request(method, path, body=body, headers=headers or {})
        response = connection.getresponse()
        content = response.read()
        connection.close()
        return response.status, content

    def test_public_assets_only_and_loopback_host(self):
        self.assertEqual(self.request("GET", "/")[0], 200)
        self.assertEqual(self.request("GET", "/../config/budget.json")[0], 404)
        self.assertEqual(self.request("GET", "/experiments.sqlite3")[0], 404)
        self.assertEqual(self.request("GET", "/api/status", headers={"Host": "example.com"})[0], 403)

    def test_local_execution_requires_token_and_same_origin(self):
        status, payload = self.request("GET", "/api/status")
        self.assertEqual(status, 200)
        token = json.loads(payload)["csrf_token"]
        self.assertEqual(self.request("POST", "/api/demo", "{}", {"Content-Type": "application/json"})[0], 403)
        headers = {"Content-Type": "application/json", "X-CSRF-Token": token}
        wrong_origin = dict(headers, Origin="https://example.com")
        self.assertEqual(self.request("POST", "/api/demo", "{}", wrong_origin)[0], 403)
        self.assertEqual(self.request("POST", "/api/demo", '{"seed":true}', headers)[0], 400)
        status, payload = self.request("POST", "/api/demo", '{"seed":42}', headers)
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(payload)["runs"], 6)
        status, payload = self.request("GET", "/data.json")
        self.assertEqual(status, 200)
        self.assertEqual(len(json.loads(payload)["runs"]), 6)


if __name__ == "__main__":
    unittest.main()
