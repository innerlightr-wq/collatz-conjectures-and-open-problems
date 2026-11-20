#!/usr/bin/env python3
"""The aligned two-block family A = 111100, B = 111010, read as waves.

FINITE OBSERVATION ONLY.  Every seed replayed here completes finitely many
aligned blocks and then leaves the family (no infinite aligned orbit is known
to exist -- that is open in the two-block note, doi:10.5281/zenodo.24384828).
The runs below validate definitions, indexing and the counting identities of
conjecture-3.1/corollary.pdf, Section 5.  They are not evidence about a
hypothetical infinite aligned orbit.

Conventions.  T is the Collatz shortcut (half-step) map; a block is six steps
of T, its word is the parity of the state BEFORE each step, read
chronologically.  Waves, ripples, heights and Prm follow Verger-Gaugry, §1
(arXiv:2611.14569v1).  Block maps (two-block note, Lemma 1.1):
    F_A(x) = (81x+65)/64  on x = 15 mod 64,
    F_B(x) = (81x+73)/64  on x =  7 mod 64.
"""
import sys
from itertools import product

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


def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def primes_of(n):
    d, x, p = set(), n, 2
    while p * p <= x:
        while x % p == 0:
            d.add(p); x //= p
        p += 1 if p == 2 else 2
    if x > 1:
        d.add(x)
    return d


# ---------------------------------------------------------------- the blocks
WORDS = {"A": "111100", "B": "111010"}
CONST = {"A": 65, "B": 73}
CLASS = {"A": 15, "B": 7}


def raw_word(x, steps=6):
    """parity word of the first `steps` states, and the terminal state."""
    w, s = "", x
    for _ in range(steps):
        w += "1" if s % 2 else "0"
        s = T(s)
    return w, s


def block_map(letter, x):
    return (81 * x + CONST[letter]) // 64


def lemma_1_1():
    """Lemma 1.1 of the two-block note, replayed on the raw map."""
    for letter, word in WORDS.items():
        # test one positive member of each class mod 64 (offset keeps r>0)
        hits = [r for r in range(64) if raw_word(r + 64 * 8)[0] == word]
        ck(hits == [CLASS[letter]],
           "word %s occurs exactly on %d mod 64 (found %s)"
           % (word, CLASS[letter], hits))
    for letter in WORDS:
        for t in range(400):
            x = CLASS[letter] + 64 * t
            w, end = raw_word(x)
            ck(w == WORDS[letter], "x=%d has word %s" % (x, WORDS[letter]))
            ck((81 * x + CONST[letter]) % 64 == 0,
               "x=%d: numerator divisible by 64" % x)
            ck(end == block_map(letter, x),
               "x=%d: six raw steps equal F_%s" % (x, letter))
    # the paper's two worked instances, including the published example
    ck(raw_word(15) == ("111100", 20), "15 -> ... -> 20 with word A")
    ck(raw_word(7) == ("111010", 10), "7 -> ... -> 10 with word B")
    ck(20 % 2 == 0 and 10 % 2 == 0,
       "both block endpoints here are EVEN: completing a block does not start"
       " the next one")


# ------------------------------------------------------- waves, VG section 1
def waves_and_ripples(seq, upto):
    """Local minima of the half-step sequence `seq` at indices < upto, each
    classified as a wave of height k = v2(mu+1) >= 2 or a ripple (k = 1).
    Returns (waves, ripples) with waves as (index, mu, k, iterates); a wave
    whose terminal even state is not inside `seq` is reported as incomplete."""
    waves, ripples, incomplete = [], [], 0
    for j in range(min(upto, len(seq) - 1)):
        if seq[j] % 2 == 0:
            continue
        if j > 0 and not (seq[j - 1] > seq[j] < seq[j + 1]):
            continue
        k = v2(seq[j] + 1)
        if k == 1:
            ripples.append((j, seq[j], seq[j + 1]))
            continue
        if j + k >= len(seq):
            incomplete += 1
            continue
        waves.append((j, seq[j], k, seq[j:j + k + 1]))
    return waves, ripples, incomplete


