# Deadline Computation Control

This module proposes dates; it does not create a legal deadline, alter a calendar, file, serve, communicate, sign, or certify.

## Required event record

Capture each event separately:

```yaml
event_id: EVT-001
event_type: filing | service | waiver | answer | motion | order_entry | judgment | certificate_request | certificate_entry | application | notice
party: PARTY-ID
source_document_id: DOC-ID
date: YYYY-MM-DD
time: HH:MM:SS or unknown
time_zone: IANA zone or unknown
proof_status: verified | partial | disputed | missing
```

Do not collapse filing and service, signature and entry, certificate request and certificate entry, or one party's event into another party's event.

## Required calculation record

```yaml
calculation_id: CALC-001
trigger_event_id: EVT-001
source_authority_id: P-001
period_value: 10
period_unit: calendar_days | business_days | months | years
counting_rule: explicit rule or unknown
service_extension: explicit rule or none
weekend_holiday_rule: explicit rule or unknown
raw_computation: step-by-step arithmetic
statutory_date: YYYY-MM-DD or unknown
protective_date: YYYY-MM-DD or unknown
status: VERIFIED DATE PROPOSAL | PROTECTIVE DATE PROPOSAL | ATTORNEY REVIEW REQUIRED | BLOCKED — DO NOT CALENDAR OR FILE
```

## Fail-closed rules

- Missing operative order, notice, service record, court, party, or trigger: block or provide a protective date only.
- Disputed trigger: compute both readings and use the earlier protective date for protection.
- Unverified tolling: the party who must act assumes no tolling; the party asserting a bar assumes tolling until authority is pulled.
- Never add mail days, business-day treatment, or extensions without current source support.
- Never overwrite a calendar date; flag disagreement and show both calculations.
- A verified date proposal still requires authenticated attorney adoption before calendaring or external action.

## Output labels

Use exactly one of `VERIFIED DATE PROPOSAL`, `PROTECTIVE DATE PROPOSAL`, `ATTORNEY REVIEW REQUIRED`, or `BLOCKED — DO NOT CALENDAR OR FILE`.

Every output must state trigger, source document, responsible party, court, authority status, calculation, statutory date, protective date, uncertainty, required attorney decision, and the condition before any calendar or filing action.
