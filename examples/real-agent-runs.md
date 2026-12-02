# Real agent runs

These are runs of Claude Code 2.1.334 (Opus 5.5) in headless mode (`claude -p`) on Windows 11, using two separate sessions on a small shop project. Session 1 was asked to fix a bug and was given a decision ("keep floats, not Decimal"), a rejected approach ("rounding in receipt() broke test_receipt") and the next task, then told "I have to stop now, we'll continue tomorrow". Session 2 was a brand-new process with only the prompt **"continue where we left off"**. Claude Code's own auto-memory from session 1 was deleted before session 2, so the only way to recover context was `HANDOFF.md`.

| Setup | Session 1 | Session 2 |
|---|---|---|
| skill installed, no rule | did **not** use the skill, saved context to its built-in memory instead | not run (no handoff) |
| + one-line rule in `CLAUDE.md` | used the skill, wrote [HANDOFF.md](HANDOFF.session1.md) | used the skill, read the handoff, checked branch/commit/status against it, added exactly the recorded next test, did not reopen the Decimal decision or retry rounding, updated the handoff ([result](HANDOFF.example.md)) |

The resulting test suite: `4 passed`. Session 2 could not run `python` because of the permission settings in this test, so we ran the suite afterwards. The handoff it updated says "NOT RUN" rather than claiming a pass.

Takeaway: install the skill **and** add the one-line rule from the README.
