# Math and Number Theory

## Table of Contents

- [Core concepts](#core-concepts)
- [Euclid's GCD (walkthrough)](#euclids-gcd-walkthrough)
- [Why modular arithmetic matters](#why-modular-arithmetic-matters)
- [Sieve of Eratosthenes (walkthrough)](#sieve-of-eratosthenes-walkthrough)
- [Common Interview Questions](#common-interview-questions)
- [Common mistakes beginners make](#common-mistakes-beginners-make)
- [Quick revision summary](#quick-revision-summary)
- [Tips and Edge Cases](#tips-and-edge-cases)
- [Further Reading](#further-reading)


Math problems test fundamentals that every 15-20 LPA candidate is expected to know: primes, GCD, modular arithmetic and fast exponentiation. They also appear as the "easy warm-up" or as the hard twist inside DP problems. Think of numbers as building blocks: primes are the indivisible atoms, GCD is the shared ingredient, and modular arithmetic is the clock — everything wraps around at midnight.

## Core concepts

- **Prime testing**: trial division up to sqrt(n). If n has a factor, it has one <= sqrt(n), so you never need to go further.
- **Sieve of Eratosthenes**: find all primes up to n in O(n log log n); mark multiples from p^2 (smaller multiples were already crossed out by smaller primes).
- **GCD / Euclid**: `gcd(a, b) = gcd(b, a % b)` - O(log min(a, b)). LCM from `a*b // gcd(a, b)`.
- **Modular arithmetic**: `(a + b) % m`, `(a * b) % m` distribute; division needs the modular inverse.
- **Fast exponentiation**: compute `a^b mod m` in O(log b) by repeated squaring.
- **Combinatorics**: permutations `n!`, combinations `nCr = n! / (r! (n-r)!)` computed with modular inverses for large n.

```python
def power_mod(base, exp, mod):
    result = 1
    base %= mod
    while exp > 0:
        if exp & 1:                        # current bit set?
            result = (result * base) % mod
        base = (base * base) % mod         # square the base
        exp >>= 1                          # next bit
    return result

def gcd(a, b):
    return a if b == 0 else gcd(b, a % b)
```

## Euclid's GCD (walkthrough)

gcd(48, 18): 48 % 18 = 12 -> gcd(18, 12); 18 % 12 = 6 -> gcd(12, 6); 12 % 6 = 0 -> answer 6. Each step shrinks the numbers dramatically, which is why it is O(log min(a, b)) — at most about 4.8 times the number of digits.

## Why modular arithmetic matters

Large-number problems (count ways, big powers, factorials) overflow quickly — 21! already exceeds a 64-bit integer. The fix: reduce modulo m at every step, never compute the raw number. For nCr mod m with prime m, use factorials mod m and Fermat's little theorem (`a^(m-2)` is the inverse of a mod m when m is prime). If m is not prime, Pascal's triangle (which is just [dynamic programming](dynamic_programming.md) on a grid) is the safe path.

## Sieve of Eratosthenes (walkthrough)

Find all primes up to 30:

1. List 2..30. Start at p=2.
2. Cross out 4, 6, 8, ... 30 (multiples of 2).
3. Next uncrossed number p=3. Cross out 9, 12, 15, ... (start at p^2 = 9; 6 was already crossed).
4. Next p=5. Start at 25, cross 25, 30.
5. p=7: 7^2 = 49 > 30, stop.

Remaining: 2, 3, 5, 7, 11, 13, 17, 19, 23, 29. Starting from p^2 avoids re-crossing and is the reason for O(n log log n).

## Common Interview Questions

- Count primes up to n - sieve.
- Happy number - cycle detection with a set (the same idea as Floyd's cycle detection in [linked lists](linked_lists.md)).
- Ugly number / super ugly numbers - DP with pointers.
- Excel sheet column title/number - base-26 conversion.
- Factorial trailing zeros - count factors of 5.
- Pow(x, n) - fast exponentiation, watch negative exponents.
- Sum of square numbers - two pointers with sqrt (see [two pointers](sliding_window_two_pointers.md)).
- Prime factors / largest prime factor.

## Common mistakes beginners make

- Testing primality by dividing up to n instead of sqrt(n) -> TLE on big inputs.
- Computing factorials before reducing mod m -> overflow or wrong answer.
- Forgetting that `a % m` with negatives behaves differently in Python (always non-negative) vs Java.
- Using recursion for gcd on huge inputs in languages without tail-call optimization (fine in Python, but an explicit loop avoids any doubt).
- Sieve off-by-one: allocating size n+1 so index n is valid.

## Quick revision summary

- Prime test: trial division to sqrt(n); sieve for many queries.
- GCD via Euclid O(log); LCM = a*b/gcd.
- Always reduce mod m early; nCr mod prime via factorials + Fermat inverse.
- Fast exponentiation: square and halve the exponent, O(log b).
- Trailing zeros of n! = count of factor 5.

## Tips and Edge Cases

- Modular arithmetic is essential for large-number problems - always reduce early, never compute the raw factorial for n > 20.
- For counting problems (nCr mod m), use factorial arrays and Fermat's little theorem inverse when m is prime.
- Integer overflow matters in Java/C++: prefer `x % n` operations and 64-bit types.
- Negative numbers with modulo: Python's `%` returns non-negative, Java's can be negative - a classic trap.
- Math skills also show up in the [quantitative aptitude](../aptitude_reasoning/quantitative.md) section of placement tests — percentages, ratios and P&C share the same combinatorics.

## Further Reading

- [Mathematical Algorithms - GeeksforGeeks](https://www.geeksforgeeks.org/mathematical-algorithms/) - Topic index.
- [Modular Arithmetic - Wikipedia](https://en.wikipedia.org/wiki/Modular_arithmetic) - Rules and inverses.
- [Sieve of Eratosthenes - Wikipedia](https://en.wikipedia.org/wiki/Sieve_of_Eratosthenes) - Prime generation.
- [Pow(x, n) - LeetCode](https://leetcode.com/problems/powx-n/) - Fast exponentiation practice.

## Related Topics

- [bit_manipulation.md](bit_manipulation.md)
- [binary_search.md](binary_search.md)
- [dynamic_programming.md](dynamic_programming.md)
- [quantitative.md](../aptitude_reasoning/quantitative.md)

*Generated by job-prep-cli on 2026-08-05.*
