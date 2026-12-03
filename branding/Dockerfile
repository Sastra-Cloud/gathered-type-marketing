FROM ghost:6.73.0-alpine@sha256:4195f6c405e40230cd10c0770425cf500c1f542a96e9f6584c11649c150e5a89
COPY apply.cjs /tmp/gathered-type-branding/apply.cjs
COPY verify.cjs /tmp/gathered-type-branding/verify.cjs
ARG BRAND_NAME
ARG BRAND_ICON_URL
ARG BRAND_HOME_URL
RUN node /tmp/gathered-type-branding/apply.cjs /var/lib/ghost/current \
    && node /tmp/gathered-type-branding/verify.cjs \
    && GATHERED_TYPE_TEST_TITLE="Custom Marketing Name" node /tmp/gathered-type-branding/verify.cjs

COPY signup-limit.cjs install-signup-limit.cjs /tmp/gathered-type-signup/
RUN node /tmp/gathered-type-signup/install-signup-limit.cjs /var/lib/ghost/current
