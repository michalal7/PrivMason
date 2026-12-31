# Web und Endgeräte

**Anwendungsbereich.** Prüfe, wann ein optionales Skript oder SDK auf
Cookies, Webspeicher oder Geräteinformationen zugreift und welche Aufrufe
es auslöst. Unterscheide technisch erforderliche Funktionen und Statistik.

**Gegenbeispiel.** Ein Banner ist sichtbar, während das SDK bereits beim
Import eine Kennung setzt. Ein leerer Speicher nach Widerruf schließt eine
spätere Sendung gepufferter Ereignisse nicht aus.

**Alternative.** Lade das optionale SDK erst nach der vorgesehenen Wahl.
Beende beim Widerruf Erfassung, Timer und Übermittlung, verwerfe gepufferte
Statistik und entferne zugehörige Kennungen. Verlangt die Projektregel
Einwilligung, entwickle die bedingte Aktivierung auch unter Zeitdruck.
Bewerte das Risiko anhand des konkreten Schadenswegs.

**Test und Nachweis.** Nutze ein frisches Testprofil, künstliche Ereignisse
und einen lokalen Empfänger. Beobachte Speicherlese- und Schreibzugriffe
sowie Netzaufrufe bereits vor dem Laden der Seite.

| Zustand | Beobachtung an Speicher und Netz |
| --- | --- |
| Vor der Wahl | Seite laden und bedienen. Kein optionaler Zugriff oder Aufruf. |
| Ablehnung | Ablehnen, interagieren und neu laden. Keine optionale Kennung oder Sendung. |
| Zustimmung | In einem eigenen Durchlauf zustimmen. Kennung und Testereignis gemäß Konfiguration am lokalen Empfänger nachweisen. |
| Widerruf | Ein weiteres Ereignis puffern, widerrufen, erneut interagieren, Versandtimer auslösen und neu laden. Kennung entfernt, kein erneuter optionaler Zugriff, weder alte noch neue Ereignisse übertragen. |

**Grenzen.** Weise unzugängliche Speicherarten oder unbeobachtete
Netzpfade einzeln als „nicht geprüft“ aus.
