# Entwicklungsstand MediaManager

Stand: 26.12.2026. Regeln stehen in [AGENTS.md](../AGENTS.md).

## Auf einen Blick

| Was | Stand |
|---|---|
| Code | `master`, Codestand `ce88f7f` (12.12.2026), Version 1.12.3-fork.18 |
| Original | 26 eigene Commits voraus, kein Rückstand (26.12.) |
| Installiert | Container des Nutzers läuft mit `ce88f7f`, gesund |

## Tests am 26.12. auf dem Mac

| Prüfung | Ergebnis |
|---|---|
| Servertests | 245 bestanden |
| Weboberfläche | Typprüfung ohne Fehler, 15 Warnungen; Build erfolgreich |
| `ruff check` | viele Stilmeldungen, wird auf GitHub nicht geprüft |

Nicht geprüft: Integrationstests, Browsertests und Bedienung.

## Im Fork ergänzt

- Usenet über Newznab und SABnzbd, neben qBittorrent und Transmission.
- Anfragen mit Regeln, Einladungskonten, Passwort-Rücksetzung per Mail, Benachrichtigungen.
- Entdecken über TMDB mit Anbieter- und Studiofiltern, Vorschau vor der Anfrage.
- Bibliotheksimport im Hintergrund, Metadaten bearbeiten, Filmreihen.
- Überwachung einzelner Folgen, automatische Suche nach fehlenden Folgen, Release-Filter.
- Geführte Ersteinrichtung, Deutsch und Englisch, Handy-Layout, Emby-Abgleich.

Einzelheiten: [index.md](index.md).

## Als Nächstes

Noch nichts festgelegt. Der Nutzer will den Fork weiterentwickeln.

## Verlauf

Neueste Zeile oben: Datum · Agent · was.

- 26.12.2026 · Claude · Lokal eingerichtet, getestet, Regeln und Status angelegt. Kein Code geändert.
- 12.12.2026 · Agent unbekannt · Neue Folgen in bekannten Serienordnern werden erkannt (`ce88f7f`).
