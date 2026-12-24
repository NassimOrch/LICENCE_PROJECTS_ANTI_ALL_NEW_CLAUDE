"""Reference engine for the Dynamic Commons License (DCL) v0.1.

This is a transparent prototype, not a legal decision-maker. It computes a
provisional, entity-specific license state from recorded indicators and
accepted rebuttals. It does not decide whether an antitrust infringement has
occurred and cannot disable independently distributed copies of source code.
"""
from __future__ import annotations

from dataclasses import dataclass, asdict
from datetime import datetime, timezone
from enum import Enum
from typing import Iterable, Optional
import hashlib
import json

POLICY_VERSION = "DCL-POLICY-0.1.1"

CATEGORY_WEIGHTS = {
    "enclosure_lock_in": 22,
    "anti_fork_compatibility": 18,
    "asymmetric_extraction": 16,
    "governance_capture": 14,
    "retaliation_exclusion": 12,
    "transparency_obstruction": 10,
    "systemic_dependency": 8,
}

SOURCE_RELIABILITY = {
    # Reliability means traceability/reproducibility of the signal, not proof
    # of a legal violation. Weak signals can add small suspicion points.
    "public_artifact": 1.00,
    "independent_reproduction": 0.90,
    "corroborated_report": 0.70,
    "single_source_report": 0.40,
    "unverified_tip": 0.20,
}

class LicenseState(str, Enum):
    FREE = "FREE"
    LIGHT_RESTRICTION = "LIGHT_RESTRICTION"
    MEDIUM_RESTRICTION = "MEDIUM_RESTRICTION"
    STRONG_RESTRICTION = "STRONG_RESTRICTION"
    PROVISIONAL_PAID = "PROVISIONAL_PAID"
    FROZEN = "FROZEN"

@dataclass(frozen=True)
class Indicator:
    indicator_id: str
    category: str
    severity: int                    # 1..5
    source_class: str                # SOURCE_RELIABILITY key
    observed_at: str                 # ISO-8601 UTC timestamp
    recurrences: int = 1             # 1..4
    impact_factor: float = 1.0       # 0.8..1.25
    rebuttal_status: str = "pending" # pending|accepted|rejected|not_submitted
    rebuttal_deadline_passed: bool = False
    public_reference: str = ""       # URL or digest; never private personal data

    def validate(self) -> None:
        if self.category not in CATEGORY_WEIGHTS:
            raise ValueError(f"Unknown category: {self.category}")
        if not 1 <= self.severity <= 5:
            raise ValueError("severity must be 1..5")
        if self.source_class not in SOURCE_RELIABILITY:
            raise ValueError(f"Unknown source_class: {self.source_class}")
        if not 1 <= self.recurrences <= 4:
            raise ValueError("recurrences must be 1..4")
        if not 0.8 <= self.impact_factor <= 1.25:
            raise ValueError("impact_factor must be between 0.8 and 1.25")
        if self.rebuttal_status not in {"pending", "accepted", "rejected", "not_submitted"}:
            raise ValueError("invalid rebuttal_status")
        datetime.fromisoformat(self.observed_at.replace("Z", "+00:00"))

@dataclass
class Assessment:
    score: float
    state: LicenseState
    category_scores: dict[str, float]
    effective_indicators: int
    rebutted_indicators: int
    nonresponse_indicators: int
    policy_version: str
    policy_hash: str
    actions: list[str]
    response_window: str
    disclaimer: str = (
        "Provisional contractual risk state only; not a finding of legal guilt, "
        "copyright infringement, or abuse of dominance."
    )


def policy_hash() -> str:
    payload = {
        "version": POLICY_VERSION,
        "weights": CATEGORY_WEIGHTS,
        "source_reliability": SOURCE_RELIABILITY,
        "thresholds": {"free": 0, "light": 0.01, "medium": 20, "strong": 40, "paid": 60, "frozen": 80},
        "minimum_positive_score": 0.01,
        "half_life_days": 180,
        "actions": "DCL-v0.1.1",
    }
    raw = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()
    return hashlib.sha256(raw).hexdigest()


def _age_days(iso_time: str, now: datetime) -> float:
    observed = datetime.fromisoformat(iso_time.replace("Z", "+00:00"))
    if observed.tzinfo is None:
        observed = observed.replace(tzinfo=timezone.utc)
    return max(0.0, (now - observed.astimezone(timezone.utc)).total_seconds() / 86400.0)


