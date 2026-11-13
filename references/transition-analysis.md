# Statutory Transition and Applicability Control

Analyze a statutory change provision by provision. Never treat “pending,” “commenced,” “filed,” “arising,” “served,” “entered,” and “renewed” as interchangeable.

## Required transition record

```yaml
act_id: ACT-001
enrolled_source_id: SRC-001
consolidated_code_source_id: SRC-002
effective_date: YYYY-MM-DD
applicability_clause: exact text or unknown
cause_arose_date: YYYY-MM-DD or unknown
filed_date: YYYY-MM-DD or unknown
commenced_date: YYYY-MM-DD or unknown
service_date: YYYY-MM-DD or unknown
order_entry_date: YYYY-MM-DD or unknown
contract_or_lease_date: YYYY-MM-DD or unknown
renewal_date: YYYY-MM-DD or unknown
later_specific_act: source id or none
competing_readings: []
status: VERIFIED | ATTORNEY-VERIFIED | CONFIRMED-CHECK | LEAD | FAILED | UNVERIFIED — DO NOT FILE
```

## Required method

1. Pull the enrolled or signed act and the current consolidated text.
2. Read the applicability clause separately from the substantive amendment.
3. Check effective date and later-specific enactments.
4. Map the clause to every relevant event date.
5. Preserve competing readings when the text, editor's note, or authority conflicts.
6. State the protective action and the attorney decision.

A transition conclusion is not filing-ready unless the source record, applicability clause, effective date, and history check are complete.
