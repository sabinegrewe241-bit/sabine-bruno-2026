#!/usr/bin/env python3
"""Macht die gebauten Briefe schnell und ruhig (läuft im Cloudflare-Build).

1. Große Bilder und Musik wandern aus der HTML-Datei in eigene Dateien (assets/),
   damit der Text sofort erscheint und alles zwischengespeichert wird.
2. Die Seite wird erst gezeigt, wenn das Layout fertig ist (kein Springen).
3. Vollbild legt die Seite selbst über den Bildschirm (keine Browser-Adresseinblendung).
Gilt für beide Fassungen: weihnachten-2026 (for-friend) und for-all.
"""
import base64, hashlib, pathlib, re

EXT = {"image/webp": "webp", "image/jpeg": "jpg", "audio/mpeg": "mp3"}
PRE = ('<style id="pre-hide">html.pre{opacity:0;background:#0d2a35}html{transition:opacity .3s ease}</style>'
       '<script>document.documentElement.classList.add("pre");'
       '(function(){var d=0;function go(){if(d)return;d=1;window.__rev=performance.now();document.documentElement.classList.remove("pre")}'
       'window.__pre=go;setTimeout(go,4500);'
       'document.addEventListener("DOMContentLoaded",function(){var f=document.fonts&&document.fonts.ready?document.fonts.ready:Promise.resolve();'
       'f.then(function(){requestAnimationFrame(function(){requestAnimationFrame(go)})})})})();</script>')


def slim(out: pathlib.Path, name: str):
    d = out / name
    p = d / "index.html"
    s = p.read_text(encoding="utf-8")
    (d / "assets").mkdir(exist_ok=True)

    def sub(m):
        mime, data = m.group(1), m.group(2)
        if mime not in EXT or len(data) < 2000:
            return m.group(0)
        raw = base64.b64decode(data)
        fname = hashlib.sha1(raw).hexdigest()[:12] + "." + EXT[mime]
        (d / "assets" / fname).write_bytes(raw)
        return f"/{name}/assets/{fname}"

    s2 = re.sub(r"data:([a-z/+0-9.-]+);base64,([A-Za-z0-9+/=]+)", sub, s)
    assert s2.count("<head>") == 1
    s2 = s2.replace("<head>", "<head>" + PRE, 1)
    assert s2.count("await v23Stage.requestFullscreen();") == 1
    s2 = s2.replace("await v23Stage.requestFullscreen();", "throw 0;")
    p.write_text(s2, encoding="utf-8")
    print(f"slim {name}: {len(s)} -> {len(s2)} bytes; {len(list((d / 'assets').iterdir()))} Dateien")


def headers(out: pathlib.Path, names):
    text = "/*\n  X-Robots-Tag: noindex, nofollow\n"
    for n in names:
        text += f"/{n}/assets/*\n  Cache-Control: public, max-age=31536000, immutable\n"
        for ext in ("mp4", "jpg", "png"):
            text += f"/{n}/*.{ext}\n  Cache-Control: public, max-age=86400\n"
    (out / "_headers").write_text(text, encoding="utf-8")
