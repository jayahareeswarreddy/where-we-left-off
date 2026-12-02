import re
import unittest

from helpers import SKILL

SECTIONS = ["Goal", "State", "Done", "Decisions", "Tried and rejected",
            "Gotchas", "Next steps", "Open questions"]


def frontmatter_and_body():
    text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    assert text.startswith("---\n")
    return text[4:].split("\n---\n", 1)


class SkillTests(unittest.TestCase):
    def test_frontmatter(self):
        front, body = frontmatter_and_body()
        self.assertIn("name: where-we-left-off", front)
        desc = re.search(r"^description:\s*(.+)$", front, re.M).group(1)
        self.assertTrue(desc.startswith("You MUST use this"), desc[:40])
        self.assertLessEqual(len(desc), 1024)
        for word in ("HANDOFF.md", "start of", "end"):
            self.assertIn(word, desc)
        self.assertLessEqual(len(body.splitlines()), 120)

    def test_template_has_every_section_in_order(self):
        tpl = (SKILL / "references" / "template.md").read_text(encoding="utf-8")
        heads = re.findall(r"^## (.+)$", tpl, re.M)
        self.assertEqual(heads, SECTIONS)

    def test_skill_names_every_section_and_git_facts(self):
        _, body = frontmatter_and_body()
        for s in SECTIONS:
            self.assertIn(s, body)
        for cmd in ("git rev-parse --abbrev-ref HEAD", "git status --short", "git log -1"):
            self.assertIn(cmd, body)


if __name__ == "__main__":
    unittest.main()
