# Philosophy

1. **Separate what was asked, what was proposed and what was verified.** Most trouble with AI-assisted work comes from
   mixing the three: a plan that reads like a status report, a status report that reads like a test result.
2. **Evidence is a command and its output, now.** Not a comment, not memory, not a previous run.
3. **The human owns the gates.** The agent can plan, write code, run cheap checks and commit locally. Pushing,
   deploying, touching shared data and anything irreversible needs an explicit yes for that step.
4. **Smallest change that solves the problem.** Follow the closest existing module; findings that are not the cause
   go to a list, not into the diff.
5. **Cheap checks always, expensive checks once.** Lint and types on touched files during development; full suites
   once at the end and on CI. Never report as green what did not run.
6. **Reviewers do not edit.** A read-only agent that reports is easy to trust; one that "fixes while reviewing" hides
   its own changes inside the review.
7. **Guards fail open.** A bug in a safety hook must never block normal work; that is why the hook has tests for both
   directions (it blocks what it should and lets the rest through).
