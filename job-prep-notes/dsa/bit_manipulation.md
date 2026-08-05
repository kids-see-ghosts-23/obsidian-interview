# Bit Manipulation

## Table of Contents

- [Core concepts](#core-concepts)
- [The essential tricks](#the-essential-tricks)
- [Sum of two integers without + and - (walkthrough)](#sum-of-two-integers-without--and---walkthrough)
- [Masks and subsets](#masks-and-subsets)
- [Common Interview Questions](#common-interview-questions)
- [Common mistakes beginners make](#common-mistakes-beginners-make)
- [Quick revision summary](#quick-revision-summary)
- [Tips and Edge Cases](#tips-and-edge-cases)
- [Further Reading](#further-reading)


Bit manipulation questions are quick to ask and quick to spot weaknesses. Companies like Google, Amazon and Flipkart use them to test attention to detail. The XOR tricks below solve the majority of problems. Think of bits as light switches: every number is just a row of switches that are either ON (1) or OFF (0), and bitwise operators are the rules for flipping them.

## Core concepts

- `&` AND, `|` OR, `^` XOR, `~` NOT, `<<` left shift, `>>` right shift.
- `x << k` multiplies by 2^k (shift the switches left, pad zeros); `x >> k` divides by 2^k.
- XOR properties: `x ^ x = 0`, `x ^ 0 = x`, XOR is commutative and associative. This is the key to finding unique elements: identical pairs cancel out to 0.

```python
# Find the single non-duplicated number in an array where every other
# element appears twice.
def single_number(nums):
    result = 0
    for x in nums:
        result ^= x     # duplicates cancel: a ^ a = 0
    return result
```

Dry run on `[4, 1, 2, 1, 2]`: 4^1=5, 5^2=7, 7^1=6, 6^2=4. Every duplicate cancelled itself; the answer 4 survives. One pass, O(1) space — no hash map needed (though the [hash table](hash_tables.md) approach is the obvious first thought).

## The essential tricks

- Check if the k-th bit is set: `(x >> k) & 1`.
- Set the k-th bit: `x | (1 << k)`.
- Clear the k-th bit: `x & ~(1 << k)`.
- Toggle the k-th bit: `x ^ (1 << k)`.
- Get the lowest set bit: `x & (-x)` - isolates the rightmost 1.
- Clear the lowest set bit: `x & (x - 1)` - used in counting set bits.
- Power of two check: `x > 0 and (x & (x - 1)) == 0`.
- Count set bits: Brian Kernighan's method, O(number of set bits).

```python
def count_set_bits(x):
    count = 0
    while x:
        x &= x - 1        # knock out the lowest set bit each round
        count += 1
    return count
```

Why `x & (x - 1)` clears the lowest set bit: subtracting 1 flips the lowest 1 to 0 and all zeros below it to 1s; AND-ing with the original keeps everything above the lowest 1, clearing it. This also powers the power-of-two check: a power of two has exactly one set bit, so clearing it gives 0.

## Sum of two integers without + and - (walkthrough)

The pattern: XOR gives the sum without carries; AND-shifted-left gives the carries; repeat until no carries remain.

Dry run on 5 + 3 (101 + 011):

1. sum = 101 ^ 011 = 110 (6); carry = (101 & 011) << 1 = 001 << 1 = 010 (2).
2. sum = 110 ^ 010 = 100 (4); carry = (110 & 010) << 1 = 010 << 1 = 100 (4).
3. sum = 100 ^ 100 = 000; carry = (100 & 100) << 1 = 1000 (8).
4. sum = 000 ^ 1000 = 1000 (8); carry = 0. Answer: 8.

This "XOR for sum, AND-shift for carry" pattern is the interview classic and a great way to show depth.

## Masks and subsets

- A bitmask of n bits represents any subset of n items: iterate `mask` from 0 to (1 << n) - 1.
- Used in DP over subsets (travelling salesman, partitioning) - "bitmask DP". The [dynamic programming](dynamic_programming.md) note covers when this pays off (small n <= 20).

## Common Interview Questions

- Single number (one unique, all others twice) - XOR.
- Single number II / III - bit counting or grouping by a set bit.
- Number of 1 bits (Hamming weight).
- Reverse bits.
- Missing number - XOR or sum.
- Power of two.
- Sum of two integers without + and - - carry logic with AND and XOR.
- Find the two non-repeating numbers in an array - XOR all, then split on a set bit.

## Common mistakes beginners make

- Forgetting that XOR of duplicates cancels (using a hash map where XOR is O(1) space).
- Operator precedence bugs: in C-like languages `&` binds looser than `==` and `+` — always parenthesize.
- Shifting by negative amounts or by the width of the type.
- Right-shifting negative numbers (arithmetic vs logical shift differs across languages).
- Using bit tricks on floating-point numbers.

## Quick revision summary

- XOR: x^x=0, x^0=x — the "find the unique element" machine.
- Set/clear/toggle k-th bit with masks on 1 << k.
- `x & (x-1)` clears the lowest set bit; `x & (-x)` isolates it.
- Sum without +: XOR sum, AND carry, repeat.

## Tips and Edge Cases

- In Python, integers are arbitrary precision; right shift of negative numbers is arithmetic (sign-preserving) - be careful in ported Java/C++ code.
- State operator precedence if mixing bitwise and arithmetic (`&` binds looser than `+` in C-like languages) - use parentheses.
- When asked to "sum without +", remember the pattern: `sum = a ^ b; carry = (a & b) << 1; repeat until carry is 0`.
- Bitmask DP problems are advanced; only reach for them if the state space is small (n <= 20).
- Bit tricks pair well with [math and number theory](math_number_theory.md) problems (GCD, power, parity checks).

## Further Reading

- [Bitwise Operation - Wikipedia](https://en.wikipedia.org/wiki/Bitwise_operation) - Operator reference.
- [Bits Manipulation Important Tactics - GeeksforGeeks](https://www.geeksforgeeks.org/bits-manipulation-important-tactics/) - Cheat sheet of tricks.
- [Single Number - LeetCode](https://leetcode.com/problems/single-number/) - XOR classic.
- [Sum of Two Integers - LeetCode](https://leetcode.com/problems/sum-of-two-integers/) - Carry-based addition.

## Related Topics

- [math_number_theory.md](math_number_theory.md)
- [arrays.md](arrays.md)
- [hash_tables.md](hash_tables.md)
- [trie.md](trie.md)

*Generated by job-prep-cli on 2026-08-05.*
