#!/usr/bin/env python3
"""Packt die Dateien dieses Ordners zum Cloudflare-Paket (FA_1..FA_n) und druckt den Bau-Befehl.

Aufruf:  python3 paket.py [Ausgabeordner] [--mit-paeckchen]      (Standard: ./paket_ausgabe)
--mit-paeckchen nimmt FA_P (Päckchen-Einstieg) dazu. Erst verwenden, wenn Sabine „Veröffentlichen“ gesagt hat.
Schreibt: FA_1.txt .. FA_n.txt (je 4400 Zeichen), FA_X.txt, FA_Y.txt, FA_Z.txt, FA_V.txt, FA_W.txt, FA_S.txt, FA_L.txt, BAUBEFEHL.txt, PRUEFSUMMEN.txt
Danach in Cloudflare (Werkzeug execute, siehe cloudflare/doku_fuer_alle/VORGEHEN.md):
 Variablen setzen, Bau-Befehl setzen, Bau auslösen. Nie von Hand abtippen: Stücke mit der Prüfsumme je Stück vergleichen.
"""
import base64, hashlib, io, pathlib, sys, tarfile

HIER = pathlib.Path(__file__).resolve().parent
DATEIEN = ["alles.py", "bauen.py", "slim.py", "lauf.js", "texte.json", "paeckchen.png"]
STUECK = 4400


def sha(b):
    return hashlib.sha256(b).hexdigest()


def main():
    mit_p = "--mit-paeckchen" in sys.argv
    argv = [a for a in sys.argv[1:] if not a.startswith("--")]
    ziel = pathlib.Path(argv[0]) if argv else HIER / "paket_ausgabe"
    ziel.mkdir(exist_ok=True)
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode="w:xz", preset=9) as t:
        for n in DATEIEN:
            d = (HIER / n).read_bytes()
            ti = tarfile.TarInfo(n); ti.size = len(d); ti.mtime = 0; ti.mode = 0o644
            t.addfile(ti, io.BytesIO(d))
    roh = buf.getvalue()
    b64 = base64.b64encode(roh).decode()
    teile = [b64[i:i + STUECK] for i in range(0, len(b64), STUECK)]
    pruef = [f"Paket (entpackt als Bytes) sha256: {sha(roh)}", f"Stuecke: {len(teile)}"]
    for i, t in enumerate(teile, 1):
        (ziel / f"FA_{i}.txt").write_text(t)
        pruef.append(f"FA_{i}: {len(t)} Zeichen, sha256 {sha(t.encode())[:16]}")
    for name, quelle in (("FA_X", "entschlacken.py"), ("FA_Y", "vollbild.py"), ("FA_Z", "querformat.py"),
                          ("FA_V", "kein_weiss.py"), ("FA_W", "hinweis_ton.py"), ("FA_S", "sprache_link.py"),
                          ("FA_L", "sprache_umschalter.py")) + ((("FA_P", "paeckchen_start.py"),) if mit_p else ()):
        d = (HIER / quelle).read_bytes()
        (ziel / f"{name}.txt").write_bytes(d)
        pruef.append(f"{name} = {quelle}: {len(d)} Bytes, sha256 {sha(d)[:16]}")
    folge = "+".join(f"os.environ['FA_{i}']" for i in range(1, len(teile) + 1))
    befehl = ("python3 cloudflare/build.py && python3 -c \"import os,base64,io,tarfile,hashlib;"
              f"b=''.join(os.environ['FA_'+str(i)] for i in range(1,{len(teile) + 1}));"
              f"d=base64.b64decode(b);assert hashlib.sha256(d).hexdigest()=='{sha(roh)}';"
              "tarfile.open(fileobj=io.BytesIO(d)).extractall('/tmp/fa')\" "
              "&& python3 /tmp/fa/alles.py "
              "&& python3 -c \"import os;exec(os.environ['FA_X'])\" "
              "&& python3 -c \"import os;exec(os.environ['FA_Y'])\" "
              "&& python3 -c \"import os;exec(os.environ['FA_Z'])\" "
              "&& python3 -c \"import os;exec(os.environ['FA_V'])\" "
              "&& python3 -c \"import os;exec(os.environ['FA_W'])\" "
              "&& python3 -c \"import os;exec(os.environ['FA_S'])\" "
              "&& python3 -c \"import os;exec(os.environ['FA_L'])\"")
    if mit_p:
        befehl += " && python3 -c \"import os;exec(os.environ['FA_P'])\" cloudflare-dist"
    (ziel / "BAUBEFEHL.txt").write_text(befehl + "\n")
    (ziel / "PRUEFSUMMEN.txt").write_text("\n".join(pruef) + "\n")
    print("\n".join(pruef)); print(); print(befehl)


if __name__ == "__main__":
    main()
