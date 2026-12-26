#!/usr/bin/env python3
"""Handy im Querformat: Schlussteil (2027 + Feuerwerk) passt auf den Bildschirm.

Fehler vorher: Der Schlussteil (#v14Final) war im Querformat mindestens 640 Pixel hoch, ein Handy zeigt dort nur 340 bis 430.
Am Seitenende sah man nur die untere Hälfte: die 2027 war abgeschnitten, das Feuerwerk (obere Hälfte) lag außerhalb.
Lösung: im Querformat (Bildschirm höchstens 500 Pixel hoch) ist der Schlussteil so hoch wie der Bildschirm abzüglich der Fußzeile darunter (122 Pixel), Schrift und Abstände richten sich nach der Bildschirmhöhe. Der Schlussteil ist dann am Seitenende ganz sichtbar.
Läuft im Cloudflare-Bau nach vollbild.py (Umgebungsvariable FA_Z), für beide Fassungen. Hochformat und Computer bleiben unverändert.
"""
import pathlib

CSS = ("<style id=\"querformat\">@media (orientation:landscape) and (max-height:500px){"
       "#v14Final.v14-final{min-height:calc(100vh - 122px)!important;min-height:calc(100svh - 122px)!important;align-items:center!important}"
       "#v14Final .v14-final-copy{padding:6px 24px!important;max-width:min(88vw,70ch)!important}"
       "#v14Final .v14-final-kicker{display:none!important}"
       "#v14Final h2{margin:0!important;font-size:clamp(16px,5.5vh,22px)!important;line-height:1.15!important}"
       "#v14Final .v14-year{font-size:clamp(48px,22vh,104px)!important;margin:0!important;line-height:.95!important}"
       "#v14Final #finalWish{margin:2px auto 4px!important;font-size:clamp(11px,4vh,15px)!important;line-height:1.25!important}"
       "#v14Final .v14-final-names{font-size:12px!important}"
       "#v14Final #v24MusicEnd{margin-top:2px!important}"
       "}</style>")


def main():
    for n in ("weihnachten-2026", "for-all"):
        p = pathlib.Path("cloudflare-dist") / n / "index.html"
        s = p.read_text(encoding="utf-8")
        assert s.count("</head>") == 1 and 'id="querformat"' not in s
        p.write_text(s.replace("</head>", CSS + "</head>", 1), encoding="utf-8")
        print("querformat", n)


if __name__ == "__main__":
    main()
