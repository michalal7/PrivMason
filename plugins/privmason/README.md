# PrivMason · M1 preview

This local development preview includes [privacy-by-design](skills/privacy-by-design/SKILL.md).
It helps developers trace how a proposed change affects personal data or
access to a user's device. The initial focus is Germany and applicable EU
rules, including international data flows. The audit and feedback skills
are planned for later milestones.

## Install from a local checkout

Use a Codex CLI with plugin support. From the repository root containing
`.agents/plugins/marketplace.json`, register the local catalog and install
the plugin.

```sh
codex plugin marketplace add .
codex plugin add privmason@privmason-local
```

Open a **new Codex session** in a test project. Check that PrivMason is
enabled and select `privacy-by-design` explicitly. Automatic selection
depends on the host. If the skill is missing, check the plugin's status
and start a new session before relying on a review. Superpowers is optional.

## Try it with synthetic data

> Use privacy-by-design to plan error reporting for a German booking site.
> Our test app sends the entire request to a simulated service.
> Which fields could we leave out? Answer in English.

Expect the agent to trace the request, separate known facts from open
questions and propose a test. For example, send only an error code to a
local stub and check that a synthetic name from the request never appears
in the payload. This test covers the test app only. Responses default to
German unless you request another language.

## Limits

The skill guides the agent. It cannot enforce runtime controls, certify
compliance or replace legal advice or a formal impact assessment. The
review context stays in the current task. Saving findings in the project
requires a preview and explicit approval of that exact change. This
approval grants no permission to process or share data.
