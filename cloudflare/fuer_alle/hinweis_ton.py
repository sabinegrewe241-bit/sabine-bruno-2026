#!/usr/bin/env python3
"""Pulsierender Lautsprecher-Knopf beim Start (beide Fassungen). Läuft im Cloudflare-Bau nach kein_weiss.py (Variable FA_W).

Chrome erlaubt Ton erst nach einem Tippen. Der Knopf pulsiert nach 1 s, bis zum ersten Tippen oder höchstens 20 s. Kein Text.
"""
import pathlib

CODE = '''<style id="tonhinweis">@keyframes tonPuls{0%{box-shadow:0 0 0 0 rgba(255,255,255,.9)}100%{box-shadow:0 0 0 16px rgba(255,255,255,0)}}#v22Music.tonPuls{animation:tonPuls 1.2s ease-out infinite}</style><script id="tonhinweis-js">(function(){var done=false;function weg(){if(done)return;done=true;var m=document.getElementById("v22Music");if(m)m.classList.remove("tonPuls")}document.addEventListener("pointerup",function(e){if(e.isTrusted)weg()},{capture:true});document.addEventListener("touchend",function(e){if(e.isTrusted)weg()},{capture:true});setTimeout(function(){if(done)return;var m=document.getElementById("v22Music");if(m)m.classList.add("tonPuls");setTimeout(weg,20000)},1200)})();</script>'''
for n in ("weihnachten-2026", "for-all"):
    p = pathlib.Path("cloudflare-dist") / n / "index.html"
    s = p.read_text(encoding="utf-8")
    assert s.count("</body>") == 1 and "tonhinweis" not in s, n
    p.write_text(s.replace("</body>", CODE + "</body>"), encoding="utf-8")
    print("hinweis_ton", n)
