# Graphs

## Table of Contents

- [Core concepts and representations](#core-concepts-and-representations)
- [BFS and DFS — the two workhorses](#bfs-and-dfs--the-two-workhorses)
- [Shortest paths — which algorithm when](#shortest-paths--which-algorithm-when)
- [Minimum spanning tree and connectivity](#minimum-spanning-tree-and-connectivity)
- [Common Interview Questions](#common-interview-questions)
- [Common mistakes beginners make](#common-mistakes-beginners-make)
- [Quick revision summary](#quick-revision-summary)
- [Tips and Edge Cases](#tips-and-edge-cases)
- [Further Reading](#further-reading)


Graph problems are a differentiator for 15-20 LPA offers at Google, Amazon and unicorns. Know the representations, BFS/DFS, topological sort, shortest paths, MST and union-find cold — and know when each applies. Think of a graph as a social network: people (vertices) and friendships (edges). Questions like "how many friend groups exist" or "is there a chain from A to B" are graph problems.

## Core concepts and representations

A graph is a set of vertices and edges, directed or undirected, weighted or unweighted.

- **Adjacency list**: array of lists; space O(V + E); the default choice. Each vertex stores its neighbours.
- **Adjacency matrix**: O(V^2) space; O(1) edge lookup; useful for dense graphs.
- **Edge list**: list of (u, v, w); used in Kruskal's MST.

Rule of thumb: say "I'll use an adjacency list — O(V + E) space, and most graphs are sparse" out loud. For grid problems, the "graph" is implicit: each cell is a vertex and the four directions are its edges, so you traverse with a visited set instead of building an adjacency list (see the island example below).

## BFS and DFS — the two workhorses

- **BFS** (queue): shortest path in unweighted graphs, level-order, connected components. Explores in rings like a stone dropped in water.
- **DFS** (stack/recursion): topological order, cycle detection, backtracking, SCCs (Tarjan/Kosaraju). Goes down one branch as far as possible before backtracking — the same mindset as [recursion and backtracking](recursion_backtracking.md).

```python
from collections import deque

def bfs(adj, start):
    visited = {start}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for neighbor in adj[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return visited
```

Dry run BFS on a line `1 - 2 - 3` starting at 1: visit 1, enqueue 2; pop 2, enqueue 3; pop 3. Visited order: 1, 2, 3. Now run DFS on the same line: 1, then 2, then 3 — same result, but on a star `1` connected to 2,3,4 the orders differ: BFS visits 1,2,3,4 (all one hop), DFS visits 1,2 then backtracks to 3,4. This difference is exactly why BFS gives shortest hops in unweighted graphs.

## Shortest paths — which algorithm when

| Algorithm | Works for | Complexity | Notes |
| --- | --- | --- | --- |
| BFS | unweighted | O(V + E) | shortest in number of edges |
| Dijkstra | non-negative weights | O((V+E) log V) | greedy, uses a [heap](heaps.md) |
| Bellman-Ford | any weights, detects negative cycles | O(VE) | relax all edges V-1 times |
| Floyd-Warshall | all-pairs | O(V^3) | DP over intermediate nodes |

Say "BFS for unweighted, Dijkstra for non-negative weighted, Bellman-Ford if negative weights exist" — that one sentence covers most interview probes. Floyd-Warshall is also a nice example of [dynamic programming](dynamic_programming.md) over paths.

## Minimum spanning tree and connectivity

- **Kruskal**: sort edges, union-find to avoid cycles - O(E log E). Greedy on the smallest edges first.
- **Prim**: grow one tree with a priority queue - O(E log V). Greedy on the cheapest edge from the current tree.
- **Union-find (DSU)**: nearly O(1) amortized with path compression and union by rank; used in Kruskal and "number of provinces" style problems.

```python
def find(parent, x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]   # path compression
        x = parent[x]
    return x

def union(parent, rank, a, b):
    ra, rb = find(parent, a), find(parent, b)
    if ra == rb:
        return
    if rank[ra] < rank[rb]:
        parent[ra] = rb
    elif rank[ra] > rank[rb]:
        parent[rb] = ra
    else:
        parent[rb] = ra
        rank[ra] += 1
```

## Common Interview Questions

- Number of islands - BFS/DFS over a grid (a matrix, so the [array](arrays.md) patterns apply to indexing).
- Course schedule (cycle detection / topological sort) - Kahn's algorithm or DFS coloring.
- Word ladder - BFS on transformed words.
- Network delay time - Dijkstra.
- Clone graph - BFS/DFS with a map.
- Cheapest flights within K stops - Bellman-Ford variant or modified Dijkstra.
- Walls and gates - multi-source BFS (push all gates, then flood).
- Number of connected components / provinces - union-find or DFS.

## Common mistakes beginners make

- Forgetting the visited set and looping forever on cyclic graphs.
- Using BFS where DFS belongs (or vice versa) without saying why.
- Mutating the grid during traversal and calling it "visited" — instead mark visited cells in a separate structure or with a sentinel, being careful not to corrupt data you still need.
- Dijkstra with stale heap entries — always check distance when popping.
- Not asking whether the graph is directed, weighted, and whether weights can be negative.

## Quick revision summary

- Adjacency list by default; grids are implicit graphs (4-direction neighbours).
- BFS = queue = shortest hops; DFS = recursion/stack = exhaustive search.
- Dijkstra (non-negative), Bellman-Ford (negative), Floyd-Warshall (all-pairs).
- Union-find: find with path compression + union by rank = nearly O(1).
- Cycle detection: directed -> three-colour DFS; undirected -> parent check.

## Tips and Edge Cases

- For grids, BFS/DFS with a visited set is the "graph" you will actually get in interviews.
- Cycle detection: for directed graphs use three-color DFS (white/gray/black); for undirected use a parent check.
- In Dijkstra, skip stale heap entries by checking the distance when popping.
- Ask whether the graph is directed, weighted and if weights can be negative.
- Topological sort is how build tools order dependencies — a good real-world anchor for interviews.

## Further Reading

- [Graph Data Structure and Algorithms - GeeksforGeeks](https://www.geeksforgeeks.org/graph-data-structure-and-algorithms/) - Complete topic index.
- [Dijkstra's Algorithm - Wikipedia](https://en.wikipedia.org/wiki/Dijkstra%27s_algorithm) - Greedy shortest path in depth.
- [Number of Islands - LeetCode](https://leetcode.com/problems/number-of-islands/) - Grid DFS classic.
- [Course Schedule - LeetCode](https://leetcode.com/problems/course-schedule/) - Topological sort application.

## Related Topics

- [trees.md](trees.md)
- [dynamic_programming.md](dynamic_programming.md)
- [recursion_backtracking.md](recursion_backtracking.md)
- [stacks_queues.md](stacks_queues.md)
- [greedy.md](greedy.md)
- [hash_tables.md](hash_tables.md)
- [heaps.md](heaps.md)
- [stack_based_problems.md](stack_based_problems.md)

*Generated by job-prep-cli on 2026-08-05.*
