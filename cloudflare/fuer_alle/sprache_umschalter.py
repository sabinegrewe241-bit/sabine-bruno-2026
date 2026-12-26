#!/usr/bin/env python3
"""Dezente Sprachumschaltung oben links im Video (Variable FA_L, läuft nach sprache_link.py).

Fassung für Freunde: DE EN ES NO. Fassung für alle: DE EN ES AR. Ein Tippen schaltet um, kein Pulldown, kein Rahmen.
Nutzt die vorhandene Umschaltung des Briefs (lang = Code, render()).
"""
import pathlib

CSS = ('<style id="sprumschalter">#sprUm{position:absolute;z-index:7;top:max(14px,env(safe-area-inset-top));left:max(11px,env(safe-area-inset-left));display:flex;gap:2px;font:600 12px/1 system-ui,sans-serif;letter-spacing:.08em;direction:ltr}'
       '#sprUm button{all:unset;cursor:pointer;color:#fff;opacity:.6;padding:10px 7px;text-shadow:0 1px 5px #06141c;-webkit-tap-highlight-color:transparent}'
       '#sprUm button[aria-pressed=true]{opacity:1;box-shadow:inset 0 -2px 0 #fff}'
       '.v20-stage:is(:fullscreen,.v23-expanded) #sprUm{left:max(18px,env(safe-area-inset-left))}</style>')


def js(codes):
    return ('<script id="sprumschalter-js">(function(){var C=' + codes + ';var st=document.querySelector(".v20-stage");if(!st)return;'
            'var d=document.createElement("div");d.id="sprUm";d.setAttribute("role","group");d.setAttribute("aria-label","Language");'
            'function mark(){var cur=(typeof lang!=="undefined")?lang:"";Array.prototype.forEach.call(d.children,function(b){b.setAttribute("aria-pressed",b.dataset.l===cur?"true":"false")})}'
            'C.forEach(function(c){var b=document.createElement("button");b.type="button";b.dataset.l=c;b.textContent=c.toUpperCase();'
            'b.addEventListener("click",function(){lang=c;render();mark()});d.appendChild(b)});'
            'st.appendChild(d);mark()})();</script>')


for n, codes in (("weihnachten-2026", '["de","en","es","no"]'), ("for-all", '["de","en","es","ar"]')):
    p = pathlib.Path("cloudflare-dist") / n / "index.html"
    s = p.read_text(encoding="utf-8")
    assert s.count("</body>") == 1 and "sprumschalter" not in s, n
    s = s.replace("</head>", CSS + "</head>", 1).replace("</body>", js(codes) + "</body>")
    p.write_text(s, encoding="utf-8")
    print("sprache_umschalter", n)
