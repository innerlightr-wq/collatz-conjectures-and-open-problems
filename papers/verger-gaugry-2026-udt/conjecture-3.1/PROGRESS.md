# Conjecture 3.1 (density) — progress report

> **Read [`DENSITY_REFINEMENTS.md`](DENSITY_REFINEMENTS.md),
> [`SINGLE_WAVE_PRIME_BOUNDS.md`](SINGLE_WAVE_PRIME_BOUNDS.md) and
> [`MULTI_WAVE_PRIME_REUSE.md`](MULTI_WAVE_PRIME_REUSE.md) first (12 December
> 2026).** It supersedes the `1.78%`, `10.27%` and `20.55%` figures below,
> adds an unconditional lower bound on the number of visible primes, and records
> a same-orbit reduction of Conjecture 3.1 and a conditional abc criterion.
> Conjecture 3.1 is still **open**; the superseded derivations are kept here as
> the historical record.

**Status: open in the sources checked** (status date 20 November 2026;
sources: Verger-Gaugry, UDT 21 (2026) 1–9, doi:10.66833/udt-2026-0001 and
arXiv:2611.14569v1 — only v1 exists; rStation Paper 138 v1, 13 Nov 2026, which
states explicitly that it "does not resolve the prime-density conjecture").

**New in this revision (20 Nov 2026).** A citable corollary with a full proof
is now in [`corollary.pdf`](corollary.pdf) (source
[`corollary.tex`](corollary.tex)): it describes what any counterexample to
Conjecture 3.1 would have to do. The conjecture itself remains **open in the
sources checked**; the corollary assumes a divergent orbit of density zero and
derives restrictions on it. See "The corollary" below.

## The statement, with the cutoff read carefully

For one trajectory put `I_j = max Prm(μ_j)`, `U(X) = ⋃_{j : I_j ≤ X} Prm(μ_j)`
and `δ = limsup_X |U(X)|/π(X)`. Conjecture 3.1 asserts that `δ = 0` forces the
trajectory to be finite or to end in a cycle.

Note the cutoff is on the **wave**, not on the prime: a small prime sitting in
a wave whose largest generated prime exceeds `X` does **not** count through
that wave at level `X`. This is what makes `U(X)` grow slowly in the control
of §4.

## Unconditional

**(U1) |U(X)| → ∞.** The union over all waves is infinite (Conjecture 3.2, see
`../conjecture-3.2/proof.pdf`), and each of its primes lies in some `Prm(μ_j)`
with `I_j` finite, hence in `U(X)` for every `X ≥ I_j`.

**(U2) H(X) is finite.** Let `H(X)` be the total height of the eligible waves.
By Corollary 1 of the 3.2 note applied with `S = U(X)` and `|U(X)| ≤ π(X)`,
`H(X) ≤ 2^{8(2π(X)+1)}`.

## The focused attempt

Work on the first `N` odd states of a hypothetical divergent orbit. Let
`A(N,X)` be the set of successors of exponent-one transitions whose **entire
containing wave** satisfies `I_j ≤ X`.

**Dictionary (the two maps kept distinct).** In the odd-only map
`q ↦ (3q+1)/2^e`, `e = v₂(3q+1)`, a transition has `e = 1` exactly when
`T(q) = (3q+1)/2` is again odd — that is, exactly when the half-step orbit
stays inside a wave. So the successors of exponent-one transitions are
precisely the states `T^s(μ)` with `1 ≤ s ≤ k−1` of a wave of height `k`; a
ripple contributes none.

**Step 1 — containment (proved).** Every element of `A(N,X)` is an entry
`T^s(μ)`, `1 ≤ s ≤ k−1`, of a wave with `I_j ≤ X`, so its prime factors lie in
`Prm(μ) ⊆ U(X)`. Hence `supp A(N,X) ⊆ U(X)`, and in particular
`rank⟨A(N,X)⟩ ≤ |U(X)|`. Checked position by position on finite orbits:
`verification/scripts/selection.py`, 115/115.

*Finite-computation convention.* A wave whose terminal even state would fall
at or beyond index `N` is **discarded, not truncated**: its `Prm` set is not
yet determined, so it can be neither admitted nor excluded by the cutoff. The
script reports how many were dropped.

**Step 2 — the lower bound from Paper 138.** Its Theorem 2, in the form of its
equation (6), states: for a fixed odd source with arbitrarily long distinct
prefixes and any `A_N ⊆ B_N` with `|A_N| ≥ δN`,

