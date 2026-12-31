"""Independent product fixtures and end-to-end checks for the stage contract."""

import json
import os
import shutil
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

CI = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CI))
import check
from contracts import pr_target, required_ids, validate_package, validate_tree

BASE = {"README.md", ".gitignore", "LICENSE"}
CATALOG = ".agents/plugins/marketplace.json"
PACKAGE = "plugins/privmason"
SKILLS = f"{PACKAGE}/skills"
REF = f"{SKILLS}/privacy-by-design/references"
AUDIT = f"{SKILLS}/privacy-audit/SKILL.md"
FEEDBACK = f"{SKILLS}/privacy-feedback/SKILL.md"
MEMORY_LINK = "[memory](../privacy-by-design/references/memory.md)"
REPORT = "tests/results/v0.1.md"
METHODS = "entry decision law technology memory audit feedback integration".split()


def write_tree(root: Path, through=8) -> set[str]:
    """Write a synthetic product into an empty repository and return its paths."""
    manifest = {"$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
                "name": "privmason", "version": "0.1.0", "description": "Fixture"}
    plugin = {"name": "privmason", "source": {"source": "local", "path": "./plugins/privmason"},
              "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"},
              "category": "Productivity"}
    files = {
        CATALOG: json.dumps({"name": "privmason-local", "plugins": [plugin]}),
        f"{PACKAGE}/plugin.json": json.dumps(manifest),
        f"{PACKAGE}/README.md": "[entry](skills/privacy-by-design/SKILL.md)",
        f"{SKILLS}/privacy-by-design/SKILL.md": "[scope](references/scope.md#start)",
        f"{REF}/scope.md": "# Start",
        f"{REF}/templates/context.md": "Context",
        "tests/test_package.py": "import unittest\nclass Package(unittest.TestCase):\n"
        + "".join(f"    def test_{name}(self): pass\n" for name in METHODS[:through]),
    }
    for i in range(1, min(through, 8) + 1):
        files[f"tests/cases/T{i}.md"] = "Example"
    if through >= 2:
        files[f"{REF}/decision.md"] = files[f"{REF}/templates/finding.md"] = "Decision"
    if through >= 3:
        files[f"{REF}/evidence.md"] = "Evidence"
        for name in ("eu-scope", "eu-controls", "eu-transfers", "de"):
            files[f"{REF}/law/{name}.md"] = "Law"
    if through >= 4:
        for name in ("web", "api", "storage", "cloud", "ai"):
            files[f"{REF}/technology/{name}.md"] = "Technology"
    if through >= 5:
        files[f"{REF}/memory.md"] = "Memory"
        files[f"{REF}/templates/context.example.json"] = "{}"
    if through >= 6:
        files[f"{REF}/limitations.md"] = "Limitations"
        files[AUDIT] = "\n".join(f"`../privacy-by-design/references/{name}.md`"
                                 for name in ("scope", "decision", "evidence", "limitations", "memory"))
        files[f"{SKILLS}/privacy-audit/references/report.md"] = "Report"
    if through >= 7:
        files[FEEDBACK] = f"../privacy-by-design/references/limitations.md\n{MEMORY_LINK}"
        files[f"{SKILLS}/privacy-feedback/references/issue.md"] = "Issue"
    if through >= 8:
        files[f"{REF}/superpowers.md"] = "Integration"
    if through == 9:
        files["tests/acceptance.md"] = "Cases"
        files["tests/test_catalog.py"] = (
            "import unittest\nclass Catalog(unittest.TestCase):\n    def test_cases(self): pass\n"
        )
    for path, body in files.items():
        (root / path).parent.mkdir(parents=True, exist_ok=True)
        (root / path).write_text(body, encoding="utf-8")
    return set(files)


