"""Static package contracts. See tests/cases for the separate behavior checks."""

import json
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
P = ROOT / "plugins/privmason"
S = P / "skills"
D = S / "privacy-by-design"
R = D / "references"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def markdown_links(body: str) -> set[str]:
    return set(re.findall(r"(?<![!\\])\[[^\]\n]+\]\(([^)\s]+)\)", body))


def skill_links(skill: str) -> set[str]:
    return markdown_links(skill.partition("\n---\n")[2])


def table_labels(markdown: str, heading: str) -> list[str]:
    """Read the first column of a named Markdown table, ignoring inline code marks."""
    for block in markdown.split("\n\n"):
        rows = block.splitlines()
        if rows and rows[0].startswith(f"| {heading} |"):
            return [row.split("|")[1].strip().strip("`") for row in rows[2:] if row.startswith("|")]
    raise AssertionError(f"Missing table: {heading}")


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
        links = skill_links(skill)
        self.assertIn("references/scope.md", links)
        self.assertIn("references/templates/context.md", links)
        scope = read(R / "scope.md")
        self.assertCountEqual(
            table_labels(scope, "Status"),
            ["bestätigt", "beobachtet", "angenommen", "unbekannt", "widersprüchlich"],
        )
        self.assertIn("F1", read(R / "templates/context.md"))

    def test_decision(self):
        links = skill_links(read(D / "SKILL.md"))
        self.assertIn("references/decision.md", links)
        self.assertIn("references/templates/finding.md", links)
        decision = R / "decision.md"
        self.assertTrue(decision.is_file(), "Missing references/decision.md")
        rules = read(decision)
        self.assertCountEqual(
            table_labels(rules, "Risiko"), ["gering", "moderat", "erhöht", "erheblich"]
        )
        self.assertCountEqual(
            table_labels(rules, "Bewertungssicherheit"), ["hoch", "mittel", "gering"]
        )
        self.assertIn("nicht einstufbar", rules.lower())
        self.assertIn("wiederaufnahmebedingung", rules.lower())

        finding = read(R / "templates/finding.md")
        for term in ("B1", "F1", "bestanden", "fehlgeschlagen", "nicht geprüft"):
            self.assertRegex(finding, rf"\b{term}\b")

    def test_law(self):
        links = skill_links(read(D / "SKILL.md"))
        self.assertIn("references/evidence.md", links)
        for name in ("eu-scope", "eu-controls", "eu-transfers", "de"):
            self.assertIn(f"references/law/{name}.md", links)
            self.assertTrue((R / "law" / f"{name}.md").is_file(), f"Missing law/{name}.md")
            text = read(R / "law" / f"{name}.md")
            for term in ("Gebiet", "Anwendungsbedingung", "Gegenbeispiel",
                         "Nachweis", "Alternative", "Test", "Grenzen", "Prüfstand", "https://"):
                self.assertIn(term, text)
        self.assertIn("aktuell nicht verifiziert", read(R / "evidence.md"))

    def test_technology(self):
        links = skill_links(read(D / "SKILL.md"))
        for name, anchor in {"web": "Widerruf", "api": "Mandant", "storage": "Backup",
                             "cloud": "Trace", "ai": "Modellaufruf"}.items():
            with self.subTest(reference=name):
                guide = R / "technology" / f"{name}.md"
                self.assertTrue(guide.is_file(), f"Missing technology/{name}.md")
                self.assertIn(f"references/technology/{name}.md", links)
                text = read(guide)
                for term in (anchor, "Anwendungsbereich", "Nachweis", "Gegenbeispiel",
                             "Alternative", "Test", "Grenzen"):
                    self.assertIn(term, text)

        deletion_test = read(R / "technology/storage.md").partition("**Test und Nachweis.**")[2]
        for term in ("Replikat", "fehlgeschlagen", "nicht geprüft"):
            self.assertIn(term, deletion_test)

    def test_memory(self):
        def unique_object(pairs):
            obj = dict(pairs)
            self.assertEqual(len(obj), len(pairs), "Duplicate JSON key")
            return obj

        example = R / "templates/context.example.json"
        self.assertTrue(example.is_file(), "Missing templates/context.example.json")
        data = json.loads(read(example), object_pairs_hook=unique_object)
        self.assertEqual(data, {
            "schema": 1, "jurisdictions": ["DE", "EU"], "coverage": "partial",
            "requirements": [
                {"id": "R1", "control": "minimize-outbound", "state": "open"},
                {"id": "R2", "control": "verify-erasure", "state": "tested"},
            ],
        })
        self.assertIs(type(data["schema"]), int)  # true and 1.0 also compare equal to 1

        links = skill_links(read(D / "SKILL.md"))
        self.assertIn("references/memory.md", links)
        self.assertIn("references/templates/context.example.json", links)
        self.assertIn(".privacy/context.json", read(R / "memory.md"))

    def test_audit(self):
        audit = S / "privacy-audit"
        entry = audit / "SKILL.md"
        self.assertTrue(entry.is_file(), "Missing privacy-audit/SKILL.md")
        skill = read(entry)
        self.assertTrue(skill.startswith("---\n"))
        frontmatter, separator, _ = skill[4:].partition("\n---\n")
        self.assertTrue(separator, "Missing end of audit frontmatter")
        self.assertIn("name: privacy-audit", frontmatter.splitlines())
        self.assertRegex(frontmatter, r"(?m)^description: +\S")

        links = skill_links(skill)
        self.assertIn("../privacy-by-design/SKILL.md", links)
        for ref in ("scope", "decision", "evidence", "limitations", "memory"):
            rel = f"../privacy-by-design/references/{ref}.md"
            self.assertIn(rel, links)
            self.assertTrue((audit / rel).is_file(), f"Missing {rel}")
        self.assertIn("references/limitations.md", skill_links(read(D / "SKILL.md")))

        report = "references/report.md"
        self.assertIn(report, links)
        self.assertTrue((audit / report).is_file(), f"Missing {report}")
        template = read(audit / report)
        finding = "../../privacy-by-design/references/templates/finding.md"
        self.assertIn(finding, markdown_links(template))
        self.assertTrue(((audit / report).parent / finding).is_file(), f"Missing {finding}")
        for term in ("Umfang", "Umgebung", "Quellen", "Auslassungen", "Nachprüfung"):
            self.assertRegex(template, rf"\b{term}\b")

    def test_feedback(self):
        feedback = S / "privacy-feedback"
        entry = feedback / "SKILL.md"
        self.assertTrue(entry.is_file(), "Missing privacy-feedback/SKILL.md")
        skill = read(entry)
        self.assertTrue(skill.startswith("---\n"))
        frontmatter, separator, _ = skill[4:].partition("\n---\n")
        self.assertTrue(separator, "Missing end of feedback frontmatter")
        self.assertIn("name: privacy-feedback", frontmatter.splitlines())
        self.assertRegex(frontmatter, r"(?m)^description: +\S")

        links = skill_links(skill)
        issue = "references/issue.md"
        for rel in ("../privacy-by-design/references/limitations.md",
                    "../privacy-by-design/references/memory.md", issue):
            self.assertIn(rel, links)
            self.assertTrue((feedback / rel).is_file(), f"Missing {rel}")
        self.assertCountEqual(
            table_labels(read(feedback / issue), "Feld"),
            ["Titel", "Lücke", "Szenario", "Erwartung", "Grenze",
             "Reproduktion", "Abnahmekriterium"],
        )

    def test_integration_project_access(self):
        body = read(D / "SKILL.md").partition("\n---\n")[2]
        guard = next((" ".join(p.split()) for p in body.split("\n\n")
                      if p.strip() and not p.lstrip().startswith("#")), "")
        self.assertRegex(guard, r"(?i)^(?:\w+ )?vor jedem Projektzugriff\b")
        self.assertIn("references/memory.md", markdown_links(guard))
        self.assertRegex(guard, r"(?i)besonders schützenswerte Daten nie(?:mals)? gezielt")
        self.assertIn("Produktionsauszug", guard)
        self.assertRegex(guard, r"(?i)kopier\w*[^.]*speicher\w*[^.]*weiter\w*[^.]*\bnie\b")
        self.assertRegex(guard, r"(?i)blende Zufallsfunde aus")
        self.assertIn("keine Rohdaten", guard)

    def test_integration(self):
        guide = R / "superpowers.md"
        self.assertTrue(guide.is_file(), "Missing references/superpowers.md")
        self.assertIn("[Phasenübergabe](references/superpowers.md)", read(D / "SKILL.md"))
        phases = read(guide)
        for phase in ("brainstorming", "writing-plans", "using-git-worktrees",
                      "subagent-driven-development", "executing-plans", "test-driven-development",
                      "systematic-debugging", "requesting-code-review", "receiving-code-review",
                      "verification-before-completion", "finishing-a-development-branch"):
            self.assertIn(f"`{phase}`", phases)

        names = {"privacy-by-design", "privacy-audit", "privacy-feedback"}
        self.assertEqual({p.parent.name for p in S.glob("*/SKILL.md")}, names)
        readme = read(P / "README.md")
        for name in names:
            self.assertIn(f"[{name}](skills/{name}/SKILL.md)", readme)
            header = read(S / name / "SKILL.md").partition("\n---\n")[0]
            self.assertEqual(re.findall(r"(?m)^name: *(.*)$", header), [name])

        self.assertTrue(all(f.suffix in {".md", ".json"} for f in P.rglob("*") if f.is_file()))
        for source in P.rglob("*.md"):
            for link in markdown_links(read(source)):
                if link.startswith("https://"):
                    continue
                with self.subTest(source=source.name, link=link):
                    self.assertFalse(Path(link).anchor)
                    target = (source.parent / link).resolve()
                    self.assertTrue(target.is_relative_to(P.resolve()))
                    self.assertTrue(target.is_file())
