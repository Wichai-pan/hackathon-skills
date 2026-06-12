---
name: hackathon-team-board
description: Use when teammates report starting/finishing/being blocked on a task, when roles need assigning, for a quick standup summary, or to detect two people working the same thing. Maintains team-board.md (one task per line, per-line ownership) and the blockers line in HACKATHON.md.
allowed-tools: Read, Edit, Bash
---

# Hackathon Team Board

Lightweight task state for a ≤5-person team across humans AND their agents. One task per line; the line belongs to its owner — this makes git rebases conflict-free.

## Before Anything — Mandatory

1. Read `memory/HACKATHON.md` and `memory/team-board.md`; missing → kickoff.
2. Time gate: freeze window → only closer-related task updates allowed; everything else routes to `hackathon-closer`.
3. `scripts/sync.sh` BEFORE editing (pull latest board) and immediately AFTER (push) — the board is only useful when fresh.

## Required Facts

| Fact | Source | If missing |
|---|---|---|
| Team members + roles | `event.yaml team.members` | ask once, write back |

Solo participant? This skill is optional — offer to skip board upkeep and only track blockers in HACKATHON.md.

## Operations

- **update**: teammate says "starting X / done with X / blocked on X" → update that line's state (`todo|doing|blocked|done`), add a ≤10-word note. New tasks must trace to a pitch-spec feature or a closer checklist item; anything else → `hackathon-scope-guard` first.
- **standup**: produce a ≤10-line summary — done since last standup, in flight, blocked (with who can unblock), and time vs next gate. No prose padding.
- **collision check**: two lines, same area, both `doing` → flag it, propose who continues based on roles.
- **role assign**: fill `team.members[].role` (presenter / frontend / backend / agent-ops). The presenter role must be assigned by pitch lock — presenting is the highest-weight job in the rubric.

After any edit: if blockers changed, regenerate the Blockers line in HACKATHON.md. Commit + sync.

## Hard Constraints

- Edit only team-board.md, the HACKATHON.md blockers/roles lines, and `team.members` in event.yaml.
- Never reorder or rewrite other owners' lines (line ownership = merge safety).
- No task estimates, burndowns, or process ceremony — states and blockers only.
- A `blocked` line older than 1 hour must be escalated in the standup output, not silently kept.
