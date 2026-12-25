# olucycle.app

Website der iPhone-App Olu, gebaut mit [Astro 7](https://astro.build). Astro erzeugt fertige HTML-Seiten, die im Docker-Container ein kleiner Node-Server (`@astrojs/node`) auf Port 4321 ausliefert.

## Lokal starten

Braucht Node 26 (siehe `.nvmrc`).

```sh
npm ci
npm run dev       # http://127.0.0.1:4321, lädt bei Änderungen neu
npm run build     # prüft den Code und baut die Seite nach dist/
npm run preview   # zeigt die gebaute Seite
```

## Aufbau

- `src/pages/`: eine Datei pro Seite (`index.astro`, `datenschutz.astro`)
- `src/layouts/BaseLayout.astro`: gemeinsamer Seitenrahmen mit Meta-Angaben
- `src/components/`: wiederverwendete Teile, z. B. das Logo
- `src/styles/global.css`: alle Styles
- `src/scripts/`: Blumen, Zykluskreis und Karussell
- `public/`: Bilder und Schriften, werden unverändert übernommen

## Veröffentlichen

Jeder Push auf `main` baut und testet das Docker-Image und lädt es als `ghcr.io/birdkris/olu-website:latest` hoch. Watchtower installiert es danach automatisch auf dem Server. Bei einem Pull Request wird nur gebaut und getestet.

## Server einrichten (einmalig)

1. **DNS:** `olucycle.app` und `www.olucycle.app` auf den Server zeigen lassen.
2. **Container:** `docker-compose.yml` in einen eigenen Ordner auf dem Server legen, z. B. `~/olu-website/`.
3. **Starten:** dort `docker compose up -d` ausführen. Caddy holt die TLS-Zertifikate selbst.
