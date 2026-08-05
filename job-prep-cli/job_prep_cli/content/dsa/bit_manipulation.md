# Bit Manipulation

Bit manipulation questions are quick to ask and quick to spot weaknesses. Companies like Google, Amazon and Flipkart use them to test attention to detail. The XOR tricks below solve the majority of problems.

## Core concepts

- `&` AND, `|` OR, `^` XOR, `~` NOT, `<<` left shift, `>>` right shift.
- `x << k` multiplies by 2^k; `x >> k` divides by 2^k.
- XOR properties: `x ^ x = 0`, `x ^ 0 = x`, XOR is commutative and associative. This is the key to finding unique elements.

```python
# Find the single non-duplicated number in an array where every other
# element appears twice.
def single_number(nums):
    result = 0
    for x in nums:
        result ^= x
    return result
```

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
        x &= x - 1
        count += 1
    return count
```

## Masks and subsets

- A bitmask of n bits represents any subset of n items: iterate `mask` from 0 to (1 << n) - 1.
- Used in DP over subsets (travelling salesman, partitioning) - "bitmask DP".

## Common interview questions

- Single number (one unique, all others twice) - XOR.
- Single number II / III - bit counting or grouping by a set bit.
- Number of 1 bits (Hamming weight).
- Reverse bits.
- Missing number - XOR or sum.
- Power of two.
- Sum of two integers without + and - - carry logic with AND and XOR.
- Find the two non-repeating numbers in an array.

## Tips and edge cases

- In Python, integers are arbitrary precision; right shift of negative numbers is arithmetic (sign-preserving) - be careful in ported Java/C++ code.
- State operator precedence if mixing bitwise and arithmetic (`&` binds looser than `+` in C-like languages) - use parentheses.
- When asked to "sum without +", remember the pattern: `sum = a ^ b; carry = (a & b) << 1; repeat until carry is 0`.
- Bitmask DP problems are advanced; only reach for them if the state space is small (n <= 20).

## Further Reading

- [Bitwise Operation - Wikipedia](https://en.wikipedia.org/wiki/Bitwise_operation) - Operator reference.
- [Bits Manipulation Important Tactics - GeeksforGeeks](https://www.geeksforgeeks.org/bits-manipulation-important-tactics/) - Cheat sheet of tricks.
- [Single Number - LeetCode](https://leetcode.com/problems/single-number/) - XOR classic.
- [Sum of Two Integers - LeetCode](https://leetcode.com/problems/sum-of-two-integers/) - Carry-based addition.
