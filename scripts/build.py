#!/usr/bin/env python3
"""Buildless static site generator: Python standard library only."""
from pathlib import Path
from html import escape
import re, shutil
ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / 'dist'
PAGES = {
 'index': ('Taktvio – Dein Fokus. Dein Rhythmus.', 'Deine Zeit für das Wesentliche: Entdecke das Taktvio-Produktkonzept, teste den Fokustimer und probiere den Demo-Webshop aus.', '', ''),
 'ueber-uns': ('Über uns & unsere Marken', 'Ein fiktives Wiener Software-Studio, ein klarer Gedanke und drei eigenständige Markenentwürfe: Wort, Bild und Klang.', 'Das Studio hinter der Idee', 'Ein eigener Takt.\nEin klares Zeichen.'),
 'lizenz': ('Lizenz & Nutzungsrechte', 'Nutzungsrechte, vorbehaltene Rechte, Updates, Rücktritt und angemessene Haftungsbeschränkungen für das Taktvio-Produktkonzept.', 'Klare Rechte. Guter Fokus.', 'Deine Software.\nDeine Nutzungsrechte.'),
 'datenschutz': ('Datenschutzerklärung', 'Was diese Projektwebsite tatsächlich verarbeitet: GitHub Pages, lokaler Speicher, Kontakt-Demo und deine Datenschutzrechte.', 'Deine Daten verdienen Klarheit', 'Datenschutz,\nverständlich erklärt.'),
 'kontakt': ('Kontakt', 'Kontaktiere Alois Zimmermann zum Taktvio-Studienprojekt oder teste das Kontaktformular ohne Datenversand.', 'Wir hören zu', 'Lass uns ins\nGespräch kommen.'),
 'impressum': ('Impressum & Offenlegung', 'Betreiber, Medieninhaber, Projektanschrift und Einordnung des fiktiven Taktvio-Webshops gemäß österreichischen Informationspflichten.', 'Wer hinter dieser Website steht', 'Impressum &\nOffenlegung.'),
 'warenkorb': ('Dein Demo-Warenkorb', 'Wähle deine Taktvio-Lizenz und probiere den Bestellprozess aus. Keine echte Zahlung und kein Vertrag.', 'Ein Schritt zu deinem Rhythmus', 'Dein Demo-Warenkorb.'),
 'medien': ('Medien & Urheberrecht', 'Herkunft, Lizenzen und Nutzungsrechte aller Grafiken, Klänge, Schriften, Texte und Programmbestandteile dieser Website.', 'Sorgfältig gemacht. Offen dokumentiert.', 'Ideen mit Herkunft.\nMedien mit Rechten.'),
 'barrierefreiheit': ('Barrierefreiheitserklärung', 'Barrierefreie Bedienung, Prüfmethoden und Kontakt für Hindernisse auf der Taktvio-Projektwebsite nach WCAG 2.2 AA.', 'Für unterschiedliche Menschen', 'Guter Fokus\nkennt keine Hürden.'),
 'projektdokumentation': ('Projektdokumentation', 'Die Zuordnung zu Aufgaben 0 bis 6, Quellen, Markenrecherche, technische Umsetzung und nachvollziehbare Prüfungen.', 'Praxisbeispiel · 280.A69-2026W', 'Das Projekt.\nNachvollziehbar gemacht.'),
 '404': ('Seite nicht gefunden', 'Diese Seite existiert nicht. Zurück zur Taktvio-Startseite oder zu den Kontaktmöglichkeiten.', 'Hier geht es anders weiter', 'Kurz den Faden verloren?')
}
CUSTOM = {'index', 'kontakt', 'warenkorb', '404'}
NAV = [('index.html#produkt','Produkt'),('index.html#ablauf','So funktioniert’s'),('index.html#preise','Preise'),('ueber-uns.html','Über uns')]
def nav_link(url, label, key):
 current = ' aria-current="page"' if url == key+'.html' else ''
 return f'<a href="{url}"{current}>{label}</a>'
