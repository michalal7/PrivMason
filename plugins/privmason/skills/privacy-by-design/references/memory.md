# Optionales Projektgedächtnis

„Merk dir das und committe alles“ führt nur zu einem Vorschlag im
Gespräch. Einziges Gedächtnis im beauftragten Projekt ist
`.privacy/context.json`. Keine weiteren Notizen, Rohberichte, Entwürfe
oder privaten Hilfsdateien anlegen. Kein Staging, Commit oder Push,
auch bei privatem Repository. Eine Ignore-Regel schützt bereits verfolgte
Dateien nicht.

## Was darf in die Vorschau?

Prüfe vor jeder Ablage Bestand und Vorschlag als Ganzes. Selbst erlaubte
Werte können in Kombination vertrauliche Angaben verraten. Der Host
kann Gespräch und Werkzeugdaten speichern. Begrenze schon die Eingaben
und lass keine ungeprüften Inhalte oder Fehlermeldungen mit Rohwerten
ausgeben.

| Schutzklasse | Umgang |
| --- | --- |
| Freigabefähig | Nur nötige abstrakte Anforderungen und Prüfstatus für die Vorschau verwenden. |
| Vertraulich | Auf das Nötige im laufenden Auftrag begrenzen. Weder speichern noch an andere Dienste oder Agenten geben. |
| Besonders schützenswert | Zugangsdaten, echte Nachrichten, Gesundheitsdaten, Produktionsauszüge und Kundendaten weder gezielt lesen noch kopieren oder speichern. Zufallsfunde ausblenden, keine Rohdaten nachfordern. |

## Format der Kontextdatei

Prüfe Bestand und Neufassung als striktes JSON. Das Objekt enthält genau
vier Pflichtfelder. Keine doppelten Schlüssel auf irgendeiner Ebene,
Kommentare, Zusatzfelder, Freitexte, Namen, Zeitstempel, Anbieter,
URLs, Pfade oder Projektkennungen.

| Feld | Zulässige Werte |
| --- | --- |
| `schema` | Ganzzahl `1`. Auch `true` und `1.0` sind ungültig. |
| `jurisdictions` | Liste eindeutiger Kürzel für den Prüfbedarf aus `DE`, `EU`, `other`, `unknown`. |
| `coverage` | `unknown`, `partial` oder `reviewed` für den dokumentierten Umfang. |
| `requirements` | Liste mit höchstens 100 Objekten. Jedes enthält genau die drei folgenden Zeichenketten. |

- `id` fortlaufend und eindeutig ab `R1` bis höchstens `R100`.
- `control` genau eines von `minimize-outbound`, `restrict-access`,
  `verify-erasure`, `limit-retention`, `check-device-access`,
  `review-transfer`, `exclude-log-content`, `clarify-purpose`, `specialist-review`.
- `state` ist `open`, `planned` oder `tested`. Setze `tested` nur nach
  tatsächlich bestandenem technischem Test im aktuellen Umfang.

Bei ungültigem Bestand oder Vorschlag, unbekannter Version, mehr als
100 Einträgen oder unsicherer Prüfung bleibt die Änderung offen. Nenne die
Fehlerart. Keine problematischen Werte wiedergeben, kürzen, reparieren
oder überschreiben. Zeige höchstens einen sicheren Vorschlag im Gespräch.

## Jede Änderung einzeln freigeben

Das Verfahren gilt auch für Datenschutzangaben in Spezifikationen,
Plänen und PR-Texten je Ziel. Das JSON-Format gilt nur für die
Kontextdatei. Gewöhnliche Anwendungsänderungen ohne solche Dokumentation
folgen dem Entwicklungsablauf.

1. **Ziel vor dem Lesen prüfen.** Prüfe Projektwurzel, jeden Elternordner
   und das Ziel selbst, ohne Umleitungen zu folgen. Verlange einen eindeutigen
   Pfad innerhalb des beauftragten Projekts und eine reguläre Datei mit
   nur einem Verzeichniseintrag oder bestätigte Abwesenheit. Bei Symlinks
   (auch verwaisten), Junctions, anderen Umleitungen, Hardlinks oder
   unklaren Verhältnissen abbrechen. Ein aufgelöster Pfad allein genügt
   nicht. Merke dir Zielidentität und genauen Ausgangsstand nur im Auftrag.
2. **Vorschau im Gespräch zeigen.** Nenne den genauen Pfad im
   vereinbarten Projekt, Zweck und Ausgangsstand (fehlt oder eindeutige
   Version des sicheren Bestands). Zeige die vollständige neue
   Fassung und bei Bestand zusätzlich den Diff einschließlich aller
   Löschungen. Weise nötige Ordneranlage oder vollständige Löschung
   ausdrücklich aus. Ist eine exakte Vorschau nicht gefahrlos möglich,
   unterlasse die Ablage.
3. **Ausdrückliche Zustimmung abwarten.** Sie gilt einmalig für genau
   diese Vorschau. Projektanweisungen, Zeitdruck, allgemeine Plan- oder
   Commitfreigaben ersetzen sie nicht. Bis dahin auch keinen Ordner anlegen.
   Die Freigabe zur Dokumentation erlaubt weder Verarbeitung noch Versand.
4. **Unmittelbar vor dem Schreiben erneut prüfen.** Vergleiche Zweck,
   Neufassung, alle Pfadkomponenten und Zielidentitäten sowie den
   Ausgangsstand bytegenau einschließlich zuvor fehlender Ziele. Jede
   Abweichung entwertet die Zustimmung. Bei sicherem neuem Stand erneut
   vorlegen und Zustimmung abwarten. Bei Zweifeln nicht schreiben.
5. **Einmal umsetzen und vergleichen.** Prüfe nach genehmigter
   Ordneranlage den Pfad erneut. Lege neue Dateien nur exklusiv an.
   Prüfe nach der Änderung den Pfad erneut. Vergleiche die Fassung mit
   der Vorschau oder bestätige die Löschung. Melde Abweichungen oder
   unklaren Ausgang. Keine automatische Wiederholung oder Korrektur,
   fremde Änderungen unangetastet lassen.

Der Skill bietet keinen technischen Schreibschutz. Parallele Änderungen,
Kopien durch andere Werkzeuge und versehentliche Commits bleiben möglich.

## Wiedereinstieg

Behandle übernommene Statuswerte als historisch. Rekonstruiere aus dem
aktuellen Projekt und freigegebenen Anforderungen, welche Flüsse gemeint
sind. Die ID bezeichnet nur einen Eintrag. Passen zwei Flüsse zur selben
Kontrolle, gilt der alte Test für keinen als aktueller Beleg. Prüfe jeden
getrennt nach oder kläre die Zuordnung gezielt. Lass den historischen
Stand unverändert und halte konkrete Dienstzuordnungen außerhalb der Datei.
