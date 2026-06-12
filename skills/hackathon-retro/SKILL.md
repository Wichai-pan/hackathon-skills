---
name: hackathon-retro
description: Use when the event has ended — results announced or submission closed — and the team wants a retrospective, lessons learned, or to improve the skills for next time. 30-minute structured retro; writes lessons to the event repo and improvement issues back to the hackathon-skills repo.
allowed-tools: Read, Write, Edit, Bash, Glob
---

# Hackathon Retro

Thirty minutes, while memory is fresh. Two outputs: what THIS team does differently next time, and what the SKILLS should do differently next time.

## Before Anything — Mandatory

1. Read all of `memory/` — especially decisions.md (the decision trail IS the retro raw material) and rubric-scorecard.md vs actual results.
2. No time gate — the event is over.

## Required Facts

| Fact | If missing |
|---|---|
| Result (placement, prizes, judge feedback verbatim if any) | ask once; record in decisions.md |

## Steps

1. **Reconstruct the timeline** from decisions.md + git log (`git log --format='%cI %s'`): when was the track locked, scope locked, first deploy, freeze, submit — vs the targets (T+1h / T+3h / T+4h / T-3h / T-45min).
2. **Score the process** (not the people), one line each:
   - Which gate slipped the most, and what did the slip cost downstream?
   - Scope: how many adds passed scope-guard, how many cuts; was the P0 cap respected?
   - Prediction error: rubric-scorecard estimates vs actual judge response — where was the simulated judge wrong?
   - What got rebuilt or thrown away (waste signal)?
3. **Three keeps, three changes** — concrete, next-event-actionable. Write to `memory/retro.md` in the event repo, commit.
4. **Skills writeback**: for each "change" that is a process gap (not a team gap), draft one improvement note — target skill, observed failure, proposed edit. Save under `.agent/retro-issues/` and offer to file them as GitHub issues on the hackathon-skills repo.

## Hard Constraints

- 30 minutes total — depth caps, no blame, decisions over feelings.
- Lessons about the TEAM go to the event repo; lessons about the PROCESS go to the skills repo. Don't mix.
- Verbatim judge feedback is recorded unedited before any interpretation.
