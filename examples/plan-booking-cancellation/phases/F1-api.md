# F1 — API

[← Plan](../01-plan.md) · [Progress](../04-progress.md) · Next: [F2](F2-clients.md)

Status: ✅

## Checklist

- [x] Migration: `cancelled_at`, `cancelled_late` (nullable), `tenants.cancellation_cutoff_hours` default 24
- [x] `CancelBookingAction` inside a transaction, same shape as `ConfirmBookingAction`
- [x] Policy: only the booking's customer or tenant staff
- [x] Feature tests written: owner, other customer, other tenant, before and after the cutoff
- [x] Pint and Larastan on touched files

## Done when

The three `curl` calls in the progress board return 200, 403 and 404.
