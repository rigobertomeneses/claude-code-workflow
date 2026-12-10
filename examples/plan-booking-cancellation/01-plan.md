# Plan: booking cancellation

| Field | Value |
|---|---|
| Status | **DONE** (fictional example) |
| Level | **Standard**: changes an API contract used by two clients |
| Progress | 3 of 3 phases, see [progress](04-progress.md) |

## File map

| File | Content |
|---|---|
| [00-original-request.md](00-original-request.md) | The request, verbatim |
| [04-progress.md](04-progress.md) | Board, log and resume point |
| [phases/F1-api.md](phases/F1-api.md) | Endpoint, rule and tests |
| [phases/F2-clients.md](phases/F2-clients.md) | App action and panel column |
| [phases/F3-validation.md](phases/F3-validation.md) | Single test run and release checklist |

## Requirements

| ID | Requirement | Phase | Accepted when |
|---|---|---|---|
| RQ-1 | A customer cancels their own booking | F1, F2 | `POST /bookings/{id}/cancel` returns 200 for the owner, 403 for another customer, 404 for another tenant |
| RQ-2 | Less than 24 h before start → cancelled but flagged `late` | F1 | Feature test with a frozen clock |
| RQ-3 | The owner sees cancellations in the panel | F2 | Status filter and column |

## Decisions

| ID | Decision | Origin | Discarded |
|---|---|---|---|
| D-1 | The cutoff (24 h) is tenant configuration, not a constant | Asked: "could another business want 12 h?" → yes | Hard-coded 24 h |
| D-2 | Cancellation is a status change, never a delete | Default, announced | Soft delete: loses the audit trail |
| D-3 | New field `cancelled_late` is additive; old app versions ignore it | Contract rule | Renaming `status` values |

## Footprint

| Phase | Touches | Pattern | Does not touch |
|---|---|---|---|
| F1 | `BookingController@cancel`, `CancelBookingAction`, migration adding `cancelled_at`, `cancelled_late`, `tenants.cancellation_cutoff_hours` | Same as `ConfirmBookingAction` | Payments |
| F2 | App booking detail, panel bookings list | Existing detail and list screens | Navigation |

## Gates

Implement (owner) · migration on the local database (owner) · commit (allowed) · push and deploy (owner, separately).

## Risks and rollback

| Risk | Mitigation |
|---|---|
| Old app versions break on the new status | Additive field; `status` keeps its existing values plus `cancelled` already handled by clients |
| Clock or timezone errors on the 24 h rule | Compare in UTC; tests with a frozen clock around the boundary |

Rollback: disable the route by config, keep the columns (additive, nullable); cancelled bookings stay cancelled
because customers were already notified.

## Estimate

best 4 h · likely 6 h · worst 10 h
