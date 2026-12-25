# olucycle.app

Website der iPhone-App Olu: reines HTML, CSS und JavaScript, ohne Build-Schritt.

- `index.html`: Startseite
- `datenschutz.html`: Datenschutzerklärung der App
- `bilder/`, `schriften/`: Bilder und Schriften

## Lokal ansehen

```sh
python3 -m http.server 8000   # http://127.0.0.1:8000
```

## Veröffentlichen

Jeder Push auf `main` baut das Docker-Image `ghcr.io/birdkris/olu-website:latest`. Watchtower installiert es danach automatisch auf dem Server.

Neue Dateien im Hauptordner müssen im `Dockerfile` ergänzt werden, sonst fehlen sie online.

## Server einrichten (einmalig)

1. **DNS:** `olucycle.app` und `www.olucycle.app` auf den Server zeigen lassen.
2. **Container:** `docker-compose.yml` in einen eigenen Ordner auf dem Server legen, z. B. `~/olu-website/`.
3. **Starten:** dort `docker compose up -d` ausführen. Caddy holt die TLS-Zertifikate selbst.
