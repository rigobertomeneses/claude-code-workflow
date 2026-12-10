# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Changed

- Checks run locally with `scripts/check.py` instead of GitHub Actions.

## [0.1.0] - 2026-12-10

### Added

- Skills: `plan-senior`, `document`, `ask-questions`, `progress-report`, `stack-requirements` (with references).
- Read-only agents: code, security, performance, API contract, docs and UX copy reviewers.
- `hooks/guard.py` PreToolUse guard with tests for both directions.
- Path-scoped rules for backend, panel and app.
- Project templates, a complete example plan, docs and ADRs.
- `scripts/validate.py` and `scripts/install.py`; CI on GitHub Actions.
