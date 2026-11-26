# Prüfprotokoll – Taktvio

Datum: 26. November 2026. Lokale Prüfung der zur Veröffentlichung bestimmten
statischen Website, Chromium über das headless CLI agent-browser.

## Ergebnis

| Prüfung | Ergebnis |
| --- | --- |
| Statischer Build | 11 HTML-Seiten; keine produktiven Abhängigkeiten |
| Interne Ressourcen und Verlinkung | 389 lokale Links, Anker und Asset-Verweise ohne Fehler |
| HTML-Grundstruktur | Je Seite ein h1 und main, Seitentitel, de-AT, keine doppelten IDs |
| Bilder und Formulare | Alle Bilder mit alt, kein Audio-Autoplay, kein Formular-Versandziel |
| JavaScript / Python | Syntaxprüfungen bestanden |
| axe-core 4.11.0 | Auf allen 11 Seiten 0 gemeldete Regelverstöße |
| Dynamische axe-Prüfung | 6 interaktive Zustände, jeweils 0 gemeldete Regelverstöße |
| Bedienabläufe | 27 erfolgreiche Funktionsbehauptungen |
| Reflow | Alle 11 Seiten bei 320 × 900 CSS-Pixeln ohne seitenweiten horizontalen Überlauf |
| Textvergrößerung | 200 % Schriftgröße bei 1280 × 900; kein seitenweiter Überlauf; Timer visuell geprüft |
| Visuelle Prüfung | Desktop 1440 × 1000, Mobilansicht 390 × 844, Informationsseite und Klangbereich |
| Audio | Kein Autoplay; native Tastaturbedienung startet Player; WAV-Dauer 1,39 s |

Regelsätze: `wcag2a`, `wcag2aa`, `wcag21a`, `wcag21aa`, `wcag22aa`,
zusätzlich `best-practice`. Maschinenlesbare Berichte:
[axe-report.json](pruefungen/axe-report.json),
[flows-report.json](pruefungen/flows-report.json).

## Tatsächlich bediente Abläufe

- Sprunglink als erstes Tab-Ziel; Enter fokussiert den Hauptinhalt.
- Timerdauer auswählen; Start, Pause, Fortsetzen und Zurücksetzen; Aufgabe abhaken.
- Solo in den Warenkorb; Wechsel zu Team; Netto 82,50 €, USt. 16,50 €,
  Brutto 99,00 €; Entfernung und leere Ansicht.
- Fehlende Lizenzbestätigung: sichtbare Fehlermeldung, Fokus auf Checkbox.
- Demo-Abschluss: Bestätigungsansicht, Fokus, geleerter sessionStorage-Warenkorb.
- Tatsächlicher Download der Browser-Textdatei; Inhalt kennzeichnet ausdrücklich
  keinen Vertrag, keine Zahlung und keinen gültigen Softwareschlüssel.
- Kontakt: leere Felder und ungültige E-Mail mit Fokus auf das fehlerhafte Feld;
  korrekte Beispieldaten werden lokal geprüft und geleert, keine Übermittlung.
- Datenschutzdialog: Ausgangszustand aus; Escape und Fokusrückgabe; freiwilliger
  Opt-in; ein lokales Beispielereignis; Widerruf leert Ereignisse; Auswahl löschen.
- Mobile Navigation: öffnen und schließen.

Die sechs zusätzlich mit axe geprüften Zustände: Warenkorbfehler,
Bestellbestätigung, Kontaktfehler, Kontakt-Prüferfolg, Datenschutzdialog und
geöffnete mobile Navigation.

## Hinweise aus axe, die manuell betrachtet wurden

`incomplete` bezeichnet eine notwendige Nachprüfung und keinen automatisch
festgestellten Verstoß. Die folgenden Hinweise blieben im Bericht sichtbar:

- Index, `color-contrast`: gedrehter Text auf einer einfarbigen Fläche und
  dekorative Symbole. Der Text verwendet #5140B0 auf heller lavendelfarbener
  Fläche; die Farbkontraste wurden separat berechnet. Die Symbole sind mit
  aria-hidden ausgeblendet; daneben stehen vollständige sichtbare Texte.
- Kontakt, `color-contrast`: leeres textarea mit Browserdarstellung. Explizite
  Vordergrundfarbe #27243B und weißer Hintergrund; Eingaben lesbar geprüft.
- Über uns, `link-in-text-block`: Fallback-Link innerhalb des Audioelements.
  Er ist in Chromium nicht als Text sichtbar; er hat im Fallback eine
  unterstrichene, farblich unterscheidbare Linkdarstellung. Ein zusätzlicher
  normaler Download-Link befindet sich außerhalb des Audioplayers.

Berechnete Kontraste (WCAG-Luminanzverfahren):

| Vordergrund / Hintergrund | Verhältnis |
| --- | --- |
| #27243B / #FCFBFF | 14,54 : 1 |
| #625D75 / #FFFFFF | 6,28 : 1 |
| #5140B0 / #F1EEFF | 6,79 : 1 |
| #FFFFFF / #5140B0 | 7,75 : 1 |
| #D8D1EB / #27243B | 10,16 : 1 |
| #E0D4FF / #413951 | 7,79 : 1 |
| Fehlerfarbe #B83B1E / #FFFFFF | 5,70 : 1 |

Auf dunklen Flächen wird für den Fokusrahmen eine helle Pfirsichfarbe
verwendet; auf hellen Flächen ein dunkles Orange. Formulargrenzen sind
kontrastierend. Zustände werden auch durch Text bzw. semantische Attribute
kenntlich gemacht.

## Behobene Befunde

Vor der Freigabe behoben: Hinweisleiste ohne Landmarke; zu nahe Medienlinks;
Footer-Überlauf bei 320 px; ungültige Beschriftung eines generischen Containers;
zu starre Timerabmessungen bei Textvergrößerung. Warenkorb-Link erhält nun
seine Anzahl auch als zugänglichen Namen. Mobile Menüschaltfläche wird ohne
JavaScript nicht als funktionsloses Bedienelement dargestellt.

## Aussagegrenzen

Eine automatisierte Nullfehlerprüfung ist kein vollständiger Nachweis der
WCAG-2.2-AA-Konformität. Nicht erfolgt sind eine umfassende Screenreader-Matrix,
Tests durch unterschiedliche Nutzergruppen oder eine externe Zertifizierung.
320 CSS-Pixel simulieren einen schmalen Reflow-Bereich; die 200%-Prüfung
vergrößert Text unabhängig vom Viewport und ist kein vollständiger Test aller
Browser-Zoomkombinationen. Zweidimensionale Tabellen scrollen bei Bedarf in
gekennzeichneten, per Tastatur fokussierbaren Bereichen.

Markenrecherche, rechtliche Inhalte und Gewerbeeinordnung sind transparent
gekennzeichnete Ausarbeitungen für einen fiktiven Übungsfall. Die separate
wortbezogene Registersuche ist keine vollständige rechtliche Markenfreigabe.

## Reproduktion

```sh
python3 scripts/build.py
python3 tests/check_site.py
npm ci --ignore-scripts
# Preview in separatem Terminal:
python3 -m http.server 4173 --bind 127.0.0.1 --directory dist
# Mit installiertem agent-browser und Chromium:
python3 tests/browser_audit.py
python3 tests/browser_flows.py
```

Browser- und Betriebssystemunterschiede können Ergebnisse beeinflussen.