def Prm(mu, k, it):
    s = primes_of(mu + 1) | {3}
    for r in range(1, k + 1):
        s |= primes_of(it[r])
    return s


# --------------------------------------------------- realizers of a word
def realizes(x, word):
    """replay `word` (a string over A,B) on the raw map; True iff every
    boundary lies in the prescribed class."""
    s = x
    for L in word:
        if s % 64 != CLASS[L]:
            return False
        w, s = raw_word(s)
        if w != WORDS[L]:
            return False
    return True


def r_w_bruteforce(word):
    m = 64 ** len(word)
    for x in range(1, m + 1):
        if realizes(x, word):
            return x
    return None


def r_w_formula(word):
    """r_w = -81^{-q} C_w mod 64^q  (two-block note, Lemma 1.3)."""
    q = len(word)
    m = 64 ** q
    C = sum(81 ** (q - 1 - i) * 64 ** i * CONST[word[i]] for i in range(q))
    return (-pow(81, -q, m) * C) % m


def replay(word, x):
    """Full raw half-step sequence of 6q steps from x, plus the final
    boundary; with the per-block structure read off independently."""
    q = len(word)
    seq = [x]
    for _ in range(6 * q):
        seq.append(T(seq[-1]))
    # block boundaries, independently via the block maps
    bnd, s = [x], x
    for L in word:
        s = block_map(L, s); bnd.append(s)
    return seq, bnd


def crt_all_waves(word, primes):
    """Least positive realizer of `word` for which, for every block j, the
    prime primes[j] divides 3 x_j + 1 -- hence divides the s = 1 entry of the
    wave of block j.  Uses x_j(t) = x_j(0) + 81^j 64^(q-j) t and CRT in t."""
    q = len(word)
    assert len(primes) == q and len(set(primes)) == q
    m = 64 ** q
    r = r_w_formula(word)
    base = replay(word, r)[1]              # the boundaries at t = 0
    res, mod = 0, 1
    for j, p in enumerate(primes):
        a = (3 * 81 ** j * 64 ** (q - j)) % p     # coefficient of t
        assert a % p != 0, "coefficient of t must be invertible mod p"
        tj = ((-(3 * base[j] + 1)) * pow(a, -1, p)) % p
        # merge t = res (mod mod) with t = tj (mod p)
        k = ((tj - res) * pow(mod, -1, p)) % p
        res, mod = res + mod * k, mod * p
    t = res if res > 0 else mod
    return r + m * t


