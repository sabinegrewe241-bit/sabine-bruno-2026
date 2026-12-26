# "Veröffentliche auf Cloudflare" per Knopfdruck (Ziel von Sabine, 21.12.2026)

Wunsch: Sabine sagt "veröffentliche auf Cloudflare", die KI macht es sofort, ohne dass sie sich irgendwo anmelden oder etwas freigeben muss.

## Stand 22.12.2026: GitHub-Schreibrecht ist da
Claude pusht Änderungen am Brief nach `sabine-bruno-2026` und stößt den Bau an. Die Lücke unten ist geschlossen; der Rest dieser Datei beschreibt den früheren Stand.

## Stand heute (früher)
- Claude: hat den Cloudflare-Zugang (Werkzeug `execute`). Bau auslösen, Einstellungen ändern, Log lesen, Seite im Cloud-Browser prüfen: geht ohne Rückfrage.
- GPT: hat keinen Cloudflare-Zugang. GPT legt fertige Dateien in die Tauschdatei (`docs/AUSTAUSCH_CLAUDE_GPT.md`), Claude veröffentlicht.
- Geht heute per Knopfdruck: Weihnachtsbrief (beide Fassungen), also Texte ändern und neu bauen (siehe VORGEHEN.md).
- Geht noch nicht allgemein: beliebige neue Dateien. Cloudflare baut aus dem öffentlichen Repo `sabine-bruno-2026`, und dorthin darf Claude nicht schreiben (GitHub 403, Claude-App dort nicht installiert).

## Was es für "alles" braucht (einmalig)
Die Claude-GitHub-App auf dem Repo `sabine-bruno-2026` aktivieren. Danach: Dateien ins Repo pushen, Cloudflare baut von selbst, Link ist da. Ohne diesen einen Schritt bleibt nur der Umweg über das kleine Paket in den Umgebungsvariablen (nur für Weihnachtsbrief-Größe geeignet).

## Regel für jede KI
Nicht um Anmeldungen bitten. Zuerst diese Datei und VORGEHEN.md lesen, dann machen. Steht ein Hindernis darin, es Sabine einmal in einem Satz nennen.

## Übergabe vom GPT
Ablauf steht in `docs/AUSTAUSCH_CLAUDE_GPT.md` (Eintrag vom 21.12.2026, "So übergibst du etwas zum Veröffentlichen"): Dateien nach `veroeffentlichen/<name>/`, `AUFTRAG.md`, Meldung in der Tauschdatei, Claude übernimmt bei "look".