> `liminf_N rank⟨A_N⟩ · log log N / (log N)^{3/2} ≥ 4√6 δ^{3/2} / (3√log(9/2))`.

Applying it to `A_N = A(N,X)` with `δ = η` gives, for `N` large,

> `|U(X)| ≥ rank⟨A(N,X)⟩ ≥ c η^{3/2} (log N)^{3/2} / log log N`, `c > 0` absolute.

The dependence on `η` is through `η^{3/2}`; the fixed seed enters only through
the `O_{q₀}(log N)` losses inside Paper 138 and through the requirement that
the prefixes be distinct, which holds on a divergent orbit.

**Step 3 — the sufficient condition.** Suppose there are `η > 0`, `C < ∞` and
sequences `N, X → ∞` with

* (i) `|A(N,X)| ≥ ηN`, and
* (ii) `π(X) ≤ C (log N)^{3/2} / log log N`.

Then `|U(X)|/π(X) ≥ cη^{3/2}/C > 0` along that sequence, so `δ > 0`. Every
divergent orbit would then have positive density, which is the contrapositive
of Conjecture 3.1. **This implication is proved**; what is missing is (i) and
(ii) simultaneously.

## The corollary: what a counterexample to 3.1 must do

Proved in [`corollary.pdf`](corollary.pdf). Fix a divergent positive orbit
`q_0, q_1, …` of the odd-only map, call an edge **ascending** when
`e_i = v_2(3q_i+1) = 1` (these are exactly the increasing edges, and exactly
the edges interior to a wave), and let `K_N` count the ascending edges among
the `N−1` edges with `0 ≤ i < N−1`. Fix `C > 0`, put
`X_N = C(log N)^{3/2}` and `g(N) = (log N)^{3/2}/log log N`, and let

> `L_N` = the number of ascending edges `i < N−1` whose **complete** containing
> wave satisfies `I_j = max Prm(μ_j) ≤ X_N`.

The classification is **mathematical**: the wave is identified by the
partition of the odd states into waves and ripples, and `I_j` is read off its
full generated prime set even when the wave ends after the observed prefix.
Every height is finite (`k = v_2(μ+1)`), so `I_j < ∞` always, and the minimum
of a counted wave always lies inside the prefix — what can fall outside is the
rest of the wave. A wave is **not** called "above the cutoff" merely because a
finite computation discarded it at the right-hand boundary.

**Quantitative form (no hypothesis on δ).** With `a_C = limsup_N L_N/N` and
`κ = 4√6/(3√log(9/2)) = 2.6630496862…`,

> `δ ≥ (3κ/(2C)) · a_C^{3/2}`.

The proof: if `L_N ≥ ηN` along a subsequence, the counted successors are
`|A_N| ≥ ηN` distinct states of `B_N` whose prime support lies in `U(X_N)`
(Step 1), so `rank⟨A_N⟩ ≤ |U(X_N)|`; Paper 138's equation (6) forces
`|U(X_N)| ≥ (κη^{3/2} − o(1)) g(N)`; the prime number theorem gives
`π(X_N) ~ (2C/3) g(N)`; divide, and let `η ↑ a_C`.

**Consequences when δ = 0** — that is, for any counterexample to Conjecture
3.1 — for **every** fixed `C > 0`:

1. `L_N = o(N)`;
2. `liminf K_N/N ≥ δ_* = 2 − log₂3 = 0.4150374992…`
   (Paper 138, equation (34) in the proof of its Corollary 6: if `K_N` of the
   `N−1` exponents are `1` the rest are `≥ 2`, so `2(N−1) − K_N ≤ T`, while
   telescoping gives `T ≤ (N−1)log₂3 + (log q_0 + H_{N−1}/3)/log 2` with
   `H_n` harmonic, hence `O_{q_0}(log N)`);
3. `(K_N − L_N)/K_N → 1`: among ascending steps, the proportion whose wave
   generates a prime `> X_N` tends to `1`;
4. `liminf (K_N − L_N)/(N−1) ≥ δ_* ≈ 41.5%` of **all** transitions.

