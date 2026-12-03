# Self-host on your domain

Use a dedicated Docker Compose project on a host with a reverse proxy. Start from `compose.yaml` and apply `compose.production.yaml` second. Use a new project and fresh secrets for production. Keep the env file private.

## Configure the host

1. Set `PRODUCTION_ORIGIN` to the exact HTTPS origin for your publication, such as `https://books.example.com`. Set `LOCAL_PORT` to an unused loopback port.
2. Set `SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_PASSWORD`, and `SMTP_FROM` for member login links, staff invites, and other transactional email. The default is STARTTLS on port 587. Set `SMTP_SECURE=true` for implicit TLS when your provider uses port 465. Verify your sender and required DNS records with your provider. [Ghost mail configuration](https://docs.ghost.org/config#mail)
3. Terminate HTTPS at your host proxy, preserve the original Host header, and overwrite `X-Forwarded-For` with the visitor IP. Keep the Compose proxy on loopback and enforce the publication hostname at the host proxy. For example, inside an existing TLS nginx server block use:

   ```nginx
   location / {
       proxy_set_header Host $host;
       proxy_set_header X-Forwarded-For $remote_addr;
       proxy_read_timeout 170s;
       proxy_pass http://127.0.0.1:2368;
       client_max_body_size 50m;
   }
   ```

4. Start Compose, create the owner account, upload the landing theme, and test a member signup against your SMTP inbox.

   ```sh
   docker compose -p orchard-production --env-file .env.production \
     -f compose.yaml -f compose.production.yaml up --build -d --wait --wait-timeout 240
   ```

Back up MySQL, Ghost content, Contacts SQLite, and the private configuration. Take a consistent SQLite backup with the service stopped or SQLite's backup API. Keep the connector key with your private backup for future restores.

## Send newsletters

Ghost uses a bulk API for newsletter sending. In Ghost Admin, open **Settings → Email newsletter**, enable newsletter sending, and open **Mailgun settings**. Enter your verified Mailgun domain, the region used by that domain, and the Mailgun API key. Then create an email draft, send a test email to an approved recipient, and check delivery before choosing the actual subscribers. [Ghost's bulk email requirements](https://docs.ghost.org/faq/mailgun-newsletters)

The optional [Ghost SES Kit](../ghost-ses-kit/) documents a community Mailgun-compatible bridge for Amazon SES. Its provisioning commands are for a standalone deployment. Its source release includes the pinned upstream bridge, license, and build recipe.

## Add Contacts integrations

The production overlay exposes only public forms, the separately authenticated ebook aggregate export, and normal Ghost/Studio pages. The administrative Contacts feeds remain internal to the Compose network.

For Ghost-page download gates, create a custom integration in Ghost Admin and set `LANDING_DOWNLOADS_ADMIN_KEY` to its Admin API key. Enable the appropriate membership controls on your Ghost page. For independent website campaigns, follow the [Contacts registry and embedding guide](../contests/README.md). Set both Turnstile keys when enabling Turnstile. Choose the optional Ghost newsletter associated with website signups using `LANDING_NEWSLETTER_NAME`.

For Gathered Type Insights, set `LANDING_DOWNLOADS_EXPORT_TOKEN` to a separate random value of 32 or more characters. Use your publication origin and `/_gathered-type/analytics/ebook-downloads`. Give Insights only the separate bearer token. The date parameters `from` and `to` are inclusive YYYY-MM-DD dates in Asia/Phnom_Penh.
