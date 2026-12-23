# Changelog

All notable changes to CP Skills Pack. Follows [Keep a Changelog](https://keepachangelog.com/) style.

## [Unreleased]

## [1.0.0] - 2026-12-23

### Added
- New skills batch (+12 → 106 total, 51 free): Euler path (Hierholzer), suffix automaton, Mo's algorithm, 2-SAT, heavy-light decomposition, centroid decomposition, Li Chao tree, segment tree beats, Miller-Rabin, Pollard's rho, DSU with rollback, FFT/NTT — index, tiers, selector dispatch, and golden evals kept in sync.
- Selector rewrite: skill → keyword dispatch with confidence scoring, theme-evaluator fallback, and `brute_force` default; all 106 skills reachable.
- `tests/test_selector.py` (9 tests): full dispatch coverage, no dangling ids, known dispatches, template languages, CLI smoke.
- CI runs `validate.sh` + selector tests + golden evals (51 cases) + `build_dist.sh` on every push/PR.
- Release workflow: `v*` tags build and attach `cp-skills-free-*` and `cp-skills-pro-*` artifacts to a GitHub Release.
- Tiered licensing: `LICENSE` (MIT, free tier) and `LICENSE-PRO` (commercial EULA, pro tier); each `dist/` artifact now ships its own license.
- Advanced graph skills: Bellman-Ford, Tarjan SCC, bridges/articulation, Euler tour, min-cost flow.

## [0.1.0] - 2026-12-10

### Added
- 89 initial skills across 16 categories with uniform template (concept, when-to-use, key steps, C++/Python/Java, ≥2 examples, pitfalls).
- `SKILL.md` dispatcher index and 7 theme evaluators + `problem_analysis`.
- `tiers.yaml` (45 free / pro superset), `scripts/{validate,build_dist,sync}.sh`.
- `github` free-tier mirror branch workflow.

[Unreleased]: https://github.com/ElectroZombie/competitive-algorithm-skills/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/ElectroZombie/competitive-algorithm-skills/releases/tag/v1.0.0
[0.1.0]: https://github.com/ElectroZombie/competitive-algorithm-skills/releases/tag/v0.1.0
