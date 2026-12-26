#!/usr/bin/env python3
"""Kein weißer Blitz vor dem Video (beide Fassungen). Läuft im Cloudflare-Bau nach querformat.py (Variable FA_V).

Vorher (slim.py): die ganze Seite war bis zum Aufbau unsichtbar (html.pre{opacity:0}), der Browser zeigte dabei sein Weiß, dann sprang das Video herein.
Jetzt: Hintergrund von Anfang an dunkelblau wie das Video, nur der Inhalt blendet weich ein.
"""
import pathlib

ALT = '<style id="pre-hide">html.pre{opacity:0;background:#0d2a35}html{transition:opacity .3s ease}</style>'
NEU = '<style id="pre-hide">html{background:#0d2a35}html.pre body{opacity:0}body{transition:opacity .35s ease}</style>'
for n in ("weihnachten-2026", "for-all"):
    p = pathlib.Path("cloudflare-dist") / n / "index.html"
    s = p.read_text(encoding="utf-8")
    assert s.count(ALT) == 1, n
    p.write_text(s.replace(ALT, NEU), encoding="utf-8")
    print("kein_weiss", n)

# Weiterleitungsseiten (Link aus WhatsApp führt zuerst dorthin): sonst ein weißer Blitz vor dem Brief
DUNKEL = '<style id="dunkel">html,body{background:#0d2a35;margin:0}a{color:#0d2a35}</style>'
for f in ("weihnachten-2026/christmasletter.html", "for-all/gruss.html", "weihnachten-2026/2026.html"):
    p = pathlib.Path("cloudflare-dist") / f
    if not p.exists():
        continue
    s = p.read_text(encoding="utf-8")
    if 'id="dunkel"' in s or "</head>" not in s:
        continue
    # Stil GANZ OBEN im Kopf, vor dem Weiterleitungs-Skript, sonst zeigt der Browser Weiß
    k = s.index("<head>") + len("<head>")
    p.write_text(s[:k] + DUNKEL + s[k:], encoding="utf-8")
    print("dunkel", f)

# Symbole mittig im Kreis (Lautsprecher, Vollbild): Vollbild war ein Textzeichen, saß zu tief; Lautsprecher saß links
def svg(inner, vb):
    return ("url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='" + vb
            + "' fill='none' stroke='white' stroke-width='1.6' stroke-linecap='round' stroke-linejoin='round'%3E" + inner + "%3C/svg%3E\")")
AUS = svg("%3Cpath d='M11 5 6.5 9H3v6h3.5l4.5 4z'/%3E%3Cpath d='M15.5 9.5l5 5M20.5 9.5l-5 5'/%3E", "-0.25 0 24 24")
AN = svg("%3Cpath d='M11 5 6.5 9H3v6h3.5l4.5 4z'/%3E%3Cpath d='M15 9a4 4 0 0 1 0 6M17.5 6.5a8 8 0 0 1 0 11'/%3E", "-0.8 0 24 24")
VOLL = svg("%3Cpath d='M4 9V4h5M15 4h5v5M20 15v5h-5M9 20H4v-5'/%3E", "0 0 24 24")
MITTE = ('<style id="mitte">'
         '.v44-mobile .v20-stage #v22Music,.v44-mobile .v20-stage #v23Full{display:flex!important;align-items:center!important;justify-content:center!important;line-height:0}'
         '.v44-mobile .v20-stage #v22Music::after,.v44-mobile .v20-stage #v23Full::after{content:""!important;display:block;width:24px;height:24px;font-size:0!important;background-repeat:no-repeat!important;background-position:center!important;background-size:contain!important}'
         '.v44-mobile .v20-stage #v22Music::after{background-image:' + AUS + '!important}'
         '.v44-mobile .v20-stage #v22Music[aria-pressed="true"]::after{background-image:' + AN + '!important}'
         '.v44-mobile .v20-stage #v23Full::after{background-image:' + VOLL + '!important}'
         '</style>')
for n in ("weihnachten-2026", "for-all"):
    p = pathlib.Path("cloudflare-dist") / n / "index.html"
    s = p.read_text(encoding="utf-8")
    if 'id="mitte"' in s:
        continue
    p.write_text(s.replace("</head>", MITTE + "</head>", 1), encoding="utf-8")
    print("mitte", n)