def score_indicators(indicators: Iterable[Indicator], now: Optional[datetime] = None) -> tuple[float, dict[str, float], int, int, int]:
    """Score recorded indicators; accepted rebuttals remove the signal.

    Freshness decays with a 180-day half-life. Repetition raises persistence.
    Category totals are capped, so one category cannot alone trigger the
    highest tier. Unverified reports can contribute low-level suspicion but
    cannot, by themselves, push the score into paid/frozen states.
    """
    now = now or datetime.now(timezone.utc)
    raw_by_category = {k: 0.0 for k in CATEGORY_WEIGHTS}
    effective = rebutted = nonresponse = 0

    for item in indicators:
        item.validate()
        if item.rebuttal_status == "accepted":
            rebutted += 1
            continue
        effective += 1
        age = _age_days(item.observed_at, now)
        freshness = 2 ** (-age / 180.0)
        recurrence = min(1.45, 1.0 + 0.15 * (item.recurrences - 1))
        reliability = SOURCE_RELIABILITY[item.source_class]
        signal = (item.severity / 5.0) * reliability * recurrence * item.impact_factor * freshness
        raw_by_category[item.category] += signal
        if item.rebuttal_status == "not_submitted" and item.rebuttal_deadline_passed:
            # Failure to produce records requested under the contract is an
            # additional, separate signal; it does not prove the allegation.
            nonresponse += 1
            raw_by_category["transparency_obstruction"] += 0.35

    raw_category_points = {
        category: weight * min(1.0, raw_by_category[category])
        for category, weight in CATEGORY_WEIGHTS.items()
    }
    category_scores = {category: round(points, 2) for category, points in raw_category_points.items()}
    raw_score = min(100.0, sum(raw_category_points.values()))
    score = round(raw_score, 2)
    # Do not let display rounding or floating-point underflow erase an active signal.
    # Exactly zero remains reserved for no active indicators or accepted rebuttals.
    if effective > 0 and score == 0:
        score = 0.01
    return score, category_scores, effective, rebutted, nonresponse


def state_for_score(score: float) -> LicenseState:
    # A score of exactly zero is the only fully free state. Any positive
    # suspicion produces a proportionate light restriction; higher bands
    # escalate to medium, strong, provisional paid, and frozen.
    if score <= 0:
        return LicenseState.FREE
    if score < 20:
        return LicenseState.LIGHT_RESTRICTION
    if score < 40:
        return LicenseState.MEDIUM_RESTRICTION
    if score < 60:
        return LicenseState.STRONG_RESTRICTION
    if score < 80:
        return LicenseState.PROVISIONAL_PAID
    return LicenseState.FROZEN


STATE_ACTIONS = {
    LicenseState.FREE: (
        ["Full free grant remains in force for the identified enterprise group."],
        "No rebuttal deadline.",
    ),
    LicenseState.LIGHT_RESTRICTION: (
        [
            "The enterprise enters the light-restriction state: expansion to new controlled affiliates or new high-impact production footprints is paused.",
            "Preserve relevant records and submit a rebuttal dossier addressing each listed indicator.",
        ],
        "15 calendar days from notice.",
    ),
    LicenseState.MEDIUM_RESTRICTION: (
        [
            "No new production deployment or new sublicensing to controlled affiliates while the state persists.",
            "Existing production may continue during the review window; export, interoperability and contribution records must be supplied.",
        ],
        "10 calendar days from notice.",
    ),
    LicenseState.STRONG_RESTRICTION: (
        [
            "All new production deployments, new customer onboarding and expansion to controlled affiliates are paused.",
            "Existing services may continue temporarily for continuity and security maintenance; no new feature expansion is authorized.",
            "The enterprise must provide a documented correction, portability and continuity plan addressing the active indicators.",
        ],
        "5 business days from notice; urgent appeal available immediately.",
    ),
    LicenseState.PROVISIONAL_PAID: (
        [
            "The identified enterprise group's free authorization switches to a provisional paid authorization.",
            "The published DCL fee schedule applies; any provisional payment is held by an independent escrow/commons trustee pending rebuttal review.",
            "If the enterprise rebuts the indicators, the free state is restored and the provisional payment is refunded or credited under the published schedule.",
        ],
        "5 business days from notice; urgent appeal available immediately.",
    ),
    LicenseState.FROZEN: (
        [
            "The identified enterprise group's further copying, modification, new deployment, distribution and update authorization is frozen pending review.",
            "No remote kill is claimed for copies already delivered; third-party downstream grants and unrelated users are not automatically terminated.",
            "A continuity/export plan must protect customers and independent downstream users.",
        ],
        "Emergency appeal within 48 hours; full rebuttal dossier within 5 business days.",
    ),
}


def assess(indicators: Iterable[Indicator], now: Optional[datetime] = None) -> Assessment:
    score, category_scores, effective, rebutted, nonresponse = score_indicators(indicators, now)
    state = state_for_score(score)
    actions, window = STATE_ACTIONS[state]
    return Assessment(
        score=score,
        state=state,
        category_scores=category_scores,
        effective_indicators=effective,
        rebutted_indicators=rebutted,
        nonresponse_indicators=nonresponse,
        policy_version=POLICY_VERSION,
        policy_hash=policy_hash(),
        actions=actions,
        response_window=window,
    )


def assessment_as_dict(result: Assessment) -> dict:
    data = asdict(result)
    data["state"] = result.state.value
    return data
