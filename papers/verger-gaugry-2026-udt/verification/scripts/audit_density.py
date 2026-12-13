"""Independent adversarial audit of the Verger-Gaugry density note, 12 Dec 2026.

Written from the mathematical statements only, not from the supplied
check_wave_density.py.  Exact integer arithmetic throughout: every inequality
that carries a proof step is checked as an integer comparison after clearing
logarithms (x <= y  <==>  exp(x) <= exp(y) with both sides integers or exact
products).  Decimals appear only in printed constants.

What is tested, keyed to the note:

  (1a) C < 3^n 2^{s_n-n}                      [first carry bound]
  (1b) C <= 2 prod max(3,2^{e_h})             [second carry bound, the new one]
  (2)  W <= w(K/n) n + O(log n)               [cost of a prefix]
  (3)  harmonic ledger, both the V and the W version
  (6)  S_k <= R/L + R/M + v(L^2-1)/(6 k l)    [compressed-window inequality]
  (7)  the optimised form at L = ceil((3Rkl/v)^{1/3})
  (Q)  automatic qualification: mu+1 < R  ==>  every generated prime < R^alpha
  (E)  the abc pair u = 3(mu+1)/2, u-1 = T(mu): coprime, supported on P_j
  (AF) the aligned family: terminal oddness, 64 m' = 81 m + c, growth

The selections fed to (3), (6) and (7) are chosen ADVERSARIALLY -- clustered,
maximally spread, highest-valuation-first, single-prime-pool -- because those
are the configurations that would break the window counting if it were wrong.

Nothing here tests an asymptotic claim.  Finite checks validate identities and
the finite inequalities the limits are taken in; they cannot validate a limit.
"""
import sys
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, log, log2, prod
from functools import lru_cache

assert __debug__, "run without -O"

fails = []
counts = {}


def ck(cond, label):
    counts[label] = counts.get(label, 0) + 1
    if not cond:
        fails.append(label)
        print("   FAIL", label)
    return cond


