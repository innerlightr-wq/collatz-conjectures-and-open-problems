# Entry template

Copy this file to `papers/<author>-<year>-<venue>/README.md` and fill it in.
One directory per source paper; one subdirectory per conjecture.

```
papers/<author>-<year>-<venue>/
  README.md              <- this template, filled in
  BIBLIOGRAPHY.md        <- one table, every item with its identifier and how it was verified
  conjecture-<n>/        <- one per conjecture: proof.tex + proof.pdf, or PROGRESS.md
  verification/
    scripts/             <- standard-library scripts, no network
    logs/                <- one reference log per script
    run_all.sh           <- the single documented command
```

## Required sections

1. **Source.** Full reference, verified DOI or versioned URL, and the date the
   version was checked. Say explicitly which version you read.
2. **Setting.** The definitions as the paper states them, with any point that
   is easy to misread called out (for example, which objects are *excluded*
   from a defined set, or whether a limit is a limsup).
3. **The table.** One row per conjecture:

   | Conjecture | Question in plain language | Status | Status date / source | Result | Verification |

   Status values: **open in the sources checked** · **proved here** ·
   **proved in prior work; independently rederived here** · **refuted** ·
   **partial**. Always record the date and the source of the status, so a
   later contributor can update the row rather than re-derive it.
4. **What is whose.** Three explicit lists: what the literature establishes,
   what was independently checked here, and what this entry contributes.
   Credit prior work at the point where the argument appears, not only in the
   bibliography.
5. **Reproducing.** The single command, its runtime, and where the logs land.

## House rules

* A missing DOI never blocks an entry: record author, title, version, date and
  a stable URL, and say that no DOI was located.
* Never infer a public record from a local filename.
* Label every truncated count and every finite observation **in the generated
  output**, not only in prose.
* Keep different maps distinct (half-step versus odd-only) and state the
  dictionary when both appear.
* If an earlier claim in this repository turns out to be wrong, withdraw it in
  place, with the reason and the date.
