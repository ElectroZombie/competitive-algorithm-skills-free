#!/usr/bin/env bash
# sync.sh — rebuild the `github` (free mirror) branch from `agensi`.
#
# The github branch ships ONLY the free tier so it can be public without
# leaking pro skills. This script:
#   1. builds dist/free from tiers.yaml
#   2. checks out the github branch (worktree-safe)
#   3. replaces skills/ with the free subset + SKILL.md + docs
#   4. commits if there are changes
#
# Usage: scripts/sync.sh [--push]
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

BRANCH="github"

git rev-parse --verify "$BRANCH" >/dev/null 2>&1 || {
  echo "ERROR: branch '$BRANCH' does not exist" >&2; exit 1
}

# 1. build the free tier from the current (agenso) checkout
"$ROOT/scripts/build_dist.sh" >/dev/null

WORKTREE="$(mktemp -d /tmp/opencode/github-sync.XXXXXX)"
trap 'git worktree remove --force "$WORKTREE" 2>/dev/null || true' EXIT

# checks out the branch itself (fails if already checked out elsewhere)
git worktree add "$WORKTREE" "$BRANCH"

# 2. replace contents with the free tier
rm -rf "$WORKTREE/skills"
mkdir -p "$WORKTREE/skills"
cp dist/free/*.md "$WORKTREE/skills/"

# dispatcher + docs (pro-only files like LICENSE-PRO, orchestrator, tiers are skipped)
cp SKILL.md README.md "$WORKTREE/" 2>/dev/null || true
[ -f LICENSE ] && cp LICENSE "$WORKTREE/"
[ -f docs/PACKAGING.md ] && { mkdir -p "$WORKTREE/docs"; cp docs/PACKAGING.md "$WORKTREE/docs/"; }

# 3. commit if anything changed
cd "$WORKTREE"
if [ -n "$(git status --porcelain)" ]; then
  git add -A
  git -c user.name="${GIT_COMMITTER_NAME:-ElectroZombie}" \
      -c user.email="${GIT_COMMITTER_EMAIL:-daphniphyllum901@gmail.com}" \
      commit -m "sync: refresh free-tier mirror from agenso"
  echo "github branch updated ($(ls skills/*.md | wc -l) skills)"
  if [ "${1:-}" = "--push" ]; then
    git push origin "$BRANCH"
    echo "pushed to origin/$BRANCH"
  fi
else
  echo "github branch already in sync"
fi
