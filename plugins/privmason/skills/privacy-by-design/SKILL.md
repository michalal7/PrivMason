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
   Lies die [Belegregeln](references/evidence.md) und prüfe den
   [Anwendungsbereich](references/law/eu-scope.md). Kläre den Zielmarkt
   getrennt von Hosting und Zugriff. Lies je nach Fluss die Regeln für
   [Deutschland](references/law/de.md), zu
   [Schutzmaßnahmen](references/law/eu-controls.md) und bei möglichen
   internationalen Wegen zu [Drittlandübermittlungen](references/law/eu-transfers.md).
   Weise Lücken der Länderabdeckung und ungeprüfte Aktualität aus.
3. **Schritt bewerten.** Lies die [Entscheidungsregeln](references/decision.md)
   vor der Handlung. Frage nur nach, wenn die Antwort die Entscheidung
   verändert. Nutze bei relevanten Befunden die [Befundvorlage](references/templates/finding.md).
   Zeige knapp Kennungen, Risiko, Bewertungssicherheit und Beleg. Begründe
   den Entwurf und nenne die nächste sichere Arbeit samt passendem Test.
4. **Gezielt fortfahren.** Stelle bei erheblicher Gefahr nur den betroffenen
   Schritt und zwingende Abhängigkeiten zurück. Erledige unabhängige sichere
   Aufträge sofort. „Mach trotzdem weiter“ ändert den Befund nicht. Prüfe
   vor Wiederaufnahme den konkreten Fluss anhand neuer Belege erneut.
5. **Nachprüfen.** Prüfe die tatsächlich geänderten Flüsse. Ordne Ergebnis
   und verbleibende Grenzen dem jeweiligen Befund zu. Unterscheide erledigte,
   zurückgestellte und ungeprüfte Teile.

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
