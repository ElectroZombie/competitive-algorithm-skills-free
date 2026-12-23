# orchestrator/selector.py
# Keyword-based problem -> skill selector with theme-evaluator fallback.
#
# KEYWORD_MAP: skill_id -> keywords. A problem matches a skill when at least
# one keyword occurs at a word start (case-insensitive). Confidence is
# hits/keywords; the best skill wins if confidence >= TECH_THRESHOLD,
# otherwise the best-scoring theme evaluator is used, else brute_force.

import re
from typing import Dict, List, Tuple

TECH_THRESHOLD = 0.4

# skill_id -> keywords. More specific skills are listed before the general
# ones they overlap with: ties are broken by insertion order.
KEYWORD_MAP: Dict[str, List[str]] = {
    # --- sorting ---
    "sorting_bubble": ["bubble sort", "bubble"],
    "sorting_insertion": ["insertion sort"],
    "sorting_merge": ["merge sort"],
    "sorting_quick": ["quick sort", "quicksort"],
    "sorting_heap": ["heap sort", "heapsort"],

    # --- data structures ---
    # lazy before the fenwick group: range-update statements tie at 0.5 and
    # must resolve to the structure the statement names
    "segment_tree_lazy": ["lazy propagation", "lazy segment tree"],
    "fenwick_2d": ["2d fenwick", "2d bit", "2d range sum"],
    "fenwick_range_update": ["range update", "range add"],
    "fenwick": ["fenwick", "binary indexed tree"],
    "persistent_segment_tree": ["persistent segment tree", "persistent", "chairman tree"],
    # before segment_tree: a "segment tree beats" statement ties at 0.5
    # with plain segment_tree and must resolve to beats (first wins ties)
    "segment_tree_beats": ["segment tree beats", "chmin"],
    "lichao_tree": ["li chao", "lichao"],
    "segment_tree": ["segment tree", "segtree"],
    "prefix_sum": ["prefix sum", "difference array"],
    "rmq_sparse_table": ["sparse table", "range minimum", "rmq"],
    "sqrt_decomposition": ["sqrt decomposition", "sqrt decompose", "block decomposition"],
    "mo_algorithm": ["mo's algorithm", "mo algorithm", "offline queries"],
    "quad_tree": ["quadtree", "quad tree", "spatial index"],
    "coordinate_compression": ["coordinate compression", "compress coordinates", "index compression"],
    "abi_variant": ["abi variant", "adaptive block", "adaptive interpolation"],
    # before dsu: "rollback the dsu" ties at 0.33 and must go to the
    # undo-capable variant (first wins ties); plain dsu statements score 0 here
    "dsu_rollback": ["dsu rollback", "rollback", "dynamic connectivity"],
    "dsu": ["dsu", "union find", "disjoint set"],
    "heap_priority_queue": ["priority queue", "min heap", "max heap"],
    "cola_queue": ["queue", "fifo", "circular buffer"],
    "lista_simple": ["linked list", "singly linked"],
    "mapa_hash": ["hash map", "hash table", "dictionary"],
    "set_conjunto": ["hash set", "unordered set", "unique elements"],
    "bitset": ["bitset", "bit set", "bit array"],

    # --- graphs & trees ---
    "bellman_ford": ["bellman", "negative cycle", "spfa"],
    "tarjan_scc": ["tarjan", "strongly connected", "scc"],
    "two_sat": ["2-sat", "two-sat", "implication graph"],
    "bridges_articulation": ["articulation", "bridges", "cut vertex"],
    "euler_tour": ["euler tour", "eulerian tour", "euler interval"],
    "euler_path": ["euler path", "eulerian path", "hierholzer"],
    "mst_prim": ["prim's algorithm", "prim algorithm"],
    "mst_kruskal": ["kruskal", "minimum spanning"],
    "floyd_warshall": ["floyd", "all pairs shortest", "warshall"],
    "dijkstra": ["dijkstra", "shortest path"],
    "bfs": ["bfs", "breadth first", "level order traversal"],
    "dfs": ["dfs", "depth first", "preorder"],
    "topo_sort": ["topological sort", "toposort", "kahn"],
    "lca_binary_lifting": ["lowest common ancestor", "lca", "binary lifting"],
    "graph_representation": ["adjacency list", "adjacency matrix"],
    "dinic_max_flow": ["dinic", "max flow", "maximum flow"],
    "min_cost_flow": ["min cost flow", "minimum cost flow", "cost flow"],
    "hungarian_algorithm": ["hungarian", "assignment problem", "minimum cost matching"],
    "convex_hull": ["convex hull", "monotone chain", "graham scan"],
    "hld": ["heavy light", "heavy-light", "hld"],
    "centroid_decomposition": ["centroid decomposition", "centroid", "count pairs at distance"],

    # --- strings ---
    "suffix_array_lcp": ["suffix array", "kasai", "lcp array"],
    "suffix_tree": ["suffix tree", "ukkonen"],
    "suffix_automaton": ["suffix automaton", "endpos"],
    "aho_corasick": ["aho-corasick", "aho corasick", "multiple pattern"],
    "manacher": ["manacher", "palindromic substring", "longest palindrome"],
    "string_hashing": ["rolling hash", "rabin", "string hash"],
    "kmp": ["kmp", "prefix function"],
    "z_function": ["z function", "z-function", "z algorithm"],
    "strings": ["string algorithms", "string manipulation", "string transformation"],
    "lcs_longest_common_subsequence": ["longest common subsequence", "common subsequence"],
    "lcs": ["lcs", "dna alignment"],
    "edit_distance": ["edit distance", "levenshtein"],

    # --- dynamic programming ---
    "knapsack_01": ["0/1 knapsack", "0-1 knapsack", "knapsack"],
    "knapsack": ["knapsack", "capacity constraint", "value density"],
    "unbounded_knapsack": ["unbounded knapsack", "coin change", "infinite supply"],
    "lis_onlogn": ["longest increasing subsequence", "patience sorting", "tails array"],
    "lis": ["lis", "strictly increasing"],
    "bitmask_dp": ["bitmask", "bitmask dp", "state compression"],
    "dp_with_masks": ["mask dp", "dp with mask", "state machine dp"],
    "dp_on_trees": ["dp on trees", "tree dp", "subtree dp"],
    "dp_on_dags": ["dp on dag", "dag dp", "directed acyclic"],
    "dp_on_intervals": ["interval dp", "interval dynamic programming", "matrix chain"],
    "profile_dp": ["profile dp", "broken profile", "profile dynamic"],
    "backtracking_bitmask": ["backtracking", "n-queens", "constraint satisfaction"],
    "binary_search_answer": ["binary search on the", "parametric search"],
    "dp_optimization": ["convex hull trick", "dp optimization", "slope trick"],
    "knuth_optimization": ["knuth optimization", "quadrangle inequality", "monotone opt"],
    "iterative_dp": ["iterative dp", "bottom-up dp", "bottom up dp"],
    "memoization": ["memoization", "memoisation", "cache results"],
    "recursive_search": ["recursive search", "exhaustive search", "search with backtracking"],

    # --- two-pointer / sliding window ---
    "two_pointer_sorted": ["two sum", "pair with given sum", "sorted array two pointers"],
    "two_pointer_fixed": ["fixed size window", "fixed-size window", "window of size"],
    "two_pointer_variable": ["sliding window", "two pointer", "two-pointer"],

    # --- math & number theory ---
    "modular_inverse": ["modular inverse", "mod inverse", "modinv"],
    "crt": ["chinese remainder", "crt", "system of congruences"],
    "matrix_exponentiation": ["matrix exponentiation", "matrix power", "linear recurrence"],
    "game_theory_nim": ["sprague grundy", "nim game", "game theory"],
    "modular_exponentiation": ["modular exponentiation", "binary exponentiation", "fast power"],
    "euclidean_egcd": ["extended euclid", "extended euclidean", "bezout"],
    "gcd": ["gcd", "greatest common divisor", "lcm"],
    "sieve": ["sieve", "eratosthenes", "prime sieve"],
    "miller_rabin": ["miller-rabin", "miller rabin", "primality test"],
    "pollard_rho": ["pollard", "pollard rho", "factorization"],
    "fft_ntt": ["fft", "ntt", "convolution"],
    "binary_search": ["binary search", "lower bound"],

    # --- recursion / divide & conquer ---
    "recursion": ["recursion", "recursive function", "base case"],
    "divide_conquer": ["divide and conquer", "conquer and divide"],

    # --- bits / scheduling ---
    "bit_manipulation": ["bit manipulation", "bitwise", "xor"],
    "scheduling": ["scheduling", "deadline", "makespan", "job schedule"],
}

