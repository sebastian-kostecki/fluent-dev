# Architecture

**Principle:** every component has one job and owns one set of data. Other components reach that data only through the owner's interface.

## Responsibilities

| Component | Responsible for | Owns | Does **not** | Interface |
|-----------|-----------------|------|--------------|-----------|
| **Anki** (AnkiDroid, desktop, own sync server) | spaced repetition | cards, review history, media | know about the plan, mistakes or the log | Anki apps, sync |
| **anki-bridge** | the only programmatic access to cards: today's phrases, stats, adding cards with duplicate check, ElevenLabs audio, suspending | nothing (its working copy of the collection is disposable) | store plan or log data, delete cards, upload a full sync | MCP for Claude; later REST for the app |
| **App** (today: the tracker artifact) | 12-week plan, day and tasks, daily log, mistakes, gotowce, "5 do użycia", overused words and the weekly replacement card, progress | everything except cards | touch Anki directly, copy cards | web UI (desktop and phone); later its own MCP |
| **Claude** | conversations and corrections, preparing data, scheduled tasks | nothing except skills with rules | act as a data store | chat, voice, connectors |
| **kostecki-dev-infra** | Traefik, networks, backups, monitoring | server configuration | contain application code | repo and deploy scripts |

## How it changes over time

| Area | Today | After anki-bridge | Target (app) |
|------|-------|-------------------|--------------|
| Anki | desktop + AnkiWeb | desktop + AnkiDroid + **own sync server** | same |
| Access to cards | local MCP, only while Anki is open | **anki-bridge MCP** via connector, from any device | anki-bridge MCP + **REST** |
| Plan and log | tracker artifact with its database in Claude | same | **app** (Laravel + Inertia + Vue, PostgreSQL) on the VPS |
| Claude writes plan/log data to | the artifact database | the artifact database (scheduled tasks too) | **the app's MCP** |
| Cards from a conversation | file + import, or Claude via AnkiConnect | "add cards to Anki" through the connector | same; the app also links new cards to the mistakes that caused them |

## Daily flows (target)

- **Morning (before the quiet block):** a scheduled Claude task asks anki-bridge for today's phrases and stores them in the app as proposals for "5 do użycia". The owner picks.
- **After a conversation (phone, voice):** Claude lists mistakes and overused words and stores them in the app. On "add cards" it sends cards to anki-bridge (duplicates skipped, audio added). The app stores only the **note ids** of the new cards, linked to the mistakes that caused them.
- **Friday:** Claude combines anki-bridge's weekly stats with the app's data (conversations, mistakes, overused words) and writes the weekly summary and the replacement card into the app.

How the tracker works today and what moves to the app at which milestone: [tracker.md](tracker.md).

## Security

Main risks: someone else reading or changing the cards and the learning data, and losing cards. Concrete hosts, networks and firewall rules are in the private infra repo; here only the model. Why the machine-facing endpoints are outside Cloudflare Access: [decision 0004](decisions/0004-machine-endpoints-outside-access.md).

| Endpoint | Called by | Authentication | Extra layers |
|----------|-----------|----------------|--------------|
| anki-bridge sync host | desktop Anki, AnkiDroid | sync server's own login (one user, hashed password) | Cloudflare proxy, firewall accepts only Cloudflare, container without internet access |
| anki-bridge MCP host | claude.ai connector (chats, phone, scheduled tasks) | GitHub OAuth, allowlist of the owner's login; 401 without a token | Cloudflare proxy, firewall, security headers; uptime check alarms on anything but 401 |
| App UI (M9) | the owner in a browser | Cloudflare Access or the app's own login (M8 decides) | as other kostecki.dev apps |
| App MCP (M9) | claude.ai connector | same model as anki-bridge MCP | same |
| Tracker (until M10) | the owner, Claude | claude.ai account; the artifact and its database are private to it | none of ours |

**Accounts the whole system depends on:**

- **claude.ai:** holds the tracker and its data, and the connector session; whoever has it can read the tracker and reach the cards through anki-bridge.
- **GitHub:** its login is the only key to the MCP hosts.
- **Secrets** (sync password, OAuth app, ElevenLabs key) live only in Vaultwarden and in `.env` on the VPS, never in a repo, image or log.

**Damage limits by design:** anki-bridge has no delete tools (suspend only), never uploads a full sync (it only downloads into its own disposable working copy, [decision 0006](decisions/0006-bridge-redownloads-working-copy.md)), and never touches note types or templates; the collection is dumped nightly from the day it moves to the server (M4), with a tested restore before any tool can change it (M5).

## Boundary rules

1. **Only anki-bridge touches cards.** Neither the app nor Claude reaches Anki another way.
2. **The app stores Anki note ids, never copies of cards.** Card content always lives in Anki.
3. **anki-bridge knows nothing about the plan.** It takes parameters (e.g. phrases to exclude) and returns results, so it stays a reusable public project.
4. **Claude keeps no state.** What must last goes to the app or to Anki; skills hold rules only.
5. **Infra only hosts.** Every service is its own repo with Traefik labels and its own network.