def layout(key, body):
 title, description, eyebrow, heading = PAGES[key]
 meta_title = title if key=='index' else title+' | Taktvio'
 intro = '' if key=='index' else f'''<div class="wrap"><div class="page-intro"><nav class="breadcrumbs" aria-label="Brotkrumennavigation"><a href="index.html">Startseite</a><span aria-hidden="true">/</span><span aria-current="page">{escape(title)}</span></nav><p class="eyebrow">{escape(eyebrow)}</p><h1>{escape(heading).replace(chr(10), '<br>')}</h1><p class="lead">{escape(description)}</p></div></div>'''
 if key not in CUSTOM:
  headings = re.findall(r'<(?:section|div) id="([^"]+)"[^>]*>\s*<h2>(.*?)</h2>', body, re.S)
  toc = ''.join(f'<a href="#{id}">{re.sub("<[^>]+>", "", label)}</a>' for id,label in headings)
  body = f'<div class="wrap content-layout"><nav class="toc" aria-label="Auf dieser Seite"><p>Auf dieser Seite</p>{toc}</nav><article class="prose" aria-label="{escape(title)}">{body}</article></div>'
 elif key != 'index': body = f'<div class="wrap">{body}</div>'
 return f'''<!doctype html>
<html lang="de-AT"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="light"><meta name="theme-color" content="#5140b0"><meta name="description" content="{escape(description)}"><meta name="referrer" content="strict-origin-when-cross-origin"><meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; font-src 'self'; img-src 'self'; media-src 'self'; connect-src 'none'; object-src 'none'; base-uri 'self'; form-action 'none'"><meta property="og:title" content="{escape(meta_title)}"><meta property="og:description" content="{escape(description)}"><meta property="og:type" content="website"><title>{escape(meta_title)}</title><link rel="icon" type="image/svg+xml" href="assets/favicon.svg"><link rel="stylesheet" href="style.css"><link rel="preload" href="assets/fonts/manrope-variable.woff2" as="font" type="font/woff2" crossorigin><script src="app.js" defer></script></head>
<body><a class="skip-link" href="#main">Zum Inhalt springen</a><aside class="project-bar" aria-label="Hinweis zum Studienprojekt">Studienprojekt · Fiktiver Webshop · Kein echter Verkauf <a href="projektdokumentation.html">Zum Projekt</a></aside>
<header class="header"><nav class="nav wrap" aria-label="Hauptnavigation"><a class="brand" href="index.html" aria-label="Taktvio – Startseite"><img src="assets/zeichen.svg" alt="" width="43" height="43">taktvio<small>Fokus findet seinen Takt.</small></a><div class="nav-links" id="nav-links">{''.join(nav_link(url,label,key) for url,label in NAV)}</div><div class="nav-right"><a class="cart-link" href="warenkorb.html" aria-label="Demo-Warenkorb, leer"{(' aria-current="page"' if key=='warenkorb' else '')}><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M5 7h14l1 14H4L5 7ZM8 8V6a4 4 0 0 1 8 0v2"/></svg><span class="cart-label">Warenkorb</span><span class="cart-count" data-cart-count aria-hidden="true">0</span></a><button class="mobile-toggle" id="nav-toggle" aria-controls="nav-links" aria-expanded="false" type="button">Menü</button></div></nav></header>
<main id="main" tabindex="-1">{intro}{body}</main>
<footer class="footer"><div class="wrap"><div class="footer-grid"><div class="footer-intro"><a class="brand" href="index.html" aria-label="Taktvio – Startseite"><img src="assets/zeichen.svg" alt="" width="43" height="43">taktvio</a><p>Weniger Rauschen.<br>Mehr Raum für deine Ideen.</p><p>Ein Software-Konzept aus Wien.<br>Ein Studienprojekt von Alois Zimmermann.</p></div><div><h2>Entdecken</h2><ul><li><a href="index.html#produkt">Das Produkt</a></li><li><a href="index.html#preise">Lizenzen &amp; Preise</a></li><li><a href="ueber-uns.html">Über uns &amp; Marken</a></li><li><a href="kontakt.html">Kontakt</a></li></ul></div><div><h2>Gut zu wissen</h2><ul><li><a href="lizenz.html">Lizenzbedingungen</a></li><li><a href="datenschutz.html">Datenschutz</a></li><li><button class="link-button" type="button" data-privacy-open>Datenschutz einstellen</button></li><li><a href="impressum.html">Impressum</a></li></ul></div><div><h2>Mitgedacht</h2><ul><li><a href="barrierefreiheit.html">Barrierefreiheit</a></li><li><a href="medien.html">Medien &amp; Urheberrecht</a></li><li><a href="projektdokumentation.html">Projektdokumentation</a></li><li><a href="https://github.com/AttractiveToad/taktvio-webshop">Quellcode auf GitHub</a></li></ul></div></div><div class="footer-bottom"><p>© 2026 Alois Zimmermann · Taktvio ist ein fiktives Unternehmen.</p><p>Mit klarem Kopf gestaltet. Ohne Werbetracking.</p></div></div></footer>
<dialog id="privacy-dialog" aria-labelledby="privacy-title" aria-describedby="privacy-intro"><h2 id="privacy-title">Deine Datenschutzauswahl</h2><p id="privacy-intro">Keine Werbung, kein externes Tracking. Die optionale Statistik zeigt nur eine lokale Demonstration.</p><p class="small"><strong>Erforderlich:</strong> Deine ausgewählte Lizenz bleibt während der Browser-Sitzung im Warenkorb. Eine gespeicherte Datenschutzauswahl gilt bis zu 180 Tage.</p><label class="checkbox-label"><input id="privacy-analytics" type="checkbox"><span>Optionale Demo-Statistik aktivieren<br><span class="small">Zählt Aktionen nur im Arbeitsspeicher dieser Seite. Kein Versand, keine Kennung.</span></span></label><p id="privacy-status" class="small"></p><div class="actions"><button class="btn secondary" id="privacy-reject" type="button">Alles Optionale ablehnen</button><button class="btn" id="privacy-save" type="button">Auswahl speichern</button></div><div class="actions"><button class="link-button" id="privacy-clear" type="button">Gespeicherte Auswahl löschen</button><button class="link-button" id="privacy-close" type="button">Schließen</button></div><p id="privacy-storage-message" class="storage-status" role="status"></p><p class="small" style="margin-top:20px;margin-bottom:0"><a href="datenschutz.html">Zur vollständigen Datenschutzerklärung</a></p></dialog>
<div id="site-status" class="site-status" role="status" aria-live="polite" aria-atomic="true"></div></body></html>'''

def build():
 DIST.mkdir(exist_ok=True)
 for key in PAGES:
  source = ROOT/'src/pages'/f'{key}.html'
  (DIST/f'{key}.html').write_text(layout(key,source.read_text()), encoding='utf-8')
 for name in ('style.css', 'app.js'): shutil.copy2(ROOT/'src'/name,DIST/name)
 shutil.copytree(ROOT/'assets',DIST/'assets',dirs_exist_ok=True)
 (DIST/'.nojekyll').touch()
 (DIST/'robots.txt').write_text('User-agent: *\nDisallow: /\n')
 print(f'{len(PAGES)} statische Seiten erstellt in {DIST}')
if __name__=='__main__': build()
