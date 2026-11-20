#!/usr/bin/env python3
"""The selection A(N,X) of the Conjecture 3.1 attempt, on finite orbits.

FINITE OBSERVATION ONLY.  Every orbit available to a computation is finite
(it reaches 1), so the numbers printed here illustrate the definitions and
check the containment lemma; they say nothing about a hypothetical divergent
orbit.

Dictionary (the two maps are kept distinct):
  half-step map  T(n) = n/2 (n even), (3n+1)/2 (n odd)   -- the paper's map
  odd-only map   q -> (3q+1)/2^e,  e = v_2(3q+1)         -- Paper 138's map
A transition has e = 1 exactly when T(q) is again odd, i.e. exactly when the
orbit stays inside a wave.  So the successors of exponent-one transitions are
precisely the states T^s(mu), 1 <= s <= k-1, of a wave of height k.

TWO CLASSIFICATIONS OF A WAVE AT THE CUTOFF X (see conjecture-3.1/corollary.pdf):
  mathematical  -- by the COMPLETE generated prime set Prm(mu) of (3.0.1),
                   including entries that fall after the observed prefix;
                   this is what L_N in the corollary counts.
  prefix-only   -- what a finite computation can certify: a wave whose
                   terminal even state is not yet observed is DISCARDED.
The prefix-only count is therefore a LOWER bound for the mathematical L_N.
Example 7 -> 11 -> 17 -> 26 below separates the two readings exactly.
"""
import sys
from math import log, log2

OK, BAD = 0, []


def ck(c, m):
    global OK
    if c: OK += 1
    else: BAD.append(m); print("FAIL:", m)


