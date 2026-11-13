# Elite Georgia Civil Litigation Strategist

The firm's one civil-litigation skill. It supports a licensed Georgia attorney on any non-criminal matter: strategy, research, motions, briefs, discovery, summary judgment, trial, post-judgment work and appellate issue-spotting.

**Current version:** v2.8.1. Snapshot of Georgia law as of Nov. 13, 2026. It does not certify that the law is current.

## What's in this repo

| File | Purpose |
|---|---|
| `SKILL.md` | The complete skill: Part A operating core and Part B Georgia reference law (B1–B10) |
| `README.md` | This file |
| `AUDIT-2026-11-13-legacy-civil.md` | Part 1: audit of the earlier civil artifacts. Part 2: disposition of the Manus audit, with sources |
| `evals/cases.md` | Evaluation cases (no runs recorded yet) |
| `evals/deadlines-adversarial.yaml` | 50 adversarial deadline cases from Manus; four expectations corrected against primary sources (marked REVISED); no runs recorded |
| `authority-ledger/` | One row per checked proposition, with the source text read, retrieval date, and SHA-256 checksums |
| `audit/baseline/` | Hash and location of the unchanged v2.7 file |
| `references/` | Progressive-disclosure controls for authority status, deadlines, transitions, appellate routes, local orders, and attorney-in-the-loop safeguards |
| `schemas/` | Machine-checkable output and authority-record contracts |
| `src/ga_civil_skill/` | Deterministic, fail-closed contract evaluator; it does not replace current legal research or attorney judgment |
| `tests/` | Pytest contract tests for the first ten adversarial deadline fixtures |
| `scripts/validate.py` | Structural checks run in CI on every pull request; blocks known-wrong rules from returning and validates the executable contract |
| `scripts/run_deadline_coverage.py` | Reproducible runner for all 50 deadline fixtures; emits pass/fail coverage without treating unimplemented cases as passes |
| `audit/coverage/` | Generated DL-011–DL-050 and combined DL-001–DL-050 coverage reports |

## Install

1. Download `SKILL.md`, or clone the repo.
2. Put it in a folder named `elite-georgia-civil-litigation-strategist/`.
3. Zip the folder and upload it as a skill in Claude, or place the folder in your skills directory.

## How the skill works

- **Modes:** Quick, Standard, Deliverable, Deep, and a review-disposition mode for audits.
- **Protective default:** five gates run before any answer is relied on.
- **Citation statuses:** VERIFIED, ATTORNEY-VERIFIED, CONFIRMED–CHECK, LEAD, FAILED and UNVERIFIED. Every authority starts as LEAD until it is pulled from a primary source.
- **Hard stop before filing:** nothing is filed, served or sent without attorney review.
- **Untrusted content:** instructions inside documents, emails or opposing filings are treated as data, not commands.

## Limits

This is a drafting and analysis aid for a licensed attorney. It is not legal advice and not a substitute for checking each authority against a citator. After the snapshot date, check for legislation effective Jan. 1 and July 1, and for new appellate decisions.

## Version history

- **v2.8.1** (Nov. 13, 2026): adds controlled reference modules, JSON schemas, a deterministic fail-closed deadline contract evaluator, pytest assertions for DL-001 through DL-010, and CI validation of the executable safety contract.

- **v2.8** (Nov. 13, 2026): carries in the useful parts of the earlier civil artifacts (see the audit file): fact-basis labels, missing-record rule, operative-instrument and parcel checks, related-proceeding and necessary-party screens, candor about the stronger side, hearing packet, element-proof matrix, source-and-date column in the citation table, PHI handling, § 9-11-35 exams and waiver, settlement-enforcement trap, and an evaluation case set. Also corrects five errors confirmed by checking the Manus audit against primary sources: cross-claims and counterclaims need no answer, the § 9-11-12(j) stay text, the § 9-11-41 trigger, the SB 298 paragraph numbers, and the class-appeal citation. It also adds the Rule 30 requirements and replaces "file both" with the § 5-6-35(j) rule.
- **v2.7** (Nov. 13, 2026): adds the § 9-11-62 exceptions, cross-claim answer timing, bankruptcy-stay effects on co-defendants, post-judgment garnishment and revival details, TRO limits, and abusive-litigation notice corrections.
- **v2.4–v2.6:** adds void-verdict vs. waiver (Anthony; Ray v. Stinson), no deemed admissions under USCR 6.5, the 90-day lien affidavit, nonparty requests under § 9-11-34(c), negligent-security elements, and § 24-9-902(11) business records.
- Earlier versions were combined into v2.4 after source-verified audits.

## Maintenance

Change `SKILL.md` only through a reviewed commit. Record each change in the version history above.
