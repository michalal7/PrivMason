# PrivMason

**Build privacy in, one change at a time.**

PrivMason is an open-source plugin for AI coding agents. Its goal is to catch privacy risks while developers can still change the design.

**Project status** · The design and implementation plan for v0.1 are approved. There is no installable release yet.

## What a review should look like

Imagine asking a coding agent to send support chats to an external AI service. Some chats may contain health information, and the team has yet to confirm whether the provider can process it.

With PrivMason, the agent should keep building the interface, exercise the integration with synthetic messages and test deletion. It should pause the transfer of real chats, explain the risk and identify what would allow work to resume. One option is to switch to an approved local service and verify which fields leave the application.

## Planned for v0.1

| Skill | Purpose |
| --- | --- |
| `privacy-by-design` | Map data flows, identify relevant jurisdictions and turn safeguards into testable design decisions. |
| `privacy-audit` | Review existing software, distinguish evidence from assumptions and flag gaps in coverage. |
| `privacy-feedback` | Draft a sanitized issue for a missing capability. Publishing requires separate approval. |

The first version targets local Codex sessions, with optional Superpowers integration. It starts with Germany and applicable EU rules, including cross-border data flows. Where the product is used, where it is hosted and who can access the data are separate questions.

PrivMason will provide technical guidance. Its skills cannot enforce a runtime block, certify compliance or replace legal advice.

## Contributing

Have a case the plugin should handle? Open an issue with a synthetic example, the action you expect the agent to pause and the work it should continue. For a harmless change, explain why the agent should proceed without interrupting you.

Keep customer data, credentials, private source code and raw logs out of public issues and pull requests. Review the staged diff before committing. Ignore rules alone cannot keep confidential information out of Git.

## License

[MIT](LICENSE)