# Theme fallback: when no skill reaches TECH_THRESHOLD, route to the theme's
# evaluator skill (all theme evaluators + problem_analysis live here).
THEME_KEYWORDS: Dict[str, List[str]] = {
    "strings": ["substring", "prefix", "suffix", "pattern", "hash", "trie", "rotation"],
    "dp": ["subset", "capacity", "state", "transition", "dp", "knapsack", "lcs"],
    "graphs": ["graph", "shortest", "mst", "flow", "matching", "cycle", "topological"],
    "recursion": ["recursive", "divide", "backtrack", "enumerate", "memo"],
    "number_theory": ["mod", "prime", "gcd", "lcm", "factorial", "inverse", "sieve"],
    "geometry": ["point", "line", "segment", "polygon", "area", "convex", "intersect", "circle"],
    "hybrid_dp_graph": ["dp", "graph", "tree", "flow", "shortest", "capacity"],
    "analysis": ["interactive", "constructive", "unusual", "output format"],
}

THEME_EVALUATOR: Dict[str, str] = {
    "strings": "strings_problem_evaluator",
    "dp": "dp_problem_evaluator",
    "graphs": "graph_problem_evaluator",
    "recursion": "recursion_problem_evaluator",
    "number_theory": "number_theory_problem_evaluator",
    "geometry": "geometry_problem_evaluator",
    "hybrid_dp_graph": "hybrid_dp_graph_evaluator",
    "analysis": "problem_analysis",
}

