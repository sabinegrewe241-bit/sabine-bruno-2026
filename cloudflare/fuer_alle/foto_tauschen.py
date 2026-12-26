#!/usr/bin/env python3
"""Tauscht das Marsa-Alam-Foto im Brief (nur Fassung for-friend; for-all hat den Reiseteil nicht).

Aufruf im Ordner des Briefrepos sabine-bruno-2026:  python3 cloudflare/fuer_alle/foto_tauschen.py
Ersetzt IMAGES.egy in weihnachten-2026/index.html durch foto_marsa_alam.jpg (Sabines eigenes Foto, 21.12./22.12.2026)
und die Bildzeile "KI-Illustration · eigenes Foto folgt" (de, en, es, no) durch "Unser eigenes Foto" usw.
Danach das Ergebnis ins Briefrepo übernehmen (siehe cloudflare/doku_fuer_alle/LIESMICH.md).
"""
import base64, pathlib, re

HIER = pathlib.Path(__file__).resolve().parent
p = pathlib.Path("weihnachten-2026/index.html")
s = p.read_text(encoding="utf-8")
neu = 'IMAGES.egy="data:image/jpeg;base64,' + base64.b64encode((HIER / "foto_marsa_alam.jpg").read_bytes()).decode() + '"'
s, n = re.subn(r'IMAGES\.egy="data:image/jpeg;base64,[A-Za-z0-9+/=]+"', lambda m: neu, s)
assert n == 1
for alt, new in [("KI-Illustration · eigenes Foto folgt", "Unser eigenes Foto"),
                 ("AI illustration · our own photo to follow", "Our own photo"),
                 ("Ilustración de IA · nuestra foto llegará después", "Nuestra foto"),
                 ("KI-illustrasjon · vårt eget foto kommer senere", "Vårt eget foto")]:
    assert s.count(alt) == 1, alt
    s = s.replace(alt, new)
p.write_text(s, encoding="utf-8")
print("Foto und Bildzeilen getauscht")
