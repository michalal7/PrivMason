# Prüfkontext im laufenden Auftrag

Nutze diese Felder nur im Gespräch und bei der internen Übergabe. Lege
keine Datei an. Zeige den Kontext kompakt, auch wenn Angaben fehlen.
Fasse Tatsachen nur bei gleicher Herkunft, gleichem Stand und gleichem
Status zusammen.

| Pflichtangabe | Inhalt |
| --- | --- |
| Auftrag und Umgebung | Änderung, Zweck, Entwicklung, Test oder Produktion |
| Betreiber und Beteiligte | Organisationen, Niederlassungen, Länder und Rollen je Zweck |
| Personen und Zielmarkt | Nutzergruppen, Betroffene, Zielmärkte und mögliche Beobachtung |
| Betrieb | Orte der Verarbeitung, Speicherung und Kopien |
| Empfänger und Fernzugriff | Organisation, Land, erlaubter, technisch möglicher und belegter Zugriff |
| F1 … Fn | Quelle → Datenkategorien und nötige Felder → Zweck → Schnittstelle und Empfänger → Speicher- und Zugriffsorte, Bezug zu anderen Flüssen |
| Jede Tatsache | Aussage · Herkunft · Stand · genau ein Status gemäß [Prüfbereich](../scope.md) |
| Abdeckung und offene Punkte | Geprüfte Quellen, Grenzen, offene Bedingungen und entscheidende nächste Frage |

## Beispiel mit künstlichen Angaben

Ein Buchungsportal plant eine lokale Fehleranzeige. Für die Entscheidung
über die angezeigten Felder genügt zunächst der Testaufbau.

| Aussage | Herkunft | Stand | Status |
| --- | --- | --- | --- |
| Die Betreiberin in Deutschland plant die Anzeige für ihr Supportteam. | Bestätigung der Betreiberin | 4. Mai | bestätigt |
| F1 führt Fehlercodes und Namen von Buchenden aus der Test-API zur Fehlersuche über die Konsole an den lokalen Testplatz in Berlin. | Testlauf mit künstlichen Buchungen | Build 12 | beobachtet |
| F2 könnte die Konsolenausgabe aus F1 zur Diagnose an einen externen Dienst senden. | Entwurfsannahme | Entwurf 2 | angenommen |
| Zielmarkt, Empfänger von F2, Speicherorte und Fernzugriffsrechte sind offen. | Keine Angaben im Entwurf | Entwurf 2 | unbekannt |

Die Prüfung deckt nur den Testaufbau ab. Für F1 genügt zunächst der
Fehlercode. Prüfe mit einem künstlichen Namen, dass er in der Ausgabe
fehlt. Vor der Entscheidung über F2 kläre, ob überhaupt ein Export
vorgesehen ist.
