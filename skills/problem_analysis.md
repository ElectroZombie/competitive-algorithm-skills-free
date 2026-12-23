# Problem Analysis – Complex, Dense and Unusual Competitive Programming Problems

**Concept**  
A systematic approach to dissect a problem statement that may not fit the classic “template” categories (e.g., simple DP, greedy, graph). The goal is to identify hidden structures, choose the right mix of techniques, and construct a solution even when the problem appears “complex, dense, or unusual”. The method relies on Codeforces problems labelled C, D, E (and sometimes F) as reference points, and on a toolbox of less‑common algorithms (bit‑mask DP, divide‑and‑conquer on functions, sparse table game theory, etc.).

**When To Use**  
- The problem statement contains mixed hints (e.g., “range queries” + “modular arithmetic” + “graph connectivity”).  
- Typical “A/B” problems are solved, but moving to C/D/E you encounter constraints that force a combination of techniques or an unconventional approach.  
- You need to decide *which* algorithmic primitive(s) to apply first, how to combine them, and in what order to iterate/evaluate.

**Core Analysis Steps**
1. **Read & Annotate** – highlight every noun/verb: *range, query, update, graph, path, subset, modulo, prime, subset, interval, schedule, tree, string, matrix*.  
2. **Keyword Mapping** – map highlighted words to candidate techniques using the *Keyword ↔ Skill* table (see the orchestrator’s `KEYWORD_MAP`).  
3. **Constraint Scoring** – for each candidate compute a quick score:  

   ```
   score = 0.4 * timeFit + 0.3 * spaceFit – 0.3 * codingDifficulty
   ```
   - `timeFit` = 1 / (expected complexity vs constraints).  
   - `spaceFit` = 1 if memory ceiling allows the data structure, else 0.  
   - `codingDifficulty` = subjective 1‑5 (lower is better).  

4. **Select a Primary Technique** – pick the highest‑scoring technique. If the score is below a threshold (e.g., 0.4), fall back to a *brute‑force + optimisation* plan (enumerate, prune, or use meet‑in‑the‑middle).  
5. **Design a Hybrid Flow** – many C/D/E problems require *two* or more techniques in sequence. Sketch the flow:  

   ```
   preprocess → primary technique → post‑process → optional secondary technique
   ```
   Example: “first build a Sparse Table for RMQ, then run a DP on the resulting intervals”.  
6. **Reference Problems** – locate 2‑3 Codeforces problems (usually C, D or E) that use a similar hybrid. Study their editorial to see *how* the combination was realised.  
7. **Implement & Test** – write the solution using the starter templates for each involved skill (the orchestrator can return multiple templates). Run the sample tests from the editoriaL, then generate random small stresses and compare with a brute‑force validator.

**Toolbox of Less‑Common Primitives** (brief reminders, time complexity included)

| Skill | Typical Complexity | When it shines |
|-------|-------------------|----------------|
| **Bitmask DP** | O(2ⁿ · poly(n)) | n ≤ 20, subset selection, TSP, exact cover |
| **Sparse Table** | O(N log N) build, O(1) query | static RMQ, many queries, no updates |
| **Segment Tree (with lazy)** | O(N) build, O(log N) range update/query | range chmin/chmax, dynamic updates |
| **Dijkstra** | O((N+M) log N) | single‑source shortest path, non‑negative weights |
| **Floyd‑Warshall** | O(N³) | all‑pairs on dense graphs, N ≤ 400 |
| **Monte‑Carlo / Randomised** | expected O(N log N) | when deterministic bound is too high, e.g., randomised hashing |
| **Game Theory (Sprague‑Grundy)** | O(N · maxMove) | impartial take‑away games, Nim‑like |
| **Number‑Theoretic Functions** (sieve, totient, mod inverse) | O(N log log N) / O(log M) | modular arithmetic, combinatorics modulo prime |
| **Two‑Pointer / Sliding Window** | O(N) | linear scans, subarray/substring problems, non‑negative numbers |
| **Divide & Conquer** | O(N log N) (merge sort style) | sorting, order statistics, closest pair |
| **Matrix Exponentiation** | O(K³ log N) | linear recurrences, DP with large N |
| **Aho‑Corasick** | O(N + M + matches) | multiple pattern matching, dictionary |
| **KMP / Z‑Function** | O(N) | pattern searching, period detection |
| **Convex Hull** | O(N log N) | geometry, extreme points, area queries |

