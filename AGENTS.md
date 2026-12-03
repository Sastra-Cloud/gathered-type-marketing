# Gathered Type Marketing

Start with README.md for local installation and docs/self-hosting.md for a public deployment. Use independent Compose projects, loopback ports, fresh volumes, and Mailpit for development.

- Keep publication content, cover art, mail, contacts, secrets, and runtime databases outside version control. The tracked campaign registry, book library, and starter library are intentionally empty.
- Preserve Ghost authentication, request validation, and Contacts proxy checks. Staff actions use a Ghost session. Keep the Contacts connector credential server-side.
- Use the existing internal Studio and Contacts API routes. Public integrations use the `/_gathered-type` prefix.
- Run `pnpm install --frozen-lockfile`, `pnpm run test:studio`, and `pnpm test`. Use `pnpm run build:forms` for generated form CSS and `pnpm run build:looks` for the original layout diagrams.
- Follow THIRD_PARTY_NOTICES.md when distributing the theme, fonts, or Ghost SES Kit.
