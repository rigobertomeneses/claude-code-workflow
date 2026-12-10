# 0001. Plans split into several linked files

- Status: accepted
- Date: 2026-12-10

## Context

Single-file plans grow past a thousand lines, mix status with design and become impossible to resume.

## Decision

A plan is a folder: frozen request, an index, diagnosis, progress (with the resume point), validation and one file per
phase with its checklist. Each fact lives in one file.

## Consequences

Resuming is reading `04-progress.md` and the current phase. The cost is keeping states in sync between the board and
the phase file; the `document` skill checks it.
