# Taktvio – Software-Webshop als Studienprojekt

**Website / Abgabelink:** https://AttractiveToad.github.io/taktvio-webshop/

Praxisbeispiel für **280.A69-2026W**, Wintersemester 2026.
Projektverfasser: Alois Zimmermann. Abgabe laut Aufgabenstellung:
6. Dezember 2026, 23:59 Uhr.

Taktvio ist eine fiktive Desktop-App für Aufgabenplanung und konzentriertes
Arbeiten. Das ebenfalls fiktive Taktvio Studio hat im Konzept seinen Sitz in
Wien und vier Mitarbeitende. Geschäftsmodell: Einmalkauf (Solo: 39 €,
Team mit drei Personen: 99 €, Konzeptpreise inkl. 20 % USt.).

Der öffentliche Shop ist **eine statische Demonstration ohne echten Verkauf**.
Es gibt keine fertige Desktop-App und keine Zahlungsabwicklung.

## Inhalte

| Aufgabe | Website |
| --- | --- |
| 0 – Produkt, Zielgruppe, Unternehmen, Geschäftsmodell | Über uns, Produktbereich, Preise |
| 1 – Barrierefreiheit | Alle Seiten, Barrierefreiheitserklärung, Prüfprotokoll |
| 2 – Urheberrecht | Medien & Urheberrecht, MEDIA-LICENSES.md, OFL-Datei |
| 3 – Marken | Wortmarke, reine Bildmarke ohne Schrift, Klangmarke; Klasse 9; Rechercheprotokoll |
| 4 – Lizenz | Lizenzseite mit Nutzungsrechten, vorbehaltenen Rechten und Haftungsregeln |
| 5 – Datenschutz | Datenschutzerklärung, freiwillige lokale Statistik-Demo, Speicherverwaltung |
| 6 – Gewerbe | Kontakt, Impressum, Offenlegung, Einordnung des fiktiven Unternehmens |

Die Seite `projektdokumentation.html` enthält die Aufgabenmatrix und
Originalquellen. Die nicht öffentlich abrufbare TUWEL-Unterlage wurde nicht
als gelesen ausgegeben.

## Ausprobierbare Funktionen

- Timer: 5/25/50 Minuten, Start, Pause, Fortsetzen und Zurücksetzen.
- Beispielaufgabe abhaken.
- Warenkorb: Solo oder Team auswählen, wechseln, entfernen.
- Demo-Checkout mit bewusstem Bestätigen der Bedingungen; lokaler Download
  einer Textbestätigung. Kein Vertrag, keine Rechnung, kein gültiger Schlüssel.
- Kontaktformular mit sichtbarer Validierung und Fokusmanagement, ohne Versand.
- Datenschutzeinstellungen: optionale Statistik aus/ein, Widerruf und Löschen.
  Die Statistik bleibt im Arbeitsspeicher, ohne Kennung oder Datenübermittlung.

## Lokal starten

Python 3 genügt für Build und Preview; keine produktiven Node-Abhängigkeiten.

```sh
python3 scripts/build.py
python3 -m http.server 4173 --bind 127.0.0.1 --directory dist
```

Danach http://127.0.0.1:4173 öffnen.

## Prüfen

```sh
python3 tests/check_site.py
npm ci --ignore-scripts
python3 tests/browser_audit.py
python3 tests/browser_flows.py
```

Die Browserprüfungen setzen einen laufenden Previewserver und das CLI
`agent-browser` mit Chromium voraus. axe-core ist nur eine Entwicklungsabhängigkeit;
es wird nicht in die veröffentlichte Website eingebunden. Testartefakte unter
`.test-results/` werden nicht ins Repository übernommen.

Ergebnisse und Grenzen: [docs/PRUEFPROTOKOLL.md](docs/PRUEFPROTOKOLL.md).
Marken-Erstrecherche mit Screenshot: [docs/recherche/](docs/recherche/).
Automatische Nullfehler-Ergebnisse sind kein vollständiger WCAG-Nachweis.

## Aufbau und Änderungen

- `src/pages/*.html`: elf Inhaltsseiten; Haupttexte hier bearbeiten.
- `scripts/build.py`: gemeinsames HTML-Layout, Metadaten und Inhaltsverzeichnisse.
- `src/style.css`, `src/app.js`: Gestaltung und browserlokale Demo-Funktionen.
- `assets/`: selbst gehostete Schrift, SVG-Grafiken und synthetischer Klang.
- `scripts/generate_audio.py`: reproduzierbare Audiosynthese; nur bei Änderungen
  am Motiv nötig. Der reguläre Build verwendet die mitgelieferte WAV-Datei.
- `dist/`: generierter Website-Output, nicht versioniert.
- `.github/workflows/pages.yml`: Build, Linkprüfung und Veröffentlichung.

Alle produktiven Ressourcen kommen vom selben Origin. Eine Content Security
Policy verhindert insbesondere Formularversand und Netzwerkzugriffe durch
Anwendungsskripte. GitHub verarbeitet beim Hosting technische Zugriffsdaten;
die Datenschutzerklärung stellt dies ausdrücklich dar.

## GitHub Pages und Erreichbarkeit

GitHub Pages nutzt den Workflow unter `.github/workflows/pages.yml`.
Jeder Push auf `main` baut, prüft und veröffentlicht den aktuellen Stand.
Die Website hat keinen automatischen Abschalttermin. Damit der Abgabelink
bis Semesterende erreichbar bleibt, Repository öffentlich und Pages aktiviert
lassen, den Repositorynamen nicht ändern und den Account nicht löschen.
Die Verfügbarkeit des externen Hostinganbieters lässt sich nicht garantieren.

## Rechtliche Einordnung und Medien

- Realer Projektverantwortlicher: Alois Zimmermann, E-Mail im Impressum.
- Die TU-Adresse ist die vom Projektverfasser angegebene Projektanschrift;
  die Universität ist weder Betreiberin noch Verkäuferin.
- Unternehmens-, Lizenz- und Preisangaben sind als fiktives Konzept markiert.
- Recherche zu TAKTVIO in see.ip: keine Treffer bei der dokumentierten
  wortbezogenen Suche; keine vollständige Ähnlichkeits- oder Rechtsprüfung.
- Website-Code: [MIT](LICENSE).
- Projekttexte, -grafiken und -klang: CC BY 4.0, soweit schutzfähig und
  Rechte eingeräumt werden können; KI-unterstützt, siehe [MEDIA-LICENSES.md](MEDIA-LICENSES.md).
- Manrope: SIL OFL 1.1, Originaltext in `assets/fonts/OFL.txt`.
- Der Register-Screenshot ist ausschließlich Recherchebeleg; Drittzeichen
  darin werden nicht als eigene Medien weiterlizenziert.
