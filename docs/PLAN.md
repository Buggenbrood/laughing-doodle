# Ausbildungsüberwachung | Abgleich und Entwicklungsplan

13.12.2026 · Grundlage sind die 13 Kapitel des Lastenhefts 1.1 einschließlich sechs Tabellen sowie die 23 Seiten des Pflichtenhefts 1.0 vom 11.12.2026. Der Auftrag zum Docker-Betrieb ersetzt die Bindung an ein bestimmtes Gerät. Die frühere Desktop-Konzeption gilt hier nicht. Die Versionen unten sind Planungsziele.

## Konflikte, Ergänzungen und Konsequenzen

| Bezug | Befund | Umsetzung oder offene Entscheidung |
|---|---|---|
| LH-01/02, PH 3–4, 17, TA-760–777 | Feste Hardware, Bootloader, native Installation, Partitionen und venv setzen ein dediziertes Gerät voraus. Docker braucht weiterhin ein Betriebssystem. | Linux mit Docker Engine und Compose v2 als Referenz. Zunächst amd64. Kein automatisches Partitionieren. Signiertes Offlinepaket mit Engine, Images, Digest, Compose, Hostkomponenten und SBOM. Boot- und NVMe-Prüfung durch Offline-Import, Geräte-, Mount- und Neustarttests ersetzen. Weitere Architekturen separat qualifizieren. |
| LH-01/29, PH 3/5/6 | Autostart und manuelle doppelte Entsperrung betreffen verschiedene Dienste. Docker-Volumes allein verschlüsseln keine Daten. | Beim Boot nur Zugang zur Entsperrung und Wartung. LUKS2 am Host, danach SQLCipher im Fachprozess. Ohne geprüften Mount keine Datenverzeichnisse erzeugen. Separate Geheimnisse nur flüchtig. Erst nach Passwort und TOTP Fachzugriff. |
| LH-02/29, Ä01, TA-750–759 | Vollständiger Offlinebetrieb und optionale Internetzeit sind vereinbar, falls die Ausnahme eingegrenzt ist. Veröffentlichte Docker-Ports können Host-Firewallregeln umgehen. | Host übernimmt Ethernet, Link-Local, mDNS, Firewall, Zeit und Zertifikatswechsel. Nur Chrony erhält begrenzte PTB-NTS-Ausnahme. Produktionsziel lokal nur HTTPS über Nginx, Gunicorn über Unix-Socket, keine externen Fachverbindungen. IPv4 und IPv6 praktisch testen. |
| LH-30/31, TA-736–759 | Containerstopp, Browserende und Herunterfahren des Hosts sind verschiedene Vorgänge. Ein beliebiger Host darf nicht durch die Anwendung abgeschaltet werden. | Typisierter Hostdienst mit Peer-Prüfung und eng begrenzten Aktionen. Kein Docker-Socket, kein privilegierter Container. Kontrollierter Stopp nach Schreibsperre, Pflichtbackup und Schließen der DB. Hostweite Aktionen nur auf dafür freigegebenem Host. Einsatz auf geteiltem Host vorab klären. |
| LH-03–05, 25, PH 12 | Laptop als Ausgangsgerät, später volle Smartphone-Bedienung. Fortschrittsklassen sind keine Farbstufen. | Variante C, kontinuierliche RGB-Skala, exakte Klassen separat. Matrix von Anfang an zweiachsig virtualisieren, Tastatur- und Touch-Alternative. |
| LH-06–11, PH 7–9 | Eigener Plan jeder Gruppe und revisionssichere Historie widersprechen dem gemeinsam veränderbaren Plan der Alpha. Löschung kann mit Erhalt historischer Zahlen kollidieren. | Fachversion und redaktionelle Revision trennen. Personen genau einer Gruppe zuordnen. Übernahme nur manuell mit Herkunft und Rückkehrprüfung. Aggregate nur nach Anonymitätsprüfung erhalten. Löschregister auch beim Restore durchsetzen. |
| LH-12–16, TA-727–734 | Zwei Erhebungen organisatorisch vorgesehen, im PH harte Grenze je Gruppe/Jahr. Neues Thema startet bei 0 %, fehlende Eingabe ist unbekannt. | Fachlichen Startwert getrennt von Eingabebestätigung führen. Matrix und Einzelmaske teilen einen Entwurf. Kumulierte Werte ersetzen, Reduktion bestätigen. Abschluss nach Vorsicherung derselben Revision, Korrektur als neue Revision. Kein Excel-Import. |
| LH-17–22, PH 10 | Älteres Q schließt aus der Fortschrittswertung aus. Bei mehreren Q konkretisiert das PH den Vorrang der aktuellen Version. | Aktuelles Q vor älterem, fremdes Q ignorieren. Nur älteres passendes Q zählt zur Quote, Fortschritt bleibt grau sichtbar. Keine automatische Aberkennung. Widerruf sperrt sofortigen Wiedererwerb. Nie gerundete Werte für Entscheidungen. |
| LH-15/23–25, PH 11 | Bestandsdifferenz kann durch Gruppenwechsel von neu erworbenen Stunden abweichen. | Je Jahr letzter gültiger Stand, Lücken und abweichende Stichtage kennzeichnen. Herkunft nur einmal zählen. Mittel aller gewerteten Personen und Stundenquote separat. Inaktive anzeigen und alternativ einrechnen getrennt behandeln. |
| LH-26–28, TA-714–725 | Historische Berichte müssen trotz späterer Änderungen konsistent bleiben. | Gemeinsame versionierte Datenbasis für Web, PDF und XLSX. Numerische Rohwerte erhalten. Bei Löschung oder Revision alte Jobs sperren, temporäre Daten bereinigen. |
| TA-738–749 | Sicherung auf Server ohne privaten Entschlüsselungsschlüssel kann keine vollständige Wiederherstellbarkeit nachweisen. | Snapshot und Signatur prüfen, Restore separat auf Testsystem nachweisen. Register unabhängig sichern. 14 reguläre Kopien als Standard, täglich 02 Uhr und an Pflichtpunkten. |
| TA-782–785 | PH nennt fehlende Originalkataloge ausdrücklich. | Kein vollständiger Einzelabgleich möglich. TA-001–713, DB-01–75 mit Feldern/Constraints sowie IR-/AP-Tests beschaffen und gegen beide Dokumente prüfen. Keine erfundenen Einzelzuordnungen. |

