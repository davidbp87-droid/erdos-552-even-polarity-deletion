# Novelty / priority check — 2026-12-29

Claim: for an orthogonal polarity graph of even order `q`, no deletion of
exactly `q + 1` vertices keeps minimum degree `≥ q` (so no induced
subgraph on `q²` vertices has `δ ≥ q`), and the unique deletion of
`q + 2` vertices keeping `δ ≥ q` is the absolute line plus nucleus.
Corollary: the missing Parsons case `f(q² − q) = q² + 1` for even `q`
(e.g. `f(56) = 65`, `f(240) = 257`) cannot be witnessed by an induced
subgraph of `ER(q)`. No new Ramsey value is claimed; #552 and its $100
asymptotic question remain open.

## Sources checked (2026-12-29, before computing and again before publishing)

- **OEIS A006672** (values of `R(C4,K1,n)`): b-file ends at `n = 38`
  (`38 45`), re-fetched 2026-12-29. Links include Boza
  arXiv:2409.12770, Parsons-era references, Radziszowski DS1 rev. 18.
  Nothing on polarity deletion obstructions.
- **Boza, arXiv:2409.12770** (source read): table gives `f(55) = 64`,
  `f(56) ≤ 65` (one-sided), `f(69) ≥ 78`; Parsons classes quoted there
  omit `n = q² − q` for even `q`. No deletion obstruction stated.
- **teorth Erdős problems list**: #552 open, $100 prize. Own repos
  `davidbp87-droid/erdos-*` listed with `gh` (517 repos): none for #552.
- **EPAD (erdosproblemaday.com) #552 submissions, Dec 2026**: Alcántara
  x9bmgn (exact family `n = (q−1)²+3`), Lopez 8ytp0n (polarity block
  deletions, asymptotic bounds), Beltrán exzh01 (exact values, loose
  values to `n ≤ 52`), Stolzberg joz06t (n = 146, 199 obstructions,
  odd q), cu9r5m (`R(C4,K1,52) = 60`; explicitly does not decide the
  64-vertex `δ ≥ 8` case), y6euv5 (`R(C4,K1,46) = 54`; `n = 44`
  undecided), 1rhdoe (two-line polarity deletion geometry, odd q —
  hypotheses impossible for even q by Baer). None states the even-order
  `q + 1`-deletion obstruction or the uniqueness above.
- **Zenodo / DataCite**: queries for Erdős #552 polarity/deletion
  (2026-12-29) returned Yu's upper-bound records, Jain
  (`R(C4,K1,39) = 46`), Stolzberg 25664087 (odd q), Russell 25671462
  (ex(q²+q, C4), deleting one absolute point). No record found stating
  this obstruction. One earlier DataCite query timed out; a negative
  search is not a priority proof.
- **Web search** for the exact statement (absolute points, nucleus,
  minimum degree, induced subgraph, `q² − 1`) and for
  `R(C4,K1,56)` / `f(56) = 65`: no prior statement found. The
  ingredients (Baer: absolutes on a line in even order; nucleus;
  degrees `q`/`q + 1`) are classical.

## Gaps / caveats

- erdosproblems.com was not read (site excludes AI agents, per EPAD).
- Parsons (1975) and Zhang–Chen–Cheng (2017) were read only via
  secondary summaries (Boza; Gonçalves–Monte Carmelo arXiv:1710.06383);
  the obstruction/uniqueness may be folklore in that literature. It is
  presented as a short proof with no absolute priority claim.
- The result is a construction-route obstruction only: it does not
  decide `f(56) ∈ {64, 65}`, `f(240) ∈ {256, 257}`, or any other value,
  and does not touch the $100 asymptotic question.
