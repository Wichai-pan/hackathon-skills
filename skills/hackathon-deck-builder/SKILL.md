---
name: hackathon-deck-builder
description: Use when the team needs presentation slides, a pitch deck, or submission-page visuals. Renders the ALREADY-LOCKED pitch-spec narrative into slides — visual work only, no new storyline. Start no later than T-6h.
allowed-tools: Read, Write, Edit, Bash, Glob
---

# Hackathon Deck Builder

The narrative was locked in pitch-spec.md at T+3h. This skill only visualizes it. If the deck "needs a different story", that's a pitch-spec revision (rare, logged) — not a deck decision.

## Before Anything — Mandatory

1. Read `memory/HACKATHON.md`, `memory/pitch-spec.md`, and `memory/rubric-scorecard.md` if present; pitch-spec missing → `hackathon-pitch-planner`.
2. Time gate: freeze-legal skill.

## Required Facts

| Fact | Source | If missing |
|---|---|---|
| Slide count / time limit / template mandated by event | ask once → store under `rubric` notes | ask in one batch |
| Presentation format (live talk / video voiceover / submission page only) | ask | ask in same batch |

## Tooling (graceful degradation)

1. If a local high-fidelity slide skill is available (e.g., `huashu-design` / `slides`), use it.
2. Else if the team repo has Slidev/Marp set up, use that.
3. Else: a single self-contained `demo/deck.html` (plain HTML/CSS, no build step) or clean Markdown export. Never block on tooling.

## Slide Skeleton (default 6 slides for a 3-min pitch)

1. **Hook** — the problem, one line, one image. No team intro slide; say names while it shows.
2. **Solution** — what it is + the magic moment, one sentence each.
3. **DEMO** — a handoff slide; the demo itself is the centerpiece, slides get out of the way.
4. **How it works** — ONE architecture visual, ≤5 labeled boxes. Depth belongs in Q&A.
5. **Impact** — who benefits, what changes; tie to the track's theme explicitly.
6. **Ask/close** — team, links (live URL, repo), one-line memory hook.

Rules: ≤20 words per slide body; numbers and screenshots over text; every slide must survive the projector test (back-row legible); visual consistency over decoration.

## Steps

1. Map pitch-spec narrative beats onto the skeleton; pull real screenshots from the deployed app (never mockups when the product exists).
2. If rubric-scorecard.md flags a weak criterion (e.g., impact), give that slide disproportionate care — the deck is the cheapest score-raiser.
3. **Visual validation is mandatory**: render and LOOK at every slide (screenshot or open in browser). Build success ≠ visual success.
4. Export to the format the event demands (PDF for upload is the safe default) into `demo/`.
5. Writeback: decisions.md one line; team-board update; commit + sync.

## Hard Constraints

- No new narrative, claims, or features not in pitch-spec.md.
- Never present unverified numbers — if a metric is estimated, label it.
- ≤8 slides total, hard cap, regardless of time limit.
- Do not skip visual validation; do not ship a deck nobody has rendered.
- Deck polish never preempts demo rehearsal time — if forced to choose, rehearsal wins.