**Practical Workflow Example (Codeforces 1730C “Minimum Notation” – a D/E‑level problem)**  

1. **Annotate** – words: “string”, “prefix”, “suffix”, “reorder”.  
2. **Map** – “string” → *string hashing*, “prefix/suffix” → *KMP/Z‑function*, “reorder” → *sorting / two‑pointer*.  
3. **Score** – suppose hash gives O(1) substring comparison (timeFit = 1), sorting gives O(N log N) (timeFit = 0.6). Coding difficulty low (1). Score ≈ 0.4·1 + 0.3·0.6 – 0.3·1 ≈ 0.44.  
4. **Pick** – start with string hashing to compare any two substrings in O(1).  
5. **Hybrid** – after hashing, use a two‑pointer scan to find the lexicographically smallest rotation in O(N).  
6. **Reference** – CF 1730C editorial uses exactly hashing + two‑pointer; study it to see the exact implementation details.  
7. **Implement** – copy the *string hashing* template and the *two‑pointer variable‑size window* template, merge the `solve()` function as described, run the provided test cases, then generate random strings up to N = 10⁵ and verify against a brute‑force O(N²) rotation check.

**Extending the Skill Set**  
If after the hybrid step you still have unmet constraints (e.g., need to maintain dynamic updates), consider adding one of the following “advanced” skills on the fly:

- **Segment Tree with Lazy Propagation** (range updates)  
- **Binary Indexed Tree (Fenwick)** (prefix‑sum updates)  
- **Heavy‑Light Decomposition** (tree path queries)  

The orchestrator already knows how to fetch starter templates for these, so you can plug them in without leaving the analysis framework.

**Summary Checklist** (copy‑paste into any solution file)

```
# Problem‑Analysis Checklist
1️⃣  Annotate every keyword in the statement.
2️⃣  Map keywords to candidate skills (use KEYWORD_MAP).
3️⃣  Score each candidate (timeFit / spaceFit / codingDifficulty).
4️⃣  Pick the highest‑scoring technique; if score < 0.4 → brute‑force plan.
5️⃣  Sketch a hybrid flow (primary → optional secondary).
6️⃣  Find 2‑3 Codeforces C/D/E problems with similar hybrid; read editorial.
7️⃣  Implement using starter templates; test with sample cases.
8️⃣  Stress‑test against random small inputs and brute‑force validator.
9️⃣  Add complexity commentary at the top (e.g., // Time: O(N log N), Space: O(N)).
🔟  If new data structure needed, invoke the orchestrator to fetch its template.
```

**Pitfalls**
- Jumping to implementation before pinning down constraints (N, Q, modulus) — re-read them twice.
- Over-fitting to the sample: a pattern that matches the statement once may be a coincidence; verify on edge cases (N=1, all-equal, maximum values).
- Choosing the textbook solution that fits the theme instead of the one that fits the limits — always derive the required complexity from N first.
- Forgetting to state assumptions (sorted? distinct? connected?) in code comments; hidden assumptions are the top WA cause in hybrid problems.

**Further Reading**  
- “Introduction to Algorithms” (Cormen et al.) – Chapter 3 (Growth of Functions) and Chapter 15 (Dynamic Programming).  
- Codeforces Editorial series – especially problems labelled C, D, E for patterns of hybrid solutions.  
- *Competitive Programming 4* (Halim et al.) – Chapter  on “Advanced Techniques” for bit‑mask, sparse table, game theory.

---
---