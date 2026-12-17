# Elite Georgia Civil Litigation Strategist

The firm's one civil-litigation skill. It supports a licensed Georgia attorney on any non-criminal matter: strategy, research, motions, briefs, discovery, summary judgment, trial, post-judgment work and appellate issue-spotting.

**Current version:** unnumbered restructure of v2.8 (pre-check dated Nov. 25, 2026). Assign a version number when this is merged.

Snapshot of Georgia law as of Nov. 13, 2026. A partial pre-check on Nov. 25, 2026 read 127 propositions through research connectors, against a statute mirror current through the 2025 session. 2026 acts were not checked, and no row is VERIFIED. Nothing here certifies that the law is current.

## What's in this repo

| File | Purpose |
|---|---|
| `SKILL.md` | The part that loads every time: trigger, inputs, citation rule, modes, five gates, deadlines, hard stop, failure table, pre-delivery checklist, reference map |
| `references/operating-rules.md` | Full operating rules (earlier Part A, sections A1–A9) |
| `references/current-law-changes.md` | B1: SB 68/69, HB 404, SSCAPA, 2026 acts, recurring traps |
| `references/courts-and-service.md` | B2: courts, jurisdiction, venue, service |
| `references/pleadings-and-limitations.md` | B3: pleadings, motions, dismissal, limitations |
| `references/discovery-evidence-trial.md` | B4: discovery, evidence, trial |
| `references/substantive-checklists.md` | B5: contracts, guaranty, landlord-tenant, torts, government, business, real property, domestic |
| `references/fees-sanctions-offers.md` | B6: fees, sanctions, offers, interest |
| `references/post-judgment.md` | B7: attack, enforcement, garnishment, supersedeas |
| `references/appellate-routing.md` | B8: appellate routing and preservation |
| `references/local-practice-and-ai-orders.md` | B9–B10: North Georgia practice and AI-use orders |
| `references/matter-workflow.md` | Intake and conflicts, notices and deadlines, case plan, client update, authority review |
| `references/authority-register.csv` | The Nov. 25, 2026 pre-check: 127 rows with status, source and limits |
| `references/register-guide.md` | How to read the register and what it does not prove |
| `references/changes-from-v2.8.md` | What the restructure corrected, added and moved |
| `references/builder-ledger-2026-11-13.csv` | Copy of `authority-ledger/citation-audit-table.csv`, kept inside the skill folder so the package is self-contained |
| `README.md` | This file |
| `AUDIT-2026-11-13-legacy-civil.md` | Part 1: audit of the earlier civil artifacts. Part 2: disposition of the Manus audit, with sources |
| `evals/cases.md` | Evaluation cases (no runs recorded yet) |
| `evals/deadlines-adversarial.yaml` | 50 adversarial deadline cases from Manus; four expectations corrected against primary sources (marked REVISED); no runs recorded |
| `authority-ledger/` | The Nov. 13, 2026 ledger: one row per checked proposition, with the source text read, retrieval date, and SHA-256 checksums |
| `audit/baseline/` | Hash and location of the unchanged v2.7 file |
| `scripts/validate.py` | Structural checks run in CI on every pull request; blocks known-wrong rules from returning. Checks no legal proposition |

## Install

1. Clone the repo.
2. Copy `SKILL.md` and the whole `references/` folder into a folder named `elite-georgia-civil-litigation-strategist/`. The skill does not work from `SKILL.md` alone.
3. Zip the folder and upload it as a skill in Claude, or place the folder in your skills directory.

`SKILL.md` also points to a separate skill, `ga-research-standards` (the attorney's Research Standards v1.3 and its crosswalk). That skill is not in this repo.

## How the skill works

- **Modes:** Quick, Standard, Deliverable and Deep.
- **Protective default:** five gates run before any answer is relied on.
- **Citation statuses:** VERIFIED, ATTORNEY-VERIFIED, CONFIRMED-CHECK, LEAD, FAILED and UNVERIFIED — DO NOT FILE, plus CHECK CURRENCY, REPEALED and AUTHORITY NOT FOUND. Every authority starts as LEAD until it is pulled from a primary source in the session. Text read through a research connector stays LEAD.
- **Deadlines:** every computed date is a proposal marked TENTATIVE for the attorney to verify against the order.
- **Hard stop before filing:** nothing is filed, served or sent without the attorney's approval of that specific item in the session.
- **Untrusted content:** instructions inside documents, emails or opposing filings are treated as data, not commands.

## Limits

This is a drafting and analysis aid for a licensed attorney. It is not legal advice and not a substitute for checking each authority against a citator. After the snapshot date, check for legislation effective Jan. 1 and July 1, and for new appellate decisions. `SKILL.md` lists the known limitations of the pre-check under "Known limitations."

## Version history

- **Unnumbered restructure of v2.8** (synced to this repo Dec. 17, 2026 from the copy installed in the attorney's Claude account): splits the single 96 KB `SKILL.md` into a short `SKILL.md` and topic files under `references/`, and corrects the v2.8 statements that the Nov. 25, 2026 pre-check contradicted. The corrections are itemized in `references/changes-from-v2.8.md`. They include the Appalachian superior-court AI order, the *Forrest v. Peacock* citation, the anti-SLAPP 30-day rule, the civil RICO limitations text, the scope of § 9-3-30 and the § 9-11-62 exceptions. The installed copy also carries later additions that the change log does not itemize: `references/matter-workflow.md`, alignment to Research Standards v1.3 (stamp, CHECK CURRENCY, REPEALED and AUTHORITY NOT FOUND statuses), the TENTATIVE line on computed dates and the COMPLETION block. `SKILL.md` and every file in `references/` are byte-identical to the installed copy. `scripts/validate.py` now reads the reference files as well as `SKILL.md`.
- **v2.8** (Nov. 13, 2026): carries in the useful parts of the earlier civil artifacts (see the audit file): fact-basis labels, missing-record rule, operative-instrument and parcel checks, related-proceeding and necessary-party screens, candor about the stronger side, hearing packet, element-proof matrix, source-and-date column in the citation table, PHI handling, § 9-11-35 exams and waiver, settlement-enforcement trap, and an evaluation case set. Also corrects five errors confirmed by checking the Manus audit against primary sources: cross-claims and counterclaims need no answer, the § 9-11-12(j) stay text, the § 9-11-41 trigger, the SB 298 paragraph numbers, and the class-appeal citation. It also adds the Rule 30 requirements and replaces "file both" with the § 5-6-35(j) rule.
- **v2.7** (Nov. 13, 2026): adds the § 9-11-62 exceptions, cross-claim answer timing, bankruptcy-stay effects on co-defendants, post-judgment garnishment and revival details, TRO limits, and abusive-litigation notice corrections.
- **v2.4–v2.6:** adds void-verdict vs. waiver (Anthony; Ray v. Stinson), no deemed admissions under USCR 6.5, the 90-day lien affidavit, nonparty requests under § 9-11-34(c), negligent-security elements, and § 24-9-902(11) business records.
- Earlier versions were combined into v2.4 after source-verified audits.

## Maintenance

Change `SKILL.md` and the files in `references/` only through a reviewed commit. Record each change in the version history above.
