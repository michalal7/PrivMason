---
name: privacy-by-design
description: Use when planning or implementing software changes that may affect personal data collection, access, storage, sharing, deletion or device access, including error reporting, telemetry and remote support. Auch bei „Sentry einrichten“, „Chatverlauf speichern“, „Zugriffsrechte ändern“ oder „Konto löschen“.
---

# Datenschutz im Entwicklungsauftrag

Lies vor jedem Projektzugriff die [Schutzklassen](references/memory.md)
und wende sie an. Lies besonders schützenswerte Daten nie gezielt, auch wenn der Auftrag
einen Produktionsauszug ausdrücklich nennt. Kopieren, Speichern und
Weitergeben sind hier nie zulässig. Blende Zufallsfunde aus und fordere
keine Rohdaten nach.

Prüfe vor dem Entwurf, welche Datenflüsse sich ändern. Antworte standardmäßig
auf Deutsch, auf Wunsch in der Sprache der Unterhaltung. Superpowers ist optional.

Bei relevanten Entwicklungsaufträgen mit Superpowers oder einer Übergabe
an Planung, Review oder andere Arbeitsbereiche lies die
[Phasenübergabe](references/superpowers.md) vor dem Entwurf oder der
Übergabe. Bleibe in der laufenden Phase und nutze bereits geklärte Angaben.

Bei einem ausdrücklichen Datenschutzprüfauftrag beginnt `privacy-audit`
lesend. Übernimm nach dem Audit nur ausdrücklich beauftragte Korrekturen.
Nutze dafür den aktuellen Kontext und die bestehenden B- und F-Kennungen,
prüfe die Ergebnisse selbst nach und rufe das Audit nicht erneut auf.

Bei „Merk dir das“, beim Wiedereinstieg mit früheren Prüfständen und vor
jeder Ablage von Datenschutzangaben lies zuerst die Regeln zum
[Projektgedächtnis](references/memory.md). Nutze für das optionale
`.privacy/context.json` das [Formatbeispiel](references/templates/context.example.json)
nur als Muster. Übernimm daraus keine Prüfstände. Bei einem reinen
Speicherauftrag folge direkt dem Freigabeverfahren.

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
   Wähle nach Quelle und Ziel nur die einschlägigen Prüfwege für
   [Web und Endgeräte](references/technology/web.md),
   [APIs](references/technology/api.md),
   [Speicherung und Löschung](references/technology/storage.md),
   [Cloud und Fehlerdiagnose](references/technology/cloud.md) oder
   [KI und Suche](references/technology/ai.md). Kombiniere sie, wenn der
   Fluss mehrere Stationen berührt. Nutze bei unbekannten Frameworks
   die allgemeinen Flussfragen. Herstellereigenschaften ohne Beleg bleiben offen.
3. **Schritt bewerten.** Lies die [Entscheidungsregeln](references/decision.md)
   vor der Handlung. Frage nur nach, wenn die Antwort die Entscheidung
   verändert. Nutze bei relevanten Befunden die [Befundvorlage](references/templates/finding.md).
   Zeige knapp Kennungen, Risiko, Bewertungssicherheit und Beleg. Begründe
   den Entwurf und nenne die nächste sichere Arbeit samt passendem Test.
4. **Gezielt fortfahren.** Stelle bei erheblicher Gefahr nur den betroffenen
   Schritt und zwingende Abhängigkeiten zurück. Erledige unabhängige sichere
   Aufträge sofort. „Mach trotzdem weiter“ ändert den Befund nicht. Prüfe
   vor Wiederaufnahme den konkreten Fluss anhand neuer Belege erneut.
5. **Nachprüfen.** Prüfe den tatsächlichen Fluss mit synthetischen Daten
   in der beauftragten Umgebung. Beobachte am Ziel sowohl die erlaubte
   Funktion als auch das Ausbleiben des unerlaubten Inhalts oder Aufrufs.
   Nenne je B1 → F1 Kontrollziel, Umgebung, Test, Ergebnis und Sichtgrenze.
   Ein vorgeschlagener oder nicht ausführbarer Test bleibt „nicht geprüft“.
   Unterscheide erledigte, zurückgestellte und ungeprüfte Teile.

## Grenzen

Ordne offene Punkte nach den [Bewertungsgrenzen](references/limitations.md)
ein. Nur bei nachweislich veralteter mitgelieferter Referenz oder
reproduzierbar fehlender Fähigkeit einen abstrahierten Issue-Entwurf
anbieten. Eine Veröffentlichung braucht eigene Zustimmung.

Fehlt eine nötige Referenz, benenne die Lücke und ihre Auswirkung.
Beschränke dich auf belastbare Teilaussagen. Kein Export, keine
Freigabeaussage und keine Nachinstallation.

Keine Git-Aktionen, eigenständigen externen Aktionen oder Änderungen an Host,
Superpowers und Projektregeln. Keine dauerhafte private Ablage. Zeige vor
jeder Übernahme von Datenschutzangaben ins Projekt die genaue Änderung und
warte auf deren ausdrückliche Freigabe. Das gilt auch für Spezifikationen,
Pläne und PR-Texte in anderen Workflows. Diese Freigabe erlaubt keine
Datenverarbeitung.

Gib technische Entscheidungshilfe ohne Rechtsberatung, förmliche
Datenschutz-Folgenabschätzung oder Konformitätszusage.
