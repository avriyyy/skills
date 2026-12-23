---
id: PRD-STUDIO-001
kind: PRD
status: draft
revision: 1
language: en
updated: "2026-12-23"
---

# Studio booking

Illustrative project. All requirements below are proposals. Replace this example with the actual interview decisions.

## 1. Summary

Studio customers currently request a time by message and wait for staff to confirm. The first release lets signed-in customers reserve one open slot and see confirmation immediately. Staff keep their existing schedule editor.

## 2. Outcomes and scope

Measure completed bookings per eligible visitor each week using deduplicated booking events. Baseline and target await pilot data. Launch requires zero double bookings in concurrency tests. Payments, cancellation, recurring bookings and staff scheduling are out of scope.

## 3. Journey and access

Visitors can browse open times. Customers can reserve and see only their own confirmation. Staff maintain availability. Show studio-local times with a named time zone. Retain the selected slot through sign-in and recheck availability on return.

```mermaid
flowchart TD
  A["Choose an open slot"] --> B{"Signed in?"}
  B -->|No| C["Sign in"]
  C --> B
  B -->|Yes| D["Submit reservation"]
  D --> E{"Confirmed?"}
  E -->|Yes| F["Show confirmation"]
  E -->|Taken| G["Refresh availability"]
  G --> A
  E -->|Unknown| H["Check request status"]
  H --> E
```

Only a confirmed write counts as success. If status remains unknown after a bounded check, offer a manual status refresh. Never create a new request on timeout.

## 4. Requirements

P0 blocks launch. All rows derive from the proposed first-release journey.

| ID | Priority | Required behavior | Depends on | Acceptance |
|---|---|---|---|---|
| REQ-001 | P0 | Show only available slots in studio time. | Schedule feed | AC-001 |
| REQ-002 | P0 | Restrict reservations to verified customers. | Session service | AC-002 |
| REQ-003 | P0 | Allow at most one reservation per slot. | REQ-002 | AC-003 |
| REQ-004 | P0 | Replay an identical request without a second write. | REQ-003 | AC-004 |

## 5. Data and interfaces

```mermaid
erDiagram
  CUSTOMER ||--o{ RESERVATION : makes
  SLOT ||--o| RESERVATION : receives
  CUSTOMER {
    string id PK
  }
  SLOT {
    string id PK
    datetime starts_at
  }
  RESERVATION {
    string id PK
    string slot_id FK, UK
    string customer_id FK
    string request_id
  }
```

A customer may hold multiple reservations. A slot has zero or one. All fields are required and non-null. Store starts_at in UTC. Enforce unique slot_id and unique (customer_id, request_id). The schedule owns slots. Derive customer_id from the verified session.

Proposed POST /reservations uses the [request schema](reservation.schema.json). Reject malformed requests with 400 and unauthenticated requests with 401. Return 201 with reservationId and slotId after commit. Identical replays return 200 with the original record. Return 409 for a taken slot or a request ID reused with different input. Never disclose another customer.

Valid request:

```json
{"slotId":"slot_123456","requestId":"req_012345abcdef"}
```

Rejected request with missing requestId:

```json
{"slotId":"slot_123456"}
```

## 6. UX and quality

Keep the date visible during refresh. Provide a next-day action when empty. Disable repeat submission while pending. Announce success once. On conflict focus the refreshed slot list and retain the date. Verify keyboard completion and readable reflow at 320 CSS pixels. Exclude identities from analytics. Review data retention before launch.

## 7. Acceptance criteria

| ID | Given | When | Then | Test level |
|---|---|---|---|---|
| AC-001 | One booked and one open slot | A visitor opens the schedule | Only the open time appears with its zone | Browser |
| AC-002 | An expired session | A reservation is submitted | The API returns 401 and writes nothing | Integration |
| AC-003 | Two customers and one open slot | Both submit concurrently | One receives 201, one receives 409 and one row exists | Database integration |
| AC-004 | A committed write with a lost response | The customer retries the same request | The original ID returns and the row count remains one | Integration |

## 8. Delivery and open decisions

1. Connect the schedule feed and verify AC-001.
2. Require verified identity and an atomic slot claim. Pass AC-002 and AC-003.
3. Add replay handling and recovery UI. Pass AC-004 and the keyboard journey before pilot rollout.

Pilot with one studio behind a feature flag. Monitor conflicts, unknown outcomes and duplicate rows. Disable new claims if duplicate rows appear. Preserve confirmed bookings for reconciliation.

- DEC-001. Use atomic claims because overlapping submissions can observe the same availability.
- ASM-001. The existing identity system provides a stable customer ID. Verify before step 2.
- Q-001. Which studio time zone applies? Blocks AC-001 until confirmed.
- Q-002. How long should booking records be retained? Blocks production release.

Revision 1 records the proposed pilot. No tests have run against a production implementation.
