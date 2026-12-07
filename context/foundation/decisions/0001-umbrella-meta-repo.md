# 0001. Umbrella meta-repo instead of a monorepo or submodules

**Date:** 2026-12-06
**Status:** accepted

## Context

The project has three parts: anki-bridge (public, portfolio), a future app (visibility to decide) and project-wide docs that include a personal learning plan (private). kostecki-dev-infra already follows "one repo per application, no monorepo, no submodules", and every app has its own CI, images and deploy.

## Decision

`fluent-dev` is a private umbrella repo with documentation only. Sub-repos are listed in `repos.txt`, cloned into git-ignored directories by `scripts/clone.sh`, and stay fully independent.

## Consequences

- Each repo keeps its own visibility: anki-bridge public, docs private.
- Matches the infra convention; deployment of each app is unchanged.
- Versions across repos are not pinned. Acceptable with one author and an API boundary (REST, note ids) between bridge and app.
- Revisit if bridge and app start needing coordinated releases on most changes (shared package, shared database); then consider submodules or a shared library.
