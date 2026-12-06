# 0002. Anki stays the spaced-repetition engine

**Date:** 2026-12-06
**Status:** accepted

## Context

The future app could implement its own spaced repetition (e.g. an FSRS library) and drop Anki.

## Decision

Keep Anki (AnkiDroid, desktop, own sync server) as the only place for cards and reviews. The app reaches cards through anki-bridge and stores note ids only.

## Consequences

- AnkiDroid works offline and its scheduler is mature; ~500 notes and their review history stay where they are.
- The app stays smaller: no review UI, no scheduler, no media sync.
- anki-bridge is a hard dependency of the app; its availability is monitored.
- Revisit only if the app must work offline on the phone without Anki.