# ------------------------------------------------------------- the identities
def check_word(word, verbose=True):
    q = len(word)
    rb, rf = r_w_bruteforce(word), r_w_formula(word)
    ck(rb == rf, "word %s: brute-force least realizer %s = formula %s"
       % (word, rb, rf))
    x = rb
    seq, bnd = replay(word, x)
    # raw replay agrees with the composition of block maps
    for j in range(q + 1):
        ck(seq[6 * j] == bnd[j],
           "word %s: raw state at step %d equals block boundary %d"
           % (word, 6 * j, j))
    ck(raw_word(x, 6 * q)[0] == "".join(WORDS[L] for L in word),
       "word %s: the raw parity word is the concatenation of the blocks"
       % word)
    # odd states: four per block
    odd = [j for j in range(6 * q) if seq[j] % 2 == 1]
    ck(len(odd) == 4 * q, "word %s: %d odd states = 4q" % (word, 4 * q))
    # waves and ripples
    waves, ripples, inc = waves_and_ripples(seq, 6 * q)
    ck(inc == 0, "word %s: every wave complete inside the replay" % word)
    ck(len(waves) == q, "word %s: exactly one complete wave per block" % word)
    nA = word.count("A")
    ck(len(ripples) == word.count("B"),
       "word %s: one ripple per B block" % word)
    for (j, mu, k, it) in waves:
        blk = j // 6
        ck(j % 6 == 0, "word %s: wave %d starts at a block boundary"
           % (word, blk))
        ck(j + k <= 6 * blk + 5,
           "word %s: wave %d ends inside its own block (no straddling)"
           % (word, blk))
        ck(k == (4 if word[blk] == "A" else 3),
           "word %s: block %d is %s so its wave has height %d"
           % (word, blk, word[blk], 4 if word[blk] == "A" else 3))
    # ascending (e = 1) transitions of the odd-only map
    odd_states = [seq[j] for j in odd]
    asc = [i for i in range(len(odd_states) - 1)
           if v2(3 * odd_states[i] + 1) == 1]
    K = len(asc)
    ck(K == 2 * q + nA, "word %s: K_N = %d = 2q + n_A" % (word, 2 * q + nA))
    ck(K == sum(k - 1 for (_, _, k, _) in waves),
       "word %s: K_N = sum over waves of (k-1): every ascending transition is"
       " internal to a wave" % word)
    # the e = 1 successors are exactly the wave entries T^s(mu), 1 <= s <= k-1
    succ = {odd_states[i + 1] for i in asc}
    inner = set()
    for (_, _, k, it) in waves:
        inner |= set(it[1:k])
    ck(succ == inner,
       "word %s: ascending successors = wave entries T^s(mu), 1<=s<=k-1"
       % word)
    if verbose:
        I = [max(Prm(mu, k, it)) for (_, mu, k, it) in waves]
        print("  %-4s r_w=%-10d odd=%-3d waves=%-2d ripples=%-2d K_N=%-3d "
              "I_j=%s" % (word, x, len(odd), len(waves), len(ripples), K, I))
    return x, seq, waves, K


def cutoff_counts(waves, X):
    """V (qualifying complete waves) and L (their ascending transitions)."""
    V = L = 0
    for (_, mu, k, it) in waves:
        if max(Prm(mu, k, it)) <= X:
            V += 1; L += k - 1
    return V, L


