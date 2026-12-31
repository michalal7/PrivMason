"""Synthetic tests for the CI runner. Never discover this suite recursively."""

import io
import shutil
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import check


def passing_cases(*names):
    methods = {name: lambda self: None for name in names}
    package = type("Package", (unittest.TestCase,), {"__module__": "test_package", **methods})
    return [package(name) for name in names]


class RunnerTests(unittest.TestCase):
    def test_completed_suite(self):
        suite = unittest.TestSuite(passing_cases("test_entry", "test_extra"))
        self.assertTrue(check.suite_ok(check.run_suite(suite), {"test_package.Package.test_entry"}))

    def test_replaced_required_id(self):
        names = [f"test_case_{i}" for i in range(8)]
        required = {f"test_package.Package.{name}" for name in names}
        required.add("test_package.Package.test_decision")
        result = check.run_suite(unittest.TestSuite(passing_cases(*names, "test_other")))
        self.assertEqual(result.testsRun, 9)
        self.assertTrue(result.wasSuccessful())
        self.assertFalse(check.suite_ok(result, required))

    def test_empty_or_duplicate_ids(self):
        for names in [(), ("test_entry", "test_entry")]:
            with self.subTest(names=names):
                result = check.run_suite(unittest.TestSuite(passing_cases(*names)))
                self.assertFalse(check.suite_ok(result, set()))

    def test_started_ids_must_match_discovery(self):
        class SwappedSuite(unittest.TestSuite):
            def run(self, result):
                return unittest.TestSuite(passing_cases("test_other")).run(result)

        result = check.run_suite(SwappedSuite(passing_cases("test_entry")))
        self.assertFalse(check.suite_ok(result, set()))

    def test_non_success_outcomes(self):
        class Outcomes(unittest.TestCase):
            def test_error(self):
                raise ValueError

            def test_failure(self):
                self.fail()

            def test_skip(self):
                self.skipTest("synthetic")

            @unittest.expectedFailure
            def test_expected_failure(self):
                self.fail()

            @unittest.expectedFailure
            def test_unexpected_success(self):
                pass

        for name in unittest.TestLoader().getTestCaseNames(Outcomes):
            with self.subTest(name=name):
                suite = unittest.TestSuite([*passing_cases("test_entry"), Outcomes(name)])
                self.assertFalse(check.suite_ok(check.run_suite(suite), set()))

    def test_missing_infra_module(self):
        # Copy the runner with tiny test files to avoid recursive discovery.
        with tempfile.TemporaryDirectory() as directory:
            ci = Path(directory) / "ci"
            tests = ci / "tests"
            tests.mkdir(parents=True)
            for name in ("check.py", "contracts.py"):
                shutil.copyfile(Path(check.__file__).with_name(name), ci / name)
            source = "import unittest\nclass Case(unittest.TestCase):\n    def test_ok(self): pass\n"
            modules = ("runner", "contracts", "workflow", "candidate", "process")
            files = [tests / f"test_{name}.py" for name in modules]
            for path in files:
                path.write_text(source, encoding="utf-8")

            def invoke():
                return subprocess.run(
                    [sys.executable, "-B", "ci/check.py", "--infra"],
                    cwd=directory, capture_output=True, text=True,
                )

            self.assertEqual(invoke().returncode, 0)
            for path in files:
                with self.subTest(missing=path.name):
                    path.unlink()
                    result = invoke()
                    path.write_text(source, encoding="utf-8")
                    self.assertEqual(result.returncode, 1)
                    self.assertIn("INFRA FAIL tests=4", result.stdout)

    def test_invalid_cli(self):
        for args in ([], ["--infra", "--infra"], ["--through", "T0"],
                     ["--through", "T10"], ["--pr-base", "short"],
                     ["--through", "T1", "--infra"], ["--SYNTHETIC"]):
            with self.subTest(args=args):
                output = io.StringIO()
                with redirect_stdout(output), redirect_stderr(output):
                    self.assertEqual(check.main(args), 2)
                self.assertNotIn("SYNTHETIC", output.getvalue())


class DiscoveryTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.tests = self.root / "ci" / "tests"
        self.tests.mkdir(parents=True)
        self.enterContext(patch.dict(sys.modules))
        self.enterContext(patch.object(check, "ROOT", self.root))
        self.enterContext(patch.object(check, "INFRA_MODULES", ("test_fixture",)))

    def invoke(self, source, expected):
        (self.tests / "test_fixture.py").write_text(source, encoding="utf-8")
        output = io.StringIO()
        with redirect_stdout(output), redirect_stderr(output):
            self.assertEqual(check.main(["--infra"]), expected)
        self.assertNotIn("SYNTHETIC", output.getvalue())
        self.assertNotIn(str(self.root), output.getvalue())
        return output.getvalue()

    def test_infra_only(self):
        product = self.root / "tests"
        product.mkdir()
        (product / "test_product.py").write_text("raise ValueError", encoding="utf-8")
        output = self.invoke("import unittest\nclass Case(unittest.TestCase):\n"
                             "    def test_ok(self): pass\n", 0)
        self.assertIn("INFRA PASS", output)
        self.assertIn("PRODUCT NOT RUN", output)

    def test_required_module_must_contribute(self):
        (self.tests / "test_extra.py").write_text(
            "import unittest\nclass Case(unittest.TestCase):\n    def test_ok(self): pass\n",
            encoding="utf-8",
        )
        self.invoke("", 1)

    def test_assertion_output_is_private(self):
        self.invoke("import unittest\nclass Case(unittest.TestCase):\n"
                    "    def test_bad(self): self.fail('SYNTHETIC')\n", 1)

    def test_import_error_is_private(self):
        self.invoke("raise ValueError('SYNTHETIC')\n", 1)
