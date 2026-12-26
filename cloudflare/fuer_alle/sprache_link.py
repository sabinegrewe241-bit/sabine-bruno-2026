#!/usr/bin/env python3
"""Sprache per Link festlegen, nur Fassung für Freunde (Variable FA_S, läuft nach hinweis_ton.py).

Link mit ?lang=en (oder de, es, no) zeigt diese Sprache, egal wie das Handy eingestellt ist. Die Fassung für alle hat das schon und bleibt unverändert.
Die Weiterleitungsseiten geben den Zusatz weiter. Ohne Zusatz gilt wie bisher die Handysprache.
"""
import pathlib

d = pathlib.Path("cloudflare-dist/weihnachten-2026")
p = d / "index.html"
s = p.read_text(encoding="utf-8")
ALT = "function preferredLetterLanguage(){"
NEU = ALT + "try{var q=(new URLSearchParams(location.search).get('lang')||'').toLowerCase();if(q==='nb')q='no';if(['de','en','es','no'].indexOf(q)>-1)return q;}catch(e){}"
assert s.count(ALT) == 1
p.write_text(s.replace(ALT, NEU), encoding="utf-8")
print("sprache_link index")
for f in ("christmasletter.html", "2026.html"):
    q = d / f
    t = q.read_text(encoding="utf-8")
    A = 'location.replace("https://privat-21s.pages.dev/weihnachten-2026/");'
    if A in t:
        q.write_text(t.replace(A, 'location.replace("https://privat-21s.pages.dev/weihnachten-2026/"+location.search);'), encoding="utf-8")
        print("sprache_link", f)
