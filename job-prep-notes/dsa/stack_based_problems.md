# Stack-Based Problems

## Table of Contents

- [Balanced parentheses (walkthrough)](#balanced-parentheses-walkthrough)
- [Monotonic stack — the workhorse](#monotonic-stack--the-workhorse)
- [Expression evaluation](#expression-evaluation)
- [Common Interview Questions](#common-interview-questions)
- [Common mistakes beginners make](#common-mistakes-beginners-make)
- [Quick revision summary](#quick-revision-summary)
- [Tips and Edge Cases](#tips-and-edge-cases)
- [Further Reading](#further-reading)


Stack problems are the fastest way interviewers gauge problem-solving fluency — they are short, pattern-driven and appear at every 15-20 LPA company. Master the monotonic stack and parsing patterns and this section is a guaranteed score. A stack is perfect whenever there is "most recent unfinished business": nesting, matched pairs, and pending decisions. The [stacks and queues](stacks_queues.md) note covers the data structure itself; this note is about the problems.

## Balanced parentheses (walkthrough)

Push opening brackets; on a closing bracket, the top of the stack must be the matching opener — otherwise the string is unbalanced. At the end the stack must be empty.

```python
def is_balanced(s):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in pairs.values():
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack
```

Dry run on `"([{}])"`: push (; push [; push {; } matches { -> pop; ] matches [ -> pop; ) matches ( -> pop. Stack empty -> valid. On `"([)]"`: push (; push [; ) expects ( but top is [ -> invalid. The stack's LIFO nature is exactly what nesting requires.

## Monotonic stack — the workhorse

Maintain a stack that is always increasing or decreasing. When a new element violates the order, pop and record answers for the popped elements.

- **Next greater element**: push indices, pop while `nums[stack[-1]] < nums[i]` — the full dry run is in the [stacks and queues](stacks_queues.md) note.
- **Largest rectangle in histogram**: for each bar, find the nearest smaller bar on each side using a monotonic stack; area = height * (right - left - 1).
- **Daily temperatures**: days until a warmer day - next greater with index distance.

```python
def largest_rectangle_area(heights):
    stack, max_area = [], 0
    for i, h in enumerate(heights + [0]):     # sentinel 0 flushes the stack
        while stack and heights[stack[-1]] >= h:
            height = heights[stack.pop()]
            width = i if not stack else i - stack[-1] - 1
            max_area = max(max_area, height * width)
        stack.append(i)
    return max_area
```

Walkthrough on `[2, 1, 5, 6, 2, 3]`: the sentinel `0` at the end forces every remaining bar to be popped with its computed width. The largest area is 10 (the 5x2 block of bars 5, 6). Every bar is pushed once and popped once -> O(n). This problem is asked at Amazon and Flipkart, and the "sentinel to flush the stack" trick is worth naming out loud.

## Expression evaluation

- **Infix to postfix (Shunting-yard)**: operators go on the stack; pop higher-or-equal precedence operators when a new operator arrives.
- **Evaluate postfix**: push operands, pop two on an operator.
- **Evaluate infix with parentheses**: two stacks (values and operators) or convert first.

The precedence rule: when you read an operator, all operators on the stack with precedence >= it must be emitted first. That is why `2 + 3 * 4` becomes `2 3 4 * +`, not `2 3 + 4 *`.

## Common Interview Questions

- Valid parentheses (and with wildcards / multiple bracket types).
- Largest rectangle in histogram - asked at Amazon and Flipkart.
- Next greater element (I, II, III variants).
- Min stack - O(1) min alongside push/pop.
- Basic calculator (I/II) - expression evaluation with precedence.
- Longest valid parentheses - stack of indices.
- Trapping rain water - stack or two pointers (see [two pointers](sliding_window_two_pointers.md)).

## Common mistakes beginners make

- Storing values instead of indices when you need positions (widths, distances).
- Forgetting to flush the stack at the end (no sentinel).
- Popping before checking the stack is non-empty.
- Using a stack where a deque or queue is needed (order matters).
- Wrong precedence handling in expression evaluation (equal-precedence left-to-right rule).

## Quick revision summary

- LIFO = nesting, matched pairs, pending decisions.
- Monotonic stack: O(n) for next-greater/smaller and histogram areas.
- Sentinel values flush the stack cleanly at the end.
- Expression evaluation: shunting-yard for infix, one stack for postfix.
- Store indices, not values, when distances matter.

## Tips and Edge Cases

- Decide whether to store indices or values in the stack; storing indices is safer because you can retrieve both.
- Append a sentinel (0 or -1) to the input to flush the stack at the end - the histogram trick above.
- For parentheses problems, pushing indices (not characters) lets you compute lengths.
- Dry-run the monotonic stack on paper once per problem type before the interview.
- Stack-based DFS is how [graph](graphs.md) traversal and [backtracking](recursion_backtracking.md) recursion actually execute — say this when asked "why does recursion use a stack?".

## Further Reading

- [Stack Data Structure - GeeksforGeeks](https://www.geeksforgeeks.org/stack-data-structure/) - Applications overview.
- [Monotonic Stack Templates - LeetCode Discuss](https://leetcode.com/discuss/study-guide/2347639/a-comprehensive-guide-and-template-for-monotonic-stack-based-problems) - Template catalog.
- [Largest Rectangle in Histogram - LeetCode](https://leetcode.com/problems/largest-rectangle-in-histogram/) - Monotonic stack classic.
- [Valid Parentheses - LeetCode](https://leetcode.com/problems/valid-parentheses/) - Warm-up problem.

## Related Topics

- [stacks_queues.md](stacks_queues.md)
- [arrays.md](arrays.md)
- [dynamic_programming.md](dynamic_programming.md)

*Generated by job-prep-cli on 2026-08-05.*
