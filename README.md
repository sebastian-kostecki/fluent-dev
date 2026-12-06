# fluent-dev

Umbrella repo for my English-learning system: a speaking-first plan for a developer, Anki for memory, Claude as the conversation partner.

This repo holds **project-wide documentation only**. Code lives in separate repositories, cloned next to the docs:

| Directory | Repo | Visibility | What it is |
|-----------|------|------------|------------|
| `bridge/` | [anki-bridge](https://github.com/sebastian-kostecki/anki-bridge) | public | Self-hosted Anki sync server + MCP server, so Claude can use the Anki collection without Anki running on a desktop |
| `app/` | `fluent-dev-app` (not created yet) | private (to decide) | Future web app that replaces the current tracker ("Codzienny angielski") |
| — | `kostecki-dev-infra` | private | Hosting: Traefik, networks, backups, monitoring; holds the anki-bridge deployment plan |

## Getting started

```bash
git clone git@github.com:sebastian-kostecki/fluent-dev.git
cd fluent-dev
./scripts/clone.sh        # clones or updates everything in repos.txt
```

`bridge/` and `app/` are git-ignored here: commit in the repo whose files you change.

## Documentation

| File | Read when |
|------|-----------|
| [docs/architecture.md](docs/architecture.md) | Who owns what, how the pieces talk, boundary rules |
| [docs/roadmap.md](docs/roadmap.md) | Milestones from today's tracker to the app |
| [docs/decisions/](docs/decisions/) | Why things are the way they are |
| [docs/app/README.md](docs/app/README.md) | Spec draft of the future app (today's tracker as the prototype) |
| `bridge/docs/superpowers/plans/` | anki-bridge implementation plan |
