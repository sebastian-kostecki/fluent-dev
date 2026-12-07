# Drafts

Skill texts prepared for a later milestone. Not in use: `claude/skills/` holds what runs in claude.ai today.

| Draft | For | On the switch day |
|-------|-----|-------------------|
| `slowa-dnia-anki/SKILL.md` | M4: the skill reads Anki through anki-bridge (`daily_phrases`, `today_status`, `week_stats`, `search_notes`) and runs without a person | paste into claude.ai, move over `claude/skills/slowa-dnia-anki/SKILL.md`, commit ([transitions.md](../../context/foundation/transitions.md), M4) |

Bridge contracts it relies on: `bridge/context/2026-12-04-anki-bridge-plan.md` as of the `skills-audit` change (2026-12-07) plus the passive group, `today_status` and the `week_stats` additions (same day, [claude.md](../../context/foundation/claude.md), "Added after the audit"). If M2 or M5 changes a field name, update the draft before M4. `mature`, `by_deck` and `by_note_type` arrive only with M5; the draft treats them as optional.
