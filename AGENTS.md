# AGENTS.md

Agent guidance for this repository. The full contracts live in [CLAUDE.md](CLAUDE.md) — read that first. Summary:

- This is a **skill collection** (instruction documents), not executable code.
- Every skill obeys the Time-First Contract, the Ask-Once Contract (`memory/event.yaml`), the Memory Ownership Matrix, and the Scope-Cap Contract defined in CLAUDE.md.
- Skill names are prefixed `hackathon-` and must match their directory name.
- Run `python3 scripts/validate_skills.py` before every commit.
