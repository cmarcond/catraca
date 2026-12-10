"""Consistency checks for the evaluation cadence (G10b, evaluation per wave).

Stdlib only (unittest). Run from the repo root:

    python3 -m unittest discover -s tests
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
FRAMEWORK_DIRS = ("commands", "templates", "docs")


def framework_markdown():
    """The framework's own Markdown (not the examples, which are installed copies)."""
    yield REPO_ROOT / "README.md"
    for d in FRAMEWORK_DIRS:
        yield from sorted((REPO_ROOT / d).rglob("*.md"))


class CadenceTemplates(unittest.TestCase):
    def test_method_template_has_cadence_row(self):
        method = (REPO_ROOT / "templates" / "method.md").read_text(encoding="utf-8")
        self.assertIn("| Evaluation cadence |", method)

    def test_questions_template_asks_g10b(self):
        questions = (REPO_ROOT / "templates" / "questions.md").read_text(encoding="utf-8")
        self.assertIn("| G10b |", questions)

    def test_roadmap_template_has_wave_column(self):
        roadmap = (REPO_ROOT / "templates" / "roadmap.md").read_text(encoding="utf-8")
        self.assertIn("| # | Feature | Wave |", roadmap)

    def test_commands_define_the_legacy_default(self):
        # a project installed before G10b has no cadence in method.md: it must run as `feature`
        for name in ("evaluate.md", "implement.md", "status.md"):
            text = (REPO_ROOT / "commands" / name).read_text(encoding="utf-8")
            self.assertRegex(text, r"`feature`", name)
            self.assertRegex(text, r"(?i)no cadence recorded|cadence recorded\?", name)


class GateCount(unittest.TestCase):
    def test_every_g1_g12_mention_includes_g10b(self):
        offenders = []
        for path in framework_markdown():
            for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
                if re.search(r"G1[–-]G12", line) and "G10b" not in line:
                    offenders.append(f"{path.relative_to(REPO_ROOT)}:{n}")
        self.assertEqual(offenders, [])


if __name__ == "__main__":
    unittest.main()
