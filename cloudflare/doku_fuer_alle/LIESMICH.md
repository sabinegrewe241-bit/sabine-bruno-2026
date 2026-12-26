# Weihnachtsbrief 2026 auf Cloudflare – Einstieg (Stand 21.12.2026)

Jede KI liest diese Datei, dann `VORGEHEN.md`, bevor sie am Brief etwas ändert oder veröffentlicht.

## Die zwei Fassungen (es gibt nur diese beiden, keine weitere Kopie)
| | for-friend | for-all |
|---|---|---|
| Inhalt | voller Brief mit Reiseteil | ohne Reiseteil, ohne Spanien, ohne Marsa-Alam-Fotos, mit Ägyptisch, neutraler Gruß statt „Frohe Weihnachten“ |
| Sprachen | de, en, es, no | de, en, es, no, ar |
| Link zum Verschicken | https://privat-21s.pages.dev/weihnachten-2026/christmasletter.html?v=4 | https://privat-21s.pages.dev/for-all/gruss.html |
| Vorschaubild | goldenes Geschenk | blaugrünes Päckchen |
| Installationsseite (Startbildschirm-App) | `/weihnachten-2026/installieren` | noch keine |

## Wo liegt der Quellcode (alles in GitHub)
- **for-friend:** öffentliches Repo `sabinegrewe241-bit/sabine-bruno-2026`, Zweig `main` (`weihnachten-2026/index.html` ist der vollständige Brief, `cloudflare/build.py` der Bau). Stand bei dieser Doku: Commit f9dfb95. Claude kann dort seit 22.12.2026 schreiben (Push `git push origin HEAD:main` im Klon `/home/claude/sabine-bruno-2026` klappt, nachdem Sabine das Repo bei der Claude-App unter „Repository access“ ergänzt hat; die Freigabe wirkte erst mit Verzögerung, mehrere Versuche über eine halbe Stunde). Nach dem Push löst Cloudflare den Bau nicht zuverlässig selbst aus: Bau per POST `.../deployments` (Zweig main) anstoßen, siehe `VORGEHEN.md`.
- **for-all und alles Drumherum:** dieses Repo, Ordner `cloudflare/fuer_alle/` (`bauen.py`, `slim.py`, `entschlacken.py`, `vollbild.py`, `lauf.js`, `texte.json`, `paeckchen.png`, `paket.py`). for-all entsteht beim Cloudflare-Bau automatisch aus der for-friend-Quelle. Es wird nie von Hand gepflegt.
- **Cloudflare** (Projekt `privat`) ist nur der Paketbote. Der Stand dort ist aus diesen beiden Quellen reproduzierbar (Prüfsummen in `VORGEHEN.md`). Nichts nur in Cloudflare ändern.

