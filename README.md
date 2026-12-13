# Collatz conjectures and open problems

A reader-facing index of conjectures and open problems stated in the Collatz
literature. For each one: the author's exact question in plain language, its
current status with a date and a source, any proof or progress report, who
supplied each argument, and a single command that reproduces every
computation.

This repository makes **no claim about the Collatz conjecture itself**.

## Index

| Source | Conjecture | Question in plain language | Status | Status date / source | Result | Verification |
|---|---|---|---|---|---|---|
| Verger-Gaugry, *UDT* **21** (2026) 1–9 — [doi](https://doi.org/10.66833/udt-2026-0001), [arXiv v1](https://arxiv.org/abs/2611.14569v1) | **3.2** | Can a divergent trajectory generate only finitely many primes from its wave-minima? | **Proved in prior work; independently rederived here** | 20 Nov 2026 — rStation Paper 138 v1 (13 Nov 2026), paragraphs after Cor. 6 / eq. (33) | [proof](papers/verger-gaugry-2026-udt/conjecture-3.2/proof.pdf) | [scripts + logs](papers/verger-gaugry-2026-udt/verification) |
| Verger-Gaugry, *UDT* **21** (2026) 1–9 | **3.1** | Does density zero force a trajectory to be finite or to end in a cycle? | **Open in the sources checked** — with a proved restriction on any counterexample, sharpened 12 Dec 2026 | 12 Dec 2026 — posed in the source; Paper 138 v1 states it does not resolve it; no later source located that resolves it | [refinements](papers/verger-gaugry-2026-udt/conjecture-3.1/DENSITY_REFINEMENTS.md) · [progress report](papers/verger-gaugry-2026-udt/conjecture-3.1/PROGRESS.md) · [corollary](papers/verger-gaugry-2026-udt/conjecture-3.1/corollary.pdf) | [scripts + logs](papers/verger-gaugry-2026-udt/verification) |

A counterexample to 3.1 would have to be a divergent orbit in which, for every
constant `C`, essentially all ascending steps — and at least 41.5% of all
steps — sit in waves generating a prime larger than `C(log N)^{3/2}`. Without
any hypothesis on the density, at least **36.22%** of all transitions of any
divergent orbit must be ascending steps in waves generating a prime above
`(log N)^{3/2}`, and the number of distinct visible primes satisfies
`|U(X)| ≥ (0.2066938468… + o(1))·ln X/lnln X`
([refinements](papers/verger-gaugry-2026-udt/conjecture-3.1/DENSITY_REFINEMENTS.md),
12 Dec 2026; the earlier figure was 1.78%, in the
[corollary](papers/verger-gaugry-2026-udt/conjecture-3.1/corollary.pdf), 9 pp).
For a seed that follows the aligned two-block family `A = 111100`,
`B = 111010` forever — whether one exists is open — the proportion of waves
above the cutoff tends to **1** and at least **50%** of all transitions ascend
in such waves, again with no hypothesis on the density; the corollary's
density-free figures were 10.27% and 20.55%.

A single wave of height `k` generates more than `k/2` distinct primes — at
least `(0.502391165410617… − o(1))k` — and its outputs have multiplicative rank
at least `(0.393833667648457… − o(1))k`, improving the `0.365211…` that rStation
Paper 161's Theorem 1 gives directly
([single-wave bounds](papers/verger-gaugry-2026-udt/conjecture-3.1/SINGLE_WAVE_PRIME_BOUNDS.md)).
Across waves, the prime supports of two wave minima `d` half-steps apart overlap
in at most `4(d+2)log 3`, which feeds a second-moment count of their union
([multi-wave reuse](papers/verger-gaugry-2026-udt/conjecture-3.1/MULTI_WAVE_PRIME_REUSE.md)).

None of this bounds the density from below, and Conjecture 3.1 remains open:
`δ_T > 0` needs `|U(X)|` of order `π(X) ~ X/log X`, and every unconditional
bound above is logarithmic in `X` or counts edges, waves or per-wave primes
rather than distinct primes across the trajectory. **Assuming abc**, the
multi-wave count does reduce the problem to a sharply posed smoothness question
— one short window of `≍√H` simultaneously eligible waves, infinitely often —
which is strictly weaker than the positive-frequency condition it replaces but
is not known to hold.

Conjecture 3.2 was settled in prior work: the first-step argument in the
paragraphs immediately following Corollary 6 (equation (33)) of
[rStation Paper 138](https://rstation.ai/problems/collatz/papers/138) v1,
13 November 2026, which makes both terms of `3(μ+1)/2 − (3μ+1)/2 = 1` into
S-units. The proof shipped here,
[`conjecture-3.2/proof.pdf`](papers/verger-gaugry-2026-udt/conjecture-3.2/proof.pdf),
is an **independent presentation of that same first step**, written with
Størmer's theorem (in Lehmer's effective form) in place of the two-variable
unit-equation theorem. It claims no priority.

Paper entry: [`papers/verger-gaugry-2026-udt/`](papers/verger-gaugry-2026-udt/) ·
Bibliography: [`BIBLIOGRAPHY.md`](papers/verger-gaugry-2026-udt/BIBLIOGRAPHY.md)

### The two PDFs and the verification package

| | |
|---|---|
| Conjecture 3.2, proof | [`conjecture-3.2/proof.pdf`](papers/verger-gaugry-2026-udt/conjecture-3.2/proof.pdf) ([TeX](papers/verger-gaugry-2026-udt/conjecture-3.2/proof.tex)) |
| Conjecture 3.1, corollary | [`conjecture-3.1/corollary.pdf`](papers/verger-gaugry-2026-udt/conjecture-3.1/corollary.pdf) ([TeX](papers/verger-gaugry-2026-udt/conjecture-3.1/corollary.tex)) |
| Conjecture 3.1, progress report | [`conjecture-3.1/PROGRESS.md`](papers/verger-gaugry-2026-udt/conjecture-3.1/PROGRESS.md) |
| Verification package | [`verification/`](papers/verger-gaugry-2026-udt/verification) — [scripts](papers/verger-gaugry-2026-udt/verification/scripts), [reference logs](papers/verger-gaugry-2026-udt/verification/logs) |

Reproduce every computation from a clean checkout with one command (Python 3
standard library only, no network, 20 s measured):

```bash
bash papers/verger-gaugry-2026-udt/verification/run_all.sh
```

It rewrites the reference logs in place; they are committed, so `git diff`
after a run shows whether your machine reproduced them.

## How to use this repository

* **Pick a paper** from the table, then open its directory. The paper entry
  restates the definitions as the source gives them and flags the places where
  they are easy to misread.
* **Read the question** in the author's own numbering. Conjecture numbers are
  checked against the published version, and the version read is recorded.
* **See who supplied what.** Every entry carries three lists: what the
  literature establishes, what was independently checked here, and what the
  entry contributes. Prior work is credited at the point where the argument
  appears.
* **Reproduce.** One command per paper directory, given above and in each
  paper README, with the reference logs committed for comparison.

## Status vocabulary

| Status | Meaning |
|---|---|
| open in the sources checked | no resolution found in the sources listed, on the date given |
| proved here | the argument in this repository is, as far as the sources checked show, the first |
| proved in prior work; independently rederived here | someone else settled it; we verified and present it, with credit |
| partial | a conditional result, or a proof of a special case |
| refuted | a counterexample, with its verification |

A status is only as good as its date and its source, so both are recorded in
every row. Contributors should update the row rather than start a new one.

## Adding an entry

Copy [`TEMPLATE.md`](TEMPLATE.md) and follow its house rules: verified DOIs or
versioned URLs beside each source; truncated counts and finite observations
labelled in the generated output; different maps kept distinct; and withdrawn
claims corrected in place, with a reason and a date.

## Licensing

Original **verification code** (`verification/scripts/*.py`, `run_all.sh`) is
[MIT](LICENSE-MIT). Original **exposition** — the Markdown documents and the
TeX sources and PDFs under `papers/*/conjecture-*/` — is
[CC BY 4.0](LICENSE-CC-BY-4.0). Attribute as *Elias De Jesús, “Collatz
conjectures and open problems”, 2026*, with a link to this repository.

**No licence here covers other authors' work.** The conjectures, their
numbering, the wave terminology and the imported theorems belong to the cited
papers, which are linked in [`LICENSING.md`](LICENSING.md) and in each
bibliography. That file carries the full third-party notices.
