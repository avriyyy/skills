---
run_id: QA-EXAMPLE-01
date: "2026-01-15"
product: Studio booking
build: demo-42
environment: isolated demo
method: simulated visitor walkthrough
---

# CRITIC.md | Studio booking

Illustrative example only. The observations and counts below are fictional.

## Decision summary

Hold the mobile booking rollout. A fixed footer prevents phone users from confirming a time. Desktop booking works, but correcting a contact error requires selecting the date again.

**Coverage** - 5 journeys. 2 passed, 1 failed, 1 blocked, 1 untested.

**Open findings** - 2 total. S0 Critical 0, S1 High 1, S2 Medium 1, S3 Low 0.

## Scope and conditions

- Target: local demo, /book and /bookings. Synthetic visitor and staff accounts.
- Desktop: Chromium, 1440 x 900 CSS pixels, mouse and keyboard.
- Mobile: Chromium touch emulation, 390 x 844 CSS pixels. No physical phone tested.
- Expectations: booking brief REQ-007 and AC-012, visible button labels and the selected date shown in the review step.
- Exclusions: real payment, email delivery and production records.

## Journeys

| ID | Actor and goal | Expected outcome | Observed result | Status | Findings |
|---|---|---|---|---|---|
| J-001 | Visitor, desktop /book | Confirm an open slot | Confirmation code survives reload | PASS | None |
| J-002 | Visitor, mobile /book | Confirm the same type of slot | Footer intercepts Confirm | FAIL | CR-001 |
| J-003 | Visitor, desktop /book | Correct email and complete booking | Completed after selecting the date again | PASS | CR-002 |
| J-004 | Staff, desktop /bookings | Review new booking | Staff fixture unavailable | BLOCKED | None |
| J-005 | Visitor, physical phone /book | Complete with virtual keyboard open | No device run | UNTESTED | None |

## Findings

### CR-001 | Footer covers Confirm on phones

**S1 High | Layout defect | Open | J-002 | 2 of 2 attempts**

**Location and conditions** - /book, review step, signed-in visitor, 390 x 844 touch emulation.

1. Select an available time and enter valid contact details.
2. Open Review and scroll to the bottom.
3. Tap the center of Confirm.

**Expected** - AC-012 requires a reachable confirmation action on supported phones.

**Observed and evidence** - At maximum scroll the button spans y=794 to 838. The footer occupies y=780 to 844. Both taps opened Help. No reservation appeared in the test account.

**Impact and workaround** - Touch users cannot complete the booking at this size. No in-flow workaround found.

**Recommended correction** - Reserve the footer height and bottom safe area in the scroll container.

**Retest** - At 390 x 844 and one narrower supported width, tap Confirm once. Verify one booking, a visible confirmation and a working Help link.

### CR-002 | Email correction clears the selected date

**S2 Medium | Recovery friction | Open | J-003 | 1 of 1 attempt**

**Location and conditions** - /book, contact step, desktop keyboard.

1. Select 20 January, 10:00.
2. Submit an incomplete email address.
3. Correct the email and continue.

**Expected** - Unrelated valid selections should survive correction. This is a usability expectation.

**Observed and evidence** - The date changed from “20 January, 10:00” to “Choose a time” when the inline email error appeared. The original slot remained available.

**Impact and workaround** - The visitor must return one step and reselect the slot. Completion succeeds after that extra step.

**Recommended correction** - Preserve the valid date while correcting contact fields. Recheck availability on submit.

**Retest** - Submit an invalid email, correct it, then confirm the original slot without revisiting the calendar.

## What worked

The desktop confirmation displayed the booking code after reload. Preserve that recovery path.

## Priorities and coverage gaps

1. Resolve CR-001 and check on a physical phone before mobile release.
2. Address CR-002 and repeat the keyboard journey.
3. Obtain a staff fixture for J-004. The staff experience remains unknown.

## Retest history

Initial walkthrough. Both issues remain open. No fixes have been tested.
