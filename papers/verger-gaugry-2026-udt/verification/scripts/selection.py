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
"""
import sys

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
    print("%-8s %-6s %-8s %-8s %-10s %-9s %-8s"
          % ("seed", "N", "waves", "crossing", "|A(N,X)|", "|A|/N", "|U(X)|"))
    for n, N, X in ((27, 110, 10 ** 4), (703, 170, 10 ** 5),
                    (10087, 260, 10 ** 6), (159487, 300, 10 ** 6)):
        w, cr, a, u, U = report(n, N, X)
        print("%-8d %-6d %-8d %-8d %-10d %-9.3f %-8d"
              % (n, N, w, cr, a, a / N, u))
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
    print("\n%d/%d containment checks passed" % (OK, OK + len(BAD)))
    print("FINITE OBSERVATION: these orbits all reach 1; no divergent orbit")
    print("is available to compute with.")
    return 1 if BAD else 0


if __name__ == "__main__":
    sys.exit(main())
