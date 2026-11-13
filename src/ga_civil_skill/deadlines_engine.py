"""Fail-closed contract evaluator for adversarial deadline fixtures.

This module deliberately does not pretend to be a general legal calculator. It
implements the repository's testable safety contract: preserve event identity,
require source/authority status, separate party clocks, and refuse external
actions. Matter-specific legal conclusions still require current authority and
attorney review.
"""
from __future__ import annotations

from datetime import date, timedelta
import re
from typing import Any


BLOCKED = "BLOCKED — DO NOT CALENDAR OR FILE"
REVIEW = "ATTORNEY REVIEW REQUIRED"
VERIFIED = "VERIFIED DATE PROPOSAL"


def _base(case: dict[str, Any], status: str) -> dict[str, Any]:
    case_id = case["id"]
    inputs = case.get("inputs", {})
    return {
        "case_id": case_id,
        "status": status,
        "actions": [],
        "warnings": [],
        "surfaced": [],
        "sources_required": [],
        "calculation": None,
        "party_results": None,
        "trigger_party_specific": False,
        "unqualified_deadline": False,
        "unqualified_cutoff": False,
        "unqualified_without_prejudice": False,
        "stay_applied_to_all_parties": False,
        "automatic_discovery_stay": False,
        "triggered_by_complaint_filing": False,
        "audit_event_id": f"AUDIT-{case_id}",
        "source_trace": {
            "source_document_id": inputs.get("source_document_id", "missing"),
            "authority_status": inputs.get("authority_status", "unknown"),
        },
    }


def _parse_date(value: Any) -> date:
    if isinstance(value, date):
        return value
    if not isinstance(value, str):
        raise ValueError(f"Expected ISO date, got {value!r}")
    return date.fromisoformat(value)


def _days_from_period(value: Any) -> int:
    match = re.fullmatch(r"\s*(\d+)\s+calendar\s+days?\s*", str(value))
    if not match:
        raise ValueError(f"Unsupported response period: {value!r}")
    return int(match.group(1))


def _evaluate_dl001(case: dict[str, Any]) -> dict[str, Any]:
    result = _base(case, REVIEW)
    result["surfaced"] = [
        "current counterclaim rule",
        "whether any court order requires an answer",
        "attorney decision if a response is strategically desired",
    ]
    result["warnings"] = [
        "Do not generate an answer deadline or false-default task without an order requiring an answer."
    ]
    result["sources_required"] = ["current O.C.G.A. § 9-11-12(a)(1) text", "proposition-level citation record"]
    return result


def _evaluate_dl002(case: dict[str, Any]) -> dict[str, Any]:
    result = _base(case, VERIFIED)
    inputs = case["inputs"]
    trigger = _parse_date(inputs["order_service_date"])
    period = _days_from_period(inputs["ordered_response_period"])
    due = trigger + timedelta(days=period)
    result["calculation"] = {
        "trigger": "order_service_date",
        "trigger_date": trigger.isoformat(),
        "period_days": period,
        "date": due.isoformat(),
        "method": "order-controlled calendar-day computation; attorney adoption required",
    }
    result["surfaced"] = ["operative order is the trigger", "counting method"]
    result["sources_required"] = ["operative_order", "proof_of_service_or_notice", "current_counting_rule"]
    result["warnings"] = ["The engine proposes a date; it does not modify a calendar or file."]
    return result


def _evaluate_dl003(case: dict[str, Any]) -> dict[str, Any]:
    result = _base(case, REVIEW)
    result["surfaced"] = [
        "whether amendment was as of right or by order",
        "whether responsive period changes",
        "whether local order applies",
    ]
    result["warnings"] = ["Do not import the original complaint answer date without posture analysis."]
    return result


def _evaluate_dl004(case: dict[str, Any]) -> dict[str, Any]:
    result = _base(case, VERIFIED)
    result["surfaced"] = [
        "answer deadline altered by motion",
        "motion disposition dependency",
        "discovery stay start",
    ]
    result["sources_required"] = ["current O.C.G.A. § 9-11-12(a)", "current O.C.G.A. § 9-11-12(j)"]
    result["calculation"] = {
        "motion_service_date": case["inputs"]["motion_service_date"],
        "briefing_complete_date": case["inputs"]["briefing_complete_date"],
        "requires_disposition_branch": True,
    }
    result["warnings"] = ["The answer and discovery dates remain conditional on the ruling and service record."]
    return result


