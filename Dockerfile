# syntax=docker/dockerfile:1

# ---- 1. Build: type-check and build the site --------------------------------------------
# Runs on the build machine's own platform; the output in dist/ is platform-independent.
FROM --platform=$BUILDPLATFORM node:26-alpine AS build
WORKDIR /app
ENV ASTRO_TELEMETRY_DISABLED=1
COPY package.json package-lock.json ./
RUN --mount=type=cache,target=/root/.npm npm ci
COPY . .
RUN npm run build

# ---- 2. Runtime: static files, served by an unprivileged nginx on port 8080 -------------
FROM nginxinc/nginx-unprivileged:stable-alpine
COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY --from=build /app/dist /usr/share/nginx/html
EXPOSE 8080
HEALTHCHECK --interval=30s --timeout=5s --start-period=5s --retries=3 \
  CMD wget -q --spider http://127.0.0.1:8080/ || exit 1
