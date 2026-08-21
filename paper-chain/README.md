# Decoding Capacity of Smooth Domains: the Domain Layer

LaTeX source for the successor paper, written from `CHAIN.md` (2026-08-20,
revisions (a)–(r)). Structure:

- `main.tex` — preamble, title, abstract, table of contents, bibliography hookup
- `partA/partA.tex` — **reproduced intact** from `paper-decoding-capacity/part1`:
  the domain-free layer (grid semantics, capacity as an integer, the certificate
  map, rank stratification, collapse, the counting forms, and the four vacuity
  theorems). CHAIN Part A. It was never archimedean, so it carries over unchanged.
- `partB/partB.tex` — **new**: the domain layer (CHAIN Part B). Total ramification
  at 2 and the one-point domain; the lowbit law; the fold as Frobenius; the
  locator dictionary (A9, added here as the bridge between the layers); binomial
  lines in error-support form; the digital theorem (Lucas) and the Kummer
  subcube; the carry grading and its strata (antipodal family, descent, the
  hyperplane); the answer point as the fold's fixed point; ladder vs enumerator;
  and the digit calculus, ending in the polyphase matrix
  (`det M_U = V_Ū`, rigidity as a determinant, the filter-bank reading).
- `partC/partC.tex` — **new**: the field layer (CHAIN Part C). The reduction
  principle; TIV as one decidable Ring-SIS question; characteristic-zero
  cleanness; the weight floor; **Theorem A** (the unconditional attack); the
  census and the image-level budget; the dyadic bracket; the four ceilings; the
  band and the **octave theorem**; the derivation of the calibration `E = Q/2`;
  the cliff; interleaving, the list side, rate scope, the rigidity-free place,
  the three faces of smoothness, and the assumption ledger.
- `partD/partD.tex` — **new**: what remains (CHAIN Part D) — the kernel law, the
  fibre law, the itemized open list O1–O4, and the two shape constraints on any
  completion.
- `bib.bib` — references (copied from the predecessor).

Build: `pdflatex main && bibtex main && pdflatex main && pdflatex main`.
The preamble uses `lmodern`; this machine has no metafont binary, and no
LaTeX toolchain at all, so the source has **not** been compiled here. It has
been checked structurally: 117 `\ref`s all resolve, every `\cite` key is in
`bib.bib`, and all theorem environments balance.

## Relation to `paper-decoding-capacity/`

That paper's Part 1 becomes Part A here, unchanged; its Parts 2–3 are replaced.
The substantive changes, per `CHAIN.md`:

| there | here |
|---|---|
| ternary-genericity as a standing hypothesis | one NP question, decidable per instance (Def. TIV) |
| equidistribution / orbit counting / second moments | proved vacuous (Part A), with the cause identified (one-point domain) |
| the ladder `(3^{n/4}±1)/2` as the census | the antipodal enumerator `C(h,m/2)`; ladder ≠ census |
| Markov over primes | retired; absence is decidable and must not be averaged |
| budget as a difference, with allowances | budget as a ratio, and image-level |
| the answer point posited from geometry | derived three ways (geometry, arithmetic, dynamics) |
| the prize's parameters assumed | derived: `E = Q/2` and the octave |

## Status

Theorem A is unconditional. The determination of `δ*` from below is **not**
proved: it reduces to the kernel law and the fibre law of Part D plus one
decidable per-instance check. The prize is not claimed.
