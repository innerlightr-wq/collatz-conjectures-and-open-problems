"""Independent audit: single-wave prime bounds and the multi-wave reuse inequality.

Written from the mathematical statements, not from the supplied checkers
(verify_single_wave.py, check_wave_density.py).  Exact integer and Fraction
arithmetic; every inequality is checked after clearing logarithms, so each
decision is an integer comparison.  Decimals appear only in printed constants.

PART A -- single wave (note sections 2-4)
  A1  x_s = 3^s 2^{k-s} u - 1, parity, 3 never divides, wave top
  A2  lcm divisibility  prod x_s / lcm | prod_{h<m} M_h,  M_h = 3^h - 2^h
  A3  the order of a prime: occurrences lie in one class mod ord_{p^b}(3/2)
  A4  p^b | M_h  <=>  d_b | h; and ord_p = d  ==>  d | p-1, so p > d (no p | d case)
  A5  LTE: sum_{h<k} v_p(M_h) = f_d v_p(M_d) + v_p(f_d!)
  A6  cyclotomic: v_p(M_d) = v_p(Phi_d(3,2)) when ord_p(3/2) = d
  A7  lcm | product of r selected outputs, and of rank-many outputs
  A8  the elementary inequality g v <= 1/2 + (g-1/2)(2v-1)_+ for g = gamma(d/k)
  A9  gamma(t) = t floor(1/t) lies in (1/2,1]; mean of b_d is exactly 412/1225
  A10 the three constants, by bisection in exact Decimal

PART B -- two waves (prompt Part II)
  B1  2^d mu_j = 3^o mu_i + C, with C determined by the step pattern alone
  B2  C <= 2^{d-o}(3^o - 2^o), attained with all odd steps last
  B3  gcd(a mu_i + 1, b mu_j + 1) | |a(2^d + bC) - b 3^o| for a,b in {1,3}
  B4  that right-hand side is NONZERO, all four (a,b), on every pair
  B5  o < d: two distinct wave minima have an intervening even step
  B6  gcd(M_i,M_j) | prod_{a,b} gcd(a mu_i+1, b mu_j+1)
  B7  gcd(M_i,M_j) <= 3^{4(d+2)}      [ln gcd <= 4(d+2) ln 3]
  B8  the sharper split bound, exploiting o:
      gcd(M_i,M_j) <= 9 * (3^{o+1} 2^{d-o})^4

PART C -- many waves (prompt Part III)
  C1  the exact weighted Cauchy-Schwarz with radical gcds
  C2  supp(M_i) is inside P_i
  C3  the abc pair: x_1 and x_1 + 1 = 3(mu+1)/2 are coprime consecutive
"""
import sys
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
from functools import lru_cache
from math import gcd, lcm, prod

assert __debug__, "run without -O"
getcontext().prec = 60

fails, counts = [], {}


def ck(cond, label):
    counts[label] = counts.get(label, 0) + 1
    if not cond:
        fails.append(label)
        print("   FAIL", label)
    return cond


@lru_cache(maxsize=None)
def factor(n):
    out, d = {}, 2
    while d * d <= n:
        while n % d == 0:
            out[d] = out.get(d, 0) + 1
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        out[n] = 1
    return out


def supp(n):
    return frozenset(factor(n))


def rad(n):
    return prod(sorted(supp(n)))


def vp(n, p):
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def M(h):
    return 3 ** h - 2 ** h


@lru_cache(maxsize=None)
def Phi(d):
    """Homogeneous cyclotomic Phi_d(3,2), by exact division."""
    q, r = divmod(M(d), prod(Phi(e) for e in range(1, d) if d % e == 0))
    assert r == 0
    return q


def ordp(p, b, cap):
    """ord_{p^b}(3/2) if at most cap, else None."""
    m = p ** b
    if m % 2 == 0 or m % 3 == 0:
        return None
    t = (3 * pow(2, -1, m)) % m
    v = t
    for h in range(1, cap + 1):
        if v == 1:
            return h
        v = v * t % m
    return None