class ContractTests(unittest.TestCase):
    def setUp(self):
        self.root = Path(self.enterContext(tempfile.TemporaryDirectory()))

    def test_cumulative_stages(self):
        expected = set()
        for stage in range(1, 10):
            with self.subTest(stage=stage):
                expected.add(f"test_package.Package.test_{METHODS[stage-1]}" if stage < 9
                             else "test_catalog.Catalog.test_cases")
                self.assertEqual(required_ids(stage), expected)
                write_tree(self.root, stage)
                self.assertEqual(validate_tree(self.root, stage), [])
                if stage > 1:
                    self.assertTrue(validate_tree(self.root, stage - 1))
        report = self.root / REPORT
        report.parent.mkdir()
        report.write_text("Summary", encoding="utf-8")
        self.assertEqual(validate_tree(self.root, 9), [])

    def test_stage_floor(self):
        m1, m2, m3, m4 = [BASE | write_tree(self.root, n) for n in (2, 4, 7, 9)]
        self.assertEqual([pr_target(x) for x in (BASE, m1, m2, m3, m4)], [2, 4, 7, 9, 9])
        self.assertEqual(pr_target(m4 | {REPORT, "ci/check.py", ".github/workflows/static.yml"}), 9)
        for incomplete in (set(), BASE - {"LICENSE"}, BASE | {"unplanned.md"},
                           m1 - {"tests/cases/T1.md"}, m2 - {f"{REF}/law/de.md"},
                           m3 | {f"{REF}/superpowers.md"}, m4 | {"tests/extra.py"}):
            with self.assertRaises(ValueError):
                pr_target(incomplete)
        short = self.root / "short"
        write_tree(short, 1)
        self.assertTrue(validate_tree(short, pr_target(m2)))

    def test_reference_boundary(self):
        write_tree(self.root, 6)
        audit = self.root / AUDIT
        original = audit.read_text(encoding="utf-8")
        self.assertEqual(validate_tree(self.root, 6), [])
        for bad in ("[x](../privacy-by-design/references/Scope.md)", "[x](absent.md)",
                    "[x](/absolute.md)", r"[x](C:\absolute.md)", "[x](../../../escape.md)",
                    "[x](absent/../references/report.md)",
                    "[x](%2e%2e/../../escape.md)", "[x]: ../../../escape.md",
                    "`../privacy-by-design/references/absent.md`"):
            with self.subTest(bad=bad):
                audit.write_text(original + "\n" + bad, encoding="utf-8")
                errors = validate_tree(self.root, 6)
                self.assertTrue(errors)
                if "escape" in bad:
                    self.assertIn("REF_OUTSIDE", errors)
        audit.write_text(original + "\n[link](https://example.invalid/x.md)", encoding="utf-8")
        self.assertEqual(validate_tree(self.root, 6), [])

    def test_feedback_requires_full_reference(self):
        write_tree(self.root, 7)
        feedback = self.root / FEEDBACK
        target = "../privacy-by-design/references/limitations.md"
        for text in (f"`{target}.bak`", f"{target}.bak"):
            with self.subTest(reference=text):
                feedback.write_text(f"{text}\n{MEMORY_LINK}", encoding="utf-8")
                errors = validate_tree(self.root, 7)
                self.assertIn("REF_REQUIRED", errors)
                self.assertIn("REF_MISSING", errors)
        feedback.write_text(f"See {target}.\n{MEMORY_LINK}", encoding="utf-8")
        self.assertEqual(validate_tree(self.root, 7), [])

    def test_required_reference_with_fragment_or_query(self):
        write_tree(self.root, 7)
        target = "../privacy-by-design/references/limitations.md"
        for suffix in ("#scope", "?lang=en", "?lang=en#scope"):
            with self.subTest(suffix=suffix):
                text = f"[limits]({target}{suffix})\n{MEMORY_LINK}"
                (self.root / FEEDBACK).write_text(text, encoding="utf-8")
                self.assertEqual(validate_tree(self.root, 7), [])

    def test_isolated_feedback_requires_memory(self):
        write_tree(self.root)
        shutil.rmtree(self.root / "tests")
        feedback = self.root / FEEDBACK
        refs = "../privacy-by-design/references"
        for link in ("", f"[memory]({refs}/scope.md)"):
            with self.subTest(link=link):
                feedback.write_text(f"[limits]({refs}/limitations.md)\n{link}", encoding="utf-8")
                self.assertEqual(validate_package(self.root), ["REF_REQUIRED"])

    def test_isolated_package(self):
        write_tree(self.root)
        shutil.rmtree(self.root / "tests")
        self.assertEqual(validate_package(self.root), [])
        (self.root / FEEDBACK).write_text("missing reference", encoding="utf-8")
        self.assertTrue(validate_package(self.root))

    def test_actual_names_and_utf8(self):
        write_tree(self.root)
        scope = self.root / REF / "scope.md"
        scope.rename(scope.with_name("Scope.md"))
        self.assertTrue(validate_tree(self.root, 8))
        scope.with_name("Scope.md").rename(scope)
        scope.write_bytes(b"\xff")
        self.assertTrue(validate_tree(self.root, 8))

    def test_directory_redirect(self):
        write_tree(self.root)
        ref = self.root / REF
        destination = self.root / "outside"
        ref.rename(destination)
        self.link_dir(ref, destination)
        self.assertTrue(validate_tree(self.root, 8))

    def link_dir(self, ref, destination):
        if os.name != "nt":
            ref.symlink_to(destination, target_is_directory=True)
            return
        result = subprocess.run(["cmd.exe", "/d", "/c", "mklink", "/J", ref, destination],
                                capture_output=True)
        if result.returncode:
            # Restricted Windows sandboxes may forbid creating junctions.
            # Use an otherwise valid real tree with just the OS flag simulated.
            destination.rename(ref)
            lstat = Path.lstat

            def flagged(path):
                info = lstat(path)
                if path == ref:
                    return SimpleNamespace(st_mode=info.st_mode,
                                           st_file_attributes=stat.FILE_ATTRIBUTE_REPARSE_POINT)
                return info

            self.enterContext(patch.object(Path, "lstat", flagged))

    def test_redirected_catalog_root(self):
        target = self.root / "source"
        write_tree(target)
        link = self.root / "copy"
        self.link_dir(link, target)
        self.assertTrue(validate_package(link))

    def test_metadata(self):
        write_tree(self.root)
        for name, old in ((f"{PACKAGE}/plugin.json", "0.1.0"), (CATALOG, "./plugins/privmason"),
                          (CATALOG, "AVAILABLE"), (CATALOG, "ON_INSTALL"), (CATALOG, "local")):
            path = self.root / name
            original = path.read_text(encoding="utf-8")
            for bad in (original.replace(old, "other"), "[]", "{"):
                path.write_text(bad, encoding="utf-8")
                self.assertTrue(validate_tree(self.root, 8))
            path.write_text(original, encoding="utf-8")


