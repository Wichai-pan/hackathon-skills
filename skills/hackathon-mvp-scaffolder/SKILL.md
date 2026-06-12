---
name: hackathon-mvp-scaffolder
description: Use when the pitch spec is locked and the team needs the app skeleton, boilerplate, run script, fake-data module, or deploy config. Scaffolds a demo-path-first codebase (app/core vs app/glue), one-command run.sh, hardcoded data module, and a prewired deploy target. No heavy gates — speed over rigor.
allowed-tools: Read, Write, Edit, Bash, Glob
---

# Hackathon MVP Scaffolder

Scaffold for the demo, not for production. Inverse of a research/production scaffold: NO mypy, NO pre-commit, NO test matrix — instead: one-command start, fake data by default, deploy config from minute one.

## Before Anything — Mandatory

1. Read `memory/HACKATHON.md`; missing → `hackathon-kickoff`.
2. Time gate; freeze window → `hackathon-closer`.
3. Require a filled `memory/pitch-spec.md`; missing → `hackathon-pitch-planner` first. The P0 feature list determines what gets scaffolded.

## Required Facts

| Fact | event.yaml key | If missing |
|---|---|---|
| Language / framework | `stack.language`, `stack.frontend` | ask in one batch; default to what the team knows best, not what is coolest |
| Deploy target | `stack.deploy_target` | ask: vercel / cloudflare / local-only |

## Steps

1. **Layout** — demo-path separation is the core idea:

```
app/core/    ← P0 demo critical path ONLY. Protect this code.
app/glue/    ← supporting/throwaway code. Cuttable without touching the demo.
data/fake.json  ← hardcoded demo data. A comment at top: "Hardcoded is legal. Demo > realism."
run.sh       ← ONE command: install deps if needed, start the app, print the URL.
demo/        ← (already exists) demo script and deck land here later.
```

2. **Stack defaults** (when the team has no strong preference): the most boring, fastest-to-demo option in their best language. Single deployable unit — no microservices, no queues, no real database unless a P0 feature IS the database. SQLite or JSON file beats Postgres today.
3. **Deploy config now, not later**: prewire the chosen target (e.g., `vercel.json` / `wrangler.toml`) and verify a hello-world deploy once. Deploys always break at T-2h; break it at T+4h instead.
4. **run.sh is sacred**: it must work from fresh clone on a teammate's machine. This is the merge gate for `main`.
5. **Seed fake data** shaped exactly like the demo path needs — names, numbers, and images that look good on a projector.
6. **Writeback**: decisions.md one line (stack + deploy choice + why); team-board.md mark scaffold done; commit + sync. Hand back to the team-board for parallel build.

## Hard Constraints

- Nothing outside the pitch-spec feature list gets scaffolded. No speculative structure.
- No login/auth scaffolding, no user accounts, no settings pages (Forbidden list).
- No linters/type-checkers/CI gates unless the team explicitly asks — the only gate is `./run.sh` passing.
- Do not pick an unfamiliar trendy stack — fastest-to-demo in the team's strongest language wins.
- Verify the hello-world deploy before declaring scaffolding done (skip only if deploy_target is local-only).