**An unconditional fraction, for every prime density.** The hypothesis
`δ = 0` can be dropped entirely. The cutoff in (3.0.1) puts every element of
`U(X)` among the primes `≤ X`, so `|U(X)| ≤ π(X)` and `δ ∈ [0,1]` always.
Taking `C = 1` in the quantitative form, `1 ≥ δ ≥ (3κ/2)a_1^{3/2}` gives

> `a_1 ≤ (2/(3κ))^{2/3} = (log(9/2)/24)^{1/3} = 0.3972095190003476…`,

and `liminf (K_N − L_N)/(N−1) ≥ δ_* − a_1` yields, for **every** hypothetical
divergent positive orbit:

> `liminf (K_N − L_N)/(N−1) ≥ 2 − log₂3 − (log(9/2)/24)^{1/3}
> = 0.0178279802784963…`

In words: **at least 1.78% of all odd-to-odd transitions, in the lower limit,
are ascending transitions lying in waves that generate a prime above
`(log N)^{3/2}`** (natural logarithm, `C = 1`) — whatever the orbit's prime
density.

> **Superseded, 12 December 2026.** The constant `1.78%` is now improved to
> **`2 − log₂3 − w(2−log₂3)/24 = 36.22%`**, with `w(a) = ln3 + a·ln(3/2)`, by an
> argument that does not use Paper 138 equation (6) at all. See
> [`DENSITY_REFINEMENTS.md`](DENSITY_REFINEMENTS.md) §3. The derivation below is
> kept as the historical record of how the figure was first obtained, and its
> `(log(9/2)/24)^{1/3}` is still what the aligned-family figures of the section
> further down were computed from. The deduction uses Paper 138 twice: equation (34) for `δ_*` and
equation (6) for the bound on `a_1`. The 41.5% figure above stays tied to
`δ = 0`; 1.78% is what survives for every density.
([`corollary.pdf`](corollary.pdf), Remark 7.)

**Exactly what this counts.** `K_N − L_N` counts *edges*, not primes: indices
`i < N−1` with `e_i = 1` whose containing wave generates at least one prime
above the cutoff. The disqualifying prime may sit anywhere in that wave — in
`μ+1`, in any entry `T^s(μ)`, or in the terminal even state, possibly beyond
the prefix — and one prime may disqualify arbitrarily many waves; a single
wave of height `k` contributes all `k−1` of its ascending edges. Nothing here
asserts that many *distinct* large primes occur. Statements 3 and 4 are
limiting: they hold for every sufficiently long prefix, with the threshold
depending on `q_0`, `C` and the orbit.

**Attribution.** The deduction combines Verger-Gaugry's definition of the
generated prime set and the density (3.0.1) with Paper 138's Theorem 2 /
equation (6) and Corollary 6 / equation (34). No priority is claimed for it.

## The two cutoff readings, on one actual wave

The wave `7 → 11 → 17 → 26`: `μ = 7`, `k = v_2(8) = 3`, `11` and `17` odd,
`26` even, and

> `Prm(7) = primes(8) ∪ primes(11) ∪ primes(17) ∪ primes(26) ∪ {3}
> = {2, 3, 11, 13, 17}`, so `I = 17`.

Suppose only the odd prefix `(7, 11)` has been observed.

| cutoff | the successor 11 | the complete wave | counted in `L`? | prefix-only verifier |
|---|---|---|---|---|
| `X = 13` | `11 ≤ 13`, below the cutoff | `I = 17 > 13` | **no** | wave unfinished, discarded |
| `X = 17` | `11 ≤ 17` | `I = 17 ≤ 17` | **yes** | wave unfinished, discarded |

Being below the cutoff oneself is not sufficient, and a finite computation
cannot see the `X = 17` case at all. Both rows are exact regression checks in
`verification/scripts/selection.py`. The consequence: a prefix-only count is a
**lower** bound for `L_N`, so no computation here can confirm or refute
`L_N = o(N)` — and every computable orbit reaches 1 in any case.

## The first open inequality, in ordinary language

> On a divergent orbit, a fixed positive proportion of the first `N` odd
> states must sit inside waves **all of whose** generated primes are already
> below a bound `X` that is itself tiny — about `(log N)^{3/2}` — rather than
> growing with the states themselves.

