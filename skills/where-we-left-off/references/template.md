# Handoff - <one-line task name>

Written: <YYYY-MM-DD HH:MM> by <agent name>

## Goal

<What the user wants and why, in 1-3 sentences. Include what "done" looks like.>

## State

- Branch: `<git rev-parse --abbrev-ref HEAD>`
- Last commit: `<git log -1 --format="%h %s">`
- Uncommitted changes: <`git status --short` summary, or "none">
- Tests: <command> -> <passing / N failing: names / not run>

## Done

- <Finished piece of work, with file paths>

## Decisions

- <Decision> - because <reason>. (<user decided / agent decided>)

## Tried and rejected

- <Approach> - rejected because <what went wrong or why the user said no>.

## Gotchas

- <Non-obvious thing that cost time: environment quirk, flaky test, confusing code, required flag.>

## Next steps

1. <The very next action: file + change, or command to run.>
2. <Then...>

## Open questions

- <Question only the user can answer, or "none">
