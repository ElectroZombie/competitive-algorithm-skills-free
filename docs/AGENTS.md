# Agent Instructions

## ElectroZombie basics (always)
Load the `electrozombie-basics` skill at the start of every user request, before any other action.

## Project Rules
- Keep skill files under `skills/` in the template format.
- Keep `SKILL.md`, `tiers.yaml`, and `orchestrator/selector.py` synchronized with new skills.
- Run `bash scripts/validate.sh` and `bash scripts/build_dist.sh` after content changes.
- Never hand-edit `dist/`.
- Commit meaningful logical changes with the repository user's global Git identity.
- Update `docs/TODO.md` and `docs/MISSING_ELEMENTS.md` together after roadmap changes.
