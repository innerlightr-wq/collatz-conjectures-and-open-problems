# Conjecture 3.1 (density) — progress report

**Status: open in the sources checked** (status date 20 November 2026;
sources: Verger-Gaugry, UDT 21 (2026) 1–9, doi:10.66833/udt-2026-0001 and
arXiv:2611.14569v1 — only v1 exists; rStation Paper 138 v1, 13 Nov 2026, which
states explicitly that it "does not resolve the prime-density conjecture").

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
fies the whole wave.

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
waves would have to be written first. EOC Revision 9 §12.1 was not available
in this run; if it contains a lemma about a fixed orbit's selected states, it
should be cited at Step 3 with its exact hypotheses.
