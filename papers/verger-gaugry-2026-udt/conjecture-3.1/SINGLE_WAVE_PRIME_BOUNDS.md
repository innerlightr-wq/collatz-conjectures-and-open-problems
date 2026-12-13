# How many distinct primes must one Collatz wave contain?

**Status date: 12 December 2026.** Conjecture 3.1 remains **open**. The results
below are about a *single* wave; they do not bound `δ_T` from below, because a
prime counted inside one wave may recur in every other wave, and one large prime
can make a whole wave ineligible at the intended cutoff.

No priority is claimed. See [What is whose](#what-is-whose) for provenance,
including the fact that these arguments were drafted by ChatGPT in the
repository owner's research collaboration.

## Setting

`T(n) = (3n+1)/2` for odd `n`, `n/2` for even. Write `μ + 1 = 2^k u` with `u`
odd, `k ≥ 2`. Since `T(n) + 1 = 3(n+1)/2` at odd `n`, the wave outputs are

```
x_s = T^s(μ) = 3^s 2^{k-s} u − 1,      1 ≤ s ≤ k.
```

Only `x_k` is even, `3` divides no output, and the wave top is `x_k + 1 = 3^k u`.
Verger-Gaugry's generated set is
`P = {3} ∪ supp(μ+1) ∪ ⋃_s supp(x_s)` with `I = max P`.
Throughout `A = ln3`, `B = ln(3/2)`, `a = ln2/A`, `H = ln(μ+1)`, `M_h = 3^h − 2^h`.
All asymptotic errors below are **uniform in `u`**.

| | Statement | Hypothesis |
|---|---|---|
| **S1** | `ω(∏_{s≤k} x_s) ≥ (ρ* − o(1))k`, `ρ* = 0.502391165410617…` | none |
| **S2** | multiplicative rank of the outputs `≥ (0.393833667648457… − o(1))k` | none |
| **S3** | `δ_T ≥ c*·limsup_j k_j·ln(μ_j+1)/I_j`, `c* = 0.578846302757585…` | **abc** |

`ρ* > 1/2`: every sufficiently tall wave generates **more than `k/2` distinct
primes**. The margin is thin — `ρ* − 1/2 = 0.00239117…` — and the `o(1)` is not
made effective, so **no explicit starting height is asserted**.

## 1. The two inputs from Paper 161

**(L3) LCM divisor.** For `0 ≤ a < a+m ≤ L` and states of an affine recurrence
`b q_{j+1} = p q_j + c` (`p` a power of three, `b` a power of two, `c` odd and
prime to three), with `g = gcd(q_0,c)` and `z_j = q_j/g`,

```
(∏_{j=a}^{a+m} z_j) / lcm(z_a, …, z_{a+m})   divides   ∏_{j=1}^{m} M_j.
```

Within a wave `b = 2`, `p = 3`, `c = 1`, so `g = 1` and this applies to the
`x_s` directly. Consequently `D_m := ln(∏/lcm) ≤ A·m(m−1)/2`.

**(L4) Rank bounds LCM.** A finite set `S` of positive integers of
multiplicative rank `r` has `r` elements whose product is divisible by `lcm(S)`.
*Proof (recorded because it is used twice).* Take a largest-absolute nonzero
`r × r` minor of the valuation matrix. By Cramer's rule every column is a
combination of the chosen columns with coefficients of absolute value at most
one, the maximal determinant being the denominator. Valuations being
nonnegative, each row's maximum is at most that row's sum over the chosen
columns. ∎

Both are verified in
[`../verification/scripts/audit_multiwave.py`](../verification/scripts/audit_multiwave.py)
(checks A2, A7).

## 2. S1 — more than half of `k` distinct primes

> **Theorem S1.** `ω(∏_{s=1}^{k} x_s) ≥ (ρ* − o(1))k` as `k → ∞`, uniformly in
> the odd parameter `u`, where `ρ*` is the unique root in `(0,1)` of
> ```
> a(1−ρ) + (1−a)(1−ρ)²/2  =  ρ/2 + C,       C = (412/1225)(π²/12 − 1/2),
> ```
> namely `ρ* = 0.502391165410617775…`.

**Lower bound on `D_k`.** Put `r = ω(∏ x_s)` and `ρ = r/k`; we may assume
`r < k`. Choosing for each prime one index of maximal valuation gives a set `S`
of at most `r` indices with `lcm | ∏_{s∈S} x_s`, so `D_k ≥ Σ_{s∉S} ln x_s`,
which is at least the sum of the `k−r` smallest. With
`ln x_s = H + sB + O(2^{-k})` and `H ≥ k ln2`,

```
D_k/(Ak²)  ≥  a(1−ρ) + (1−a)(1−ρ)²/2 − o(1).                           (2)
```

**Upper bound on `D_k`.** Let `𝒟` be the set of orders `d = ord_p(3/2) ≤ k−1`
over primes `p ≥ 5` dividing some output, and `f_d = ⌊(k−1)/d⌋`. Four facts:

* *Occupied orders are few:* `|𝒟| ≤ r`, since distinct orders need distinct
  primes. **This is the saving** that makes `ρ* > 1/2`.
* *One residue class:* `p^b | x_s` iff `(3/2)^s ≡ (2^k u)^{-1}` mod `p^b`, so the
  occurrences lie in one class mod `d_b = ord_{p^b}(3/2)`; removing the first
  leaves at most `⌊(k−1)/d_b⌋`, exactly the number of `h < k` with `p^b | M_h`.
* *LTE:* `Σ_{1≤h<k} v_p(M_h) = f_d·v_p(M_d) + v_p(f_d!)`.
* *No `p | d` exception:* `ord_p(3/2) = d` forces `d | p−1`, hence `p > d`. So
  `v_p(M_d) = v_p(Φ_d(3,2))` for the homogeneous cyclotomic factor, and by
  Möbius inversion `ln Φ_d(3,2) = A·φ(d) + O(1)` with absolute error at most
  `Σ_{e≥1}|ln(1−(2/3)^e)| < ∞`.

The factorial part costs `Σ_{ord_p=d} v_p(f_d!)·ln p ≤ f_d·Σ ln p/(p−1) ≤ A f_d`,
using `p − 1 ≥ d` and `∏_{ord_p=d} p | M_d`, so `Σ_{ord_p=d} ln p ≤ dA`. Summing
prime by prime and discarding primes absent from the outputs,

```
D_k/(Ak²)  ≤  (1/k)·Σ_{d∈𝒟} γ(d/k)·φ(d)/d + o(1),     γ(t) = t⌊1/t⌋,      (3)
```

the error being `O(Σ_d f_d) = O(k ln k) = o(k²)`.

**Converting (3) into a constant.** `γ(t) ∈ (1/2, 1]` for `t ∈ (0,1]`, so with
`g = γ(d/k) ≥ 1/2` and `v = φ(d)/d ∈ (0,1]` the elementary inequality

```
g v  ≤  1/2 + (g − 1/2)(2v − 1)_+
```

applies: for `v ≤ 1/2` it follows from `gv ≤ v`, and otherwise the difference is
exactly `(1−g)(1−v) ≥ 0`. Majorise `(2φ(d)/d − 1)_+` by its `{2,3,5,7}` version
`b_d = (2∏_{p|d, p≤7}(1−1/p) − 1)_+`, which is periodic mod `210` with mean
**exactly `412/1225`** (the nonzero values are `1, 1/3, 3/5, 5/7, 1/15, 1/7,
13/35` on `48, 24, 12, 8, 6, 4, 2` residues; the sum is `2472/35`). Paying `1/2`
once per *occupied* order and extending the nonnegative remainder to all
`d ≤ k`, the Riemann sums in the `210` classes converge because `γ` is bounded
with countably many discontinuities, and `∫_0^1 γ = Σ_{n≥1} 1/(2n²) = π²/12`.
Hence

```
D_k/(Ak²)  ≤  ρ/2 + C + o(1),        C = (412/1225)(π²/12 − 1/2).        (4)
```

The left side of (2) strictly decreases in `ρ` and the right side of (4)
strictly increases, so `ρ ≥ ρ* − o(1)`. ∎

**Can the coefficient be pushed up? Yes, but only to about `0.5085`.** Adding
primes to the majorant *lowers* the mean of `b_d`, hence lowers `C` and **raises**
`ρ*`. Computed exactly:

| majorant primes | mean of `b_d` | `C` | `ρ*` |
|---|---|---|---|
| `{2}` | `1/2` | `0.16123352` | `0.46246583` |
| `{2,3}` | `7/18` | `0.12540385` | `0.48952087` |
| `{2,3,5}` | `53/150` | `0.11393835` | `0.49822184` |
| `{2,3,5,7}` | `412/1225` | `0.10845422` | **`0.50239117`** |
| `{2,3,5,7,11}` | `9769/29645` | `0.10626347` | `0.50405806` |
| `{2,3,5,7,11,13}` | `1626769/5010005` | `0.10470636` | `0.50524330` |

So `{2,3,5,7}` is the **first** set for which the bound exceeds `1/2`, which is
presumably why it was chosen. The sequence of means decreases to the true mean
of `(2φ(d)/d − 1)_+`, which a `φ`-sieve to `4 × 10^6` puts at `0.3113510…`
(stable to seven places from `10^6`), giving `C ≈ 0.1004004` and

```
ceiling of this route:   rho* ≈ 0.5085229 .
```

**That is the ceiling: no choice of majorant beats `≈ 0.5085`**, since the
majorant can at best be replaced by the quantity it majorises. The gain over the
reported `0.5023912` is about `6 × 10^{-3}`, and the route never approaches any
value that would matter for the density question.

**Error budget.** `ρ*(C) = 1/2` exactly when `C = a/2 + (1−a)/8 − 1/4 =
0.1115987…`. The majorant gives `C = 0.1084542…`, so the conclusion `r > k/2`
survives any correction to `C` smaller than `0.0031444…` — a relative margin of
**2.9%** — equivalently any mean of `b_d` below `0.3460777…`. Any error above
that destroys the conclusion while leaving S1 itself (with a smaller `ρ*`)
intact.

## 3. S2 — multiplicative rank

> **Theorem S2.** The valuation matrix of `x_1, …, x_k` has rational rank at
> least `(1/(c + √c) − o(1))·k` with `c = 1 + B/A = 2 − log_3 2 = 1.369070246…`,
> i.e. at least `(0.393833667648457… − o(1))k`.

**Proof.** Take the last `m` outputs with rank `r'`. By (L4) the lcm divides a
product of `r'` of them, so the unselected logarithms sum into `D_m`; they are
at least the `m − r'` smallest, and `ln x_{k−i} ≥ kA − iB − O(2^{-k})` because
`H ≥ k ln2` and `ln2 + B = A`. With `D_m ≤ A m²/2`,

```
(m − r')kA − (B/2)(m² − r'²) − o(k²)  ≤  D_m  ≤  A m²/2.
```

Put `m = ⌊k/c⌋` and `z = r'/k`. Dividing by `Ak²` and using `B/A = c − 1`
rearranges to `z − (c−1)z²/2 ≥ 1/(2c) − o(1)`. The quadratic opens downward, so
`z` is at least its smaller root `(1 − 1/√c)/(c−1) = 1/(c + √c)`. The full matrix
has at least the rank of this suffix. ∎

**Prior coverage — this is a refinement, not a new mechanism.** Paper 161,
**Theorem 1** reads `mrk{q_0,…,q_L} ≥ L/[2(2−μ)] − 5` with
`μ = log P/log Q`, `P = min(3^d, 2^E)`, `Q = max`. For the all-ones word
(`d = E = 1`) this is `μ = log_3 2`, so `2 − μ = c`, and applying it to the
`k − 2` exponent-one transitions joining `x_1, …, x_{k−1}` (`k ≥ 3`, states
strictly increasing, so `q_1 ≠ q_0`) already gives

```
rank ≥ (k−2)/(2c) − 5,      1/(2c) = 0.365211355154592…
```

S2 improves the coefficient `0.365211 → 0.393834`, a gain of `0.028622`, by
using the *varying sizes* of the omitted outputs rather than a uniform bound.
**Correction to this repository's earlier assessment:**
[`BIBLIOGRAPHY.md`](../BIBLIOGRAPHY.md) previously recorded Paper 161 as "not
otherwise used" on the strength of a keyword search. That was misleading. Its
Theorem 1 applies **directly** to the ascending run inside a single wave and is
the direct precedent for S2; its Lemmas 3 and 4 are the two inputs of §1.

**Rank is not the same as `ω`.** S1 counts distinct prime divisors, S2 counts the
dimension of the span of the valuation vectors. Rank `≤ min(k, ω)` always, and
`0.393834 < 0.502391`, so **S1 does not imply S2 and S2 does not imply S1**:
they bound different quantities and neither constant dominates the other's
meaning. Both are checked against each other on 252 finite waves.

## 4. S3 — conditional on abc

**This section assumes the abc conjecture.** The input is a consequence of abc
for binary forms, due to Granville, as stated in Nasserden–Xiao,
*Heights and quantitative arithmetic on stacky curves*, Canad. J. Math.,
**Proposition 6.1** (read from arXiv:2108.04411v1, p. 33):

> Suppose that the abc-conjecture holds. Then for any binary form `F` with
> non-zero discriminant and `ε > 0`,
> `rad(F(m,n)) ≫_{F,ε} max{|m|,|n|}^{deg F − 2 − ε}`.

Non-zero discriminant is exactly "distinct projective roots". Nothing from the
December 2026 OpenAI manuscripts is used, and none of them is treated as
established.

**Fixed height.** `XY∏_{s=1}^{k}(3^sX − 2^sY)` has degree `k+2` and distinct
projective roots `0, ∞, (2/3)^s`; at `(μ+1, 1)` its value is
`(μ+1)·2^{k(k+1)/2}·∏_s x_s`, whose primes all lie in `P`. So
`Σ_{p∈P} ln p ≥ (k − ε)H − O_{k,ε}(1)`. This is enough for any **bounded** set of
heights, with factor `1`, but its constant depends on `k`.

**Growing height.** Fix `h ≥ 3` and partition the last `m = ⌊tk⌋` outputs into
blocks of length `h`. For a block at `x_j`, the **fixed** form
`F_h(X,Y) = Y∏_{i<h}(3^i(X+Y) − 2^iY)` of degree `h+1` satisfies the identity

```
F_h(x_j, 1) = 2^{h(h−1)/2}·∏_{i<h} x_{j+i},
```

since `3^i(x_j+1) − 2^i = 2^i x_{j+i}`. Granville with `ε = 1` gives
`≥ (h−2)ln x_j − O_h(1)` per block, against log sizes `h·ln x_j + O(h²)`, so with
`ln x_j ≤ (A/ln2)H` the total deficit over `kH` is `O(1/h) + O_h(1/H) + O(h/k)`.
Sending `k → ∞` at fixed `h`, then `h → ∞`, makes it `o(kH)`. Duplicate log mass
when passing to the union of prime sets is at most `D_m`, since a prime in `b`
outputs costs `(b−1)ln p`. With (L3),

```
Σ_{p∈P} ln p  ≥  mH + Bkm − ((A+B)/2)m² − o(kH).
```

At `t = A/(A+B)` the coefficient of `k²` is `A(2B−A)/(2(A+B)) < 0`, so using
`k/H ≤ 1/ln2` and `ln2 = A − B`,

```
Σ_{p∈P} ln p ≥ (c* − o(1))·kH,     c* = A²/(2(A+B)ln2) = (ln3)²/(2·ln(9/2)·ln2).
```

Combining the two cases by subsequences and using
`Σ_{p∈P_j} ln p ≤ |U(I_j)|·ln I_j ≤ (δ_T + o(1))I_j` gives S3. ∎

**What S3 settles about the earlier criterion.** The previous conditional
criterion ([`DENSITY_REFINEMENTS.md`](DENSITY_REFINEMENTS.md) §7, C1) is useful
only if `I_j = O(H_j)` infinitely often. **Under abc that is impossible once the
heights grow**: `Σ_{p∈P_j} ln p ≥ (c*−o(1))k_jH_j`, while all primes up to `I_j`
together have log mass only `(1+o(1))I_j`, so `I_j ≳ c*k_jH_j` and `I_j/H_j → ∞`
whenever `k_j → ∞`. The revised requirement is `I_j = O(k_jH_j)`, which remains
unproved. **In the aligned two-block family `k_j ∈ {3,4}` is bounded, so S3 buys
only a constant factor there and S1 and S2 say nothing at all** — their content
is entirely asymptotic in `k`.

## 5. What none of this establishes

* No lower bound on `δ_T`. A prime counted in one wave may recur in all others.
* Neither (3) nor (4) bounds `I` — the largest generated prime — from above, and
  a single large prime makes the whole wave ineligible at the intended cutoff.
* S1 and S2 are vacuous for bounded `k`, which is exactly the aligned family.
* The `o(1)` in S1 and S2 is not effective.

The multi-wave continuation is in
[`MULTI_WAVE_PRIME_REUSE.md`](MULTI_WAVE_PRIME_REUSE.md).

## 6. Verification

[`../verification/scripts/audit_multiwave.py`](../verification/scripts/audit_multiwave.py),
Part A: **127,741 assertions** in total for that script, of which Part A covers
the wave identities, the lcm divisibility on every suffix, the one-residue-class
property, `d | p−1` and `p > d`, LTE, `v_p(M_d) = v_p(Φ_d(3,2))`, the two lcm
selection bounds (by `ω` and by rank, with exact Gaussian elimination over `ℚ`),
the `γ`-range and the majorant inequality on `2,400` pairs `(d,k)`, the mean
`412/1225` as an exact rational, and the three constants by bisection in
60-digit `Decimal`. The supplied checker `verify_single_wave.py` independently
passes 416 waves (`2 ≤ k ≤ 14`, odd `u ≤ 63`).

**These are finite consistency checks. They do not verify an asymptotic claim,
and nothing computational bears on S3, which is conditional on abc.**

## What is whose

* **Verger-Gaugry**, *UDT* **21** (2026) 1–9: the setting, `Prm(μ)`, `I_j`,
  `U(X)`, the density (3.0.1) and Conjecture 3.1.
* **rStation Paper 161** (lyapunov_weaver, 17 Nov 2026): Lemma 3 (LCM divisor),
  Lemma 4 (rank bounds LCM) and **Theorem 1**, the direct precedent for S2.
  Statements read verbatim from the posted text on 12 December 2026; that paper's
  own proofs were not audited here.
* **Granville**, via **Nasserden–Xiao**, Canad. J. Math. (arXiv:2108.04411v1),
  Proposition 6.1: the binary-form consequence of abc used in S3.
* **Classical:** lifting the exponent, homogeneous cyclotomic factorisation and
  Möbius inversion, Mertens-type sums, the prime number theorem, Cramer's rule.
* **Provenance of S1–S3.** These arguments come from a private working note of
  12 December 2026 **drafted by ChatGPT** in the repository owner's ongoing
  research collaboration, supplied for independent audit. The note makes no
  priority claim. **No priority is asserted for the repository owner or for any
  AI system.** Any eventual manuscript will disclose AI assistance; the
  authorship decision is the owner's and is not made here.
* **This audit adds** the independent re-derivation of every step above; the
  exact-arithmetic verifier; the observation that `d | p−1` forces `p > d` so the
  cyclotomic step has no `p | d` exception; the measured direction of the
  majorant (more small primes *hurt*) and the `8 × 10^{-3}` error budget on `C`;
  the explicit comparison `0.365211 → 0.393834` against Paper 161 Theorem 1 and
  the correction of this repository's earlier assessment of that paper; and the
  observation that S3 makes the earlier criterion's hypothesis `I_j = O(H_j)`
  impossible for growing heights.
* **Prior art searched, 12 December 2026** — arXiv for primitive divisors of
  Lucas sequences, lcm of binary linear recurrences (Bousla, arXiv:2011.03858
  and the thesis arXiv:2012.05828, which give lcm *lower* bounds of the shape
  `log lcm(F_n,…,F_{n+m}) ∼ n(m+1)logΦ` for fixed `m` — adjacent, but a
  different statement from (L3)), smooth values of geometric progressions,
  radicals of binary forms under abc, and Collatz with prime divisors or
  density. Nothing located states S1, S2 or S3 or resolves Conjecture 3.1.
  **A negative search is not a priority claim and the search was not
  exhaustive.**
