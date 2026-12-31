"""Run infrastructure and product checks with separate test accounting."""

import os
import re
import subprocess
import sys
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

import contracts

ROOT = Path(__file__).resolve().parents[1]
INFRA_MODULES = ("test_runner", "test_contracts", "test_workflow", "test_candidate", "test_process")


def test_ids(suite):
    for test in suite:
        if isinstance(test, unittest.TestSuite):
            yield from test_ids(test)
        else:
            yield test.id()


class Result(unittest.TestResult):
    def __init__(self, suite):
        super().__init__()
        # unittest normally removes tests from the suite as they finish.
        self.discovered = list(test_ids(suite))
        self.started = []
        self.passed = []

    def startTest(self, test):
        super().startTest(test)
        self.started.append(test.id())

    def addSuccess(self, test):
        super().addSuccess(test)
        self.passed.append(test.id())


def run_suite(suite):
    result = Result(suite)
    suite.run(result)
    return result


def suite_ok(result: Result, required: set[str]) -> bool:
    ids = set(result.started)
    return (
        result.testsRun > 0
        and len(ids) == result.testsRun == len(result.discovered) == len(result.passed)
        and ids == set(result.discovered) == set(result.passed)
        and required <= ids
        and result.wasSuccessful()
        and not result.skipped
        and not result.expectedFailures
    )


def check_suite(phase, directory, required, modules=()) -> bool:
    count = 0
    search_path = sys.path.copy()
    try:
        # Keep test output and tracebacks out of the public summary.
        with open(os.devnull, "w") as sink, redirect_stdout(sink), redirect_stderr(sink):
            loader = unittest.TestLoader()
            suite = loader.discover(str(directory), "test_*.py", top_level_dir=str(directory))
            result = run_suite(suite)
            count = result.testsRun
            seen = {name.partition(".")[0] for name in result.started}
            ok = not loader.errors and suite_ok(result, required) and set(modules) <= seen
    except (Exception, SystemExit):
        ok = False
    finally:
        sys.path[:] = search_path
    print(phase, "PASS" if ok else "FAIL", f"tests={count}")
    return ok


def valid_mode(argv: list[str]) -> bool:
    if argv == ["--infra"]:
        return True
    if len(argv) != 2:
        return False
    mode, value = argv
    if mode == "--through":
        return re.fullmatch(r"T[1-9]", value) is not None
    if mode == "--pr-base":
        return re.fullmatch(r"[0-9a-fA-F]{40}(?:[0-9a-fA-F]{24})?", value) is not None
    return False


def product_checks(argv):
    mode, value = argv
    try:
        through = contracts.git_target(ROOT, value) if mode == "--pr-base" else int(value[1:])
    except (OSError, ValueError, subprocess.CalledProcessError):
        print("PRODUCT FAIL BASE_INVALID")
        return 2
    if mode == "--pr-base" and not contracts.valid_pr_head(ROOT, through):
        print("PRODUCT FAIL HEAD_INVALID")
        return 1
    errors = contracts.validate_tree(ROOT, through)
    if errors:
        print("PRODUCT FAIL", *errors)
        return 1
    return 0 if check_suite("PRODUCT", ROOT / "tests", contracts.required_ids(through)) else 1


def main(argv: list[str]) -> int:
    if not valid_mode(argv):
        print("CLI FAIL INVALID_MODE")
        return 2
    if not check_suite("INFRA", ROOT / "ci" / "tests", set(), INFRA_MODULES):
        print("PRODUCT NOT RUN")
        return 1
    if argv == ["--infra"]:
        print("PRODUCT NOT RUN")
        return 0
    return product_checks(argv)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
