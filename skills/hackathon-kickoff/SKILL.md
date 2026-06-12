---
name: hackathon-kickoff
description: Use when a hackathon has just started, a new event repo is needed, memory/HACKATHON.md does not exist, or the user mentions kickoff, new hackathon, event setup, or initializing the team repo. Creates the event repo skeleton, memory/ state files, project CLAUDE.md, and batch-collects event facts into event.yaml.
allowed-tools: Read, Write, Edit, Bash, Glob
---

# Hackathon Kickoff

Create the per-event project repo and its shared memory. This skill defines the memory format every other skill depends on. Run it exactly once per event.

## Before Anything — Mandatory

1. If `memory/HACKATHON.md` already exists in the target repo, STOP — kickoff already ran. Offer `hackathon-router` instead.
2. Record current UTC time: `date -u +%Y-%m-%dT%H:%M:%SZ`.

## Required Facts

Batch-ask ALL missing fields in ONE round. Write answers to `memory/event.yaml` immediately. `TBD` is an acceptable answer — record it and move on.

| Fact | event.yaml key | Must-ask |
|---|---|---|
| Event name | `event.name` | yes |
| Deadline (date + time + timezone → convert to UTC) | `event.deadline_utc` | yes |
| Team members (name, skills, intended role) | `team.members` | yes |
| Known tracks (names; prizes/judges if known) | `tracks` | yes |
| Rubric criteria + weights if published | `rubric.criteria` | if available |
| Submission platform/URL (Devpost etc.) | `event.submission_url` | if available |
| Preferred stack + deploy target | `stack.*` | if available |
| Repo location (new dir path, or current dir) | — | yes |

## Steps

1. **Create the repo skeleton** at the chosen path:

```
<event-repo>/
├── CLAUDE.md            ← from templates/project-claude.md
├── .gitignore           ← from templates/project-gitignore
├── memory/
│   ├── HACKATHON.md     ← from templates/HACKATHON.md
│   ├── event.yaml       ← from templates/event.yaml
│   ├── pitch-spec.md    ← from templates/pitch-spec.md (placeholders left for pitch-planner)
│   ├── team-board.md    ← from templates/team-board.md
│   ├── decisions.md     ← from templates/decisions.md
│   └── rubric-scorecard.md ← from templates/rubric-scorecard.md
├── scripts/sync.sh      ← from templates/sync.sh (chmod +x)
├── app/core/  app/glue/ demo/   (empty dirs with .gitkeep)
└── .agent/              (local scratch, gitignored)
```

2. **Fill templates**: replace every `{{PLACEHOLDER}}` with collected facts; unknown → `TBD`. Compute `FREEZE_AT_UTC = deadline_utc - freeze_hours`. Set `event.phase: ideation` if tracks are known, else `setup`.
3. **Write HACKATHON.md** with remaining hours, roles line, and `Next gate: track selection (target T0+1h)`.
4. **Git init + first commit** on `main`; if the user provides a remote, add it and push so teammates can clone.
5. **Brief the team** (final output): one paragraph — repo path, deadline in UTC and local time, freeze time, the next two gates (track selection, pitch lock), and the clone/install commands for teammates:
   - `npx skills add a-green-hand-jack/hackathon-skills -g -y`
   - `git clone <remote>`

## Hard Constraints

- Do not run twice on the same repo.
- Do not skip the deadline question — every other skill's time gate depends on `deadline_utc`. If genuinely unknown, set `TBD` AND list it as the top blocker in HACKATHON.md.
- Do not start ideation, scaffolding, or coding here — hand off to `hackathon-track-selector`.
- Ask all questions in one batch; never drip-feed.
