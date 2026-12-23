# 2-SAT (two literals per clause)

## Concept
Every constraint is a disjunction of at most two literals; build the implication graph and run SCC — the formula is satisfiable iff no variable shares an SCC with its negation — all in O(V+E).

## When To Use
- Constraints like `(a ∨ b)`, "x or y", choices with pairwise implications: scheduling with conflicts, coloring pairs, ordering pairs, room/seat assignment.
- n variables up to ~1e5–1e6 → linear time needed; general SAT is NP-hard, 2-SAT is polynomial.
- Any XOR/implication system over booleans with at most 2 literals per equation (encode `x ⊕ y = 1` as two implications).

## Key Steps
1. Encode literals on `2n` nodes: node `2i` = `x_i` false (¬x_i), node `2i+1` = `x_i` true; negation is `v ^ 1`.
2. Clause `(a ∨ b)` → edges `¬a → b` and `¬b → a`. "If a then b" → `a → b`. "a must hold" → `¬a → a`.
3. Run Kosaraju (dfs1 on G in finish order, dfs2 on the reverse graph over that order reversed); component ids then come out in topological order of G.
4. If `comp[2i] == comp[2i+1]` for any i → UNSAT. Otherwise set `x_i = (comp[2i] < comp[2i+1])`: whichever literal's component comes first topologically is forced false, so its negation is true.
5. At-most-one of literals `l1..lk`: add pairwise `¬l_i ∨ ¬l_j` when k is small; for large k use a ladder with auxiliary prefix variables (O(k) clauses) or a segment-tree encoding (O(k log k)). Exactly-one = one clause with all literals (at-least-one) + at-most-one.

### C++
```cpp
// 2-SAT over n variables (0-indexed). Node 2i = (x_i false), 2i+1 = (x_i true).
struct TwoSAT {
    int n; vector<vector<int>> g, rg; vector<int> comp; vector<bool> val;
    TwoSAT(int n): n(n), g(2*n), rg(2*n), comp(2*n, -1), val(n, false) {}
    int lit(int x, bool isTrue) const { return 2*x + isTrue; }
    void imply(int u, int v) { g[u].push_back(v); rg[v].push_back(u); }
    void addOr(int x, bool tx, int y, bool ty) {       // clause (x==tx) ∨ (y==ty)
        imply(lit(x, !tx), lit(y, ty));
        imply(lit(y, !ty), lit(x, tx));
    }
    bool solve() {
        vector<bool> used(2*n, false); vector<int> order;
        function<void(int)> dfs1 = [&](int v) {
            used[v] = true;
            for (int to : g[v]) if (!used[to]) dfs1(to);
            order.push_back(v);
        };
        for (int v = 0; v < 2*n; v++) if (!used[v]) dfs1(v);
        int comps = 0;
        function<void(int)> dfs2 = [&](int v) {
            comp[v] = comps;
            for (int to : rg[v]) if (comp[to] == -1) dfs2(to);
        };
        for (int i = 2*n - 1; i >= 0; i--) {
            int v = order[i];
            if (comp[v] == -1) { dfs2(v); comps++; }
        }
        for (int i = 0; i < n; i++) {
            if (comp[2*i] == comp[2*i+1]) return false;   // x and !x collapse
            val[i] = comp[2*i] < comp[2*i+1];
        }
        return true;
    }
    bool value(int x) const { return val[x]; }           // valid after solve() == true
};
```