## Nie wieder (Lehren vom 21.12.2026)
1. Nichts versprechen, was nicht geht. Der Chrome-Hinweis beim Vollbild kommt von Chrome und Android, keine Seite kann ihn abschalten. Vollbild ohne Hinweis gibt es nur als installierte App. Vorher prüfen, dann sagen.
2. Kein Hin und Her mit Einstellungen. Was Sabine ausdrücklich will (hier: echtes Vollbild), wird nicht ungefragt abgeschaltet oder ersetzt.
3. Kein Anmelde- und Freigabe-Zirkus (siehe `START.md`). Der Weg steht in `VORGEHEN.md`.
4. Lange Texte nie von Hand abtippen. `cloudflare/fuer_alle/paket.py` erzeugt Stücke mit Prüfsumme.
5. Vor „fertig“ im Cloud-Browser beide Links öffnen und lesen. Handy-Verhalten (Vollbild, Installation) kann nur Sabine auf ihrem Android prüfen: das einmal klar sagen, nicht als Test von ihr verlangen.
6. Nur eine gültige Fassung je Seite. Die GitHub-Pages-Fassung wird nicht mehr verschickt.
7. Die Workers `smart-studio-preview` und `smart-studio-test` nie anfassen.
8. **GitHub ist die Ausgangsbasis, nicht Cloudflare.** Inhalte (Fotos, Texte, Seiten) werden nie nur über Cloudflare-Variablen eingespielt. Das Paket in `FA_*` ist nur für den Bau-Code (for-all, Verschlanken, Vollbild, Querformat) erlaubt. Sabine hat am 22.12.2026 ausdrücklich abgelehnt, ein Foto auf diesem Umweg einzuspielen („kein Durcheinander“).
9. Die Installationsseite der Claude-App bei GitHub/Anthropic ist am Handy so gut wie unbedienbar (viele Rechte, viele Schritte, Weiterleitung zu Anthropic). Sabine nicht dorthin schicken. Kurzer Weg (GitHub-Seite selbst): https://github.com/settings/installations → Claude → Configure → Repository access → Repo ergänzen → Save. Als Eintrag immer den vollen Pfad nennen, zum Beispiel `sabinegrewe241-bit/sabine-bruno-2026`, nie nur „Sabine & Bruno“ oder einen Kurznamen: nur der Pfad ist ein gültiger Eintrag. Anweisungen zum Kopieren müssen exakt stimmen (Pfad, Dateiname, Link). Keine Umgehung über andere Schnittstellen: die Sicherheitsprüfung blockiert das zu Recht, nur der normale `git push` zählt.
10. Kein weißer Blitz beim Start (22.12.2026). Der Link aus WhatsApp läuft zuerst über eine kleine Weiterleitungsseite (`christmasletter.html`, `gruss.html`, `2026.html`) und erst dann in den Brief. Jede dieser Seiten und der Brief selbst müssen von der ersten Sekunde an den dunklen Hintergrund `#0d2a35` haben, nie weiß. Der dunkle Stil steht dort GANZ OBEN im Kopf, vor dem Weiterleitungs-Skript (sonst zeigt der Browser Weiß). Neue Weiterleitungs- oder Vorschauseiten bekommen dasselbe (Umsetzung: `kein_weiss.py`, Variable `FA_V`). Nie die ganze Seite unsichtbar schalten (`html{opacity:0}`), nur den Inhalt (`body`).
10b. Beim Weiß-Blitz NICHT „das ist behoben“ sagen, ohne zu messen. Zweimal am 22.12.2026 behauptet und es blitzte weiter: erst weil nur der Brief dunkel war und nicht die Weiterleitungsseite, dann weil der dunkle Stil auf der Weiterleitungsseite hinter dem Weiterleitungs-Skript stand. Regel: Der dunkle Stil ist das ERSTE Element im `<head>`, vor jedem Skript, und zwar auf jeder Seite, über die der Link läuft. Prüfen mit `python3 cloudflare/fuer_alle/test_weiss.py <gebauter Ordner> <Pfad> ...` (Handy-Chrome, gebremstes Netz, langsame CPU, Bildfolge); es muss „kein Weiß“ melden. Nur das allererste leere Bild vor dem Laden darf weiß sein (liegt bei Chrome, nicht bei der Seite).
11. Symbole in Kreis-Knöpfen (Lautsprecher, Vollbild) müssen immer mittig im Kreis sitzen, waagrecht und senkrecht. Nie ein Textzeichen als Symbol nehmen (sitzt wegen der Schrift zu tief oder schief), sondern eine kleine SVG-Grafik mit gleichmäßigem Rand, und den Knopf mit `display:flex; align-items:center; justify-content:center` ausrichten. Nach jeder Änderung am Handy-Format zoomen und prüfen (Umsetzung: `kein_weiss.py`, Abschnitt „mitte“).
12. Ton: Chrome erlaubt Ton erst nach einem Tippen. Es gibt keine Installationsseite für Empfänger (sie finden das Icon nicht); der Lautsprecher-Knopf pulsiert stattdessen (`FA_W`, `hinweis_ton.py`). Alle Länder ohne eigene Sprache bekommen Englisch.

## Offen
- Marsa-Alam-Foto: erledigt am 22.12.2026. Sabines eigenes Foto (1440×720) ist im Brief for-friend (Commit 028b36d), Bildzeile „Unser eigenes Foto“, live geprüft (Bilddatei wird ausgeliefert). for-all hat den Reiseteil und dieses Foto nicht.
- Arabisch ist Claudes eigene Übersetzung, nicht von einem Muttersprachler geprüft.
- Installationsseite für for-all fehlt.

## Inhalte ändern (Push, ersatzweise Upload)
0. Normalfall (Schreibrecht da): Claude ändert im Klon `/home/claude/sabine-bruno-2026`, prüft lokal, pusht nach `main`, stößt den Bau an und prüft beide Links.
Falls der Push mit 403 abgelehnt wird (Freigabe fehlt oder noch nicht wirksam), Ersatzweg:
1. Claude bereitet die fertige Datei vor (Quelle im Briefrepo `sabine-bruno-2026`, hier `index.html`), prüft sie lokal (Bau, Seite im Browser) und schickt sie Sabine als Datei.
2. Sabine lädt sie im Handy-Browser bei GitHub hoch: https://github.com/sabinegrewe241-bit/sabine-bruno-2026/upload/main/weihnachten-2026 , Datei wählen (gleicher Name ersetzt die alte), unten „Commit changes“. Mehr ist es nicht.
3. Cloudflare baut danach selbst aus `main`. Claude prüft beide Links im Cloud-Browser.
4. Vorbereitete Tausch-Skripte liegen in `cloudflare/fuer_alle/` (Beispiel `foto_tauschen.py`), damit der Schritt beim nächsten Mal reproduzierbar ist.
Der Briefquelltext `weihnachten-2026/index.html` ist rund 4 MB groß; der Upload über den Browser geht trotzdem.
