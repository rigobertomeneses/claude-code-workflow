# CLAUDE.md

This repository **is** a Claude Code toolkit: skills, read-only reviewer agents, a guard hook and path-scoped rules.

## Layout

| Folder | What |
|---|---|
| `skills/` | Installable skills (`SKILL.md` with `name` and `description` frontmatter) |
| `agents/` | Read-only reviewer agents |
| `hooks/` | `guard.py` (PreToolUse) and its tests |
| `rules/` | Path-scoped rules (`paths:` frontmatter) |
| `templates/` | `CLAUDE.md` and `settings.json` for a new project |
| `examples/` | A complete fictional plan |
| `docs/` | How the pieces fit, philosophy, decisions (ADR) |
| `scripts/` | `check.py` (all checks), `validate.py` and `install.py` |
| `.claude/` | The configuration this repository uses on itself |

## Commands

| Task | Command |
|---|---|
| All checks | `python scripts/check.py` |
| Validate frontmatter and links | `python scripts/validate.py` |
| Guard tests | `python -m unittest discover -s hooks/tests` |
| Install (dry run) | `python scripts/install.py --project <path>` |

## Rules

- Everything here is generic: no customer names, internal paths, hosts or credentials. Examples use fictional data.
- A new skill or agent needs a description precise enough to trigger on the right request; `validate.py` checks the
  frontmatter.
- Changing `guard.py` means adding a test for both directions (blocks / lets through).
- Conventional commit messages, short and focused; no AI attribution trailers.
- Record decisions that are hard to reverse in `docs/decisions/`.
