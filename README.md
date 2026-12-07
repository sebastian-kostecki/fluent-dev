# fluent-dev

Umbrella repo for my English-learning system: a speaking-first plan for a developer, Anki for memory, Claude as the conversation partner.

This repo holds **project-wide documentation only**. Code lives in separate repositories, cloned next to the docs:

| Directory | Repo | Visibility | What it is |
|-----------|------|------------|------------|
| `bridge/` | [anki-bridge](https://github.com/sebastian-kostecki/anki-bridge) | public | Self-hosted Anki sync server + MCP server, so Claude can use the Anki collection without Anki running on a desktop |
| `app/` | `fluent-dev-app` (not created yet) | private (to decide) | Future web app that replaces the current tracker ("Codzienny angielski") |
| `infra/` | `kostecki-dev-infra` | private | Hosting: Traefik, networks, backups, monitoring; holds the anki-bridge deployment plan |

## Getting started

```bash
git clone git@github.com:sebastian-kostecki/fluent-dev.git
cd fluent-dev
./scripts/clone.sh        # clones or updates everything in repos.txt
```

`bridge/`, `app/` and `infra/` are git-ignored here: commit in the repo whose files you change. If you already have `kostecki-dev-infra` checked out next to this repo, link it instead of cloning twice: `ln -s ../kostecki-dev-infra infra`.

## Documentation

| File | Read when |
|------|-----------|
| [context/foundation/architecture.md](context/foundation/architecture.md) | Who owns what, how the pieces talk, boundary rules |
| [context/foundation/roadmap.md](context/foundation/roadmap.md) | Milestones from today's tracker to the app |
| [context/foundation/workflow.md](context/foundation/workflow.md) | How work goes from a milestone to commits (10xDevs skill chain) |
| [context/foundation/decisions/](context/foundation/decisions/) | Why things are the way they are |
| [context/foundation/tracker.md](context/foundation/tracker.md) | How today's tracker artifact works, its data, and how each part moves to the app |
| [context/foundation/claude.md](context/foundation/claude.md) | What Claude does: skills, scheduled tasks, connectors, what each reads and writes |
| [context/foundation/glossary.md](context/foundation/glossary.md) | Terms of the learning routine (gotowiec, "5 do użycia", etap vs plan version, ...) |
| [context/foundation/transitions.md](context/foundation/transitions.md) | What changes in the daily routine at M4, M6, M10 and how to go back |
| [context/foundation/app/README.md](context/foundation/app/README.md) | Spec draft of the future app (today's tracker as the prototype) |
| `bridge/context/` | anki-bridge implementation plan and its changes |

Docs follow the 10xDevs `context/` layout: `foundation/` for living docs, `changes/` for in-flight cross-cutting work, `archive/` for finished changes.
