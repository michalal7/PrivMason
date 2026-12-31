"""CLI checks against local commits with explicit working-tree conversion."""

import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import test_contracts as fixtures

README = f"{fixtures.PACKAGE}/README.md"
CATALOG = fixtures.CATALOG


class CandidateTests(unittest.TestCase):
    def git(self, *args, data=None):
        return subprocess.run(
            ["git", "-c", "user.name=Fixture", "-c", "user.email=test@example.invalid", *args],
            cwd=self.repo, env=self.env, check=True, capture_output=True, input=data,
        ).stdout.decode().strip()

    def commit(self):
        self.git("commit", "-qm", "fixture")
        return self.git("rev-parse", "HEAD")

    def setUp(self):
        self.base = Path(self.enterContext(tempfile.TemporaryDirectory())).resolve()
        self.repo = self.base / "repo"
        self.out = self.base / "candidate"
        self.repo.mkdir()
        self.env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        self.env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull)
        self.git("init", "--template=")
        self.git("config", "core.autocrlf", "true")
        files = fixtures.write_tree(self.repo, through=8)
        self.expected = {name for name in files if not name.startswith("tests/")}
        (self.repo / README).write_bytes(b"fixture\r\n")
        (self.repo / ".gitignore").write_bytes(b"*.log\n")
        self.git("add", ".")
        self.ref = self.commit()
        (self.repo / "ci").mkdir()
        for name in ("contracts.py", "candidate.py"):
            shutil.copyfile(fixtures.CI / name, self.repo / "ci" / name)

    def invoke(self, action, code, *, ref=None, out=None):
        run = subprocess.run(
            [sys.executable, "-B", "ci/candidate.py", action, "--ref", ref or self.ref,
             "--out", out or self.out],
            cwd=self.repo, env=self.env, capture_output=True, text=True,
        )
        self.assertEqual(run.returncode, code, run.stdout or run.stderr)
        self.assertEqual(run.stderr, "")
        self.assertNotIn(str(self.base), run.stdout)
        self.assertEqual("CANDIDATE MATCH" in run.stdout, action == "verify" and code == 0)

    def test_candidate_identity(self):
        (self.repo / fixtures.PACKAGE / "local.log").write_bytes(b"ignored")
        (self.repo / CATALOG).write_bytes(b"modified")
        self.invoke("prepare", 0)
        self.assertFalse((self.out / "tests").exists())
        self.assertEqual({p.relative_to(self.out).as_posix() for p in self.out.rglob("*")
                          if p.is_file()}, self.expected)
        self.assertEqual((self.repo / README).read_bytes(), b"fixture\r\n")
        readme = self.out / README
        self.assertEqual(readme.read_bytes(), b"fixture\n")
        self.invoke("verify", 0)
        readme.write_bytes(b"Fixture\n")
        self.invoke("verify", 1)
        readme.write_bytes(b"fixture\n")
        foreign = self.out / "foreign"
        foreign.write_bytes(b"extra")
        self.invoke("verify", 1)
        foreign.unlink()
        foreign.mkdir()
        self.invoke("verify", 1)

    def test_catalog_and_paths(self):
        self.invoke("prepare", 0)
        catalog = self.out / CATALOG
        original = catalog.read_bytes()
        catalog.write_bytes(original + b" ")
        self.invoke("verify", 1)
        catalog.unlink()
        self.invoke("verify", 1)
        catalog.with_name("Marketplace.json").write_bytes(original)
        self.invoke("verify", 1)

    def test_final_commit(self):
        (self.repo / "tests/acceptance.md").write_bytes(b"cases")
        self.git("add", "tests")
        final = self.commit()
        self.invoke("prepare", 0)
        self.invoke("verify", 0, ref=final)
        (self.repo / README).write_bytes(b"changed")
        self.git("add", README)
        self.invoke("verify", 1, ref=self.commit())

    def test_invalid_target_or_ref(self):
        self.invoke("verify", 2)
        for ref in (self.ref[:10], "0" * 40, self.git("write-tree"), "HEAD"):
            self.invoke("prepare", 2, ref=ref)
        self.assertFalse(self.out.exists())
        self.invoke("prepare", 2, out=self.repo / "copy")
        if os.name == "nt":
            extended = Path("\\\\?\\" + str(self.repo)) / "copy"
            self.invoke("prepare", 2, out=extended)
        self.assertFalse((self.repo / "copy").exists())
        self.out.mkdir()
        marker = self.out / "marker"
        marker.write_bytes(b"keep")
        self.invoke("prepare", 2)
        self.assertEqual(marker.read_bytes(), b"keep")

    def test_unexpected_empty_subtree(self):
        empty = self.git("mktree", data=b"")
        plugins = self.git("ls-tree", "HEAD:plugins")
        expanded = self.git("mktree", data=f"{plugins}\n040000 tree {empty}\textra\n".encode())
        root = self.git("ls-tree", "HEAD").replace(self.git("rev-parse", "HEAD:plugins"), expanded)
        tree = self.git("mktree", data=(root + "\n").encode())
        ref = self.git("commit-tree", tree, "-m", "empty subtree")
        self.invoke("prepare", 1, ref=ref)
        self.assertFalse(self.out.exists())

    def test_invalid_commit_contents(self):
        for path, body in ((CATALOG, b"{}"), (fixtures.AUDIT, b"missing references"),
                           (README, None), (f"{fixtures.PACKAGE}/extra", b"extra")):
            with self.subTest(path=path):
                self.git("read-tree", self.ref)
                if body is None:
                    self.git("update-index", "--force-remove", path)
                else:
                    (self.repo / path).write_bytes(body)
                    self.git("add", path)
                self.invoke("prepare", 1, ref=self.commit())
                self.assertFalse(self.out.exists())
        self.git("read-tree", self.ref)
        blob = self.git("rev-parse", f"{self.ref}:{README}")
        self.git("update-index", "--cacheinfo", f"120000,{blob},{README}")
        self.invoke("prepare", 1, ref=self.commit())
        self.assertFalse(self.out.exists())

    def test_redirects(self):
        import candidate

        real = self.base / "real"
        real.mkdir()
        alias = self.base / "alias"
        fixtures.ContractTests.link_dir(self, alias, real)
        with self.assertRaises(ValueError):
            candidate.check_target(alias / "copy", prepare=True)
        self.invoke("prepare", 0)
        plugins = self.out / "plugins"
        outside = self.base / "outside"
        plugins.rename(outside)
        fixtures.ContractTests.link_dir(self, plugins, outside)
        expected = {name: (self.out / name).read_bytes() for name in self.expected}
        self.assertFalse(candidate.matches(self.out, expected))
