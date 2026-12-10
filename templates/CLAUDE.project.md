# CLAUDE.md

## Project

<!-- What it is, who uses it, where it runs -->

## Stack and commands

| Task | Command |
|---|---|
| Install | |
| Run | |
| Lint (touched files) | |
| Types | |
| Tests (once, at the end of a plan) | |

## Rules

- Plan before code for anything that crosses components or is irreversible (`/plan-senior`).
- Follow the pattern of the closest existing module; no drive-by refactors.
- During development run lint and type checks on touched files; full test suites run once at the end and in CI.
- No real customer data, secrets or `.env` in the repository.
- Conventional commit messages, short and focused.
- Document before handing off (`/document`): the plan and the official docs.

## Environments

| Environment | URL / database | Read-only for the agent? |
|---|---|---|
| Local | | No |
| Staging | | Yes unless approved |
| Production | | Yes; writes need explicit approval |
