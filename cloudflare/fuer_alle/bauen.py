#!/usr/bin/env python3
"""Baut die Fassung "for-all" des Briefs aus der Fassung "for-friend".

for-friend = weihnachten-2026/index.html (bleibt unverändert, ist die Quelle).
for-all    = automatische Umwandlung davon: ohne Reiseteil, ohne Reisefotos,
             ohne Orte und Adresse, dazu Ägyptisch. Es gibt keine zweite Kopie
             zum Pflegen: Änderungen am Brief macht man in weihnachten-2026/.

Aufruf: python3 bauen.py <Repo-Wurzel> <Ausgabeordner> <Origin-https>
Schreibt <Ausgabeordner>/for-all/{index.html,gruss.html,vorschau.jpg,paeckchen.jpg}.
"""
from pathlib import Path
import json, re, shutil, sys

HIER = Path(__file__).resolve().parent
VERBOTEN = ["Finestrat", "Bremen", "Kreta", "Crete", "Creta", "Kreta", "Alanya", "Benidorm", "Spanien",
            "Costa Blanca", "Antalya", "Reisejahr", "Reisebericht", "Mallorca", "Riviera", "sabinegrewe",
            "github.io", "IMAGES", "archive2026", "placesGrid", "Flugstrecken", "20.12.2026"]


def cut(text, start_marker, end_marker, keep_end=True):
    i = text.index(start_marker)
    j = text.index(end_marker, i)
    return text[:i] + (text[j:] if keep_end else text[j + len(end_marker):])


def bauen(root: Path, out: Path, origin: str):
    quelle = (root / "weihnachten-2026" / "index.html").read_text(encoding="utf-8")
    h = quelle

    # 1) Reiseteil (Archiv mit Rückblick, Karte, Orte) und Newsletter-Ende entfernen
    h = cut(h, '<details class="annual-archive"', '<section aria-labelledby="finalTitle"')
    # 2) Link zum Reiserückblick entfernen
    h, n = re.subn(r'<a href="#yearReview" id="xmasReviewLink"></a>', "", h)
    assert n == 1, "Link zum Rückblick nicht gefunden"
    # 3) Alle Skripte und die nicht genutzten Audio-Elemente ersetzen
    h = re.sub(r'<audio id="v2[24]\w+"[^>]*></audio>', "", h)
    teile = list(re.finditer(r"<script\b[^>]*>.*?</script>", h, flags=re.S))
    assert len(teile) >= 10, "Skripte nicht gefunden"
    texte = json.loads((HIER / "texte.json").read_text(encoding="utf-8"))
    lauf = (HIER / "lauf.js").read_text(encoding="utf-8").replace("/*TEXTE*/{}", json.dumps(texte, ensure_ascii=False))
    ende = h.rindex("</body>")
    ohne = re.sub(r"<script\b[^>]*>.*?</script>", "", h, flags=re.S)
    ende = ohne.rindex("</body>")
    h = ohne[:ende] + "<script>\n" + lauf + "\n</script>\n" + ohne[ende:]
    # 3b) Rechts-nach-links für Arabisch: Jahreszahl bleibt von links nach rechts lesbar
    h = h.replace('</head>', '<style>html[dir=rtl] .v14-year{direction:ltr}html[dir=rtl] .v12-year-mark>div{direction:ltr;text-align:right}</style></head>', 1)
    # 4) Film aus dem Ordner der ersten Fassung (nur eine Kopie der Datei)
    h = h.replace('src="unterwasserpost-film.mp4"', 'src="/weihnachten-2026/unterwasserpost-film.mp4"')
    # 5) Vorschau-Angaben (WhatsApp) neutral und mit eigenem Bild
    h = re.sub(r'<meta property="og:url" content="[^"]*"\s*/?>', f'<meta property="og:url" content="{origin}/for-all/"/>', h)
    h = re.sub(r'<meta property="og:image" content="[^"]*"\s*/?>', f'<meta property="og:image" content="{origin}/for-all/paeckchen.png"/>', h)
    h = re.sub(r'<meta property="og:image:alt" content="[^"]*"\s*/?>', '<meta property="og:image:alt" content="Dein Gruß zum Auspacken"/>', h)
    h = re.sub(r'<meta property="og:description" content="[^"]*"\s*/?>', '<meta property="og:description" content="Sabine &amp; Bruno · Unterwasserpost 2026"/>', h)
    h = re.sub(r'<meta name="version" content="[^"]*"\s*/?>', '<meta name="version" content="for-all"/>', h)

    h = h.replace('id="finestrat-show-entire-why-not"', 'id="for-all-a"').replace('id="github-pages-fix-2026-10-15"', 'id="for-all-b"')

    # 6) Sicherheitsprüfung: nichts von den Reisen darf mehr in der Datei stehen
    for w in VERBOTEN:
        if w.lower() in h.lower():
            raise SystemExit(f"for-all enthält noch: {w}")
    ziel = out / "for-all"
    ziel.mkdir(parents=True, exist_ok=True)
    (ziel / "index.html").write_text(h, encoding="utf-8")
    for bild in ("paeckchen.png",):
        shutil.copyfile(HIER / bild, ziel / bild)
    (ziel / "gruss.html").write_text(f"""<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>Sabine &amp; Bruno · Jahresgruß 2026</title>
<meta property="og:type" content="website">
<meta property="og:title" content="Sabine &amp; Bruno · Jahresgruß 2026">
<meta property="og:description" content="Ein Gruß zum Auspacken">
<meta property="og:url" content="{origin}/for-all/gruss.html">
<meta property="og:image" content="{origin}/for-all/paeckchen.png">
<meta property="og:image:type" content="image/png">
<meta property="og:image:width" content="600">
<meta property="og:image:height" content="600">
<meta property="og:image:alt" content="Blaugrünes Geschenk">
<script>location.replace("/for-all/" + location.search);</script>
</head>
<body><a href="/for-all/">Jahresgruß</a></body>
</html>
""", encoding="utf-8")
    print(f"for-all gebaut: {len(h)//1024} KB, 4 Dateien.")


if __name__ == "__main__":
    if len(sys.argv) != 4:
        raise SystemExit(__doc__)
    bauen(Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3].rstrip("/"))
