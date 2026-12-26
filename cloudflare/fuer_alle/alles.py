#!/usr/bin/env python3
"""Zusatzschritt im Cloudflare-Build: Fassung for-all bauen und beide Fassungen verschlanken.
Läuft im Repo-Stammordner nach `python3 cloudflare/build.py`."""
import os, sys
from pathlib import Path

HIER = Path(__file__).resolve().parent
sys.path.insert(0, str(HIER))
import bauen, slim  # noqa: E402

ROOT = Path.cwd()
OUT = ROOT / "cloudflare-dist"
origin = os.environ["PUBLIC_SITE_ORIGIN"].rstrip("/")
bauen.bauen(ROOT, OUT, origin)
for name in ("weihnachten-2026", "for-all"):
    slim.slim(OUT, name)
slim.headers(OUT, ("weihnachten-2026", "for-all"))
print("for-all und for-friend fertig")
