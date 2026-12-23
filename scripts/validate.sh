#!/usr/bin/env bash
# validate.sh — QA gate for the skill library.
#
# Checks per skill file (skills/*.md):
#   * Concept / When To Use / Key Steps / Pitfalls present
#     (accepts `## Section`, `### Section` and `**Section**` styles)
#   * >= 1 fenced code block each for cpp / python / java
#   * >= 2 example problems (numbered or bulleted entries)
# Checks repo-level:
#   * tiers.yaml: every ID exists
#   * SKILL.md dispatcher indexes every skill
#
# Usage: scripts/validate.sh   (exit 0 = all green)
set -uo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

errors=0
err() { echo "FAIL: $*" >&2; errors=$((errors + 1)); }

has_section() { # has_section <file> <Section Name>
  grep -qE "^#{1,3} $2(\s|$)|^\*\*$2[^*]*\*\*" "$1"
}

has_header_matching() { # has_header_matching <file> <extended-regex>
  grep -qE "$2" "$1"
}

count_examples() { # prints number of example entries in the Examples section
  awk '
    /^#{1,3} Example/ || /^\*\*Example/ { f = 1; next }
    /^#{1,3} / && !/Example/ { f = 0 }
    /^\*\*[A-Z]/ && !/Example/ { f = 0 }
    f && /^[0-9]+\. / { n++ }
    f && /^- /        { n++ }
    END { print n+0 }
  ' "$1"
}

has_fence() { # has_fence <file> <cpp|python|java>
  grep -qE '^```'"$2"'[[:space:]]*$' "$1"
}

# --- per-skill checks ------------------------------------------------------
# Meta skills (theme evaluators + problem_analysis) are checklists: they must
# have Concept / When To Use / Examples / Pitfalls but ship no code blocks.
is_meta() {
  case "$(basename "$1")" in
    *_evaluator.md|problem_analysis.md) return 0 ;;
    *) return 1 ;;
  esac
}

total=0
for f in skills/*.md; do
  total=$((total + 1))
  id="$(basename "$f" .md)"

  if is_meta "$f"; then
    # evaluators are checklists: flexible section names, no code required
    has_section "$f" "Concept"    || err "$id: missing section 'Concept'"
    has_section "$f" "When To Use" || err "$id: missing section 'When To Use'"
    has_header_matching "$f" '^#{1,3} Key Steps|^\*\*[^*]*Steps[^*]*\*\*|^#{1,3} .*Checklist|^\*\*.*Checklist.*\*\*' \
      || err "$id: missing Key Steps/Checklist section"
    has_header_matching "$f" '^#{1,3} .*Example|^\*\*.*Example' \
      || err "$id: missing Examples section"
    has_header_matching "$f" '^#{1,3} Pitfalls|^\*\*Pitfalls' \
      || err "$id: missing Pitfalls section"
    continue
  fi

  for sec in "Concept" "When To Use" "Key Steps" "Pitfalls"; do
    has_section "$f" "$sec" || err "$id: missing section '$sec'"
  done

  if ! has_section "$f" "Example Problems" && ! has_section "$f" "Examples"; then
    err "$id: missing Examples section"
  else
    n="$(count_examples "$f")"
    [ "$n" -ge 2 ] || err "$id: only $n example problem(s), need >= 2"
  fi

  has_fence "$f" "cpp"    || err "$id: no cpp fenced code block"
  has_fence "$f" "python" || err "$id: no python fenced code block"
  has_fence "$f" "java"   || err "$id: no java fenced code block"
done

# --- tiers.yaml ------------------------------------------------------------
if [ -f tiers.yaml ]; then
  while read -r id; do
    [ -f "skills/$id.md" ] || err "tiers.yaml: missing skill skills/$id.md"
  done < <(awk '/^[a-z]+:$/ { t=1; next } t && /^  - / { sub(/^  - /,""); print }' tiers.yaml)
else
  err "tiers.yaml not found"
fi

# --- dispatcher index ------------------------------------------------------
if [ -f SKILL.md ]; then
  for f in skills/*.md; do
    id="$(basename "$f" .md)"
    grep -q "skills/$id.md" SKILL.md || err "SKILL.md does not index '$id'"
  done
else
  err "SKILL.md not found"
fi

# --- report ----------------------------------------------------------------
if [ "$errors" -eq 0 ]; then
  echo "OK: $total skills validated (sections, 3 languages, >=2 examples, tiers, index)"
  exit 0
else
  echo "$errors problem(s) found across $total skills" >&2
  exit 1
fi
