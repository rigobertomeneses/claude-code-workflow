# 0003. The guard hook fails open and asks before it denies

- Status: accepted
- Date: 2026-12-10

## Context

A safety hook runs on every tool call. If it crashes and blocks, the whole session stops for a bug unrelated to the
work.

## Decision

`hooks/guard.py` denies only what is never reasonable without a human (force-push to protected branches, staging
secrets, reading `.env`, recursive deletes outside the project), asks for what is legitimate but irreversible
(deploys, publishing, destructive migrations) and lets everything else through. Any internal error exits 0 without a
decision.

## Consequences

A broken guard protects nothing until it is fixed, so it has tests for both directions, run by `scripts/check.py` before every release.
