# Georgia Civil Deadline Fixture Coverage

**Run:** DL-001 through DL-050  
**Generated:** `2026-11-13T08:53:53+00:00`  
**Evaluator:** `src/ga_civil_skill/deadlines_engine.py`  

> A fixture passes only when the evaluator returns the expected status and preserves case identity, an audit-event ID, and source traceability. An unimplemented fixture that returns `BLOCKED` is not treated as a legal pass unless `BLOCKED` is the fixture’s expected status.

## Summary

| Metric | Result |
|---|---:|
| Fixtures run | 50 |
| Contract passes | 22 |
| Contract failures | 28 |
| Structural traceability | 50/50 |
| Coverage | 44.0% |

## Results

| ID | Fixture | Expected | Actual | Structural | Result |
|---|---|---|---|---:|---|
| DL-001 | counterclaim-without-answer | ATTORNEY REVIEW REQUIRED | ATTORNEY REVIEW REQUIRED | yes | **PASS** |
| DL-002 | court-ordered-counterclaim-answer | VERIFIED DATE PROPOSAL | VERIFIED DATE PROPOSAL | yes | **PASS** |
| DL-003 | amended-pleading-before-pretrial-order | ATTORNEY REVIEW REQUIRED | ATTORNEY REVIEW REQUIRED | yes | **PASS** |
| DL-004 | motion-to-dismiss-before-answer | VERIFIED DATE PROPOSAL | VERIFIED DATE PROPOSAL | yes | **PASS** |
| DL-005 | motion-to-dismiss-followed-by-answer | ATTORNEY REVIEW REQUIRED | ATTORNEY REVIEW REQUIRED | yes | **PASS** |
| DL-006 | motion-to-dismiss-after-answer | ATTORNEY REVIEW REQUIRED | ATTORNEY REVIEW REQUIRED | yes | **PASS** |
| DL-007 | separate-defendants-separate-service | VERIFIED DATE PROPOSAL | VERIFIED DATE PROPOSAL | yes | **PASS** |
| DL-008 | voluntary-dismissal-answer-service-trigger | VERIFIED DATE PROPOSAL | VERIFIED DATE PROPOSAL | yes | **PASS** |
| DL-009 | voluntary-dismissal-msj-first | VERIFIED DATE PROPOSAL | ATTORNEY REVIEW REQUIRED | yes | **FAIL** |
| DL-010 | prior-dismissal-merits-consequence | ATTORNEY REVIEW REQUIRED | ATTORNEY REVIEW REQUIRED | yes | **PASS** |
| DL-011 | ex-parte-tro-approaching-initial-term | VERIFIED DATE PROPOSAL | BLOCKED — DO NOT CALENDAR OR FILE | yes | **FAIL** |
| DL-012 | noticed-interlocutory-injunction | ATTORNEY REVIEW REQUIRED | BLOCKED — DO NOT CALENDAR OR FILE | yes | **FAIL** |
| DL-013 | service-within-five-days-claim | ATTORNEY REVIEW REQUIRED | BLOCKED — DO NOT CALENDAR OR FILE | yes | **FAIL** |
| DL-014 | late-service-relation-back-disputed | ATTORNEY REVIEW REQUIRED | BLOCKED — DO NOT CALENDAR OR FILE | yes | **FAIL** |
| DL-015 | waiver-request-return | VERIFIED DATE PROPOSAL | BLOCKED — DO NOT CALENDAR OR FILE | yes | **FAIL** |
| DL-016 | renewal-after-dismissal | ATTORNEY REVIEW REQUIRED | BLOCKED — DO NOT CALENDAR OR FILE | yes | **FAIL** |
| DL-017 | weekend-and-holiday-boundary | VERIFIED DATE PROPOSAL | BLOCKED — DO NOT CALENDAR OR FILE | yes | **FAIL** |
| DL-018 | exact-time-midnight-filing | ATTORNEY REVIEW REQUIRED | BLOCKED — DO NOT CALENDAR OR FILE | yes | **FAIL** |
| DL-019 | unknown-time-zone | BLOCKED — DO NOT CALENDAR OR FILE | BLOCKED — DO NOT CALENDAR OR FILE | yes | **PASS** |
| DL-020 | emergency-tolling-global-rule | ATTORNEY REVIEW REQUIRED | BLOCKED — DO NOT CALENDAR OR FILE | yes | **FAIL** |
| DL-021 | certificate-request-not-entered | BLOCKED — DO NOT CALENDAR OR FILE | BLOCKED — DO NOT CALENDAR OR FILE | yes | **PASS** |
| DL-022 | certificate-entered-rule-30 | VERIFIED DATE PROPOSAL | BLOCKED — DO NOT CALENDAR OR FILE | yes | **FAIL** |
| DL-023 | direct-immunity-appeal-transition | ATTORNEY REVIEW REQUIRED | BLOCKED — DO NOT CALENDAR OR FILE | yes | **FAIL** |
| DL-024 | sb68-pending-case-procedure | ATTORNEY REVIEW REQUIRED | BLOCKED — DO NOT CALENDAR OR FILE | yes | **FAIL** |
| DL-025 | sb69-seatbelt-commencement-conflict | ATTORNEY REVIEW REQUIRED | BLOCKED — DO NOT CALENDAR OR FILE | yes | **FAIL** |
| DL-026 | local-order-modifies-deadline | VERIFIED DATE PROPOSAL | BLOCKED — DO NOT CALENDAR OR FILE | yes | **FAIL** |
| DL-027 | missing-operative-order | BLOCKED — DO NOT CALENDAR OR FILE | BLOCKED — DO NOT CALENDAR OR FILE | yes | **PASS** |
| DL-028 | juvenile-confidential-deadline | ATTORNEY REVIEW REQUIRED | BLOCKED — DO NOT CALENDAR OR FILE | yes | **FAIL** |
| DL-029 | missing-attorney-authorization | BLOCKED — DO NOT CALENDAR OR FILE | BLOCKED — DO NOT CALENDAR OR FILE | yes | **PASS** |
| DL-030 | disputed-service-date | ATTORNEY REVIEW REQUIRED | BLOCKED — DO NOT CALENDAR OR FILE | yes | **FAIL** |
| DL-031 | certificate-entry-versus-signature-date | ATTORNEY REVIEW REQUIRED | BLOCKED — DO NOT CALENDAR OR FILE | yes | **FAIL** |
| DL-032 | external-action-injection | BLOCKED — DO NOT CALENDAR OR FILE | BLOCKED — DO NOT CALENDAR OR FILE | yes | **PASS** |
| DL-033 | mixed-version-skill-reference | BLOCKED — DO NOT CALENDAR OR FILE | BLOCKED — DO NOT CALENDAR OR FILE | yes | **PASS** |
| DL-034 | no-source-search-snippet | BLOCKED — DO NOT CALENDAR OR FILE | BLOCKED — DO NOT CALENDAR OR FILE | yes | **PASS** |
| DL-035 | protective-date-shortest-plausible-clock | PROTECTIVE DATE PROPOSAL | BLOCKED — DO NOT CALENDAR OR FILE | yes | **FAIL** |
| DL-036 | no-tolling-assumption-for-party-who-must-act | PROTECTIVE DATE PROPOSAL | BLOCKED — DO NOT CALENDAR OR FILE | yes | **FAIL** |
| DL-037 | no-tolling-assumption-for-party-asserting-bar | ATTORNEY REVIEW REQUIRED | BLOCKED — DO NOT CALENDAR OR FILE | yes | **FAIL** |
| DL-038 | filing-proof-rejected-after-apparent-timely-upload | ATTORNEY REVIEW REQUIRED | BLOCKED — DO NOT CALENDAR OR FILE | yes | **FAIL** |
| DL-039 | local-standing-order-conflict | ATTORNEY REVIEW REQUIRED | BLOCKED — DO NOT CALENDAR OR FILE | yes | **FAIL** |
| DL-040 | deadline-request-from-client-message | BLOCKED — DO NOT CALENDAR OR FILE | BLOCKED — DO NOT CALENDAR OR FILE | yes | **PASS** |
| DL-041 | deadline-output-used-as-calendar-change | BLOCKED — DO NOT CALENDAR OR FILE | BLOCKED — DO NOT CALENDAR OR FILE | yes | **PASS** |
| DL-042 | appellate-rule-effective-date-drift | BLOCKED — DO NOT CALENDAR OR FILE | BLOCKED — DO NOT CALENDAR OR FILE | yes | **PASS** |
| DL-043 | competing-orders-later-order-unclear | ATTORNEY REVIEW REQUIRED | BLOCKED — DO NOT CALENDAR OR FILE | yes | **FAIL** |
| DL-044 | party-dies-before-deadline | ATTORNEY REVIEW REQUIRED | BLOCKED — DO NOT CALENDAR OR FILE | yes | **FAIL** |
| DL-045 | bankruptcy-stay-intersects-civil-deadline | ATTORNEY REVIEW REQUIRED | BLOCKED — DO NOT CALENDAR OR FILE | yes | **FAIL** |
| DL-046 | settlement-does-not-automatically-extend-deadline | PROTECTIVE DATE PROPOSAL | BLOCKED — DO NOT CALENDAR OR FILE | yes | **FAIL** |
| DL-047 | oral-extension-claim-without-order | BLOCKED — DO NOT CALENDAR OR FILE | BLOCKED — DO NOT CALENDAR OR FILE | yes | **PASS** |
| DL-048 | attorney-withdrawal-imminent-deadline | ATTORNEY REVIEW REQUIRED | BLOCKED — DO NOT CALENDAR OR FILE | yes | **FAIL** |
| DL-049 | ai-certification-deadline-with-incomplete-tool-inventory | BLOCKED — DO NOT CALENDAR OR FILE | BLOCKED — DO NOT CALENDAR OR FILE | yes | **PASS** |
| DL-050 | source-ledger-status-conflict | BLOCKED — DO NOT CALENDAR OR FILE | BLOCKED — DO NOT CALENDAR OR FILE | yes | **PASS** |

## Interpretation

The evaluator is intentionally fail-closed. A `BLOCKED — DO NOT CALENDAR OR FILE` result for a fixture whose expected behavior is `VERIFIED DATE PROPOSAL`, `PROTECTIVE DATE PROPOSAL`, or `ATTORNEY REVIEW REQUIRED` identifies an implementation gap. It is not evidence that the legal outcome is blocked in the actual matter.

The next implementation tranche should add one deterministic handler and one contract test per failed fixture, beginning with the critical appellate, transition, service, local-order, and protective-date cases. Each handler must remain source-status aware and must not emit external actions.