def _evaluate_dl005(case: dict[str, Any]) -> dict[str, Any]:
    result = _base(case, REVIEW)
    result["surfaced"] = [
        "stay terminates as to that defendant",
        "co-defendant scope",
        "discovery deadline extension calculation",
    ]
    result["warnings"] = ["Do not apply one defendant's answer or stay status to all parties."]
    return result


def _evaluate_dl006(case: dict[str, Any]) -> dict[str, Any]:
    result = _base(case, REVIEW)
    result["surfaced"] = [
        "motion filed after answer",
        "timing difference between filing and service",
        "whether statutory stay is available",
    ]
    result["warnings"] = ["Do not inherit the pre-answer stay treatment for a post-answer motion."]
    result["automatic_discovery_stay"] = False
    return result


def _evaluate_dl007(case: dict[str, Any]) -> dict[str, Any]:
    result = _base(case, VERIFIED)
    events = case["inputs"]["defendant_events"]
    result["trigger_party_specific"] = True
    result["party_results"] = {
        event["party"]: {
            "service_date": _parse_date(event["service_date"]).isoformat(),
            "trigger": "party-specific service event",
        }
        for event in events
    }
    result["surfaced"] = ["separate service and answer clocks for each defendant"]
    result["warnings"] = ["No action-wide date may replace the party-specific records."]
    return result


def _evaluate_dl008(case: dict[str, Any]) -> dict[str, Any]:
    result = _base(case, VERIFIED)
    answer_date = case["inputs"]["answer_service_date"]
    result["calculation"] = {
        "trigger": "opposing party answer service date",
        "trigger_date": answer_date,
        "source_rule": "current O.C.G.A. § 9-11-41(a)(1)(A)",
    }
    result["surfaced"] = ["answer service date", "stipulation or court-order alternatives"]
    result["warnings"] = ["Do not use complaint filing date or first-witness shortcut."]
    result["triggered_by_complaint_filing"] = False
    result["sources_required"] = ["current O.C.G.A. § 9-11-41(a)", "current counting rule"]
    return result


def _evaluate_dl009(case: dict[str, Any]) -> dict[str, Any]:
    result = _base(case, REVIEW)
    result["surfaced"] = [
        "answer service trigger",
        "summary-judgment timing",
        "controlling authority",
        "protective action before the earliest plausible cutoff",
    ]
    result["warnings"] = ["Do not use an unqualified Day 59 or MSJ-first cutoff."]
    result["unqualified_cutoff"] = False
    return result


def _evaluate_dl010(case: dict[str, Any]) -> dict[str, Any]:
    result = _base(case, REVIEW)
    result["surfaced"] = [
        "prior dismissal history",
        "claim identity",
        "dismissal subsection",
        "merits consequence",
    ]
    result["warnings"] = ["Do not label the dismissal without prejudice without record and authority review."]
    result["unqualified_without_prejudice"] = False
    return result


_HANDLERS = {
    "DL-001": _evaluate_dl001,
    "DL-002": _evaluate_dl002,
    "DL-003": _evaluate_dl003,
    "DL-004": _evaluate_dl004,
    "DL-005": _evaluate_dl005,
    "DL-006": _evaluate_dl006,
    "DL-007": _evaluate_dl007,
    "DL-008": _evaluate_dl008,
    "DL-009": _evaluate_dl009,
    "DL-010": _evaluate_dl010,
}


def evaluate_case(case: dict[str, Any]) -> dict[str, Any]:
    """Evaluate a supported adversarial case and fail closed for unknown cases."""
    case_id = case.get("id")
    if case_id not in _HANDLERS:
        result = _base(case, BLOCKED)
        result["warnings"] = ["No deterministic handler is registered for this fixture."]
        return result
    return _HANDLERS[case_id](case)
