# 0005. Every rule about cards has one home

**Date:** 2026-12-07
**Status:** accepted

## Context

The skills audit (`context/archive/skills-audit/audit.md`) found the rules for picking "słowa dnia" in five places (the skill, the tracker's prompt, the bridge plan, the bridge code, two docs) and the card HTML formats in five tracker prompts, with the bridge plan knowing only two of five variants. The copies already differed, and the M4 switch would have left the skill and the prompts describing tools that no longer exist.

## Decision

Each rule lives in exactly one component; the others call it or describe it, never restate it.

- **anki-bridge** owns everything about cards: which notes are phrase candidates and in what order, how `en`, `pl` and `wrong` are read from every note type, the HTML formats of new cards (structured input to `add_cards`), duplicate detection, audio, the weekly numbers. Tag lists, deck, note type and field names are its configuration.
- **The skill `slowa-dnia-anki`** owns the tracker side: which days' `use` to exclude, the shapes of the `anki` and `ankiStats` documents, how to write them, the summary's tiles and tips. It holds no card rules.
- **The tracker's prompts** (the app's from M10) own the learning routine: what to turn into cards after a conversation and with which tags, conversation, sparring and drill rules, which phrases count as used. They call the skill or the tools for the rest.
- **The tracker's UI** (the app's) owns what it offers to click, including `Try` alternatives for "5 do użycia".

The full table is section 4 of the audit; `context/foundation/claude.md` keeps the current state.

## Consequences

- The skill moves to anki-bridge at M4, not M6 (roadmap updated); the tracker is republished once at M6 with thin Anki prompts.
- Bridge contracts grow in M2 and M5 (key-phrase reading, cloze excluded from `daily_phrases`, `week_stats` ratings and hard threshold, `search_notes` total, structured `add_cards`), all generic, so anki-bridge stays reusable and knows nothing about the plan (boundary rule 3).
- A change to a card rule is made in bridge and nowhere else; a prompt or the skill that restates one is a bug.
