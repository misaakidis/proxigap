# THE PRIZE — ROUND 164: the Sierpiński curve and stability — yes, related, and load-bearingly: the crystal cells are initial segments of the bit-reversal order, so the missing symmetrization lemma is a Harper-type compression along the Sierpiński traversal

**2026-08-17.** Answer to: is the Sierpiński curve related to stability? Three layers — one
shared substrate, one exact new fact, one honest rhyme.

## 1. The shared substrate

The Sierpiński curve is a **dyadic substitution system**: a locality-preserving linearization of
a 2-adically decomposed region, built by the same recursive rewriting that generates Pascal mod
2 (Lucas/Sierpiński gasket), the fold tree, the R150 tries, and the FFT's bit-reversal
permutation. It is the *continuous shadow* of the discrete traversal our problem already
contains: the bit-reversal order on the domain's exponents.

## 2. The exact fact (verified): crystal cells = initial segments of the Sierpiński-type order

> **In the bit-reversal order on `ℤ/2^k`, the initial segment of size `2^j` is exactly the
> subgroup `μ_{2^j}`** (verified for all `j` at `k = 8`), and general initial segments are a
> subgroup plus a prefix of its next coset.

So the crystal/tower cells — the extremal objects of the whole programme — **are the initial
segments of the Sierpiński traversal**, exactly as, in Harper's vertex-isoperimetric theorem on
the hypercube, the optimal sets are initial segments of the simplicial order. This is the
load-bearing connection to stability:

> The only sharp-constant architecture we have (Chain 4: symmetrization/equality, R161) needs a
> **compression** that never decreases the list and moves words toward crystal structure. In
> Harper/Bollobás–Leader-style proofs, *choosing the right order is the proof* — compressions
> push sets toward initial segments of a canonical order, and stability falls out of the
> compression's equality analysis. **The canonical order for this problem is the bit-reversal
> (Sierpiński) order**, because its initial segments at dyadic sizes are precisely the fold
> tower's cells: compression along the Sierpiński curve = symmetrization toward the crystal.
> The missing lemma acquires its precise classical form: *a Bollobás–Leader-type compression
> theorem for interpolation lists along the bit-reversal order* — with the rung-1
> counterexample (R161: the angular mechanism) telling us the compression can only be valid
> after the boundary strata are removed, exactly as Chain 4 orders its steps.

## 3. The honest rhyme

The Sierpiński/Hilbert curves are Hölder-`1/2`: locality distorts by exactly a square root —
the signature of packing a 2-dimensional object into 1 dimension. Johnson's radius carries
`√ρ` — the signature of the pairwise (second-moment) method (144-B: all collision moments
reduce to it). Both square roots express "quadratic capacity of pairing," and the fold is the
pairing made geometric. I record this as a rhyme, not a theorem: no derivation links the Hölder
exponent to the Johnson exponent, though they live on the same dyadic substrate.

## 4. Where this slots in

Chain 4's step 2 ("**[MISSING]** the symmetrization lemma") now reads: *prove that
list-nondecreasing compressions exist along the bit-reversal order for words with the boundary
strata removed.* The compression toolkit (two-point compressions, codimension-1 exchanges,
equality propagation) is the most classical elementary technology not yet attempted on this
problem — and the Sierpiński order is the unique candidate order singled out by the fold
structure itself.

## Fences

§2's fact is a two-line argument (reversal `< 2^j` ⟺ only the high `j` bits are free ⟺
multiples of `2^{k−j}`), verified exhaustively at `k = 8`. §2's "compression = the proof"
paradigm is the standard reading of Harper-type results; whether list-nondecreasing
compressions *exist* here is the open content — the lemma is named, not proved, and the rung-1
counterexample bounds its scope. §3 is explicitly a rhyme. **No bound moved. The prize is not
proved.**
