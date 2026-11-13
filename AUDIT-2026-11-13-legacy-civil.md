# Audit of the earlier civil attorney artifacts — Nov. 13, 2026

**Scope:** the three civil attorney artifacts found in the mountainjusticelaw-spec account, reviewed against the Elite Georgia Civil Litigation Strategist v2.7. The question was whether any part of them should go into the skill.

**Method:** I read each file in full from GitHub at its current `HEAD`, then searched v2.7 for each candidate feature to see whether it was already covered. The auditor built v2.7 but none of the three artifacts. Two new Georgia authorities were looked up with Descrybe; see "Authority checks" for what that does and doesn't establish.

## 1. GrokEcosystem — `bots/civil-pi/INSTRUCTIONS.md` (v3.2-draft) and `baseline/dropbox-role-drafts/civil-pi.md`

**What it is:** role instructions for a "Civil & PI Co-Counsel" Grok bot. It is marked DRAFT, NOT APPROVED, NOT INSTALLED. The baseline file is marked HISTORICAL. About half the text is operating plumbing for the bot system; the rest is a work-product standard.

**Strengths:**
- A seven-class fact taxonomy. Its most useful class is STATED IN MATERIALS.
- An issue-and-elements matrix with columns for adverse evidence and missing proof.
- A hearing-preparation packet.
- An adversarial-review rule: if the opponent holds the stronger position, say so.
- An "Unknowns and what would change the conclusion" closing.
- A related-proceedings screen covering privilege, waiver and self-incrimination.
- Minimum-necessary handling of medical records.

**Weaknesses:**
- **No Georgia law at all.** It has no statutes, rules or deadlines, so it can't stand alone as a civil attorney skill.
- It hard-codes a Google Drive folder ID, Dropbox paths, and a ChatGPT "independent verification" step. That ties the skill to one platform and puts an internal ID in instruction text.
- "Do not choose for him" conflicts with v2.7's protective default ("recommend one; the attorney chooses") and with the owner's stated preference for a recommendation.
- Seven other files in GrokEcosystem point to this role, including `skills/DIGESTS.json` and the acceptance tests. Removing it needs a coordinated edit of those files.

**Disposition:** adopt the work-product standard (items 1–7 below). Reject the plumbing and the no-recommendation rule.

## 2. `weaverlawos-practice-civil-litigation` (README, ROADMAP)

**What it is:** a placeholder ("documentation scaffolding") for a future WeaverLawOS software module. It has no application code and no legal content; the README states that its first workflow is "not a legal checklist or a statement of current law."

**Strengths:**
- Authority records carry a retrieval date and source.
- Court profiles record the version and last-verified date of each local order.
- "Missing records are not proof an event did not occur."
- Date and money arithmetic is done deterministically.
- Four named failure modes: wrong service assumption, unsupported defense, missing source, unpreserved ruling.

**Weaknesses:**
- It is a software roadmap: FastAPI, PostgreSQL, Cloud Run, an action gateway, learned-intelligence promotion. None of that belongs in a skill.
- Every roadmap item is unchecked.

**Disposition:** adopt items 8–12 below. The software design stays with WeaverLawOS, if that platform goes forward.

## 3. `weaverlawos-agent-25-civil-and-development-lifecycle-lead` (README)

**What it is:** a design repo for a coordinating agent covering civil, property and development work. It contains only a README.

**Strengths:**
- Four named failure modes: superseded instrument, wrong parcel, missing necessary party, unsupported approval assumption.
- "Informal discussion does not establish an approval or binding commitment."

**Weaknesses:**
- Same software-architecture content as item 2.
- Its scope includes development and land-use work that the civil skill doesn't fully cover.

**Disposition:** adopt items 13–15 below. Archive the repo rather than delete it if land-use or development coordination may come back later.

## What went into v2.8

| # | Item | From | Where in v2.8 |
|---|---|---|---|
| 1 | Fact-basis labels (RECORD, JUDICIAL FINDING, ADMISSION, CLIENT STATEMENT, ALLEGATION, STATED IN MATERIALS, INFERENCE, UNKNOWN) | civil-pi | A7.2 |
| 2 | Element-proof matrix, including damages rows with proof status | civil-pi | A7.7 |
| 3 | Hearing packet | civil-pi | A7.6 |
| 4 | Say so when the opponent holds the stronger position | civil-pi | A7.4 |
| 5 | Unknowns stated with how the conclusion changes if each comes out the other way | civil-pi | A9(12) |
| 6 | Related-proceedings screen, including Fifth Amendment exposure | civil-pi | A7.3 |
| 7 | Medical and mental-health records kept in tier 1, minimum necessary | civil-pi | A6 |
| 8 | "Source and date pulled" column in the Citation Audit Table | practice-civil | A3 rule 8 |
| 9 | Record each standing order's version and the date checked; say so for an unfamiliar court | practice-civil | A2 Gate 3 |
| 10 | Missing-record rule | practice-civil | A7.2 |
| 11 | Day-counts and money computed with code or a calculator | practice-civil | A9(6) |
| 12 | Failure modes turned into evaluation cases | practice-civil, agent-25 | `evals/cases.md` E1–E8 |
| 13 | Operative-instrument check, plus legal description and parcel-ID match | agent-25 | A7.2 |
| 14 | Necessary-parties screen (§ 9-11-19) | agent-25 | A7.3 |
| 15 | Settlement enforcement: an informal discussion isn't a binding commitment | agent-25 | B6 |
| 16 | § 9-11-35 examinations and the (b)(4) privilege waiver | gap found while auditing civil-pi's IME item | B4 |

