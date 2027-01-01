# PrivMason

**Build privacy in, one change at a time.**

PrivMason is an open-source plugin for local Codex sessions. It helps developers identify privacy risks in a proposed change, decide which work can continue and test the safeguards they choose.

## Try it locally

You'll need Git and a Codex CLI with plugin support. If you already have a checkout, open its root directory and skip the clone step.

```sh
git clone https://github.com/michalal7/PrivMason.git
cd PrivMason
```

Register the local catalog, install PrivMason and check its status. Keep the checkout in place so Codex can find the catalog.

```sh
codex plugin marketplace add .
codex plugin add privmason@privmason-local
codex plugin list --marketplace privmason-local
```

Look for `privmason@privmason-local` with the status `installed, enabled`. Open a new Codex session in a test project and select `privacy-by-design` explicitly using the `$` picker. Try this example with synthetic data.

> We're adding a chatbot to a German support portal. An external AI service would receive entire chats, which may contain health information. We haven't confirmed how the provider handles that data. What can we build today, and what needs to happen before we send real messages?

The agent should recommend continuing with the interface, synthetic messages and deletion tests. It should explain why sending real conversations must wait and what evidence or safeguards would allow the transfer.

## Choose a skill

| Skill | When to use it |
| --- | --- |
| `privacy-by-design` | Plan or implement a change involving personal data or device access. Map data flows and turn safeguards into tests. |
| `privacy-audit` | Review a specification, diff or component in read-only mode. Separate evidence from assumptions and unverified areas. |
| `privacy-feedback` | Draft a sanitized issue for a missing PrivMason capability. Publishing requires separate approval. |

PrivMason focuses on Germany and applicable EU rules, including cross-border data flows. Where the product is used, where data is hosted and who can access it are separate questions. Responses default to German. You can request another language.

All three skills work without Superpowers. If you use it, PrivMason can carry approved requirements into planning and review. See the [usage guide](plugins/privmason/README.md) for examples, optional project rules and limits.

PrivMason provides technical guidance. It cannot enforce runtime controls, certify compliance or replace legal advice.

## Contributing

Have a case the plugin should handle? Describe it with a synthetic example, the action you expect the agent to pause and the work it should continue. For a harmless change, explain why the agent should proceed without interrupting you.

Keep customer data, credentials, private source code and raw logs out of prompts, public issues and pull requests. Review the staged diff before committing. See [Contributing](CONTRIBUTING.md) for local checks and review steps.

## License

[MIT](LICENSE)
