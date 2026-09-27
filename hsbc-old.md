---
share_link: https://share.note.sx/ohvcabts#fu0+vuXiQktmDprP7Og+Y3wdKGKaZd1EOa2ZCp4KOPA
share_updated: 2026-09-16T10:46:16+05:30
---
# HSBC Coding Problems

---

## Problem 1: Find Divisors Within a Range

Find all divisors of $N$ that lie within the range $[L, R]$.

```python
def find_divisors_in_range(N, L, R):
    divisors = []
    i = 1
    while i * i <= N:
        if N % i == 0:
            if L <= i <= R:
                divisors.append(i)
            paired_divisor = N // i
            if i != paired_divisor:
                if L <= paired_divisor <= R:
                    divisors.append(paired_divisor)
        i += 1
    return sorted(divisors)
```

### Explanation

- **`while i * i <= N:`** — The core optimization. Instead of counting all the way up to $N$, we stop at $\sqrt{N}$. For example, if $N = 100$, the loop stops at `10` ($10 \times 10 = 100$).
- **`if N % i == 0:`** — Checks if `i` divides $N$ perfectly without any remainder.
- **`if L <= i <= R:`** — If `i` is a valid divisor, this line checks if it actually falls within the requested boundaries ($L$ and $R$). If yes, it saves it.
- **`paired_divisor = N // i`** — Because divisors always come in pairs (e.g., for $100$, if `2` is a divisor, then `100 // 2 = 50` must also be a divisor), we calculate the matching larger partner instantly.
- **`if i != paired_divisor:`** — Prevents adding the same number twice if $N$ is a perfect square (like $10 \times 10 = 100$).
- **`return sorted(divisors)`** — Because we gather divisors in pairs (collecting `1` and `100`, then `2` and `50`, ...), they enter the list out of order. Sorting at the very end ensures a clean, sequential output.

---

## Problem 2: Factorial of a Large Number (Manual Array Method)

Compute $N!$ even when the result is far too large to fit in a regular integer, by simulating multiplication on paper with an array of digits.

```python
def large_factorial_manual(N):
    result = [1]
    for x in range(2, N + 1):
        carry = 0
        for i in range(len(result)):
            prod = result[i] * x + carry
            result[i] = prod % 10
            carry = prod // 10
        while carry:
            result.append(carry % 10)
            carry //= 10
    return "".join(map(str, reversed(result)))
```

### Explanation

- **`result = [1]`** — We cannot store a 158-digit number in a regular integer variable. Instead, we use a list where **each slot holds exactly one single digit**. We start with `[1]` because $1! = 1$.
- **`for x in range(2, N + 1):`** — This loop goes through every number we need to multiply, starting from $2$ up to $N$.
- **`carry = 0`** — Just like doing multiplication on paper, when a result is larger than 9, you have to pass the "tens" place over to the next column.
- **`for i in range(len(result)):`** — We loop through our array of digits from right to left to multiply our current number `x` by each individual digit.
- **`prod = result[i] * x + carry`** — Multiplies the single digit by `x` and adds any carry-over from the previous digit's multiplication.
- **`result[i] = prod % 10`** — Saves only the last digit of the product back into the current array slot. (If `prod` is $24$, it saves `4`.)
- **`carry = prod // 10`** — Extracts the remaining digits to carry over to the next position. (If `prod` is $24$, the carry becomes `2`.)
- **`while carry:`** — If we finish multiplying all current digits but still have a leftover carry, this loop appends those remaining digits one by one to the end of the array.
- **`return "".join(map(str, reversed(result)))`** — Because our array builds the number backwards (units digit first), we reverse it, convert the digits to text strings, and glue them together into a final output string.

---

## Problem 3: Unit Digit of $x^y$

Find the last digit of $x^y$. Instead of computing the massive number $x^y$, we observe that the last digit repeats in **cycles of 4**. We only need the last digit of $x$ and the remainder when $y$ is divided by 4.

```python
def unit_digit(x, y):
    if y == 0:
        return 1
    base = x % 10
    exp = y % 4
    if exp == 0:
        exp = 4
    return (base ** exp) % 10
```

### Explanation

- **`base = x % 10`** — Only the last digit of $x$ matters for the unit digit of the result.
- **`exp = y % 4`** — The last digits of powers repeat with a cycle length of 4 (e.g., `2, 4, 8, 6` for powers of 2), so the effective exponent is $y \bmod 4$.
- **`if exp == 0: exp = 4`** — When $y$ is a multiple of 4, the exponent within the cycle is exactly 4 (the last position of the cycle), not 0.
- **`(base ** exp) % 10`** — Raises the last digit to the reduced exponent and takes the last digit of that result.

---

## Problem 4: Total Sum of a Deck of Cards

