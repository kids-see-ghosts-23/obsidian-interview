# Graphs

Graph problems are a differentiator for 15-20 LPA offers at Google, Amazon and unicorns. Know the representations, BFS/DFS, topological sort, shortest paths, MST and union-find cold - and know when each applies.

## Core concepts

A graph is a set of vertices and edges, directed or undirected, weighted or unweighted.

- **Adjacency list**: array of lists; space O(V + E); the default choice.
- **Adjacency matrix**: O(V^2) space; O(1) edge lookup; useful for dense graphs.
- **Edge list**: list of (u, v, w); used in Kruskal's MST.

Traversal:

- **BFS** (queue): shortest path in unweighted graphs, level-order, connected components.
- **DFS** (stack/recursion): topological order, cycle detection, backtracking, SCCs (Tarjan/Kosaraju).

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

## Shortest paths

- **Dijkstra**: non-negative weights only, O((V+E) log V) with a priority queue; greedy by nature.
- **Bellman-Ford**: handles negative weights and detects negative cycles, O(VE).
- **Floyd-Warshall**: all-pairs, O(V^3).
- **BFS**: shortest path in unweighted graphs.

## Minimum spanning tree and connectivity

- **Kruskal**: sort edges, union-find to avoid cycles - O(E log E).
- **Prim**: grow one tree with a priority queue - O(E log V).
- **Union-find (DSU)**: nearly O(1) amortized with path compression and union by rank; used in Kruskal and "number of provinces" style problems.

## Common interview questions

- Number of islands - BFS/DFS over a grid.
- Course schedule (cycle detection / topological sort) - Kahn's algorithm or DFS coloring.
- Word ladder - BFS on transformed words.
- Network delay time - Dijkstra.
- Clone graph - BFS/DFS with a map.
- Cheapest flights within K stops - Bellman-Ford variant or modified Dijkstra.
- Walls and gates - multi-source BFS.

## Tips and edge cases

- For grids, BFS/DFS with a visited set is the "graph" you will actually get in interviews.
- Cycle detection: for directed graphs use three-color DFS (white/gray/black); for undirected use a parent check.
- In Dijkstra, only skip stale heap entries by checking the distance when popping.
- Ask whether the graph is directed, weighted and if weights can be negative.

## Further Reading

- [Graph Data Structure and Algorithms - GeeksforGeeks](https://www.geeksforgeeks.org/graph-data-structure-and-algorithms/) - Complete topic index.
- [Dijkstra's Algorithm - Wikipedia](https://en.wikipedia.org/wiki/Dijkstra%27s_algorithm) - Greedy shortest path in depth.
- [Number of Islands - LeetCode](https://leetcode.com/problems/number-of-islands/) - Grid DFS classic.
- [Course Schedule - LeetCode](https://leetcode.com/problems/course-schedule/) - Topological sort application.
