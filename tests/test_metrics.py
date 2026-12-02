import math
import unittest

from labbox.metrics import accuracy, classification_metrics, cohen_kappa, mean_reciprocal_rank, paired_summary, recall_at_k


class MetricTests(unittest.TestCase):
    def test_accuracy_counts_matches(self):
        self.assertEqual(accuracy(["a", "b", "b", "c"], ["a", "a", "b", "c"]), 0.75)
        self.assertIsNone(accuracy([], []))
        with self.assertRaises(ValueError):
            accuracy([1], [])

    def test_macro_classification_from_known_confusion_matrix(self):
        result = classification_metrics(["cat", "cat", "dog", "dog"], ["cat", "dog", "dog", "dog"])
        self.assertEqual(result["accuracy"], 0.75)
        self.assertAlmostEqual(result["macro_precision"], 5 / 6)
        self.assertAlmostEqual(result["macro_recall"], 0.75)
        self.assertAlmostEqual(result["macro_f1"], (2 / 3 + 0.8) / 2)
        self.assertEqual(result["sample_count"], 4)

    def test_predicted_only_class_is_included_in_macro_denominator(self):
        result = classification_metrics(["a", "a"], ["a", "b"])
        self.assertAlmostEqual(result["macro_precision"], 0.5)
        self.assertAlmostEqual(result["macro_recall"], 0.25)
        self.assertAlmostEqual(result["macro_f1"], 1 / 3)
        self.assertIsNone(classification_metrics([], [])["macro_f1"])

    def test_retrieval_has_known_mrr_and_recall(self):
        rankings = [["x", "a", "b"], ["c", "z", "d"], ["x", "y", "z"]]
        relevant = [["a", "b"], ["c", "d"], ["no-match"]]
        self.assertAlmostEqual(mean_reciprocal_rank(rankings, relevant), 0.5)
        self.assertAlmostEqual(recall_at_k(rankings, relevant, 2), 1 / 3)
        self.assertAlmostEqual(recall_at_k(rankings, relevant, 3), 2 / 3)

    def test_retrieval_empty_and_duplicate_edge_cases(self):
        self.assertIsNone(mean_reciprocal_rank([], []))
        self.assertIsNone(recall_at_k([["a"]], [[]]))
        self.assertEqual(mean_reciprocal_rank([["a"]], [[]]), 0)
        self.assertEqual(recall_at_k([["a", "a"]], [["a", "b"]], 2), 0.5)
        for invalid in [0, -1, 2.0, True]:
            with self.assertRaises(ValueError):
                recall_at_k([["a"]], [["a"]], invalid)
        with self.assertRaises(ValueError):
            mean_reciprocal_rank([["a"]], [])

    def test_kappa_known_table_and_undefined_cases(self):
        self.assertAlmostEqual(cohen_kappa(["a", "a", "b", "b"], ["a", "b", "b", "b"]), 0.5)
        self.assertEqual(cohen_kappa(["a", "b"], ["a", "b"]), 1.0)
        self.assertIsNone(cohen_kappa(["same", "same"], ["same", "same"]))
        self.assertIsNone(cohen_kappa([], []))

    def test_paired_change_direction_and_constant_interval(self):
        result = paired_summary([1, 3, 7], [3, 5, 9], seed=7, resamples=100)
        self.assertEqual(result["n"], 3)
        self.assertEqual(result["mean_change"], 2)
        self.assertEqual(result["median_change"], 2)
        self.assertEqual(result["sd_change"], 0)
        self.assertEqual(result["ci_low"], 2)
        self.assertEqual(result["ci_high"], 2)
        self.assertIsNone(result["standardized_change"])

    def test_paired_bootstrap_is_seeded_and_finite(self):
        first = paired_summary([1, 2, 3, 4, 5], [2, 4, 2, 4, 8], seed=11)
        second = paired_summary([1, 2, 3, 4, 5], [2, 4, 2, 4, 8], seed=11)
        self.assertEqual(first, second)
        self.assertEqual(first["mean_change"], 1)
        self.assertLessEqual(first["ci_low"], first["ci_high"])
        self.assertTrue(math.isfinite(first["standardized_change"]))

    def test_paired_empty_singleton_and_invalid_inputs(self):
        self.assertIsNone(paired_summary([], [])["mean_change"])
        singleton = paired_summary([4], [2])
        self.assertEqual(singleton["mean_change"], -2)
        self.assertIsNone(singleton["ci_low"])
        self.assertEqual(singleton["bootstrap_resamples"], 0)
        for bad in [float("nan"), float("inf"), True, "1"]:
            with self.assertRaises(ValueError):
                paired_summary([1, bad], [2, 3])
        with self.assertRaises(ValueError):
            paired_summary([1], [2, 3])
        with self.assertRaises(ValueError):
            paired_summary([1], [2], confidence=1)
        with self.assertRaises(ValueError):
            paired_summary([1], [2], resamples=99)


if __name__ == "__main__":
    unittest.main()
