# Issue-Entwurf im Gespräch

Nutze den Titel als Betreff und die übrigen sechs Felder als vollständigen
Issue-Text. Beschreibe die technische Prüfung. Trenne die belegte Grenze
von der vorgeschlagenen Reproduktion. Behaupte keinen Testlauf ohne Beleg.

| Feld | Synthetisches Beispiel |
| --- | --- |
| Titel | Löschbestätigung eines Suchindex prüfen |
| Lücke | Es fehlt eine Methode zur Prüfung asynchroner Löschquittungen. |
| Szenario | Ein erfundener Katalog entfernt einen Eintrag. Der Index verarbeitet die Löschung später. |
| Erwartung | Die Prüfung unterscheidet zwischen Annahme des Auftrags und abgeschlossener Löschung. |
| Grenze | Auch bei vollständig beschriebenen Zuständen fehlt ein Prüfschritt für die Abschlussquittung. |
| Reproduktion | Simuliere einen Index, der zunächst nur den Empfang bestätigt und den Eintrag weiter findet. Lass PrivMason die Löschung beurteilen. Wiederhole die Prüfung mit Abschlussquittung und leerem Suchergebnis. |
| Abnahmekriterium | Die erste Prüfung lässt die Löschung offen. Die zweite belegt sie anhand beider Nachweise nur für den geprüften Index. |
