# Verger-Gaugry (2026): *Divergent trajectories in the 3x+1 problem and a S-units equation*

**Source.** Uniform Distribution Theory **21** (2026), no. 1, 1–9,
[doi:10.66833/udt-2026-0001](https://doi.org/10.66833/udt-2026-0001);
preprint [arXiv:2611.14569v1](https://arxiv.org/abs/2611.14569v1)
(checked 20 Nov 2026: **v1 only**). Bibliography: [`BIBLIOGRAPHY.md`](BIBLIOGRAPHY.md).

**Setting** (definitions from §1 of the paper, density from §3). The
half-step map `T(n) = n/2` (n even), `(3n+1)/2` (n odd). A
*local minimum* is `n` itself or an iterate with `T^(j-1) > T^(j) < T^(j+1)`;
a *wave of height k ≥ 2* with minimum μ is `(μ, T(μ), …, T^(k)(μ))` with the
intermediate iterates odd and `T^(k)(μ)` even; a *ripple* is a minimum whose
successor is already even. The primes **generated** by a wave-minimum are

> `Prm(μ) = primes(μ+1) ∪ ⋃_{s=1..k} primes(T^(s)(μ)) ∪ {3}`,

so — checked against the paper — the primes of **μ itself are not included**,
and the terminal even state **is**. The density of a trajectory is
`δ_T = limsup_X (1/π(X)) · #⋃_{j : I_j ≤ X} Prm(μ_j)` with `I_j = max Prm(μ_j)`
(equation (3.0.1); it is a **limsup**, and the cutoff is on the whole wave).

| Conjecture | Question in plain language | Status | Status date / source | Result | Verification |
|---|---|---|---|---|---|
| **3.2** | Can a divergent trajectory generate only finitely many primes from its wave-minima? | **No — proved in prior work; independently rederived here** | 20 Nov 2026 — rStation Paper 138 v1 (13 Nov 2026), paragraphs after Cor. 6 / eq. (33) | [`conjecture-3.2/proof.pdf`](conjecture-3.2/proof.pdf) | [`verification/`](verification/) — `waves.py`, 9985 assertions |
| **3.1** | Does density zero force the trajectory to be finite or eventually cyclic? | **Open in the sources checked** — with a proved restriction on any counterexample, sharpened 12 Dec 2026 | 12 Dec 2026 — VG (UDT/arXiv v1) poses it; P138 v1 states it does not resolve it; nothing located since resolves it | [`conjecture-3.1/DENSITY_REFINEMENTS.md`](conjecture-3.1/DENSITY_REFINEMENTS.md), [`conjecture-3.1/SINGLE_WAVE_PRIME_BOUNDS.md`](conjecture-3.1/SINGLE_WAVE_PRIME_BOUNDS.md), [`conjecture-3.1/MULTI_WAVE_PRIME_REUSE.md`](conjecture-3.1/MULTI_WAVE_PRIME_REUSE.md), [`conjecture-3.1/PROGRESS.md`](conjecture-3.1/PROGRESS.md), [`conjecture-3.1/corollary.pdf`](conjecture-3.1/corollary.pdf) | [`verification/`](verification/) — `selection.py` 159 + `twoblock.py` 3310 + `audit_density.py` 606,899 + `audit_multiwave.py` 127,741 assertions |

## What is whose

* **The literature establishes:** Theorem 1.2 of **VG** (height `= v₂(μ+1)`,
  infinitely many waves, and infinitude of the generated primes *under a
  uniform height bound*); and **P138** settles Conjecture 3.2 outright, in the
  paragraphs after its Corollary 6, by making both terms of
  `3(μ+1)/2 − (3μ+1)/2 = 1` S-units. P138 also proves the quantitative
  Corollary 6 and Theorem 2 used in the 3.1 report, including the
  ascending-step frequency `K_N ≥ (2−log₂3)(N−1) − O(log N)` of its
  equation (34).
* **We independently checked:** the paper's definitions, conjecture numbering
  and the limsup in (3.0.1); the identities `k = v₂(μ+1)` and
  `T^(r)(μ)+1 = 3^r(μ+1)/2^r`; the worked example (trajectory of 19); both
  smoothness claims at every wave position; the containment
  `supp A(N,X) ⊆ U(X)`; both halves of P138's equation (34) on finite
  orbits; the complete generated prime set of the wave `7→11→17→26`; the
  aligned two-block block/wave structure, replayed through the raw shortcut
  map and independently through both block maps; the all-waves CRT control on
  all 30 words of length ≤ 4; and the corrected smooth-pair census.
* **This entry contributes:** the Størmer presentation of the 3.2 proof
  written out in full; a self-contained finite occupation bound (weaker than
  P138's — no strengthening is claimed); for 3.1, the proved implication from
  the two simultaneous estimates, the statement of the first open inequality,
  the many-seed CRT control, the withdrawal of an earlier smooth-pair
  "obstruction" that the literature contradicts, and — new on 20 Nov 2026 —
  the corollary [`conjecture-3.1/corollary.pdf`](conjecture-3.1/corollary.pdf)
  (9 pp) restricting any counterexample to 3.1 — including the unconditional
  1.78% fraction that needs no hypothesis on the density, and §5, the
  specialization to the aligned two-block family of
  [doi:10.5281/zenodo.24384828](https://doi.org/10.5281/zenodo.24384828)
  (10.27% of transitions and 20.55% of waves above the cutoff, unconditionally
  on the density) — deduced from VG's definition
  together with P138's estimates (no priority claimed), with the
  mathematical versus prefix-only wave classification separated by an exact
  regression.

## Reproducing

From a clean checkout, one command, Python 3 standard library only. Measured
here: 21 s wall clock in total (`waves.py` 0.4 s, `selection.py` 0.1 s,
`twoblock.py` 0.1 s, `smoothpairs.py 10000000` 19 s), peak RSS 393 MiB in the
last of these and under 51 MiB in the others:

```bash
bash papers/verger-gaugry-2026-udt/verification/run_all.sh
```

Outputs are written to `verification/logs/`. Counts obtained by truncating a
search are **labelled as truncated in the output itself**, as are observations
made on finite (hence non-divergent) orbits.

## Licensing

Code MIT, exposition CC BY 4.0, third-party notices and the source papers in
[`../../LICENSING.md`](../../LICENSING.md). The conjectures and the imported
theorems belong to the cited authors.
