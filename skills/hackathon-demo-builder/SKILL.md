---
name: hackathon-demo-builder
description: Use when it's time to prepare the demo — demo script, shot list, screen recording, demo video, deploying for the live demo, rehearsal plan, or failure fallbacks. Produces demo/script.md and demo/recording-checklist.md and executes the deploy. Start no later than T-6h.
allowed-tools: Read, Write, Edit, Bash, Glob
---

# Hackathon Demo Builder

The demo video is the judges' first impression; the live demo is the highest-variance 3 minutes of the event. This skill scripts both, de-risks both, and ships the deploy.

## Before Anything — Mandatory

1. Read `memory/HACKATHON.md`, `memory/pitch-spec.md`; missing → kickoff/pitch-planner.
2. Time gate: this skill is freeze-legal. If it's earlier than T-8h, ask whether the P0 path actually runs end-to-end first — demos of half-built paths waste rehearsal.

## Required Facts

| Fact | Source | If missing |
|---|---|---|
| Demo length + format (video / live / both) | `rubric.demo_minutes`, ask format | ask in one batch |
| Deploy target | `stack.deploy_target` | ask; if `TBD` this is now the #1 blocker |
| Who drives the demo | `team.members[].role` (presenter) | ask |
| Recording tool available | ask once | default: OS-native screen recorder |

## Steps

1. **Shot-by-shot script** → `demo/script.md`. Source narrative: pitch-spec (do NOT invent a new story). One row per ~20 seconds: timestamp / what's on screen / who acts / spoken line. The magic moment gets the longest single beat. Open on the product, not a slide.
2. **Recording checklist** → `demo/recording-checklist.md`:
   - Clean desktop, notifications OFF, no other windows/tabs/bookmarks visible, browser zoom for projector legibility, fresh seeded fake data.
   - Record in ≤40s segments (re-record one beat, not the whole take); target length = demo_minutes minus 15s buffer.
   - Final check: audio levels, no dead seconds at start/end, filename + upload location per submission rules.
3. **Failure fallbacks** — for EVERY live-demo step that touches network/API/deploy, write its fallback into script.md: pre-recorded segment of that beat, local fallback URL, or seeded-state shortcut. Rule: any single failure costs ≤10 seconds on stage.
4. **Deploy now**: execute the deploy to `stack.deploy_target`, verify the demo path on the LIVE URL (not localhost), write the URL into script.md and event.yaml. Deploys break at T-2h; that's why this runs at T-6h.
5. **Rehearsal plan**: ≥3 timed runs for the presenter (target: ≥5 across the team), each followed by one fix. Log run times in script.md.
6. **Writeback**: decisions.md one line (deploy URL + format decision); team-board updates; commit + sync.

## Hard Constraints

- The script follows pitch-spec.md narrative — no new storyline this late.
- No live typing of commands on stage; no terminal demos unless the product IS a terminal tool.
- Never demo from localhost when a deploy target exists; never rely on conference Wi-Fi without a fallback.
- Recording starts no later than T-3h regardless of feature completeness — record what works.
- Do not add features to make the demo better — that's `hackathon-scope-guard`'s door, and it's closed near freeze.
