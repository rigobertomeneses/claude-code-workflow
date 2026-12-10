---
name: release
description: Cuts a release of this toolkit - validates skills, agents and links, runs the guard tests, moves CHANGELOG entries from Unreleased to a version and tags it. Use when asked to release or tag a new version of claude-code-workflow.
---

# Release

1. `python scripts/check.py` must exit 0 (validation and guard tests).
2. Read the diff since the last tag once more.
3. Move the `[Unreleased]` entries of `CHANGELOG.md` to `## [x.y.z] - YYYY-MM-DD`.
4. Commit `chore: release x.y.z` and tag `vx.y.z`.
5. Push only when the owner asks.
