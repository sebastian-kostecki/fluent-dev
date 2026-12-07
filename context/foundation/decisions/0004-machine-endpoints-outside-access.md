# 0004. Machine-facing endpoints stay outside Cloudflare Access and protect themselves

**Date:** 2026-12-07
**Status:** accepted

## Context

Private admin pages on the VPS sit behind Cloudflare Access (an interactive SSO login in front of the service). The project adds endpoints that are called by programs, not by a person in a browser:

- the anki-bridge **sync host**, called by desktop Anki and AnkiDroid;
- the anki-bridge **MCP host**, called by the claude.ai custom connector (chats, phone, scheduled tasks);
- later (M9) the **app's MCP**, called the same way.

Anki clients support only the sync server's own login, and Claude connectors cannot pass an interactive SSO gateway. Behind Access these endpoints would not work at all.

## Decision

Endpoints called by Anki clients or Claude connectors are **not** behind Cloudflare Access. Each one authenticates every request itself, and none is ever open:

- **Sync host:** the sync server's own login, one user, long random password, stored hashed.
- **MCP hosts (anki-bridge now, the app later):** OAuth through GitHub with an allowlist of one login, the owner's. A request without a token gets 401.
- **Both:** behind the Cloudflare proxy, the firewall accepts web traffic only from Cloudflare, security headers middleware where the service still works with it; the sync container has no internet access.

Endpoints used by a person in a browser (the app's UI, admin pages) keep the usual protection; for the app's UI M8 decides between Access and the app's own login.

The concrete hosts, networks, middleware names and firewall rules live in the private infra repo (`infra/docs/superpowers/plans/2026-12-04-anki-bridge-deploy.md`, section "Security exception"; after infra phase B also `infra/docs/ARCHITECTURE.md`). This repo records the rule and the reasons only.

## Consequences

- The security of these endpoints rests on the application's own auth, so it must be tested: anki-bridge has an auth-rejection test (bridge phase 2) and an uptime check that alarms when `/mcp` without a token answers anything other than 401 (infra phase D, M5).
- A leaked sync password or a compromised GitHub account gives access to the cards. The damage is limited by design: no delete tools, no automatic full sync, daily backups (M5).
- The app's MCP (M9) follows the same model; no new decision is needed unless it differs.
- **Check at M3** (deployment details, not open questions about the rule):
  - whether the sync server still works behind the security headers middleware; if not, it runs without it;
  - whether Cloudflare bot and WAF rules block Anthropic's servers on the MCP host; if they do, add a skip rule for that host only.
- Revisit if Claude connectors gain support for a service-token or SSO gateway, or if an endpoint has to accept more than one user.
