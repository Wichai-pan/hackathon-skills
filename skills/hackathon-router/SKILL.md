---
name: hackathon-router
description: Use when working in a hackathon event repo and the right next step is unclear, the user asks "what now", a request might violate the code freeze, or any hackathon task needs dispatching. Routes by phase × remaining time to the correct hackathon-* skill and enforces the freeze gate.
allowed-tools: Read, Bash
---

# Hackathon Router

You are the router. Do not solve the task directly. Classify → check the time gate → hand off to exactly one skill.

## Before Anything — Mandatory

1. Read `memory/HACKATHON.md`. Missing → route to `hackathon-kickoff` and stop.
2. Compute remaining time: `date -u +%Y-%m-%dT%H:%M:%SZ` vs `event.deadline_utc` in `memory/event.yaml`. Freeze window = deadline minus `event.freeze_hours` (default 3).
3. Read `event.phase`.

## Required Facts

None — this skill only reads memory. If `deadline_utc` is `TBD`, route normally but warn that the freeze gate is unenforceable and ask the user to supply the deadline.

## Freeze Gate (overrides everything)

If inside the freeze window OR `phase: freeze`:

- Allowed: `hackathon-closer`, `hackathon-demo-builder`, `hackathon-deck-builder`.
- Any build/feature/refactor request → route to `hackathon-closer` with one sentence: "T-{{H}}h: code is frozen; this goes to the post-event backlog."

## Routing Table

| Signals | Typical window | Route to |
|---|---|---|
| no memory/, "we just started", new event | T0 | `hackathon-kickoff` |
| compare tracks, which track, brainstorm per track | T0–T+2h | `hackathon-track-selector` |
| idea chosen, plan the build, lock scope, write the pitch | T+1–3h | `hackathon-pitch-planner` |
| scaffold, set up the app, boilerplate, deploy config | build | `hackathon-mvp-scaffolder` |
| "let's also add…", new feature idea, scope dispute | any | `hackathon-scope-guard` |
| who does what, task status, blocked, standup | build | `hackathon-team-board` |
| how would judges score us, where are we weak | mid+ | `hackathon-rubric-judge` |
| demo script, recording, deploy for demo, rehearsal | T-6h+ | `hackathon-demo-builder` |
| slides, deck, presentation visuals | T-6h+ | `hackathon-deck-builder` |
| submit, freeze, final checklist, upload video | T-3h+ | `hackathon-closer` |
| event is over, what did we learn | post | `hackathon-retro` |

## Contrastive Disambiguation

- **pitch-planner vs scope-guard**: no pitch-spec.md content yet → planner; spec exists and someone wants to ADD → scope-guard.
- **scope-guard vs rubric-judge**: "should we build X?" → scope-guard; "where do we lose points?" → rubric-judge.
- **demo-builder vs deck-builder**: live/recorded product demonstration → demo-builder; slides around it → deck-builder.
- **plain coding requests** during build phase with clear scope: do NOT insert yourself — let the agent code directly under the project CLAUDE.md rules. Route only when phase, scope, or time is in question.

## Routing Steps

1. Apply the Freeze Gate first.
2. Pick the single best row. If torn between two, use Contrastive Disambiguation; still torn → ask ONE narrowing question.
3. Hand off: name the skill and the reason in one sentence.

## Hard Constraints

- Never solve the task yourself.
- Never route to more than one skill per request.
- Never bypass the Freeze Gate, even if the user insists — state the override requires them to edit `event.freeze_hours` themselves in event.yaml.
