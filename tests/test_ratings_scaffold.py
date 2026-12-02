import csv
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from labbox.common import LabboxError, read_json
from labbox.ratings import FIELDS, analyze_ratings
from labbox.scaffold import create_pod


class RatingAndScaffoldTests(unittest.TestCase):
    def test_agreement_uses_only_complete_original_pairs(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "ratings.csv"
            with path.open("w", encoding="utf-8", newline="") as handle:
                writer = csv.writer(handle)
                writer.writerow(FIELDS)
                for i, (a, b) in enumerate([(1, 1), (1, 2), (2, 2), (2, 1)]):
                    writer.writerow([f"A{i}", "R1", "evidence", a, "synthetic"])
                    writer.writerow([f"A{i}", "R2", "evidence", b, "synthetic"])
                writer.writerow(["A9", "R1", "evidence", 3, "synthetic"])
            report = analyze_ratings(path)["criteria"]["evidence"]
            self.assertEqual(report["paired_n"], 4)
            self.assertEqual(report["incomplete_n"], 1)
            self.assertEqual(report["agreement"], 0.5)
            self.assertEqual(report["cohen_kappa"], 0)

    def test_scaffold_executes_and_refuses_overwrite(self):
        with tempfile.TemporaryDirectory() as folder:
            output = Path(folder) / "new-pod"
            create_pod("new-pod", output)
            subprocess.run([sys.executable, str(output / "experiment.py")], check=True, capture_output=True)
            result = read_json(output / "results.json")
            self.assertEqual(result["data_kind"], "synthetic")
            self.assertEqual(result["n"], 6)
            with self.assertRaises(LabboxError):
                create_pod("new-pod", output)


if __name__ == "__main__":
    unittest.main()
