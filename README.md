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
| Verger-Gaugry, *UDT* **21** (2026) 1–9 | **3.1** | Does density zero force a trajectory to be finite or to end in a cycle? | **Open in the sources checked** — with a proved restriction on any counterexample | 20 Nov 2026 — posed in the source; Paper 138 v1 states it does not resolve it | [progress report](papers/verger-gaugry-2026-udt/conjecture-3.1/PROGRESS.md) · [corollary](papers/verger-gaugry-2026-udt/conjecture-3.1/corollary.pdf) | [scripts + logs](papers/verger-gaugry-2026-udt/verification) |

A counterexample to 3.1 would have to be a divergent orbit in which, for every
constant `C`, essentially all ascending steps — and at least 41.5% of all
steps — sit in waves generating a prime larger than `C(log N)^{3/2}`
([corollary](papers/verger-gaugry-2026-udt/conjecture-3.1/corollary.pdf)).

Paper entry: [`papers/verger-gaugry-2026-udt/`](papers/verger-gaugry-2026-udt/) ·
Bibliography: [`BIBLIOGRAPHY.md`](papers/verger-gaugry-2026-udt/BIBLIOGRAPHY.md)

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
* **Reproduce.** Each paper directory has one command; see its README.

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

## Licence

Not yet set — to be chosen before publication. The verification scripts are
original to this repository; the mathematical statements belong to the cited
authors.
