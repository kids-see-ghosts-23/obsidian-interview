---
title: "Insert Interval"
source: https://www.hellointerview.com/learn/code/intervals/insert-interval
course: code
scraped: 2026-09-12
---

# Insert Interval

You're given a list of intervals intervals that is already sorted by start time and has no overlaps, plus a single interval newInterval. Write a function that returns a new list containing all the intervals after newInterval has been inserted. The returned list must stay sorted by start time and have no overlaps, so any intervals that overlap once newInterval is added should be merged together. You don't need to modify intervals in place; just build and return the result.

Two intervals are considered overlapping if they share any common time, including if one ends exactly when another begins (e.g., [1,4] and [4,7] overlap and should be merged into [1,7]).

Input:

```python
intervals = [[1,3],[6,9]]
newInterval = [2,5]
```

Output:

```python
[[1,5],[6,9]]
```

Explanation: The new interval [2,5] overlaps with [1,3], so they are merged into [1,5].

Input:

```python
intervals = [[1,2],[3,5],[6,7],[8,10]]
newInterval = [5,6]
```

Output:

```python
[[1,2],[3,7],[8,10]]
```

Explanation: The new interval [5,6] touches [3,5] and [6,7], so all three are merged into [3,7].

### Explanation

We first want to create a new list merged to store the merged intervals we will return at the end.

This solution operates in 3 phases:

1. Add all the intervals ending before newInterval starts to merged.
2. Merge all overlapping intervals with newInterval and add that merged interval to merged.
3. Add all the intervals starting after newInterval to merged.

In this phase, we add all the intervals that end before newInterval starts to merged. This involves iterating through the intervals list until the current interval no longer ends before newInterval starts (i.e. intervals[i][1] >= newInterval[0]).

```
def insertIntervals(intervals, newInterval):
    merged = []
    i = 0
    n = len(intervals)

    while i < n and intervals[i][1] < newInterval[0]:
        merged.append(intervals[i])
        i += 1

    while i < n and intervals[i][0] <= newInterval[1]:
        newInterval[0] = min(intervals[i][0], newInterval[0])
        newInterval[1] = max(intervals[i][1], newInterval[1])
        i += 1

    merged.append(newInterval)
    for j in range(i, n):
        merged.append(intervals[j])

    return merged
```

In this phase, we merge all the intervals that overlap with newInterval together into a single interval by updating newInterval to be the minimum start and maximum end of all the overlapping intervals. This includes intervals that merely "touch" newInterval (e.g. [1,4] and [4,7] should merge into [1,7]). We iterate through the intervals list until the current interval starts after newInterval ends (i.e. intervals[i][0] > newInterval[1]).
When that condition is met, we add newInterval to merged and move onto phase 3.

```
def insertIntervals(intervals, newInterval):
    merged = []
    i = 0
    n = len(intervals)

    while i < n and intervals[i][1] < newInterval[0]:
        merged.append(intervals[i])
        i += 1

    while i < n and intervals[i][0] <= newInterval[1]:
        newInterval[0] = min(intervals[i][0], newInterval[0])
        newInterval[1] = max(intervals[i][1], newInterval[1])
        i += 1

    merged.append(newInterval)
    for j in range(i, n):
        merged.append(intervals[j])

    return merged
```

Phase 3 involves adding all the intervals starting after newInterval to merged. This involves iterating through the intervals list until the end of the list, and adding each interval to merged.

After completing these 3 phases, we return merged as the final result.

```
def insertIntervals(intervals, newInterval):
    merged = []
    i = 0
    n = len(intervals)

    while i < n and intervals[i][1] < newInterval[0]:
        merged.append(intervals[i])
        i += 1

    while i < n and intervals[i][0] <= newInterval[1]:
        newInterval[0] = min(intervals[i][0], newInterval[0])
        newInterval[1] = max(intervals[i][1], newInterval[1])
        i += 1

    merged.append(newInterval)
    for j in range(i, n):
        merged.append(intervals[j])

    return merged
```

Time Complexity: O(n) where `n` is the number of intervals. We iterate through all intervals once to merge them.

Space Complexity: O(n) where `n` is the number of intervals. We need space for the `merged` output array.

### Solution

```
def insertIntervals(intervals, newInterval):
    merged = []
    i = 0
    n = len(intervals)

    while i < n and intervals[i][1] < newInterval[0]:
        merged.append(intervals[i])
        i += 1

    while i < n and intervals[i][0] <= newInterval[1]:
        newInterval[0] = min(intervals[i][0], newInterval[0])
        newInterval[1] = max(intervals[i][1], newInterval[1])
        i += 1

    merged.append(newInterval)
    for j in range(i, n):
        merged.append(intervals[j])

    return merged
```
