"""Pin the complete read-only PR job, including YAML indentation."""

import unittest
from pathlib import Path

WORKFLOW = Path(__file__).resolve().parents[2] / ".github/workflows/static.yml"

# Review every change against this explicit contract, including shell commands.
EXPECTED = r"""name: PrivMason

on:
  pull_request:
    branches: [main]

permissions:
  contents: read

jobs:
  static:
    name: PrivMason / static
    runs-on: ubuntu-24.04
    timeout-minutes: 10
    steps:
      - name: Check the current PR head
        shell: bash
        env:
          BASE_SHA: ${{ github.event.pull_request.base.sha }}
          HEAD_SHA: ${{ github.event.pull_request.head.sha }}
          PR_NUMBER: ${{ github.event.pull_request.number }}
          GIT_TERMINAL_PROMPT: "0"
        run: |
          set -euo pipefail
          [[ "$BASE_SHA" =~ ^[0-9a-f]{40}$ ]]
          [[ "$HEAD_SHA" =~ ^[0-9a-f]{40}$ ]]
          [[ "$PR_NUMBER" =~ ^[1-9][0-9]*$ ]]

          git init --quiet
          git -c credential.helper= fetch --quiet --no-tags --no-recurse-submodules \
            https://github.com/michalal7/PrivMason.git \
            refs/heads/main:refs/ci/base "refs/pull/$PR_NUMBER/head:refs/ci/head"
          if [[ "$(git rev-parse refs/ci/base)" != "$BASE_SHA" ||
                "$(git rev-parse refs/ci/head)" != "$HEAD_SHA" ]]; then
            echo "PR refs changed. Check the current revision." >&2
            exit 1
          fi
          git checkout --quiet --detach "$HEAD_SHA"
          git merge-base --is-ancestor "$BASE_SHA" "$HEAD_SHA"

          if ! python_bin=$(command -v python3.11); then
            patch=-1
            for exe in "$RUNNER_TOOL_CACHE"/Python/3.11.*/x64/bin/python3.11; do
              if [[ -x "$exe" && "$exe" =~ /3\.11\.([0-9]+)/x64/bin/python3\.11$ ]] &&
                  (( 10#${BASH_REMATCH[1]} > patch )); then
                patch=$(( 10#${BASH_REMATCH[1]} ))
                python_bin=$exe
              fi
            done
            [[ -n "$python_bin" ]]
          fi
          "$python_bin" -I -c 'import sys; sys.exit(sys.version_info[:2] != (3, 11))'
          git diff --check "$BASE_SHA" "$HEAD_SHA" > /dev/null || {
            status=$?
            echo "Git diff check failed. Run git diff --check locally." >&2
            exit "$status"
          }
          exec "$python_bin" -B ci/check.py --pr-base "$BASE_SHA"
"""


def workflow_ok(text: str) -> bool:
    return text.replace("\r\n", "\n").split("\n") == EXPECTED.split("\n")


class WorkflowTests(unittest.TestCase):
    def test_workflow_policy(self):
        original = WORKFLOW.read_text(encoding="utf-8")
        self.assertTrue(workflow_ok(original))
        for before, after in (
            ("contents: read", "contents: write"),
            ("pull_request:", "pull_request_target:"),
            ("branches: [main]", "branches: [main]\n    paths: ['ci/**']"),
            ("jobs:", "jobs:\n  extra:\n    runs-on: ubuntu-latest\n    steps:\n      - run: true"),
            ("--pr-base", "--infra"),
            ("    name:", "  name:"),
            ("jobs:\n", "jobs:\v"),
        ):
            with self.subTest(change=after):
                self.assertFalse(workflow_ok(original.replace(before, after)))
