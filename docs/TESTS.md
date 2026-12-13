# Prüfprotokoll • 0.2.0-dev.1

13.12.2026 · Linux amd64, Docker Engine 29.9.2, Compose 2.40.3, Python 3.13, Django 5.2.20, sqlcipher3-binary 0.6.0. Nur synthetische Daten. Regelversion 0.1. Reproduktion über README.

| Quelle und Test | Erwartung und Ergebnis |
|---|---|
| LH-T03 / test_t03 | Soll 2/4/10, IST 3/2/2 Stunden. 7 tatsächlich, 6 angerechnet, 10 fehlen, 37,5 %. Bestanden. |
| LH-T04 / test_t04 | 35 Personen. 47,1 % personenbezogen, 40,6 % stundenbezogen, 5.050 Stunden Defizit. Bestanden. |
| LH-T08 / test_t08 | Älteres Q mit 45 %, inaktive Person. Keine Wertung, Quote 100 %, 45 aktive IST-Minuten. Bestanden. |
| LH-17 / test_missing | Leer und unbekannt von Null unterschieden, ungültige Minuten abgewiesen. Bestanden. |
| PH 10 / test_rounding | Kaufmännische Rundung und Schutz vor vorzeitigen 100 % für alle drei Präzisionen. Bestanden. |
| TA-775 Teilversuch / test_ta775 | Django-RunSQL-Testmigration, Commit und Rollback, WAL/FULL, Fremdschlüssel, verschlüsselter Online-Snapshot, erneutes Öffnen beider Dateien, falsche Schlüssel abgelehnt, Integritätsprüfungen erfolgreich. Bestanden. |
| TA-776 Teilversuch / preview.py | Chromium 360×720 und 1280×720. Kein horizontaler Überlauf, T04, Auswahl Gruppe A mit 90 %, Rückkehr, no-store. Bestanden. |
| LH-29 Teilversuch | Django-Testclient im Image mit Docker-Netzwerkmodus none und schreibgeschütztem Root-Dateisystem liefert HTTP 200 für das Dashboard. Bestanden. |

Beim Aufbau scheiterten zunächst die Zertifikatsprüfung beim Paketdownload im Container und danach die Dateirechte des Dienstkontos. Hashgeprüfte Wheels vom Host und lesbare Anwendungsdateien korrigierten beides. Unbenutzten Gunicorn-Steuersocket deaktiviert. Abschließender Durchlauf im Container erfolgreich.

## Grenzen

Der Testtreiber ist ausschließlich für das synthetische Schema vorgesehen. ORM-Typen, vollständige Migrationen, parallele Zugriffe, Schlüsselhüllen, Wiederanlauf nach Abbruch, Restore mit unabhängigem Löschregister, Hostschutz und Offline-Installation sind offen. Die Webvorschau enthält keine Fach-DB. Der Browser-Test ersetzt keine echte mobile Abnahme. Keine Performance- oder Sicherheitsfreigabe.