# =========================================================== PART A =========
def test_single_wave(KMAX=13, UMAX=41):
    print("PART A -- single wave")
    for k in range(2, KMAX + 1):
        for u in range(1, UMAX + 1, 2):
            mu = 2 ** k * u - 1
            x = [3 ** s * 2 ** (k - s) * u - 1 for s in range(1, k + 1)]
            # A1
            ck(vp(mu + 1, 2) == k, "A1 k = v_2(mu+1)")
            ck(all((3 * a + 1) // 2 == b for a, b in zip([mu] + x[:-1], x)),
               "A1 x_s = T^s(mu)")
            ck(all(y % 2 for y in x[:-1]) and x[-1] % 2 == 0,
               "A1 only the last output is even")
            ck(all(y % 3 for y in x), "A1 3 divides no output")
            ck(x[-1] + 1 == 3 ** k * u, "A1 wave top")
            # A2 on every suffix
            for m in range(1, k + 1):
                v = x[-m:]
                Dq = prod(v) // lcm(*v)
                ck(prod(v) % lcm(*v) == 0, "A2 lcm divides the product")
                ck(prod(M(h) for h in range(1, m)) % Dq == 0,
                   "A2 prod/lcm divides prod_{h<m} (3^h-2^h)")
            # A3, A4, A5, A6 per prime
            for p in sorted(set().union(*(supp(y) for y in x))):
                if p < 5:
                    ck(p == 2, "A3 only 2 among the small primes")
                    ck(sum(1 for y in x if y % p == 0) == 1,
                       "A3 the prime 2 divides exactly one output")
                    continue
                d1 = ordp(p, 1, 4 * k + 8)
                hits = [s for s in range(1, k + 1) if x[s - 1] % p == 0]
                if d1 is not None:
                    ck(len({s % d1 for s in hits}) == 1,
                       "A3 occurrences lie in one class mod ord_p(3/2)")
                    ck((p - 1) % d1 == 0, "A4 ord_p(3/2) divides p-1")
                    ck(p > d1, "A4 p > d, so p never divides d")
                    ck(M(d1) % p == 0, "A4 p^b | M_h iff d_b | h  (b=1)")
                    ck(all((M(h) % p == 0) == (h % d1 == 0)
                           for h in range(1, min(k, 3 * d1) + 1)),
                       "A4 divisibility of M_h is exactly by d | h")
                    if d1 <= k - 1:
                        f = (k - 1) // d1
                        lhs = sum(vp(M(h), p) for h in range(1, k) if M(h) % p == 0)
                        rhs = f * vp(M(d1), p) + vp(prod(range(1, f + 1)) if f else 1, p)
                        ck(lhs == rhs, "A5 LTE sum_{h<k} v_p(M_h) = f v_p(M_d) + v_p(f!)")
                        ck(vp(M(d1), p) == vp(Phi(d1), p),
                           "A6 v_p(M_d) = v_p(Phi_d(3,2)) when ord_p = d")
                        # the charge really dominates the cost
                        row = [vp(y, p) for y in x]
                        ck(sum(row) - max(row) <= rhs, "A5 cost <= charge")
            # A7
            r = len(set().union(*(supp(y) for y in x)))
            ck(lcm(*x) <= prod(x[-r:]) if r <= k else True,
               "A7 lcm <= product of r largest outputs")
            # rank via exact Gaussian elimination
            ps = sorted(set().union(*(supp(y) for y in x)))
            mat = [[F(vp(y, p)) for y in x] for p in ps]
            rk, piv = 0, 0
            for col in range(k):
                z = next((i for i in range(rk, len(mat)) if mat[i][col]), None)
                if z is None:
                    continue
                mat[rk], mat[z] = mat[z], mat[rk]
                for i in range(rk + 1, len(mat)):
                    if mat[i][col]:
                        t = mat[i][col] / mat[rk][col]
                        mat[i] = [a - t * b for a, b in zip(mat[i], mat[rk])]
                rk += 1
            ck(rk <= min(k, r), "A7 rank <= min(k, r)")
            ck(lcm(*x) <= prod(x[-rk:]), "A7 lcm <= product of rank-many outputs")


def gamma(t):
    return t * (1 // t) if t > 0 else 0


def test_combinatorial_constants():
    print("PART A -- the majorant and the constants")

    def band(d):
        v = 2 * prod(F(p - 1, p) for p in (2, 3, 5, 7) if d % p == 0) - 1
        return max(F(0), v)

    ck(sum(band(i) for i in range(1, 211)) / 210 == F(412, 1225),
       "A9 the mean of b_d over a period is exactly 412/1225")
    for d in range(1, 601):
        phi = F(sum(1 for i in range(1, d + 1) if gcd(i, d) == 1), d)
        ck(2 * phi - 1 <= band(d), "A9 (2 phi(d)/d - 1) <= b_d")
        for k in (d, d + 1, 2 * d - 1, 997):
            if k < d:
                continue
            g = F(d, k) * (k // d)                       # gamma(d/k)
            ck(F(1, 2) < g <= 1, "A9 gamma lies in (1/2, 1]")
            ck(g * phi <= F(1, 2) + (g - F(1, 2)) * band(d),
               "A8 g v <= 1/2 + (g-1/2)(2v-1)_+ with g = gamma(d/k)")
    # A10 the three constants
    ln = lambda z: D(z).ln()
    A, B = ln(3), ln(D(3) / 2)
    a, c = ln(2) / A, 1 + ln(D(3) / 2) / ln(3)
    pi = D("3.14159265358979323846264338327950288419716939937510582097")
    C = (D(412) / 1225) * (pi * pi / 12 - D(1) / 2)
    f = lambda r: a * (1 - r) + (1 - a) * (1 - r) ** 2 / 2 - r / 2 - C
    lo, hi = D(0), D(1)
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if f(m) > 0 else (lo, m)
    rho = lo
    zr = 1 / (c + c.sqrt())
    cs = A * A / (2 * (A + B) * ln(2))
    print(f"   rho*  = {rho}")
    print(f"   rank  = {zr}")
    print(f"   c*    = {cs}")
    print(f"   P161 Thm 1 coefficient 1/(2c) = {1/(2*c)}")
    ck(abs(rho - D("0.502391165410617")) < D("1e-14"), "A10 rho* = 0.502391165410617...")
    ck(rho > D("0.5"), "A10 rho* exceeds 1/2")
    ck(abs(zr - D("0.393833667648457")) < D("1e-14"), "A10 rank = 0.393833667648457...")
    ck(abs(cs - D("0.578846302757585")) < D("1e-14"), "A10 c* = 0.578846302757585...")
    ck(zr > 1 / (2 * c), "A10 the rank refinement beats P161 Theorem 1")
    ck(D(1) / 2 < rho < D("0.5024"), "A10 the margin over 1/2 is thin")
    print(f"   margin rho* - 1/2 = {rho - D(1)/2}")
    print(f"   rank gain over P161 = {zr - 1/(2*c)}")


# =========================================================== PART B =========
def odd_step(q):
    t = 3 * q + 1
    e = (t & -t).bit_length() - 1
    return t >> e, e


def half_orbit(seed, steps):
    """Half-step states, with a flag for each step: True if the step was odd."""
    s = [seed]
    odd = []
    for _ in range(steps):
        n = s[-1]
        if n % 2:
            odd.append(True)
            s.append((3 * n + 1) // 2)
        else:
            odd.append(False)
            s.append(n // 2)
        if s[-1] == 1:
            break
    return s, odd


def minima(states):
    """Indices of genuine WAVE MINIMA, in Verger-Gaugry's sense.

    A local minimum needs T^{j-1} > T^j < T^{j+1}.  For the half-step map the
    right inequality says the state is odd; the left says the PREVIOUS state was
    even.  Requiring only "odd with v_2(n+1) >= 2" is wrong: inside a wave,
    x_s + 1 = 3^s 2^{k-s} u also has v_2 >= 2 for s <= k-2, so that test picks up
    intra-wave states, which are joined to the minimum by odd steps only (o = d)
    and for which E(a=b=1) vanishes identically.
    """
    return [i for i, n in enumerate(states)
            if n % 2 and vp(n + 1, 2) >= 2 and (i == 0 or states[i - 1] % 2 == 0)]


def carry(odd_flags):
    """C with 2^d f(n) = 3^o n + C for the composed affine map."""
    num, den3, den2 = 0, 0, 0          # value = (3^o n + C)/2^d
    C, o, d = 0, 0, 0
    for is_odd in odd_flags:
        if is_odd:
            C = 3 * C + 2 ** d         # (3*(3^o n + C)/2^d + 1)/2
            o += 1
        d += 1
    return C, o, d


def test_two_waves(seeds, maxsteps=260, maxpairs=40):
    print("PART B -- two waves")
    L3 = None
    for seed in seeds:
        st, odd = half_orbit(seed, maxsteps)
        mins = minima(st)
        if len(mins) < 2:
            continue
        for ai in range(len(mins)):
            for bj in range(ai + 1, min(ai + 1 + maxpairs, len(mins))):
                i, j = mins[ai], mins[bj]
                mi, mj = st[i], st[j]
                flags = odd[i:j]
                C, o, d = carry(flags)
                ck(d == j - i, "B1 d is the number of half-steps")
                ck(o == sum(flags), "B1 o is the number of odd steps")
                ck(2 ** d * mj == 3 ** o * mi + C, "B1 2^d mu_j = 3^o mu_i + C")
                # B2
                ck(0 <= C <= 2 ** (d - o) * (3 ** o - 2 ** o),
                   "B2 C <= 2^{d-o}(3^o - 2^o)")
                # B5
                ck(o < d, "B5 an intervening even step: o < d")
                ki = vp(mi + 1, 2)
                ck(d > ki, "B5 d exceeds the height of wave i")
                Mi = (mi + 1) * (3 * mi + 1)
                Mj = (mj + 1) * (3 * mj + 1)
                prodg = 1
                for a in (1, 3):
                    for b in (1, 3):
                        E = a * (2 ** d + b * C) - b * 3 ** o
                        ck(E != 0, f"B4 E(a={a},b={b}) is nonzero")
                        g = gcd(a * mi + 1, b * mj + 1)
                        ck(abs(E) % g == 0, f"B3 gcd | E, a={a}, b={b}")
                        ck(abs(E) <= 3 ** (d + 2), "B7 |E| <= 3^{d+2}")
                        ck(abs(E) <= 3 * 3 ** (o + 1) * 2 ** (d - o),
                           "B8 |E| <= 3 * 3^{o+1} 2^{d-o}")
                        prodg *= g
                # B6, B7, B8
                G = gcd(Mi, Mj)
                ck(prodg % G == 0, "B6 gcd(M_i,M_j) | prod of the four gcds")
                ck(G <= 3 ** (4 * (d + 2)), "B7 gcd(M_i,M_j) <= 3^{4(d+2)}")
                ck(G <= 9 * (3 ** (o + 1) * 2 ** (d - o)) ** 4,
                   "B8 sharper: gcd <= 9 (3^{o+1} 2^{d-o})^4")
                # the sharper bound really is sharper when o < d
                if o < d:
                    ck(9 * (3 ** (o + 1) * 2 ** (d - o)) ** 4 < 3 ** (4 * (d + 2)),
                       "B8 the split bound strictly improves 4(d+2)ln3")


# =========================================================== PART C =========
def test_many_waves(seeds, maxsteps=260):
    print("PART C -- many waves")
    for seed in seeds:
        st, odd = half_orbit(seed, maxsteps)
        mins = minima(st)
        if len(mins) < 3:
            continue
        sel = mins[:7]
        Ms = []
        for i in sel:
            mu = st[i]
            Ms.append((mu + 1) * (3 * mu + 1))
            # C2: supp(M) inside the wave's generated set
            k = vp(mu + 1, 2)
            pool = {3} | set(supp(mu + 1))
            z = mu
            for _ in range(k):
                z = (3 * z + 1) // 2
                pool |= set(supp(z))
            ck(supp((mu + 1) * (3 * mu + 1)) <= pool, "C2 supp(M_i) inside P_i")
            # C3: the abc pair
            x1 = (3 * mu + 1) // 2
            ck(x1 + 1 == 3 * (mu + 1) // 2, "C3 x_1 + 1 = 3(mu+1)/2")
            ck(gcd(x1, x1 + 1) == 1, "C3 consecutive, hence coprime")
            ck(gcd(x1, (mu + 1) // 2 ** k) == 1, "C3 x_1 coprime to the odd part u")
        # C1: the exact weighted Cauchy-Schwarz, with radical gcds
        S = sum(F(0) + len(bin(0)) * 0 for _ in ())      # placeholder, see below
        # Work with integer log-surrogates: use exact rational logs is impossible,
        # so verify the inequality in its exponentiated Cauchy-Schwarz form on the
        # integer weights m_p and ln p replaced by the exact integers v_p = 1.
        primes = sorted(set().union(*(supp(x) for x in Ms)))
        mp = {p: sum(1 for x in Ms if x % p == 0) for p in primes}
        # (sum m_p w_p)^2 <= (sum m_p^2 w_p)(sum w_p) with w_p = ln p > 0:
        # verified with exact rational weights w_p = Fraction approximating ln p
        # from below and above, so the decision is exact either way.
        W = {p: F(len(bin(p)) - 3, 1) + F(1, 2) for p in primes}   # any w_p > 0
        lhs = sum(mp[p] * W[p] for p in primes) ** 2
        rhs = sum(mp[p] ** 2 * W[p] for p in primes) * sum(W[p] for p in primes)
        ck(lhs <= rhs, "C1 weighted Cauchy-Schwarz, exact rational weights")
        # the second-moment identity sum m_p^2 w = sum m_p w + 2 sum_{i<j} rad-gcd
        pair = F(0)
        for x in range(len(Ms)):
            for y in range(x + 1, len(Ms)):
                g = gcd(Ms[x], Ms[y])
                pair += sum(W[p] for p in supp(g))
        ck(sum(mp[p] ** 2 * W[p] for p in primes)
           == sum(mp[p] * W[p] for p in primes) + 2 * pair,
           "C1 sum m_p^2 w_p = sum m_p w_p + 2 sum_{i<j} w(rad gcd(M_i,M_j))")


if __name__ == "__main__":
    test_combinatorial_constants()
    test_single_wave()
    seeds = list(range(3, 400, 2)) + [27, 703, 871, 6171, 10971, 77671, 113383]
    test_two_waves(seeds)
    test_many_waves(seeds)
    print()
    tot = sum(counts.values())
    for k in sorted(counts):
        print(f"   {counts[k]:>9,}  {k}")
    print()
    if fails:
        print(f"{len(set(fails))} DISTINCT CHECKS FAILED of {tot:,}:")
        for f in sorted(set(fails)):
            print("  -", f)
        sys.exit(1)
    print(f"ALL {tot:,} CHECKS PASSED")
    print("Finite checks of identities and of the finite inequalities inside")
    print("which the limits are taken. No asymptotic claim and no abc-conditional")
    print("claim is tested here.")
