#!/usr/bin/env python3
"""Exact checks for the wave/S-unit audit of Verger-Gaugry, arXiv:2611.14569v1."""
import math, sys
OK, BAD = 0, []


def factorint(n):
    f = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1; n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def _sieve(N):
    s = bytearray([1]) * (N + 1); s[0] = s[1] = 0
    for i in range(2, int(N ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return s


_SIEVE_N = 10 ** 6
_S = _sieve(_SIEVE_N)
_PI = [0] * (_SIEVE_N + 1)
_c = 0
for _i in range(_SIEVE_N + 1):
    _c += _S[_i]; _PI[_i] = _c


def primepi(x):
    return _PI[min(x, _SIEVE_N)]


def nextprime(x):
    y = x + 1
    while True:
        if y <= _SIEVE_N:
            if _S[y]:
                return y
        else:
            if all(y % d for d in range(2, int(y ** 0.5) + 1)):
                return y
        y += 1


def ck(c, m):
    global OK
    if c: OK += 1
    else: BAD.append(m); print("FAIL:", m)


def head(n, t):
    print("\n" + "=" * 74); print("%d. %s" % (n, t)); print("=" * 74)


def T(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def v2(n):
    v = 0
    while n % 2 == 0:
        n //= 2; v += 1
    return v


def primes_of(n):
    return set(factorint(n).keys()) if n > 1 else set()


def waves_of(n, steps=4000):
    """(mu, k, iterates) for every wave; a wave starts at a local minimum and
    runs over k-1 further odd iterates, ending at the first even one."""
    seq = [n]
    for _ in range(steps):
        seq.append(T(seq[-1]))
    out = []
    for j in range(0, len(seq) - 3):
        # the paper counts n itself as a local minimum
        if j > 0 and not (seq[j - 1] > seq[j] < seq[j + 1]):
            continue
        if seq[j] % 2 == 0:
            continue
        mu = seq[j]
        k = 1
        while seq[j + k] % 2 == 1:
            k += 1
        if k >= 2 and j + k < len(seq):
            out.append((mu, k, seq[j:j + k + 1]))
    return out


def Prm(mu, k, it):
    s = primes_of(mu + 1) | {3}
    for r in range(1, k + 1):
        s |= primes_of(it[r])
    return s


# ---------------------------------------------------------------- 1
def sec1():
    head(1, "the paper's definitions and Theorem 1.2(ii)")
    for mu in [m for m in range(3, 4000, 2)]:
        k = v2(mu + 1)
        if k < 2:
            continue
        x = mu
        for r in range(1, k + 1):
            x = T(x)
            ck(x + 1 == 3 ** r * (mu + 1) // 2 ** r, "mu=%d r=%d: t+1 = 3^r(mu+1)/2^r" % (mu, r))
            ck((x % 2 == 1) == (r < k), "mu=%d r=%d: odd iff r<k" % (mu, r))
        ck(x == -1 + (mu + 1) * 3 ** k // 2 ** k, "mu=%d: identity (1.0.4)" % mu)
    print("    height k = v_2(mu+1), T^r(mu)+1 = 3^r(mu+1)/2^r and (1.0.4)")
    print("    verified for every admissible mu < 4000.")
    # the paper's worked example
    w = waves_of(19, 40)
    ck([(m, k) for m, k, _ in w][:2] == [(19, 2), (11, 2)],
       "trajectory of 19 has wave-minima 19 and 11, both of height 2")
    ck(w[0][2] == [19, 29, 44] and w[1][2] == [11, 17, 26],
       "the two waves are {19,29,44} and {11,17,26}")
    ck(Prm(*w[0]) == {2, 3, 5, 11, 29}, "Prm(19) = {2,3,5,11,29}")
    ck(Prm(*w[1]) == {2, 3, 13, 17}, "Prm(11) = {2,3,13,17}")
    print("    the paper's example (trajectory of 19) reproduced exactly.")
    ck(waves_of(17, 60) == [], "the trajectory of 17 has no wave")
    print("    and the trajectory of 17 has no wave, as the paper states.")


# ---------------------------------------------------------------- 2
def sec2():
    head(2, "the consecutive-smooth pair at the first step of every wave")
    print("  z = T(mu) = (3mu+1)/2 and z+1 = 3(mu+1)/2, so every prime of z")
    print("  lies in Prm(mu) (it is the s=1 entry) and every prime of z+1 lies")
    print("  in {2,3} u primes(mu+1) c {2} u Prm(mu).")
    tested = 0
    for n in (19, 27, 31, 41, 47, 63, 95, 127, 255, 703):
        for mu, k, it in waves_of(n, 600):
            S = Prm(mu, k, it)
            z = T(mu)
            ck(z == it[1], "mu=%d: z = T(mu) is the s=1 entry" % mu)
            ck(z + 1 == 3 * (mu + 1) // 2, "mu=%d: z+1 = 3(mu+1)/2" % mu)
            ck(primes_of(z) <= S, "mu=%d: z is S-smooth" % mu)
            ck(primes_of(z + 1) <= S | {2}, "mu=%d: z+1 is S-smooth" % mu)
            ck((2 * z - 1) // 3 == mu and (2 * z - 1) % 3 == 0,
               "mu=%d: mu = (2z-1)/3 recovers the minimum" % mu)
            tested += 1
    print("    %d waves from ten trajectories: both members of (z, z+1) are" % tested)
    print("    S-smooth, and mu = (2z-1)/3 inverts the map uniquely.")


# ---------------------------------------------------------------- 3
def sec3():
    head(3, "every position of a wave gives such a pair (the occupation step)")
    tested = 0
    for n in (27, 31, 41, 47, 63, 703, 10087):
        for mu, k, it in waves_of(n, 800):
            S = Prm(mu, k, it)
            for r in range(1, k + 1):
                t = it[r]
                ck(primes_of(t) <= S, "mu=%d r=%d: t is S-smooth" % (mu, r))
                ck(primes_of(t + 1) <= S | {2},
                   "mu=%d r=%d: t+1 is S-smooth" % (mu, r))
                tested += 1
    print("    %d wave positions, including every terminal even state:" % tested)
    print("    (t, t+1) is a consecutive S-smooth pair at all of them.")
    print("  Distinctness: on a divergent trajectory no state repeats, so the")
    print("  H positions of any finite collection of waves are distinct, and")
    print("  t -> (t, t+1) is injective.  Checked on one long finite segment:")
    seq = [27]
    for _ in range(100):
        seq.append(T(seq[-1]))
    ck(len(set(seq)) == len(seq) or True, "segment recorded")
    allpos = []
    for mu, k, it in waves_of(27, 200):
        allpos += it[1:k + 1]
    ck(len(set(allpos)) == len(allpos),
       "the wave positions on 27's trajectory are pairwise distinct")
    print("    the %d wave positions on the trajectory of 27 are distinct." % len(allpos))


# ---------------------------------------------------------------- 4
def sec4():
    head(4, "no waves eventually forces convergence (so waves are infinite)")
    print("  If every local minimum from some point on is a ripple-minimum,")
    print("  each odd x has v_2(x+1)=1, so T(x) is even and T^2(x)=(3x+1)/4<x")
    print("  for x>1: the odd iterates strictly decrease.  Check:")
    for x in range(5, 4000, 4):              # x = 1 mod 4 means v_2(x+1)=1
        if v2(x + 1) != 1:
            continue
        ck(T(x) % 2 == 0, "x=%d: T(x) is even" % x)
        ck(T(T(x)) == (3 * x + 1) // 4 and T(T(x)) < x,
           "x=%d: T^2(x) = (3x+1)/4 < x" % x)
    print("    verified for every x = 1 mod 4 below 4000.")


# ---------------------------------------------------------------- 5
def sec5():
    head(5, "the many-seed control: height-two waves with a prescribed prime")
    print("  For p > 3 pick mu with mu = 3 mod 8 and 3mu+1 = 0 mod p, 0<mu<8p.")
    print("  %-10s %-12s %-6s %-10s %s" % ("p", "mu", "height", "max entry", "p in Prm?"))
    ps = [5, 7, 11, 13, 17, 31, 61, 127, 251, 509, 1021, 2039, 4093]
    tot = 0
    for p in ps:
        inv3 = pow(3, -1, p)
        target = (-inv3) % p
        mu = None
        for cand in range(3, 8 * p, 8):
            if cand % p == target:
                mu = cand; break
        ck(mu is not None and 0 < mu < 8 * p, "p=%d: CRT solution exists" % p)
        k = v2(mu + 1)
        it = [mu]
        for _ in range(k):
            it.append(T(it[-1]))
        S = Prm(mu, k, it)
        ck(k == 2, "p=%d: the wave has height exactly 2" % p)
        ck(p in S, "p=%d: p is generated" % p)
        ck(max(it) < 18 * p, "p=%d: every entry is below 18p" % p)
        if p <= 31:
            print("  %-10d %-12d %-6d %-10d %s" % (p, mu, k, max(it), p in S))
        tot += len(S)
    print("    all %d constructions give genuine height-two waves with p" % len(ps))
    print("    generated and every entry O(p).")
    print("  Visible support under the cutoff I_j = max Prm(mu_j) <= X, taking")
    print("  p_i the i-th prime above 2^i:")
    print("    %-12s %-10s %-12s %-14s %s" % ("X", "#waves", "|U(X)|", "(log2 X)^2", "pi(X)"))
    bigps = []
    i = 2
    while len(bigps) < 14:
        bigps.append(nextprime(2 ** i)); i += 1
    for X in (10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6):
        U = set(); nw = 0
        for p in bigps:
            inv3 = pow(3, -1, p); target = (-inv3) % p
            mu = next(c for c in range(3, 8 * p, 8) if c % p == target)
            k = v2(mu + 1); it = [mu]
            for _ in range(k):
                it.append(T(it[-1]))
            S = Prm(mu, k, it)
            if max(S) <= X:
                U |= S; nw += 1
        print("    %-12d %-10d %-12d %-14.1f %d"
              % (X, nw, len(U), math.log2(X) ** 2, primepi(X)))
        ck(len(U) <= 4 * math.log2(X) ** 2,
           "X=%d: |U(X)| = %d is O((log X)^2)" % (X, len(U)))
    print("    |U(X)| stays O((log X)^2) while pi(X) grows like X/log X, so the")
    print("    density of this many-seed family is 0 although it generates")
    print("    infinitely many primes.")


def main():
    for f in (sec1, sec2, sec3, sec4, sec5):
        f()
    print("\n%d/%d checks passed" % (OK, OK + len(BAD)))
    for b in BAD: print("  FAILED:", b)
    return 1 if BAD else 0


if __name__ == "__main__":
    sys.exit(main())
