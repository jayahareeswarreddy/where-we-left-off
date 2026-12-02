---
name: where-we-left-off
description: You MUST use this at the start of every session in a project that has a HANDOFF.md (read it before doing anything else), and at the end of a work session - when the user says they will continue later, asks for a handoff/summary/save point, the context is getting long, or a task is left unfinished. Writes and reads HANDOFF.md, a short, verified note of the goal, decisions, rejected approaches, gotchas and exact next step, so the next session (any agent - Claude Code, Codex, Cursor, OpenClaw) continues instead of starting over.
license: MIT
---

# Where we left off

Agents forget everything between sessions, and lose detail when long conversations are compacted. The user then re-explains the project, and the agent re-tries fixes that already failed. A handoff file fixes that: one short note, written at the end of a session and read at the start of the next.

The file is `HANDOFF.md` at the repository root (the project folder if there is no git repo).

## At the start of a session: resume

If `HANDOFF.md` exists, read it before anything else, then:

1. Verify it against reality. Run `git rev-parse --abbrev-ref HEAD`, `git log -1 --format="%h %s"` and `git status --short`, and compare them with the **State** section. If they differ, say so - the note may be stale or someone else changed the code.
2. Tell the user in at most 3 lines: the goal, where things stand, and the next step you are about to take. Ask before starting if the next step is risky or the note is stale.
3. Respect **Tried and rejected** - do not retry those approaches unless the user asks or you have a new reason, which you state.
4. Continue from **Next steps**. When you finish the task, update the file (or delete it if nothing is left and the user agrees).

If there is no `HANDOFF.md`, do nothing special.

## At the end of a session: write the handoff

Write it when the user stops for now, asks for a handoff, says "continue later", the conversation has grown long, or you stop with work unfinished. Do not wait to be asked if the task is clearly unfinished.

1. Collect the facts with commands, not from memory: `git rev-parse --abbrev-ref HEAD`, `git log -1 --format="%h %s"`, `git status --short`. Run the test command if there is a fast one and record the result.
2. Fill in [references/template.md](references/template.md) and save it as `HANDOFF.md`, replacing any old one. Use exactly these sections: Goal, State, Done, Decisions, Tried and rejected, Gotchas, Next steps, Open questions.
3. Keep `HANDOFF.md` out of commits unless the user wants it shared: add `HANDOFF.md` to `.git/info/exclude` (never edit the user's `.gitignore` without asking).
4. Tell the user the file was written and show its **Next steps** section.

## Rules for a good handoff

- **Facts, not a transcript.** Under 80 lines. Someone who never saw this conversation must be able to continue from it.
- **Specific.** Exact file paths, function names, commands, error messages. "Fixed the parser" is useless; "`src/parse.py:parse_date` now accepts ISO weeks; tests in `tests/test_parse.py`" is useful.
- **Decisions with their reason**, including what the user decided, so the next session does not reopen them.
- **Tried and rejected** is the most valuable section: every approach that failed or the user turned down, and why. This stops the next session from repeating it.
- **Next steps start with the very next action**, concrete enough to execute without asking: which file, which command.
- **Never put secrets** (keys, tokens, passwords, personal data) in the file.
- Mark guesses as guesses. If tests were not run, say "not run".
