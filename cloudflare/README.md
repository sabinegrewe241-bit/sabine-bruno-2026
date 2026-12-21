# Cloudflare – Privat

Getrennt von Smart Studio, Newsletter und der Firmenwebsite. Der bestehende GitHub-Pages-Stand bleibt unverändert; die Cloudflare-Ausgabe wird allein aus den Quellen gebaut.

## Einmalige Einrichtung in Cloudflare

1. Workers & Pages → neues **Pages**-Projekt → bestehendes GitHub-Repository `sabine-bruno-2026` importieren. Nur dieses Repository freigeben.
2. Neutralen Projektnamen auswählen (z. B. `privat`, sofern verfügbar); Produktionsbranch `main`.
3. Kein Framework. Projektwurzel: Repository-Wurzel. Build-Befehl: `python3 cloudflare/build.py`. Build-Ausgabeverzeichnis: `cloudflare-dist`.
4. Produktionsvariable `PUBLIC_SITE_ORIGIN` mit der tatsächlich zugewiesenen dauerhaften HTTPS-Projektadresse (oder ausdrücklich eingerichteter eigener Domain) belegen. Keine GitHub-Pages-Adresse verwenden.
5. Erstes Deployment ausführen; anschließend `/weihnachten-2026/`, `/weihnachten-2026/christmasletter.html?v=4`, die WhatsApp-Vorschaubilder, das Video und die Installationsseite auf der neuen Adresse prüfen. Der bestehende GitHub-Link bleibt erreichbar. Danach aktualisiert Cloudflare aus `main`.

## Grenzen des Veröffentlichungsbereichs

Die Build-Liste in `build.py` enthält die aktuelle Reise-Startseite und die Unterwasserpost 2026 mit ihren benötigten Medien. Alte Vorschauen, Quellcode-Hilfsdateien und Dokumentation werden nicht zu Cloudflare kopiert. Neue private Projekte werden bewusst in die Liste aufgenommen.

Die Seiten sind wie die bisherige Unterwasserpost öffentlich über ihren Link erreichbar, aber mit einem Noindex-Header versehen. »Privat« ist hier eine organisatorische Trennung, kein Passwortschutz. Ein echter Zugriffsschutz wäre eine eigene Entscheidung.

Die GitHub-Aktion „Cloudflare Privat - Build pruefen“ startet nur einen Testbuild und veröffentlicht nichts. Das Cloudflare-Projekt und die echte Projektadresse müssen im Cloudflare-Konto noch eingerichtet und überprüft werden.