### Python
```python
class TwoSAT:
    def __init__(self, n):
        self.n = n
        self.g = [[] for _ in range(2*n)]
        self.rg = [[] for _ in range(2*n)]

    @staticmethod
    def lit(x, is_true):
        return 2*x + (1 if is_true else 0)

    def imply(self, u, v):
        self.g[u].append(v); self.rg[v].append(u)

    def add_or(self, x, tx, y, ty):        # clause (x==tx) or (y==ty)
        self.imply(self.lit(x, not tx), self.lit(y, ty))
        self.imply(self.lit(y, not ty), self.lit(x, tx))

    def solve(self):
        n2 = 2*self.n
        used = [False]*n2; order = []
        def dfs1(v):
            used[v] = True
            for to in self.g[v]:
                if not used[to]: dfs1(to)
            order.append(v)
        for v in range(n2):
            if not used[v]: dfs1(v)
        self.comp = [-1]*n2; comps = 0
        def dfs2(v):
            self.comp[v] = comps
            for to in self.rg[v]:
                if self.comp[to] == -1: dfs2(to)
        for v in reversed(order):
            if self.comp[v] == -1:
                dfs2(v); comps += 1
        for i in range(self.n):
            if self.comp[2*i] == self.comp[2*i+1]: return False
        self.val = [self.comp[2*i] < self.comp[2*i+1] for i in range(self.n)]
        return True
```

### Java
```java
class TwoSAT {
    int n; List<Integer>[] g, rg; int[] comp; boolean[] val;
    int[] order; boolean[] used; int ordSz, compCnt;
    @SuppressWarnings("unchecked")
    TwoSAT(int n) {
        this.n = n; g = new List[2*n]; rg = new List[2*n];
        for (int i = 0; i < 2*n; i++) { g[i] = new ArrayList<>(); rg[i] = new ArrayList<>(); }
        comp = new int[2*n]; Arrays.fill(comp, -1); val = new boolean[n];
    }
    int lit(int x, boolean t) { return 2*x + (t ? 1 : 0); }
    void imply(int u, int v) { g[u].add(v); rg[v].add(u); }
    void addOr(int x, boolean tx, int y, boolean ty) {
        imply(lit(x, !tx), lit(y, ty));       // clause (x==tx) ∨ (y==ty)
        imply(lit(y, !ty), lit(x, tx));
    }
    void dfs1(int v) {
        used[v] = true;
        for (int to : g[v]) if (!used[to]) dfs1(to);
        order[ordSz++] = v;
    }
    void dfs2(int v) {
        comp[v] = compCnt;
        for (int to : rg[v]) if (comp[to] == -1) dfs2(to);
    }
    boolean solve() {
        used = new boolean[2*n]; order = new int[2*n]; ordSz = 0;
        for (int v = 0; v < 2*n; v++) if (!used[v]) dfs1(v);
        compCnt = 0;
        for (int i = 2*n - 1; i >= 0; i--) {
            int v = order[i];
            if (comp[v] == -1) { dfs2(v); compCnt++; }
        }
        for (int i = 0; i < n; i++) {
            if (comp[2*i] == comp[2*i+1]) return false;
            val[i] = comp[2*i] < comp[2*i+1];
        }
        return true;
    }
}
```

## Example Problems
1. Codeforces 776D - The Door Problem (each door's toggling buttons form XOR constraints → 2-SAT).
2. Codeforces 1215F - Radio Stations (choose one frequency per station inside a range with pairwise conflicts — range constraints expanded into 2-SAT).
3. UVa 11294 - Wedding (seat couples on two sides with "must not sit together" constraints).

## Pitfalls
- Getting the assignment direction backwards: with component ids in topological order the rule is `x = comp[¬x] < comp[x]`; flip it and clauses like `(x)` come out false.
- Forgetting one of the two implication edges per clause — `(a ∨ b)` needs both `¬a → b` and `¬b → a`, otherwise the solver reports UNSAT for satisfiable formulas.
- Recursion depth hits the Python/Java stack at ~1e5 variables — raise `sys.setrecursionlimit` or use an iterative SCC (Tarjan) instead.
- Encoding a "k of n" or XOR constraint with more than 2 literals as pairwise clauses is O(k²) — use the ladder/auxiliary-variable encoding for large k.
- Never read `value()` after `solve()` returned false; the assignment array is meaningless then.

## Related Skills
- `skills/tarjan_scc.md` – the SCC engine this reduction is built on.
- `skills/topo_sort.md` – topological order of the condensation drives the assignment.
- `skills/dinic_max_flow.md` – alternative reduction for 2-SAT via min-cut.
- `skills/dp_with_masks.md` – brute-force alternative when n is tiny (≤ 20).
