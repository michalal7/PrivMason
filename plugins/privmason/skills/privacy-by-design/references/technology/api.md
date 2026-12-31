# Backend und APIs

**Anwendungsbereich.** Bestimme für jede Operation, welche Felder ein
Konto für seinen Zweck lesen darf. Berücksichtige Mandant, Rolle und
Objekt beim Einzelabruf und bei Listen.

**Gegenbeispiel.** Die Oberfläche blendet fremde Rechnungen aus, doch die
API liefert sie weiterhin aus. Ein Fehlerstatus kann Kontodaten im
Antworttext enthalten.

**Alternative.** Begrenze die serverseitige Abfrage anhand des angemeldeten
Kontos und gib nur benötigte Felder aus. Stelle die unbeschränkte Freigabe
fremder Rechnungen zurück. Die getrennte Ansicht lässt sich lokal umsetzen.

**Test und Nachweis.** Lege in der lokalen Attrappe je Mandant ein
synthetisches Konto mit eigener markierter Rechnung an. Rufe mit beiden
Konten jeweils die Liste und die eigene Rechnung ab. Vergleiche die
tatsächlichen Antwortfelder mit den benötigten Feldern. Prüfe für beide
Konten auch den Abruf der jeweils fremden Testrechnung. Weder der
Einzelabruf noch Liste oder Fehlerantwort dürfen fremde Rechnungsdaten
enthalten. Der eigene Abruf muss die erwartete Rechnung liefern.

**Grenzen.** Benenne ungeprüfte Rollen, Operationen und Exportwege.
Der Test belegt den geprüften Endpunkt in dieser Umgebung.
