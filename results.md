# Log-concavity of the rank of strongly unimodal sequences

Exact computation of u(m, n) for 0 <= n <= 1200.

- Two independent computations (the two-variable generating function, and BJMR Theorem 1.1 for each m >= 0) agree for all 49 values m = 0..48, and u(-m, n) = u(m, n).
- u(n) = sum_m u(m, n) for n = 0..20: [0, 1, 1, 3, 4, 6, 10, 15, 21, 30, 43, 59, 82, 111, 148, 199, 263, 344, 451, 584, 751]
- u(m, n) for m = 0..4, n = 1..20 (compare BJMR Table 1):
  - m = 0: [1, 1, 1, 2, 2, 4, 5, 7, 10, 13, 17, 24, 31, 40, 53, 69, 88, 113, 144, 183]
  - m = 1: [0, 0, 1, 1, 2, 2, 4, 5, 7, 10, 14, 18, 25, 33, 43, 56, 73, 94, 121, 153]
  - m = 2: [0, 0, 0, 0, 0, 1, 1, 2, 3, 4, 6, 9, 12, 16, 23, 30, 40, 53, 69, 90]
  - m = 3: [0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 2, 3, 5, 6, 10, 13, 19, 25, 34]
  - m = 4: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 2, 3, 5, 7]

## Conjecture 1.4 as printed: n >= max(7, |m|(|m|+1)/2 + 1)

- Pairs (n, m) in that range, n <= 1200, where u(m, n)^2 > u(m-1, n) u(m+1, n) fails: 2298.
- Of these, with u(m, n) = 0: 2298; with u(m, n) > 0: 0.
- They are exactly the pairs with |m| >= 3 and max(7, |m|(|m|+1)/2 + 1) <= n <= (|m|+1)(|m|+2)/2 - 1: True.
- The first ones: [(7, 3), (7, -3), (8, 3), (8, -3), (9, 3), (9, -3), (11, 4), (11, -4)]
- Example: u(2, 7) = 1, u(3, 7) = 0, u(4, 7) = 0; u(3, 10) = 1 is the first nonzero u(3, n).

## The same inequality on the support: n >= max(7, (|m|+1)(|m|+2)/2)

- Pairs checked (all with u(m, n) > 0), 7 <= n <= 1200: 74880.
- Failures: 0 []
