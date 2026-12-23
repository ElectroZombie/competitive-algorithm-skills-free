# Graph Representation (Adjacency List vs Matrix)

**Concept**  
Choose the right graph representation based on density: adjacency list for sparse graphs, matrix for dense graphs or frequent edge queries.

**When To Use**  
- Sparse (M << N²) → adjacency list (vector of vectors).
- Dense or need O(1) edge lookup → adjacency matrix.

**Key Steps**  
1. `adj[u]` = list of `(v, weight)` for sparse.
2. `mat[u][v]` = weight or 0/INF for dense.

**C++**
```cpp
// Sparse: adjacency list
vector<vector<pair<int,int>>> adj(N);
void addEdge(int u, int v, int w) { adj[u].push_back({v, w}); }

// Dense: adjacency matrix
vector<vector<int>> mat(N, vector<int>(N, INT_MAX));
void addEdge(int u, int v, int w) { mat[u][v] = w; mat[v][u] = w; }
```

**Python**
```python
# Sparse
adj = [[] for _ in range(N)]
def add_edge(u, v, w): adj[u].append((v, w))

# Dense
mat = [[float('inf')]*N for _ in range(N)]
def add_edge(u, v, w): mat[u][v] = w; mat[v][u] = w
```

**Java 17**
```java
// Sparse: adjacency list
static List<List<int[]>> adj;   // each entry: {to, weight}
static void addEdge(int u, int v, int w) { adj.get(u).add(new int[]{v, w}); }

// Dense: adjacency matrix
static int[][] mat;             // Integer.MAX_VALUE = no edge
static void addEdgeM(int u, int v, int w) { mat[u][v] = w; mat[v][u] = w; }
```

**Examples**  
1. Codeforces 196A – Training (BFS on adjacency list)
2. UVa 10609 – Count the Crossings (Floyd on matrix)

**Pitfalls**  
- Adjacency matrix memory O(N²); avoid for N > 5000.
- Adjacency list doesn't support O(1) edge lookup; need hash set if required.