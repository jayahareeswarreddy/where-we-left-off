# where-we-left-off

**Make Claude Code, Codex, Cursor and OpenClaw remember where you left off between sessions.**

![Demo: session 1 writes HANDOFF.md, a new session continues from it](examples/demo.gif)

Every new agent session starts from zero. You re-explain the project, the agent re-opens decisions you already made, and it re-tries the fix that failed yesterday. Long sessions get compacted and lose the details too.

`where-we-left-off` is an agent skill that fixes this with one small file. At the end of a session the agent writes `HANDOFF.md`: the goal, verified git state, decisions with their reasons, **approaches that were tried and rejected**, gotchas, and the exact next step. At the start of the next session, the same or a different agent reads it, checks it against the repo, tells you in 3 lines where things stand, and carries on.

[![ci](https://github.com/jayahareeswarreddy/where-we-left-off/actions/workflows/ci.yml/badge.svg)](https://github.com/jayahareeswarreddy/where-we-left-off/actions/workflows/ci.yml)
![license](https://img.shields.io/badge/license-MIT-green)
![deps](https://img.shields.io/badge/dependencies-0-brightgreen)

## What a handoff looks like

```markdown
# Handoff - fix cart discount

## Goal
Discount is a fraction (0.1 = 10%) but was subtracted as an amount. Done = all tests pass.

## State
- Branch: `main` - Last commit: `edb7235 add rule`
- Uncommitted changes: `M cart.py`
- Tests: python -m pytest -q -> 3 passed

## Decisions
- Keep plain floats, not Decimal - the invoicing export depends on floats. (user decided)

## Tried and rejected
- Rounding inside receipt() - made test_receipt fail. (user tried)

## Next steps
1. Add a test for receipt() with a 10% discount in tests/test_cart.py.
```

The full template is in [skills/where-we-left-off/references/template.md](skills/where-we-left-off/references/template.md).

## Install

**Any agent** (Claude Code, Codex, Cursor, OpenCode and 75+ more, via [skills.sh](https://skills.sh)):

```bash
npx skills add jayahareeswarreddy/where-we-left-off
```

**Claude Code** (plugin):

```bash
claude plugin marketplace add jayahareeswarreddy/where-we-left-off
claude plugin install where-we-left-off@where-we-left-off
```

The plugin also installs a **session-start hook** that loads `HANDOFF.md` into the agent's context automatically, so resuming doesn't depend on the agent remembering the skill.

**Claude Code, Codex, OpenClaw** (installer, copies the skill to every agent it finds):

```bash
git clone https://github.com/jayahareeswarreddy/where-we-left-off
cd where-we-left-off
./install.sh            # macOS / Linux / Git Bash
.\install.ps1           # Windows PowerShell
```

**Manual:** copy `skills/where-we-left-off/` into `~/.claude/skills/` (Claude Code), `~/.agents/skills/` (Codex, OpenClaw), or your agent's skills folder. If your agent doesn't support skills, paste the SKILL.md workflow into its rules file.

**Recommended:** add this line to `~/.claude/CLAUDE.md` or `AGENTS.md`, so that every session checks for a handoff before doing anything else:

```markdown
At the start of a session, if HANDOFF.md exists, use the where-we-left-off skill to resume; when stopping with work unfinished, use it to write the handoff.
```

## How it works

1. **Ending a session:** say "let's stop here", "write a handoff" or "continue tomorrow" (or just stop mid-task). The agent collects the facts with git commands and runs the tests, so the note isn't written from memory. It then writes `HANDOFF.md` and keeps it out of commits via `.git/info/exclude`.
2. **Starting a session:** the agent reads `HANDOFF.md` and compares its recorded branch, commit and changes with the repo. If they don't match, it warns you that the note may be stale. It summarises the situation in 3 lines and continues from **Next steps**, without retrying anything in **Tried and rejected**.
3. **Switching agents:** it's a plain Markdown file, so a handoff written by Claude Code can be picked up by Codex, Cursor or a teammate.

## FAQ

### Claude Code forgets everything between sessions. How do I keep context?

Claude Code doesn't carry a conversation into the next session, and `--resume` brings back the whole long transcript. A handoff is the distilled version: what the next session needs, and nothing it doesn't.

### Claude keeps trying the same fix that already failed

That's what the **Tried and rejected** section is for. Every failed or refused approach is recorded with its reason, and the resuming agent is told not to repeat it unless it has a new reason.

### Context window full / conversation compacted and lost details

Write a handoff before the context fills up. The skill also tells the agent to write one when the conversation has grown long. The note is under 80 lines, so it costs almost nothing to read back.

### How is this different from CLAUDE.md or memory files?

CLAUDE.md holds permanent project rules. A handoff holds the state of *one piece of work in progress*, and it's replaced each time. Use both.

### Is HANDOFF.md committed?

No. By default it goes in `.git/info/exclude`, so it stays on your machine. Commit it on purpose if you want to hand work to a teammate.

## Part of a series

The first skill in the series is [only-what-i-asked](https://github.com/jayahareeswarreddy/only-what-i-asked), which stops agents changing what you didn't ask for.
- [break-the-loop](https://github.com/jayahareeswarreddy/break-the-loop): stops agents retrying the same failing fix

## License

MIT
