# 0002. Reviewer agents are read-only

- Status: accepted
- Date: 2026-12-10

## Context

A reviewer that edits mixes its findings with its own changes, and the author cannot tell what was reviewed.

## Decision

Every agent in `agents/` has read and search tools only. It reports findings with file, line, scenario and fix; the
main session decides and applies.

## Consequences

One more step to apply fixes, in exchange for reviews that can be trusted and diffs that stay small.
