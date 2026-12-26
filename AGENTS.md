# MediaManager (Fork)

Selbst gehostete Medienverwaltung: FastAPI + PostgreSQL (`media_manager/`), Weboberfläche mit SvelteKit (`web/`). Eigenständiger Fork von maxdorninger/MediaManager 1.12.3 mit Anfragen, Usenet und eigenem Setup.

**Dieses Repo ist öffentlich.** Keine Adressen, Zugangsdaten, Bibliotheksinhalte oder Serverdetails des Nutzers in Code, Doku oder Commits.

## Ein Projekt, ein Ordner, ein Stand

Vom Nutzer am 26.12.2026 festgelegt. Gilt für jeden Agenten und geht anderen Arbeitsweisen vor.

- Es gibt pro Projekt genau einen Ordner und einen Branch, hier `master`. Dort liegt immer der aktuellste Stand.
- **Keine zusätzlichen Branches, Worktrees, Klone oder Projektkopien ohne ausdrückliche Zustimmung des Nutzers.** Das gilt auch für automatisch angelegte Worktrees und für andere Rechner. Wenn eine Aufgabe das wirklich braucht: vorher fragen.
- Code, Daten und Unterlagen gehören in den Projektordner, nicht nach Documents, Desktop, iCloud oder in Chat-Ordner. Private Daten per `.gitignore` ausschließen.
- Zu Beginn `git pull --ff-only`. Am Ende committen, damit nichts nur als offene Änderung liegen bleibt. Pushen nur nach Freigabe; ungepushte Commits im Bericht nennen.
- Arbeitet schon ein anderer Agent am selben Projekt, dessen Änderungen nicht anfassen und den Nutzer fragen.
## Ablauf für jeden Agenten

1. **Vor der Arbeit:** [docs/DEVELOPMENT-STATUS.md](docs/DEVELOPMENT-STATUS.md) lesen, dann `git pull --ff-only`, `git status`, `git log -5`. Weicht der Status vom Code ab, gilt der Code; den Status dann korrigieren.
2. **Nach der Arbeit, im selben Commit:** Status aktualisieren: was geändert, was getestet und was nicht, was live ist, was als Nächstes ansteht. Oben im Verlauf eine Zeile mit Datum und Agent ergänzen.

## Erlaubt ohne Rückfrage

Code lesen und ändern, testen, lokal bauen und committen. Lesende Prüfungen auf dem Server.

## Nur nach ausdrücklicher Freigabe durch den Nutzer

- Push: Jeder Push auf `master` baut und veröffentlicht `ghcr.io/gerrit117/mediamanager:latest`.
- Installation auf dem Server, Pull Requests an das Originalprojekt, Löschen von Branches oder Daten.

## Nicht erlaubt

- Den Fork pauschal durch das Original ersetzen. Dort fehlen die Anfragen; siehe [usenet-edition](docs/usenet-edition.md) und [upstream-tracking](docs/upstream-tracking.md).
- Bestehende Migrationen in `alembic/` ändern. Nur neue anlegen.
- Tests gegen die echte Datenbank oder die echte Mediathek laufen lassen.
- Originalautoren und Lizenz (AGPL-3.0) entfernen.

## Befehle

Python **3.13** ist nötig, für 3.14 gibt es kein passendes `libtorrent`. Die Umgebung heißt `venv`, weil nur dieser Name in `.gitignore` steht.

```sh
export UV_PROJECT_ENVIRONMENT=venv
uv sync --locked --python 3.13
mkdir -p /private/tmp/mm-test
TMPDIR=/private/tmp/mm-test CONFIG_DIR=/private/tmp/mm-test/config \
  uv run --locked --python 3.13 python -m pytest -q tests --ignore=tests/integration --ignore=tests/browser

cd web && npm ci && npm run check && PUBLIC_VERSION=dev npm run build
```

`TMPDIR` unter macOS wie oben setzen, sonst scheitert ein SABnzbd-Test nur wegen einer Verknüpfung im Temp-Pfad. Die Integrationstests brauchen Docker und laufen auf GitHub.
