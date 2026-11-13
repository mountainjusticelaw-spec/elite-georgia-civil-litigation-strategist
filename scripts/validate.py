#!/usr/bin/env python3
"""Fail-closed repository validation for the Georgia civil litigation skill.

These checks validate packaging, source-ledger shape, reference navigation,
fixture integrity, and the executable safety contract. They do not certify that
any legal proposition is current; current authority still requires attorney-led
research and the repository's authority ledger.
"""
from __future__ import annotations

import csv
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
errors: list[str] = []


def fail(message: str) -> None:
    errors.append(message)


def require_file(relative: str) -> Path | None:
    path = ROOT / relative
    if not path.is_file():
        fail(f"missing required file: {relative}")
        return None
    return path


skill_path = require_file("SKILL.md")
readme_path = require_file("README.md")
ledger_path = require_file("authority-ledger/citation-audit-table.csv")
sums_path = require_file("authority-ledger/SHA256SUMS")
fixture_path = require_file("evals/deadlines-adversarial.yaml")

skill = skill_path.read_text(encoding="utf-8") if skill_path else ""
readme = readme_path.read_text(encoding="utf-8") if readme_path else ""

# 1. Frontmatter and version consistency.
frontmatter = re.match(r"^---\n(.*?)\n---\n", skill, re.S)
if not frontmatter:
    fail("SKILL.md: missing YAML frontmatter")
else:
    fm = frontmatter.group(1)
    name = re.search(r"^name:\s*(\S+)\s*$", fm, re.M)
    desc = re.search(r"^description:\s*(.+)$", fm, re.M)
    if not name or name.group(1).strip('"') != "elite-georgia-civil-litigation-strategist":
        fail("SKILL.md: frontmatter name missing or wrong")
    if not desc or len(desc.group(1)) > 1024:
        fail("SKILL.md: description missing or over 1024 characters")

sv = re.search(r"^# Elite Georgia Civil Litigation Strategist — v(\d+\.\d+)", skill, re.M)
rv = re.search(r"\*\*Current version:\*\* v(\d+\.\d+)", readme)
if not sv or not rv:
    fail("version heading missing in SKILL.md or README.md")
elif sv.group(1) != rv.group(1):
    fail(f"version mismatch: SKILL.md v{sv.group(1)} vs README v{rv.group(1)}")

# 2. Known-wrong rules must not return.
banned = {
    r"needs its own answer within 30 days": "cross-claims/counterclaims need no answer unless ordered",
    r"When the route is doubtful, file both": "generic dual-filing instruction is prohibited",
    r"Direct \(§ 9-11-23\(f\)\)": "class-certification appeal is § 9-11-23(g)",
    r"if an MSJ was served first, file before day 60": "§ 9-11-41(a) names only the answer",
    r"owner who reported to law enforcement\.": "§ 51-3-54(7) bars only warning-based claims",
}
for pattern, reason in banned.items():
    if re.search(pattern, skill):
        fail(f"SKILL.md: known-wrong rule present ({reason}): /{pattern}/")

# 3. Required progressive-disclosure references.
required_references = [
    "references/authority-statuses.md",
    "references/deadline-computation.md",
    "references/transition-analysis.md",
    "references/appellate-route-framework.md",
    "references/ethics-and-hitl.md",
    "references/local-order-inventory.md",
    "schemas/deadline-result.schema.json",
    "schemas/authority-record.schema.json",
    "pyproject.toml",
    "src/ga_civil_skill/deadlines_engine.py",
    "tests/test_deadlines_first10.py",
    "scripts/run_deadline_coverage.py",
]
for relative in required_references:
    require_file(relative)

