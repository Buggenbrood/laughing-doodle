# Lernstand • Docker-Vorschau 0.2.0-dev.1

Schreibgeschütztes Dashboard mit fiktiven Daten für den Rechenfall LH-T04.
Die Gruppen lassen sich über Auswahlfeld und Vergleichsliste öffnen.
Keine Eingabe, keine Speicherung von Personendaten. Ausschließlich lokal testen.
Der Prototyp hat weder Anmeldung noch TLS und darf nicht im LAN veröffentlicht werden.

## Vorschau mit vorhandenem Image

Docker Engine für Linux/amd64 mit Compose v2 vorausgesetzt. Im Projektverzeichnis ausführen.

```sh
docker load -i Lernstand-Docker.tar.gz
docker compose up -d --no-build --pull never
```

[Dashboard öffnen](http://127.0.0.1:8800/). Mit `docker compose down` beenden.
Das Image ist ein unsignierter Entwicklungsstand. Die Archivprüfsumme prüft ausschließlich die Übertragung.

## Aus dem Quellcode bauen

Auf Linux x86-64 mit CPython 3.13 und pip werden für die Vorbereitung Internetzugriff und ein lokaler Docker-Daemon benötigt.
Die Wheels müssen zur Image-Plattform passen.

```sh
python3.13 -m pip download --only-binary=:all: --require-hashes -r requirements.txt -d .wheels
docker compose up --build -d
docker compose exec -T preview python -m unittest discover -v
```

Die SQLCipher-Meldungen zu falschen Schlüsseln beim Negativtest sind erwartet.
Optional auf dem Host mit Python Playwright und Chromium `python tests/preview.py` ausführen.
Die Tests legen temporäre Datenbanken mit zufälligen Schlüsseln an. Der Webprozess verwendet keinen Datenbankzugang.

## Projektstand

- [Dokumentenabgleich und Entwicklungsplan](docs/PLAN.md)
- [Prüfprotokoll und offene Nachweise](docs/TESTS.md)
- Die Browser-Alpha liegt unter `legacy/` und bleibt über das Tag `v0.1.0-alpha.1` verfügbar. Sie ist vom Docker-Build ausgeschlossen. Keine Übernahme von Browser- oder Excel-Daten.
