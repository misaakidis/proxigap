# THE PRIZE — ROUND 147: the projective form — torsion arcs on the rational normal curve, apolarity, the rung ladder as the border-rank stratification, and the attack as rank hidden at the torus boundary

**2026-08-16.** The synthesis sentence of R146, taken literally as geometry. The prize's objects
have an exact classical projective home, and translating into it (i) identifies R125's criterion
as **apolarity**, (ii) explains the rung ladder as the **border-rank stratification of binary
forms**, (iii) exhibits the extremal attack as **rank hidden at the boundary of the torus**, and
(iv) yields a candidate stratum theorem — the first all-words statement above Johnson for *some*
class of words — pending one normalization to pin down.

## 1. The shape

The syndrome space of `RS[μ_{256},128]` is the space of **binary forms of degree
`d = n−k−1 = 127`**; the columns of the parity-check matrix are the points
`[ℓ_x^{127}]`, `x ∈ μ_{256}` — a **torsion arc on the rational normal curve** in `ℙ^{127}`
(MDS = the classical fact that the RNC is an arc). The two points of `ℙ¹` *not* on the arc are
`{0, ∞} = ℙ¹ ∖ 𝔾_m` — **the boundary of the torus**. And:

> **List elements at agreement `≥ 128 + a` ⟺ essential Waring decompositions of the syndrome
> form `F` of length `≤ 128 − a`, with all nodes on the torsion arc** — "essential" = all
> decomposition coefficients nonzero (equivalently: divisibility-minimal apolar divisors; the
> padding degeneracy of R133 is exactly non-essentiality).

The classical structure imports wholesale: `F^⊥` is a complete intersection `(g_s, g_{129−s})`
with `deg g₁ + deg g₂ = d + 2 = 129` — **the MDS distance is the CI degree sum**; Sylvester's
uniqueness (generic degree-127 forms have a unique length-64 decomposition) is the unique-decoding
regime; the two-decomposition inequality `t₁ + t₂ ≥ d + 2` is the distance bound; the
Comas–Seiguer dichotomy governs the strata.

## 2. The rung ladder is the border-rank stratification

A length-`t` apolar divisor needs the second generator unless it is a multiple of `g_s`, and the
second generator lives in degrees `≥ 129 − s`. Hence, writing agreement `= 128 + a`
(support `≤ 128 − a`):

> ### availability: `128 − a ≥ 129 − s ⟺ s ≥ a + 1` — **the attack at rung `a` requires border rank `≥ a+1`, and the extremal words minimize: `s = a+1` exactly.**

Verified consequences: the R125 word's form is rank-degenerate with **both nodes at the poles**
(`s = 2 = a+1` at its rung `a = 1`; measured: random words have `s = 4` = the generic
`⌈(d+1)/2⌉` at `n = 16`, the R125 word is rank-degenerate); its family = the length-`d` torsion
decompositions of the boundary form, and the product-fiber condition `∏T = const` **is** the
apolarity to the degree-2 generator `xy` — R125's criterion re-derived as classical apolarity.
The picture in one sentence:

> **The best attacks hide their rank at the boundary of the torus** (the two points the domain
> cannot see), **and each unit of hidden rank buys exactly one rung.** The crystal is the
> orthogonal mechanism: it hides nothing at the boundary and instead pulls its decompositions
> back along the **double cover of rational normal curves** `RNC_{127} → RNC_{63}` induced by
> `x ↦ x²` — the fold is a covering map of RNCs, and the crystal family is the pullback of the
> complete decomposition family downstairs. Boundary-hiding and cover-pulling are the only two
> mechanisms the corpus has ever found; in this language they are the two natural ways a form can
> be special relative to a torsion arc.

## 3. Candidate Theorem 147-A (the low-rank strata are safe)

> For words whose syndrome form has border rank `s ≤ 3` (correct apolar pairing): at rung 3
> (support `≤ 125 < 129 − 3`), the second generator is unavailable, so every apolar divisor of
> the relevant degrees is a multiple of `g_s`; if `g_s` is not totally split on `μ_{256}` the
> list is **empty**, and if it is, every longer decomposition is a padding of the rank-`s` one
> (non-essential), so the list has **at most one element**.

This would be the first all-words statement above Johnson for a stratum of words. **Status:
candidate** — the argument is three lines, but this round exposed that the raw-Hankel pairing
mis-measures rank (it gave `s = 1` for the R125 form where the binomial-normalized apolar pairing
gives `s = 2`, and only the latter makes the `t = 127` availability of the R125 family come out
exactly right); the theorem must be restated and machine-verified with the normalized pairing
before it enters the corpus as proved. The consistency check that convinced me the mechanism is
right: with `s = 2`, availability begins at `t = 127` — precisely the R125 rung, not one more,
not one less.

## 4. The stratified safety programme, and the residues in shapes

The all-words safety half becomes: **for each border rank `s ∈ [4, 64]`, bound the essential
torsion-decomposition count of `(g_s, g_{129−s})`-forms at length `≤ 125` by `2^{127}`.** The
generic stratum `s = 64` is Sylvester-adjacent; the low strata are 147-A; the crystal lives at a
middle stratum via the cover mechanism. And the R146 chirality sentence now has literal geometric
content:

| residue | in shapes |
|---|---|
| points upstairs (Bogomolov / A–D) | the **nodes** are torsion points: 0-dimensional torsion rigidity — heights of arc points |
| varieties downstairs (Laurent / Manin–Mumford) | the **decomposition varieties** meet torsion powers of the arc in boundedly many torsion cosets: positive-dimensional torsion rigidity |

The prize, in shapes: *count the essential torsion-node decompositions of every binary form at
one length below the boundary-availability threshold, and show the cover-pulled family is the
extremal one with one loop to spare.*

## 5. Fences

§1's translation is exact (apolarity lemma for binary forms; essentiality = minimality was
derived in-session and matches R133's padding phenomenon). §2's availability identity is exact
*given* the CI degrees, which are classical; the measured ranks used the raw Hankel matrix —
generic `= 4` is robust to normalization, the extremal values are not, and the note's claims are
phrased against the correct (binomial/contraction) pairing wherever it matters. §3 is explicitly
a candidate pending that normalization; its `t = 127` consistency check is the evidence. §2's
"only two mechanisms" is an empirical summary of the corpus, not a classification theorem — a
form could conceivably be special in a third way; classifying specialness of forms relative to
torsion arcs IS the safety half. The even-word numeric probe this round accidentally chose an
R125-degenerate word and was discarded. **No bound on the prize moved. The prize is not
proved.**
