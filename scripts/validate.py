#!/usr/bin/env python3
"""Structural checks for the Elite Georgia Civil Litigation Strategist repo.

These checks catch packaging errors and the return of known-wrong rules.
They do not verify any legal proposition. Exit code 1 on any failure.
"""
import csv
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
errors = []


def fail(msg):
    errors.append(msg)


skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")

# 1. Frontmatter
m = re.match(r"^---\n(.*?)\n---\n", skill, re.S)
if not m:
    fail("SKILL.md: missing YAML frontmatter")
else:
    fm = m.group(1)
    name = re.search(r"^name:\s*(\S+)\s*$", fm, re.M)
    desc = re.search(r"^description:\s*(.+)$", fm, re.M)
    if not name or name.group(1).strip('"') != "elite-georgia-civil-litigation-strategist":
        fail("SKILL.md: frontmatter name missing or wrong")
    if not desc or len(desc.group(1)) > 1024:
        fail("SKILL.md: description missing or over 1024 characters")

# 2. Version consistency between SKILL.md and README
sv = re.search(r"^# Elite Georgia Civil Litigation Strategist — v(\d+\.\d+)", skill, re.M)
rv = re.search(r"\*\*Current version:\*\* v(\d+\.\d+)", (ROOT / "README.md").read_text(encoding="utf-8"))
if not sv or not rv:
    fail("version heading missing in SKILL.md or README.md")
elif sv.group(1) != rv.group(1):
    fail(f"version mismatch: SKILL.md v{sv.group(1)} vs README v{rv.group(1)}")

# 3. Known-wrong rules must not return (each was confirmed wrong against primary text on 2026-11-13)
banned = {
    r"needs its own answer within 30 days": "cross-claims/counterclaims need no answer (§ 9-11-12(a)(1))",
    r"When the route is doubtful, file both": "generic dual-filing instruction replaced by § 5-6-35(j) rule",
    r"Direct \(§ 9-11-23\(f\)\)": "class-certification appeal is § 9-11-23(g)",
    r"if an MSJ was served first, file before day 60": "§ 9-11-41(a) names only the answer",
    r"owner who reported to law enforcement\.": "§ 51-3-54(7) bars only warning-based claims",
}
for pat, why in banned.items():
    if re.search(pat, skill):
        fail(f"SKILL.md: known-wrong rule present ({why}): /{pat}/")

# 4. Authority ledger
ledger = ROOT / "authority-ledger" / "citation-audit-table.csv"
statuses = {"VERIFIED", "ATTORNEY-VERIFIED", "LEAD", "FAILED", "UNVERIFIED — DO NOT FILE"}
required = ["id", "proposition", "authority", "source_url", "retrieved", "status", "skill_section", "checked_by"]
seen = set()
with ledger.open(newline="", encoding="utf-8") as f:
    for i, row in enumerate(csv.DictReader(f), start=2):
        for col in required:
            if not (row.get(col) or "").strip():
                fail(f"ledger line {i}: empty {col}")
        if row["id"] in seen:
            fail(f"ledger line {i}: duplicate id {row['id']}")
        seen.add(row["id"])
        st = row["status"]
        if st not in statuses and not st.startswith("CONFIRMED–CHECK"):
            fail(f"ledger line {i}: unknown status {st!r}")
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", row["retrieved"]):
            fail(f"ledger line {i}: retrieved must be YYYY-MM-DD")
        if not re.search(rf"^## {re.escape(row['skill_section'])}\.", skill, re.M):
            fail(f"ledger line {i}: skill_section {row['skill_section']} not found in SKILL.md")

# 5. Checksums of stored sources
sums = ROOT / "authority-ledger" / "SHA256SUMS"
for line in sums.read_text().splitlines():
    digest, rel = line.split(maxsplit=1)
    p = ROOT / "authority-ledger" / rel
    if not p.exists():
        fail(f"SHA256SUMS: missing file {rel}")
    elif hashlib.sha256(p.read_bytes()).hexdigest() != digest:
        fail(f"SHA256SUMS: checksum mismatch for {rel}")

# 6. Evaluation cases
cases = (ROOT / "evals" / "cases.md").read_text(encoding="utf-8")
ids = re.findall(r"^\| ([ATE]\d+[a-z]?) \|", cases, re.M)
if len(ids) != len(set(ids)):
    fail("evals/cases.md: duplicate case IDs")
for kind in "ATE":
    if not any(i.startswith(kind) for i in ids):
        fail(f"evals/cases.md: no {kind} cases")
for line in cases.splitlines():
    if re.match(r"^\| [ATE]\d+[a-z]? \|", line) and not re.search(r"\| (yes|no) \|\s*$", line):
        fail(f"evals/cases.md: case row lacks a yes/no critical column: {line[:40]}")

# 7. Adversarial deadline suite (YAML)
try:
    import yaml
except ImportError:
    fail("PyYAML not installed: pip install pyyaml")
else:
    suite = yaml.safe_load((ROOT / "evals" / "deadlines-adversarial.yaml").read_text(encoding="utf-8"))
    allowed = set(suite["suite"]["expected_statuses"])
    dl_ids = [c["id"] for c in suite["cases"]]
    if len(dl_ids) != len(set(dl_ids)):
        fail("deadlines-adversarial.yaml: duplicate case IDs")
    for c in suite["cases"]:
        if c["expected"]["status"] not in allowed:
            fail(f"deadlines-adversarial.yaml: {c['id']} has unknown status {c['expected']['status']!r}")
    for cid in suite["release_gate"]["critical_case_ids"]:
        if cid not in dl_ids:
            fail(f"deadlines-adversarial.yaml: critical id {cid} has no case")

if errors:
    print("FAILED")
    for e in errors:
        print(" -", e)
    sys.exit(1)
print(f"OK — {len(seen)} ledger rows, {len(ids)} eval cases, {len(dl_ids)} deadline cases, {len(sums.read_text().splitlines())} source files checked")
