"""Open Commons Resilience Function (OCRF), reference implementation v0.1.

This module is a transparent risk-screening and workflow aid. It is NOT a
license interpreter, court, competition authority, or legal opinion. It never
terminates a license because of size, revenue, market share, or a risk score.
A legal status must be supplied as a reviewed fact by an authorized person.
"""
from __future__ import annotations
from dataclasses import dataclass, asdict
from typing import Any, Dict, List, Tuple

POLICY_VERSION = "OCRF-0.1.0"

@dataclass(frozen=True)
class PilotPolicy:
    # These are pilot governance triggers, not scientific/legal thresholds.
    top_employer_share_alert: float = 0.50
    bus_factor_alert_at_or_below: int = 2
    minimum_independent_release_paths: int = 2
    policy_version: str = POLICY_VERSION

@dataclass(frozen=True)
class LicenseEvidence:
    # Only human-reviewed legal facts can affect the license state output.
    human_reviewed: bool = False
    confirmed_breach: bool = False
    notice_issued: bool = False
    cure_effective: bool = False
    termination_effective_under_license_and_law: bool = False
    reinstatement_effective_under_license_and_law: bool = False
    reviewer_id: str = ""
    evidence_reference: str = ""

@dataclass(frozen=True)
class Snapshot:
    top_employer_share_of_merge_or_release_authority: float
    contributor_absence_factor: int
    independent_release_paths: int
    reproducible_build_passed: bool
    portable_export_test_passed: bool
    neutral_trademark_steward: bool
    multi_party_release_key_control: bool
    independent_repository_admin: bool
    succession_plan_published: bool
    license_evidence: LicenseEvidence = LicenseEvidence()
    market_conduct_indicators: Tuple[str, ...] = ()
    evidence_date: str = ""
    project_id: str = "unspecified"


def _validate(snapshot: Snapshot, policy: PilotPolicy) -> None:
    share = snapshot.top_employer_share_of_merge_or_release_authority
    if not 0.0 <= share <= 1.0:
        raise ValueError("top_employer_share must be between 0 and 1")
    if snapshot.contributor_absence_factor < 0:
        raise ValueError("contributor_absence_factor cannot be negative")
    if snapshot.independent_release_paths < 0:
        raise ValueError("independent_release_paths cannot be negative")
    if not 0.0 < policy.top_employer_share_alert <= 1.0:
        raise ValueError("policy top_employer_share_alert must be in (0, 1]")
    if policy.bus_factor_alert_at_or_below < 1:
        raise ValueError("bus factor alert must be at least 1")
    if policy.minimum_independent_release_paths < 1:
        raise ValueError("minimum independent release paths must be at least 1")


def _license_state(e: LicenseEvidence) -> Dict[str, Any]:
    """Reflect reviewed legal facts; never infer breach from project risk."""
    if not e.human_reviewed:
        return {
            "state": "LEGAL_REVIEW_REQUIRED" if e.confirmed_breach or e.termination_effective_under_license_and_law else "RIGHTS_IN_FORCE",
            "basis": "No human-reviewed legal determination supplied; no effective termination is recorded. This is not a positive compliance finding.",
            "reviewer_id": None,
            "evidence_reference": e.evidence_reference or None,
        }
    if e.reinstatement_effective_under_license_and_law or e.cure_effective:
        return {
            "state": "REINSTATED",
            "basis": "Cure/reinstatement is recorded as effective under the governing license and applicable law.",
            "reviewer_id": e.reviewer_id or None,
            "evidence_reference": e.evidence_reference or None,
        }
    if e.termination_effective_under_license_and_law:
        return {
            "state": "RIGHTS_TERMINATED_FOR_RECIPIENT",
            "basis": "An authorized reviewer records that termination is effective for this recipient under the governing license and applicable law.",
            "reviewer_id": e.reviewer_id or None,
            "evidence_reference": e.evidence_reference or None,
        }
    if e.confirmed_breach and e.notice_issued:
        return {
            "state": "NOTICE_AND_CURE",
            "basis": "A reviewed breach and notice are recorded; the applicable cure process remains to be applied.",
            "reviewer_id": e.reviewer_id or None,
            "evidence_reference": e.evidence_reference or None,
        }
    if e.confirmed_breach:
        return {
            "state": "REVIEW_OR_NOTICE_REQUIRED",
            "basis": "A reviewed breach is recorded, but no notice or effective termination is recorded.",
            "reviewer_id": e.reviewer_id or None,
            "evidence_reference": e.evidence_reference or None,
        }
    return {
        "state": "RIGHTS_IN_FORCE",
        "basis": "No confirmed breach or effective termination is recorded.",
        "reviewer_id": e.reviewer_id or None,
        "evidence_reference": e.evidence_reference or None,
    }


