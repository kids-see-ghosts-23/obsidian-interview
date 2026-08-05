# Puzzles and Brain Teasers

## Table of Contents

- [The classic families](#the-classic-families)
- [How to approach unknown puzzles](#how-to-approach-unknown-puzzles)
- [The reasoning behind common answers](#the-reasoning-behind-common-answers)
- [Common Interview Questions](#common-interview-questions)
- [Common mistakes beginners make](#common-mistakes-beginners-make)
- [Quick revision summary](#quick-revision-summary)
- [Tips and Edge Cases](#tips-and-edge-cases)
- [Further Reading](#further-reading)


While less common than before, puzzles still appear at Indian product companies (Walmart, Directi, some unicorns) in the 15-20 LPA bracket, and reasoning-style questions gate the aptitude screens. This note covers the recurring classic families. The skill that transfers: structured thinking under pressure — the same muscle as [logical reasoning](../aptitude_reasoning/logical_reasoning.md) and [quantitative aptitude](../aptitude_reasoning/quantitative.md).

## The classic families

- **Weighing puzzles**: 8 coins with one heavier - 2 weighings (3-3-2 split); 12 coins with one odd (heavier or lighter) - 3 weighings.
- **Probability**: boy-girl paradox, Monty Hall, dice sums, expected value of strategies, birthday paradox approximation.
- **Water jug / measuring**: 5L and 3L jugs to measure 4L - the state-space approach.
- **Two trains / relative speed**: classic speed-time-distance framing with relative motion.
- **Light bulbs and switches**: 3 switches + 1 room (heat is the third signal).
- **River crossing**: constraints-based sequential planning.
- **Counting**: handshakes in a room (n(n-1)/2), chessboard squares (sum of squares), clock-angle at time X.

## How to approach unknown puzzles

1. Restate and clarify assumptions (weighted? fair coin? can we mark?).
2. Try the smallest case by hand - find the pattern.
3. Model it: state space for jugs, binary encoding for weighing, decision tree for 12 coins.
4. Reason about lower bounds: how many bits of information can each experiment give? (A weighing has 3 outcomes: left, right, equal.)
5. Present the answer, then the intuition, then the proof sketch.

```text
8 coins, one heavier, balance scale:
  1) Weigh 3 vs 3.
     - Balanced: the odd coin is among the 2 left out -> weigh them.
     - Unbalanced: take the heavier 3, weigh 1 vs 1.
  2 weighings always.
```

The information-theory lens is the differentiator: with 3 outcomes per weighing, 2 weighings distinguish 3^2 = 9 cases, so 8 coins fit easily; 12 coins (24 possible cases) need 3 weighings (27 outcomes). Saying "each weighing is a ternary decision" instantly shows senior-level reasoning.

## The reasoning behind common answers

- **Monty Hall**: switching wins 2/3 - the host's reveal conveys information; simulate 3 doors to internalize.
- **12 coins in 3 weighings**: ternary logic - 3 outcomes per weighing give 27 combinations > 24 possibilities; design the tree so each outcome splits evenly.
- **Clock angle at H:M**: angle = |30H - 5.5M| mod 360.
- **Handshakes with n people**: n*(n-1)/2.
- **Chessboard squares**: 1^2 + 2^2 + ... + 8^2 = 204.

## Common Interview Questions

- You have 8 identical balls, one is heavier. Minimum weighings?
- Why does switching doors in Monty Hall improve your odds?
- Measure exactly 4 liters with 5L and 3L jugs.
- What is the angle between clock hands at 3:15?
- Two ropes each burn in 60 minutes unevenly - measure 45 minutes.
- A couple has two children; at least one is a boy. Probability both are boys? (1/3)

## Common mistakes beginners make

- Jumping to an answer without restating assumptions.
- Guessing when a structured partial answer scores better.
- Forgetting that probability puzzles often hinge on conditioning (the boy-girl paradox).
- Solving a variant of the puzzle the interviewer did not ask.
- Ignoring the lower-bound argument (how many outcomes each step gives).

## Quick revision summary

- Families: weighing, probability, jugs, relative speed, bulbs, river crossing, counting.
- Method: assumptions -> smallest case -> model -> information bound -> answer + proof.
- Key numbers: 3 outcomes per weighing; handshakes n(n-1)/2; clock |30H - 5.5M|.
- Process is scored more than the answer — think out loud.

## Tips and Edge Cases

- Think out loud - interviewers score the process, not just the answer.
- Name the tool: "this is a ternary decision problem, so each weighing gives 3 outcomes".
- If stuck, reduce the problem: "let me solve 4 coins first".
- Never guess randomly; a structured partial answer with the right framing beats a wrong guess.
- Practice 10-15 classics; the patterns repeat with new packaging.

## Further Reading

- [Puzzles - GeeksforGeeks](https://www.geeksforgeeks.org/puzzles/) - Large curated puzzle bank.
- [Monty Hall Problem - Wikipedia](https://en.wikipedia.org/wiki/Monty_Hall_problem) - The canonical probability puzzle.
- [River Crossing Puzzle - Wikipedia](https://en.wikipedia.org/wiki/River_crossing_puzzle) - Constraint modeling.
- [Brain Teasers - Brilliant](https://brilliant.org/courses/brain-teasers/) - Structured practice.

## Related Topics

- [logical_reasoning.md](../aptitude_reasoning/logical_reasoning.md)
- [quantitative.md](../aptitude_reasoning/quantitative.md)
- [math_number_theory.md](../dsa/math_number_theory.md)

*Generated by job-prep-cli on 2026-08-05.*
