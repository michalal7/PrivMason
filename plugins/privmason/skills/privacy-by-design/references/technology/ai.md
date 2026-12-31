# KI, Werkzeuge und Dokumentensuche

**Anwendungsbereich.** Verfolge Anfrage, abgerufene Textstellen und
Werkzeugergebnisse bis zum Modellaufruf. Prüfe je Empfänger erlaubte
Felder und bei Index, Cache und Verlauf die geltenden Zugriffsrechte.

**Gegenbeispiel.** Eine frische Suche berücksichtigt den Rechteentzug.
Eine gespeicherte Antwort oder ein alter Textausschnitt gelangt trotzdem
an den Nutzer oder in den Modellkontext.

**Alternative.** Halte einen ausgeschlossenen Empfänger deaktiviert.
Nutze einen lokalen Testdienst, begrenze ausgehende Felder und prüfe
Berechtigungen auch beim Wiederverwenden von Treffern. Entwerte betroffene
Kopien bei Rechteänderungen und Löschung.

**Test und Nachweis.** Fange den Transport vor jeder externen Verbindung
lokal ab. Löse die Anfrage mit Kunstwerten aus. Am erlaubten lokalen Ziel
müssen die vorgesehenen Felder ankommen. Zum gesperrten Empfänger darf
kein Modellaufruf versucht werden, auch über Fallbacks oder Werkzeuge.
Prüfe Ziel, Aufrufzahl und endgültigen Inhalt.

Fülle die Suche und ihre Caches mit zwei markierten Testdokumenten.
Rufe beide zunächst berechtigt ab. Entziehe dem Testkonto das Recht am
ersten Dokument, lösche das zweite und wiederhole die jeweiligen Anfragen
mit den bisherigen Sitzungen. Prüfe tatsächliche Treffer, Antwort und
ausgehenden Modellkontext auf beide Marker. Sie müssen für dieses Konto
fehlen. Ein weiterhin berechtigtes Kontrollkonto muss das erste Dokument
noch finden.

**Grenzen.** Interne Speicherung beim Anbieter, nicht einsehbare
Werkzeugaufrufe und unzugängliche Sicherungen bleiben „nicht geprüft“.