def evaluate(snapshot: Snapshot, policy: PilotPolicy = PilotPolicy()) -> Dict[str, Any]:
    """Evaluate a snapshot into separate license, resilience and market tracks."""
    _validate(snapshot, policy)
    alerts: List[Dict[str, str]] = []

    share = snapshot.top_employer_share_of_merge_or_release_authority
    if share >= policy.top_employer_share_alert:
        alerts.append({
            "code": "MERGE_RELEASE_AUTHORITY_CONCENTRATION",
            "severity": "WATCH",
            "reason": f"One employer controls {share:.0%} of declared merge/release authority; pilot trigger is {policy.top_employer_share_alert:.0%}.",
            "action": "Review employer affiliation, succession, and multi-party release control.",
            "not_a_finding": "This does not prove misconduct, market dominance, or a license breach.",
        })

    if 0 < snapshot.contributor_absence_factor <= policy.bus_factor_alert_at_or_below:
        alerts.append({
            "code": "MAINTAINER_CONTINUITY_RISK",
            "severity": "WATCH",
            "reason": f"The contributor-absence factor is {snapshot.contributor_absence_factor}; pilot trigger is <= {policy.bus_factor_alert_at_or_below}.",
            "action": "Create a succession plan, document release procedures, and broaden maintainer training.",
            "not_a_finding": "A low factor can reflect a small specialist team; it is not wrongdoing.",
        })

    if snapshot.independent_release_paths < policy.minimum_independent_release_paths:
        alerts.append({
            "code": "INSUFFICIENT_INDEPENDENT_RELEASE_PATHS",
            "severity": "CRITICAL",
            "reason": f"Only {snapshot.independent_release_paths} independent release paths are recorded; policy minimum is {policy.minimum_independent_release_paths}.",
            "action": "Create an independently controlled mirror and a tested release/recovery route.",
            "not_a_finding": "This is a continuity vulnerability, not a finding of anticompetitive conduct.",
        })

    if not snapshot.reproducible_build_passed:
        alerts.append({
            "code": "REPRODUCIBLE_BUILD_FAILURE",
            "severity": "AUDIT",
            "reason": "The latest independent reproducible-build test did not pass or was not demonstrated.",
            "action": "Publish build instructions, inputs, logs, and a remediation plan; rerun independently.",
            "not_a_finding": "Failure may be technical or environmental; determine cause before attributing responsibility.",
        })

    if not snapshot.portable_export_test_passed:
        alerts.append({
            "code": "DATA_PORTABILITY_TEST_FAILURE",
            "severity": "AUDIT",
            "reason": "The defined export/import test did not pass or was not demonstrated.",
            "action": "Review formats, completeness, metadata, APIs, extraction terms, and migration documentation.",
            "not_a_finding": "This is not automatically a copyright-license breach; assess contracts and applicable regulation separately.",
        })

    captured_assets = sum([
        not snapshot.neutral_trademark_steward,
        not snapshot.multi_party_release_key_control,
        not snapshot.independent_repository_admin,
    ])
    if captured_assets >= 2:
        alerts.append({
            "code": "COMMUNITY_ASSET_CONTROL_CONCENTRATION",
            "severity": "CRITICAL",
            "reason": f"{captured_assets} of 3 community-critical controls are not independently stewarded or distributed.",
            "action": "Commission governance review; separate trademark, repository administration, and release-key custody.",
            "not_a_finding": "Control concentration is a capture risk; it does not by itself prove an unlawful act.",
        })

    if not snapshot.succession_plan_published:
        alerts.append({
            "code": "NO_PUBLISHED_SUCCESSION_PLAN",
            "severity": "WATCH",
            "reason": "No public maintainer or key-custody succession plan is recorded.",
            "action": "Publish an emergency succession and credential-recovery plan.",
            "not_a_finding": "Absence of a plan is a resilience weakness, not proof of intent.",
        })

    severities = {a["severity"] for a in alerts}
    if "CRITICAL" in severities or len(alerts) >= 3:
        resilience_state = "CONTINGENCY"
        governance_action = "Activate independent mirror, fork runbook, key-recovery and asset-separation review."
    elif "AUDIT" in severities or len(alerts) >= 2:
        resilience_state = "AUDIT"
        governance_action = "Commission independent audit and publish a dated remediation plan."
    elif alerts:
        resilience_state = "WATCH"
        governance_action = "Publish the signal, evidence, owner and review date; do not impose a rights sanction."
    else:
        resilience_state = "NORMAL_MONITORING"
        governance_action = "Continue periodic testing and publish the next review date."

    market_indicators = []
    allowed_market_indicators = {
        "refusal_of_interoperability", "tying_or_bundling", "discriminatory_access",
        "data_lock_in", "exclusionary_contract_term", "acquisition_of_nascent_rival",
        "control_of_scarce_input", "retaliation_against_partner_or_contributor"
    }
    for item in snapshot.market_conduct_indicators:
        if item not in allowed_market_indicators:
            market_indicators.append({"code": "UNRECOGNIZED_MARKET_INDICATOR", "value": item,
                                      "action": "Define the indicator and attach evidence before relying on it."})
        else:
            market_indicators.append({"code": item.upper(), "value": item,
                                      "action": "Human competition-law review; determine jurisdiction, relevant market, effects and defenses."})

    if any(x["code"] != "UNRECOGNIZED_MARKET_INDICATOR" for x in market_indicators):
        market_review = "HUMAN_COMPETITION_REVIEW_REQUIRED"
    elif market_indicators:
        market_review = "INDICATOR_DEFINITION_REQUIRED"
    else:
        market_review = "NO_MARKET_REVIEW_TRIGGERED_BY_THIS_SNAPSHOT"

    return {
        "engine": "Open Commons Resilience Function",
        "engine_version": "0.1.0",
        "policy_version": policy.policy_version,
        "project_id": snapshot.project_id,
        "evidence_date": snapshot.evidence_date,
        "license": _license_state(snapshot.license_evidence),
        "resilience": {
            "state": resilience_state,
            "alerts": alerts,
            "governance_action": governance_action,
        },
        "market_review": {
            "state": market_review,
            "indicators": market_indicators,
            "warning": "OCRF does not determine monopoly, dominance, abuse, liability, or remedies.",
        },
        "downstream_rights_note": (
            "No global license switch is performed. The legal effect on downstream recipients is governed by the applicable license text and law. "
            "GPLv3 section 8, for example, states that termination of one recipient's rights does not terminate licenses of parties who received copies or rights from that recipient."
        ),
        "disclaimer": "Risk screening and workflow assistance only; not legal advice, an audit opinion, or a competition authority decision.",
    }


