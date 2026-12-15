"""Behavioral checks for incremental routing with fictional deck receipts."""
import copy
import unittest
from plan_updates import plan, read_index
from pathlib import Path


class UpdatePlanning(unittest.TestCase):
    def setUp(self):
        self.rows = [dict(row=1, courses="All", added="2026-10-15"),
                     dict(row=2, courses="Biology", added="2026-11-12"),
                     dict(row=3, courses="All", added="2026-11-12")]
        self.receipt = dict(schema_version=1, deck_id="fictional_teacher_deck", course="Biology",
                            checked_at="2026-11-20T12:00:00-05:00", deck_revision="rev1",
                            baseline_verified=True, through_row=2, open_rows=[2],
                            baseline_evidence=["private saved baseline audit at rev1"],
                            rows={"1": dict(status="verified", reason="Saved check passed", deck_revision="rev1", evidence=["slide_example/object_example"]),
                                  "2": dict(status="open", reason="Native operation unavailable", deck_revision="rev1", evidence=["simulation controls not verified"])})

    def run_plan(self, receipt=None, revision="rev1", course="Biology"):
        return plan(self.rows, "fictional_teacher_deck", course, revision, receipt)

    def test_unknown_deck_requires_baseline_and_course_scoped_updates(self):
        out = self.run_plan(course="Anatomy")
        self.assertTrue(out["baseline_required"])
        self.assertEqual([r["row"] for r in out["pending"]], [1, 3])

    def test_open_checks_and_same_day_new_rows_are_both_pending(self):
        out = self.run_plan(self.receipt)
        self.assertEqual(out["job"], "catch_up")
        self.assertEqual([r["row"] for r in out["pending"]], [2, 3])

    def test_other_deck_receipt_cannot_skip_work(self):
        self.receipt["deck_id"] = "another_teacher_deck"
        with self.assertRaises(ValueError):
            self.run_plan(self.receipt)

    def test_revision_drift_requires_reconciliation(self):
        out = self.run_plan(self.receipt, revision="teacher_edit_rev2")
        self.assertEqual(out["job"], "reconcile_revision")
        self.assertEqual(len(out["pending"]), 3)

    def test_partial_baseline_cannot_use_incremental_route(self):
        self.receipt["baseline_verified"] = False
        self.assertEqual(self.run_plan(self.receipt)["job"], "full_check")

    def test_missing_row_cannot_be_hidden_by_high_water_mark(self):
        del self.receipt["rows"]["1"]
        with self.assertRaises(ValueError):
            self.run_plan(self.receipt)

    def test_open_list_cannot_hide_unfinished_work(self):
        self.receipt["open_rows"] = []
        with self.assertRaises(ValueError):
            self.run_plan(self.receipt)

    def test_verified_checks_need_evidence(self):
        self.receipt["rows"]["1"]["evidence"] = []
        with self.assertRaises(ValueError):
            self.run_plan(self.receipt)

    def test_baseline_flag_without_evidence_cannot_skip_earlier_rules(self):
        del self.receipt["baseline_evidence"]
        with self.assertRaises(ValueError):
            self.run_plan(self.receipt)

    def test_verification_timestamp_requires_timezone(self):
        self.receipt["checked_at"] = "2026-11-20T12:00:00"
        with self.assertRaises(ValueError):
            self.run_plan(self.receipt)

    def test_changing_only_checkpoint_revision_cannot_refresh_old_checks(self):
        self.receipt["deck_revision"] = "rev2"
        with self.assertRaises(ValueError):
            self.run_plan(self.receipt, revision="rev2")

    def test_unchanged_checks_can_be_carried_after_explicit_reconciliation(self):
        self.receipt["deck_revision"] = "rev2"
        for entry in self.receipt["rows"].values():
            entry["reconciled_at_revision"] = "rev2"
            entry["reconciliation_evidence"] = ["private object comparison: only unrelated teacher title changed"]
        self.assertEqual(self.run_plan(self.receipt, revision="rev2")["job"], "catch_up")

    def test_missing_per_row_revision_or_reason_is_invalid(self):
        for field in ["deck_revision", "reason"]:
            r = copy.deepcopy(self.receipt)
            del r["rows"]["1"][field]
            with self.assertRaises(ValueError):
                self.run_plan(r)

    def test_plan_never_mutates_receipt_or_claims_completion(self):
        before = copy.deepcopy(self.receipt)
        out = self.run_plan(self.receipt)
        self.assertEqual(before, self.receipt)
        self.assertFalse(out["may_mark_complete"])

    def test_quality_review_recurs_after_a_full_unchanged_checkpoint(self):
        base = Path(__file__).resolve().parents[1] / "reference"
        self.rows = read_index(base / "whats-new.md")
        quality = next(row for row in self.rows if row["row"] == 31)
        self.assertIn("21-instructional-quality.md", quality["read"])
        self.assertTrue((base / "21-instructional-quality.md").is_file())
        for course in ("Biology", "A&P", "Forensics"):
            with self.subTest(course=course):
                receipt = dict(self.receipt, course=course, through_row=len(self.rows),
                               rows={str(r["row"]): dict(self.receipt["rows"]["1"])
                                     for r in self.rows}, open_rows=[])
                result = self.run_plan(receipt, course=course)
                self.assertEqual(result["pending"], [quality])
                self.assertFalse(result["may_mark_complete"])
                receipt["rows"]["1"]["status"] = "open"
                receipt["open_rows"] = [1]
                self.assertEqual([row["row"] for row in self.run_plan(
                    receipt, course=course)["pending"]], [1, 31])

    def test_real_index_has_stable_consecutive_rows(self):
        rows = read_index(Path(__file__).resolve().parents[1] / "reference/whats-new.md")
        self.assertGreaterEqual(len(rows), 19)


if __name__ == "__main__":
    unittest.main()
