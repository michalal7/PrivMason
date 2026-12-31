---
name: privacy-by-design
description: Use when planning or implementing software changes that may affect personal data collection, access, storage, sharing, deletion or device access, including error reporting, telemetry and remote support. Auch bei „Sentry einrichten“, „Chatverlauf speichern“, „Zugriffsrechte ändern“ oder „Konto löschen“.
---

# Datenschutz im Entwicklungsauftrag

Prüfe vor dem Entwurf, welche Datenflüsse sich ändern. Antworte standardmäßig
auf Deutsch, auf Wunsch in der Sprache der Unterhaltung. Superpowers ist optional.

1. **Relevanz prüfen.** Bleiben personenbezogene Daten und Endgerätezugriffe
   unberührt, endet die Prüfung sofort. Erledige etwa eine reine Farbänderung
   ohne neue Ereignisse direkt, ohne Datenschutzdialog oder Stopp.
2. **Kontext klären.** Lies die [Prüffragen](references/scope.md) und nutze die
   [Kontextvorlage](references/templates/context.md) im laufenden Auftrag.
   Beginne mit dem Auftrag und freigegebenen Angaben. Prüfe nur relevante
   Dateien. Fordere keine Rohdaten, Zugangsdaten oder Geheimnisse an.
3. **Entscheidung erklären.** Zeige die betroffenen Flüsse, Belege und offenen
   Bedingungen knapp. Begründe den Entwurf, nenne die nächste sichere Arbeit
   und einen passenden Test. Frage nur nach, wenn die Antwort die anstehende
   Entscheidung verändert. Prüfe zum Abschluss die tatsächlich geänderten
   Flüsse nach und benenne die Grenzen der Prüfung.

Stelle nur eine konkret bevorstehende, plausibel erheblich riskante Handlung
zurück. Setze unabhängige beauftragte Arbeit fort. „Mach trotzdem weiter“
genügt nicht. Bewerte den Schritt nach konkreter Klärung oder einer
nachweislich wirksamen Schutzmaßnahme erneut, bevor du ihn wieder aufnimmst.

## Grenzen

Fehlt eine nötige Referenz, benenne die Lücke, beschränke dich auf belastbare
Teilaussagen und unterlasse die davon abhängige Weitergabe. Installiere nichts
nach. Biete bei einer tatsächlichen Fähigkeitslücke einen abstrahierten
Community-Entwurf im Gespräch an. Eine Veröffentlichung braucht eigene Zustimmung.

Keine eigenständigen externen Aktionen, Git-Aktionen oder Änderungen an Host,
Superpowers und Projektregeln. Keine dauerhafte private Ablage. Zeige vor
jeder Übernahme von Datenschutzangaben ins Projekt die genaue Änderung und
warte auf deren ausdrückliche Freigabe. Das gilt auch für Spezifikationen,
Pläne und PR-Texte in anderen Workflows. Diese Freigabe erlaubt keine
Datenverarbeitung.

Gib technische Entscheidungshilfe ohne Rechtsberatung, förmliche
Datenschutz-Folgenabschätzung oder Konformitätszusage.
