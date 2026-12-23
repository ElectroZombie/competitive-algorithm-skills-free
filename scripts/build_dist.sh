#!/usr/bin/env bash
# build_dist.sh — materialize dist/free and dist/pro from tiers.yaml.
#
# Contract:
#   * free ⊆ pro (hard fail otherwise)
#   * every ID in tiers.yaml must have skills/<id>.md (hard fail otherwise)
#   * dist/ is fully generated — never hand-edit it
#
# Usage: scripts/build_dist.sh   (run from repo root or anywhere)
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

[ -f tiers.yaml ] || { echo "ERROR: tiers.yaml not found in $ROOT" >&2; exit 1; }
[ -d skills ] || { echo "ERROR: skills/ not found in $ROOT" >&2; exit 1; }

# --- parse tiers.yaml (bash-only, no yaml tool required) -------------------
tier_ids() { # tier_ids <free|pro>
  awk -v tier="$1" '
    /^[a-z]+:$/ { in_tier = ($0 == tier ":"); next }
    in_tier && /^  - / { sub(/^  - /, ""); print }
  ' tiers.yaml
}

mapfile -t FREE_IDS < <(tier_ids free)
mapfile -t PRO_IDS  < <(tier_ids pro)

[ "${#FREE_IDS[@]}" -gt 0 ] || { echo "ERROR: free tier is empty" >&2; exit 1; }
[ "${#PRO_IDS[@]}"  -gt 0 ] || { echo "ERROR: pro tier is empty"  >&2; exit 1; }

# --- validate --------------------------------------------------------------
fail=0
for id in "${FREE_IDS[@]}" "${PRO_IDS[@]}"; do
  if [ ! -f "skills/$id.md" ]; then
    echo "ERROR: tiers.yaml references missing skill: skills/$id.md" >&2
    fail=1
  fi
done

for id in "${FREE_IDS[@]}"; do
  found=0
  for pid in "${PRO_IDS[@]}"; do
    if [ "$pid" = "$id" ]; then found=1; break; fi
  done
  if [ "$found" -eq 0 ]; then
    echo "ERROR: free⊆pro violated: $id is free but not pro" >&2
    fail=1
  fi
done
[ "$fail" -eq 0 ] || exit 1

# --- materialize -----------------------------------------------------------
rm -rf dist
mkdir -p dist/free dist/pro

copy_tier() { # copy_tier <destdir> <id...>
  local dest="$1"; shift
  local id
  for id in "$@"; do
    cp "skills/$id.md" "$dest/"
  done
  # ship the template so downstream consumers can author new skills
  cp SKILL_TEMPLATE.md "$dest/"
}

copy_tier dist/free "${FREE_IDS[@]}"
copy_tier dist/pro  "${PRO_IDS[@]}"

# each artifact ships its own license (MIT for free, EULA for pro)
[ -f LICENSE ]     && cp LICENSE dist/free/
[ -f LICENSE-PRO ] && cp LICENSE-PRO dist/pro/

# pro also gets the orchestrator + main dispatcher
[ -f SKILL.md ] && cp SKILL.md dist/pro/
if [ -d orchestrator ]; then
  mkdir -p dist/pro/orchestrator
  cp orchestrator/*.py dist/pro/orchestrator/ 2>/dev/null || true
fi

echo "built dist/free: ${#FREE_IDS[@]} skills"
echo "built dist/pro:  ${#PRO_IDS[@]} skills + dispatcher"
