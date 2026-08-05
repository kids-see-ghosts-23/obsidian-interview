# Stack-Based Problems

Stack problems are the fastest way interviewers gauge problem-solving fluency - they are short, pattern-driven and appear at every 15-20 LPA company. Master the monotonic stack and parsing patterns and this section is a guaranteed score.

## Core concepts

A stack enforces LIFO, which naturally models nesting, backtracking and "most recent unfinished business". The classic problems:

- Balanced parentheses and nesting checks.
- Expression evaluation (infix to postfix, evaluation).
- Next greater/smaller element (monotonic stack).
- Histogram-style area problems.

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

## Monotonic stack - the workhorse

Maintain a stack that is always increasing or decreasing. When a new element violates the order, pop and record answers for the popped elements.

- **Next greater element**: push indices, pop while `nums[stack[-1]] < nums[i]`.
- **Largest rectangle in histogram**: for each bar, find the nearest smaller bar on each side using a monotonic stack; area = height * (right - left - 1).
- **Daily temperatures**: days until a warmer day - next greater with index distance.

```python
def largest_rectangle_area(heights):
    stack, max_area = [], 0
    for i, h in enumerate(heights + [0]):
        while stack and heights[stack[-1]] >= h:
            height = heights[stack.pop()]
            width = i if not stack else i - stack[-1] - 1
            max_area = max(max_area, height * width)
        stack.append(i)
    return max_area
```

## Expression evaluation

- **Infix to postfix (Shunting-yard)**: operators go on the stack; pop higher-or-equal precedence operators when a new operator arrives.
- **Evaluate postfix**: push operands, pop two on an operator.
- **Evaluate infix with parentheses**: two stacks (values and operators) or convert first.

## Common interview questions

- Valid parentheses (and with wildcards / multiple bracket types).
- Largest rectangle in histogram - asked at Amazon and Flipkart.
- Next greater element (I, II, III variants).
- Min stack - O(1) min alongside push/pop.
- Basic calculator (I/II) - expression evaluation with precedence.
- Longest valid parentheses - stack of indices.
- Trapping rain water - stack or two pointers.

## Tips and edge cases

- Decide whether to store indices or values in the stack; storing indices is safer because you can retrieve both.
- Append a sentinel (0 or -1) to the input to flush the stack at the end - the histogram trick above.
- For parentheses problems, pushing indices (not characters) lets you compute lengths.
- Dry-run the monotonic stack on paper once per problem type before the interview.

## Further Reading

- [Stack Data Structure - GeeksforGeeks](https://www.geeksforgeeks.org/stack-data-structure/) - Applications overview.
- [Monotonic Stack Templates - LeetCode Discuss](https://leetcode.com/discuss/study-guide/2347639/a-comprehensive-guide-and-template-for-monotonic-stack-based-problems) - Template catalog.
- [Largest Rectangle in Histogram - LeetCode](https://leetcode.com/problems/largest-rectangle-in-histogram/) - Monotonic stack classic.
- [Valid Parentheses - LeetCode](https://leetcode.com/problems/valid-parentheses/) - Warm-up problem.
