---
name: hackathon-rubric-judge
description: Use when the team asks "how would judges score us", "where are we weak", mid-event progress checks, or before the freeze. Simulates judges scoring the CURRENT project state against the rubric and writes a gap-ranked fix list to rubric-scorecard.md. Run at mid-event, T-8h, and pre-freeze.
allowed-tools: Read, Write, Edit, Bash, Glob
---

# Hackathon Rubric Judge

Simulate the judging panel against what exists RIGHT NOW — not the vision. Persona: a judge who has seen 40 projects today, gives you 3 minutes of attention, and scores what they can see and click, not your codebase.

## Before Anything — Mandatory

1. Read `memory/HACKATHON.md`, `memory/pitch-spec.md`; missing → kickoff/pitch-planner.
2. Time gate: this skill MAY run during freeze (it informs closer priorities) but must then recommend only freeze-legal fixes (demo/deck/submission), no code.

## Required Facts

| Fact | event.yaml key | If missing |
|---|---|---|
| Rubric criteria + weights | `rubric.criteria` | ask once; unpublished → use innovation / functionality / design / impact, equal weights, and SAY you assumed it |
| Judge backgrounds | `tracks[].judges` | optional; technical judges shift weight to implementation, business judges to impact/presentation |

## Steps

1. **Inspect actual state**: run `./run.sh`, walk the demo path from pitch-spec.md, look at the UI, check deploy status, check feature table statuses. Score reality, not the plan.
2. **Score per criterion** (1–10 + one-sentence justification), judging only what a judge experiences in 3 minutes. Remember the empirical weighting: presentation/design/impact often carry ~70% of the real decision vs ~30% technical depth — if weights are unpublished, do not let technical excellence mask a weak story.
3. **Identify the gaps**: lowest weighted scores first. For each gap, list the cheapest action that raises it (judges reward completeness across ALL criteria over excellence in one).
4. **Rank fixes by points-per-hour**: estimated score gain ÷ estimated hours, against the remaining time budget. Flag any fix that violates scope (→ must pass `hackathon-scope-guard`).
5. **Writeback**: overwrite `memory/rubric-scorecard.md` (this skill owns it): timestamp, score table, gap-ranked actions. One summary line to decisions.md. Commit + sync.
6. **Output**: the scorecard table + the top 3 actions, each with its rubric criterion and time cost. If the #1 gap is presentation/demo and it's past mid-event, say explicitly: stop coding, start polishing the story.

## Hard Constraints

- Score the current state only — never the roadmap. Unbuilt features score zero.
- Never recommend a fix without naming its criterion and time cost.
- Fixes that add features are routed through `hackathon-scope-guard`, not approved here.
- Do not implement fixes — recommend and rank only.
- Do not soften scores to be nice; a 4/10 demo flagged at T-10h is a gift, at T-1h it's an autopsy.
