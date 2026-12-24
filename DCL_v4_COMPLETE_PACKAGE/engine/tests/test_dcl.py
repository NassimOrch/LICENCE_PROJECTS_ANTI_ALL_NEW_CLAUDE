import unittest
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from datetime import datetime, timezone, timedelta
from dcl import Indicator, LicenseState, assess, policy_hash

NOW = datetime(2026, 12, 24, tzinfo=timezone.utc)
STAMP = "2026-12-20T00:00:00Z"

class DCLTests(unittest.TestCase):
    def test_clean_company_stays_free(self):
        r = assess([], NOW)
        self.assertEqual(r.state, LicenseState.FREE)
        self.assertEqual(r.score, 0)

    def test_company_size_is_not_an_indicator(self):
        # No size/revenue input exists in the engine by design.
        r = assess([], NOW)
        self.assertEqual(r.state, LicenseState.FREE)

    def test_single_unverified_tip_cannot_force_paid_or_freeze(self):
        items = [Indicator("i1", "enclosure_lock_in", 5, "unverified_tip", STAMP)]
        r = assess(items, NOW)
        self.assertLess(r.score, 20)
        self.assertEqual(r.state, LicenseState.LIGHT_RESTRICTION)
        self.assertNotIn(r.state, {LicenseState.PROVISIONAL_PAID, LicenseState.FROZEN})


    def test_tiny_positive_signal_cannot_round_back_to_free(self):
        very_old = (NOW - timedelta(days=1400)).isoformat().replace("+00:00", "Z")
        item = Indicator("tiny", "enclosure_lock_in", 1, "unverified_tip", very_old)
        r = assess([item], NOW)
        self.assertGreater(r.effective_indicators, 0)
        self.assertEqual(r.score, 0.01)
        self.assertEqual(r.state, LicenseState.LIGHT_RESTRICTION)

    def test_active_signal_cannot_underflow_back_to_free(self):
        # Extreme age drives the floating-point freshness term to zero;
        # an un-rebutted indicator must still not restore FREE status.
        ancient = (NOW - timedelta(days=200000)).isoformat().replace("+00:00", "Z")
        item = Indicator("ancient", "enclosure_lock_in", 1, "unverified_tip", ancient)
        r = assess([item], NOW)
        self.assertGreater(r.effective_indicators, 0)
        self.assertEqual(r.score, 0.01)
        self.assertEqual(r.state, LicenseState.LIGHT_RESTRICTION)

    def test_state_threshold_boundaries(self):
        from dcl import state_for_score
        self.assertEqual(state_for_score(0), LicenseState.FREE)
        self.assertEqual(state_for_score(0.01), LicenseState.LIGHT_RESTRICTION)
        self.assertEqual(state_for_score(19.99), LicenseState.LIGHT_RESTRICTION)
        self.assertEqual(state_for_score(20), LicenseState.MEDIUM_RESTRICTION)
        self.assertEqual(state_for_score(40), LicenseState.STRONG_RESTRICTION)
        self.assertEqual(state_for_score(60), LicenseState.PROVISIONAL_PAID)
        self.assertEqual(state_for_score(80), LicenseState.FROZEN)

    def test_repeated_multi_domain_signals_raise_state(self):
        items = [
            Indicator("i1", "enclosure_lock_in", 5, "public_artifact", STAMP, recurrences=4),
            Indicator("i2", "anti_fork_compatibility", 5, "public_artifact", STAMP, recurrences=4),
            Indicator("i3", "governance_capture", 5, "corroborated_report", STAMP, recurrences=3),
            Indicator("i4", "retaliation_exclusion", 5, "independent_reproduction", STAMP, recurrences=3),
        ]
        r = assess(items, NOW)
        self.assertIn(r.state, {LicenseState.PROVISIONAL_PAID, LicenseState.FROZEN})

    def test_accepted_rebuttal_removes_indicator(self):
        items = [Indicator("i1", "enclosure_lock_in", 5, "public_artifact", STAMP, rebuttal_status="accepted")]
        r = assess(items, NOW)
        self.assertEqual(r.state, LicenseState.FREE)
        self.assertEqual(r.rebutted_indicators, 1)

    def test_nonresponse_adds_transparency_signal(self):
        items = [Indicator("i1", "enclosure_lock_in", 2, "corroborated_report", STAMP,
                           rebuttal_status="not_submitted", rebuttal_deadline_passed=True)]
        r = assess(items, NOW)
        self.assertEqual(r.nonresponse_indicators, 1)
        self.assertGreater(r.category_scores["transparency_obstruction"], 0)

    def test_old_signals_decay(self):
        fresh = [Indicator("i1", "enclosure_lock_in", 5, "public_artifact", STAMP)]
        old = [Indicator("i1", "enclosure_lock_in", 5, "public_artifact", "2025-12-24T00:00:00Z")]
        self.assertGreater(assess(fresh, NOW).score, assess(old, NOW).score)

    def test_policy_hash_is_stable(self):
        self.assertEqual(policy_hash(), policy_hash())
        self.assertEqual(len(policy_hash()), 64)

    def test_downstream_protection_is_explicit_for_frozen_state(self):
        items = [
            Indicator(f"i{k}", category, 5, "public_artifact", STAMP, recurrences=4)
            for k, category in enumerate([
                "enclosure_lock_in", "anti_fork_compatibility", "asymmetric_extraction",
                "governance_capture", "retaliation_exclusion", "transparency_obstruction",
                "systemic_dependency"])
        ]
        r = assess(items, NOW)
        self.assertEqual(r.state, LicenseState.FROZEN)
        self.assertTrue(any("downstream grants" in a for a in r.actions))

if __name__ == "__main__":
    unittest.main()
