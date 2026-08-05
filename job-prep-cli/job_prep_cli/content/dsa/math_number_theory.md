# Math and Number Theory

Math problems test fundamentals that every 15-20 LPA candidate is expected to know: primes, GCD, modular arithmetic and fast exponentiation. They also appear as the "easy warm-up" or as the hard twist inside DP problems.

## Core concepts

- **Prime testing**: trial division up to sqrt(n). For many queries, sieve once.
- **Sieve of Eratosthenes**: find all primes up to n in O(n log log n); mark multiples from p^2.
- **GCD / Euclid**: `gcd(a, b) = gcd(b, a % b)` - O(log min(a, b)). LCM from `a*b // gcd(a, b)`.
- **Modular arithmetic**: `(a + b) % m`, `(a * b) % m` distribute; division needs the modular inverse.
- **Fast exponentiation**: compute `a^b mod m` in O(log b) by repeated squaring.
- **Combinatorics**: permutations `n!`, combinations `nCr = n! / (r! (n-r)!)` computed with modular inverses for large n.

```python
def power_mod(base, exp, mod):
    result = 1
    base %= mod
    while exp > 0:
        if exp & 1:
            result = (result * base) % mod
        base = (base * base) % mod
        exp >>= 1
    return result

def gcd(a, b):
    return a if b == 0 else gcd(b, a % b)
```

## Common interview questions

- Count primes up to n - sieve.
- Happy number - cycle detection with a set.
- Ugly number / super ugly numbers - DP with pointers.
- Excel sheet column title/number - base-26 conversion.
- Factorial trailing zeros - count factors of 5.
- Pow(x, n) - fast exponentiation, watch negative exponents.
- Sum of square numbers - two pointers with sqrt.
- Prime factors / largest prime factor.

## Tips and edge cases

- Modular arithmetic is essential for large-number problems - always reduce early, never compute the raw factorial for n > 20.
- For counting problems (nCr mod m), use factorial arrays and Fermat's little theorem inverse when m is prime.
- Integer overflow matters in Java/C++: prefer `x % n` operations and 64-bit types.
- Negative numbers with modulo: Python's `%` returns non-negative, Java's can be negative - a classic trap.

## Further Reading

- [Mathematical Algorithms - GeeksforGeeks](https://www.geeksforgeeks.org/mathematical-algorithms/) - Topic index.
- [Modular Arithmetic - Wikipedia](https://en.wikipedia.org/wiki/Modular_arithmetic) - Rules and inverses.
- [Sieve of Eratosthenes - Wikipedia](https://en.wikipedia.org/wiki/Sieve_of_Eratosthenes) - Prime generation.
- [Pow(x, n) - LeetCode](https://leetcode.com/problems/powx-n/) - Fast exponentiation practice.
