---
title: "Spiral Matrix"
source: https://www.hellointerview.com/learn/code/matrices/spiral-matrix
course: code
scraped: 2026-09-12
---

# Spiral Matrix

Write a function to traverse an m x n matrix in spiral order and return all elements in a single list. The traversal should start from the top left corner and proceed clockwise, spiraling inward until every element has been visited.

Input:

```python
matrix = [
    [0,1,2],
    [3,4,5],
    [6,7,8]
]
```

Output:

```python
[0,1,2,5,8,7,6,3,4]
```

Explanation: The elements of the matrix are returned in the order they are visited in a clockwise spiral starting from the top left corner.

### Explanation

This solution uses 4 steps to traverse the matrix in spiral order:

#### 1. Top Row

The first step is to pop the first row of the matrix, while copying those elements into the result array from left to right.

```
from collections import deque

def spiral_order(matrix):
    matrix = deque(deque(row) for row in matrix)
    result = []
    while matrix:
        result.extend(matrix.popleft())
        if matrix and matrix[0]:
            for row in matrix:
                result.append(row.pop())
        if matrix:
            result.extend(reversed(matrix.pop()))
        if matrix and matrix[0]:
            for row in reversed(matrix):
                result.append(row.popleft())
    return result
```

#### 2. Right Column

Next, we traverse the right column of the matrix, popping the last element of each remaining row in matrix and copying those elements into the result array from top to bottom.

```
from collections import deque

def spiral_order(matrix):
    matrix = deque(deque(row) for row in matrix)
    result = []
    while matrix:
        result.extend(matrix.popleft())
        if matrix and matrix[0]:
            for row in matrix:
                result.append(row.pop())
        if matrix:
            result.extend(reversed(matrix.pop()))
        if matrix and matrix[0]:
            for row in reversed(matrix):
                result.append(row.popleft())
    return result
```

#### 3. Bottom Row

Next, we traverse the bottom row of the matrix, popping the last row of matrix and copying those elements into the result array from right to left.

```
from collections import deque

def spiral_order(matrix):
    matrix = deque(deque(row) for row in matrix)
    result = []
    while matrix:
        result.extend(matrix.popleft())
        if matrix and matrix[0]:
            for row in matrix:
                result.append(row.pop())
        if matrix:
            result.extend(reversed(matrix.pop()))
        if matrix and matrix[0]:
            for row in reversed(matrix):
                result.append(row.popleft())
    return result
```

#### 4. Left Column

Finally, we traverse the left column of the matrix, popping the first element of each remaining row in matrix and copying those elements into the result array from bottom to top.

```
from collections import deque

def spiral_order(matrix):
    matrix = deque(deque(row) for row in matrix)
    result = []
    while matrix:
        result.extend(matrix.popleft())
        if matrix and matrix[0]:
            for row in matrix:
                result.append(row.pop())
        if matrix:
            result.extend(reversed(matrix.pop()))
        if matrix and matrix[0]:
            for row in reversed(matrix):
                result.append(row.popleft())
    return result
```

#### Repeat

At this point, we have traversed the perimeter of the original matrix in a clockwise spiral order. We repeat the process for the inner submatrix, until there are no more elements left to traverse.

```
from collections import deque

def spiral_order(matrix):
    matrix = deque(deque(row) for row in matrix)
    result = []
    while matrix:
        result.extend(matrix.popleft())
        if matrix and matrix[0]:
            for row in matrix:
                result.append(row.pop())
        if matrix:
            result.extend(reversed(matrix.pop()))
        if matrix and matrix[0]:
            for row in reversed(matrix):
                result.append(row.popleft())
    return result
```

### Solution

```
from collections import deque

def spiral_order(matrix):
    matrix = deque(deque(row) for row in matrix)
    result = []
    while matrix:
        result.extend(matrix.popleft())
        if matrix and matrix[0]:
            for row in matrix:
                result.append(row.pop())
        if matrix:
            result.extend(reversed(matrix.pop()))
        if matrix and matrix[0]:
            for row in reversed(matrix):
                result.append(row.popleft())
    return result
```

Time Complexity: O(m * n) where `m` is the number of rows and `n` is the number of columns. We visit each element in the matrix once.

Space Complexity: O(m * n) for the result array that stores all matrix elements.
