# Agent prompt — literature review for the proximity-prize paper's techniques

*(Hand this prompt verbatim to a research agent with web access. 2026-08-30.)*

---

You are doing a literature review for a mathematics/cryptography paper in preparation. The
paper addresses the Ethereum Foundation Proximity Prize (ePrint 2026/680): two-sided bounds for
mutual correlated agreement of Reed–Solomon codes on **smooth domains** (multiplicative
subgroups of 2-power order). Local orientation documents, if you have repo access:
`LANDING.md` (the field), `SAFETY.md` (the safety ledger), `THE_PROTOCOL.md` (the decoding
protocol), `THE_PROOF.md` (the budget arithmetic). Otherwise work from this prompt alone.

**The paper's technique inventory.** For EACH technique below, find: (a) the closest existing
theorems and their strongest known forms, (b) the standard references and survey literature,
(c) any result that overlaps or collides with ours, (d) established terminology we should adopt
or cite instead of our internal names. Deliverable: an annotated bibliography organized by
technique, with a one-paragraph "closest result vs what we need" gap statement per item.

1. **Vanishing sums of roots of unity**, especially 2-power conductors (minimal vanishing sums,
   antipodal-pair decompositions); Conway–Jones and successors; the ℤ-basis of ℤ[ζ_{2^k}].
2. **Zero-sum combinatorics**: Davenport constants, Erdős–Ginzburg–Ziv, subset-sum balance over
   ℤ/2^k; counts of sets whose j-subset sums are equidistributed or all-even. Our central
   object is: sets S ⊆ ℤ/n (n a 2-power) with **every triple-sum count even**, and their
   refinement mod 4.
3. **Lucas and Kummer theorems** as structural tools: binomials mod 2, carries of multi-way
   binary addition, digit-counting of sums (the "carry cocycle" of ℤ/2^{k+1} → ℤ/2^k);
   Prouhet–Thue–Morse-adjacent literature on digit sums of sums.
4. **The modular group algebra 𝔽₂[ℤ/2^k]** (a chain ring): its digit/socle filtration, the
   zeta/Möbius (ANF, "algebraic normal form") transform, Reed–Muller codes as the digit
   functionals, representation theory of cyclic 2-groups in characteristic 2 (Tate cohomology,
   transfer/norm maps, free vs trivial summands).
5. **Quadratic refinements and the Arf invariant over 𝔽₂**; Browder/Kervaire-invariant-style
   frameworks where a quadratic refinement of a pairing carries the obstruction; limits of
   linear functionals for detecting quadratic invariants.
6. **Witt vectors / 2-adic digit calculus**: digit-raise (Bockstein/Sq¹) formalisms for
   counting functions; "second digit of a count = e₂ of indicators" style identities.
7. **Discrepancy theory of ±1 colorings** of arithmetic structures (our sign words are ±1
   colorings of a set with all triple-sum classes required balanced mod 4).
8. **Cyclic codes / circulant matrices over 𝔽₂**: ranks of triple-sum incidence matrices,
   cyclic difference sets, autocorrelation of binary sequences on ℤ/2^k.
9. **Ideal-lattice hash functions** (SWIFFT and successors) over ℤ_q[x]/(x^{2^k}+1): collision
   = short vector; worst-case vs structured-instance caveats; the "vanishing NTT slot" problem
   for ternary polynomials; also NTRU/Falcon/Dilithium's use of the same rings.
10. **Cyclotomic number theory at 2**: total ramification, cyclotomic units, class numbers
    h⁺(2^k) (Weber's conjecture; Miller's h⁺(256) = 1), Gauss/Jacobi sums over 2-power
    conductors, small multiplicative subgroups mod p.
11. **The prize literature itself** (verify we cite the latest versions): ePrint 2026/680
    (Arnon–Boneh–Fenzi), 2020/654 (BCIKS), 2025/2055 (BCHKS), 2025/2046 (CS), 2026/782 (KKH),
    2025/2054 (GG), 2025/2110 (Haböck), 2024/1586 (WHIR), 2019/336 (DEEP-FRI), STIR, Basefold,
    Circle STARKs, FRI-Binius, Ligerito (2026/532 companion), 2026/891, 2025/2051 — plus any
    2026 postings on proximity gaps, correlated agreement, or RS list decoding on smooth
    domains that postdate July 2026.
12. **Merkle commitments and hash-based signatures** (WOTS/XMSS/SPHINCS+): one-time-key
    security arguments, multi-target tightness — as the design mirror of our "the phase spends
    the sign word" mechanism.

**Specific overlap checks** (flag loudly if found): any existing theorem of the form "a subset
of ℤ/2^k avoiding antipodal pairs cannot have all (or all-even, or 4-divisible) triple-sum
counts"; any classification of sets with h-periodic triple-count functions; any prior use of
the complement/mirror decomposition R = (S + n/2) ⊔ pullback for pair-free sets; any result on
2-ranks of triple-sum incidence matrices of subsets of cyclic 2-groups.

**Constraints**: prefer primary sources; give ePrint/arXiv numbers and dates; distinguish
proved/conjectured/refuted (this field has recent refutations — check versions); note which
results are for prime fields vs characteristic 2 vs smooth domains, since these differ sharply
in this literature.
