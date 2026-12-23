# Competitive Programming Skills

A curated set of **106 skills** for competitive programming, algorithmic thinking, and code optimization — with theme evaluators and a dispatcher that routes any problem to the right technique.

## Structure

- `SKILL.md` – Main dispatcher skill (index of all 106 skills). Read this first.
- `skills/` – One markdown file per technique: concept, when-to-use, key steps, C++/Python/Java implementations, ≥ 2 example problems, pitfalls.
- `orchestrator/selector.py` – Keyword-based problem → technique selector with theme fallback.
- `SKILL_TEMPLATE.md` – The uniform template every skill follows.
- `tiers.yaml` – Single source of truth for the free/pro split (51 / 106).
- `scripts/` – `validate.sh` (QA gate), `build_dist.sh` (tier builds), `sync.sh` (regenerate the free mirror).
- `docs/PACKAGING.md` – How tiers, branches, and licensing fit together.
- `docs/CHANGELOG.md` – Release history (Keep a Changelog style).
- `tests/` + `evals/` – Selector unit tests and golden routing evals, both run in CI.

## Usage

1. Read `SKILL.md` to identify the relevant skill.
2. Open the corresponding file in `skills/`.
3. Use the provided C++/Python/Java implementations, examples, and pitfalls.
4. For complex or mixed problems, start with the relevant evaluator skill in `skills/`.

## Tooling

```bash
bash scripts/validate.sh     # QA: sections, 3 languages, examples, tiers, index
bash scripts/build_dist.sh   # build dist/free (51) and dist/pro (106)
bash scripts/sync.sh         # regenerate the `github` free-tier branch
```

CI runs `validate.sh` + `build_dist.sh` on every push (`.github/workflows/validate.yml`).

## Branches

- `agensi` – Main branch with all 106 skills (default).
- `github` – Generated free-tier mirror (45 skills), safe for public publishing.

## License

- Free tier (`github` branch, 45 skills): **MIT** — see `LICENSE`.
- Pro tier (`agensi` branch, all 106 skills + evaluators/orchestrator): **commercial EULA, per-seat** — see `LICENSE-PRO`.
