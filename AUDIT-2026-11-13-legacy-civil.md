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
