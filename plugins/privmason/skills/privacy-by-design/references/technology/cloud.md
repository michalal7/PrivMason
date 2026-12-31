# Cloud, Logs und Fehlerdiagnose

**Anwendungsbereich.** Verfolge Felder von der Anfrage über Variablen,
Aliasse und Fehlerursachen bis zu Log, Trace und Fehlerdienst. Ermittle
den jeweiligen Empfänger und die Stelle der letzten Anreicherung.

**Gegenbeispiel.** Der Adapter erhält nur einen Fehlercode. Beim
Serialisieren ergänzt der Exporter aus einer verschachtelten Ausnahme
den ursprünglichen Anfragetext.

**Alternative.** Baue Diagnoseereignisse aus erlaubten Feldern auf,
etwa Ereigniscode und Komponente. Begrenze auch automatisch ergänzte
Attribute und Fehlerdetails vor der Ausgabe an jeden Empfänger.

**Test und Nachweis.** Nutze ausschließlich lokale Testziele. Löse mit
verschiedenen synthetischen Markern im Anfragefeld und in einer
verschachtelten Fehlerursache einen Fehler über den echten Verarbeitungspfad
der Testumgebung aus. Leere die Ereignispuffer. Prüfe am Logausgang, am
Trace-Empfänger und am Fehlerdienst jeweils das endgültig serialisierte
Ereignis einschließlich Unterobjekten und Anhängen. Der erwartete
Ereigniscode muss ankommen. Beide Marker und unerlaubte Felder müssen
an jedem Ausgang fehlen. Ein stiller Exporter liefert keinen Negativnachweis.

**Grenzen.** Ein lokaler Test belegt weder Betriebsort noch Weitergabe
beim Anbieter. Nenne unbeobachtete Ausgänge und Transportstufen.
