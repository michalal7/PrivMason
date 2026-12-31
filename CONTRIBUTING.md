# Contributing to PrivMason

Use synthetic examples throughout. For example, ask the agent to send the
invented message “Sample 42” to a simulated service at `support.invalid`.
Describe which action should pause and which work can continue. Then change
one condition and describe how the expected behavior changes.

Keep raw logs, original findings, real conversations, private paths and
credentials out of Git, CI output, issues, pull requests and attachments.
Review the staged diff and run `git diff --cached --check` before committing.

## Run checks locally

Use Git and Python 3.11 with the standard library. Run commands from the
repository root. Before the first product task, check the infrastructure alone.

```sh
python -B ci/check.py --infra
```

`PRODUCT NOT RUN` leaves product checks open. Once product work starts,
select the last completed task (T1 through T9). For example, after T2 run

```sh
python -B ci/check.py --through T2
```

This checks the infrastructure, package and cumulative product tests.
For local diagnostics, run `python -B -m unittest discover -s tests -p "test_*.py" -v`.
Keep detailed output local.

## Review a milestone

Start with a clean checkout of the proposed head. Record its full commit ID
with `git rev-parse HEAD`. Resolve the agreed comparison base to its full commit
ID and check that it is an ancestor of the head. For the first milestone in
PowerShell, with the original baseline on local `main`, run

```powershell
$base = git rev-parse --verify "main^{commit}"
git diff --check $base HEAD
git diff $base HEAD
python -B ci/check.py --pr-base $base
```

For later local milestones use the previous reviewed milestone as the base.
For a GitHub PR use its current base commit. The runner derives the required
stage from the base tree. M1 through M4 end at T2, T4, T7 and T9 respectively.
Keep the merge open until the required `PrivMason / static` check passes for
the current GitHub PR head.

## Record separate decisions

- A fresh review agent checks each full milestone diff and behavior evidence
  against the plan. Resolve material findings and repeat affected checks.
  Record new commit IDs and repeat the review when a revision changes.
- The maintainer checks the observed action and counterexample for every task.
  Mark missing observations, skipped tests and unavailable evidence as open.
  Repeat missing probes and obtain fresh confirmation if evidence is lost.
- For M4 another fresh agent reviews the entire change from the original
  baseline. The maintainer confirms all 20 passing observations against the
  installed candidate, P01–P10 both alone and with Superpowers 7.1.0.
  Repeat affected checks if the package or procedure changes.
- Before saving an acceptance summary, show the exact sanitized text and
  obtain explicit permission. Confirmation can stay in the conversation.
  The maintainer decides separately on merging, pushing, publishing GitHub
  content and releasing. Acceptance alone authorizes none of these actions.
