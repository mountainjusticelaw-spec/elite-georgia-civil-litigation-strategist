# How to read the authority register

`authority-register.csv` lists 127 propositions that were looked up on 2026-11-25 (72 statute, 7 rule and 48 case rows). It is a record of a pre-check. It is not a verification, and it is not filing authority.

## The rule that governs it

Inside a working session, every row is still a **LEAD**. A row tells you where to look and what was found last time. Before an authority reaches paste-ready text, pull it again in that session and give it a status under `SKILL.md`.

## Columns

| Column | Meaning |
|---|---|
| `id` | S = statute, C = case, R = rule or constitutional text |
| `authority` | The cite as the skill states it |
| `proposition_checked` | What was compared against the retrieved text |
| `status` | See below |
| `source` | The connector used and where its text came from |
| `limits` | What was not checked (history, pin cite, quotation, holding) |
| `skill_section` | Where the skill relies on it (B1 to B10 are the section numbers of the earlier long version) |
| `checked_on` | Date of the lookup |
| `route` | Always "via connector, not direct" |

## Status values

| Status | Meaning |
|---|---|
| CONFIRMED-CHECK | Text or case record was retrieved and the proposition matched. History, pin cite and quotation were not checked, and the retrieval was not from an official source. 121 rows |
| CORRECTED | The skill's earlier statement was wrong, and the reference text now carries the corrected statement. 1 row (§ 9-3-30 covers realty only) |
| DISCREPANCY | The retrieved text or index does not support the skill's earlier statement. The reference text says so where it appears. 3 rows (§ 16-14-8, § 9-11-11.1, Forrest v. Peacock) |
| LEAD | Could not be confirmed. 2 rows (Durland v. Colotl and Roney v. Wright reporter cites; cite by docket and date until confirmed) |

No row is VERIFIED. Every lookup went through a research connector. Statute text came from an unofficial mirror (Georgia Commons) that is current through the 2025 Regular Session, so 2026 acts are not reflected. Case records came from Descrybe. The text of the 2026-03-26 Court of Appeals rules, the Shahid, Payne and Almanza decisions and the Appalachian AI orders came from the earlier candor-gate check, which also used connectors.

## Coverage

- Statutes: 75 of the 217 section numbers cited in the reference files have a row. The other 142 are LEADs.
- Cases: 48 case rows. 30 are existence and cite only. 18 go further (summary-level read; for Shahid, Almanza and Payne, passages or a quote were checked). No opinion was read in full here.
- Rules and constitutional text: 7 rows (Ct. App. R. 33.2 and 7(e)(2), Sup. Ct. R. 7, Ga. Const. art. VI § VI ¶ III(6), USCR 6.1 to 6.3, and the two Appalachian AI orders).

## What a row does not prove

- That the authority is current. Later history was not run through a citator.
- That a quotation or pin cite is accurate.
- That an act effective on a later Jan. 1 or July 1 has not changed the text.
- That the retrieval matched the official Code. A mirror can lag or differ.
- That a case holds what the skill says. Only summary-level reads were done outside the three decisions noted above.

## Reference repair accounting

A historical lookup status does not establish that the corresponding reference was repaired. The `status`, `source`, and `checked_on` fields below remain records of the 2026-11-25 lookup; the `limits` field separately records outstanding reference edits.

**Verified — repository text only, 2026-12-01:** local source comparison at commit `0dcd10fa1e8f137c69456bf959cb385a21c9ef75` found that the three claimed additions below were absent from their named destinations. The earlier “added in the reference” claims are superseded. This correction changes repair accounting only; current law, the underlying propositions, and model behavior were not rechecked.

| Row | Claimed addition | Named destination | Repair state in this correction |
|---|---|---|---|
| S28 | Six-year cap associated with crime-victim tolling | [pleadings-and-limitations.md](pleadings-and-limitations.md), B3, Limitations / crime-victim tolling | OUTSTANDING; the destination names § 9-3-99 without the cap |
| S32 | Product-liability repose exceptions | [pleadings-and-limitations.md](pleadings-and-limitations.md), B3, Limitations / product-liability repose | OUTSTANDING; the destination retains the short ten-year repose statement |
| S65 | Exceptions to the magistrate-court CPA exclusion | [courts-and-service.md](courts-and-service.md), B2, Magistrate | OUTSTANDING; the destination states “CPA does not apply” without the exceptions |

Completion of any of these additions requires attorney-verified wording and a repair record naming the destination section and exact revision containing the edit. A source edit does not establish behavioral verification.

## The author's earlier ledger

`builder-ledger-2026-11-13.csv` is a copy of the ledger behind the `[V-P]` and `[V-S]` tags in the reference files (rows P01 to P19). The author who checked those rows also wrote the skill, so they are not independent checks. The primary copies (enrolled acts, the Court of Appeals Rule 30 text, unofficial Code extracts) and their checksums are in the author's separate repository, `elite-georgia-civil-litigation-strategist`, under `authority-ledger/`, at commit `aefda9a`. They are not copied here. One register row (§ 9-11-65) rests on that ledger copy.

## Refreshing a row

1. Pull the official text (legis.ga.gov, gasupreme.us, gaappeals.gov, georgiacourts.gov) or the opinion.
2. Confirm the proposition, then check later history in a citator.
3. Update the row with the date, the tool and what was and was not checked. Mark it VERIFIED only when the official text was pulled in that session.
4. If the proposition fails, mark it FAILED and correct the reference text in the same change.
