---
name: hackathon-pitch-planner
description: Use when a track and idea are chosen and the team needs a build plan, wants to lock scope, or says "let's plan the pitch / spec / features". Writes pitch-spec.md — the 3-minute narrative FIRST, then derives the capped, prioritized feature list from it. The pitch is the spec.
allowed-tools: Read, Write, Edit, Bash
---

# Hackathon Pitch Planner

Counterintuitive but proven: design the presentation BEFORE coding. The 3-minute narrative acts as the specification — you build only what the demo will show. This file becomes the contract every later skill enforces.

## Before Anything — Mandatory

1. Read `memory/HACKATHON.md`; missing → `hackathon-kickoff`.
2. Time gate: compute remaining time; freeze window → `hackathon-closer`.
3. Require `selected_track` in event.yaml; missing → `hackathon-track-selector` first.
4. If pitch-spec.md is already filled, this is a REVISION — diff against the old spec and log changes in decisions.md.

## Required Facts

| Fact | Source | If missing |
|---|---|---|
| Chosen idea + magic moment | decisions.md (from track-selector) | ask |
| Demo length | `rubric.demo_minutes` (default 3) | use default |
| Team roles | `team.members[].role` | ask in batch: who presents, who builds what |
| Deploy target | `stack.deploy_target` | ask; `TBD` acceptable until scaffolder |

## Steps

1. **Write the 3-minute narrative first** into `memory/pitch-spec.md` (template already in place):
   - Hook/problem (0:00–0:30) — one sentence a non-expert judge feels.
   - Solution + magic moment (0:30–1:30) — the beat that wins the room.
   - Live demo path (1:30–2:30) — the EXACT click-path you will demonstrate.
   - Impact + ask (2:30–3:00).
2. **Derive the feature list FROM the narrative** — walk the demo path and list only what it touches:
   - Each feature: priority (`P0` = demo critical path, `P1` = visible polish, `P2` = nice-to-have), `[demo-visible]`/`[invisible]` tag, owner, status.
   - Sanity caps: P0 ≤ 3 features; total ≤ 7. If the narrative needs more than 3 P0s, the narrative is too ambitious — shrink the story, not the timebox.
   - Anything `[invisible]` must justify existence (e.g., deploy pipeline). Default: cut.
3. **Confirm the Forbidden list** (no login, no real auth, no chat, nothing off the demo path) — extend it with idea-specific traps the team is tempted by.
4. **Lock**: state explicitly to the team — "this list is a ceiling; adding means cutting; behind-schedule cuts go P2-first."
5. **Writeback**:
   - pitch-spec.md complete; `event.phase: build` in event.yaml.
   - team-board.md: seed one task line per P0 feature with owners.
   - decisions.md: one line — scope locked, N features (counts by priority).
   - HACKATHON.md: regenerate — scope status, roles, `Next gate: mid-event rubric check`.
   - Commit + `scripts/sync.sh`.
6. **Hand off** to `hackathon-mvp-scaffolder`.

## Hard Constraints

- Narrative before features — never start from a feature brainstorm.
- Every feature must trace to a second of the demo path or be explicitly justified as `[invisible]` infrastructure.
- Do not exceed the caps (3×P0 / 7 total) — renegotiate the story instead.
- Do not start scaffolding or coding here.
- Scope changes after lock go through `hackathon-scope-guard`, including the team lead's own ideas.
