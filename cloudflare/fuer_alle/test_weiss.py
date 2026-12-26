#!/usr/bin/env python3
"""Prüft, ob beim Seitenstart irgendwo Weiß aufblitzt (Handy-Chrome, gebremstes Netz, langsame CPU).

Aufruf: python3 test_weiss.py <Ordner mit gebauter Seite> <Pfad> [<Pfad> ...]
Beispiel: python3 test_weiss.py cloudflare-dist /weihnachten-2026/ /for-all/
Weiterleitungsseiten müssen im Testordner auf einen relativen Pfad zeigen (lokaler Server), sonst bleibt der Test auf der Weiterleitung hängen.
Ergebnis: Helligkeit der Bildfolge. Nur das allererste Bild (vor dem Laden, leere Seite) darf weiß sein; danach nie mehr.
Braucht: playwright, Pillow, google-chrome.
"""
import base64, io, subprocess, sys, time
from PIL import Image
from playwright.sync_api import sync_playwright

ordner, pfade = sys.argv[1], sys.argv[2:]
srv = subprocess.Popen([sys.executable, "-m", "http.server", "8811", "-d", ordner], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1)
fehler = 0
try:
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        for pfad in pfade:
            ctx = b.new_context(viewport={"width": 390, "height": 780}, is_mobile=True, has_touch=True, locale="de-DE")
            pg = ctx.new_page(); cdp = ctx.new_cdp_session(pg)
            cdp.send("Network.enable")
            cdp.send("Network.emulateNetworkConditions", {"offline": False, "latency": 150, "downloadThroughput": 250 * 1024, "uploadThroughput": 100 * 1024})
            cdp.send("Emulation.setCPUThrottlingRate", {"rate": 4})
            frames = []
            cdp.on("Page.screencastFrame", lambda e: (frames.append((time.time(), base64.b64decode(e["data"]))), cdp.send("Page.screencastFrameAck", {"sessionId": e["sessionId"]})))
            cdp.send("Page.startScreencast", {"format": "jpeg", "quality": 40, "everyNthFrame": 1})
            t0 = time.time(); pg.goto("http://localhost:8811" + pfad, wait_until="commit"); pg.wait_for_timeout(6000)
            hell = []
            for i, (ts, d) in enumerate(frames):
                px = Image.open(io.BytesIO(d)).convert("RGB").resize((1, 1)).getpixel((0, 0))
                if i > 0 and min(px) > 200:
                    hell.append((round(ts - t0, 2), px))
            print(pfad, "Bilder:", len(frames), "WEISS nach dem ersten Bild:" if hell else "kein Weiß", hell[:5])
            fehler += bool(hell)
        b.close()
finally:
    srv.terminate()
sys.exit(1 if fehler else 0)
