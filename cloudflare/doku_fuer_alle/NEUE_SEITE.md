# Neue Seite oder Vorschau anlegen, ohne dass Cloudflare springt (Stand 21.12.2026)

Gilt für jede private Seite auf `privat-21s.pages.dev` (Weihnachtsbrief, nächstes Jahr, weitere Briefe). Alles Quellen liegen in GitHub, Cloudflare baut nur.

## 1. Aufbau: Vorschauseite plus eigentliche Seite
Zum Verschicken gibt es immer **zwei Dateien**:
- die eigentliche Seite, zum Beispiel `weihnachten-2026/index.html`;
- eine winzige **Vorschauseite** (`christmasletter.html`, bei for-all `gruss.html`): sie enthält nur die Metadaten für WhatsApp und leitet sofort weiter. Gerüst (Vorlage ist `weihnachten-2026/christmasletter.html` im Repo `sabine-bruno-2026`):
  - `<meta name="robots" content="noindex">`
  - `og:type`=website, `og:title`, `og:description`, `og:url` (die eigene Adresse), `og:image` (volle HTTPS-Adresse auf `privat-21s.pages.dev`), `og:image:type`, `og:image:width`/`height`, `og:image:alt`
  - `<script>location.replace("…/eigentliche-seite/");</script>` und ein normaler Link im Body als Notlösung

Namen von Personen gehören nicht in `og:description` und möglichst auch nicht in `og:title` (siehe Name-Regel in `LIESMICH.md`: nur zwei Mal sichtbar).

## 2. Vorschaubild (das „Päckchen“)
- Quadrat 600 × 600 Pixel, JPEG oder PNG, klein (unter 100 KB, Repo-Regel: Bilder unter ca. 300 KB). Liegt neben der Vorschauseite.
- for-friend: `geschenk-fein.jpg` (goldenes Geschenk, Zeichenskript `weihnachten-2026/quellcode/geschenkbild.ps1`). for-all: `cloudflare/fuer_alle/paeckchen.png` (blaugrün, damit man die Fassungen nicht verwechselt). `bauen.py` legt es nach `for-all/paeckchen.png`.
- Andere Fassung = anderes Bild, andere Farbe. Jede weitere Fassung bekommt ein eigenes Bild.
- Große Karte mit Inhalt: `whatsapp-vorschau.jpg` (1200 × 630), nur wenn gewünscht.
- Die Bildadresse muss absolut sein und auf Cloudflare zeigen, nie auf `github.io`. `build.py` ersetzt die alte GitHub-Adresse beim Bau durch `PUBLIC_SITE_ORIGIN` und bricht ab, wenn noch eine übrig ist.
- WhatsApp merkt sich Vorschauen. Ändert sich Bild oder Text: im Link und in `og:url` `?v=4` hochzählen (`?v=5`).

## 3. Kein Springen, schnell laden (macht `slim.py` beim Bau)
- Große Bilder und Musik wandern aus der HTML-Datei nach `assets/` (Dateiname = Prüfsumme, dauerhaft zwischengespeichert). Der Text erscheint sofort.
- Eine Blende (`html.pre{opacity:0}`) hält die Seite unsichtbar, bis Schriften geladen und das Layout aufgebaut sind (spätestens nach 4,5 Sekunden), dann Einblenden. Dadurch gibt es kein Aufblitzen und Verspringen.
- `_headers`: `noindex` für alles, Bilder und Musik mit langer Zwischenspeicher-Zeit.
- Neue Seite: in `alles.py` den Ordnernamen in die beiden Listen eintragen (`slim.slim` und `slim.headers`), nicht die Technik neu erfinden.

## 4. In die Auslieferung aufnehmen
Cloudflare liefert nur, was in der Liste `PUBLISH` in `cloudflare/build.py` (Repo `sabine-bruno-2026`) steht. Neue Dateien dort eintragen. Das ist eine Änderung im Briefrepo, also Sabine oder ein Chat mit Schreibrecht (siehe `LIESMICH.md`); bis dahin Claudes Weg über das Paket (`VORGEHEN.md`).

