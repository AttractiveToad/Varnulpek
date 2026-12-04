# Varnulpek-Webshop

[Website öffnen](https://attractivetoad.github.io/taktvio-webshop/)

## Pruefprotokoll WCAG 2.2 AA

Prüfdatum: 4. Dezember 2026. KI-unterstützte Selbstprüfung der Website gegen [WCAG 2.2](https://www.w3.org/TR/WCAG22/), Stufen A und AA. Die Struktur folgt den Schritten Umfang festlegen, Seiten und Abläufe untersuchen, bewerten und dokumentieren aus [WCAG-EM](https://www.w3.org/WAI/test-evaluate/conformance/wcag-em/). Dies ist keine unabhängige Zertifizierung.

### Umfang und Umgebung

Vollständig geprüft wurden `index.html`, `about.html`, `license.html`, `privacy.html`, `contact.html` und `legal.html`, einschließlich Grafik, Audio, Navigation, leerem und ungültigem Formular sowie erfolgreichen Formular- und Kaufsimulationen. Alle sechs Seiten wurden einbezogen. Verwendete Technologien: HTML, CSS, JavaScript, SVG und WAV. Externe verlinkte Websites, das GitHub-Interface und eine zukünftige Desktop-App sind nicht Gegenstand der Prüfung.

- Chromium 152.0.0.0 unter Linux, axe-core 4.11.0 mit Regeln für WCAG 2 A/AA, WCAG 2.1 A/AA und WCAG 2.2 AA.
- Browserdarstellungen mit 1280 x 900, 320 x 800 und 800 x 320 CSS-Pixeln; zusätzlich 200 % Schriftgröße und vergrößerte Textabstände.
- Orca 51.2 mit WebKitGTK 2.54.3 über AT-SPI auf einem isolierten virtuellen Desktop. Die tatsächlich erzeugten Screenreader-Texte wurden im Orca-Debugprotokoll ausgewertet; die Synthese lief mit eSpeak NG über einen stummen Audioausgang. Es wird keine menschliche Hörprüfung und kein Test mit NVDA oder VoiceOver behauptet.
- Zusätzlich wurden Quelltext, Kontrastberechnungen und der Accessibility Tree untersucht. Automatische Ergebnisse wurden nicht als alleiniger Nachweis verwendet.

### Durchführung und Ergebnisse

1. Auf jeder Seite die gesamte Tab-Reihenfolge einschließlich Rückkehr zum Seitenanfang kontrolliert. Der erste Sprunglink ist sichtbar und führt mit Enter zum Hauptinhalt. Alle Aktionen sind ohne Maus erreichbar; keine Tastaturfalle festgestellt.
2. Jede Seite bei den drei Fenstergrößen, mit doppelter Schriftgröße sowie mit Zeilenhöhe 1,5, Absatzabstand 2em, Buchstabenabstand 0,12em und Wortabstand 0,16em geprüft. Kein horizontaler Überlauf und kein abgeschnittener Inhalt festgestellt.
3. Textkontraste aus den sRGB-Farbwerten nach der WCAG-Formel berechnet: Fließtext 15,91:1, Links 8,79:1, Buttontext 11,46:1, Buttontext bei Hover 14,97:1. Feldrahmen zu Weiß 4,48:1 und Fokusumrandung zu Weiß 7,46:1.
4. Alle sechs Seiten mit axe geprüft: keine Verletzungen der geprüften Regeln. Der manuelle Prüfhinweis zum leeren Nachrichtenfeld wurde durch Berechnung und Sichtprüfung aufgelöst: Text #222 auf Weiß, 15,91:1. Zusätzlich Fehler- und Erfolgszustände kontrolliert.
5. Kaufsimulation per Tastatur aktiviert. Beim Formular leere Felder, eine ungültige E-Mail-Adresse und gültige Beispieldaten geprüft. Fehler fokussieren das erste betroffene Feld und erklären die Korrektur. Fehler löschen die übrigen Eingaben nicht; erst die erfolgreiche Simulation setzt das Formular zurück.
6. Mit Orca Überschriften und Bildalternative aufgerufen sowie Feldbeschriftungen, Pflichtfelder und Fehlerbeschreibungen kontrolliert. Beide Bestätigungen wurden über die Live-Region-Navigation des Screenreaders aufgerufen; der DOM-Fokus blieb dabei auf der auslösenden Schaltfläche. Dies prüft die programmatische Erkennbarkeit der Meldungen, nicht ihre automatische Ansage in jeder Browser-Screenreader-Kombination. Die native Audiowiedergabe wurde zusätzlich in Chromium per Leertaste gestartet und über Tab verlassen.

Im Verlauf der Prüfung wurden verständliche Formularfehler mit ARIA-Zuordnung und eine über jede Seite erreichbare Seitenübersicht ergänzt. Danach wurden die betroffenen Abläufe erneut geprüft.

### Bewertung aller Erfolgskriterien

Ergebnis der Selbstprüfung: 37 Kriterien erfüllt, 18 wegen nicht vorhandener Inhalte oder Funktionen nicht anwendbar, keine festgestellten offenen Verstöße. „Nicht anwendbar“ ist jeweils begründet. Das entfernte Kriterium 4.1.1 wird bei WCAG 2.2 nicht mitgezählt. Bewertet wurde die oben beschriebene Version und Testumgebung; spätere Änderungen erfordern eine erneute Prüfung.

| Kriterium | Stufe | Ergebnis | Prüfung und Begründung |
| --- | --- | --- | --- |
| [1.1.1 Textalternativen](https://www.w3.org/TR/WCAG22/#non-text-content) | A | Erfüllt | SVG mit beschreibendem alt-Text; Klang benannt und in Text beschrieben. Im Browserbaum und mit Orca kontrolliert. |
| [1.2.1 Aufgezeichnetes Audio](https://www.w3.org/TR/WCAG22/#audio-only-and-video-only-prerecorded) | A | Erfüllt | Die vier Töne sind mit Tonhöhen, Dauer, Pausen und Zweck neben dem Player beschrieben. |
| [1.2.2 Untertitel](https://www.w3.org/TR/WCAG22/#captions-prerecorded) | A | Nicht anwendbar | Keine Videos mit Ton vorhanden. |
| [1.2.3 Beschreibung von Videos](https://www.w3.org/TR/WCAG22/#audio-description-or-media-alternative-prerecorded) | A | Nicht anwendbar | Keine Videos vorhanden. |
| [1.2.4 Live-Untertitel](https://www.w3.org/TR/WCAG22/#captions-live) | AA | Nicht anwendbar | Keine Live-Medien vorhanden. |
| [1.2.5 Audiodeskription](https://www.w3.org/TR/WCAG22/#audio-description-prerecorded) | AA | Nicht anwendbar | Keine Videos vorhanden. |
| [1.3.1 Struktur und Beziehungen](https://www.w3.org/TR/WCAG22/#info-and-relationships) | A | Erfüllt | Landmarks, Überschriften, Listen, label/for und fieldset/legend kontrolliert. Fehler werden über aria-describedby zugeordnet. |
| [1.3.2 Lesereihenfolge](https://www.w3.org/TR/WCAG22/#meaningful-sequence) | A | Erfüllt | DOM- und sichtbare Reihenfolge stimmen überein; kein CSS zur Umordnung. Überschriftennavigation mit Orca geprüft. |
| [1.3.3 Verständliche Anweisungen](https://www.w3.org/TR/WCAG22/#sensory-characteristics) | A | Erfüllt | Bedienhinweise benennen Felder und Schaltflächen; keine Anweisung setzt allein Farbe, Form oder Position voraus. |
| [1.3.4 Ausrichtung](https://www.w3.org/TR/WCAG22/#orientation) | AA | Erfüllt | 320 x 800 und 800 x 320 CSS-Pixel geprüft. Keine Ausrichtungssperre. |
| [1.3.5 Zweck persönlicher Eingaben](https://www.w3.org/TR/WCAG22/#identify-input-purpose) | AA | Erfüllt | Name und E-Mail mit autocomplete="name" bzw. "email" ausgezeichnet. |
| [1.4.1 Farbe](https://www.w3.org/TR/WCAG22/#use-of-color) | A | Erfüllt | Links sind unterstrichen; Fehler werden als Text ausgegeben. Farbe ist kein alleiniger Informationsträger. |
| [1.4.2 Automatisches Audio](https://www.w3.org/TR/WCAG22/#audio-control) | A | Nicht anwendbar | Kein automatisch startendes Audio; der Klang startet nur auf Wunsch. |
| [1.4.3 Textkontrast](https://www.w3.org/TR/WCAG22/#contrast-minimum) | AA | Erfüllt | Text 15,91:1, Links 8,79:1 und Buttons 11,46:1 gegenüber ihrem Hintergrund. Leeres Textfeld zusätzlich manuell berechnet. |
| [1.4.4 Schriftvergrößerung](https://www.w3.org/TR/WCAG22/#resize-text) | AA | Erfüllt | Root-Schriftgröße von 16 auf 32 Pixel erhöht; keine abgeschnittenen Inhalte oder verlorenen Bedienelemente, auch bei 320 Pixel Breite. |
| [1.4.5 Text in Bildern](https://www.w3.org/TR/WCAG22/#images-of-text) | AA | Nicht anwendbar | Keine Bilder mit Informationstext; die reine Bildmarke enthält keine Schrift. |
| [1.4.10 Umbruch](https://www.w3.org/TR/WCAG22/#reflow) | AA | Erfüllt | Alle Seiten bei 320 CSS-Pixel Breite ohne horizontales Scrollen. Das entspricht dem verfügbaren Layoutplatz bei 400 % Zoom eines 1280-Pixel-Fensters. |
| [1.4.11 Kontrast von Bedienelementen](https://www.w3.org/TR/WCAG22/#non-text-contrast) | AA | Erfüllt | Feldrahmen 4,48:1, Fokusumrandung 7,46:1 zu Weiß. Native Audiosteuerung unverändert; dafür greift die User-Agent-Ausnahme. |
| [1.4.12 Textabstände](https://www.w3.org/TR/WCAG22/#text-spacing) | AA | Erfüllt | Zeilenhöhe 1,5; Absatzabstand 2em; Buchstabenabstand 0,12em; Wortabstand 0,16em. Bei 320 Pixel Breite ohne Überlauf oder abgeschnittenen Text. |
| [1.4.13 Zusatzinhalte bei Hover/Fokus](https://www.w3.org/TR/WCAG22/#content-on-hover-or-focus) | AA | Nicht anwendbar | Keine eigenen Tooltips, Popovers oder auf Hover eingeblendeten Inhalte. |
| [2.1.1 Tastatur](https://www.w3.org/TR/WCAG22/#keyboard) | A | Erfüllt | Links, Kaufsimulation, Formular und Audiowiedergabe per Tastatur geprüft. |
| [2.1.2 Keine Tastaturfalle](https://www.w3.org/TR/WCAG22/#no-keyboard-trap) | A | Erfüllt | Alle fokussierbaren Bereiche mit Tab verlassen und die Reihenfolge bis zum erneuten Seitenanfang durchlaufen. |
| [2.1.4 Einzelzeichen-Kürzel](https://www.w3.org/TR/WCAG22/#character-key-shortcuts) | A | Nicht anwendbar | Keine selbst implementierten Tastenkürzel. |
| [2.2.1 Zeitbegrenzungen](https://www.w3.org/TR/WCAG22/#timing-adjustable) | A | Nicht anwendbar | Keine Sitzungs- oder Eingabezeitlimits. |
| [2.2.2 Automatische Bewegung](https://www.w3.org/TR/WCAG22/#pause-stop-hide) | A | Nicht anwendbar | Keine automatisch laufenden Animationen, Laufschriften oder Aktualisierungen. |
| [2.3.1 Blitze](https://www.w3.org/TR/WCAG22/#three-flashes-or-below-threshold) | A | Nicht anwendbar | Keine blinkenden oder blitzenden Inhalte. |
| [2.4.1 Bereiche überspringen](https://www.w3.org/TR/WCAG22/#bypass-blocks) | A | Erfüllt | Erster Tab erreicht den sichtbaren Sprunglink; Enter setzt auf jeder Seite den Fokus auf main#inhalt. |
| [2.4.2 Seitentitel](https://www.w3.org/TR/WCAG22/#page-titled) | A | Erfüllt | Alle sechs Seiten haben einen passenden, unterscheidbaren title. |
| [2.4.3 Fokusreihenfolge](https://www.w3.org/TR/WCAG22/#focus-order) | A | Erfüllt | Tab-Reihenfolge folgt der Lesereihenfolge; kein positiver tabindex. Bei Fehlern Fokus auf das erste ungültige Feld. |
| [2.4.4 Linkzweck](https://www.w3.org/TR/WCAG22/#link-purpose-in-context) | A | Erfüllt | Linktexte und unmittelbarer Satzkontext beschreiben jeweils das Ziel; Quell- und Downloadlinks sind benannt. |
| [2.4.5 Mehrere Zugangswege](https://www.w3.org/TR/WCAG22/#multiple-ways) | AA | Erfüllt | Globale Navigationsleisten und eine separate Seitenübersicht auf der Startseite. Jede Seite verlinkt auf diese Übersicht. |
| [2.4.6 Überschriften und Beschriftungen](https://www.w3.org/TR/WCAG22/#headings-and-labels) | AA | Erfüllt | Genau eine passende H1 je Seite, nachvollziehbare Unterüberschriften und benannte Eingabefelder. |
| [2.4.7 Sichtbarer Fokus](https://www.w3.org/TR/WCAG22/#focus-visible) | AA | Erfüllt | Sichtbare 3-Pixel-Umrandung bei Tastaturfokus; Sprunglink wird eingeblendet. Native Audioelemente im Browser kontrolliert. |
| [2.4.11 Fokus nicht verdeckt](https://www.w3.org/TR/WCAG22/#focus-not-obscured-minimum) | AA | Erfüllt | Kein feststehender Header, Cookie-Overlay oder Dialog. Fokussierte Elemente werden in den sichtbaren Bereich gescrollt. |
| [2.5.1 Komplexe Gesten](https://www.w3.org/TR/WCAG22/#pointer-gestures) | A | Nicht anwendbar | Keine Mehrfinger- oder Pfadgesten. |
| [2.5.2 Zeiger abbrechen](https://www.w3.org/TR/WCAG22/#pointer-cancellation) | A | Erfüllt | Aktivierung über click bzw. submit, nicht beim Drücken von Maustaste oder Touch. Loslassen außerhalb des Buttons löst keine Aktion aus. |
| [2.5.3 Sichtbare und zugängliche Namen](https://www.w3.org/TR/WCAG22/#label-in-name) | A | Erfüllt | Schaltflächen und Links beziehen ihren Namen aus dem sichtbaren Text; Formularfelder aus den zugehörigen Labels. |
| [2.5.4 Gerätebewegung](https://www.w3.org/TR/WCAG22/#motion-actuation) | A | Nicht anwendbar | Keine durch Gerätebewegung gesteuerten Funktionen. |
| [2.5.7 Ziehen](https://www.w3.org/TR/WCAG22/#dragging-movements) | AA | Nicht anwendbar | Keine eigenen Funktionen, die Ziehen erfordern; Audio kann über native Tastatursteuerung bedient werden. |
| [2.5.8 Zielgröße](https://www.w3.org/TR/WCAG22/#target-size-minimum) | AA | Erfüllt | Navigationslinks mindestens 24 Pixel hoch; Buttons mindestens 44 Pixel hoch. Textlinks im Fließtext und unveränderte native Audiosteuerung fallen unter die Ausnahmen. |
| [3.1.1 Seitensprache](https://www.w3.org/TR/WCAG22/#language-of-page) | A | Erfüllt | Alle sechs HTML-Dokumente sind mit lang="de-AT" ausgezeichnet. |
| [3.1.2 Anderssprachige Abschnitte](https://www.w3.org/TR/WCAG22/#language-of-parts) | AA | Nicht anwendbar | Keine längeren anderssprachigen Passagen; Eigennamen und gebräuchliche technische Begriffe fallen unter die Ausnahmen. |
| [3.2.1 Verhalten bei Fokus](https://www.w3.org/TR/WCAG22/#on-focus) | A | Erfüllt | Fokus allein navigiert nicht und löst keine Aktion aus; per Tab geprüft und im Code kontrolliert. |
| [3.2.2 Verhalten bei Eingabe](https://www.w3.org/TR/WCAG22/#on-input) | A | Erfüllt | Tippen löst weder Versand noch Navigation aus. Aktionen werden ausdrücklich per Schaltfläche angefordert. |
| [3.2.3 Einheitliche Navigation](https://www.w3.org/TR/WCAG22/#consistent-navigation) | AA | Erfüllt | Kopf- und Fußnavigation stehen auf allen Seiten in derselben Reihenfolge. |
| [3.2.4 Einheitliche Benennung](https://www.w3.org/TR/WCAG22/#consistent-identification) | AA | Erfüllt | Wiederkehrende Links und Funktionen haben dieselben Bezeichnungen. |
| [3.2.6 Hilfe am gleichen Ort](https://www.w3.org/TR/WCAG22/#consistent-help) | A | Erfüllt | Kontakt steht auf jeder Seite an derselben Stelle der Hauptnavigation. |
| [3.3.1 Fehler erkennen](https://www.w3.org/TR/WCAG22/#error-identification) | A | Erfüllt | Leere Felder und ungültige E-Mail geprüft. Sichtbarer Fehlertext, aria-invalid und aria-describedby am betroffenen Feld; mit Orca kontrolliert. |
| [3.3.2 Eingabehinweise](https://www.w3.org/TR/WCAG22/#labels-or-instructions) | A | Erfüllt | Alle Felder sichtbar beschriftet und als Pflichtfelder angekündigt; die Simulation wird vor dem Formular erklärt. |
| [3.3.3 Fehler korrigieren](https://www.w3.org/TR/WCAG22/#error-suggestion) | AA | Erfüllt | Fehler nennen die nötige Korrektur; bei E-Mail zusätzlich ein Beispiel. Vorhandene Eingaben bleiben bei Fehlern erhalten. |
| [3.3.4 Rechtliche oder finanzielle Vorgänge](https://www.w3.org/TR/WCAG22/#error-prevention-legal-financial-data) | AA | Nicht anwendbar | Kein echter Vertrag, keine Zahlung und keine Änderung dauerhaft gespeicherter Nutzerdaten; beide Abläufe sind ausdrücklich Simulationen. |
| [3.3.7 Wiederholte Eingaben](https://www.w3.org/TR/WCAG22/#redundant-entry) | A | Nicht anwendbar | Keine mehrstufigen Prozesse oder wiederholt angeforderten Daten. |
| [3.3.8 Authentifizierung](https://www.w3.org/TR/WCAG22/#accessible-authentication-minimum) | AA | Nicht anwendbar | Keine Anmeldung oder Authentifizierung. |
| [4.1.2 Name, Rolle und Zustand](https://www.w3.org/TR/WCAG22/#name-role-value) | A | Erfüllt | Native HTML-Elemente und ARIA-Zuordnungen im Accessibility Tree sowie mit Orca geprüft, einschließlich required und Fehlerzuständen. |
| [4.1.3 Statusmeldungen](https://www.w3.org/TR/WCAG22/#status-messages) | AA | Erfüllt | Kauf- und Formularerfolg mit role="status", Fehler mit role="alert". Die erzeugten Orca-Ausgaben wurden kontrolliert. |

### Messwerte der abschließenden Prüfung

| Seite | axe-Verstöße | Manuelle Nachprüfung |
| --- | --- | --- |
| `index.html` | 0 | Keine offenen axe-Hinweise |
| `about.html` | 0 | Keine offenen axe-Hinweise |
| `license.html` | 0 | Keine offenen axe-Hinweise |
| `privacy.html` | 0 | Keine offenen axe-Hinweise |
| `contact.html` | 0 | Kontrast des leeren Nachrichtenfeldes berechnet und geprüft |
| `legal.html` | 0 | Keine offenen axe-Hinweise |

Ausgewählte tatsächlich erzeugte Orca-Ausgaben aus den Struktur- und Ablauftests:

```text
16:38:18  Aufgaben planen mit Varnulpek
16:38:32  Zwei violette Blätter an einem geschwungenen Stiel, daneben ein orangefarbener Punkt. image
16:39:22  Bitte gib eine gültige E-Mail-Adresse ein, zum Beispiel name@example.org.
19:19:58  Kauf simuliert. Es wurde nichts bestellt oder bezahlt.
19:20:35  Nachricht simuliert. Es wurde nichts gesendet oder gespeichert.
```

Die Bestätigungen wurden über Orcas Navigation zu Live-Regionen gelesen. Vor und nach diesem Aufruf blieb der DOM-Fokus beim Kauf auf `kaufen` und beim Formular auf dem Absende-Button.

### Geprüfte Dateiinhalte

Die HTML-Dateinamen wurden auf Englisch umgestellt. Interne Links und Dokumentation wurden angepasst und auf vorhandene Zieldateien geprüft. Die Dateinamen und Prüfsummen unten beziehen sich auf diese Fassung.

Die Mediendateien wurden ohne Inhaltsänderung nach `assets/logo.svg` und `assets/sound.wav` verschoben. Die Verweise wurden angepasst und auf vorhandene Zieldateien geprüft. Die Prüfsummen berücksichtigen die neuen Pfade.

SHA-256 der veröffentlichten Website-Dateien. Damit lässt sich überprüfen, ob der Nachweis noch zum aktuellen Code gehört. Der Bericht selbst ist nicht Bestandteil der Prüfsummen.

Nachträgliche Quelltextformatierung am 4.12.2026: Einrückungen und Zeilenumbrüche vereinheitlicht. Elementstruktur, Attribute, sichtbare Texte, JavaScript-Anweisungen und CSS-Regeln wurden mit der geprüften Version verglichen und blieben unverändert. Fließtexte stehen im Quellcode jeweils ohne manuelle Zeilenumbrüche. Die folgenden Prüfsummen beziehen sich auf die formatierte Fassung.

```text
50e4e69607f88333f90103c1082d19c4999f00e2cb0c308ccd96e9be20d6e5cd  privacy.html
f3b595aee478f891125036f3a36f4b1f986f7567d2cd13c782ddc91f124fde02  legal.html
ee1ded7558bd289754a8a6c63cb6f91117272eb1cf7352e194070fb28939c774  index.html
45f7de7c0c49d9989b6557548abf071618eda8e597d82796570a9c8e0c98fcde  assets/sound.wav
6d9a9e0aee1c88d67371bf04196bc85b626007b3ce92770e09600732b61f8329  contact.html
835329c1457d7895bf8edd4688501806519fc35c1e3492adfb1be63de6a323a4  license.html
b4d0187a847e60ecc163481fdf600d3623254cb1250140e2baa8f1baa8309d4e  style.css
8785e954301aebacbd4896d501fb521bc32cd7a4517a9ef98272099e784bf3e6  about.html
62de0db980d1ec9974f171c6555d9531720b4b778d59bf31ae2647d43b7528fd  assets/logo.svg
```

### Wiederholung der wesentlichen Prüfungen

Zum lokalen Aufrufen im Projektordner `python -m http.server 8000` starten und die sechs Seiten unter `http://localhost:8000/` öffnen. Bei einer erneuten Prüfung den Browsercache leeren.

- Jede Seite mit axe DevTools prüfen und die manuellen Hinweise bearbeiten.
- Nur mit Tab, Shift+Tab, Enter und Leertaste durch die Seiten und beide Simulationen gehen. Auch Audio und Sprunglink prüfen.
- Fenster auf 320 CSS-Pixel Breite stellen, Schriftgröße auf 200 % erhöhen und die genannten Textabstände anwenden. Lesen, Scrollen und Bedienen müssen weiterhin möglich sein.
- Mit einem Screenreader Überschriften, Bildalternative, Labels, Pflichtfelder, Fehler und Bestätigungen prüfen. Beispielablauf: leer absenden, Name und Nachricht ergänzen, E-Mail `ungueltig` eingeben, danach auf `test@example.org` korrigieren und erneut absenden.

Rückmeldungen zu Barrieren: e12424774@student.tuwien.ac.at.
