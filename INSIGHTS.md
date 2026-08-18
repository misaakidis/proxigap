# INSIGHTS
### The distilled understanding of the Proximity Prize, insight by insight
**2026-08-18.** Successor to `INTUITIONS.md` (R111–R160 beliefs); companion to
`SHAPES_OF_THE_PRIZE.md` (the pictures), `GEOMETRIC_PRIZE.md` (the frame),
`SYNTHESIS_SESSION_273_302_20260818.md` and its predecessors (the ledgers). Those record what is
proved and what is believed; **this records what is *understood*** — the twenty-seven insights the
campaign would want back first if it lost everything else, each with its evidence and its
consequence. Current through R303. Statuses are honest: [PROVED] means in these notes at the cited
round's fences; [MEASURED], [IDENTIFIED], [JUDGEMENT] as marked. **The prize is not proved.**

---

## I. What the problem is

**1. The whole prize is one bit, placed at one loop.** The rung-1 classification is a factor
`\frac{n}{n-m+1} ≈ 2` above the trivial count (R296); the product-class attack is *exactly half*
the packing bound (R274); `ε^*` sits one Gaussian prefactor `\sqrt{πn/4} = 2^{3.83}` above the
best attack (R111/R269), and `n = 256` is the last power of two where that is true. *Consequence:*
no slack anywhere; every argument must be exact in its extensive part and fight only for a
constant. [PROVED, the placements; JUDGEMENT, the design intent]

**2. The answer is an integer because distance is quantised — and the right coordinate is the
rung, `a = ηn`.** The literature's gap-to-capacity `η`, in integer units ([ABF26] Rem. 4.2 makes
it a lattice; their own Table 2 optimises onto `η = 1/n` without naming it). Capacity is rung 0,
Elias rung 1, the answers rungs 2 and 3, Johnson rung 53. *Consequence:* the prize is four
integers wide, and "determine the largest `δ^*`" is well-posed only in this coordinate (the
feasible set in `δ` is half-open). [NOTE_THE_RUNG]

**3. Realizability is the content.** The pure packing problem is *solved* — Graham–Sloane's
construction sits 1–9 bits under the packing bound at every rung — and its answer is **108.62 bits
above the allowance**. The single constraint "these sets are the interpolation family of one word"
is worth more than every packing, LP, and SDP bound combined. [PROVED, R274]

**4. This domain is the unique one whose horizon is sparse all the way down.** Every cyclotomic
factor of `z^n-1` has `ℓ^0`-weight `≤ 2` **iff** `n` is a power of two (R289-A); the horizon's
partition function is `1-x^n`; the fold factorisation is binomial at every level. And the *first*
failure of sparsity, `Φ_3`, is literally the kernel of the ternary count — the seam is the
interaction of the first two sparsity classes of cyclotomics. *Consequence:* the FFT-friendliness
that motivated the domain and the adversary's entire toolkit are one structure. [PROVED]

**5. The subgroup flag is the qubit factorisation.** `ℤ/2^v` saturates the Donoho–Stark product
bound on subgroup cosets while `ℤ/p` has Tao's sum bound; the flag *is* the tensor decomposition
into qubits, so choosing a 2-power domain for the FFT hands the adversary a stabilizer formalism.
Design and attack, one structure, seen twice. [R276]

## II. Where the attacks come from

**6. The adversary has exactly two free moves, and that is a theorem.** The only `S_m`-invariant
character of `𝔾_m^m` is `e_m` (278-C, two lines) — one *turn*; the only involutions preserving
`μ_n` are the `1+n` dihedral ones (R177-B, re-derived in four lines in R279) — the *folds*. One
free condition = one rung, which is the entire reason `δ^*_{list} - δ^*_{mca} = 1/256`. [PROVED]

**7. Free = Clifford = enumerable.** Turn and fold generate a Clifford group; `τ(BW_{2^m}) =
\prod(2^i+2)` is the number of real stabilizer states (verified `m ≤ 8`); Gottesman–Knill is why
every attack ever found is writable in closed form. The open half asks whether the adversary has
*magic* — and the metric caveat (Hamming is `ℓ^1`, not Hilbert) is why this lens classifies but
cannot bound. [R276]

**8. The two mechanisms are two
