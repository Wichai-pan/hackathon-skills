---
name: hackathon-track-selector
description: Use when the team needs to choose a hackathon track, compare tracks, brainstorm what to build per track, or decide where their skills best fit. Produces a decision matrix (2–3 ideas per track, magic moment, skill match, competition density, rubric fit) and locks one track into event.yaml within 60 minutes.
allowed-tools: Read, Write, Edit, Bash
---

# Hackathon Track Selector

Compress the "which track, which idea" debate into a ≤60-minute structured decision. Track choice = choosing your competition density and judge pool, not just your topic.

## Before Anything — Mandatory

1. Read `memory/HACKATHON.md`; missing → route to `hackathon-kickoff`.
2. Compute remaining time vs `event.deadline_utc`. If freeze window → route to `hackathon-closer`.
3. If `selected_track` is already set in event.yaml, STOP and confirm: re-running means a pivot — require an explicit "yes, pivot" and log it in decisions.md.

## Required Facts

| Fact | event.yaml key | If missing |
|---|---|---|
| Track list (names at minimum) | `tracks` | ask in one batch |
| Prizes / judges per track | `tracks[].prizes`, `tracks[].judges` | ask; `TBD` acceptable |
| Rubric criteria | `rubric.criteria` | ask; if unpublished, assume innovation / functionality / design / impact |
| Team skills | `team.members[].skills` | should exist from kickoff |

## Steps

1. **Generate 2–3 candidate ideas per track** (fast, breadth over depth). For each: one-line concept + one-line **magic moment** (the 10-second demo beat that makes judges look up).
2. **Score the matrix** — for each track, 1–5 on:
   - **Skill match**: can THIS team build the magic moment with stack they already know?
   - **Demo impact**: is the magic moment visible and visceral in 3 minutes?
   - **Rubric fit**: which criteria does it naturally max? (judges weight presentation/design/impact heavily — often ~70% vs ~30% technical)
   - **Competition density**: popular tracks are crowded; estimate from event size and track prominence (sponsor headline track = crowded).
   - **Buildability in remaining time**: hard 24/48h reality check.
3. **Present the matrix** as one table + a one-paragraph recommendation. The TEAM decides — present, recommend, wait for the call.
4. **Writeback** after the decision:
   - `event.yaml`: `selected_track`, `event.phase: ideation → build` stays until pitch lock.
   - `decisions.md`: one line — chosen track + chosen idea + WHY, plus one-line summaries of the runner-up ideas (pivot insurance — this must be in committed memory, not .agent/).
   - `HACKATHON.md`: regenerate with magic moment line and `Next gate: pitch lock (target T0+3h)`.
   - Commit + `scripts/sync.sh`.
5. **Hand off** to `hackathon-pitch-planner`.

## Hard Constraints

- Hard cap: present the matrix within the session; do not research any single idea longer than ~10 minutes. Breadth now, depth after pitch lock.
- Do not pick the track yourself — recommend with reasons, the team decides.
- Do not start designing the architecture or writing code.
- Runner-up ideas go to decisions.md (committed), never only to .agent/.
