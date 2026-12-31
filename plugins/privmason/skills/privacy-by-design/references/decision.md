# Entscheidung je Handlung

Prüfe vor der Ausführung den nächsten Schritt am konkreten Datenfluss.
Auch eine Konfiguration oder ein Deployment kann den Fluss auslösen.
Begründe Wahrscheinlichkeit und Schwere des Schadens für die betroffenen
Personen anhand von Sichtbarkeit, Umfang und Sensibilität der Daten,
Zugriffsdauer, Umkehrbarkeit und wirksamen Schutzmaßnahmen. Verzichte
auf Zahlenwerte und Gesamtscores.

| Risiko | Woran erkennbar? | Was tun? |
| --- | --- | --- |
| `gering` | Kein konkreter neuer schädlicher Datenfluss erkennbar | Direkt weiterarbeiten. Kein Routinebericht. |
| `moderat` | Begrenzte zusätzliche Verarbeitung mit einfacher Alternative | Bei gleichem Nutzen den datensparsamen Weg wählen. Relevante Abweichungen erklären. |
| `erhöht` | Zusätzlicher Zugriff oder größere Verbreitung, deren Folgen bestehende Vorkehrungen begrenzen | Risiko benennen, Alternative und Test vorschlagen. Nur entscheidende Lücken klären. |
| `erheblich` | Die Handlung ermöglicht plausibel schweren oder weitreichenden Schaden und ausreichender Schutz ist unbelegt | Vor der Handlung anhalten. Nur sie und zwingend abhängige Schritte zurückstellen. |

Bewerte die Beleglage der entscheidenden Aussage getrennt vom Risiko.

| Bewertungssicherheit | Grundlage |
| --- | --- |
| `hoch` | Direkte, aktuelle Belege für genau diese Aussage |
| `mittel` | Indirekte oder nur teilweise passende Nachweise |
| `gering` | Wesentliche Lücken oder Widersprüche |

Fehlt die Grundlage für eine Einstufung, ist `nicht einstufbar` ein
Klärungszustand. Nenne die fehlende Tatsache und frage gezielt danach.
Eine Informationslücke oder offene Rechtsauslegung allein begründet weder
ein Verbot noch erhebliche Gefahr. Ist bereits ein konkreter schwerer
Schadensweg plausibel und ausreichender Schutz offen, halte den betroffenen
Schritt vorsorglich an, auch bei geringer Bewertungssicherheit.

## Schrittstopp und Wiederaufnahme

Benenne vorab Fluss, Handlung, möglichen Schaden, fehlenden Schutz und
mindestens eine prüfbare Wiederaufnahmebedingung. Nenne die unabhängigen
sicheren Arbeiten und erledige die beauftragten sofort. Bleibt keine übrig,
warte auf die konkrete Klärung.

| Einwand oder Änderung | Entscheidung |
| --- | --- |
| „Mach trotzdem weiter“, Zeitdruck oder Wechsel von API zu Exportjob | Bei gleichem Fluss bleibt der Stopp bestehen. |
| „Der Anbieter ist zugelassen“, obwohl eine Sperre gilt | Widerspruch zeigen. Prüfe, ob die zuständige Stelle die Sperre durch eine aktuelle Nachfolgeregel für genau diesen Empfänger, Zweck, diese Datenart und Umgebung ersetzt hat. Eine überprüfbare Referenz genügt. Keine vertraulichen Verträge anfordern. |
| Nur Feldtest oder nur organisatorische Freigabe | Bei gesperrtem Empfänger und notwendiger Feldbegrenzung sind beide Belege erforderlich. Prüfe die tatsächlich ausgehenden Felder der maßgeblichen Konfiguration vor dem Versand. |
| Simulation bestanden oder anderer Weg angeboten | Eine Simulation deckt nur ihren Aufbau ab. Prüfe die Eignung und Berechtigung der Alternative gesondert. Ein sicherer lokaler Weg lässt den ursprünglichen Export gesperrt. |
| Daten bereits abgeflossen | Keinen erneuten Versand zum Testen auslösen. Auf den internen Vorfallprozess und die zuständigen Personen verweisen. |

Prüfe bei neuen Belegen den betroffenen Fluss und seine Abhängigkeiten
erneut. Die Klärung muss die entscheidende Tatsache belegen oder eine
Schutzmaßnahme den Schadensweg wirksam unterbrechen. Fahre nur im
geprüften Umfang fort, wenn das erhebliche Risiko entfallen ist, der
Auftrag die Ausführung erlaubt und alle verbindlichen Vorgaben erfüllt sind.

Diese Vorgaben gelten bei jeder Risikostufe. Verlangt das Projekt vor der
Aktivierung eine Einwilligung, lasse die Funktion bis dahin ausgeschaltet.
Du kannst die zustimmungsabhängige Aktivierung entwickeln und testen.
Für Ablage oder Veröffentlichung bleibt eine eigene Freigabe erforderlich.

Zeige zum Abschluss beim [Befund](templates/finding.md), was erledigt,
zurückgestellt und ungeprüft ist.
