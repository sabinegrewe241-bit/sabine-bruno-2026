#!/usr/bin/env python3
"""Build the separate Cloudflare Pages output without changing GitHub Pages."""
from pathlib import Path
from urllib.parse import urlsplit
import os
import shutil

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "cloudflare-dist"
GITHUB_BASE = "https://sabinegrewe241-bit.github.io/sabine-bruno-2026"
# The travel landing page and current Christmas letter only; no old preview
# revisions, archive source, documentation or Git metadata.
PUBLISH = (
    "index.html",
    "weihnachten-2026/2026.html",
    "weihnachten-2026/app-icon-192.png",
    "weihnachten-2026/app-icon-512.png",
    "weihnachten-2026/christmasletter.html",
    "weihnachten-2026/geschenk-2026.jpg",
    "weihnachten-2026/geschenk-fein.jpg",
    "weihnachten-2026/index.html",
    "weihnachten-2026/installieren.html",
    "weihnachten-2026/manifest.webmanifest",
    "weihnachten-2026/teilen.html",
    "weihnachten-2026/unterwasserpost-film.mp4",
    "weihnachten-2026/weihnachtsbrief-teilen.html",
    "weihnachten-2026/whatsapp-quadrat.jpg",
    "weihnachten-2026/whatsapp-vorschau.jpg",
)


def build():
    origin = os.environ.get("PUBLIC_SITE_ORIGIN") or os.environ.get("CF_PAGES_URL", "")
    origin = origin.rstrip("/")
    u = urlsplit(origin)
    if u.scheme != "https" or not u.hostname or u.username or u.password or u.path or u.query or u.fragment:
        raise SystemExit("Set PUBLIC_SITE_ORIGIN to the project's stable HTTPS origin.")
    if "github.io" in u.hostname or "sabinegrewe" in u.hostname:
        raise SystemExit("The Cloudflare origin must be independent of the GitHub username.")
    for relative in PUBLISH:
        if not (ROOT / relative).is_file():
            raise SystemExit(f"Missing source file: {relative}")
    if OUT.exists():
        shutil.rmtree(OUT)
    for relative in PUBLISH:
        source = ROOT / relative
        target = OUT / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        if source.suffix.lower() == ".html":
            content = source.read_text(encoding="utf-8")
            content = content.replace(GITHUB_BASE, origin)
            content = content.replace('"/sabine-bruno-2026/', '"/')
            content = content.replace("'/sabine-bruno-2026/", "'/")
            if GITHUB_BASE in content or "sabinegrewe241-bit.github.io" in content:
                raise SystemExit(f"Old GitHub Pages URL still present: {relative}")
            target.write_text(content, encoding="utf-8")
        else:
            shutil.copyfile(source, target)
            if source.stat().st_size != target.stat().st_size:
                raise SystemExit(f"Asset size mismatch: {relative}")
    (OUT / "_headers").write_text("/*\n  X-Robots-Tag: noindex, nofollow\n", encoding="utf-8")
    print(f"Cloudflare output verified: {len(PUBLISH)} source files and _headers.")
    print("Existing GitHub Pages sources were not changed.")


if __name__ == "__main__":
    build()
