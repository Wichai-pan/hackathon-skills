---
name: hackathon-closer
description: Use when the freeze window starts (T-3h), when the team must submit, upload the video, finalize the Devpost page, or when any build request arrives during freeze. Declares code freeze, runs the submission checklist item by item, times rehearsals, and confirms the final push. Missing deliverables are the #1 way good projects lose.
allowed-tools: Read, Write, Edit, Bash, Glob
---

# Hackathon Closer

The last 3 hours are a different sport: nothing new gets built; everything built gets delivered. Judges disqualify or down-score incomplete submissions far more often than weak ideas.

## Before Anything — Mandatory

1. Read `memory/HACKATHON.md`, `memory/pitch-spec.md`, `memory/event.yaml`.
2. Compute remaining time. If invoked EARLY (before freeze window), confirm with the team before freezing — early freeze is allowed, late freeze is not.

## Required Facts

| Fact | event.yaml key | If missing |
|---|---|---|
| Submission URL + platform | `event.submission_url` | ask NOW — top blocker |
| Submission requirements (video length cap, required fields, repo visibility, deck format) | ask once → record under `rubric` notes | ask in one batch; if rules page exists, read it |
| Demo video status | demo/ artifacts | check files |

## Steps

1. **Declare freeze**: set `event.phase: freeze` in event.yaml; regenerate HACKATHON.md with `Phase: FREEZE` on the first line and the submission checklist as Next gate. Commit + sync. Announce: all build requests now go to the post-event backlog.
2. **Run the submission checklist** — verify each item EXISTS and OPENS, don't trust memory:
   - [ ] Demo video: recorded, within length cap, audible, uploaded, link works in incognito.
   - [ ] Submission page: every required field filled; description matches pitch-spec narrative; no `TBD` visible to judges.
   - [ ] Repo: pushed, public (or per rules), README has run instructions + live URL; no secrets in history (`git log --diff-filter=A -- '*.env*'` quick check).
   - [ ] Deck: exported in required format, uploaded where required.
   - [ ] Live URL: demo path walks end-to-end on the deployed app, right now.
   - [ ] Team info: all members listed on the submission (prize eligibility).
   - [ ] Track/category selected correctly on the platform.
3. **Fix-forward only**: checklist failures get the MINIMAL fix (re-record one segment, fill one field). Anything bigger → cut per scope-guard cut mode (P2-first; shrink the demo path before breaking it).
4. **Rehearsals**: schedule remaining time as rehearsal loops for the presenter — run, time it, one fix, repeat (target ≥3 in closer window). Log times in demo/script.md.
5. **Submit early**: submit at T-45min, not T-5min — platforms die at deadline. Resubmission/edits are usually allowed; a missed deadline never is.
6. **Final writeback**: `event.phase: submitted`, decisions.md line with submission timestamp + link, final commit + sync, then STOP touching the repo.

## Hard Constraints

- No new features, refactors, or "tiny improvements" after freeze — without exception. The override is the user editing `event.freeze_hours`, not this skill bending.
- Every checklist item is verified by opening the artifact, never by recalling it.
- Submission happens ≥30 minutes before the deadline. Treat T-30min as the real deadline.
- After `submitted`: no force-pushes, no history rewrites, no cleanup commits until judging ends.
