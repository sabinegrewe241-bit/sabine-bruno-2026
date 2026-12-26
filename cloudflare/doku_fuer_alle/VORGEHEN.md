# Weihnachtsbrief: Vorgehen ohne Freigaben (Stand 21.12.2026)

Einstieg und Regeln: `LIESMICH.md`. Cloudflare-Konto-ID `2238ecb7b8b48200cfcc9c1f075f0538`, Pages-Projekt `privat`, Adresse `privat-21s.pages.dev`, Quelle `sabinegrewe241-bit/sabine-bruno-2026`, Zweig `main`, Ausgabe `cloudflare-dist`, Variable `PUBLIC_SITE_ORIGIN=https://privat-21s.pages.dev`.

## Was geht, was nicht
**Reihenfolge:** Inhalte (Fotos, Texte) kommen aus GitHub (`LIESMICH.md`, „Inhalte ändern“). Dieser Weg über Cloudflare-Variablen ist nur für Bau-Code gedacht, nie für Inhalte.

- Geht, ohne Rückfrage: Claudes Cloudflare-Werkzeug `execute` (Projekt lesen, Variablen und Bau-Befehl setzen, Bau auslösen, Log lesen) und der Cloud-Browser zum Prüfen.
- Schreiben in `sabine-bruno-2026`: geht seit 22.12.2026 per `git push origin HEAD:main` aus `/home/claude/sabine-bruno-2026` (vorher fetch/rebase). Kommt 403, ist die Freigabe weg oder noch nicht wirksam: nach `LIESMICH.md` verfahren, nicht umgehen.
- Nach einem Push den Bau selbst anstoßen (POST `.../deployments`, `branch=main`) und im Log prüfen; der automatische Bau kam nicht zuverlässig.
- Cloudflare kann das private pep-Repo nicht lesen (Fehler 8000012). Deshalb liegt das for-all-Paket in Variablen des Projekts.
- Bash erreicht `pages.dev` nicht. Prüfen mit dem Cloud-Browser (`mcp__remote-browser__*`).

## Wie der Stand entsteht (Reihenfolge im Bau-Befehl)
1. `python3 cloudflare/build.py` (aus dem Briefrepo): baut for-friend nach `cloudflare-dist/`.
2. Paket aus `FA_1..FA_5` entpacken (Prüfsumme wird im Befehl geprüft) und `alles.py` starten: `bauen.py` macht for-all aus for-friend, `slim.py` verschlankt beide (Bilder und Musik nach `assets/`, Seite erst zeigen wenn das Layout steht = kein Springen) und schaltet das Vollbild ab (`throw 0`).
3. `FA_X` = `entschlacken.py`: Namen auf der Seite auf zwei reduzieren (obere Zeile, große Unterschrift), keine Namen in WhatsApp-Beschreibungen.
4. `FA_Y` = `vollbild.py`: schaltet das echte Browser-Vollbild wieder ein (Android) und blendet den Vollbild-Knopf aus, wo es kein Browser-Vollbild gibt (iPhone, beschlossen: iPhone bekommt nicht alles). Dabei erscheint der Chrome-Hinweis, siehe `LIESMICH.md`.
5. `FA_Z` = `querformat.py`: Handy im Querformat. Der Schlussteil (2027 mit Feuerwerk) war dort 640 Pixel hoch, das Handy zeigt 340 bis 430, also lag 2027 und Feuerwerk außerhalb des Bildschirms. Jetzt passt er auf den Bildschirm (nur Querformat bis 500 Pixel Höhe, Hochformat und Computer unverändert). Getestet mit sieben Größen, auch Umstellung 2026 auf 2027 und Feuerwerk.
6. `FA_V` = `kein_weiss.py` (22.12.2026): kein weißer Blitz vor dem Video. Hintergrund ist von Anfang an dunkelblau wie das Video, nur der Inhalt blendet ein (vorher war die ganze Seite unsichtbar und der Browser zeigte Weiß). Läuft zuletzt im Bau. Die Musik startet in beiden Fassungen mit dem ersten Tippen (getestet). Auch die kleinen Weiterleitungsseiten (christmasletter.html, gruss.html, 2026.html), über die der WhatsApp-Link zuerst läuft, haben jetzt den dunklen Hintergrund; sonst blitzte dort Weiß. Außerdem sitzen Lautsprecher- und Vollbild-Symbol jetzt als SVG mittig im Kreis.
7. `FA_W` = `hinweis_ton.py` (22.12.2026): der Lautsprecher-Knopf pulsiert, kein Text (Sprechblase wurde auf ihren Wunsch entfernt). Beginnt nach 1 s, endet beim ersten Tippen oder nach 20 s. Grund: Chrome erlaubt Ton erst nach einem Tippen; eine Installationsseite will sie nicht. Läuft zuletzt im Bau.
8. `FA_S` = `sprache_link.py` (22.12.2026): nur Fassung für Freunde. Link mit `?lang=en` (de, es, no) zeigt diese Sprache, egal wie das Handy eingestellt ist; die Weiterleitungsseiten geben den Zusatz weiter. Ohne Zusatz gilt wie bisher die Handysprache. Die Fassung für alle kann das schon und bleibt unverändert. Läuft zuletzt im Bau.
9. `FA_L` = `sprache_umschalter.py` (22.12.2026): dezente Sprachzeile oben links im Video, ein Tippen schaltet um (kein Pulldown, kein Rahmen). Fassung für Freunde: DE EN ES NO, Fassung für alle: DE EN ES AR. Standardsprache bleibt die Handysprache, sonst Englisch. Läuft zuletzt im Bau. Der Sprach-Zusatz am Link (`FA_S`) bleibt als Zusatz, wird aber nicht gebraucht.
10. `FA_P` = `paeckchen_start.py` (Entwurf GPT, übernommen und angepasst am 22.12.2026, **live seit 22.12.2026 auf Sabines „Veröffentlichen“**): Päckchen-Einstieg. Dunkler Startbildschirm mit Päckchen (Freunde Gold, für alle Türkis), Texte „Etwas für euch“ / „Tippen zum Auspacken“ (de, en, es, no, ar), der Deckel hebt sich, danach weiche, langsame Überblendung zum Video. Das Tippen darauf startet Film und Musik direkt (Chrome erlaubt Ton nur nach Tippen); Sprachwahl startet keinen Ton. Ersetzt den pulsierenden Knopf (`FA_W`) und den Auto-Start der Musik. Gebaut wird mit `paket.py --mit-paeckchen`. Der Bau-Befehl endet mit `... exec(os.environ['FA_P']) cloudflare-dist`. Läuft ganz zuletzt im Bau.

