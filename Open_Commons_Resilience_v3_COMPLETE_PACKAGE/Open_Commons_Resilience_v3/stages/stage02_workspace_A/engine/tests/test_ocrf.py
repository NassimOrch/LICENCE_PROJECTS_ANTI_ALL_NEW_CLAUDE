import unittest
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from ocrf import Snapshot, LicenseEvidence, PilotPolicy, evaluate

class OCRFTests(unittest.TestCase):
    def base(self, **overrides):
        values = dict(
            top_employer_share_of_merge_or_release_authority=0.20,
            contributor_absence_factor=5,
            independent_release_paths=2,
            reproducible_build_passed=True,
            portable_export_test_passed=True,
            neutral_trademark_steward=True,
            multi_party_release_key_control=True,
            independent_repository_admin=True,
            succession_plan_published=True,
            license_evidence=LicenseEvidence(),
            market_conduct_indicators=(),
            evidence_date="2026-12-24",
            project_id="test-project",
        )
        values.update(overrides)
        return Snapshot(**values)

    def test_clean_project_normal(self):
        result = evaluate(self.base())
        self.assertEqual(result["resilience"]["state"], "NORMAL_MONITORING")
        self.assertEqual(result["license"]["state"], "RIGHTS_IN_FORCE")

    def test_company_size_or_concentration_does_not_terminate_rights(self):
        result = evaluate(self.base(top_employer_share_of_merge_or_release_authority=0.90))
        self.assertEqual(result["license"]["state"], "RIGHTS_IN_FORCE")
        self.assertIn("MERGE_RELEASE_AUTHORITY_CONCENTRATION", [a["code"] for a in result["resilience"]["alerts"]])

    def test_no_independent_release_path_triggers_contingency_not_termination(self):
        result = evaluate(self.base(independent_release_paths=0))
        self.assertEqual(result["resilience"]["state"], "CONTINGENCY")
        self.assertEqual(result["license"]["state"], "RIGHTS_IN_FORCE")

    def test_data_portability_failure_is_not_automatically_license_breach(self):
        result = evaluate(self.base(portable_export_test_passed=False))
        self.assertEqual(result["license"]["state"], "RIGHTS_IN_FORCE")
        self.assertIn("DATA_PORTABILITY_TEST_FAILURE", [a["code"] for a in result["resilience"]["alerts"]])

    def test_unreviewed_claim_cannot_terminate_rights(self):
        ev = LicenseEvidence(confirmed_breach=True, notice_issued=True, termination_effective_under_license_and_law=True, human_reviewed=False)
        result = evaluate(self.base(license_evidence=ev))
        self.assertEqual(result["license"]["state"], "LEGAL_REVIEW_REQUIRED")

    def test_reviewed_termination_is_recipient_specific(self):
        ev = LicenseEvidence(human_reviewed=True, confirmed_breach=True, notice_issued=True,
                             termination_effective_under_license_and_law=True, reviewer_id="reviewer-1")
        result = evaluate(self.base(license_evidence=ev))
        self.assertEqual(result["license"]["state"], "RIGHTS_TERMINATED_FOR_RECIPIENT")
        self.assertIn("No global license switch", result["downstream_rights_note"])

    def test_cure_reinstates_when_recorded_as_effective(self):
        ev = LicenseEvidence(human_reviewed=True, confirmed_breach=True, notice_issued=True,
                             cure_effective=True, reviewer_id="reviewer-1")
        result = evaluate(self.base(license_evidence=ev))
        self.assertEqual(result["license"]["state"], "REINSTATED")

    def test_market_indicators_only_trigger_human_review(self):
        result = evaluate(self.base(market_conduct_indicators=("data_lock_in", "tying_or_bundling")))
        self.assertEqual(result["market_review"]["state"], "HUMAN_COMPETITION_REVIEW_REQUIRED")
        self.assertIn("does not determine monopoly", result["market_review"]["warning"])

    def test_invalid_share_rejected(self):
        with self.assertRaises(ValueError):
            evaluate(self.base(top_employer_share_of_merge_or_release_authority=1.2))

if __name__ == "__main__":
    unittest.main(verbosity=2)
