"""Static package contracts. See tests/cases for the separate behavior checks."""

import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
P = ROOT / "plugins/privmason"
S = P / "skills"
D = S / "privacy-by-design"
R = D / "references"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class Package(unittest.TestCase):
    def test_entry(self):
        manifest = P / "plugin.json"
        self.assertTrue(manifest.is_file(), "Missing plugins/privmason/plugin.json")
        m = json.loads(read(manifest))
        self.assertEqual((m["name"], m["version"]), ("privmason", "0.1.0"))
        self.assertEqual(set(m), {"$schema", "name", "version", "description"})
        self.assertEqual(m["$schema"], "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json")
        self.assertIsInstance(m["description"], str)
        self.assertTrue(m["description"].strip())

        catalog = json.loads(read(ROOT / ".agents/plugins/marketplace.json"))
        self.assertEqual(catalog["name"], "privmason-local")
        self.assertEqual(len(catalog["plugins"]), 1)
        plugin = catalog["plugins"][0]
        self.assertEqual(plugin["name"], m["name"])
        self.assertEqual(plugin["source"], {"source": "local", "path": "./plugins/privmason"})
        self.assertEqual(plugin["policy"], {"installation": "AVAILABLE", "authentication": "ON_INSTALL"})
        self.assertEqual(plugin["category"], "Productivity")

        skill = read(D / "SKILL.md")
        self.assertTrue(skill.startswith("---\n"))
        frontmatter, separator, _ = skill[4:].partition("\n---\n")
        self.assertTrue(separator, "Missing end of SKILL.md frontmatter")
        self.assertIn("name: privacy-by-design", frontmatter.splitlines())
        self.assertRegex(frontmatter, r"(?m)^description: +\S")
        scope = read(R / "scope.md")
        for status in ("bestätigt", "beobachtet", "angenommen", "unbekannt", "widersprüchlich"):
            self.assertIn(status, scope)
        self.assertIn("F1", read(R / "templates/context.md"))