The two demands pull against each other: (i) wants `X` large, so that whole
waves qualify; (ii) wants `X` almost logarithmically small. Paper 138's
Corollary 6 supplies the raw material for (i) — it counts **all** ascending
successors before the cutoff, at least `δ_*(N−1) − O(log N)` of them with
`δ_* = 2 − log₂3` — but those are counted **without** the requirement that the
whole containing wave be `X`-bounded. Applying it after the selection needs a
justification that is not available: the `I_j ≤ X` filter can in principle
delete almost all of them, since one large prime anywhere in a wave disquali-
fies the whole wave. The corollary above makes that gap precise rather than
closing it: under `δ = 0` the filter really does delete almost all of them,
for every fixed `C`.

## The aligned two-block family (a specialization)

Added 20 Nov 2026; proved in [`corollary.pdf`](corollary.pdf), §5. The
two-block note (De Jesús, *Least Realizers and Occupation in an Aligned
Two-Block Collatz Family*, [doi:10.5281/zenodo.24384828](https://doi.org/10.5281/zenodo.24384828))
studies the blocks `A = 111100` and `B = 111010` of the shortcut map, read
chronologically; by its Lemma 1.1 they occur exactly on `15` and `7 mod 64`,
where six steps act as `F_A(x) = (81x+65)/64` and `F_B(x) = (81x+73)/64`, and
by its Lemma 1.3 the realizers of a fixed `q`-letter word form one class
modulo `64^q`. **Whether any positive integer follows the family forever is
open in that note**; what follows is conditional on one such seed.

Fix such a seed. Both block maps have multiplier `ρ = 81/64 > 1` and positive
additive terms, so the boundaries exceed `ρ^q x_0` and the orbit is
**divergent** — which is what lets the general corollary apply. Both words end
in `0`, so every block ends on an even state and no wave straddles two blocks:
each block holds exactly one wave, of height `4` (`A`, no ripple) or `3` (`B`,
plus one ripple), and every ascending edge is internal to a wave. Hence, with
`N = 4q` odd states in the first `q` blocks and `n_A` of them `A` blocks,

> `K_N = 2q + n_A ∈ [N/2, 3N/4]`, and `2V_q(C) ≤ L_N ≤ 3V_q(C)`,

where `V_q(C)` counts the waves with `I_j ≤ X_N`. With `C = 1` and
`b = (log(9/2)/24)^{1/3} = 0.3972095190003476…` from Remark 7:

| exact bound | decimal | denominator |
|---|---|---|
| `liminf (K_N − L_N)/(N−1) ≥ 1/2 − b` | `0.1027904809996524…` ≥ **10.27%** | all `N−1` odd-to-odd transitions |
| `liminf (q − V_q(1))/q ≥ 1 − 2b` | `0.2055809619993048…` ≥ **20.55%** | the `q` complete waves (= blocks) |

> **Superseded, 12 December 2026.** Both figures are now density-free at the
> values they previously reached only under `δ = 0`: for any seed that follows
> the family forever, `V_q(X) ≪ X(1 + ln(q/X))`, hence `V_q(1) = o(q)` and the
> proportion of waves above the cutoff tends to **1**, while at least **50%** of
> all transitions ascend in such waves — with **no** hypothesis on the density.
> See [`DENSITY_REFINEMENTS.md`](DENSITY_REFINEMENTS.md) §5. The consequence for
> the sufficient condition of the last section is recorded there.

Both hold with **no hypothesis on the prime density**. If in addition the orbit
has density `δ = 0`, the general corollary gives `L_N = o(N)` for every fixed
`C`, hence `liminf (K_N − L_N)/(N−1) ≥ 1/2` — at least **half** of all
transitions are ascending inside above-cutoff waves — and `V_q(C) = o(q)`: a
proportion tending to one of the **waves themselves** generates a prime above
the cutoff. As always a single prime may recur in many waves, and may sit at
any position of a wave.

**The remaining estimate, in this family.** If for some fixed `C, η > 0` there
are infinitely many `q` with `V_q(C) ≥ ηq`, then `L_{4q}/(4q) ≥ η/2` there, so
the quantitative corollary gives `δ ≥ (3κ/2C)(η/2)^{3/2} > 0`. Proving that
for *every* positive integer following the aligned family forever would settle
Conjecture 3.1 within this family. It is a statement about one fixed seed, and
the next control says why finite-word evidence cannot supply it: every
prescribed word has realizers with **no** wave below any prescribed cutoff.

## Controls that any proposed argument must survive

**The many-seed CRT family (single-orbit requirement).** For primes `p > 3`
choose `0 < μ_p < 8p` with `μ_p ≡ 3 (mod 8)` and `3μ_p + 1 ≡ 0 (mod p)`. Then
`v₂(μ_p+1) = 2`, so the wave has height exactly 2; `p | T(μ_p)`, so `p` is
generated; and every entry is `< 18p`. Taking `p_i ≥ 2^i` and applying the
cutoff, only `O(log X)` of these waves are eligible and each contributes
`O(log p_i)` primes, so the visible support is `O((log X)²)` — measured
`|U(X)| = 20, 31, 34, 37` at `X = 10³…10⁶` against `π(X) = 168 … 78498`.
Infinitely many generated primes, density 0. These are **many seeds, not one
orbit**, so it is not a counterexample; it is the reason every step above is
stated for a fixed orbit, and the reason no argument that treats waves
individually can succeed.

**The changing-seed control (two-block family), in its all-waves form.** A
prescribed nonempty word `w ∈ {A,B}^q` fixes its realizers to the single class
`r_w mod 64^q` (two-block note, Lemma 1.3), so write them as
`x = r_w + 64^q t`. Iterating `64x_{j+1} = 81x_j + c_{w_j}` gives the exact
dependence on `t`:

> `x_j(t) = x_j(0) + 81^j · 64^{q−j} · t`,  `0 ≤ j ≤ q`.

Fix `X > 0` and choose **distinct** primes `p_0, …, p_{q−1} > max(X, 3)`.
Since `p_j ∤ 3·81^j·64^{q−j}`, the coefficient of `t` is invertible mod `p_j`,
so `3x_j(t) + 1 ≡ 0 (mod p_j)` fixes one residue of `t` mod `p_j`; CRT meets
all `q` conditions at once. For such a `t`, `p_j` is odd and divides
`3x_j + 1 = 2T(x_j)`, hence divides `T(x_j)` — the `s = 1` entry of the wave
of block `j` — so `p_j ∈ Prm(x_j)` and `I_j ≥ p_j > X` for **every** `j`.

> **However long the prescribed word and however high the cutoff, some positive
> seed realizes that exact word with `V_q = 0`: not one of its waves lies
> below the cutoff.**

**Quantifier:** the word is fixed and the **seed is chosen after `X`**. Nothing
is said about one seed as `q` grows — and that, one fixed seed with a prefix
growing and a cutoff moving with it, is exactly the open question. So no
finite-word computation can produce the estimate `V_q(C) ≥ ηq`; the
combinatorics of the family is compatible with its total failure at every
fixed length.

Checked in `verification/scripts/twoblock.py` for all 30 words of length
`≤ 4` (seeds up to `1.8 × 10^15`; membership in `Prm` is certified by
"`p` prime and `p` divides a wave entry", not by factoring), and in full — with
`Prm` computed by factorization — on the instance `17158351 = 207 + 4096·4189`,
which realizes `AB` with `101 | 25737527` in its first wave and
`103 | 32574059` in its second, so `V_2 = 0` at every cutoff up to `100`. The
earlier one-wave form of this control (a single large prime in the first wave
only) is the case `q = 1` of the same construction.

**The smooth-pair census is not an obstruction.** An earlier draft of this
work inferred from truncated counts that `log₂F(X)/π(X) → 0`, and read that as
an obstruction. **That inference is withdrawn.** The counts were truncated at
`n ≤ 10⁷`; the full `F(X)` is larger (at `X = 19`, 166 observed versus
`F(19) = 167`, the missing pair being `11859210 = 2·3⁴·5·11⁴`,
`11859211 = 7·13·19⁴`, now a regression check). More to the point, the
literature gives growth in the other direction: for each fixed `A > 1`,
positive lower density of simultaneous `n^{1/A}`-smooth neighbours yields
`F(X) ≥ c_A X^A` for large `X` (Hildebrand; Balog–Ruzsa; as cited at
Balog–Wooley, p. 268, doi:10.1017/S1446788700001750 — bibliographic record
verified, page content not inspected here). So `F(X)` outgrows every fixed
power of `X`, and `H(X) ≤ F(X)` says almost nothing about one orbit: the
binding constraint is that a single orbit must actually **visit** those pairs,
one state per step, not that they exist.

## Sources consulted and not used

`eoc-divergence` (`Divergence/Main.lean:30`): `divergent_iff_zeroConfined`
states `(∃ M, Odd M ∧ DivergentOrbit M) ↔ (∃ m, Odd m ∧ ZeroConfined m)` — an
**existence** equivalence between seeds, with no same-orbit, tail or
density-preservation content. Nothing in it applies to the density of a given
trajectory, and the dictionary between accelerated odd steps and half-step
waves would have to be written first.

**EOC Revision 9, §12.1 "External arithmetic"** (De Jesús, Zenodo
[10.5281/zenodo.23817297](https://doi.org/10.5281/zenodo.23817297), concept
[…20569293](https://doi.org/10.5281/zenodo.20569293), 37 pp.; the supplied
file is textually identical to the deposited one) — **inspected; it supplies
no lemma for Step 3, and here is exactly what it does say.** It is an
applicability audit of external arithmetic against the cleared-denominator
object `B_N(D,χ) = C_N + 3^N χ`, an `(N+1)`-term sum of `{2,3}`-units. Its
three findings:

* p-adic lower bounds for linear forms in logarithms bound *a product minus
  one*, never a sum of three or more terms; their constants are at best
  geometric in the number of logarithms; and at `p = 2` with 2 among the
  bases the hypotheses fail;
* quantitative results on S-unit equations bound the *number* of
  non-degenerate solutions, **not their size**, are ineffective beyond two
  variables, and explicit lower bounds for that count forbid any bound uniform
  in the number of variables;
* the p-adic Subspace Theorem applies formally and has the right shape, but is
  ineffective, with subspace count and height threshold depending on the
  dimension — here `N+1`.

Its conclusion: *"the number of additive terms grows with N, while the
available theorems are quantified 'for each fixed dimension' with constants
that provably blow up."*

Two consequences for this report. First, **the obvious alternative route to
3.1 is closed**: one cannot attack the density by writing a single
prefix-level S-unit equation covering many waves at once. §12.1 makes the
reason explicit, and discusses the present paper by name — Verger-Gaugry's
*"equation has three terms because it is attached to one wave rather than to
the whole prefix, which is exactly the dimension restriction the available
theorems need, and exactly what `B_N(D,χ)` does not satisfy."* That is why
every S-unit step in this entry is per-wave. Second, the limitation §12.1
identifies in the S-unit literature — bounds on the *number* of solutions
rather than their size — is not an objection to the occupation corollary of
the 3.2 note, which needs only a count: it counts distinct solutions and
converts that into a bound on `H`. The two uses differ, and §12.1's audit does
not touch this one.

The scope of this §12.1 discussion is the growing-dimension prefix expression
`B_N(D,χ)` and nothing else. In particular it has no bearing on the corollary
proved above, which introduces no S-unit equation at all: its arithmetic input
is per-wave by construction, and the step from the selection to `|U(X_N)|` is
linear algebra on prime-valuation vectors plus Paper 138's rank estimate.

Relatedly, §9.6 of the same revision (with Remark 6.2) records that
single-window lifetime and occupation are different functionals, witnessed by
one seed. `H(X)` here is an occupation-type functional, so no lifetime bound
may be substituted for it.

## The remaining sufficient condition

> For every hypothetical divergent orbit, it would suffice to find constants
> `C > 0` and `η > 0` and infinitely many `N` for which at least `ηN`
> ascending successors among the first `N` odd states lie in waves all of
> whose generated primes are at most `C(log N)^{3/2}`.

That single inequality gives `δ ≥ (3κ/(2C))η^{3/2} > 0` by the quantitative
corollary, so no divergent orbit could have density zero — which is
Conjecture 3.1.

The condition is a **time-frequency** statement about one orbit: how often, as
a proportion of its own steps, the orbit sits inside waves that are entirely
small-prime. The conjecture's own assertion is a **prime-density** statement:
how much of `π(X)` the generated set `U(X)` fills. These are different kinds of
quantity, and the corollary is exactly the exchange rate between them — a
positive time-frequency gives a positive prime-density. The time-frequency side
is what no available estimate supplies: Paper 138's Corollary 6 delivers the
ascending steps unconditionally, but nothing bounds from below how many of them
survive the whole-wave filter, because one large prime anywhere in a wave
disqualifies all of its edges at once.

So, in one line: **a counterexample to Conjecture 3.1 would have to be a
divergent orbit in which, for every constant `C`, essentially all ascending
steps — and at least 41.5% of all steps — sit in waves that generate a prime
larger than `C(log N)^{3/2}`.**
