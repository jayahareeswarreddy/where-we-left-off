import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HOOK = Path(__file__).resolve().parent.parent / "hooks" / "handoff_hook.py"


def run(cwd):
    p = subprocess.run([sys.executable, str(HOOK)], input=json.dumps({"cwd": str(cwd)}), capture_output=True,
                       text=True, encoding="utf-8")
    return p.returncode, json.loads(p.stdout)["hookSpecificOutput"]["additionalContext"]


class HandoffHookTests(unittest.TestCase):
    def test_injects_existing_handoff_from_subdir(self):
        d = Path(tempfile.mkdtemp())
        subprocess.run(["git", "init", "-q"], cwd=str(d))
        (d / "src").mkdir()
        (d / "HANDOFF.md").write_text("# Handoff - x\n## Next steps\n1. add the receipt test\n", encoding="utf-8")
        code, ctx = run(d / "src")
        self.assertEqual(code, 0)
        self.assertIn("add the receipt test", ctx)
        self.assertIn("resume", ctx)

    def test_works_without_git_and_flags_truncation(self):
        d = Path(tempfile.mkdtemp())
        (d / "HANDOFF.md").write_text("# Handoff\n" + "x" * 13000 + "\nTAIL\n", encoding="utf-8")
        p = subprocess.run([sys.executable, str(HOOK)], input=json.dumps({"cwd": str(d)}), capture_output=True,
                           text=True, encoding="utf-8", env={"PATH": "", "SYSTEMROOT": os.environ.get("SYSTEMROOT", "")})
        ctx = json.loads(p.stdout)["hookSpecificOutput"]["additionalContext"]
        self.assertIn("previous session", ctx)
        self.assertIn("truncated", ctx)
        self.assertNotIn("TAIL", ctx)

    def test_no_handoff_gives_short_reminder(self):
        code, ctx = run(Path(tempfile.mkdtemp()))
        self.assertEqual(code, 0)
        self.assertNotIn("previous session", ctx)


if __name__ == "__main__":
    unittest.main()