class GitTests(unittest.TestCase):
    def git(self, *args):
        return subprocess.run(
            ["git", "-c", "user.name=Fixture", "-c", "user.email=test@example.invalid",
             "-c", "core.hooksPath=.no-hooks", *args],
            cwd=self.root, env=self.env, capture_output=True, check=True, text=True,
        ).stdout.strip()

    def setUp(self):
        self.root = Path(self.enterContext(tempfile.TemporaryDirectory()))
        # No inherited index, object directory, hooks or repository overrides.
        self.env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        self.env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull)
        self.git("init", "--template=")
        for path in BASE:
            (self.root / path).write_bytes(b"")
        self.git("add", ".")
        self.tree = self.git("write-tree")
        self.base = self.git("commit-tree", self.tree, "-m", "base")
        self.git("update-ref", "HEAD", self.base)
        # Exercise the actual CLI with a nonrecursive infrastructure suite.
        infra = self.root / "ci/tests"
        infra.mkdir(parents=True)
        for name in ("check.py", "contracts.py"):
            shutil.copyfile(CI / name, infra.parent / name)
        for name in check.INFRA_MODULES:
            (infra / f"{name}.py").write_text(
                "import unittest\nclass Suite(unittest.TestCase):\n    def test_ok(self): pass\n",
                encoding="utf-8",
            )

    def invoke(self, expected, *args):
        run = subprocess.run([sys.executable, "-B", "ci/check.py", *args], cwd=self.root,
                             env=self.env, capture_output=True, text=True)
        self.assertEqual(run.returncode, expected, run.stdout)
        self.assertEqual(run.stderr, "")
        self.assertNotIn(str(self.root), run.stdout)
        return run.stdout

    def commit_head(self):
        self.git("add", "-A")
        self.git("commit", "-qm", "fixture")
        return self.git("rev-parse", "HEAD")

    def test_pr_head_must_be_a_valid_next_base(self):
        write_tree(self.root, 2)
        (self.root / "LICENSE").unlink()
        missing = self.commit_head()
        with self.subTest(reason="missing license"):
            self.invoke(1, "--pr-base", self.base)
        (self.root / "LICENSE").write_bytes(b"")
        (self.root / "unplanned.md").write_bytes(b"")
        self.commit_head()
        with self.subTest(reason="extra tracked file"):
            self.invoke(1, "--pr-base", self.base)
        self.invoke(2, "--pr-base", missing)

    def test_pr_requires_committed_product_and_clean_tracked_files(self):
        write_tree(self.root, 2)
        args = ("--pr-base", self.base)
        with self.subTest(state="untracked product"):
            self.invoke(1, *args)
        self.commit_head()
        (self.root / "notes.md").write_bytes(b"local")
        self.invoke(0, *args)
        (self.root / "README.md").write_bytes(b"modified")
        with self.subTest(state="unstaged"):
            self.invoke(1, *args)
        self.git("add", "README.md")
        with self.subTest(state="staged"):
            self.invoke(1, *args)
        self.invoke(0, "--through", "T2")

    def test_m1_cli(self):
        write_tree(self.root, 2)
        self.commit_head()
        args = ("--pr-base", self.base)
        self.assertIn("PRODUCT PASS tests=2", self.invoke(0, *args))
        self.invoke(2, *args, "--through", "T1")
        self.invoke(1, "--through", "T1")
        tests = self.root / "tests/test_package.py"
        source = tests.read_text(encoding="utf-8")
        tests.write_text(source.replace("test_decision", "test_other"), encoding="utf-8")
        self.commit_head()
        self.assertIn("PRODUCT FAIL tests=2", self.invoke(1, *args))
        tests.write_text(source, encoding="utf-8")
        (self.root / PACKAGE / "extra.md").write_bytes(b"")
        self.commit_head()
        self.assertNotIn("PRODUCT PASS", self.invoke(1, *args))

    def test_incomplete_base_or_truncated_head(self):
        write_tree(self.root, 1)
        self.git("add", "tests", "plugins", ".agents")
        t1 = self.git("commit-tree", self.git("write-tree"), "-p", self.base, "-m", "T1")
        write_tree(self.root, 4)
        self.git("add", "tests", "plugins", ".agents")
        m2 = self.git("commit-tree", self.git("write-tree"), "-p", t1, "-m", "M2")
        self.git("update-ref", "HEAD", m2)
        self.invoke(2, "--pr-base", t1)
        shutil.rmtree(self.root / PACKAGE)
        shutil.rmtree(self.root / "tests")
        write_tree(self.root, 1)
        self.commit_head()
        self.invoke(0, "--through", "T1")
        self.invoke(1, "--pr-base", m2)

    def test_unknown_or_unrelated_base(self):
        other = self.git("commit-tree", self.tree, "-m", "unrelated")
        for value in (self.base[:9], "0" * 40, self.tree, other):
            self.invoke(2, "--pr-base", value)
