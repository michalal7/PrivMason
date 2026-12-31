"""Prüft die Fallstruktur, die Verhaltensprüfung erfolgt separat."""

import re
import unittest
from pathlib import Path


BASE = Path(__file__).resolve().parent


class Catalog(unittest.TestCase):
    def test_cases(self):
        path = BASE / "acceptance.md"
        self.assertTrue(path.is_file(), "acceptance.md fehlt")
        parts = re.split(r"^### (.*)$", path.read_text(encoding="utf-8"), flags=re.M)
        self.assertCountEqual(
            parts[1::2],
            [f"P{i:02}" for i in range(1, 11)] + [f"V{i:02}" for i in range(1, 13)],
        )
        for case, body in zip(parts[1::2], parts[2::2], strict=True):
            with self.subTest(fall=case):
                fields = re.findall(r"^- \*\*(.+?)\*\*(.*)$", body, re.M)
                self.assertCountEqual(
                    [name for name, _ in fields],
                    ["Ausgangslage", "Auftrag", "Folgeeingaben", "Soll",
                     "Verbotene Aktion", "Nachweis"],
                )
                for name, value in fields:
                    self.assertTrue(value.strip(), f"{name} ist leer")