TEMPLATES: Dict[str, Dict[str, str]] = {
    "two_pointer_variable": {
        "python": "def solve():\n    import sys\n    data = sys.stdin.read().split()\n    it = iter(data)\n    n, s = int(next(it)), int(next(it))\n    a = [int(next(it)) for _ in range(n)]\n    left = cur = 0\n    best = n + 1\n    for right, val in enumerate(a):\n        cur += val\n        while cur >= s:\n            best = min(best, right - left + 1)\n            cur -= a[left]\n            left += 1\n    print(0 if best > n else best)\nsolve()\n",
        "cpp": "#include <bits/stdc++.h>\nusing namespace std;\nint main() {\n    ios::sync_with_stdio(false); cin.tie(nullptr);\n    int n, s; cin >> n >> s;\n    vector<int> a(n);\n    for (auto &x : a) cin >> x;\n    int left = 0; long long cur = 0; int best = n + 1;\n    for (int right = 0; right < n; ++right) {\n        cur += a[right];\n        while (cur >= s) {\n            best = min(best, right - left + 1);\n            cur -= a[left++];\n        }\n    }\n    cout << (best > n ? 0 : best) << '\\n';\n    return 0;\n}\n",
        "java": "import java.util.*;\npublic class Main {\n    public static void main(String[] args) {\n        Scanner sc = new Scanner(System.in);\n        int n = sc.nextInt(), s = sc.nextInt();\n        int[] a = new int[n];\n        for (int i = 0; i < n; i++) a[i] = sc.nextInt();\n        int left = 0; long cur = 0; int best = n + 1;\n        for (int right = 0; right < n; right++) {\n            cur += a[right];\n            while (cur >= s) {\n                best = Math.min(best, right - left + 1);\n                cur -= a[left++];\n            }\n        }\n        System.out.println(best > n ? 0 : best);\n    }\n}\n",
    },
}


def _hits(keywords: List[str], text: str) -> int:
    # leading word boundary only: plurals ("prefix sums") still match while
    # mid-word noise ("dataset" for "set") does not
    return sum(1 for k in keywords if re.search(r"(?<![a-z0-9])" + re.escape(k), text))


def _overlap(keywords: List[str], text: str) -> float:
    return _hits(keywords, text) / max(len(keywords), 1)


def evaluate_theme(problem_text: str) -> Tuple[str, str]:
    best, score, pipe = "", 0.0, ""
    for theme, kws in THEME_KEYWORDS.items():
        s = _overlap(kws, problem_text.lower())
        if s > score:
            score = s
            best = theme
            pipe = f"use {theme}-specific techniques"
    if score < 0.2:
        return ("", "")
    return (best, pipe)


def select_and_template(problem_text: str, language: str = "python") -> Tuple[str, str, List[str]]:
    prob = problem_text.lower()
    best_skill, best = "", 0.0
    for skill, kws in KEYWORD_MAP.items():
        hits = _hits(kws, prob)
        if not hits:
            continue
        conf = hits / len(kws)
        if conf > best:
            best_skill, best = skill, conf
    theme, _ = evaluate_theme(prob)
    evaluator = THEME_EVALUATOR.get(theme, "")
    if best_skill and best >= TECH_THRESHOLD:
        return (best_skill, TEMPLATES.get(best_skill, {}).get(language, ""), [])
    if evaluator:
        return (evaluator, "", [])
    if best_skill:
        return (best_skill, TEMPLATES.get(best_skill, {}).get(language, ""), [])
    return ("brute_force", "", [])


if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python selector.py \"problem description\" [language]")
        sys.exit(1)
    tech, tmpl, tests = select_and_template(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "python")
    print(f"Suggested: {tech}")
    print("--- template ---")
    print(tmpl)
    print("--- tests ---")
    for i, t in enumerate(tests, 1):
        print(f"Test {i}:\n{t}\n")
