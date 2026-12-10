# How the pieces fit

```
request ──► plan-senior ──► ask-questions ──► approved plan
                                                   │
              ┌────────────────────────────────────┘
              ▼
        phase by phase:  code ─► lint + types on touched files ─► measure (request, screen)
              │                 ▲
              │      guard hook blocks risky commands on every tool call
              ▼
        reviewers (read-only agents): code, security, performance, contract, docs, copy
              │
              ▼
        single test run at the end ─► document (plan + official docs) ─► commit ─► owner approves push
```

| Piece | Kind | When it runs |
|---|---|---|
| `plan-senior` | Skill | Before any non-trivial change |
| `ask-questions` | Skill | When decisions are open; once per batch |
| `progress-report` | Skill | Whenever someone asks how it is going |
| `document` | Skill | At the end of each phase and before hand-off |
| `stack-requirements` | Skill | New project, change review, before release |
| Reviewers | Agents (read-only) | After code changes, before committing |
| `guard.py` | `PreToolUse` hook | On every Bash, Read, Edit and Write call |
| `rules/*.md` | Path-scoped rules | Loaded only when files under those paths are touched |
