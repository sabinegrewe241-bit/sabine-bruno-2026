#!/usr/bin/env python3
"""Fassung für alle (Variable FA_T, läuft nach FA_P): Überraschungs-Karte ohne "für euch" (Texte aus texte.json) und mehrsprachige WhatsApp-Vorschau in gruss.html."""
import pathlib
p = pathlib.Path("cloudflare-dist/for-all/index.html")
s = p.read_text(encoding="utf-8")
for alt, neu in (("Eine Weihnachtsgeschichte für euch", "Eine Weihnachtsgeschichte"),
                 ("A Christmas story for you", "A Christmas story"),
                 ("Un cuento de Navidad para vosotros", "Un cuento de Navidad"),
                 ("En julefortelling til dere", "En julefortelling")):
    assert alt in s, alt
    s = s.replace(alt, neu)
p.write_text(s, encoding="utf-8")
print("Überraschungs-Text gekürzt")
g = pathlib.Path("cloudflare-dist/for-all/gruss.html")
t = g.read_text(encoding="utf-8")
for alt, neu in (("Sabine &amp; Bruno · Jahresgruß 2026", "Sabine &amp; Bruno · Greeting 2026"),
                 ("Ein Gruß zum Auspacken", "Ein Gruß · A greeting · Un saludo · \u062a\u062d\u064a\u0629")):
    assert alt in t, alt
    t = t.replace(alt, neu)
g.write_text(t, encoding="utf-8")
print("Vorschau mehrsprachig")
