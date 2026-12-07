# 0006. anki-bridge downloads its working copy again on its own

**Date:** 2026-12-07
**Status:** accepted (refines "no automatic full sync" in [0004](0004-machine-endpoints-outside-access.md) and the architecture's damage limits)

## Context

anki-bridge works on its own copy of the collection and syncs it with the sync server before and after every operation. Any change of a note type or template on the desktop makes the server's collection need a full sync. Until now anki-bridge then failed with `full_sync_required` and waited for a person to wipe its working copy. From M6 scheduled tasks call it with nobody present: one edit of a note type on the desktop would stop the morning proposals and the weekly summary until someone noticed.

The danger of a full sync is in its direction. An **upload** from the wrong side overwrites the collection on the server and then on every device. A **download** into anki-bridge's working copy replaces only that copy, which is disposable by design: it never holds anything that is not on the server, as long as its last sync back succeeded.

## Decision

- anki-bridge **never uploads** a full sync.
- On "full sync required" it **downloads** the collection into its working copy when that copy holds nothing unsynced: it is empty, or the last sync back succeeded and nothing changed since. It logs the download and goes on.
- It does **not** download when the server's collection is empty (the library then asks for a full upload): it fails with `full_sync_required`.
- In every other case (e.g. a write whose sync back failed) it fails with `full_sync_required`, as before, and a person resolves it from the desktop.

## Consequences

- Scheduled tasks survive schema changes made on the desktop.
- The damage limits still hold: a wrong tool call can lose at most the working copy, which the next sync rebuilds from the server.
- anki-bridge must track whether its working copy has unsynced changes; the full-sync guard test covers both branches (bridge phase 2, M2).