Der Bau-Befehl und die Prüfsummen des aktuellen Stands stehen in `cloudflare/fuer_alle/PRUEFSUMMEN_LIVE.txt`.

## Stand lesen (Quelle der Wahrheit ist Cloudflare, Repo muss gleich sein)
`execute` mit GET `/accounts/{id}/pages/projects/privat`, `_save_result_to_file: true`: Variablen `FA_1..FA_5`, `FA_X`, `FA_Y`, `FA_Z`, `FA_V`, `FA_W`, `FA_S`, `FA_L`, `FA_P` zusammenfügen, base64 dekodieren, mit `tar` entpacken, mit `cloudflare/fuer_alle/` vergleichen (`cmp`). Am 21.12.2026 war alles byte-gleich.

## Ändern (Kurzfassung)
1. Datei(en) in `cloudflare/fuer_alle/` ändern.
2. `python3 cloudflare/fuer_alle/paket.py /tmp/paket` (schreibt `FA_1..n.txt`, `FA_X.txt`, `FA_Y.txt`, `FA_Z.txt`, `FA_V.txt`, `FA_W.txt`, `FA_S.txt`, `FA_L.txt`, `BAUBEFEHL.txt`, `PRUEFSUMMEN.txt`).
3. Mit `execute` per PATCH `/accounts/{id}/pages/projects/privat` setzen: `deployment_configs.production.env_vars.FA_n = {type:'plain_text', value}` und `build_config.build_command`. Langen Text nie von Hand abtippen: aus der Datei einfügen und im selben `execute`-Aufruf die Prüfsumme je Stück (sha256, erste 16 Zeichen) gegen `PRUEFSUMMEN.txt` prüfen, bevor gepatcht wird. Stimmt sie nicht, nichts setzen.
4. Bau auslösen: POST `.../deployments` mit `FormData` `branch=main`; alle 6 Sekunden GET `.../deployments/{id}` bis `latest_stage.status` = success/failure; Log über `.../history/logs` lesen (Zeilen „for-all und for-friend fertig“, „Success!“).
5. Beide Links im Cloud-Browser öffnen und lesen (Name nur oben und in der großen Unterschrift, for-all ohne Reiseteil).
6. Neue Prüfsummen in `cloudflare/fuer_alle/PRUEFSUMMEN_LIVE.txt` eintragen, Repo committen und pushen (`git pull --rebase origin main` zuerst, nie force).

## Später, wenn GitHub-Schreibrecht da ist
Dateien aus `cloudflare/fuer_alle/` nach `cloudflare/fuer_alle/` im Briefrepo legen, `cloudflare/build.py` ruft dann `fuer_alle/alles.py` selbst auf, Bau-Befehl zurück auf `python3 cloudflare/build.py`, `FA_*` löschen. Bis dahin nicht anfassen.

Neue Seiten oder Vorschauen (Päckchen, WhatsApp-Bild, kein Springen): `NEUE_SEITE.md`.

Hinweis nach einem Bau: Die Adresse `privat-21s.pages.dev` kann nach „success“ noch 1 bis 2 Minuten die alte Seite zeigen. Zum Prüfen sofort die Adresse des Baus nehmen (`https://<Bau-ID>.privat-21s.pages.dev/...`, ID aus der Bau-Liste), dann nach kurzer Zeit die Hauptadresse.

- FA_T (`teaser_kurz.py`, läuft nach FA_P): kürzt in der Fassung für alle den Titel der Überraschungs-Karte (ohne „für euch“, Text aus texte.json) und setzt die WhatsApp-Vorschau von gruss.html mehrsprachig (Greeting · Ein Gruß · A greeting · Un saludo). Der Befehl wird an die Build-Zeile angehängt: ` && python3 -c "import os;exec(os.environ['FA_T'])"`.