def evaluate_dict(data: Dict[str, Any]) -> Dict[str, Any]:
    """Convenience adapter for JSON-like input dictionaries."""
    license_data = data.get("license_evidence", {})
    snap = Snapshot(
        top_employer_share_of_merge_or_release_authority=float(data.get("top_employer_share_of_merge_or_release_authority", 0)),
        contributor_absence_factor=int(data.get("contributor_absence_factor", 0)),
        independent_release_paths=int(data.get("independent_release_paths", 0)),
        reproducible_build_passed=bool(data.get("reproducible_build_passed", False)),
        portable_export_test_passed=bool(data.get("portable_export_test_passed", False)),
        neutral_trademark_steward=bool(data.get("neutral_trademark_steward", False)),
        multi_party_release_key_control=bool(data.get("multi_party_release_key_control", False)),
        independent_repository_admin=bool(data.get("independent_repository_admin", False)),
        succession_plan_published=bool(data.get("succession_plan_published", False)),
        license_evidence=LicenseEvidence(**license_data),
        market_conduct_indicators=tuple(data.get("market_conduct_indicators", [])),
        evidence_date=str(data.get("evidence_date", "")),
        project_id=str(data.get("project_id", "unspecified")),
    )
    policy_data = data.get("policy", {})
    policy = PilotPolicy(**policy_data) if policy_data else PilotPolicy()
    return evaluate(snap, policy)
