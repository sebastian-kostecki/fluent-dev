# Roadmap

Small steps; each milestone is useful on its own. Dates are targets, not promises.

| # | Milestone | Where | Status |
|---|-----------|-------|--------|
| M1 | anki-bridge sync server runs locally, `test` profiles sync both ways | bridge, phase 1 | **done** (2026-12-04) |
| M2 | anki-bridge MCP read-only, locally, with GitHub OAuth | bridge, phase 2 | next |
| M3 | Images in CI, deployed to the VPS, reachable over HTTPS | bridge phase 3 + infra phases A–B | |
| M4 | Real collection moved to own sync server; connector added in claude.ai | bridge phases 4–5 | |
| M5 | Write tools + audio; backups and monitoring | bridge phases 6–7 + infra phases C–D | |
| M6 | Scheduled tasks: today's phrases every weekday, weekly summary on Friday | infra phase E | |
| M7 | anki-bridge v1.0.0, showable README | bridge phase 8 | |
| M8 | App spec agreed: MVP scope, data model, migration from the tracker | `context/foundation/app/` | |
| M9 | App MVP: today's plan, daily log, mistakes, "5 do użycia", import of the tracker backup, MCP for Claude | app repo | |
| M10 | App replaces the tracker; anki-bridge REST adapter for the app | app + bridge | |

## Rules

- The tracker stays in use until M10. Nothing in the learning routine changes before the related milestone is done.
- Start M8 only after M6 works for a few weeks: the routine should settle before it becomes an app.
- Each milestone ends with a short note in the status column (date, what changed).
