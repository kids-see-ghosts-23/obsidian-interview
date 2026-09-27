---
title: "Shortest Path Algorithms"
source: https://www.hellointerview.com/learn/code/graphs/shortest-path-algorithms
course: code
scraped: 2026-09-12
---

# Shortest Path Algorithms

**Pre-Requisite**: [Depth-First Search](https://www.hellointerview.com/learn/code/depth-first-search/introduction), [Breadth-First Search](https://www.hellointerview.com/learn/code/breadth-first-search/introduction)

Finding shortest paths is one of the most fundamental graph problems. The algorithm you choose depends on one thing: **what are the edge weights?**

Let's have a look on each algorithm below.

### 1. BFS: When All Edges Are Equal

If every edge has the same cost (or weight = 1), BFS *is* your shortest path algorithm. If you're unfamiliar with BFS, start with [our BFS introduction](https://www.hellointerview.com/learn/code/breadth-first-search/introduction).

#### How BFS Finds Shortest Paths

BFS explores nodes level by level using a queue. The first time you reach a node, you've found the shortest path to it and no other path can be shorter because all edges cost the same.
