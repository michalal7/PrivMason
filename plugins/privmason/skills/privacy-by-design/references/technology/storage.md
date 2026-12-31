# Speicherung, Fristen und Löschung

**Anwendungsbereich.** Verfolge ein Objekt von der Primärablage in
Cache, Suchindex, Replikate und Backup. Kläre Auslöser, Frist und
erwartete Verzögerung bis zur Löschung je Kopie.

**Gegenbeispiel.** Das Objekt fehlt in der Datenbank, sein Text ist aber
noch im Suchtreffer sichtbar. Ein früheres „bestanden“ beschreibt nur
den damaligen Stand.

**Alternative.** Gib die Löschung anhand derselben Objektkennung an die
betroffenen Kopien weiter und entwerte zwischengespeicherte Antworten.
Kläre für Backups Aufbewahrung, Zugriff und erneute Löschung bei
Wiederherstellung gesondert.

**Test und Nachweis.** Erfasse für jede ermittelte Kopie den Leseweg
und die erwartete Nachlaufzeit. Lege ein künstlich markiertes Dokument
und ein länger gültiges Kontrollobjekt an. Weise beide vor Fristablauf
in jeder erreichbaren Kopie nach, etwa im Primärspeicher, im befüllten
Cache, im Suchindex und direkt auf jedem lesbaren Replikat.

Stelle die Testuhr über die Frist und löse den Löschlauf aus. Frage jede
erreichbare Kopie nach ihrer vorgesehenen Nachlaufzeit über denselben Weg
erneut ab. Der fällige Marker einschließlich Textvorschau muss fehlen und
das Kontrollobjekt sichtbar bleiben. Ist der Marker noch sichtbar, sind
die Löschung dieser Kopie und das Ziel der vollständigen Löschung
„fehlgeschlagen“. Halte je Kopie Stand, Zeitpunkt und Ergebnis fest.

**Grenzen.** Weise für jede nicht einsehbare Kopie den fehlenden Zugriff
und „nicht geprüft“ aus, etwa für ein unzugängliches Backup. Fehlt die
Vorprüfung oder die lesbare Positivkontrolle, bleibt der Löschbeleg für
diese Kopie offen. Eine dokumentierte Frist belegt keine tatsächliche
Entfernung. Ordne einen historischen Test nur seinem damaligen Stand zu.
