# Developer Documentation

## Project
A 106-skill competitive-programming knowledge library with a dispatcher, tiered distributions, QA validation, and a generated free-tier mirror.

## Setup
No runtime dependencies are required for validation or distribution builds.

## Validation
```bash
bash scripts/validate.sh
bash scripts/build_dist.sh
```

## Structure
- `SKILL.md` — dispatcher index.
- `skills/` — individual algorithm skills.
- `orchestrator/selector.py` — keyword/routing prototype.
- `tiers.yaml` — free/pro tier source of truth.
- `docs/PACKAGING.md` — distribution details.
- `docs/TODO.md` — roadmap.
- `docs/MISSING_ELEMENTS.md` — prioritized gaps.