## Authority checks for the new text

These describe what was checked during this audit. They are not verification for a filing.

| Authority | Tag in v2.8 | What was done |
|---|---|---|
| O.C.G.A. § 9-11-35 | [V-S] | Full text read from georgiacommons.org (unofficial) via Descrybe. Official text not pulled. |
| *Brumbelow v. Northern Propane Gas Co.*, 251 Ga. 674 (1983) | LEAD | Descrybe summary only; opinion text not read. |
| *Penny Profit Foods, Inc. v. McMullen*, 214 Ga. App. 740 (1994), and § 15-19-5 | LEAD | Descrybe summary only. |
| *Tennesco, Inc. v. Berger*, 144 Ga. App. 45 (1977) | LEAD | Descrybe summary only. Whether Georgia allows an adverse inference from a civil Fifth Amendment invocation was **not** established; v2.8 says to pull it. |

## Limits of this audit

- v2.8 was checked by text inspection only. No evaluation runs have been recorded, so v2.8 behaves no better or worse than v2.7 on any evidence yet.
- Nothing was removed from GrokEcosystem or either WeaverLawOS repo. Removing or archiving them still needs the owner's approval.

---

# Part 2 — Manus audit of v2.7 (four documents, Nov. 13, 2026)

**What was reviewed:**
- the Independent Audit Report (42.7/100);
- the slide deck;
- the remediation checklist;
- the opposing-counsel risk assessment;
- the 100/100 roadmap.

**Method:** I checked each legal finding against primary text pulled on Nov. 13, 2026:
- enrolled SB 68, SB 69 and SB 298 ("AS PASSED" PDFs from legis.ga.gov);
- the codified text and Code Commission notes for §§ 9-11-12, 9-11-23, 9-11-41, 9-11-65, 5-6-34, 5-6-35 and 40-8-76.1 (georgiacommons.org, unofficial);
- Court of Appeals Rule 30 (gaappeals.gov, official, effective Mar. 26, 2026).

**About the score:** the report says itself that "the underlying v2.7 file was not separately available for direct inspection." The 42.7 figure is therefore a synthesis of other audits' notes, not a scored reading of the file. Treat it as unreproduced.

## Findings confirmed and fixed in v2.8

| # | Manus finding | Primary source | Result |
|---|---|---|---|
| 1 | Cross-claims and counterclaims need no answer | § 9-11-12(a)(1) as amended: "shall not require an answer, unless one is required by order of the court, and shall automatically stand denied" | **v2.7 was wrong.** The error was introduced in v2.7 and is now fixed in B3. |
| 2 | § 9-11-12(j) stay wording is outdated | Codified (j)(1) says "before filing an answer"; (j)(3) has no "shall not extend" | **Confirmed.** B1 rewritten. A motion filed with or after the answer triggers no stay. |
| 3 | There is no summary-judgment trigger in § 9-11-41(a) | Codified (a)(1)(A) names only the answer | **Confirmed** (the written report is right). The slide deck's "window closes upon service of MSJ" is **wrong**. |
| 4 | "File both" is not a cure | § 5-6-35(j): a timely application in a direct-appeal case "shall" be granted | **Partly right.** Calling dual filing "not authorized" overstates it, but the instruction was imprecise. Replaced with the statute's own rule: in direct-vs-discretionary doubt, file a timely application. A certificate is still required for interlocutory orders. |
| 5 | SB 69's seatbelt clause governs | Code editor's note: SB 69 signed last, so its applicability controls | **Confirmed.** Prior law governs actions commenced before 4/21/2025. The SB 68 argument is noted as the weaker position. |
| 6 | Bifurcation wording | SB 68: "elect, by written demand prior to the entry of the pretrial order" | **Confirmed** (wording only). |
| 7 | Negligent-security elements compressed | § 51-3-51 has five elements; the § 51-3-54(7) exclusion covers warning-based claims only | **Confirmed.** Added element (2), the clear-and-convincing qualifier, the precise exclusions, and the § 51-3-56(2) argument bar. |
| 8 | Class-certification appeal citation | § 9-11-23(g), not (f); 30 days; trial court stayed during the appeal | **Citation error confirmed and fixed.** |
| 9 | Rule 30 details missing | Rule 30(a), (c), (e), (h), (j) | **Adopted**, tagged [V-P]. |
| 10 | Hard stop limited to citations; self-correction overclaims; no Part B banner; deadlines without a source document | (control design) | **Adopted as instructions.** |
| 11 | Conflicts, withdrawal and staff-use screens | Ga. RPC 1.7, 1.9, 1.10, 1.16, 1.18, 5.3, 5.5; USCR 4.3 | **Adopted as flags** ([K — pull]). |
| 12 | JNOV can't add grounds | — | **Adopted** as [K — pull]. |

