# Weihnachtsbrief 2026

**Versandlink für WhatsApp:** [Sabine & Bruno · christmasletter 2026](https://sabinegrewe241-bit.github.io/sabine-bruno-2026/weihnachten-2026/christmasletter.html?v=4)

## Dateien

| Datei | Zweck |
| --- | --- |
| [index.html](index.html) | Vollständiger Quellcode des veröffentlichten Weihnachtsbriefs V32. Die Datei enthält HTML, CSS, JavaScript, die Sprachfassungen Deutsch, Englisch, Spanisch und Norwegisch sowie eingebettete Bilder, Video und Musik. |
| [christmasletter.html](christmasletter.html) | Kleiner Einstieg für die automatische WhatsApp-Vorschau. Die Open-Graph-Metadaten enthalten Titel, viersprachigen Gruß und Bild. Der Link öffnet den Weihnachtsbrief. |
| [geschenk-fein.jpg](geschenk-fein.jpg) | Aktives WhatsApp-Vorschaubild, 600 × 600 Pixel. |
| [quellcode/geschenkbild.ps1](quellcode/geschenkbild.ps1) | Bearbeitbarer Windows-PowerShell-Quellcode für das aktive Vorschaubild. |
| [whatsapp-vorschau.jpg](whatsapp-vorschau.jpg) | Ausführliche Karte mit allen sechs Themen. Sie ist außerdem die Open-Graph-Vorschau der direkten Briefseite. |

V32 basiert auf V31. Der deutsche Reisebutton heißt „Unser Jahr auf Reisen“. Die übrigen Dateien für frühere WhatsApp-Tests bleiben für bestehende Links verfügbar. Die Startseite und die Reiseberichte liegen auf der obersten Repository-Ebene.

## Nächstes Jahr weiterarbeiten

1. Das Repository vom Branch `main` klonen oder als ZIP herunterladen. Den Ordner `weihnachten-2026` als Grundlage in einen neuen Jahresordner kopieren.
2. In der neuen `index.html` die Texte in allen vier Sprachen und die Medien aktualisieren. Die Datei lokal im Browser öffnen und die Funktionen durchgehen.
3. In der neuen `christmasletter.html` Titel, Gruß, `og:url`, `og:image` und beide Ziele für das Öffnen des Briefs aktualisieren. Für `og:image` eine vollständige öffentliche HTTPS-Adresse verwenden. Auch die Open-Graph-Angaben in der neuen `index.html` auf das neue Jahr umstellen.
4. Zum Neuzeichnen der Geschenkbox unter Windows im jeweiligen Jahresordner ausführen:

   ```powershell
   .\quellcode\geschenkbild.ps1 -Destination (Join-Path $PWD 'geschenk-fein.jpg')
   ```

5. Die Dateien in `main` übernehmen. GitHub Pages veröffentlicht aus `main` und der Repository-Wurzel. Nach dem erfolgreichen Lauf unter **Actions** den neuen Versandlink und das Bild im Browser öffnen.
6. Den neuen Versandlink allein in einen WhatsApp-Testchat einfügen. WhatsApp bestimmt die Größe der Vorschau. Bei einer zwischengespeicherten älteren Vorschau kann eine neue URL helfen, beispielsweise durch Hochzählen von `?v=4` im Versandlink und in `og:url`.

Brief und Teilen-Seite verwenden `noindex` und sind öffentlich ohne Passwort erreichbar.
