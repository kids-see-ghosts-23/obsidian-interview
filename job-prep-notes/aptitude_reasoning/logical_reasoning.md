# Logical Reasoning

## Table of Contents

- [Blood relations](#blood-relations)
- [Seating arrangements](#seating-arrangements)
- [Syllogisms and statements-conclusions](#syllogisms-and-statements-conclusions)
- [Number and letter series](#number-and-letter-series)
- [Puzzles and analytical reasoning](#puzzles-and-analytical-reasoning)
- [Common Interview Questions](#common-interview-questions)
- [Common mistakes beginners make](#common-mistakes-beginners-make)
- [Quick revision summary](#quick-revision-summary)
- [Tips and Edge Cases](#tips-and-edge-cases)
- [Further Reading](#further-reading)


Logical reasoning sections test systematic thinking under time pressure in aptitude screens and some HR rounds. The question families are predictable - learn the methods and practice with a timer. Think of it as debugging a puzzle: you build a small model (family tree, seating circle, Venn diagram) and let the clues fill it in.

## Blood relations

- Build the family tree from the statement, then answer with "pointing to a man..." style questions.
- Memorize mappings: brother/sister of father = uncle/aunt; father's father = grandfather; son of one's brother = nephew; daughter of one's sister = niece; husband of one's sister = brother-in-law.
- Trick: re-read gender carefully - "his son" vs "her son" changes the answer.

The method: draw the tree with the speaker as the anchor, add each relation as an arrow, then read the answer off the picture. Never answer from mental arithmetic of relations — one wrong link and the whole tree collapses.

## Seating arrangements

- Linear, circular and rectangular arrangements with clues like "A sits second to the right of B".
- Method: draw the shape, place definite positions first, then conditional ones; track left/right by the people's facing direction.
- Always note who faces whom: "A faces B" in circular rows pairs two facing rows.

```text
Clue: A is second to the right of B; C sits opposite A; D is between A and B.
Draw a circle, anchor B, place A by the right-rule (clockwise if all face center),
then fill C and D. One clue at a time.
```

The facing-direction trap is the #1 error: "right of B" flips if people face outward. State your assumption ("everyone faces the center") before solving.

## Syllogisms and statements-conclusions

- Use Venn-diagram thinking, not intuition: two statements -> one or two conclusions.
- Standard forms: All A are B; Some A are B; No A are B; Some A are not B.
- Golden rules: "All A are B" does not imply "All B are A"; "Some A are B" does not imply "Some A are not B"; "No A are B" implies "No B are A".
- If a conclusion is definitely false in any Venn layout, it does not follow.

The method: draw every possible Venn layout that satisfies the statements; a conclusion follows only if it is true in ALL layouts. If one layout breaks it, the conclusion does not follow.

## Number and letter series

- Number series: arithmetic/geometric differences, alternating patterns, squares/cubes, primes, or combinations (diff of diffs).
- Letter series: alphabetical positions (A=1 ... Z=26), cycles, skip patterns.
- Odd-one-out: classify by the property most items share.

For number series, when the differences do not look constant, compute the differences OF the differences — many "hard" series are just quadratic (2, 6, 12, 20, 30, ? -> +4, +6, +8, +10 -> 42).

## Puzzles and analytical reasoning

- Order/ranking puzzles ("A is taller than B, C is shorter than D...") - draw ranking lines.
- Scheduling puzzles (days of the week, shifts) - use a table and eliminate.
- Coding-decoding: letter shifts (Caesar), reversing, and word-to-code mappings.

## Common Interview Questions

- A is the brother of B's mother. What is A to B? (Maternal uncle.)
- Five people in a circle, A opposite B, C right of A... who is left of D?
- Statements: All dogs are animals; Some animals are pets. Conclusions?
- 2, 6, 12, 20, 30, ? (42 - n^2 + n)
- If CAT is coded as DBU, how is DOG coded? (+1 each letter -> EPH)

## Common mistakes beginners make

- Solving syllogisms by intuition instead of Venn layouts.
- Forgetting facing direction in seating puzzles.
- One wrong node in a blood-relations tree, then compounding errors.
- Not drawing anything — trying to hold the puzzle in your head.
- Rushing past the "not follow" phrasing (some conclusions are valid but not asked).

## Quick revision summary

- Blood relations: draw the tree, anchor the speaker, mind the gender.
- Seating: draw the shape, definite clues first, note facing direction.
- Syllogisms: Venn all layouts; conclusion follows only if true in every layout.
- Series: check differences, then differences-of-differences; letters via A=1.
- Puzzles: tables, ranking lines, elimination.

## Tips and Edge Cases

- Never answer from intuition in syllogisms - draw the Venn possibilities.
- In seating, state your assumption (everyone faces center for circular) before solving.
- Practice 15 questions per family; speed comes from recognizing the type instantly.
- When stuck, test each option against the clues rather than solving from scratch.
- Puzzle-brain questions extend into interviews — see [puzzles and brain teasers](../resume_interview/puzzles_brainteasers.md).

## Further Reading

- [Logical Reasoning - IndiaBIX](https://www.indiabix.com/logical-reasoning/questions-and-answers/) - Topic-wise practice.
- [Logical Reasoning - GeeksforGeeks](https://www.geeksforgeeks.org/logical-reasoning/) - Methods and examples.
- [Blood Relations - Testbook](https://testbook.com/learn/aptitude-blood-relations) - Family-tree method.
- [Syllogism - Wikipedia](https://en.wikipedia.org/wiki/Syllogism) - Formal logic basics.

## Related Topics

- [quantitative.md](quantitative.md)
- [verbal_ability.md](verbal_ability.md)
- [puzzles_brainteasers.md](../resume_interview/puzzles_brainteasers.md)

*Generated by job-prep-cli on 2026-08-05.*