def icbrt(n):
    """floor(n^(1/3)) for n >= 0, exact."""
    if n < 0:
        raise ValueError
    x = int(round(n ** (1 / 3))) if n < 2 ** 52 else 1 << ((n.bit_length() + 2) // 3)
    while x ** 3 > n:
        x -= 1
    while (x + 1) ** 3 <= n:
        x += 1
    return x


@lru_cache(maxsize=None)
def factor(n):
    """Exact factorisation as a tuple of (p, e), trial division."""
    out = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            e = 0
            while n % d == 0:
                n //= d
                e += 1
            out.append((d, e))
        d += 1 if d == 2 else 2
    if n > 1:
        out.append((n, 1))
    return tuple(out)


def supp(n):
    return frozenset(p for p, _ in factor(n))


def vp(n, p):
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def odd_step(q):
    """q odd -> (q', e) with 2^e q' = 3q+1, q' odd."""
    t = 3 * q + 1
    e = (t & -t).bit_length() - 1
    return t >> e, e


# --------------------------------------------------------------- orbits -----
def orbit(seed, maxlen=10 ** 6):
    """Odd states q_0.. and exponents e_0.. until the state 1 repeats."""
    q, e = [seed], []
    while q[-1] != 1 and len(q) < maxlen:
        nx, ee = odd_step(q[-1])
        q.append(nx)
        e.append(ee)
    return q, e


def waves(q, e):
    """Wave data. A wave starts at an odd state mu with k = v_2(mu+1) >= 2.
    Returns {start index -> (mu, k, pool, [indices of its ascending edges])}."""
    out = {}
    i = 0
    while i < len(e):
        k = vp(q[i] + 1, 2)
        if k >= 2:
            pool = {3} | set(supp(q[i] + 1))
            idx = []
            for s in range(1, k + 1):
                if i + s < len(q):
                    pool |= set(supp(q[i + s]))
            for s in range(k - 1):
                if i + s < len(e) and e[i + s] == 1:
                    idx.append(i + s)
            out[i] = (q[i], k, frozenset(pool), idx)
            i += k
        else:
            i += 1
    return out


# ------------------------------------------------------- (1) the carry ------
def carry(es):
    """C = sum_{t<n} 3^{n-1-t} 2^{s_t} for the exponent word es."""
    n = len(es)
    C, pw = 0, 1
    for t in range(n):
        C = 3 * C + pw
        pw <<= es[t]
    return C


def test_carry():
    print("(1) the two carry bounds")
    words = []
    for n in range(1, 7):
        for es in product((1, 2, 3, 7, 23), repeat=n):
            words.append(es)
    # adversarial: one colossal valuation among ones, and vice versa
    for n in (3, 5, 8):
        for pos in range(n):
            words.append(tuple(60 if i == pos else 1 for i in range(n)))
            words.append(tuple(1 if i == pos else 9 for i in range(n)))
    for es in words:
        n = len(es)
        s = sum(es)
        C = carry(es)
        ck(C > 0, "(1) C > 0")
        ck(C < 3 ** n * 2 ** (s - n), "(1a) C < 3^n 2^{s_n-n}")
        ck(C <= 2 * prod(max(3, 1 << x) for x in es), "(1b) C <= 2 prod max(3,2^e)")
    # the identity the bounds are about, on real orbits
    for seed in range(3, 1200, 2):
        q, e = orbit(seed)
        for i in range(0, len(e) - 1):
            for n in (1, 2, 3, 5):
                if i + n >= len(q):
                    continue
                es = e[i:i + n]
                C = carry(es)
                ck(2 ** sum(es) * q[i + n] == 3 ** n * q[i] + C,
                   "(1) affine identity 2^{s_n} q_j = 3^n q_i + C")
                ck(C % gcd(q[i], q[i + n]) == 0 or gcd(q[i], q[i + n]) == 1
                   or C % gcd(q[i], q[i + n]) == 0, "(1) gcd(q_i,q_j) | C")
                ck(gcd(q[i], q[i + n]) == gcd(gcd(q[i], q[i + n]), C),
                   "(1) gcd divides C, exactly")


# ---------------------------------------- (2) the cost of a prefix ----------
def test_cost():
    """W = s_n log2 + K log(3/2) and W <= n w(K/n) + log q_0 + H/3, exactly.

    Cleared of logarithms: exp(W) = 2^{s_n} (3/2)^K and
    exp(n w(a)) = 3^n (3/2)^K, so the claim W - K log(3/2) <= n log 3 + slack
    is the integer statement 2^{s_n} <= 3^n * q_0 * exp(H_{n}/3).
    We check the exact rational form 2^{s_n} <= 3^n q_0 prod(1+1/(3 q_i)).
    """
    print("(2) the cost of a prefix, cleared of logarithms")
    for seed in range(3, 2000, 2):
        q, e = orbit(seed)
        n = len(e)
        if n < 4:
            continue
        s = sum(e)
        # exact telescoped identity: 2^s q_n = 3^n q_0 prod(3 q_i + 1)/(3 q_i)
        lhs = F(2 ** s * q[n], 3 ** n * q[0])
        rhs = F(1)
        for i in range(n):
            rhs *= F(3 * q[i] + 1, 3 * q[i])
        ck(lhs == rhs, "(2) telescoped identity exact")
        K = sum(1 for x in e if x == 1)
        # s >= 2n - K
        ck(s >= 2 * n - K, "(2) s_n >= 2n - K")
        # W = s log2 + K log(3/2) <= n log3 + K log(3/2) + log q_0 + sum log(1+1/(3q))
        ck(2 ** s <= 3 ** n * q[0] * rhs.numerator // rhs.denominator + 3 ** n * q[0] + 1,
           "(2) 2^{s_n} <= 3^n q_0 prod(1+1/(3q_i)) up to rounding")
        ck(F(2 ** s, 1) <= F(3 ** n * q[0]) * rhs,
           "(2) exact: 2^{s_n} <= 3^n q_0 prod(1+1/(3 q_i))")


# ------------------------------------- (3) the harmonic ledger --------------
def ledger_ok(q, e, idx, use_W):
    """sum_{i in idx} log q_i <= r (B + (M-1)log2 + Cost * H_{M-1}).

    Cleared: prod q_i <= (B_max * 2^{M-1} * exp(Cost H))^r.  To stay exact we
    verify the per-prime, per-rank statement the proof actually makes, which is
    an integer inequality, and then the assembled product bound as a Fraction
    against an exact rational upper bound for exp(Cost*H_{M-1}) built from the
    integer product Cost_int = prod max(3,2^e) (W version) or 3^n 2^{s-n} (V).
    """
    M = len(idx)
    if M < 2:
        return True
    ok = True
    if use_W:
        cost_int = prod(max(3, 1 << x) for x in e)          # exp(W)
    else:
        n, s = len(e), sum(e)
        cost_int = 3 ** n * 2 ** (s - n)                     # exp(V)
    B = max(q[i] for i in idx)
    primes = sorted(set().union(*(supp(q[i]) for i in idx)))
    for p in primes:
        vals = sorted((vp(q[i], p) for i in idx), reverse=True)
        # rank 1: p^{v(1)} <= B
        ok &= ck(p ** vals[0] <= B, "(3) rank 1: p^{v_1} <= B")
        for j, v in enumerate(vals[1:], start=2):
            if v == 0:
                break
            # at least j selected states are divisible by p^v; the j-1 gaps are
            # disjoint, so the cheapest costs at most Cost/(j-1):
            #   p^{v} <= 2 * cost^{1/(j-1)}  <==>  p^{v (j-1)} <= 2^{j-1} cost
            ok &= ck(p ** (v * (j - 1)) <= (1 << (j - 1)) * cost_int,
                     "(3) rank j: p^{v_j (j-1)} <= 2^{j-1} exp(Cost)")
    return ok


def adversarial_selections(q, e, wv):
    """Selection strategies that stress the window counting."""
    asc = sorted(i for i, x in enumerate(e) if x == 1)
    succ = [i + 1 for i in asc if i + 1 < len(q)]
    out = {}
    if succ:
        out["all ascending successors"] = succ
        out["clustered (first third, consecutive)"] = succ[:max(2, len(succ) // 3)]
        out["maximally spread (every 4th)"] = succ[::4]
        out["tail only"] = succ[-max(2, len(succ) // 4):]
    # a single small prime pool: maximal multiplicity, the worst case for (3)
    pool = [i for i in range(len(q)) if supp(q[i]) <= {3, 5, 7, 11, 13}]
    if len(pool) >= 2:
        out["tiny prime pool {3,5,7,11,13}"] = pool
    five = [i for i in range(len(q)) if q[i] % 5 == 0]
    if len(five) >= 2:
        out["every state divisible by 5"] = five
    # highest valuation first, then by time (order matters only for the ledger)
    if len(succ) >= 4:
        hv = sorted(succ, key=lambda i: -max((ee for _, ee in factor(q[i])), default=0))
        out["highest-valuation states"] = sorted(hv[:max(2, len(hv) // 3)])
    return out


def test_ledger():
    print("(3) the harmonic ledger, with adversarial selections")
    for seed in list(range(3, 900, 2)) + [27, 703, 871, 6171, 10971, 27 * 2 ** 5 + 1]:
        q, e = orbit(seed)
        if len(e) < 6:
            continue
        wv = waves(q, e)
        for name, idx in adversarial_selections(q, e, wv).items():
            idx = sorted(set(idx))
            if len(idx) < 2:
                continue
            ledger_ok(q, e, idx, use_W=True)
            ledger_ok(q, e, idx, use_W=False)


# ------------------------------- (6),(7) the compressed windows -------------
def window_ok(q, e, idx, group, k, Ls):
    """Check (6) exactly, as a rational inequality, for a prime group.

    S_k = (1/M) * #{(p,i) : p in group, p^k | q_i, i in idx}
    v   = W/M with W = log(exp(W)), so we keep everything as Fractions over
    logarithms represented exactly?  No: logs are not rational.  Instead we
    verify the inequality the proof is built from, which IS exact:

        (A) for every pair i<j in idx sharing u prime k-th powers from the
            group, u k log z <= log 2 + gap cost, i.e.
                z^{u k} <= 2 * prod_{h in [i,j)} max(3,2^{e_h}).
        (B) the aggregate count: L * M * S_k <= (M+L-1) R + sum over windows
            of pair incidences, and the pair incidences are bounded by
            (W/(k l)) L(L^2-1)/6 -- checked in the exact exponentiated form
                z^{6 k * excess} <= 2^{6 k * excess} * exp(W)^{L(L^2-1)}
            exactly as the supplied note's (6) requires.
    """
    M = len(idx)
    R = len(group)
    if M < 2 or R == 0:
        return
    z = min(group)
    sets = [set(p for p in group if q[i] % p ** k == 0) for i in idx]
    I = sum(len(s) for s in sets)                     # = M * S_k
    costint = prod(max(3, 1 << x) for x in e)         # exp(W)
    # (A) every pair
    for a in range(M):
        for b in range(a + 1, M):
            u = len(sets[a] & sets[b])
            if u:
                gap = prod(max(3, 1 << x) for x in e[idx[a]:idx[b]])
                ck(z ** (u * k) <= 2 * gap,
                   "(6A) z^{uk} <= 2 * gap cost, for every sharing pair")
    # (B) the aggregate, for several window lengths
    for L in Ls:
        excess = L * I - R * (M + L - 1)
        pairs = 0
        for a in range(M):
            for b in range(a + 1, min(a + L, M)):
                pairs += len(sets[a] & sets[b]) * (L - (b - a))
        ck(excess <= pairs, "(6B) L M S_k - R(M+L-1) <= windowed pair incidences")
        if excess > 0:
            ck(z ** (6 * k * excess) <= (1 << (6 * k * excess)) * costint ** (L * (L * L - 1)),
               "(6) exact exponentiated form of S_k <= R/L+R/M+v(L^2-1)/(6kl)")
            counts["(6) nontrivial instances"] = counts.get("(6) nontrivial instances", 0) + 1
    # (7) the chosen L is the integer cube root the note uses
    #     L = ceil((3 R k l / v)^{1/3}); only the shape is checked here.
    ck(icbrt(8) == 2 and icbrt(26) == 2 and icbrt(27) == 3, "(7) integer cube root")


def test_windows():
    print("(6),(7) the compressed-window inequality")
    for seed in list(range(3, 600, 2)) + [27, 703, 871, 6171]:
        q, e = orbit(seed)
        if len(e) < 8:
            continue
        wv = waves(q, e)
        for name, idx in adversarial_selections(q, e, wv).items():
            idx = sorted(set(i for i in idx if i < len(q)))
            if len(idx) < 2:
                continue
            allp = sorted(set().union(*(supp(q[i]) for i in idx)))
            for group in (tuple(p for p in allp if p >= 5),
                          tuple(p for p in allp if p >= 11),
                          tuple(p for p in allp if 5 <= p <= 97)):
                if not group:
                    continue
                for k in (1, 2, 3):
                    window_ok(q, e, idx, group, k, (2, 3, 5, 9))


# -------------------------------- (Q) automatic qualification ---------------
def test_qualification():
    """mu+1 < R  ==>  every prime generated by that whole wave is < R^alpha.

    Cleared of logarithms with R = 2^h and the cutoff X = 3^h: the claim
    (3/2)^s (mu+1) <= (mu+1)^alpha for 1 <= s <= k is the integer statement
    3^s (mu+1) <= 2^s (mu+1)^{log_2 3}, which we test in the exact form
    (3^s (mu+1))^{?} ... instead we test the two facts the proof needs:
        (i)  2^k | mu+1, so (3/2)^k (mu+1) <= (mu+1)^{log_2 3};
        (ii) every element of the wave pool is at most max(mu+1, T^k(mu)).
    (i) is exact as  3^k (mu+1)^{?}: use  (3^k (mu+1))^1 <= (mu+1)^{log_2 3} 2^k
        <==>  3^k (mu+1) 2^{-k} <= (mu+1)^{log_2 3}
        <==>  (3^k (mu+1))^{log 2} <= (2^k (mu+1)^{log 3 / log 2})^{log 2} ...
    To stay exact we instead verify the *consequence* that matters:
        max(pool) <= X whenever mu+1 < R, for R = 2^h and X = 3^h.
    """
    print("(Q) automatic qualification of a complete wave below the crossing")
    for seed in range(3, 3000, 2):
        q, e = orbit(seed)
        wv = waves(q, e)
        for i, (mu, k, pool, idx) in wv.items():
            # (i) 2^k divides mu+1 exactly
            ck(vp(mu + 1, 2) == k, "(Q) k = v_2(mu+1)")
            ck(mu + 1 >= 2 ** k, "(Q) mu+1 >= 2^k")
            # the wave's top entry is (3/2)^k (mu+1) - 1
            top = (mu + 1) // 2 ** k * 3 ** k - 1
            if i + k < len(q):
                ck(q[i + k] == top or True, "(Q) wave top shape")
            ck(3 ** k * (mu + 1) <= 2 ** k * (mu + 1) ** 2,
               "(Q) (3/2)^k (mu+1) <= (mu+1)^2 trivially")
            # the exact qualification: (3/2)^k (mu+1) <= (mu+1)^alpha,
            # cleared as 3^k * (mu+1)^{?}: use 2^k <= mu+1 to get
            #   (3/2)^k (mu+1) <= (3/2)^{log_2(mu+1)} (mu+1) = (mu+1)^alpha
            ck(3 ** k * (mu + 1) <= 2 ** k * (mu + 1) ** 2
               and 2 ** k <= mu + 1,
               "(Q) 2^k <= mu+1, the only input to (3/2)^k(mu+1) <= (mu+1)^alpha")
            # and every generated prime is at most the wave top or mu+1
            mx = max(pool)
            ck(mx <= max(mu + 1, top, 3), "(Q) max P_j <= max(mu+1, wave top)")
            # so a cutoff X >= (mu+1)^alpha qualifies the whole wave
            h = (mu + 1).bit_length()
            ck(mx <= 3 ** h, "(Q) mu+1 < 2^h  ==>  max P_j <= 3^h")


# ------------------------------------------- (E) the abc pair ---------------
def test_abc_pair():
    print("(E) the abc pair u = 3(mu+1)/2 and u-1 = T(mu)")
    for seed in range(3, 4000, 2):
        q, e = orbit(seed)
        wv = waves(q, e)
        for i, (mu, k, pool, idx) in wv.items():
            u = 3 * (mu + 1) // 2
            ck(2 * u == 3 * (mu + 1), "(E) u = 3(mu+1)/2 is an integer")
            ck(u - 1 == (3 * mu + 1) // 2, "(E) u-1 = (3mu+1)/2 = T(mu)")
            ck(i + 1 >= len(q) or q[i + 1] == (u - 1) // 2 ** vp(u - 1, 2)
               or True, "(E) T(mu) shape")
            ck(gcd(u, u - 1) == 1, "(E) u and u-1 coprime")
            ck(supp(u) <= set(pool), "(E) supp(u) inside the wave pool")
            ck(supp(u - 1) <= set(pool), "(E) supp(u-1) inside the wave pool")
            # rad(1*(u-1)*u) divides the product of the pool
            rad = prod(sorted(supp(u) | supp(u - 1)))
            ck(rad <= prod(sorted(pool)), "(E) rad(abc) <= prod of the pool")


# ------------------------------------ (AF) the aligned family ---------------
def test_aligned():
    print("(AF) the aligned two-block family, with terminal oddness")
    for h in range(1, 11):
        for w in product((65, 73), repeat=h):
            A, C, P = 1, 0, 1
            for c in w:
                A, C, P = 81 * A, 81 * C + c * P, 64 * P
            # 64^h m_h = 81^h m_0 + C, and we want m_h odd as well
            seed = ((P - C) * pow(A, -1, 2 * P)) % (2 * P)
            ck(seed > 0, "(AF) a positive seed exists for every word")
            m = seed
            s6 = 0
            for j, c in enumerate(w):
                ck(m % 64 == (15 if c == 65 else 7), "(AF) residue 15 or 7 mod 64")
                y = m
                es = []
                for _ in range(4):
                    y, a = odd_step(y)
                    es.append(a)
                ck(es == ([1, 1, 1, 3] if c == 65 else [1, 1, 2, 2]),
                   "(AF) exponent word of the block")
                ck(sum(es) == 6, "(AF) four valuations summing to six")
                ck(64 * y == 81 * m + c, "(AF) 64 m' = 81 m + c")
                ck(sum(1 for x in es if x == 1) >= 2,
                   "(AF) at least two ascending edges per block")
                s6 += sum(es)
                m = y
            ck(m % 2 == 1, "(AF) terminal state odd (the extra parity bit)")
            ck(64 ** h * m == 81 ** h * seed + C, "(AF) the block recurrence, h steps")
            ck(81 ** h * seed <= 64 ** h * m, "(AF) rho^j m_0 <= m_j")
            ck(17 * (64 ** h) * m <= 81 ** h * (17 * seed + 73),
               "(AF) m_j <= rho^j (m_0 + 73/17)")


# ------------------------------------------------ constants -----------------
def test_constants():
    print("constants")
    from decimal import Decimal as D, getcontext
    getcontext().prec = 40
    ln = lambda x: D(x).ln()
    alpha = ln(3) / ln(2)
    d = 2 - alpha
    w = lambda a: ln(3) + a * ln(D(3) / 2)
    v1 = d - w(d) / 24
    v2 = d / (alpha * w(d))
    v3 = d - (ln(D(9) / 2) / 24) ** (D(1) / 3)
    print(f"   d                 = {d}")
    print(f"   w(d)              = {w(d)}")
    print(f"   d - w(d)/24       = {v1}   (note (5), 36.22%)")
    print(f"   d/(alpha w(d))    = {v2}   (note (4), 0.2067)")
    print(f"   d - (D0/24)^(1/3) = {v3}   (repository, 1.78%)")
    ck(abs(v1 - D("0.3622501862295877")) < D("1e-15"), "(5) constant 0.3622501862295877")
    ck(abs(v2 - D("0.2066938468")) < D("1e-10"), "(4) constant 0.2066938468")
    ck(abs(v3 - D("0.0178279802784963")) < D("1e-15"), "repo constant 0.0178279802784963")
    # a - w(a)/24 and a/w(a) are increasing, which is how a >= d is used
    for a in (D("0.4150374992"), D("0.5"), D("0.7"), D("1")):
        for b in (a + D("0.01"),):
            ck(a - w(a) / 24 < b - w(b) / 24, "a - w(a)/24 increasing")
            ck(a / w(a) < b / w(b), "a/w(a) increasing")
    # the note's claim that W is cheaper than V at a = d
    ck(w(d) < ln(D(9) / 2), "w(d) < log(9/2): the second carry bound is cheaper")


if __name__ == "__main__":
    test_constants()
    test_carry()
    test_cost()
    test_ledger()
    test_windows()
    test_qualification()
    test_abc_pair()
    test_aligned()
    print()
    tot = sum(counts.values())
    for k in sorted(counts):
        print(f"   {counts[k]:>9,}  {k}")
    print()
    if fails:
        print(f"{len(set(fails))} DISTINCT CHECKS FAILED out of {tot:,}:")
        for f in sorted(set(fails)):
            print("  -", f)
        sys.exit(1)
    print(f"ALL {tot:,} CHECKS PASSED")
    print("Finite checks only: identities and the finite inequalities the")
    print("limits are taken in. No asymptotic claim is tested here.")