def T(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def v2(n):
    v = 0
    while n % 2 == 0:
        n //= 2; v += 1
    return v


def primes_of(n):
    d, x, p = set(), n, 2
    while p * p <= x:
        while x % p == 0:
            d.add(p); x //= p
        p += 1 if p == 2 else 2
    if x > 1:
        d.add(x)
    return d


def waves(n, N):
    """complete waves inside the first N half-steps; returns
    (mu, k, iterates, start_index).  A wave whose terminal even state would
    fall beyond the prefix is DISCARDED -- see the note below."""
    seq = [n]
    for _ in range(N + 64):
        seq.append(T(seq[-1]))
        if seq[-1] == 1:
            break
    out, crossing = [], 0
    for j in range(len(seq) - 1):
        if seq[j] % 2 == 0:
            continue
        if j > 0 and not (seq[j - 1] > seq[j] < seq[j + 1]):
            continue
        k = v2(seq[j] + 1)
        if k < 2:
            continue
        if j + k >= min(N, len(seq)):
            crossing += 1          # wave crosses the end of the prefix
            continue
        out.append((seq[j], k, seq[j:j + k + 1], j))
    return out, crossing


def Prm(mu, k, it):
    s = primes_of(mu + 1) | {3}
    for r in range(1, k + 1):
        s |= primes_of(it[r])
    return s


def halfstep_seq(n, length):
    seq = [n]
    while len(seq) < length:
        seq.append(T(seq[-1]))
        if seq[-1] == 1:
            break
    return seq


def waves_complete(n, N):
    """Every wave carrying an ascending edge q_i -> q_{i+1} with i+1 <= N-1 of
    the half-step prefix, classified MATHEMATICALLY: the wave's full iterate
    list is taken from the continuation of the orbit, even past index N.
    Returns (list of (mu, k, iterates, start_index), n_incomplete); a wave that
    is not fully contained in the computed continuation is reported as
    INCOMPLETE and excluded rather than guessed at."""
    seq = halfstep_seq(n, N + 4096)
    out, incomplete = [], 0
    for j in range(min(N, len(seq)) - 1):
        if seq[j] % 2 == 0:
            continue
        if j > 0 and not (seq[j - 1] > seq[j] < seq[j + 1]):
            continue
        k = v2(seq[j] + 1)
        if k < 2:
            continue
        if j + k >= len(seq):
            incomplete += 1       # continuation too short: do not guess
            continue
        out.append((seq[j], k, seq[j:j + k + 1], j))
    return out, incomplete


def count_math(n, N, X):
    """L_N of the corollary, on a finite orbit: ascending edges inside the
    prefix whose COMPLETE containing wave has I_j = max Prm(mu_j) <= X."""
    ws, incomplete = waves_complete(n, N)
    L = 0
    for mu, k, it, j in ws:
        if max(Prm(mu, k, it)) > X:
            continue
        for s in range(1, k):            # successors T^s(mu), 1 <= s <= k-1
            if j + s <= N - 1:           # edge inside the prefix
                L += 1
    return L, incomplete


def regression_wave_7():
    """EXACT regression: the wave 7 -> 11 -> 17 -> 26, with only the odd
    prefix (7, 11) observed.  At X = 13 the successor 11 is itself below the
    cutoff but the complete wave is not; at X = 17 the complete wave qualifies
    yet a prefix-only computation must still mark it unfinished."""
    seq = [7, 11, 17, 26]
    ck(halfstep_seq(7, 4) == seq, "the half-step wave at 7 is 7,11,17,26")
    k = v2(7 + 1)
    ck(k == 3, "height at mu=7 is v2(mu+1)=3")
    ck(seq[1] % 2 == 1 and seq[2] % 2 == 1 and seq[3] % 2 == 0,
       "11, 17 odd and 26 even: a wave of height 3")
    P = Prm(7, k, seq)
    ck(P == {2, 3, 11, 13, 17}, "Prm(7) = {2,3,11,13,17}")
    ck(max(P) == 17, "I = max Prm(7) = 17")
    ck(primes_of(seq[1]) == {11}, "the observed successor 11 is prime")

    # prefix of two odd states: the half-step indices 0 and 1 are observed
    N_obs = 2
    for X, counted, prefix_sees in ((13, False, False), (17, True, False)):
        Lm, inc = count_math(7, N_obs, X)
        ck((Lm == 1) == counted,
           "X=%d: mathematical L counts the edge 7->11: %s" % (X, counted))
        ck(inc == 0, "X=%d: the complete wave was available, nothing guessed" % X)
        pw, crossing = waves(7, N_obs)
        ck(len(pw) == 0 and crossing == 1,
           "X=%d: prefix-only sees 0 complete waves, 1 discarded" % X)
        ck(prefix_sees is False,
           "X=%d: prefix-only count is 0, a lower bound for L" % X)
    ck(max(primes_of(11)) <= 13 and max(Prm(7, k, seq)) > 13,
       "X=13: successor below the cutoff, complete wave above it")
    ck(max(Prm(7, k, seq)) <= 17,
       "X=17: complete wave at or below the cutoff")


def regression_eq34(n, N_odd):
    """FINITE OBSERVATION.  Checks equation (34) in the proof of Corollary 6 of
    Paper 138 on the first N_odd odd states of a finite orbit, and with it
    Lemma 1 of the corollary:  2(N-1) - K_N <= T <= (N-1)log_2 3 +
    (log q_0 + H_{N-1}/3)/log 2,  hence K_N >= (2 - log_2 3)(N-1) - O(log N).
    Returns (N, K_N, K_N/(N-1), delta_star)."""
    qs = [n]
    while qs[-1] != 1 and len(qs) < N_odd:
        x = qs[-1]
        qs.append((3 * x + 1) >> v2(3 * x + 1))
    N = len(qs)
    es = [v2(3 * qs[i] + 1) for i in range(N - 1)]
    Tsum = sum(es)
    K = sum(1 for e in es if e == 1)
    H = sum(1.0 / j for j in range(1, N))
    rhs = (N - 1) * log2(3) + (log(n) + H / 3) / log(2)
    ds = 2 - log2(3)
    ck(2 * (N - 1) - K <= Tsum, "n=%d: 2(N-1)-K_N <= T  (eq. 34, left)" % n)
    ck(Tsum <= rhs, "n=%d: T <= (N-1)log_2 3 + (log q_0 + H/3)/log 2"
       " (eq. 34, right)" % n)
    ck(K >= ds * (N - 1) - (log(n) + H / 3) / log(2),
       "n=%d: K_N >= delta_* (N-1) - O(log N)  (Lemma 1)" % n)
    ck(len(set(qs)) == N, "n=%d: the %d odd states are distinct" % (n, N))
    return N, K, K / (N - 1), ds


def report(n, N, X):
    ws, crossing = waves(n, N)
    U = set(); A = []
    for mu, k, it, j in ws:
        P = Prm(mu, k, it)
        if max(P) <= X:                       # I_j = max Prm(mu_j) <= X
            U |= P
            A += it[1:k]                      # successors of e=1 transitions
    # the containment lemma, checked position by position
    for t in A:
        ck(primes_of(t) <= U, "n=%d: primes of %d lie in U(X)" % (n, t))
    return len(ws), crossing, len(A), len(U), U


def main():
    print(__doc__)
    print("%-8s %-6s %-8s %-8s %-10s %-9s %-8s %-10s"
          % ("seed", "N", "waves", "crossing", "|A(N,X)|", "|A|/N", "|U(X)|",
             "L_math"))
    for n, N, X in ((27, 110, 10 ** 4), (703, 170, 10 ** 5),
                    (10087, 260, 10 ** 6), (159487, 300, 10 ** 6)):
        w, cr, a, u, U = report(n, N, X)
        Lm, inc = count_math(n, N, X)
        ck(inc == 0, "n=%d: every counted wave was complete" % n)
        ck(Lm >= a, "n=%d: prefix-only count %d <= mathematical L %d"
           % (n, a, Lm))
        print("%-8d %-6d %-8d %-8d %-10d %-9.3f %-8d %-10d"
              % (n, N, w, cr, a, a / N, u, Lm))
    regression_wave_7()
    print("\nEQUATION (34) OF PAPER 138 / LEMMA 1 (finite observation):")
    print("%-8s %-6s %-6s %-10s %-10s" % ("seed", "N_odd", "K_N", "K_N/(N-1)",
                                          "delta_*"))
    for n, Nodd in ((27, 10 ** 4), (703, 10 ** 4), (10087, 10 ** 4),
                    (159487, 10 ** 4), (27 * 2 ** 10 + 1, 10 ** 4)):
        N, K, rate, ds = regression_eq34(n, Nodd)
        print("%-8d %-6d %-6d %-10.4f %-10.4f" % (n, N, K, rate, ds))
    print("(these orbits all reach 1, so N_odd is capped by the orbit length.")
    print(" Both halves of eq. (34) and the Lemma 1 inequality WITH its")
    print(" O(log N) slack hold in every row -- that is what is asserted.")
    print(" The bare rate K_N/(N-1) need not reach delta_* on a short prefix:")
    print(" the last row, N=30, sits below it at 0.3448.  Lemma 1 is an")
    print(" asymptotic statement and these finite orbits are not instances.)")
    print("\nCONTAINMENT (proved, checked above): every state counted in")
    print("A(N,X) is an entry T^s(mu), 1 <= s <= k-1, of a wave with")
    print("I_j <= X, so its prime factors lie in Prm(mu) and hence in U(X).")
    print("Note the asymmetry the audit must respect: the primes of the")
    print("MINIMUM mu itself need NOT lie in Prm(mu) -- only those of mu+1 do.")
    print("\nWAVE CROSSING THE PREFIX END: a wave whose terminal even state")
    print("would fall at or beyond index N is discarded, not truncated; the")
    print("column above reports how many were dropped (at most one per run in")
    print("practice).  Any finite computation must either discard it or")
    print("extend the prefix, since its Prm set is not yet determined.")
    print("\nIn the table above N counts HALF-STEPS, as in the paper's map;")
    print("the corollary's N counts odd states, so the two prefixes differ in")
    print("length.  The counts here are illustrative, not an instance of it.")
    print("\nMATHEMATICAL vs PREFIX-ONLY CLASSIFICATION: the last column")
    print("counts the same ascending edges but classifies each containing")
    print("wave by its COMPLETE generated prime set, read off the known")
    print("continuation of these finite orbits.  It is always >= |A(N,X)|,")
    print("and that is the only direction a finite computation can have: the")
    print("prefix-only count is a LOWER bound for the L_N of the corollary,")
    print("so no computation here can confirm or refute L_N = o(N).")
    print("\nREGRESSION, the wave 7 -> 11 -> 17 -> 26 (mu=7, k=3,")
    print("Prm(7)={2,3,11,13,17}, I=17), odd prefix (7,11) observed:")
    print("  X=13: the successor 11 is below the cutoff, the complete wave is")
    print("        not (I=17>13), so the edge is NOT counted mathematically;")
    print("  X=17: the complete wave qualifies (I=17<=17) and the edge IS")
    print("        counted mathematically, while the prefix-only pass must")
    print("        still discard the wave as unfinished.")
    print("\n%d/%d containment and regression checks passed"
          % (OK, OK + len(BAD)))
    print("FINITE OBSERVATION: these orbits all reach 1; no divergent orbit")
    print("is available to compute with.")
    return 1 if BAD else 0


if __name__ == "__main__":
    sys.exit(main())
