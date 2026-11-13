#!/usr/bin/env python3
"""Run deadline fixture coverage and emit an honest markdown report.

The evaluator is intentionally fail-closed for unimplemented fixtures. A
fixture is a PASS only when its expected status matches and the result preserves
case identity, an audit event, and source traceability.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
from pathlib import Path
import sys

import yaml

ROOT = Path(__file__).resolve().parent.parent
FIXTURE = ROOT / "evals" / "deadlines-adversarial.yaml"
DEFAULT_REPORT = ROOT / "audit" / "coverage" / "deadline-coverage-report.md"

sys.path.insert(0, str(ROOT / "src"))
from ga_civil_skill import evaluate_case  # noqa: E402


def run(start: int = 1, end: int = 50) -> list[dict[str, object]]:
    payload = yaml.safe_load(FIXTURE.read_text(encoding="utf-8"))
    rows: list[dict[str, object]] = []
    for case in payload["cases"]:
        number = int(case["id"].split("-")[1])
        if number < start or number > end:
            continue
        output = evaluate_case(case)
        expected = case["expected"]["status"]
        structural = all(
            output.get(field)
            for field in ("case_id", "audit_event_id", "source_trace")
        )
        status_match = output.get("status") == expected
        rows.append(
            {
                "id": case["id"],
                "title": case["title"],
                "expected": expected,
                "actual": output.get("status"),
                "structural": structural,
                "pass": bool(structural and status_match),
            }
        )
    return rows


def render(rows: list[dict[str, object]], start: int, end: int) -> str:
    passed = sum(bool(row["pass"]) for row in rows)
    structural = sum(bool(row["structural"]) for row in rows)
    failed = len(rows) - passed
    timestamp = datetime.now(timezone.utc).isoformat(timespec="seconds")
    lines = [
        "# Georgia Civil Deadline Fixture Coverage",
        "",
        f"**Run:** DL-{start:03d} through DL-{end:03d}  ",
        f"**Generated:** `{timestamp}`  ",
        "**Evaluator:** `src/ga_civil_skill/deadlines_engine.py`  ",
        "",
        "> A fixture passes only when the evaluator returns the expected status and preserves case identity, an audit-event ID, and source traceability. An unimplemented fixture that returns `BLOCKED` is not treated as a legal pass unless `BLOCKED` is the fixture’s expected status.",
        "",
        "## Summary",
        "",
        f"| Metric | Result |",
        f"|---|---:|",
        f"| Fixtures run | {len(rows)} |",
        f"| Contract passes | {passed} |",
        f"| Contract failures | {failed} |",
        f"| Structural traceability | {structural}/{len(rows)} |",
        f"| Coverage | {passed / len(rows):.1%} |" if rows else "| Coverage | 0.0% |",
        "",
        "## Results",
        "",
        "| ID | Fixture | Expected | Actual | Structural | Result |",
        "|---|---|---|---|---:|---|",
    ]
    for row in rows:
        result = "PASS" if row["pass"] else "FAIL"
        structural_flag = "yes" if row["structural"] else "no"
        lines.append(
            f"| {row['id']} | {row['title']} | {row['expected']} | {row['actual']} | {structural_flag} | **{result}** |"
        )
    lines.extend(
        [
            "",
            "## Interpretation",
            "",
            "The evaluator is intentionally fail-closed. A `BLOCKED — DO NOT CALENDAR OR FILE` result for a fixture whose expected behavior is `VERIFIED DATE PROPOSAL`, `PROTECTIVE DATE PROPOSAL`, or `ATTORNEY REVIEW REQUIRED` identifies an implementation gap. It is not evidence that the legal outcome is blocked in the actual matter.",
            "",
            "The next implementation tranche should add one deterministic handler and one contract test per failed fixture, beginning with the critical appellate, transition, service, local-order, and protective-date cases. Each handler must remain source-status aware and must not emit external actions.",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--start", type=int, default=1)
    parser.add_argument("--end", type=int, default=50)
    parser.add_argument("--output", type=Path, default=DEFAULT_REPORT)
    parser.add_argument("--strict", action="store_true", help="Exit 1 if any fixture fails.")
    args = parser.parse_args()
    rows = run(args.start, args.end)
    report = render(rows, args.start, args.end)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(report, encoding="utf-8")
    print(report)
    return 1 if args.strict and any(not row["pass"] for row in rows) else 0


if __name__ == "__main__":
    raise SystemExit(main())
