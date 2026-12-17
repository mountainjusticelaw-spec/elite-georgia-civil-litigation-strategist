# What this version changed from v2.8

Source: `SKILL.md` v2.8 in the author's repository `elite-georgia-civil-litigation-strategist` (255 lines, about 96 KB, standalone commit `aefda9a`). This version splits it into a short `SKILL.md` and ten reference files, and corrects every statement that the 2026-11-25 pre-check contradicted. Section numbers A1 to A9 and B1 to B10 in the reference files are the earlier numbering.

## Structure

| Before | After |
|---|---|
| One 96 KB `SKILL.md` loaded every time | A 13 KB `SKILL.md` (trigger, inputs, citation rule, modes, gates, hard stop, failure table, checklist, reference map) and ten reference files loaded on demand |
| Citation rules and the analytical framework mixed with practice notes | Rules in `operating-rules.md`; topic notes in nine other files |
| No record of what was checked | `authority-register.csv` (127 rows) and `register-guide.md` |
| "Law as of" stated in passing | Stated at the top of `SKILL.md` and in every reference file, with the limits of the check |
| Citations tagged `[V-P]`, `[V-S]`, `[K]` | Tags kept in the reference files with a banner that every entry is a LEAD until pulled in the session. Every authority gets one status in an audit table outside the document |

## Corrections made

| Where (earlier numbering) | v2.8 said | Now |
|---|---|---|
| A3, sanctions for bogus citations | Ct. App. R. 7(e)(2) penalty tied to "the order of Sept. 9, 2025" | Penalty "not to exceed $10,000" in the rules effective Mar. 26, 2026; the cap was $2,500 when Shahid was decided. The Sept. 9, 2025 order was not located. Subsection numbering has moved between versions, so cite the version in force on the filing date |
| A5, AI-use certifications | Listed the Blue Ridge order and any judge's order | Adds the Appalachian superior and juvenile Exhibit A |
| B1, negligent security | *Georgia CVS Pharmacy v. Carmichael*, 316 Ga. 718 (2023) | Confirmed, not changed (CONFIRMED-CHECK). The first pre-check flagged the cite because Descrybe resolved it to *Welch v. Pappas Restaurants*. A second check found Supreme Court No. S22G0527 (June 29, 2023) on the court's own opinions page, and a federal opinion cites it as 316 Ga. 718, 740 n.16. The mismatch was an index problem, not an error in the skill. Reporter cite is from the federal opinion, and holding and pin were not checked |
| B2, service and relation back | *Roney v. Wright*, 362 Ga. App. 714 (2022) | Cited by docket and date (No. A21A1508, Feb. 22, 2022); reporter cite unconfirmed (LEAD) |
| B2 and B8, appellate jurisdiction | Court of Appeals hears divorce and alimony | Confirmed, not changed. § 15-3-3.1(a)(5) sends divorce and alimony cases to the Court of Appeals, and Ga. Const. art. VI, § VI, ¶ III(6) names the Supreme Court only "unless otherwise provided by law." Added: the Supreme Court still takes a case that draws a law's constitutionality in question (¶ II(1)). An earlier draft of this package wrongly called the two texts a conflict |
| B3, anti-SLAPP | Motion must be filed within 30 days of service, later in the court's discretion | DISCREPANCY. The text read shows no filing deadline; the 30 days is a hearing deadline. File within 30 days of service as the protective practice and pull the section's history |
| B3, renewal | *Durland v. Colotl*, 359 Ga. App. 170 (2021) | Cited by docket and date (No. A20A1756, Mar. 16, 2021); reporter cite unconfirmed (LEAD) |
| B3, limitations | § 9-3-30 for "property damage/trespass" | § 9-3-30 covers realty only. Personal-property damage (§ 9-3-31) was not read (LEAD) |
| B3, civil RICO | Five years after the conduct ends "or accrual, whichever is later" | DISCREPANCY. The text read has no accrual alternative; suspension during a state criminal or forfeiture proceeding and for two years after is in the text. Treat the accrual alternative as a LEAD |
| B5, landlord-tenant lockout and re-entry clauses | *Forrest v. Peacock*, 179 Ga. App. 21 (1986) | DISCREPANCY. That cite resolves to *Johnson v. State*. Forrest v. Peacock (No. 75010) appears at 185 Ga. App. 189 (1987) and 187 Ga. App. 16 (1988). Which one was meant, and the holding, are unconfirmed |
| B7, supersedeas | § 9-11-62 stated without its exceptions | Exceptions added: default judgments, judgments on agreed writings, and the motion-for-new-trial and JNOV supersedeas rules |
| B10, AI-use orders | The Appalachian order reaches juvenile filings only | Wrong for superior court. The Appalachian superior-court order covers civil and criminal dockets and filings after May 18, 2026; a separate juvenile order exists. Scope is by court and docket, not county |
| B5, temporary restraining orders | § 9-11-65(b),(c) stated as a LEAD | Text read from the author's ledger copy: CONFIRMED-CHECK (history not checked) |

## Added

- A "Law as of" statement and its limits at the top of `SKILL.md` and in every reference file.
- A rewritten trigger description, a "When to use / When not to use" pair and an Inputs list in `SKILL.md`.
- A failure-behavior table. Version 2.8 had a hard stop and a final check but no table of what to do when a source cannot be pulled, a deadline has no trigger document, or the skill finds its own earlier error.
- A ten-point pre-delivery checklist that merges the v2.8 final check and its silent self-audit.
- `authority-register.csv` and `register-guide.md`. The register includes rows for authorities v2.8 already cited (Shahid, Payne, Almanza, Ct. App. R. 33.2 and 7(e), Sup. Ct. R. 7, USCR 6.1 to 6.3, the Appalachian AI orders), taken from the earlier candor-gate check.
- Evaluation cases in `evals/cases.md`. No run has been recorded.

## Removed or moved

- Nothing of substance was deleted. Part A moved to `operating-rules.md` and Part B was split by topic across nine files, with the corrections above. The reference files total about 104 KB against 96 KB before, because each carries a short banner. What got smaller is the part that loads every time.
- The v2.8 "Final check" and its silent self-audit (A9) are merged into one checklist in `SKILL.md`. The original wording stays in `operating-rules.md`.
- Not copied here: the standalone repository's 43 KB deadline test file and the primary-source PDFs. They stay in the author's repository.

## Not changed

- The substance of every proposition that the pre-check did not contradict. Those entries are still the author's statements and are still LEADs until pulled.
- No claim in this version has been checked against an official source. See `register-guide.md`.
