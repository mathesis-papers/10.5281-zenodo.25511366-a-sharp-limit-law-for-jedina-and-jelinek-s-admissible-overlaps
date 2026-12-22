# A sharp limit law for Jediná and Jelínek’s admissible overlaps

**Authors:** Haobo Ma, Wenlin Zhang

We answer the overlap questions of Jediná and Jelínek (arXiv:2612.14788v1, §5, p. 16) by partitioning permutations at their first further admissible overlap. For every fixed finite set X of nonnegative integers containing 0 and 1, the probability that a uniform permutation of size n has overlap set X ∪ {n} tends to an explicitly computable series. For the entire distribution of overlaps below n, the total variation error is 1/n + O(n⁻²). The limit for X is positive precisely when X itself occurs as an overlap set. For X = {0,1} the limit is approximately 0.42721862.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25511367](https://doi.org/10.5281/zenodo.25511367)
- Concept DOI: [https://doi.org/10.5281/zenodo.25511366](https://doi.org/10.5281/zenodo.25511366)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [jedina-jelinek-2026-admissible-overlap-probabilities](https://mathesis-omega-research.apps.chrono-ai.fun/papers/jedina-jelinek-2026-admissible-overlap-probabilities?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). A sharp limit law for Jediná and Jelínek’s admissible overlaps. Mathesis, version 2. https://doi.org/10.5281/zenodo.25511367

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/1dfcacd008602c26040f1c4eea932550c5b7fc3e/D5/S3/Combinatorics/Permutation/JedinaJelinekAdmissibleOverlaps.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/1dfcacd008602c26040f1c4eea932550c5b7fc3e/D5/S3/Combinatorics/Permutation/JedinaJelinekAdmissibleOverlaps.lean) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/1dfcacd008602c26040f1c4eea932550c5b7fc3e/D5/S3/Combinatorics/Permutation/JedinaJelinekAdmissibleOverlaps.lean) | No public receipt |
| Theorem (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/1dfcacd008602c26040f1c4eea932550c5b7fc3e/D5/S3/Combinatorics/Permutation/JedinaJelinekAdmissibleOverlaps.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