def main():
    print(__doc__)
    print("LEMMA 1.1 (two-block note): the two words, their classes mod 64,")
    print("and F_A, F_B, replayed on the raw shortcut map.")
    lemma_1_1()

    print("\nSHORT WORDS, raw map vs the two block maps:")
    data = {}
    for word in ("A", "B", "AA", "AB", "BA", "BB"):
        data[word] = check_word(word)

    print("\nTHE PUBLISHED EXAMPLE 7 -> 11 -> 17 -> 26, then the ripple at 13")
    seq = [7]
    for _ in range(6):
        seq.append(T(seq[-1]))
    ck(seq[:7] == [7, 11, 17, 26, 13, 20, 10], "the B block from 7 is %s"
       % seq[:7])
    waves, ripples, inc = waves_and_ripples(seq, 6)
    ck(len(waves) == 1 and waves[0][1] == 7 and waves[0][2] == 3,
       "one wave, minimum 7, height 3")
    ck(waves[0][3] == [7, 11, 17, 26], "the wave is (7,11,17,26)")
    P = Prm(7, 3, [7, 11, 17, 26])
    ck(P == {2, 3, 11, 13, 17}, "Prm(7) = {2,3,11,13,17}")
    ck(max(P) == 17, "I = 17")
    ck(len(ripples) == 1 and ripples[0][1] == 13 and ripples[0][2] == 20,
       "one ripple, (13, 20)")
    ck(v2(13 + 1) == 1, "13 is a ripple-minimum: v2(14) = 1")
    print("  wave (7,11,17,26), Prm = {2,3,11,13,17}, I = 17;"
          " ripple (13,20)")

    print("\nCUTOFFS ON BOTH SIDES OF A WAVE MAXIMUM, AND AT EQUALITY")
    one = [(0, 7, 3, [7, 11, 17, 26])]
    for X, expV, expL in ((16, 0, 0), (17, 1, 2), (18, 1, 2)):
        V, L = cutoff_counts(one, X)
        ck((V, L) == (expV, expL),
           "X=%d: V=%d, L=%d (I=17, so the test is <=, not <)"
           % (X, expV, expL))
        print("  X=%-3d V=%d L=%d" % (X, V, L))

    print("\n2V <= L <= 3V AND K_N = 2q + n_A, over many cutoffs")
    print("  %-5s %-6s %-5s %-5s %-5s %-5s" % ("word", "X", "V", "L", "2V",
                                               "3V"))
    for word in ("AA", "AB", "BA", "BB"):
        x, seq, waves, K = data[word]
        Is = sorted(max(Prm(mu, k, it)) for (_, mu, k, it) in waves)
        for X in [1, Is[0] - 1, Is[0], Is[-1], Is[-1] + 1, 10 ** 9]:
            V, L = cutoff_counts(waves, X)
            ck(2 * V <= L <= 3 * V, "word %s, X=%d: 2V <= L <= 3V" % (word, X))
            ck(L <= K, "word %s, X=%d: L <= K_N" % (word, X))
            print("  %-5s %-6d %-5d %-5d %-5d %-5d" % (word, X, V, L, 2 * V,
                                                       3 * V))

    print("\nCHANGING-SEED CONTROL (why finite words say nothing about one")
    print("fixed seed): a prescribed word fixes the seed only modulo 64^q, so")
    print("CRT can put an arbitrarily large prime p in the FIRST wave.  The")
    print("SEED CHANGES WITH p; for one fixed seed this says nothing.")
    word = "AB"
    m = 64 ** len(word)
    r = r_w_formula(word)
    print("  word %s, class %d mod %d:" % (word, r, m))
    for p in (101, 1009, 10007, 1000003, 100000007):
        # x = r mod 64^q and 3x + 1 = 0 mod p
        inv3 = pow(3, -1, p)
        tgt = (-inv3) % p
        # CRT: x = r + m*t with r + m*t = tgt mod p
        t = ((tgt - r) * pow(m, -1, p)) % p
        x = r + m * t
        ck(x > 0 and x % m == r, "p=%d: x=%d lies in the class of %s"
           % (p, x, word))
        ck(realizes(x, word), "p=%d: x=%d realizes %s" % (p, x, word))
        ck((3 * x + 1) % p == 0, "p=%d divides 3x+1" % p)
        seqx = [x]
        for _ in range(12):
            seqx.append(T(seqx[-1]))
        wv, _, _ = waves_and_ripples(seqx, 12)
        P1 = Prm(wv[0][1], wv[0][2], wv[0][3])
        ck(p in P1, "p=%d is generated by the first wave of x=%d" % (p, x))
        ck(max(P1) >= p, "p=%d: I_1 >= p" % p)
        print("    p=%-10d x=%-26d I_1=%d" % (p, x, max(P1)))
    print("  Quantifier: for every X there EXISTS a realizer of this one word")
    print("  whose first wave is above X.  No single seed is being improved;")
    print("  the seed is chosen after X.  The fixed-seed frequency estimate")
    print("  therefore needs an argument that is not finite-word combinatorics.")

    print("\nALL-WAVES CONTROL: a prescribed word has realizers with NO wave")
    print("below a prescribed cutoff.  x_j(t) = x_j(0) + 81^j 64^(q-j) t, so")
    print("3x_j(t)+1 = 0 mod p_j fixes t mod p_j; CRT over distinct primes")
    print("p_0..p_{q-1} > X does all q blocks at once, and p_j divides the")
    print("s=1 entry of wave j, so I_j >= p_j > X for every j, i.e. V_q = 0.")
    print("  (Seeds reach 10^15 here, so membership in Prm is certified by")
    print("   `p prime and p divides a wave entry', not by factoring.)")
    print("  %-5s %-4s %-18s %-24s %s"
          % ("word", "X", "primes imposed", "seed", "V_q(X)"))
    PRIMES = [101, 103, 107, 109]
    words = sorted((w for q in range(1, 5)
                    for w in ("".join(u) for u in product("AB", repeat=q))),
                   key=lambda w: (len(w), w))
    ck(len(words) == 30, "30 nonempty A/B words up to length four (%d)"
       % len(words))
    for word in words:
        q = len(word)
        ps = PRIMES[:q]
        X = min(ps) - 1
        x = crt_all_waves(word, ps)
        ck(realizes(x, word), "all-waves %s: seed realizes the word" % word)
        seq, bnd = replay(word, x)
        r = r_w_formula(word)
        t = (x - r) // 64 ** q
        bnd0 = replay(word, r)[1]
        for j in range(q + 1):
            ck(bnd[j] == bnd0[j] + 81 ** j * 64 ** (q - j) * t,
               "all-waves %s: x_%d(t) = x_%d(0) + 81^%d 64^%d t"
               % (word, j, j, j, q - j))
        waves, ripples, inc = waves_and_ripples(seq, 6 * q)
        ck(inc == 0 and len(waves) == q,
           "all-waves %s: %d complete waves" % (word, q))
        excluded = 0
        for j, pj in enumerate(ps):
            mu = bnd[j]
            ck(waves[j][1] == mu, "all-waves %s: wave %d is at x_%d"
               % (word, j, j))
            succ = (3 * mu + 1) // 2
            ck(succ == waves[j][3][1],
               "all-waves %s: (3x_%d+1)/2 is the s=1 entry of wave %d"
               % (word, j, j))
            ck((3 * mu + 1) % pj == 0, "all-waves %s: p_%d | 3x_%d+1"
               % (word, j, j))
            ck(is_prime(pj) and succ % pj == 0,
               "all-waves %s: p_%d is prime and divides that entry, so it"
               " lies in Prm(x_%d)" % (word, j, j))
            ck(pj > X, "all-waves %s: p_%d > X, so I_%d > X and wave %d is"
               " excluded by the cutoff" % (word, j, j, j))
            excluded += 1
        ck(excluded == q, "all-waves %s: V_q(X) = 0 -- all %d waves excluded"
           % (word, q))
        print("  %-5s %-4d %-18s %-24d %d"
              % (word, X, ",".join(map(str, ps)), x, q - excluded))

    print("\n  EXACT REGRESSION (full prime sets, small seed): 17158351")
    x = 17158351
    ck(x == 207 + 4096 * 4189, "17158351 = 207 + 4096*4189")
    ck(realizes(x, "AB"), "17158351 realizes AB")
    seq, bnd = replay("AB", x)
    ck(bnd == [17158351, 21716039, 27484363],
       "boundaries 17158351, 21716039, 27484363")
    waves, _, inc = waves_and_ripples(seq, 12)
    ck(inc == 0 and len(waves) == 2, "two complete waves")
    for j, pj, succ in ((0, 101, 25737527), (1, 103, 32574059)):
        ck(waves[j][3][1] == succ, "wave %d: first successor %d" % (j, succ))
        ck(succ % pj == 0, "%d divides %d" % (pj, succ))
        P = Prm(waves[j][1], waves[j][2], waves[j][3])
        ck(pj in P, "%d lies in the computed Prm of wave %d" % (pj, j))
        ck(max(P) >= pj, "I_%d >= %d" % (j, pj))
    ck(cutoff_counts(waves, 100) == (0, 0),
       "V_2 = 0 at every cutoff up to 100")
    print("  101 | 25737527 (wave 1), 103 | 32574059 (wave 2);")
    print("  V_2 = 0 at every cutoff up to 100, with Prm computed in full.")

    print("\n%d/%d checks passed" % (OK, OK + len(BAD)))
    print("FINITE OBSERVATION: all seeds above leave the aligned family after")
    print("finitely many blocks; existence of an infinite aligned positive")
    print("orbit is OPEN (two-block note, doi:10.5281/zenodo.24384828).")
    return 1 if BAD else 0


if __name__ == "__main__":
    sys.exit(main())
