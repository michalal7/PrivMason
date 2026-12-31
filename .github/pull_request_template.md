## Milestone and issues

State the goal, milestone and local task IDs. Link only confirmed issues in this milestone.

## Base and head

Give the full commit IDs for the comparison base and tested head.

## Changes

Summarize the changes and what stays out of scope.

## Static checks

Record the stage, checks run, counts and outcome. Flag any missing checks.

## Behavior checks

Summarize the observed action and counterexample for each task using synthetic data.

## Known limits

List open findings and missing evidence. Keep logs, private paths and original findings out.

## Review

Record the review decision and any follow-up for this head.

- [ ] The milestone, local issue IDs, base and reviewed head match the actual diff.
- [ ] All required tests for this stage passed. For a GitHub PR, the required `PrivMason / static` check is green for this head.
- [ ] The maintainer checked the observed behavior and counterexample for each task and marked missing observations as open.
- [ ] A fresh review agent checked the diff against the plan. All material findings were fixed and retested.
- [ ] The diff and PR text contain only material intended for sharing. Git, CI output and attachments contain no confidential data.
- [ ] For M4, a separate final review of the full change is complete and the maintainer confirmed all 20 observations for the tested version.
- [ ] The maintainer approved the merge. Pushing, posting to GitHub and releasing each require separate approval.
