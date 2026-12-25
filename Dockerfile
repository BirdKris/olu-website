# Static website, served by an unprivileged nginx on port 8080.
FROM nginxinc/nginx-unprivileged:stable-alpine
COPY nginx.conf /etc/nginx/conf.d/default.conf
# Only the files the website needs. New top-level files must be added here.
COPY index.html datenschutz.html favicon.ico style.css seite.js blumen.js /usr/share/nginx/html/
COPY bilder /usr/share/nginx/html/bilder
COPY schriften /usr/share/nginx/html/schriften
EXPOSE 8080
HEALTHCHECK --interval=30s --timeout=5s --start-period=5s --retries=3 \
  CMD wget -q --spider http://127.0.0.1:8080/ || exit 1
