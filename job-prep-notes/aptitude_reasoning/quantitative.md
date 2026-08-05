# Quantitative Aptitude

## Table of Contents

- [Percentages and profit/loss](#percentages-and-profitloss)
- [Speed, time and distance](#speed-time-and-distance)
- [Simple and compound interest](#simple-and-compound-interest)
- [Ratio, proportion and partnership](#ratio-proportion-and-partnership)
- [Time and work](#time-and-work)
- [Probability and permutations](#probability-and-permutations)
- [Common Interview Questions](#common-interview-questions)
- [Common mistakes beginners make](#common-mistakes-beginners-make)
- [Quick revision summary](#quick-revision-summary)
- [Tips and Edge Cases](#tips-and-edge-cases)
- [Further Reading](#further-reading)


Quantitative aptitude gates the first screening round at service-based companies and some product companies - and a wrong answer there ends the process before DSA even starts. The topics are few and the shortcuts are learnable. Think of it as mental math with formulas: every topic has 3-4 core formulas, and everything else is recognizing which one applies.

## Percentages and profit/loss

- Percentage change: `new = old * (1 + p/100)`; successive changes compound - two changes of +10% and -10% net -1%.
- Profit = SP - CP; profit% = profit/CP * 100. Markup and discount: SP = MP * (1 - d/100).
- Quick wins: convert to fractions (25% = 1/4, 12.5% = 1/8) for mental math.

The successive-change shortcut is a screener favourite: +10% then -10% is NOT 0% — it is -1% (because the 10% loss applies to the bigger number). Any "two successive changes" question uses `a + b + ab/100`.

## Speed, time and distance

- `distance = speed * time`; convert km/h to m/s by dividing by 3.6 (18/5).
- **Relative speed**: same direction = difference; opposite = sum.
- Average speed for two equal distances at speeds a and b: `2ab/(a+b)` - never the arithmetic mean.
- Boats and streams: downstream = boat + stream, upstream = boat - stream.

The average-speed trap: 30 km at 20 km/h and 30 km at 30 km/h averages to 24 km/h, not 25. Because time is the denominator, the harmonic mean `2ab/(a+b)` applies — never the arithmetic mean of the speeds.

## Simple and compound interest

- SI = P*r*t/100. CI = P * (1 + r/100)^t - P.
- CI is the exponential version; over multiple years CI always exceeds SI.
- Rule of 72: doubling time approx 72/rate.

## Ratio, proportion and partnership

- Divide a total in ratio a:b:c - share = total * part/sum of parts.
- Partnership: profit shares proportional to capital * time.
- Chain rule for work problems (men-days).

## Time and work

- Rate = 1/time; combined rate = sum of rates.
- A does a job in 10 days, B in 15: together in 6 days (1/10 + 1/15 = 1/6).
- Pipes and cisterns follow the same math (filling = positive, emptying = negative).

## Probability and permutations

- P(event) = favorable/total. Independent events multiply; mutually exclusive add.
- nPr = n!/(n-r)! (order matters); nCr = n!/(r!(n-r)!) (order does not).
- At least one = 1 - P(none).
- Classic: two dice sums, card problems, coin tosses, picking balls from bags (with/without replacement).

```text
A bag has 3 red and 4 blue balls. Two drawn without replacement:
P(both red) = (3/7) * (2/6) = 1/7.
```

Note the "without replacement" detail: after the first red ball, only 2 reds remain out of 6 total. The same combinatorics powers [math and number theory](../dsa/math_number_theory.md) in the coding interviews.

## Common Interview Questions

- A shopkeeper sells at a loss of 10% but uses a false weight of 900g for 1kg - overall profit? (Known trick; solve via CP per kg.)
- Train 150m long at 60 km/h crossing a pole - time = 150 / (60*5/18) = 9 s.
- A and B together finish a job in 8 days, A alone in 12 - B alone in 24.
- Average speed for 30 km at 20 km/h and 30 km at 30 km/h = 24 km/h.
- Probability of at least one head in 3 tosses = 7/8.

## Common mistakes beginners make

- Unit errors: km/h vs m/s, hours vs minutes (the #1 cause of wrong answers).
- Using arithmetic mean for average speed over equal distances.
- Treating successive percentage changes as additive.
- Forgetting "without replacement" changes probabilities between draws.
- Misreading ratio questions (share vs total).

## Quick revision summary

- Percentages: successive changes = a + b + ab/100.
- Speed: km/h -> m/s divide by 3.6; relative speed = sum (opposite) or diff (same).
- Average speed over equal distances = 2ab/(a+b).
- Time & work: rate = 1/time, add rates.
- Probability: at least one = 1 - P(none); watch with/without replacement.

## Tips and Edge Cases

- Read units carefully (km/h vs m/s, hours vs minutes) - most errors are unit errors.
- Learn 10-15 shortcut fractions/percentages by heart for speed.
- Practice 20 questions per topic with a timer; the screen is time-bound.
- Cross-check with approximation when an answer looks off.
- The reasoning sections pair with this — see [logical reasoning](logical_reasoning.md) and [verbal ability](verbal_ability.md).

## Further Reading

- [Quantitative Aptitude - IndiaBIX](https://www.indiabix.com/aptitude/questions-and-answers/) - Topic-wise practice sets.
- [Quantitative Aptitude - GeeksforGeeks](https://www.geeksforgeeks.org/quantitative-aptitude/) - Formulas and solved examples.
- [Speed, Time and Distance - Khan Academy](https://www.khanacademy.org/math/cc-sixth-grade-math/x0267d782:cc-6th-rates-and-percentages) - Foundation concepts.
- [Probability - Khan Academy](https://www.khanacademy.org/math/statistics-probability/probability-library) - From basics to advanced.

## Related Topics

- [logical_reasoning.md](logical_reasoning.md)
- [verbal_ability.md](verbal_ability.md)
- [math_number_theory.md](../dsa/math_number_theory.md)
- [puzzles_brainteasers.md](../resume_interview/puzzles_brainteasers.md)

*Generated by job-prep-cli on 2026-08-05.*
