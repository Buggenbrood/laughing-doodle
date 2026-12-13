# Lernstand

Die Anwendung läuft ohne Build und externe Bibliotheken. Im Projektordner
`python3 -m http.server 8000 --bind 127.0.0.1` starten und
[die Übersicht](http://127.0.0.1:8000) öffnen.

Der Themenplan 015 enthält 46 Themen in 13 Lernabschnitten mit insgesamt
66 Stunden und 45 Minuten Sollzeit aus der Vorlage. Die Mitglieder und ihre
Zeiten sind Beispieldaten.

1. Unter **Lehrpläne** einen Plan erstellen und Themen mit Abschnitt und Sollzeit ergänzen.
2. Unter **Gruppen** eine Gruppe erstellen und genau einen Plan auswählen.
   Mehrere Gruppen dürfen denselben Plan verwenden. Änderungen am Plan gelten für alle.
3. In der **Übersicht** die Gruppe auswählen und Mitglieder hinzufügen.
4. Eine Person öffnen und pro Thema die gesamte bisherige Istzeit in Stunden und Minuten eintragen.
   Eine neue Eingabe ersetzt den bisherigen Wert. Beim Lehrplanwechsel bleiben die Zeiten je Thema erhalten.

## Berechnung

Je Thema wird maximal die Sollzeit angerechnet. Die Summe der angerechneten Minuten
geteilt durch die Summe der Sollminuten ergibt den Fortschritt je Abschnitt und Person.
Für die Gruppe zählen alle aktiven Mitglieder mit jeweils der vollen Sollzeit.
Leere Pläne und Gruppen ohne aktive Mitglieder zeigen 0 %. Die Anzeige rundet auf
ganze Prozent und zeigt 100 % erst bei vollständiger Erfüllung.

## Speicherung und Tests

Alle Daten liegen ausschließlich im localStorage des aktuellen Browserprofils je
Webadresse. Beim Löschen der Websitedaten gehen die Einträge verloren.
Es gibt keine Anmeldung, Synchronisierung oder Sicherung. Zum Ausprobieren
Beispieldaten verwenden.

Für den Browsertest die Anwendung auf Port 8000 starten, Python Playwright und Chromium
installieren und `python3 tests/browser.py` ausführen. Der Test verwendet ein isoliertes Browserprofil.
