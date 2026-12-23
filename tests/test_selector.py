"""Selector tests: full skill coverage, theme fallback, templates, CLI.

Run: python3 -m unittest discover -s tests -v
"""

import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "orchestrator"))

import selector  # noqa: E402

# Theme probes: each contains ONLY theme words (no skill keyword), so the
# theme evaluator must win.
EVALUATOR_PROBES = {
    "strings_problem_evaluator": "substring prefix suffix pattern trie rotation",
    "dp_problem_evaluator": "state transition",
    "graph_problem_evaluator": "graph cycle matching",
    "recursion_problem_evaluator": "recursive enumerate",
    "number_theory_problem_evaluator": "mod prime factorial inverse",
    "geometry_problem_evaluator": "polygon circle intersect area",
    "hybrid_dp_graph_evaluator": "dp tree flow capacity",
    "problem_analysis": "interactive constructive unusual output",
}

KNOWN_DISPATCHES = [
    ("find shortest path with Dijkstra", "dijkstra"),
    ("count palindromic substrings using Manacher", "manacher"),
    ("lazy propagation segment tree with range queries", "segment_tree_lazy"),
    ("Hungarian algorithm for the assignment problem", "hungarian_algorithm"),
    ("0/1 knapsack with capacity W", "knapsack_01"),
    ("coin change with unlimited coins", "unbounded_knapsack"),
    ("detect negative cycle with Bellman-Ford", "bellman_ford"),
    ("strongly connected components with Tarjan", "tarjan_scc"),
    ("pair with given sum on a sorted array", "two_pointer_sorted"),
    ("parametric search for the minimum maximum load", "binary_search_answer"),
    ("find bridges in an undirected graph", "bridges_articulation"),
    ("Chinese remainder theorem system of congruences", "crt"),
]


class DispatchCoverage(unittest.TestCase):
    def test_every_keyword_skill_dispatches(self):
        """Every skill in KEYWORD_MAP is reachable via its own keywords."""
        for skill, kws in selector.KEYWORD_MAP.items():
            with self.subTest(skill=skill):
                got, _, _ = selector.select_and_template(" ".join(kws))
                self.assertEqual(got, skill)

    def test_every_evaluator_reachable_via_theme(self):
        """Every theme evaluator (incl. problem_analysis) is reachable."""
        for want, probe in EVALUATOR_PROBES.items():
            with self.subTest(want=want):
                got, _, _ = selector.select_and_template(probe)
                self.assertEqual(got, want)

    def test_no_dangling_ids(self):
        """Every dispatched id exists as a skill file (no phantom targets)."""
        ids = set(selector.KEYWORD_MAP) | set(selector.THEME_EVALUATOR.values())
        for sid in sorted(ids):
            with self.subTest(sid=sid):
                self.assertTrue((ROOT / "skills" / f"{sid}.md").exists())

    def test_all_skill_files_covered(self):
        """Every skills/*.md is dispatchable: keyword map or theme evaluator."""
        covered = set(selector.KEYWORD_MAP) | set(selector.THEME_EVALUATOR.values())
        on_disk = {p.stem for p in (ROOT / "skills").glob("*.md")
                   if p.stem != "SKILL_TEMPLATE"}
        self.assertEqual(on_disk - covered, set())


class KnownDispatches(unittest.TestCase):
    def test_known_dispatches(self):
        for text, want in KNOWN_DISPATCHES:
            with self.subTest(text=text):
                got, _, _ = selector.select_and_template(text)
                self.assertEqual(got, want)

    def test_brute_force_fallback(self):
        got, tmpl, tests = selector.select_and_template("print the answer")
        self.assertEqual(got, "brute_force")
        self.assertEqual(tmpl, "")
        self.assertEqual(tests, [])


class Templates(unittest.TestCase):
    def test_templates_by_language(self):
        probe = " ".join(selector.KEYWORD_MAP["two_pointer_variable"])
        for lang, marker in (("python", "def solve"), ("cpp", "int main"),
                             ("java", "public class")):
            with self.subTest(lang=lang):
                got, tmpl, _ = selector.select_and_template(probe, lang)
                self.assertEqual(got, "two_pointer_variable")
                self.assertIn(marker, tmpl)

    def test_missing_template_is_empty(self):
        got, tmpl, _ = selector.select_and_template(
            " ".join(selector.KEYWORD_MAP["dijkstra"]), "python")
        self.assertEqual(got, "dijkstra")
        self.assertEqual(tmpl, "")


class CliSmoke(unittest.TestCase):
    def test_cli(self):
        proc = subprocess.run(
            [sys.executable, str(ROOT / "orchestrator" / "selector.py"),
             "find shortest path with Dijkstra", "python"],
            capture_output=True, text=True, cwd=ROOT, timeout=30)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn("Suggested: dijkstra", proc.stdout)


if __name__ == "__main__":
    unittest.main()
