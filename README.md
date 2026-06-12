# hackathon-skills

Agent skills that turn the consensus winning-hackathon workflow into enforced process gates: track selection → pitch-first planning → scope-capped MVP build → rubric alignment → demo/deck → freeze and submit.

Built on three mechanisms most teams lack under pressure:

1. **Time-First Contract** — every skill computes remaining time before acting; the last 3 hours are a hard code-freeze gate.
2. **Ask-Once persistence** — event facts (deadline, tracks, rubric, team) live in `memory/event.yaml`; no agent asks the same question twice.
3. **Scope-Cap** — the feature list locked at planning time is a ceiling; adding one means cutting one.

## Install

```bash
npx skills add a-green-hand-jack/hackathon-skills -g -a codex claude-code -y
```

Each teammate installs once before the event. All shared state then lives in the per-event project repo (created by `hackathon-kickoff`) and syncs via plain git.

## Timeline → Skill Map

```
T0       hackathon-kickoff          event repo + memory/ + collect facts
T0+1h    hackathon-track-selector   decision matrix → pick track
T0+2h    hackathon-pitch-planner    3-min pitch = spec → capped feature list
T0+3h    hackathon-mvp-scaffolder   demo-path scaffold + run.sh + fake data
build    hackathon-team-board       roles / tasks / blockers
build    hackathon-scope-guard      gate every "add a feature"
mid      hackathon-rubric-judge     simulated judging → gap-ranked fixes
T-6h     hackathon-demo-builder     demo script + recording + deploy
T-6h     hackathon-deck-builder     slides from the locked pitch narrative
T-3h     hackathon-closer           CODE FREEZE → video → checklist → submit
post     hackathon-retro            30-min retrospective
```

`hackathon-router` sits above all of these: it routes by phase × remaining time and enforces the freeze gate.

## Two-Repo Model

- **This repo** is stateless (instructions, templates, validator).
- **The event repo** holds all team state in `memory/` — `HACKATHON.md` briefing, `event.yaml` facts, `pitch-spec.md`, `team-board.md`, `decisions.md`, `rubric-scorecard.md` — synced with `scripts/sync.sh` (`git pull --rebase && git push`). Personal agent scratch stays in gitignored `.agent/`.

## Validate

```bash
python3 scripts/validate_skills.py
```

## Design Lineage

Patterns inherited from [ml-research-skills](https://github.com/a-green-hand-jack/ml-research-skills): routing-rule descriptions, compact mandatory-read briefing, contrastive routing tables, template placeholder validation, Hard Constraints blocks. Deliberately dropped: two-level routing, claim/evidence boards, worktree machinery — a 24–48h event doesn't need them.