## 5. Installierbar auf dem Startbildschirm (optional)
Dateien `installieren.html`, `manifest.webmanifest`, `app-icon-192.png`, `app-icon-512.png` neben der Seite (Vorlage: `weihnachten-2026/`). Nur so gibt es Vollbild ohne Chrome-Hinweis und ohne Adressleiste. Sabine will das nicht von Empfängern verlangen: für WhatsApp-Empfänger bleibt der Link der Normalfall.

## 6. Vor dem Senden prüfen (macht die KI, nicht Sabine)
1. Lokal bauen (im Ordner des Briefrepos `sabine-bruno-2026`, Skripte liegen im selben Repo): `export PUBLIC_SITE_ORIGIN=https://privat-21s.pages.dev; python3 cloudflare/build.py && python3 cloudflare/fuer_alle/alles.py && python3 cloudflare/fuer_alle/entschlacken.py && python3 cloudflare/fuer_alle/vollbild.py && python3 cloudflare/fuer_alle/querformat.py && python3 cloudflare/fuer_alle/kein_weiss.py && python3 cloudflare/fuer_alle/hinweis_ton.py`, dann mit `python3 -m http.server` im Ordner `cloudflare-dist` ansehen. Das ist genau die Reihenfolge des Cloudflare-Bau-Befehls.
2. Nach dem Bau beide Links im Cloud-Browser öffnen und lesen; die Vorschauseite muss auf die richtige Seite weiterleiten.
3. Querformat nicht vergessen: mit Playwright (Chrome, `is_mobile`) bei 844×390, 915×412, 740×360 und Hochformat 390×844 ans Seitenende scrollen und prüfen, ob Überschrift, Jahreszahl und Feuerwerk ganz sichtbar sind (Test: `cloudflare/fuer_alle/querformat.py`, Kopf erklärt den Fehler). Ein Bereich, der höher ist als der Bildschirm, wird am Seitenende abgeschnitten.
4. Nur Handy-Dinge (Vollbild, Installieren, WhatsApp-Vorschau) kann Sabine auf ihrem Android sehen. Das einmal sagen, nicht ständig nachfragen.
5. Weiß-Test: `python3 cloudflare/fuer_alle/test_weiss.py <Ordner> <Pfade>` für jede Seite und jede Weiterleitungsseite (siehe LIESMICH, Regel 10b); dunkler Stil immer als erstes Element im `<head>`.
6. Seitenstart und Knöpfe (Regeln in `docs/DESIGNREGELN.md`, Abschnitt „Knöpfe und Seitenstart“): Bildfolge der ersten 1,5 Sekunden ansehen, nirgends Weiß, auch nicht auf den Weiterleitungsseiten; Symbole in Kreis-Knöpfen vergrößert prüfen (mittig); Lautsprecher-Knopf pulsiert und hört nach dem ersten Tippen auf; Musik startet nach dem Tippen. Sprachen ohne eigene Fassung zeigen Englisch.

## 7. Kurzliste für den nächsten Newsletter oder die nächste Videonachricht
1. `LIESMICH.md` lesen (Regeln 1 bis 12), dann diese Datei.
2. Seite als Quelle in GitHub anlegen (Briefrepo `sabinegrewe241-bit/sabine-bruno-2026`), nie nur in Cloudflare.
3. Vorschauseite plus Päckchenbild, dunkler Hintergrund, Weiterleitung (Abschnitte 1 bis 3), in die Auslieferung aufnehmen (Abschnitt 4).
4. Neue Bau-Schritte nur als Datei in `cloudflare/fuer_alle/` anlegen, in `paket.py` und `PRUEFSUMMEN_LIVE.txt` eintragen, dann erst nach Cloudflare setzen.
5. Prüfen (Abschnitt 6), dann Link schicken. Keine Installationsseite für Empfänger.
