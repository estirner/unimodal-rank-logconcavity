#!/usr/bin/env python3
"""Rank of strongly unimodal sequences: u(m, n) = number of strongly unimodal sequences of size n and rank m
(Bringmann, Jennings-Shaffer, Mahlburg, Rhoades, arXiv:1806.03217). Standard library only, exact integers.

1. u(m, n) for n <= N from U(z; q) = sum_{k >= 0} (-zq; q)_k (-q/z; q)_k q^(k+1)   (BJMR, display before Remark, Sec. 1).
2. Independent check, for m >= 0: BJMR Theorem 1.1,
   U_m(q) = q^(m(m+1)/2) / (q)_inf * sum_{k >= 1} (-1)^k q^(k(k+1)/2 + mk) (q^(k(k+m)) - 1) / (1 - q^(k+m)).
3. Conjecture 1.4 of BJMR, as printed: for n >= max(7, |m|(|m|+1)/2 + 1), u(m, n)^2 > u(m-1, n) u(m+1, n).
   Every (n, m) in that range where it fails is listed by type (u(m, n) = 0 or not), and the same inequality is tested
   on the support, n >= max(7, (|m|+1)(|m|+2)/2), where u(m, n) > 0.
"""
import os
N = int(os.environ.get("N", "1200"))
K = 1
while (K + 1) * (K + 2) // 2 <= N:
    K += 1
K += 2                       # |rank| <= K - 2 for size <= N; indices m + K in [0, 2K]
W = 2 * K + 1

def via_two_variable():
    P = [[0] * (N + 1) for _ in range(W)]
    P[K][0] = 1
    U = [[0] * (N + 1) for _ in range(W)]
    for k in range(0, N):
        if k >= 1:
            Q = [row[:] for row in P]
            for mi in range(W):
                row = P[mi]
                for d in range(N + 1 - k):
                    v = row[d]
                    if v:
                        if mi + 1 < W: Q[mi + 1][d + k] += v
                        if mi >= 1: Q[mi - 1][d + k] += v
                        if d + 2 * k <= N: Q[mi][d + 2 * k] += v
            P = Q
        for mi in range(W):
            row = P[mi]; urow = U[mi]
            for d in range(N - k):
                if row[d]: urow[d + k + 1] += row[d]
    return U

def series_mul(a, b):
    c = [0] * (N + 1)
    for i, x in enumerate(a):
        if x:
            for j in range(N + 1 - i):
                if b[j]: c[i + j] += x * b[j]
    return c

def partitions():
    p = [0] * (N + 1); p[0] = 1
    for part in range(1, N + 1):
        for s in range(part, N + 1): p[s] += p[s - part]
    return p

def via_theorem_1_1(m, p):
    # S(q) = sum_k (-1)^k q^(k(k+1)/2 + mk) (q^(k(k+m)) - 1) / (1 - q^(k+m)); (q^(k(k+m)) - 1)/(1 - q^(k+m)) = -(1 + q^(k+m) + ... + q^((k-1)(k+m)))
    S = [0] * (N + 1)
    base = m * (m + 1) // 2
    k = 1
    while base + k * (k + 1) // 2 + m * k <= N:
        e0 = base + k * (k + 1) // 2 + m * k
        for t in range(k):
            e = e0 + t * (k + m)
            if e <= N: S[e] += -((-1) ** k)
        k += 1
    return series_mul(S, p)

def main():
    U = via_two_variable()
    u = lambda m, n: U[m + K][n] if -K <= m <= K else 0
    p = partitions()
    agree = 0
    for m in range(0, K - 1):
        T = via_theorem_1_1(m, p)
        assert T == [u(m, n) for n in range(N + 1)], m
        assert [u(-m, n) for n in range(N + 1)] == T, m
        agree += 1
    print("# Log-concavity of the rank of strongly unimodal sequences\n")
    print(f"Exact computation of u(m, n) for 0 <= n <= {N}.\n")
    print(f"- Two independent computations (the two-variable generating function, and BJMR Theorem 1.1 for each m >= 0) agree for all {agree} values m = 0..{agree - 1}, and u(-m, n) = u(m, n).")
    tot = [sum(u(m, n) for m in range(-K, K + 1)) for n in range(N + 1)]
    print(f"- u(n) = sum_m u(m, n) for n = 0..20: {tot[:21]}")
    print("- u(m, n) for m = 0..4, n = 1..20 (compare BJMR Table 1):")
    for m in range(5):
        print(f"  - m = {m}: {[u(m, n) for n in range(1, 21)]}")
    stated_fail_zero, stated_fail_pos, support_fail, support_checked = [], [], [], 0
    for n in range(1, N + 1):
        for m in range(-(K - 1), K):
            a, b, c = u(m, n), u(m - 1, n), u(m + 1, n)
            if n >= max(7, abs(m) * (abs(m) + 1) // 2 + 1) and not a * a > b * c:
                (stated_fail_zero if a == 0 else stated_fail_pos).append((n, m))
            if n >= max(7, (abs(m) + 1) * (abs(m) + 2) // 2):
                support_checked += 1
                assert a > 0
                if not a * a > b * c: support_fail.append((n, m))
    predicted = sorted((n, s * m) for m in range(3, K) for s in (1, -1)
                       for n in range(max(7, m * (m + 1) // 2 + 1), min(N, (m + 1) * (m + 2) // 2 - 1) + 1))
    print("\n## Conjecture 1.4 as printed: n >= max(7, |m|(|m|+1)/2 + 1)\n")
    print(f"- Pairs (n, m) in that range, n <= {N}, where u(m, n)^2 > u(m-1, n) u(m+1, n) fails: {len(stated_fail_zero) + len(stated_fail_pos)}.")
    print(f"- Of these, with u(m, n) = 0: {len(stated_fail_zero)}; with u(m, n) > 0: {len(stated_fail_pos)}.")
    print(f"- They are exactly the pairs with |m| >= 3 and max(7, |m|(|m|+1)/2 + 1) <= n <= (|m|+1)(|m|+2)/2 - 1: {sorted(stated_fail_zero + stated_fail_pos) == predicted}.")
    print(f"- The first ones: {sorted(stated_fail_zero, key=lambda t: (t[0], -t[1]))[:8]}")
    print(f"- Example: u(2, 7) = {u(2, 7)}, u(3, 7) = {u(3, 7)}, u(4, 7) = {u(4, 7)}; u(3, 10) = {u(3, 10)} is the first nonzero u(3, n).")
    print("\n## The same inequality on the support: n >= max(7, (|m|+1)(|m|+2)/2)\n")
    print(f"- Pairs checked (all with u(m, n) > 0), 7 <= n <= {N}: {support_checked}.")
    print(f"- Failures: {len(support_fail)} {support_fail[:5]}")

main()
