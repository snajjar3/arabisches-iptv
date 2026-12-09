# Arabisches IPTV – automatische Aktualisierung

## Voraussetzungen und Einschränkungen
GitHub-Konto, Internet, IPTV-App mit URL-Import und HLS-Unterstützung. Kein Server zu Hause erforderlich. Die Quellenliste ist absichtlich leer: Es wurden keine direkten Stream-URLs samt Weiterverbreitungserlaubnis verifiziert. Das Projekt ist technisch eingerichtet, aber erst nach Eintragen solcher Quellen empfangsbereit. Es durchsucht keine fremden Listen und umgeht keine Zugangsbeschränkungen.

## Einrichtung
1. ZIP entpacken. Auf https://github.com/new ein öffentliches Repository namens `arabisches-iptv` erstellen.
2. Alle Dateien einschließlich des versteckten Ordners `.github` hochladen. Am einfachsten mit Git: im entpackten Ordner `git init -b main`, `git add .`, `git commit -m "Initial"`, `git remote add origin https://github.com/DEINNAME/arabisches-iptv.git`, `git push -u origin main`. Git muss installiert und authentifiziert sein. Alternativ GitHub-Webeditor verwenden und `.github/workflows/update.yml` explizit anlegen.
3. Settings → Pages → Build and deployment → Source: GitHub Actions. Unter Settings → Actions → General prüfen, ob Workflows erlaubt sind. Das Workflow-Token benötigt Schreibrechte für Commits.
4. `sources.json` mit nachweislich autorisierten direkten Stream-Adressen füllen (siehe unten). Änderungen committen.
5. Actions → IPTV aktualisieren → Run workflow → Run workflow. Beide Jobs müssen erfolgreich sein.
6. Unter Settings → Pages die veröffentlichte URL prüfen. Im Browser die Seite öffnen und die Senderliste anklicken. Typische URL: `https://DEINNAME.github.io/arabisches-iptv/arabisch.m3u`.
7. In der IPTV-App am Samsung-TV diese URL als externe Playlist hinterlegen. Liste neu laden. Je nach Modell und App unterscheiden sich Menüs und unterstützte Codecs. Falls die App nur Datei-Uploads akzeptiert, funktioniert der automatische Abruf nicht.

## Quellen hinzufügen
Die JSON-Datei enthält ein Array. Beispiel (Platzhalter, nicht funktionsfähig):
```json
[
  {"name":"Beispielsender", "country":"Libanon", "url":"https://example.org/live.m3u8", "authorized":true, "evidence":"https://example.org/explicit-permission"}
]
```
Nur `authorized: true` setzen, wenn der Rechteinhaber die Nutzung und öffentliche Verlinkung tatsächlich erlaubt. `evidence` dokumentiert diese Erlaubnis; das Skript prüft sie nicht juristisch. Keine Zugangstokens oder privaten URLs in öffentliche Repositories eintragen. Gewünschte Gruppen: Libanon, Syrien, Ägypten, Irak, Saudi-Arabien, Marokko, Jordanien, Vereinigte Arabische Emirate, Palästina sowie weitere Länder mit arabischsprachigen Sendern. Pro Sender eine Zeile im Array, durch Kommas getrennt.

## Betrieb
Der Zeitplan läuft um 00:17, 06:17, 12:17, 18:17 UTC; GitHub kann Ausführungen verzögern. FFprobe prüft parallel, ob ein Videostream erkannt wird. Das garantiert weder dauerhafte Wiedergabe noch Kompatibilität mit alten Samsung-Geräten oder Empfang aus Deutschland. Doppelte URLs sowie gleiche Sendernamen innerhalb eines Landes werden entfernt. Bei vollständigem Ausfall bleibt die letzte Liste erhalten; bei Teilausfall werden nur erfolgreiche Streams veröffentlicht. `backup.m3u` enthält die vorherige Liste, nicht garantiert noch funktionierende Streams. Git speichert weitere Versionen. Bei widerrufener Erlaubnis auch veröffentlichte Listen und Backups bereinigen; gegebenenfalls Repository-Historie bereinigen.

GitHub kann geplante Workflows öffentlicher Repositories nach 60 Tagen ohne Repository-Aktivität deaktivieren. Regelmäßig Actions kontrollieren und bei Bedarf reaktivieren. Keine Garantie für ein Jahr ununterbrochenen Betrieb. GitHub-Nutzungsbedingungen und Kontingente beachten.

## Lokal testen
Python 3 und FFmpeg inklusive FFprobe installieren. `python update.py` ausführen. Die Ausgabe liegt in `public/`. Mit `python -m http.server 8000 --directory public` kann die Liste lokal geprüft werden. Der TV muss im selben Netzwerk sein; die IP-Adresse des Computers statt localhost verwenden. Keine Router-Portfreigabe erforderlich.
