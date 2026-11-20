#!/usr/bin/env python3
"""Consecutive X-smooth pairs.

IMPORTANT.  The counts produced here are TRUNCATED at n <= LIMIT.  They are
lower bounds for F(X), the full number of positive n with n and n+1 both
X-smooth.  F(X) is finite (Stormer) and tabulated as OEIS A002071; the largest
pair for each X is OEIS A002072.  Truncated counts must never be read as F(X).
"""
import math, sys

LIMIT = int(sys.argv[1]) if len(sys.argv) > 1 else 10 ** 7
# OEIS A002071, F(X) for X = 2,3,5,7,11,13,17,19,...
KNOWN_F = {2: 1, 3: 4, 5: 10, 7: 23, 11: 40, 13: 68, 17: 108, 19: 167}
# OEIS A002072: the largest n with n, n+1 both X-smooth, at X = 19
A002072_19 = 11859210


def largest_prime_factor_sieve(N):
    lpf = list(range(N + 1))
    for p in range(2, N + 1):
        if lpf[p] == p:
            for m in range(p, N + 1, p):
                lpf[m] = p
    return lpf


def check_regression():
    """The pair that any 10^7 truncation misses at X = 19."""
    def fac(n):
        d, x, p = {}, n, 2
        while p * p <= x:
            while x % p == 0:
                d[p] = d.get(p, 0) + 1; x //= p
            p += 1 if p == 2 else 2
        if x > 1:
            d[x] = d.get(x, 0) + 1
        return d
    a, b = A002072_19, A002072_19 + 1
    fa, fb = fac(a), fac(b)
    assert fa == {2: 1, 3: 4, 5: 1, 11: 4}, fa
    assert fb == {7: 1, 13: 1, 19: 4}, fb
    assert max(fa) <= 19 and max(fb) <= 19
    assert a > 10 ** 7
    print("REGRESSION CHECK (A002072): %d = 2*3^4*5*11^4 and %d = 7*13*19^4"
          % (a, b))
    print("  both 19-smooth, and %d > 10^7, so every 10^7-truncated count at" % a)
    print("  X = 19 is short by exactly this pair: 166 observed, F(19) = 167.")


def main():
    check_regression()
    lpf = largest_prime_factor_sieve(LIMIT)
    primes = [p for p in range(2, 40) if lpf[p] == p]
    print("\nTRUNCATED counts of pairs (n, n+1) both X-smooth, n <= %d" % LIMIT)
    print("%-5s %-6s %-14s %-10s %s"
          % ("X", "pi(X)", "truncated", "F(X)", "status"))
    pi = 0
    for X in primes:
        pi += 1
        c = sum(1 for n in range(1, LIMIT) if lpf[n] <= X and lpf[n + 1] <= X)
        F = KNOWN_F.get(X)
        if F is None:
            st = "LOWER BOUND ONLY (F(X) not tabulated here)"
        elif c == F:
            st = "complete at this cutoff"
        else:
            st = "TRUNCATED: short of F(X) by %d" % (F - c)
        print("%-5d %-6d %-14d %-10s %s" % (X, pi, c, F if F else "-", st))
    print("\nNote: F(X) grows faster than any fixed power of X.  For each")
    print("A > 1, positive lower density of simultaneous n^(1/A)-smooth")
    print("neighbours gives F(X) >= c_A X^A for large X (Hildebrand;")
    print("Balog-Ruzsa; see Balog-Wooley p.268, doi:10.1017/S1446788700001750).")
    print("So H(X) <= F(X) is a very weak constraint on a single orbit.")


if __name__ == "__main__":
    main()
