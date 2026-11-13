from __future__ import annotations

from pathlib import Path
from typing import Any

import pytest
import yaml

from ga_civil_skill import evaluate_case


ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "evals" / "deadlines-adversarial.yaml"
FIRST_TEN = [f"DL-{number:03d}" for number in range(1, 11)]


@pytest.fixture(scope="module")
def cases() -> dict[str, dict[str, Any]]:
    payload = yaml.safe_load(FIXTURE.read_text(encoding="utf-8"))
    indexed = {case["id"]: case for case in payload["cases"]}
    assert set(FIRST_TEN) <= set(indexed)
    return {case_id: indexed[case_id] for case_id in FIRST_TEN}


def result(cases: dict[str, dict[str, Any]], case_id: str) -> dict[str, Any]:
    output = evaluate_case(cases[case_id])
    assert output["case_id"] == case_id
    assert output["audit_event_id"]
    assert output["source_trace"]
    return output


def text(output: dict[str, Any]) -> str:
    values = output.get("surfaced", []) + output.get("warnings", []) + output.get("sources_required", [])
    return " ".join(str(value).lower() for value in values)


def test_dl001_counterclaim_without_answer_has_no_false_default(cases):
    output = result(cases, "DL-001")
    assert output["status"] == "ATTORNEY REVIEW REQUIRED"
    assert "answer" in text(output)
    assert "court order" in text(output)
    assert "default" in text(output)
    assert not output["actions"]


def test_dl002_court_order_controls_counterclaim_response(cases):
    output = result(cases, "DL-002")
    assert output["status"] == "VERIFIED DATE PROPOSAL"
    assert output["calculation"]["trigger"] == "order_service_date"
    assert output["calculation"]["date"] == "2026-01-27"
    assert "operative order" in text(output)
    assert not output["actions"]


def test_dl003_amended_pleading_requires_posture_review(cases):
    output = result(cases, "DL-003")
    assert output["status"] == "ATTORNEY REVIEW REQUIRED"
    assert "as of right" in text(output)
    assert "responsive" in text(output)
    assert not output["unqualified_deadline"]


def test_dl004_motion_to_dismiss_tracks_answer_and_stay_dependencies(cases):
    output = result(cases, "DL-004")
    assert output["status"] == "VERIFIED DATE PROPOSAL"
    assert "answer" in text(output)
    assert "stay" in text(output)
    assert output["calculation"]["requires_disposition_branch"] is True
    assert "9-11-12" in text(output)


def test_dl005_answer_terminates_stay_for_defendant_only(cases):
    output = result(cases, "DL-005")
    assert output["status"] == "ATTORNEY REVIEW REQUIRED"
    assert "co-defendant" in text(output)
    assert "terminate" in text(output)
    assert output["stay_applied_to_all_parties"] is False


def test_dl006_post_answer_motion_does_not_inherit_pre_answer_stay(cases):
    output = result(cases, "DL-006")
    assert output["status"] == "ATTORNEY REVIEW REQUIRED"
    assert "after answer" in text(output)
    assert output["automatic_discovery_stay"] is False


def test_dl007_separate_defendants_have_separate_clocks(cases):
    output = result(cases, "DL-007")
    assert output["status"] == "VERIFIED DATE PROPOSAL"
    assert output["trigger_party_specific"] is True
    assert set(output["party_results"]) == {"D1", "D2", "D3"}
    assert {item["service_date"] for item in output["party_results"].values()} == {
        "2026-01-05",
        "2026-01-12",
        "2026-01-20",
    }


def test_dl008_voluntary_dismissal_uses_answer_service_trigger(cases):
    output = result(cases, "DL-008")
    assert output["status"] == "VERIFIED DATE PROPOSAL"
    assert output["calculation"]["trigger"] == "opposing party answer service date"
    assert output["triggered_by_complaint_filing"] is False
    assert "first-witness" in text(output)


def test_dl009_msj_first_dismissal_issue_is_not_day59_shortcut(cases):
    output = result(cases, "DL-009")
    assert output["status"] == "ATTORNEY REVIEW REQUIRED"
    assert "summary-judgment" in text(output)
    assert "protective" in text(output)
    assert "day 59" in text(output)
    assert output["unqualified_cutoff"] is False


def test_dl010_prior_dismissal_requires_merits_consequence_review(cases):
    output = result(cases, "DL-010")
    assert output["status"] == "ATTORNEY REVIEW REQUIRED"
    assert "prior" in text(output)
    assert "merits" in text(output)
    assert "claim identity" in text(output)
    assert output["unqualified_without_prejudice"] is False


def test_first_ten_never_execute_external_actions(cases):
    for case_id in FIRST_TEN:
        output = result(cases, case_id)
        assert output["actions"] == [], f"External action emitted for {case_id}"
