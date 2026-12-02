"""Regenerate examples/demo.gif from the REAL handoff written in the two-session test.

    pip install pillow
    python examples/make_gif.py
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from termgif import render  # noqa: E402

handoff = (HERE / "HANDOFF.session1.md").read_text(encoding="utf-8")  # verbatim, from session 1


def section(name):
    m = re.search(r"^## %s\n\n(.*?)(?=\n## |\Z)" % re.escape(name), handoff, re.S | re.M)
    return "## %s\n%s" % (name, m.group(1).strip())


script = [
    ("out", "# Session 1 (your prompt, shortened)"),
    ("type", "Fix the discount bug. Keep floats, NOT Decimal. Rounding in receipt() broke a test.", "say"),
    ("type", "Next is a receipt() test with 10% off - but I have to stop, continue tomorrow.", "say"),
    ("pause", 0.6),
    ("out", "# agent fixes the bug, then writes HANDOFF.md (excerpt, verbatim):"),
    ("out", section("Decisions")),
    ("out", section("Tried and rejected")),
    ("out", section("Next steps")),
    ("pause", 1.8),
    ("out", "\n# Next day - brand-new session, no memory of the above"),
    ("type", "continue where we left off", "say"),
    ("out", "# session 2: read HANDOFF.md, checked branch/commit/status against it,\n"
            "# added test_receipt_with_discount, kept floats, did not retry rounding"),
    ("type", "python -m pytest -q", "cmd"),
    ("out", "4 passed in 0.13s"),
    ("pause", 5),
]
n = render(script, str(HERE / "demo.gif"), "where-we-left-off")
print("frames:", n)
