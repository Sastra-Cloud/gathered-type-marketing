# Mockup renderer for the new-book wizard. Build context: see README
# (service.mjs, stage.html, package.json and typography/assets).
FROM mcr.microsoft.com/playwright:v1.58.2-noble@sha256:6446946a1d9fd62d9ae501312a2d76a43ee688542b21622056a372959b65d63d AS procedural
WORKDIR /app
ARG MOCKUP_PACKAGE=package.json
COPY ${MOCKUP_PACKAGE} ./package.json
RUN npm install --omit=dev --no-audit --no-fund && npm cache clean --force
COPY page-studio/mockups/service.mjs page-studio/mockups/stage.html page-studio/mockups/physical.mjs page-studio/mockups/
COPY typography/assets typography/assets
ENV NODE_ENV=production PORT=8083 MOCKUP_ROOT=/app
USER pwuser
EXPOSE 8083
CMD ["node", "page-studio/mockups/service.mjs"]
HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 CMD node -e "fetch('http://127.0.0.1:8083/healthz').then(r=>process.exit(r.ok?0:1)).catch(()=>process.exit(1))"
