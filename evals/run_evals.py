#!/usr/bin/env python3
"""Golden routing evals for the orchestrator.

Every case in evals/golden.json is a realistic problem statement with the
skill (or theme evaluator / brute_force) the dispatcher must return.

Run: python3 evals/run_evals.py [--quiet]
Exit code 0 = all routed correctly.
"""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "orchestrator"))

from selector import select_and_template  # noqa: E402


def main() -> int:
    quiet = "--quiet" in sys.argv
    cases = json.loads((Path(__file__).parent / "golden.json").read_text())
    failed = []
    for case in cases:
        got, _, _ = select_and_template(case["statement"])
        ok = got == case["expect"]
        if not ok:
            failed.append((case["id"], case["expect"], got))
        if not quiet:
            status = "PASS" if ok else "FAIL"
            line = f"{status} {case['id']}: {got}"
            if not ok:
                line += f" (expected {case['expect']})"
            print(line)
    total = len(cases)
    print(f"\n{total - len(failed)}/{total} routed correctly")
    for cid, want, got in failed:
        print(f"  FAIL {cid}: got {got}, want {want}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
