# Ultrametricity / data / coding / computation literature scan

Scanner report (task, 2026-07-30), transcribed by the orchestrator.
Primary-read: Murtagh arXiv:1008.3585, 1201.2719, 1309.3611 (companions to
the login-walled J.Classification 2004 paper "On Ultrametricity, Data
Coding and Computation") + Wikipedia "Ultrametric space". Nature Index
cluster login-walled (search-summary only, flagged low-confidence). No
banking — a note for the reasoner to adjudicate against R70/R74/H8.

## The tradition (Fionn Murtagh; Khrennikov-adjacent)

Hierarchical clustering as metric→ultrametric (subdominant ultrametric,
dendrogram = binary rooted node-ranked tree); MEASURING ultrametricity of
real data via triangle-shape statistics (isosceles-small-base vs
equilateral vs scalene); Khrennikov's p-adic urn/behavioral models with
BE/FD statistics; spherically-complete ultrametric spaces as a
fixed-point/computability framework (Priess-Crampe–Ribenboim 2000,
Schikhof, Edalat domain theory); Haar wavelet transform on a dendrogram;
dendrogram automorphism group = iterated WREATH PRODUCT (Foote–
Mirchandani–Rockmore–Healy–Olson wreath-product FFTs). Metric-preserving
functions = a small disjoint pure-math subfield.

## Novelty check vs our banked ultrametric results

1. **chain ⟺ ultrametricity (axiom).** PARTIAL. "Chains are the natural
   completeness structure of an ultrametric space" is precedented
   (Priess-Crampe–Ribenboim, Schikhof) — but their "chain" is a
   nested-balls completeness axiom (Cantor-intersection), NOT our
   subgroup-lattice-of-ℤ/n-is-totally-ordered ⟺ n a prime power. The
   group-theoretic instantiation is not in this literature. Vocabulary
   overlap real; the theorem is ours.
2. **radial-vs-lateral two-axis (H8).** NOT FOUND as such — but a
   striking near-miss: Murtagh (1309.3611) treats equilateral/hypercube-
   vertex triangle geometry as the "trivial limit" FOIL to ultrametric
   (isosceles-small-base). Same foil-recognition (ultrametric vs
   cube/Hamming), but as a single scalar diagnostic, NOT a decomposition
   of one space into two orthogonal axes. Our two-axis claim + its
   SK-inverse discriminator (H8) are novel here.
3. **exact Poincaré constant 1/n.** NOT FOUND (zero "Poincaré" hits) —
   consistent with R70's separate check of the disjoint PDE/spectral
   corner. Genuine negative.
4. **tractability = tree-respect / FFT = chain recursion.** ANTICIPATED-
   WITH-CITATION, the strongest hit: Haar dendrogram wavelet transform +
   wreath-product generalized FFTs (Rockmore et al.) ARE "hierarchical
   structure makes fast tree-recursive transforms possible." Our
   chain-condition-on-ℤ/n framing is a specific instance; the general
   principle is well precedented. CITE Rockmore/Foote et al.
5. **pseudorandomness = place-independence / Artin–Whaples.** NOT FOUND
   (zero hits). This tradition's randomness is statistical (urn models),
   not number-theoretic place-independence. Clean negative — likely novel.

## Techniques we have NOT used (borrow candidates, not prior claims)

- **Wreath-product generalized FFTs** on the rooted-binary-tree
  automorphism group — which is THE SAME GROUP our ATLAS already computed
  (order 2^(n−1)), reached from dendrogram symmetry vs our ultrametric
  isometries. A wreath-product FFT may give a different computational
  handle on band/crystal structure than our chain recursion.
- **Haar-on-dendrogram wavelet** (binary-tree, clustering-built) — a p=2
  wavelet distinct from Kozyrev's (R70) and from Benedetto–Benedetto's
  local-field wavelets (also flagged, unchecked).
- **Priess-Crampe–Ribenboim spherical-completeness fixed-point theory** —
  a completeness-genre framework potentially useful as a rigor upgrade
  for formalizing our chain-condition claims in Lean.

## Net

A genuinely different tradition (data-analysis/logic-programming, largely
disconnected from arithmetic). Overlap is vocabulary+shape only (chains,
completeness, tree-wavelets, wreath-FFT). Our arithmetic content
(subgroup-lattice characterization, exact 1/n Poincaré, Artin–Whaples
place-independence, the two-axis H8 discriminator) is unanticipated here.
The wreath-FFT and spherical-completeness threads are worth borrowing.