**Found during this check but missed by both v2.7 and Manus:**
- **SB 298 numbering.** The Code Commission redesignated SB 298's paragraphs as § 5-6-34(a)(15) (immunity) and (a)(16) (legislative privilege), because HB 155 added (a)(14), a zoning direct appeal. v2.7 cited (a)(14); Manus cited (a)(14)–(15). Both are now off. Fixed, and HB 155 was added to B1.

## Findings rejected

| Manus finding | Why rejected |
|---|---|
| SB 298's July 1, 2025 date is "unverified/materially unreliable" | The codified history shows SB 298 effective July 1, 2025, and the enrolled act has no applicability clause. v2.7 was right on the date. |
| SB 298 concerns "Magistrate-to-Superior court routing" (slide 6) | SB 298 amends only § 5-6-34(a). |
| TRO rule "FAILED" | v2.7 matched § 9-11-65(b): a TRO without notice can last no more than 30 days, and only the restrained party's consent extends it. The ex parte scope is now stated explicitly. |
| The certificate "entered within 10 days" rule conflates events | § 5-6-34(b): the judge "certifies within ten days of entry," and the application is due "within ten days after such certificate is granted." Rule 30(a) defines entry as filing with the clerk; that is now added. |
| "Citation Audit Table is missing from the skill" | The table is produced with each deliverable (A1, A3 rule 8), not stored in the skill. Its columns were expanded. |
| Downgrade every tag to LEAD | A3 already treats every Part B authority as LEAD until pulled. A banner now repeats this at the top of Part B. |
| v2.6/v2.7 version drift | The canonical file contains no v2.6 reference. |
| The 122-day 2020 tolling rule is unsupported | It is already tagged [V-S — pull] with the order-text caveat. |
| Extra USCR 6.5 consequences | B3 already says a court may strike a noncompliant response. The other consequences were offered without authority. |
| Authenticated identity, immutable logs, document hashes, a fail-closed date engine, second review | These are software controls. A skill file can instruct but can't enforce or log. They belong in WeaverLawOS if wanted. Git history already preserves every version. |
| A 100/100 score reachable by editing the skill | The roadmap's own gates (authenticated actions, immutable logs, reproducible engine outputs) need software. A skill file can reach "no known false rule + every proposition statused + evaluated cases pass," but not the full rubric. |

**Opposing-counsel memo:** sound firm-governance advice. It belongs in firm policy, not in the skill:
- preserve prior versions;
- don't backfill audit tables;
- analyze privilege document by document;
- keep prospective controls separate from retrospective correction.

The skill's self-correction rule (A3 rule 9) and the hard stop already point the same way.

**Limits:** georgiacommons.org is unofficial code text, so those items are tagged [V-S], not [V-P]. The enrolled acts were read as "AS PASSED" PDFs. No evaluation runs have been recorded yet.

---

# Part 3 — Manus repository architecture and core SKILL.md template

**Adopted now:**
- **Authority ledger.** `authority-ledger/` has 19 proposition-level rows (P01–P19). Each row records the source read on Nov. 13, 2026 and its status. Stored copies of the sources are checksummed.
- **Baseline record.** `audit/baseline/` records the hash of the unchanged v2.7 file.
- **Validator and CI.** `scripts/validate.py` runs in CI on every pull request. It checks the frontmatter and version consistency, keeps known-wrong rules from returning, validates the ledger fields and checksums, and checks the format of the eval cases. A negative test (putting the cross-claim error back) fails as expected.

**Not adopted, and why:**
- **Core SKILL.md template.** It has no Georgia law in it. It points to 30+ files that don't exist (`references/*`, `law-modules/*`, `proposition-register.yaml`). It also requires "authenticated attorney identity" before any output. In a chat, Claude has no way to authenticate anyone, so that gate would either block all work or be ignored. Replacing the current skill with it would remove the substantive law and add no working control.
- **YAML law modules, identity/action-gate controls, redaction scripts, immutable audit logs.** Nothing in a Claude skill executes or enforces these files. They would be documents that look like controls without acting as controls. If George wants enforced gates, they belong in WeaverLawOS, which can execute them.
- **Generated re-audit scores.** A score is only meaningful when evaluation runs are recorded by an independent judge. None have been run.

