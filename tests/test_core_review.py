"""Regression checks for input integrity, pairing, money, and private summaries."""
import csv
from datetime import date, timedelta
import json
from pathlib import Path
import tempfile
import unittest

from labbox.budget import LEDGER_FIELDS, budget_report, cents
from labbox.common import LabboxError
from labbox.evaluation import FIELDS as PREDICTION_FIELDS, evaluate_predictions
from labbox.study import FIELDS as STUDY_FIELDS, analyze_study, check_approval, load_rows


class CoreReviewTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)

    def tearDown(self):
        self.temp.cleanup()

    def csv_file(self, name, fields, rows):
        path = self.root / name
        with path.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=fields)
            writer.writeheader()
            writer.writerows(rows)
        return path

    def json_file(self, name, value):
        path = self.root / name
        path.write_text(json.dumps(value), encoding="utf-8")
        return path

    def determination(self, **changes):
        record = {"status": "approved", "reference": "SYNTHETIC-TEST-DETERMINATION",
                  "scope": "engagement-study", "issued_on": date.today().isoformat()}
        record.update(changes)
        return self.json_file("determination.json", record)

    def survey_row(self, participant, phase, confidence=3, *, kind="synthetic", pod="P1"):
        return {"participant_id": participant, "pod_id": pod, "timepoint": phase,
                "confidence": str(confidence), "belonging": "3", "contributions": "2", "data_kind": kind}

    def budget_config(self):
        return self.json_file("budget.json", {"award_ceiling_usd": "5000.00", "allocations": [
            {"category": "compute", "amount_usd": "100.00"},
            {"category": "participant_incentives", "amount_usd": "100.00"},
            {"category": "student_labor", "amount_usd": "4000.00"},
            {"category": "accessibility", "amount_usd": "400.00"},
            {"category": "dissemination", "amount_usd": "400.00"}]})

    def expense(self, expense_id="E1", **changes):
        row = {"expense_id": expense_id, "category": "compute", "amount_usd": "10.00",
               "status": "pending", "approval_reference": "", "participant_id": "", "payment_method": "vendor_payment"}
        row.update(changes)
        return row

    def prediction(self, sample="Q1", model="baseline", **changes):
        row = {"sample_id": sample, "model": model, "expected": "yes", "predicted": "yes",
               "latency_ms": "10", "input_tokens": "100", "output_tokens": "20", "data_kind": "synthetic"}
        row.update(changes)
        return row

    def test_study_uses_complete_pairs_and_reports_both_attrition_directions(self):
        rows = [self.survey_row(f"S{i}", "pre", 2, pod=f"P{i % 2}") for i in range(6)]
        rows += [self.survey_row(f"S{i}", "post", 3, pod=f"P{i % 2}") for i in range(1, 6)]
        rows += [self.survey_row("POSTONLY", "post", 5, pod="P1")]
        report = analyze_study(self.csv_file("survey.csv", STUDY_FIELDS, rows), bootstrap_samples=100)
        self.assertEqual(report["baseline_n"], 6)
        self.assertEqual(report["followup_n"], 6)
        self.assertEqual(report["paired_n"], 5)
        self.assertEqual(report["missing_followup_n"], 1)
        self.assertEqual(report["post_only_n"], 1)
        self.assertAlmostEqual(report["retention_rate"], 5 / 6)
        confidence = report["outcomes"]["confidence"]
        self.assertEqual(confidence["pre_mean"], 2)
        self.assertEqual(confidence["post_mean"], 3)
        self.assertEqual(confidence["mean_change"], 1)
        self.assertEqual(confidence["ci95_pod_bootstrap"], [1, 1])
        self.assertEqual(report["marginal"]["confidence"]["pre"]["n"], 6)
        self.assertEqual(report["marginal"]["confidence"]["post"]["n"], 6)
        self.assertAlmostEqual(report["marginal"]["confidence"]["post"]["mean"], 10 / 3)
        self.assertEqual(report["marginal"]["confidence"]["post"]["median"], 3)
        self.assertEqual(report["marginal"]["confidence"]["post"]["distribution"],
                         {"1": 0, "2": 0, "3": 5, "4": 0, "5": 1})
        self.assertNotIn("POSTONLY", json.dumps(report))

    def test_study_post_only_and_small_pairs_are_explicit(self):
        rows = [self.survey_row("S1", "post")]
        report = analyze_study(self.csv_file("survey.csv", STUDY_FIELDS, rows))
        self.assertEqual(report["paired_n"], 0)
        self.assertIsNone(report["retention_rate"])
        self.assertTrue(report["outcomes"]["confidence"]["suppressed"])
        self.assertEqual(report["marginal"]["confidence"]["pre"]["n"], 0)
        self.assertIsNone(report["marginal"]["confidence"]["pre"]["mean"])
        self.assertEqual(report["marginal"]["confidence"]["post"]["mean"], 3)

    def test_synthetic_marginal_contributions_include_unpaired_records_and_range(self):
        rows = []
        for i, contributions in enumerate([0, 2, 4, 10]):
            row = self.survey_row(f"S{i}", "pre", i + 1)
            row["contributions"] = str(contributions)
            rows.append(row)
        report = analyze_study(self.csv_file("survey.csv", STUDY_FIELDS, rows))
        summary = report["marginal"]["contributions"]["pre"]
        self.assertEqual(summary, {"n": 4, "suppressed": False, "mean": 4, "median": 3.0, "min": 0, "max": 10})
        self.assertEqual(report["marginal"]["confidence"]["pre"]["median"], 2.5)
        for field in ["mean", "median", "min", "max"]:
            self.assertIsNone(report["marginal"]["contributions"]["post"][field])

    def test_human_marginal_small_phase_retains_n_and_suppresses_statistics(self):
        rows = [self.survey_row(f"S{i}", "pre", i + 1, kind="human") for i in range(4)]
        report = analyze_study(self.csv_file("human.csv", STUDY_FIELDS, rows), approval=self.determination())
        for metric in ["confidence", "belonging", "contributions"]:
            for phase, expected_n in [("pre", 4), ("post", 0)]:
                summary = report["marginal"][metric][phase]
                self.assertEqual(summary["n"], expected_n)
                self.assertTrue(summary["suppressed"])
                self.assertIsNone(summary["mean"])
                self.assertIsNone(summary["median"])
                if metric == "contributions":
                    self.assertIsNone(summary["min"])
                    self.assertIsNone(summary["max"])
                else:
                    self.assertIsNone(summary["distribution"])
                    self.assertTrue(summary["distribution_suppressed"])

    def test_human_marginal_suppresses_whole_small_cell_distribution(self):
        rows = []
        for i in range(6):
            rows += [self.survey_row(f"S{i}", "pre", 3, kind="human"),
                     self.survey_row(f"S{i}", "post", 4 if i < 5 else 2, kind="human")]
        path = self.csv_file("human.csv", STUDY_FIELDS, rows)
        report = analyze_study(path, approval=self.determination())
        before = report["marginal"]["confidence"]["pre"]
        after = report["marginal"]["confidence"]["post"]
        self.assertFalse(before["distribution_suppressed"])
        self.assertEqual(before["distribution"], {"1": 0, "2": 0, "3": 6, "4": 0, "5": 0})
        self.assertTrue(after["distribution_suppressed"])
        self.assertIsNone(after["distribution"])
        self.assertFalse(after["suppressed"])
        self.assertIsNotNone(after["mean"])
        strict = analyze_study(path, approval=self.determination(), min_cell=7)
        self.assertTrue(strict["marginal"]["confidence"]["pre"]["suppressed"])
        self.assertIsNone(strict["marginal"]["confidence"]["pre"]["mean"])

    def test_study_rejects_duplicate_mixed_and_changed_pod_rows(self):
        cases = [
            [self.survey_row("S1", "pre"), self.survey_row("S1", "pre")],
            [self.survey_row("S1", "pre"), self.survey_row("S1", "post", pod="P2")],
            [self.survey_row("S1", "pre"), self.survey_row("S1", "post", kind="human")],
        ]
        for rows in cases:
            with self.subTest(rows=rows), self.assertRaises(LabboxError):
                load_rows(self.csv_file("survey.csv", STUDY_FIELDS, rows))

    def test_study_rejects_missing_and_nonfinite_item_values(self):
        for value in ["", "NaN", "Infinity", "0", "6", "3.5"]:
            with self.subTest(value=value), self.assertRaises(LabboxError):
                load_rows(self.csv_file("survey.csv", STUDY_FIELDS, [self.survey_row("S1", "pre", value)]))

    def test_study_option_types_are_validated(self):
        path = self.csv_file("survey.csv", STUDY_FIELDS, [self.survey_row("S1", "pre")])
        for options in [{"min_cell": float("nan")}, {"min_cell": 5.0}, {"bootstrap_samples": 200.0},
                        {"bootstrap_samples": True}, {"seed": True}, {"seed": -1}]:
            with self.subTest(options=options), self.assertRaises(LabboxError):
                analyze_study(path, **options)

    def test_human_input_requires_a_current_scoped_record(self):
        path = self.csv_file("human.csv", STUDY_FIELDS, [self.survey_row("S1", "pre", kind="human")])
        with self.assertRaises(LabboxError):
            analyze_study(path)
        for changes in [{"reference": None}, {"reference": " "}, {"status": []}, {"status": "pending"},
                        {"scope": "different-study"}, {"issued_on": (date.today() + timedelta(days=1)).isoformat()},
                        {"expires_on": (date.today() - timedelta(days=1)).isoformat()}]:
            with self.subTest(changes=changes), self.assertRaises(LabboxError):
                check_approval(self.determination(**changes))

    def test_human_small_direction_cell_suppresses_entire_partition(self):
        rows = []
        for i in range(6):
            rows += [self.survey_row(f"S{i}", "pre", 3, kind="human"),
                     self.survey_row(f"S{i}", "post", 4 if i < 5 else 2, kind="human")]
        report = analyze_study(self.csv_file("human.csv", STUDY_FIELDS, rows), approval=self.determination())
        result = report["outcomes"]["confidence"]
        self.assertFalse(result["suppressed"])
        self.assertTrue(result["change_counts_suppressed"])
        for field in ["improved_n", "unchanged_n", "declined_n"]:
            self.assertIsNone(result[field])
        self.assertIsNone(result["ci95_pod_bootstrap"], "A single pod does not support a pod-resampling interval")
        self.assertEqual(report["data_kind"], "human")

    def test_money_is_exact_including_long_fractional_values(self):
        self.assertEqual(cents("12.3400"), 1234)
        self.assertEqual(cents("0"), 0)
        self.assertEqual(cents("5000"), 500000)
        for value in ["-1", "NaN", "Infinity", "2.675", "4999.999999999999999999999999999", "1e-9999999", True, None]:
            with self.subTest(value=value), self.assertRaises(LabboxError):
                cents(value)

    def test_budget_structural_errors_are_actionable(self):
        malformed = [[], {"award_ceiling_usd": 5000, "allocations": {}},
                     {"award_ceiling_usd": 5000, "allocations": [1]},
                     {"award_ceiling_usd": 5000, "allocations": [{"category": [], "amount_usd": 5}]}]
        for config in malformed:
            with self.subTest(config=config), self.assertRaises(LabboxError):
                budget_report(self.json_file("bad.json", config))

    def test_ledger_keeps_paid_approved_and_pending_separate(self):
        rows = [self.expense("P", status="paid", approval_reference="CRI-TEST-P", amount_usd="10"),
                self.expense("A", status="approved", approval_reference="CRI-TEST-A", amount_usd="20"),
                self.expense("N", amount_usd="30"), self.expense("R", status="rejected", amount_usd="90")]
        report = budget_report(self.budget_config(), self.csv_file("ledger.csv", LEDGER_FIELDS, rows))
        self.assertEqual(report["recorded_paid_usd"], 10)
        self.assertEqual(report["recorded_approved_unpaid_usd"], 20)
        self.assertEqual(report["recorded_pending_usd"], 30)
        self.assertEqual(report["ledger_rows"], 4)
        self.assertEqual(report["data_kind"], "planning")

    def test_ledger_rejects_unapproved_paid_duplicate_and_overallocated_entries(self):
        cases = [[self.expense(status="paid")],
                 [self.expense(), self.expense()],
                 [self.expense(amount_usd="101")],
                 [self.expense(status="approved", approval_reference="CRI-TEST", payment_method="")]]
        for rows in cases:
            with self.subTest(rows=rows), self.assertRaises(LabboxError):
                budget_report(self.budget_config(), self.csv_file("ledger.csv", LEDGER_FIELDS, rows))

    def test_ledger_enforces_student_worker_gift_card_and_incentive_rules(self):
        cases = [[self.expense(category="student_labor", payment_method="reimbursement")],
                 [self.expense(payment_method="Gift Card")],
                 [self.expense(category="participant_incentives", amount_usd="31", participant_id="S1")],
                 [self.expense(category="participant_incentives", participant_id="person@example.invalid")],
                 [self.expense("A", category="participant_incentives", participant_id="S1", amount_usd="20"),
                  self.expense("B", category="participant_incentives", participant_id="S1", amount_usd="15")]]
        for rows in cases:
            with self.subTest(rows=rows), self.assertRaises(LabboxError):
                budget_report(self.budget_config(), self.csv_file("ledger.csv", LEDGER_FIELDS, rows))

    def test_rejected_incentive_is_not_a_commitment_or_duplicate_payment(self):
        rows = [self.expense("R", category="participant_incentives", participant_id="S1", amount_usd="20", status="rejected"),
                self.expense("P", category="participant_incentives", participant_id="S1", amount_usd="20", status="paid", approval_reference="CRI-TEST")]
        report = budget_report(self.budget_config(), self.csv_file("ledger.csv", LEDGER_FIELDS, rows))
        self.assertEqual(report["recorded_paid_usd"], 20)
        self.assertEqual(report["recorded_pending_usd"], 0)

    def test_saved_prediction_common_sample_denominator(self):
        rows = [self.prediction("Q1", "A"), self.prediction("Q2", "A", predicted="no"), self.prediction("Q1", "B")]
        report = evaluate_predictions(self.csv_file("predictions.csv", PREDICTION_FIELDS, rows))
        models = {model["id"]: model for model in report["models"]}
        self.assertFalse(report["sample_coverage_equal"])
        self.assertEqual(report["common_sample_n"], 1)
        self.assertEqual(models["A"]["metrics"]["accuracy"], 0.5)
        self.assertEqual(models["A"]["metrics"]["common_sample_accuracy"], 1)
        self.assertEqual(models["B"]["metrics"]["common_sample_accuracy"], 1)

    def test_prediction_labels_are_case_sensitive_and_cost_uses_per_million_prices(self):
        row = self.prediction(expected="Yes", predicted="yes", input_tokens="600", output_tokens="400")
        report = evaluate_predictions(self.csv_file("predictions.csv", PREDICTION_FIELDS, [row]), "2", "5")
        metrics = report["models"][0]["metrics"]
        self.assertEqual(metrics["accuracy"], 0)
        self.assertAlmostEqual(metrics["estimated_cost_usd"], 0.0032)

    def test_prediction_rejects_inconsistent_truth_duplicate_and_mixed_provenance(self):
        cases = [[self.prediction(), self.prediction()],
                 [self.prediction(model="A"), self.prediction(model="B", expected="no")],
                 [self.prediction("Q1"), self.prediction("Q2", data_kind="public")],
                 [self.prediction(sample="   ")]]
        for rows in cases:
            with self.subTest(rows=rows), self.assertRaises(LabboxError):
                evaluate_predictions(self.csv_file("predictions.csv", PREDICTION_FIELDS, rows))

    def test_prediction_rejects_nonfinite_values_and_cost_overflow(self):
        for changes in [{"latency_ms": "NaN"}, {"latency_ms": "Infinity"}, {"latency_ms": "-1"},
                        {"input_tokens": "1.5"}, {"output_tokens": "²"}, {"input_tokens": "-1"}]:
            with self.subTest(changes=changes), self.assertRaises(LabboxError):
                evaluate_predictions(self.csv_file("predictions.csv", PREDICTION_FIELDS, [self.prediction(**changes)]))
        path = self.csv_file("predictions.csv", PREDICTION_FIELDS, [self.prediction()])
        for price in ["NaN", "Infinity", "-1", "1e400", "1e999999", None]:
            with self.subTest(price=price), self.assertRaises(LabboxError):
                evaluate_predictions(path, price, "0")

    def test_prediction_human_scope_is_distinct_from_engagement(self):
        path = self.csv_file("human-predictions.csv", PREDICTION_FIELDS, [self.prediction(data_kind="human")])
        with self.assertRaises(LabboxError):
            evaluate_predictions(path)
        with self.assertRaises(LabboxError):
            evaluate_predictions(path, approval=self.determination())
        report = evaluate_predictions(path, approval=self.determination(scope="prediction-evaluation"))
        self.assertEqual(report["data_kind"], "human")


if __name__ == "__main__":
    unittest.main()
