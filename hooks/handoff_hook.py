"""SessionStart hook for where-we-left-off: if HANDOFF.md exists, put it in front of the agent."""
import json
import subprocess
import sys
from pathlib import Path

MAX_CHARS = 12000


def main():
    try:
        data = json.loads(sys.stdin.read() or "{}")
    except ValueError:
        return 0
    cwd = data.get("cwd") or "."
    try:
        try:
            top = subprocess.run(["git", "rev-parse", "--show-toplevel"], cwd=cwd, capture_output=True,
                                 text=True).stdout.strip()
        except OSError:  # git not installed: use the project folder, as the skill does
            top = ""
        f = Path(top or cwd) / "HANDOFF.md"
        if f.exists():
            body = f.read_text(encoding="utf-8", errors="replace")
            if len(body) > MAX_CHARS:
                body = body[:MAX_CHARS] + "\n\n[truncated - read the rest of %s]" % f
            text = ("where-we-left-off: this project has a HANDOFF.md from a previous session. Use the "
                    "where-we-left-off skill to resume: verify its State against git, tell the user in 3 lines "
                    "where things stand, respect 'Tried and rejected', continue from 'Next steps'.\n\n"
                    + body)
        else:
            text = ("where-we-left-off is installed: when the user stops with work unfinished, use it to "
                    "write HANDOFF.md.")
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": text}}))
    except Exception:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