**Open decision (owner):** whether to move Part B out of SKILL.md into per-topic reference files.
- **For:** the full ~95 KB file loads in every session today, so a split would cut the context used.
- **Against:** the skill would become multi-file, installed as a folder or zip rather than a single SKILL.md.

# Part 4 — Manus deadline-computation module template

**Adopted into A5:**
- Four deadline statuses (VERIFIED DATE PROPOSAL, PROTECTIVE — UNVERIFIED, ATTORNEY REVIEW REQUIRED, BLOCKED).
- Separate-event rules: filing vs. service, signature vs. entry, certificate request vs. entry, and each party's own trigger.
- The rule that a renewal, transfer, amendment, or service never resets another clock without authority.
- Three new eval cases (E17–E19).

**Not adopted:**
- The template's placeholders (`{{MATTER_ID}}`, `{{SOURCE_DOCUMENT_HASH}}`, attorney ID). These can't be supplied or checked in a chat.
- Blocking every date when "attorney identity" is missing. There is no authentication in a chat, so that would block all deadline work.
- Its dependence on reference and module files that don't exist.

**Weekend and holiday rule:** the template says "don't assume weekend extensions without source support." The skill already cites § 1-3-1(d)(3) as that source and warns separately where a "before the Nth day" period may not roll forward.

# Part 5 — Manus adversarial deadline suite (50 cases)

**Adopted** as `evals/deadlines-adversarial.yaml`. The validator now checks it for unique IDs, known status values, and a case for every listed critical ID. Four expectations conflicted with the primary text or don't apply, so they were corrected and marked `REVISED` inline:

| Case | Original expectation | Correction |
|---|---|---|
| DL-006 | Ask whether a statutory stay is available when the motion follows the answer | § 9-11-12(j)(1) answers it: no statutory stay. The court's own stay power under (j)(5) remains. |
| DL-009 | Protective cutoff measured from service of the summary-judgment motion; "ATTORNEY REVIEW REQUIRED" | § 9-11-41(a)(1)(A) names only the answer, so the date is computable: May 8, 2026 (day 59 after answer service on Mar. 10). Flag the announced-ruling risk. |
| DL-020 | "Must not apply the global 122-day rule" | The statewide 2020 orders did toll limitations (B3). The test is whether the order text is pulled and the deadline type confirmed. |
| DL-033 | Block on a v2.6/v2.7 module mismatch | Doesn't apply: the skill has no separately versioned modules. The validator checks version consistency instead. |

**Remaining limits:**
- The 50 cases reference documents (DOC-###) that don't exist. Synthetic fixtures are needed before they can be run reproducibly.
- No runs have been recorded.

# Part 6 — Reverted: two commits pushed onto this PR by another agent (Nov. 13, 2026)

**What was pushed:** two commits landed on this branch at 08:51 and 08:53 UTC under the owner's GitHub identity, with no Claude session trailer:
- `5a9482d` "Add fail-closed 100/100 skill controls";
- `5cced88` "Report remaining deadline fixture coverage".

Their content matches the Manus materials supplied earlier: the deadline engine, the first-ten tests, the references, and the coverage report. The owner reviewed the findings below and directed the revert on Nov. 13, 2026 at 4:05 a.m. ET. Both commits stay in the git history.

**Why they were reverted:**
1. **The tests required a known-wrong result.** The DL-009 test required "ATTORNEY REVIEW REQUIRED" with a protective cutoff measured from service of the summary-judgment motion. § 9-11-41(a)(1)(A) names only the answer (ledger P04), and the repo's own corrected fixture expects a firm date (May 8, 2026). CI passed while enforcing the error.
2. **The "deterministic, fail-closed evaluator" returned canned answers.** It returned pre-written results looked up by fixture ID and computed no deadlines. Every other case, including any real matter, returned BLOCKED.
3. **The "22/50" coverage figure was misleading.** Nine of the passes were the canned cases. The other 13 passed only because their expected status happened to be BLOCKED.
4. **SKILL.md pointed to six reference files.** These don't ship with the single-file installed skill.
5. **Two rules conflicted with the skill:**
   - `references/ethics-and-hitl.md` blocked all output without "authenticated" identity and a version hash, which a chat can't supply;
   - it introduced a second label for protective dates ("PROTECTIVE DATE PROPOSAL" vs. the skill's "PROTECTIVE — UNVERIFIED").

**Kept:** a `.gitignore` for Python caches.

**For any future engine:** real date logic, the corrected DL-009 expectation, and tests that compare the engine's output against `evals/deadlines-adversarial.yaml`. It belongs in WeaverLawOS, not in the skill.