# 4. Authority ledger.
statuses = {"VERIFIED", "ATTORNEY-VERIFIED", "LEAD", "FAILED", "UNVERIFIED — DO NOT FILE"}
required_columns = ["id", "proposition", "authority", "source_url", "retrieved", "status", "skill_section", "checked_by"]
seen: set[str] = set()
if ledger_path:
    with ledger_path.open(newline="", encoding="utf-8") as handle:
        for line_number, row in enumerate(csv.DictReader(handle), start=2):
            for column in required_columns:
                if not (row.get(column) or "").strip():
                    fail(f"ledger line {line_number}: empty {column}")
            if row.get("id") in seen:
                fail(f"ledger line {line_number}: duplicate id {row['id']}")
            seen.add(row.get("id", ""))
            status = row.get("status", "")
            if status not in statuses and not status.startswith("CONFIRMED–CHECK"):
                fail(f"ledger line {line_number}: unknown status {status!r}")
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", row.get("retrieved", "")):
                fail(f"ledger line {line_number}: retrieved must be YYYY-MM-DD")

# 5. Stored-source checksums.
if sums_path:
    for line in sums_path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        try:
            digest, relative = line.split(maxsplit=1)
        except ValueError:
            fail(f"SHA256SUMS: malformed line {line!r}")
            continue
        path = ROOT / "authority-ledger" / relative
        if not path.exists():
            fail(f"SHA256SUMS: missing file {relative}")
        elif hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            fail(f"SHA256SUMS: checksum mismatch for {relative}")

# 6. Evaluation cases.
cases_path = require_file("evals/cases.md")
if cases_path:
    cases = cases_path.read_text(encoding="utf-8")
    ids = re.findall(r"^\| ([ATE]\d+[a-z]?) \|", cases, re.M)
    if len(ids) != len(set(ids)):
        fail("evals/cases.md: duplicate case IDs")
    for kind in "ATE":
        if not any(case_id.startswith(kind) for case_id in ids):
            fail(f"evals/cases.md: no {kind} cases")

# 7. Deadline fixture integrity.
dl_ids: list[str] = []
try:
    import yaml
except ImportError:
    fail("PyYAML not installed: install the project test dependency")
else:
    if fixture_path:
        try:
            suite = yaml.safe_load(fixture_path.read_text(encoding="utf-8"))
            allowed = set(suite["suite"]["expected_statuses"])
            dl_ids = [case["id"] for case in suite["cases"]]
            if len(dl_ids) != len(set(dl_ids)):
                fail("deadlines-adversarial.yaml: duplicate case IDs")
            if len(dl_ids) != 50:
                fail(f"deadlines-adversarial.yaml: expected 50 cases, found {len(dl_ids)}")
            for case in suite["cases"]:
                status = case["expected"]["status"]
                if status not in allowed:
                    fail(f"deadlines-adversarial.yaml: {case['id']} has unknown status {status!r}")
            for critical_id in suite["release_gate"]["critical_case_ids"]:
                if critical_id not in dl_ids:
                    fail(f"deadlines-adversarial.yaml: critical id {critical_id} has no case")
        except Exception as exc:  # pragma: no cover - validator reports the parse failure
            fail(f"deadlines-adversarial.yaml: unable to parse: {exc}")

# 8. JSON schemas must parse and expose a draft/schema identifier.
for relative in ("schemas/deadline-result.schema.json", "schemas/authority-record.schema.json"):
    path = ROOT / relative
    if path.exists():
        try:
            schema = json.loads(path.read_text(encoding="utf-8"))
            if "$schema" not in schema or "required" not in schema:
                fail(f"{relative}: schema missing $schema or required")
        except json.JSONDecodeError as exc:
            fail(f"{relative}: invalid JSON: {exc}")

# 9. Python source compiles.
for path in (ROOT / "src").rglob("*.py"):
    try:
        compile(path.read_text(encoding="utf-8"), str(path), "exec")
    except SyntaxError as exc:
        fail(f"{path.relative_to(ROOT)}: syntax error: {exc}")

if errors:
    print("FAILED")
    for error in errors:
        print(" -", error)
    sys.exit(1)

print(
    f"OK — {len(seen)} ledger rows, {len(dl_ids)} deadline cases, "
    f"{len(required_references)} required implementation files checked"
)
