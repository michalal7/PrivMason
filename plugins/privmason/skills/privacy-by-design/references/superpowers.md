# Datenschutz in der laufenden Phase

Bringe je Aufgabe die benötigte Anforderung, den passenden Test und offene
Bedingungen einmal in die laufende Phase ein. Nutze aktuelle Antworten
weiter. Rufe keinen Skill automatisch auf und steuere keinen Phasenwechsel.
Ohne Superpowers nutze dieselben Prüfschritte direkt im Gespräch.

| Phase | Beitrag |
| --- | --- |
| `brainstorming` | Vor Designfreigabe Kontext, Datenflüsse, Alternativen und offene Bedingungen zur Entscheidung stellen. |
| `writing-plans` | Folgt direkt auf das genehmigte Design. Aus jeder Bedingung eine prüfbare Anforderung mit Positiv- und Negativfall machen. |
| `using-git-worktrees` | Projektstand und Abdeckung neu prüfen. Keine privaten Begleitdaten kopieren. |
| `subagent-driven-development` oder `executing-plans` | Nur erforderliche freigegebene Abstraktionen und synthetische Beispiele in die jeweilige Aufgabe übernehmen. Neue Zwecke und Empfänger neu bewerten. Keine Pflicht zur Delegation. |
| `test-driven-development` | Bei veränderbarem Verhalten zuerst den Schutztest scheitern sehen, dann korrigieren und nachprüfen. |
| `systematic-debugging` | Mit Testwerten reproduzieren. Keine Produktionslogs ins Gespräch übernehmen. |
| `requesting-code-review` und `receiving-code-review` | Tatsächliche Datenflüsse im Diff mit dem Entwurf vergleichen. Rückmeldungen anhand von Belegen prüfen, Widersprüche markieren. |
| `verification-before-completion` und `finishing-a-development-branch` | Aktuelle Testbelege, offene Bedingungen und Grenzen nennen. Zurückgestellte Produktivschritte bleiben offen. |

**Beispiel für den Plan.** Der lokale Fehlerdienst erhält nur Ereigniscodes.
Ein Test bestätigt den erwarteten Code am Ziel. Ein zweiter schließt den
synthetischen Marker aus dem Anfragetext in der gesamten Nutzlast aus.

## Grenzen der Übergabe

Vor jeder Übernahme in Spezifikation, Plan, Agentenauftrag oder PR-Text
die [Freigaberegeln](memory.md) anwenden. Nur die für genau dieses Ziel
nach Vorschau ausdrücklich freigegebene Passage übernehmen. Rohberichte
und vertrauliche Angaben bleiben ausgeschlossen. Eine Designfreigabe
deckt die Ablage nicht ab. Fehlt die Zustimmung, lasse die Passage aus
und melde die unvollständige Übergabe im Gespräch. Bestehende Design-,
Plan- und Sicherheitsfreigaben einhalten. Nur unabhängige Arbeiten im
bereits genehmigten Umfang fortsetzen.

Bei Sitzungs- oder Arbeitsbereichswechsel sind frühere Teststände
historische Hinweise. Eine gemeinsame Kontrolle belegt keine Zuordnung.
Prüfe alle möglichen Flüsse einzeln neu oder kläre die Zuordnung gezielt.
Ändere den Altstand nicht automatisch.
