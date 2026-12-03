FROM ghost:6.73.0-alpine@sha256:4195f6c405e40230cd10c0770425cf500c1f542a96e9f6584c11649c150e5a89
USER node
WORKDIR /app
COPY --chown=node:node server.mjs admin-paths.mjs names.mjs ai.mjs shop-books.mjs starters.json library.json ./
COPY --chown=node:node public ./public
COPY --chown=node:node assets ./assets
ENV NODE_ENV=production PORT=8082
EXPOSE 8082
ENTRYPOINT ["node", "server.mjs"]
HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 CMD node -e "fetch('http://127.0.0.1:8082/ghost/gathered-type/landing/healthz').then(r=>process.exit(r.ok?0:1)).catch(()=>process.exit(1))"
