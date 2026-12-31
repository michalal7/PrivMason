"""Validate the public contribution templates and local check commands."""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def pr_ok(text: str) -> bool:
    required = {
        "Milestone and issues", "Base and head", "Changes", "Static checks",
        "Behavior checks", "Known limits", "Review",
    }
    headings = set(re.findall(r"^## (.+)$", text, re.MULTILINE))
    boxes = re.findall(r"^[ \t]*[-*+] \[([ xX])\]", text, re.MULTILINE)
    return required <= headings and boxes == [" "] * 7


class ProcessTests(unittest.TestCase):
    def read(self, name):
        path = ROOT / name
        self.assertTrue(path.is_file(), f"Missing {name}")
        return path.read_text(encoding="utf-8")

    def test_issue_template(self):
        template = self.read(".github/ISSUE_TEMPLATE/task.md")
        start, metadata, body = template.split("---\n", 2)
        self.assertEqual(start, "")
        for field in ("name", "about"):
            self.assertRegex(metadata, rf"(?m)^{field}: +\S")
        for heading in ("Goal", "Scope", "Acceptance criteria", "Synthetic example", "Out of scope"):
            self.assertIn(f"## {heading}", body.splitlines())

    def test_pr_template(self):
        template = self.read(".github/pull_request_template.md")
        self.assertTrue(pr_ok(template))
        self.assertFalse(pr_ok(template.replace("[ ]", "[x]", 1)))
        self.assertFalse(pr_ok(template.replace("Known limits", "Other")))
        self.assertFalse(pr_ok(template + "\n- [X] Extra approval\n"))

    def test_contribution_commands(self):
        guide = self.read("CONTRIBUTING.md")
        self.assertIn("Python 3.11", guide)
        for args in ("--infra", "--through T2", "--pr-base "):
            self.assertIn(f"python -B ci/check.py {args}", guide)
