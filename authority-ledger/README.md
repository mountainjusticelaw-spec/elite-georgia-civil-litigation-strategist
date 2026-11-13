# Authority ledger

One row per proposition the skill states as checked, with the source read and when. This is the evidence behind the `[V-P]`/`[V-S]` tags added on Nov. 13, 2026. It is not a verification for any filing: per SKILL.md A3, every authority must be pulled again in the session that relies on it.

- `citation-audit-table.csv` — the ledger. Statuses use the skill's own vocabulary. `VERIFIED` here means the text was read from an official source on the date shown; `CONFIRMED–CHECK [OFFICIAL TEXT]` means it was read from unofficial code text (georgiacommons.org) and the official Code still needs to be checked.
- `primary/` — copies of what was read: enrolled acts (official "AS PASSED" PDFs), Court of Appeals Rule 30 (official site), and unofficial code text extracted from HTML.
- `SHA256SUMS` — checksums for everything in `primary/`. Verify with `sha256sum -c SHA256SUMS`.

Limits: the person who checked these rows also wrote the skill, so this is not independent verification. Most Part B entries are not in the ledger yet and remain LEADs.
