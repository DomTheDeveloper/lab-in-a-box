import hashlib
import json
import math
from pathlib import Path
import unittest

from labbox.experiments import PODS, run_pod


class ExperimentTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.results = {pod["id"]: run_pod(pod["id"], 42) for pod in PODS}

    def test_six_unique_pods_have_complete_contract(self):
        self.assertEqual(len(PODS), 6)
        self.assertEqual(len({pod["id"] for pod in PODS}), 6)
        for pod_id, result in self.results.items():
            with self.subTest(pod=pod_id):
                self.assertEqual(result["pod_id"], pod_id)
                self.assertEqual(result["data_kind"], "synthetic")
                self.assertEqual(result["seed"], 42)
                self.assertGreater(result["sample_size"], 0)
                self.assertGreaterEqual(len(result["models"]), 2)
                self.assertTrue(result["question"])
                self.assertTrue(result["method"])
                self.assertTrue(result["limitations"])
                json.dumps(result, allow_nan=False)
                for model in result["models"]:
                    self.assertTrue(model["predictions"])
                    self.assertEqual(model["metrics"]["external_api_calls"], 0)
                    self.assertEqual(model["metrics"]["api_cost_usd"], 0)
                    for value in model["metrics"].values():
                        self.assertTrue(value is None or isinstance(value, (int, float)))
                        self.assertFalse(isinstance(value, bool))
                        if value is not None:
                            self.assertTrue(math.isfinite(value))

    def test_hashes_are_of_exported_datasets(self):
        for result in self.results.values():
            canonical = json.dumps(result["dataset"], sort_keys=True, separators=(",", ":"), allow_nan=False).encode()
            self.assertEqual(result["dataset_digest"], hashlib.sha256(canonical).hexdigest())

    def test_same_seed_is_exactly_reproducible_and_new_seed_changes_data(self):
        for pod_id, first in self.results.items():
            with self.subTest(pod=pod_id):
                self.assertEqual(first, run_pod(pod_id, 42))
                self.assertNotEqual(first["dataset_digest"], run_pod(pod_id, 43)["dataset_digest"])

    def test_invalid_pod_and_seed_are_rejected(self):
        with self.assertRaises(ValueError):
            run_pod("not-a-pod")
        for invalid in ["42", 4.2, True]:
            with self.assertRaises(ValueError):
                run_pod("retrieval", invalid)

    def test_qa_includes_negatives_paraphrases_and_nonperfect_extraction(self):
        result = self.results["llm-evaluation"]
        questions = result["dataset"]["questions"]
        self.assertTrue(any(row["gold_fact_id"] is None for row in questions))
        models = {model["id"]: model for model in result["models"]}
        self.assertGreater(models["grounded"]["metrics"]["accuracy"], models["scripted"]["metrics"]["accuracy"])
        self.assertLess(models["grounded"]["metrics"]["accuracy"], 1)
        facts = {row["id"]: row for row in result["dataset"]["facts"]}
        for prediction in models["grounded"]["predictions"]:
            if prediction["source_id"]:
                self.assertEqual(prediction["answer"], facts[prediction["source_id"]]["answer"])

    def test_retrieval_rankings_cover_each_document_once(self):
        result = self.results["retrieval"]
        docs = {doc["id"] for doc in result["dataset"]["documents"]}
        for model in result["models"]:
            for row in model["predictions"]:
                self.assertEqual(set(row["retrieved_document_ids"]), docs)
                self.assertEqual(len(row["retrieved_document_ids"]), len(docs))
                self.assertEqual(row["scores"], sorted(row["scores"], reverse=True))
            for metric in ["mrr", "recall_at_3", "top1_accuracy"]:
                self.assertGreaterEqual(model["metrics"][metric], 0)
                self.assertLessEqual(model["metrics"][metric], 1)

    def test_multimodal_training_and_evaluation_are_disjoint(self):
        result = self.results["multimodal"]
        train_ids = {row["id"] for row in result["dataset"]["train"]}
        test_ids = {row["id"] for row in result["dataset"]["test"]}
        self.assertEqual(len(train_ids), 90)
        self.assertEqual(len(test_ids), 45)
        self.assertFalse(train_ids & test_ids)
        for model in result["models"]:
            self.assertEqual(set(model["fitted_parameters"]["training_ids"]), train_ids)
            self.assertEqual({row["example_id"] for row in model["predictions"]}, test_ids)
            self.assertEqual(model["metrics"]["test_count"], 45)

    def test_hci_pairs_and_order_are_balanced(self):
        result = self.results["hci"]
        trials = result["dataset"]["trials"]
        ids = {row["participant_id"] for row in trials}
        self.assertEqual(len(ids), 24)
        for participant in ids:
            rows = [row for row in trials if row["participant_id"] == participant]
            self.assertEqual({row["condition"] for row in rows}, {"baseline", "guided"})
            self.assertEqual({row["order"] for row in rows}, {1, 2})
        self.assertEqual(sum(row["condition"] == "guided" and row["order"] == 1 for row in trials), 12)
        self.assertEqual(result["paired_time_comparison"]["n"], 24)

    def test_curation_audit_accounts_for_every_input_and_keeps_unique_valid_rows(self):
        result = self.results["data-curation"]
        raw = result["dataset"]["raw_records"]
        cleaned = result["artifacts"]["cleaned_records"]
        audit = result["artifacts"]["audit_log"]
        self.assertEqual(len(raw), 66)
        self.assertEqual(len(audit), len(raw))
        self.assertEqual(sum(row["action"] != "drop" for row in audit), len(cleaned))
        self.assertEqual(len({row["sample_id"] for row in cleaned}), len(cleaned))
        self.assertTrue(any(row["action"] == "normalize" for row in audit))
        self.assertTrue(any(row["reason"] == "duplicate_sample_id" for row in audit))
        for row in cleaned:
            self.assertIsInstance(row["temperature_c"], float)
            self.assertTrue(-20 <= row["temperature_c"] <= 60)
            self.assertIn(row["category"], {"warm", "cool"})

    def test_engagement_complete_pairs_and_missingness_are_explicit(self):
        result = self.results["engagement"]
        people = result["dataset"]["participants"]
        self.assertEqual(len(people), 24)
        self.assertEqual(len({row["pod_id"] for row in people}), 6)
        self.assertEqual(result["analysis"]["complete_case_count"], 22)
        self.assertEqual(result["analysis"]["missing_post_count"], 2)
        before, after = result["models"]
        self.assertEqual({row["participant_id"] for row in before["predictions"]},
                         {row["participant_id"] for row in after["predictions"]})
        self.assertEqual(len(result["dataset"]["weekly_activity"]), 24 * 8)

    def test_every_pod_has_completed_reference_documents(self):
        root = Path(__file__).resolve().parents[1]
        for pod in PODS:
            for name in ["README.md", "model-card.md", "data-card.md", "config.json"]:
                path = root / "pods" / pod["id"] / name
                self.assertTrue(path.is_file(), str(path))
            config = json.loads((root / "pods" / pod["id"] / "config.json").read_text())
            self.assertEqual(config["pod_id"], pod["id"])
            self.assertEqual(config["data_kind"], "synthetic")


if __name__ == "__main__":
    unittest.main()
