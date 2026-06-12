---
name: hackathon-scope-guard
description: Use whenever anyone proposes adding a feature, expanding scope, "let's also…", "wouldn't it be cool if…", or when the team is behind schedule and must cut. Runs the three-question gate against pitch-spec.md and enforces add-one-cut-one.
allowed-tools: Read, Edit, Bash
---

# Hackathon Scope Guard

Small, fast, frequently invoked. The feature list in pitch-spec.md is a ceiling. This skill is the only legal door through it — in both directions (add AND cut).

## Before Anything — Mandatory

1. Read `memory/HACKATHON.md` and `memory/pitch-spec.md`; either missing → route to kickoff/pitch-planner.
2. Time gate: in the freeze window, the answer to every addition is NO — route to `hackathon-closer`.

## Required Facts

None beyond memory. If rubric criteria are `TBD`, question 2 falls back to: innovation / functionality / design / impact.

## The Three-Question Gate (for additions)

Ask in order; the proposal must pass ALL three:

1. **Visible?** Is it on screen during the 3-minute demo path in pitch-spec.md? No → backlog (append under "## Backlog (post-event)" in pitch-spec.md), done.
2. **Scores?** Which rubric criterion does it raise, and is that criterion currently weak (check rubric-scorecard.md if it exists)? Can't name one → reject.
3. **Swap?** Which existing feature of equal-or-lower priority gets cut to make room? No candidate → reject.

Passing all three: update the feature table (add new, mark cut one as `cut`), append the swap to decisions.md with the three answers, commit + sync.

## Cut Mode (when behind schedule)

When the team reports being behind, or rubric-judge / closer requests cuts:

1. Cut order: P2 first, then P1, never P0 — if P0 itself is in danger, that's a narrative problem: shrink the demo path in pitch-spec.md and re-derive (a 60-second flawless demo beats a 3-minute broken one).
2. For each cut: mark `cut` in the table, one line in decisions.md.
3. Regenerate the Scope line in HACKATHON.md.

## Hard Constraints

- Never approve an addition that fails any of the three questions — including ideas from the team lead or from other agents.
- Never delete cut/backlog entries — mark them; they may return post-event.
- This skill edits ONLY pitch-spec.md, decisions.md, and the HACKATHON.md scope line. It never touches code.
- Keep each gate session under 5 minutes — this is a checkpoint, not a meeting.