## Meilensteine und Abnahme

| Version | Umfang | Nachweis vor Übergang |
|---|---|---|
| 0.2.0-dev.1 | Technischer Versuch, Berechnung und Demo | Reproduzierbare Tests gemäß Prüfprotokoll. Kein Produktivbetrieb. |
| 0.2.0 | Freigabegrundlagen und Docker-Referenzsystem | TA-783 abgeglichen, Zielhost bestimmt, vollständiger TA-775 mit Django-ORM, Netzwerk, LUKS2, TLS und Recovery bestanden. |
| 0.3.0 | Sicherheitsdienste, Anmeldung, Audit, Sicherungsbasis | LH-T01, Teile T12, AP14/16. Replay, Ratenlimits, Sessions, erneute Authentifizierung, fehlendes Medium und Notfallpfad testen. |
| 0.4.0 | Fachschema, Gruppen, Helfer, unabhängige Pläne | LH-T02, T07. Migration, Versionswechsel, Löschsperren, Vorsicherung und Register nachweisen. |
| 0.5.0 | Entwürfe, Matrix, Korrektur, Q und Wechsel | LH-T05, T07–10, AP14. Atomare Abschlüsse, doppelte Requests, konkurrierende Tabs, Rückkehr und Herkunft testen. |
| 0.6.0 | Historie, Dashboard, Jahresstatistik, Einstellungen | LH-T03/04/06/08. Stichtage, Lücken, alternative Grundgesamtheit und Smartphone-Bedienung prüfen. |
| 0.7.0 | PDF und XLSX | LH-T11, AP13. Filter, Zahlen, Seitenaufteilung und sichere Downloads vergleichen. |
| 0.8.0 | Vollständige Sicherungs-, Lösch- und Wiederherstellungskette | LH-T12, AP15/16. Ersatzhost, Abbruch, Löschregister und Auth-Neueinrichtung, RPO 24 h und RTO 4 h prüfen. |
| 0.9.0 | Signierte USB-Installation und Update | AP17. Offline-Neuaufbau, Manipulation, Stromausfall und konsistente Rücknahme testen. |
| 1.0.0 | Betriebsfreigabe | AP18, TA-774–785. Reale Geräte, Lastprofil, Datenschutz, Sicherheit, Regression, Dokumentation, Lizenzen und Betreiberabnahme vollständig. |

Die Vorschau zieht die Rechenbeispiele und eine Ansicht als isolierten Test vor. Die folgenden Stufen hängen von der jeweiligen Freigabe ab. Keine produktiven Daten vor erfolgreichem Sicherheits- und Wiederherstellungsnachweis.
