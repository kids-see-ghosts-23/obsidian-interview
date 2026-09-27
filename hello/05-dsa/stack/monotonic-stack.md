---
title: "Monotonic Stack"
source: https://www.hellointerview.com/learn/code/stack/monotonic-stack
course: code
scraped: 2026-09-12
---

# Monotonic Stack

A **monotonic stack** is a special type of stack in which all elements on the stack are sorted in either descending or ascending order. The ordering can be **strict** (no duplicates allowed) or **non-strict** (duplicates allowed), which variant you use depends on the problem. In most problems, including the ones below, a non-strict monotonic stack works. It is used to solve problems that require finding the next greater or next smaller element in an array.

#### Problem: Next Greater Element

Given an array of integers, find the next greater element for each element in the array. The next greater element of an element x is the first element to the right of x that is greater than x. If there is no such element, then the next greater element is -1.

**Example**
Input: [2, 1, 3, 2, 4, 3]
Output: [3, 3, 4, 4, -1, -1]

The solution iterates over each index in the input array. For each index, it checks if the element at that index is the next greater element for any previous elements in the array. In order to perform that check efficiently, we'll use a **monotonic decreasing stack**.

We start by initializing our stack and our results array, with each value in the results array initialized to -1. Our stack stores the indexes of the elements in the input array that have not yet found their next greater element.

```
def nextGreaterElement(nums):
  n = len(nums)
  result = [-1] * n
  stack = []

  for i in range(n):
    while stack and nums[i] > nums[stack[-1]]:
      index = stack.pop()
      result[index] = nums[i]
    stack.append(i)

  return result
```

We then iterate over the input array. To check if the current element nums[i] is the next greater element for any of the previous elements in the array, we compare the current element with the element at the index at the top of the stack nums[stack[-1]].

If the stack is empty, or if nums[i] is less than nums[stack[-1]], we push the current index onto the stack.

```
def nextGreaterElement(nums):
  n = len(nums)
  result = [-1] * n
  stack = []

  for i in range(n):
    while stack and nums[i] > nums[stack[-1]]:
      index = stack.pop()
      result[index] = nums[i]
    stack.append(i)

  return result
```

Recall that the stack contains the indexes of the elements in the input array that have not yet found their next greater element. At this point, we can see that the values at each of the indexes on the stack (i.e. nums[0] and nums[1]) are monotonically decreasing. This property allows us to check if nums[i] is the next greater element for any of the indexes on the stack efficiently.

If nums[i] is smaller than nums[stack[-1]], because the stack is monotonically decreasing, **we also know that nums[i] is not the next greater element for any of the other indexes on the stack as well**, so we can push index i onto the stack.

If the nums[i] is greater than nums[stack[-1]], then we have found the next greater element for the index stack[-1]. So we pop that index from the stack (idx), and update results[idx] to be nums[i].

Because it is still possible for nums[i] to be the next greatest element for the remaining indexes on the stack, we have to repeat this processing operation until nums[i] is not greater than nums[stack[-1]], at which point we have finished processing all the indexes for which nums[i] is the next greatest element, so we push i onto the stack.

```
def nextGreaterElement(nums):
  n = len(nums)
  result = [-1] * n
  stack = []

  for i in range(n):
    while stack and nums[i] > nums[stack[-1]]:
      index = stack.pop()
      result[index] = nums[i]
    stack.append(i)

  return result
```

This process continues until the end of the input array, at which point the results array contains the next greater element for each element in the input array, or -1 if there is no such element.

#### Solution

```
def nextGreaterElement(nums):
  n = len(nums)
  result = [-1] * n
  stack = []

  for i in range(n):
    while stack and nums[i] > nums[stack[-1]]:
      index = stack.pop()
      result[index] = nums[i]
    stack.append(i)

  return result
```

#### Next Smaller Element

Following the same pattern, we can use a **monotonically increasing stack** to solve problems that require finding the next smaller element in an array.

```
def nextSmallerElement(nums):
  n = len(nums)
  result = [-1] * n
  stack = []

  for i in range(n):
    while stack and nums[i] < nums[stack[-1]]:
      index = stack.pop()
      result[index] = nums[i]
    stack.append(i)

  return result
```

#### Practice Problems

For more practice with problems that use a monotonic stack, try:

**Daily Temperatures**
[Leetcode](https://www.leetcode.com/problems/daily-temperatures/) | [Solution](https://www.hellointerview.com/learn/code/stack/daily-temperatures)

**Largest Rectangle in Histogram**
[Leetcode](https://www.leetcode.com/problems/largest-rectangle-in-histogram/) | [Solution](https://www.hellointerview.com/learn/code/stack/largest-rectangle-in-histogram)

**Buildings with an Ocean View**
[Leetcode](https://www.leetcode.com/problems/buildings-with-an-ocean-view/)
