# PrivMason · v0.1

PrivMason helps developers trace personal data and device access in software
projects. It focuses on Germany and applicable EU rules, including international
data flows. All three skills work independently of Superpowers.

## Install from a local checkout

Use a Codex CLI with plugin support. From the repository root containing
`.agents/plugins/marketplace.json`, register the local catalog and install
the plugin.

```sh
codex plugin marketplace add .
codex plugin add privmason@privmason-local
```

Open a **new Codex session** in a test project. Check that PrivMason is
enabled and select a skill explicitly with `/skills` or the `$` picker in
the CLI. If a skill is missing, check the plugin status and start a new
session. If a shared reference is unavailable, treat the review as partial
and withhold affected exports and clearance statements.

[Implicit selection](https://learn.chatgpt.com/docs/build-skills) depends
on how the host matches the task to the skill name. Some CLI versions omit
descriptions from the initial context. Select the skill explicitly when
the review matters.

## Try it with synthetic data

Responses default to German. You can request another language.

### [privacy-by-design](skills/privacy-by-design/SKILL.md)

> Plane mit privacy-by-design die Fehlerdiagnose für eine deutsche
> Buchungsseite. Der lokale Testdienst erhält bisher die ganze Anfrage.
> Welche Felder können wir weglassen und wie testen wir das?

Expect a design choice and a test that checks both the error code and
the absence of a synthetic name in the payload.

### [privacy-audit](skills/privacy-audit/SKILL.md)

> Prüfe mit privacy-audit den Diff zur Kontolöschung. Der Suchindex ist
> lokal testbar, das Backup ist nicht zugänglich. Was bleibt offen?

An audit is read-only. If you also request repairs, the development skill
reuses the current findings and verifies the requested fixes.

### [privacy-feedback](skills/privacy-feedback/SKILL.md)

> Entwirf mit privacy-feedback ein Issue zur reproduzierbar fehlenden
> Prüfung von Löschquittungen eines Spezialindex. Bleib beim Entwurf.

The draft stays in the conversation. A duplicate search needs separately
approved generic terms. Posting an issue or comment requires one-time
approval of the exact action, target, visibility, title and full text.
Only the verified public GitHub tracker for `michalal7/PrivMason` qualifies.
If the tracker tool is unavailable or the destination cannot be verified,
keep the draft in chat. Never redirect it to the project under review.

## Optional project rule

You can copy this suggestion into an existing `AGENTS.md`. PrivMason
does not edit project rules, user settings or Superpowers.

> Prüfe vor dem Entwurf und bei geänderten Datenflüssen, ob personenbezogene Daten oder Endgerätezugriffe betroffen sein können. Nutze dann den verfügbaren Skill privacy-by-design. Übernimm offene Bedingungen in die Tests. Bei fehlendem Skill kennzeichne die ausgefallene Prüfung. Setze unabhängige Arbeiten fort.

## Limits

PrivMason provides technical guidance. It cannot enforce runtime controls,
certify compliance or replace legal advice or a formal impact assessment.
Keep sensitive data out of prompts and tools because the host may retain them.

The review context stays in the current task. Saving minimal requirements
in the optional `.privacy/context.json` or including privacy passages in
specs, plans, agent instructions or PR text requires a preview and explicit
approval for that exact change and destination, even in private projects.
This approval grants no permission to process or share data. PrivMason
does not stage, commit or push changes. Historical results need fresh checks.