Find the total point value of all 52 cards in a standard deck. A deck has **4 suits**, and each suit contains **13 ranks** (Ace through King). The total is the sum of all 13 values in one suit, multiplied by 4.

### Variation A — Standard Rank Rules (Ace = 1, Jack = 11, Queen = 12, King = 13)

```python
def total_deck_sum_sequential():
    suit_sum = sum(range(1, 14))
    return suit_sum * 4
```

### Variation B — Blackjack Rules (Ace = 1, Jack/Queen/King = 10)

```python
def total_deck_sum_blackjack():
    suit_sum = sum(range(1, 10)) + (10 * 4)
    return suit_sum * 4
```

### Explanation

- **Standard:** One suit sums to $1 + 2 + \dots + 13 = 91$, so the deck total is $91 \times 4 = 364$.
- **Blackjack:** Number cards sum to $1 + 2 + \dots + 9 = 45$, and the four face cards (J, Q, K) each count as 10, so one suit sums to $45 + 40 = 85$. The deck total is $85 \times 4 = 340$.

---

## Problem 5: First Index of One Number Inside Another

Find the first index where the digits of `num1` appear inside `num2`. The trick is to **convert both numbers into strings** first, then use built-in string searching to find the starting position.

```python
def find_first_index(num1, num2):
    # Convert both numbers to strings
    str1 = str(num1)
    str2 = str(num2)

    # Find str1 inside str2
    return str2.find(str1)

# Example usage:
print(find_first_index(45, 123456))  # Output: 3
print(find_first_index(99, 123456))  # Output: -1
```

### Explanation

- **`str(num1)` / `str(num2)`** — Numbers must be converted to strings before we can use string-searching methods on their digits.
- **`str2.find(str1)`** — Returns the **0-based index** of the first occurrence of `str1` inside `str2`, or `-1` if the sequence is not found.

---

## Problem 6: Difference Between Clockwise and Anti-Clockwise Sum

Treat the array as a **circular arrangement**. Starting from index 0:
- **Clockwise sum** — each element weighted by its distance traveling clockwise, i.e., $\sum arr[i] \times i$.
- **Anti-clockwise sum** — each element weighted by its distance traveling anti-clockwise, i.e., $\sum arr[i] \times (n - i) \bmod n$.

Return the absolute difference between the two sums.

```python
def clockwise_anticlockwise_diff(arr):
    n = len(arr)
    clockwise = sum(arr[i] * i for i in range(n))
    anticlockwise = sum(arr[i] * ((n - i) % n) for i in range(n))
    return abs(clockwise - anticlockwise)
```

### Explanation

- **`arr[i] * i`** — Traveling clockwise from index 0, element `arr[i]` sits `i` steps away, so it is weighted by `i`.
- **`(n - i) % n`** — Traveling anti-clockwise from index 0, element `arr[i]` sits `n - i` steps away (wrapping around the circle). The `% n` handles `i = 0` (distance 0, not `n`).
- **`abs(...)`** — The question asks for the *difference*, so the result is kept non-negative.
- Time complexity: $O(n)$, single pass for each direction.

> **Note:** Exact wording of this question varies between drives. If your version defines the sums differently (e.g., sums over a given range of indices in both directions), the same idea applies — just change the weights.

---

## Problem 7: Count Ways to Reach N from 1 (Divisor Jumps — Memoization)

Start at 1 and reach N. From a number `I`, you may jump to any `J` such that **`I` is a divisor of `J`** ($I \mid J$), `J > I`, and `J <= N`. Count the **distinct paths** from 1 to N.

> Why counting and not minimum steps? Minimum steps is trivially **1** (1 divides every number, so you can jump 1 → N directly). The meaningful ask is the number of different paths.

```python
from functools import lru_cache

def count_paths(N):
    @lru_cache(maxsize=None)
    def ways(current):
        if current == N:
            return 1
        total = 0
        step = 2 * current       # smallest proper multiple of current
        while step <= N:
            total += ways(step)  # jump current -> step, then continue from step
            step += current      # next multiple of current
        return total
    return ways(1)

# Example: count_paths(4) == 2  ->  paths: 1→2→4 and 1→4
```

### Explanation

- **`ways(current)`** — Returns the number of paths from `current` to `N`.
- **`if current == N: return 1`** — Base case: reaching `N` completes exactly one valid path.
- **`step = 2 * current; while step <= N: step += current`** — Enumerates every proper multiple of `current` (`2·current`, `3·current`, ...) that stays within `N`. Each is a valid next jump.
- **`total += ways(step)`** — For every jump target, add all the paths that continue from there. Since every jump strictly increases the number, there are no cycles.
- **`@lru_cache`** — Memoization. Different `current` values overlap heavily (e.g., both 1→2→6 and 1→3→6 recompute `ways(6)`), so caching each state makes the recursion run in roughly $O(N \log N)$ time (harmonic-sum over multiples) instead of exponential.
