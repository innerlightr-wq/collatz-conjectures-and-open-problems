# Prime reuse across several waves, and what it would take to force positive density

**Status date: 12 December 2026.** Conjecture 3.1 remains **open**. This file
records a pairwise prime-reuse bound between two waves of one trajectory
(unconditional), a second-moment inequality for a collection of waves
(unconditional), and — assuming abc — a **new sufficient condition for
`δ_T > 0` that is strictly weaker than the single-wave condition** this
repository previously recorded. The condition's hypothesis is **not** proved to
hold, and we identify precisely what obtaining it would require.

No priority is claimed; see [What is whose](#what-is-whose).

## 0. Why pairwise, and what changes

The standing obstruction is that many prime divisors *inside* one wave give no
distinct primes *across* the trajectory: the same prime may recur in every wave.
[`SINGLE_WAVE_PRIME_BOUNDS.md`](SINGLE_WAVE_PRIME_BOUNDS.md) sharpens the
per-wave count and does not touch this. The route here is to bound the
**pairwise overlap** of the generated prime sets, and then count the union by a
second moment. The payoff is a change in what has to be exhibited:

| | What must be exhibited | Cutoff | Density of the exhibited set |
|---|---|---|---|
| previous single-wave condition | a **positive proportion** of eligible waves | `(ln N)^{3/2}`, `N` = time | positive |
| **new (§5), under abc** | **one short window** of `≍√H` eligible waves, infinitely often | `≍H^{3/2}`, `H` = log height | **zero** |

Both relaxations are strict, and the new one is compatible with
[`DENSITY_REFINEMENTS.md`](DENSITY_REFINEMENTS.md) R3, which kills the old one
outright on the aligned family.

## 1. Notation

`μ_i, μ_j` are two **distinct wave minima** of one trajectory, `μ_i` earlier,
separated by `d` half-steps of which `o` are odd steps. The composed affine map
gives

```
2^d μ_j = 3^o μ_i + C,                                                   (1)
```

where **`C` depends only on the step pattern**, not on `μ_i`. Put

```
M_i = (μ_i + 1)(3μ_i + 1).
```

`supp(M_i) ⊆ P_i`: the primes of `μ_i+1` are in `P_i` by definition, and
`3μ_i + 1 = 2·T(μ_i) = 2x_1` contributes `2` (present since `k_i ≥ 2`) and the
primes of the counted entry `x_1`.

A *wave minimum* is a local minimum in Verger-Gaugry's sense: `T^{j-1} > T^j <
T^{j+1}`, i.e. the state is odd **and its predecessor is even**. The weaker test
"odd with `v₂(n+1) ≥ 2`" is not equivalent and must not be used — inside a wave
`x_s + 1 = 3^s2^{k-s}u` also has `v₂ ≥ 2` for `s ≤ k−2`. Those intra-wave states
are joined to the minimum by odd steps only, `o = d`, and §2's non-vanishing
**fails identically** for them. (This cost us a false alarm during the audit.)

## 2. The pairwise bound

> **Theorem M1 (carry bound).** `0 ≤ C ≤ 2^{d−o}(3^o − 2^o) < 2^{d−o}3^o ≤ 3^d`,
> with equality when all `o` odd steps come last.

*Proof.* `C/2^d` is the value of the composed affine map at `0`. Starting from
`0`, an even step halves and an odd step applies `v ↦ (3v+1)/2`; the value is
maximised by deferring every odd step, giving `(3^o − 2^o)/2^o` after them. ∎

> **Theorem M2 (pairwise gcd).** For `a, b ∈ {1,3}`,
> ```
> gcd(aμ_i + 1, bμ_j + 1)   divides   E_{a,b} := a(2^d + bC) − b·3^o,
> ```
> and `E_{a,b} ≠ 0` for every pair of distinct wave minima and all four `(a,b)`.

*Proof of divisibility.* Let `g` be the gcd, so `aμ_i ≡ −1` and `bμ_j ≡ −1`
mod `g`. Multiplying (1) by `ab` gives `a(bμ_j)2^d = b(aμ_i)3^o + abC`, hence
`−a2^d ≡ −b3^o + abC`, i.e. `g | b3^o − a(2^d + bC)`. ∎

*Proof of non-vanishing.* Substituting `C = 2^dμ_j − 3^oμ_i` turns each case
into a clean identity, and each is then excluded:

| `(a,b)` | `E = 0` would say | why impossible |
|---|---|---|
| `(1,1)` | `2^d(μ_j+1) = 3^o(μ_i+1)` | `v₂` gives `k_i = d + k_j ≥ d+2`, so `d < k_i`; but the first `k_i` steps out of `μ_i` are all odd, so `d ≤ k_i` forces `o = d` |
| `(1,3)` | `2^d(3μ_j+1) = 3^{o+1}(μ_i+1)` | `v₂` gives `k_i = d+1`, so again `d ≤ k_i` and `o = d` |
| `(3,1)` | `2^d(μ_j+1) = 3^{o−1}(3μ_i+1)` | `v₂(3μ+1) = 1`, so `d + k_j = 1`, impossible as `k_j ≥ 2` |
| `(3,3)` | `2^d(3μ_j+1) = 3^o(3μ_i+1)` | `v₂` gives `d + 1 = 1`, i.e. `d = 0` |

The first two use the **intervening even step**: two distinct wave minima have
`o < d`, because the wave at `μ_i` ends at the even state `x_{k_i}` and the step
out of it is even. Both rows conclude `o = d`, a contradiction. ∎

> **Theorem M3 (uniform reuse bound).**
> ```
> ln gcd(M_i, M_j)  ≤  4(d+2)·ln3,
> ```
> and, exploiting the actual odd/even split,
> ```
> ln gcd(M_i, M_j)  ≤  4[(o+1)ln3 + (d−o)ln2] + 2ln3,
> ```
> which is strictly smaller whenever `o < d` — that is, always.

*Proof.* At each prime, `min(α_1+α_2, β_1+β_2) ≤ Σ_{a,b} min(α_a, β_b)` because
`min(α, β_1) + min(α, β_2) ≥ min(α, β_1+β_2)`; hence

```
gcd(M_i, M_j)   divides   ∏_{a,b∈{1,3}} gcd(aμ_i+1, bμ_j+1).
```

By M1, `2^d + bC ≤ 2^d + 3·2^{d−o}(3^o − 2^o) = 3^{o+1}2^{d−o} − 2^{d+1}`, so
`a(2^d+bC) ≤ 3·3^{o+1}2^{d−o} ≤ 3^{d+2}`, while `b3^o ≤ 3^{o+1} ≤ 3^{d+1}`. As
`|x − y| ≤ max(x,y)` for `x,y ≥ 0`, each `|E_{a,b}| ≤ 3^{d+2}`, and also
`|E_{a,b}| ≤ 3a·3^{o+1}2^{d−o}`. Multiplying the four and using
`Σ_{a,b} ln a = 2ln3` gives both displays. ∎

**This is the step that makes the whole approach possible**, and it works only
because of M1: `E_{1,1} = 2^d(μ_j+1) − 3^o(μ_i+1)` is a difference of two
*enormous* numbers, yet equals the *small* quantity `2^d + C − 3^o`. Without the
carry bound there is no reason for it to be `O(3^d)`, and the bound would be
worthless (`gcd ≤ μ_j+1` is free).

**Sharpness.** The split form gives, for the aligned family (`o/d = 2/3`),
`≍ d·(8ln3 + 4ln2)/3 = 3.854 d` against `4d·ln3 = 4.394 d`, about 12% better.
Both are verified as exact integer inequalities on 4,052 real wave-minimum
pairs, the split form strictly improving in all 4,052.

## 3. The second moment

> **Theorem M4 (exact weighted Cauchy–Schwarz).** For a finite collection `J` of
> waves put `S = Σ_{j∈J} ln rad(M_j)` and `m_p = #{j ∈ J : p | M_j}`. Then
> ```
>                                      S²
> ln rad(∏_{j∈J} M_j)  ≥  ───────────────────────────────────────── ,
>                          S + 2·Σ_{i<j} ln rad gcd(M_i, M_j)
> ```
> with the **radical** of the gcd in the denominator; replacing it by
> `ln gcd(M_i,M_j)` is weaker but valid.

*Proof.* `S = Σ_p m_p ln p`, and Cauchy–Schwarz with weights `ln p` gives
`S² ≤ (Σ_p m_p² ln p)(Σ_{p∈U} ln p)` where `U = ⋃_j supp(M_j)`. The second
moment splits **exactly**:

```
Σ_p m_p² ln p  =  Σ_p m_p ln p + Σ_p m_p(m_p−1) ln p
               =  S + 2·Σ_{i<j} ln rad gcd(M_i, M_j),
```

because `m_p(m_p−1)` counts ordered pairs and `Σ_{p | M_i, M_j} ln p` is exactly
`ln rad gcd(M_i,M_j)`. ∎

The radical form is the strongest version: it is an identity, not an estimate.

> **Theorem M5 (abc gives the numerator).** Assume abc. Then
> `ln rad(M_i) ≥ (1−ε)·ln(μ_i+1) − O_ε(1)`.

*Proof.* `3(μ_i+1) − (3μ_i+1) = 2`; halving gives the **consecutive** pair
`x_1` and `x_1 + 1 = 3(μ_i+1)/2 = 3·2^{k−1}u`, which are coprime. Applying abc
to `1 + x_1 = x_1+1`, and noting `gcd(x_1, u) = gcd(−1,u) = 1`,

```
ln(μ_i+1) + ln(3/2) = ln(x_1+1) ≤ (1+ε)[ln rad x_1 + ln rad u + O(1)] + O_ε(1),
```

while `rad(M_i)` contains `2`, `rad(u)` and `rad(x_1)`, which are pairwise
coprime. So `ln rad(M_i) ≥ ln(μ_i+1)/(1+ε) − O_ε(1)`. ∎

## 4. The resulting sufficient condition

Write `H_i = ln(μ_i+1)` and let `d_{ij}` be the half-step separation. For
eligible collections `J(X)` — every `I_j ≤ X` — with minimum heights tending to
infinity:

> **Theorem M6 (conditional on abc).**
> ```
>                     (Σ_{i∈J} H_i)²
> δ_T  ≥  limsup_X  ───────────────────────────────────────────────── .
>                    X·[ Σ_i H_i + 8ln3·Σ_{i<j}(d_{ij} + 2) ]
> ```
> In particular, if that limsup is positive then `δ_T > 0`.

*Proof.* `U = ⋃_{j∈J} supp(M_j) ⊆ U(X)` since `supp(M_j) ⊆ P_j` and `I_j ≤ X`.
`t ↦ t²/(t+Q)` is increasing, so M4 and M5 may be combined by substituting the
lower bound for `S`; M3 bounds the denominator's pair sum by
`4ln3·Σ_{i<j}(d_{ij}+2)`, doubled. Finally, by the **additive** Chebyshev
estimate of [`DENSITY_REFINEMENTS.md`](DENSITY_REFINEMENTS.md) §8 —
`0 ≤ |S|ln X − Σ_{p∈S}ln p ≤ π(X)ln X − θ(X) = o(X)` uniformly in the set —

```
Σ_{p∈U(X)} ln p = (|U(X)|/π(X))·X + o(X),
```

so dividing by `X` and letting `ε ↓ 0` gives the claim. ∎

## 5. The regime that would work, and the aligned family

Suppose `m` selected waves have comparable log heights `H` and lie within `D`
half-steps of one another. Then `Σ H_i ≍ mH` and
`Σ_{i<j}(d_{ij}+2) ≤ \binom{m}{2}(D+2) ≍ m²D/2`, so M6's numerator over
denominator is

```
         m H²
   ≍  ───────────── ,          i.e.  δ_T ≳ 1/(1 + 4ln3·mD/H)  when X ≍ mH.
       X(H + mD)
```

**So the regime `mD = O(H)` with `X = O(mH)` does give positive density.** With
`mD = αH` the bound is `δ_T ≥ 1/(1 + 4ln3·α) > 0` for every fixed `α > 0`.

**The aligned two-block family at the natural scale.** Blocks give `H ≍ j`
(log height of block `j`, `ln ρ = ln(81/64)` per block) and `m` consecutive
blocks span `D = 6m` half-steps, so `mD = 6m²`. Setting `6m² = αH`:

```
m ≍ √(αH/6),     D ≍ 6m,     X ≍ mH ≍ H^{3/2}√(α/6),
```

which at `α = 6` is exactly the prompt's `H ≍ j`, `m ≍ √j`, `D ≍ √j`,
`X ≍ j^{3/2}`. The scaling is self-consistent, and the conclusion would be
`δ_T ≥ 1/(1+4ln3·α) > 0`, contradicting `δ_T = 0` and hence **excluding every
infinite aligned seed**.

**Is it excluded by what we already know? No.** R3 of
[`DENSITY_REFINEMENTS.md`](DENSITY_REFINEMENTS.md) states
`V_q(X) ≪ X(1+ln(q/X))` only for `3 ≤ X ≤ q`. Here `q ≍ j` blocks and
`X ≍ j^{3/2} ≫ q`, so R3 is **silent**, and the trivial bound `V_q ≤ q` is all
that applies. The harmonic ledger is also silent: `m` selected states of log
height `≍ j`, all `X`-smooth with `X ≍ j^{3/2}`, over a window of cost
`W = O(D) = O(√j)`, give only `r ≳ m = √j`, whereas `π(X) ≍ j^{3/2}/ln j`. **No
result in this repository or in the sources checked excludes the collection.**

**What obtaining it requires.** Eligibility at `X ≍ H^{3/2}` means every prime
generated by the wave is at most `≍ (ln n)^{3/2}` for states `n ≈ e^H`. So the
hypothesis is:

> **(Open smoothness problem.)** Are there infinitely many windows of `≍ √H`
> *consecutive* aligned blocks all of whose wave states are
> `O(H^{3/2})`-smooth, `H` being the log height?

This is a genuine, sharply posed new problem, and it is **strictly weaker** than
what the previous route needed (positive frequency at the far smaller `(ln N)^{3/2}`
cutoff, which R3 refutes for this family). We emphasise what we are **not**
claiming: nothing here produces such a window, and no heuristic about typical
factorisation is used or permitted — the question is open, not "probably false".

## 6. Why there is no unconditional version yet

abc enters at exactly one place, M5: it converts *size* into *radical*. Remove
it and the only available lower bound on an aggregate radical over a short
window is the harmonic ledger of
[`DENSITY_REFINEMENTS.md`](DENSITY_REFINEMENTS.md) (III), which caps at
`ln X/lnln X` — the ceiling identified in that file's §9. So:

> **The first missing inequality, unconditionally:** a lower bound of the shape
> `Σ_{j∈J} ln rad(M_j) ≫ Σ_{j∈J} H_j` for a collection of waves in a short
> window, without abc. Nothing weaker than a radical lower bound of *linear*
> order in the heights will drive M4, because M4's numerator is quadratic in `S`
> and its denominator is linear.

A proved partial substitute would already be of independent interest: it is a
statement about radicals of products of shifted geometric progressions, and the
literature searched (§ What is whose) gives lcm *lower* bounds for binary
recurrences but no radical lower bound of this shape.

## 7. Verification

[`../verification/scripts/audit_multiwave.py`](../verification/scripts/audit_multiwave.py),
**127,741 assertions**, exact integers and `Fraction`s; every inequality is
cleared of logarithms first.

| Checked | Assertions |
|---|---|
| Part A — the single-wave identities, lcm divisibility, orders, LTE, cyclotomic, both lcm selection bounds, the majorant inequality, the constants | 19,289 |
| M1 `0 ≤ C ≤ 2^{d−o}(3^o−2^o)`, and (1) itself | 16,208 |
| M2 divisibility, all four `(a,b)` | 16,208 |
| M2 non-vanishing, all four `(a,b)` | 16,208 |
| the intervening even step `o < d`, and `d > k_i` | 8,104 |
| M3: `gcd(M_i,M_j)` divides the product of the four gcds; `≤ 3^{4(d+2)}`; the split form and its strict improvement; the `|E|` bounds | 48,624 |
| M4 Cauchy–Schwarz and the exact second-moment identity with radical gcds | 248 |
| `supp(M_i) ⊆ P_i`; the M5 coprime consecutive pair | 2,852 |
| **total** | **127,741** |

4,052 distinct pairs of **genuine wave minima** were used, from 207 seeds.

**These are finite checks of identities and of the finite inequalities inside
which the limits are taken. Nothing computational bears on M5, M6 or §5, which
are conditional on abc, nor on any asymptotic claim.**

## What is whose

* **Verger-Gaugry**, *UDT* **21** (2026) 1–9, §1 and §3: the setting and the
  density (3.0.1).
* **abc**, assumed in M5, M6 and §5 and nowhere else, in the form
  `c ≤ K_ε rad(abc)^{1+ε}`. No quantitative constant is used; **no published
  proof of abc is relied on, and the December 2026 OpenAI manuscripts are not
  treated as established.**
* **Provenance.** The pairwise identity of M2, the `4(d+2)ln3` form of M3, the
  second-moment inequality M4 with the `ln gcd` denominator, M5 and the
  sufficient condition M6 come from a private working note of 12 December 2026
  **drafted by ChatGPT** in the repository owner's ongoing research
  collaboration, supplied for independent audit. The note makes no priority
  claim. **No priority is asserted for the repository owner or for any AI
  system.** Any eventual manuscript will disclose AI assistance; the authorship
  decision is the owner's and is not made here.
* **This audit adds** the proofs of M1 and of M2's non-vanishing in all four
  cases (including the two that need the intervening even step); the observation
  that M3 depends on M1 and is otherwise vacuous; the sharper split form of M3
  and its measured 12% gain on the aligned family; the **radical-gcd** form of
  M4 as an exact identity; the verification of M6's quantifiers against the
  corrected additive Chebyshev estimate; the computation `δ_T ≥ 1/(1+4ln3·α)`
  and the self-consistency of the aligned scaling; the observation that R3 and
  the harmonic ledger are both **silent** at `X ≫ q`, so the collection is not
  excluded; the statement of the open smoothness problem; the warning about the
  wrong wave-minimum test; and §6.
* **Prior art searched, 12 December 2026** — see
  [`SINGLE_WAVE_PRIME_BOUNDS.md`](SINGLE_WAVE_PRIME_BOUNDS.md). For this file
  specifically: Bousla, *On the least common multiple of binary linear
  recurrence sequences* (arXiv:2011.03858) and the thesis (arXiv:2012.05828)
  give lcm **lower** bounds for binary recurrences, not radical lower bounds for
  products of shifted geometric progressions; nothing located states M1–M6.
  **A negative search is not a priority claim.**
