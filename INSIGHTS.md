# INSIGHTS
### What the campaign now understands about the prize — the distilled versions, with evidence and consequence
**2026-08-18.** Successor to `INTUITIONS.md` (written after R160; beliefs and guesses). This
document records what has since crystallised into *understanding* — each insight stated in one
breath, with the evidence that earned it and the consequence it carries. Written after rounds
R111–R303. Companions: `GEOMETRIC_PRIZE.md` (the frame, §§1–21), `SHAPES_OF_THE_PRIZE.md` (the
coding-theorist picture), `SYNTHESIS_SESSION_273_302_20260818.md` (the last session's ledger).
Status tags are implicit: everything here is either proved in the notes or explicitly marked as a
reading. **The prize is not proved.**

---

## I. What the problem is

**1. The whole prize is one bit, placed deliberately.**
The rung-1 classification is a factor `\frac{n}{n-m+1} ≈ 2` above the trivial count; the product
class is *exactly half* the packing bound (the factor is `1-ρ`, one line); `ε^*` sits one Gaussian
prefactor `\sqrt{πn/4} = 2^{3.83}` above the best attack, and `n = 256` is the last power of two
where that is true. *Consequence*: no crude method can finish — every honest route must resolve a
constant, not an exponent, and the designers knew it.

**2. The answer is an integer because distance is quantised — and the right coordinate is the rung.**
`a = ηn`: the literature's gap-to-capacity in integer units ([ABF26] observes the quantisation in
Remark 4.2, optimises straight onto `η = 1/n` in its own Table 2, and never names the integer). In
rungs the prize is four integers wide: capacity 0, Elias 1, list 2, MCA 3, Johnson 53.
*Consequence*: "determine the largest `δ^*`" is ill-posed at the boundary as a real number and
well-posed as a rung; everything proved by the community sits at rung ≥ 53.

**3. Realizability is the entire content.**
The combinatorial relaxation is a *solved problem with a known answer* — Graham–Sloane pins the
packing question to a 3-bit window whose floor is `2^{235.6}`, which is **108.62 bits above the
allowance**. Of the 116.66-bit cliff between rung 1 and rung 2, at most 8 bits can ever come from
packing. *Consequence*: the sentence "these sets are the interpolation family of one word" is worth
more than every LP, SDP, and clique bound combined; any method blind to the word rediscovers the
relaxation.

**4. This domain is the unique one whose horizon is sparse all the way down.**
Every cyclotomic factor of `z^n-1` has `ℓ^0`-weight ≤ 2 **iff** `n` is a power of two; the full
product is `\prod_{t∈μ_n}(1+xt) = 1-x^n`; and the first failure of sparsity, `Φ_3`, *is* the kernel
of the ternary count. *Consequence*: the FFT design choice and the adversary's entire toolkit are
one structure — the subgroup flag **is** the qubit tensor factorisation, and the seam is the
interaction of the first two sparsity classes of cyclotomics (`×2, ×3`).

## II. Where the attacks come from

**5. The adversary has exactly two free moves, and that is a theorem, not an observation.**
`\mathrm{Sym}^m(𝔾_m)` has exactly one symmetric character (`e_m` — two lines), and
`\mathrm{Stab}_{PGL_2}(μ_n)` has exactly `1+n` involutions: **turn and fold**. One free condition
= one rung, which is the whole reason `δ^*_{list} - δ^*_{mca} = 1/n`. *Consequence*: the free
structures form a finite, closed list; anything else the adversary does costs a full field element
per condition.

**6. Free = Clifford = enumerable.**
Turn is a phase gate, fold is a butterfly; together they generate a Clifford group — the same group
that is `\mathrm{Aut}(BW_{2^m})`, whose minimal vectors are the real stabilizer states
(`τ(BW_{2^m}) = \prod(2^i+2)`, verified `m ≤ 8`). Gottesman–Knill then *explains* the campaign's
oldest empirical law: every attack ever found is writable in closed form. *Consequence*: the safety
half is literally "the adversary has no magic," and the prize's lattice is maximally un-magical
(`τ(𝔭̃) = τ(ℤ^{128}) = 256` against `τ(BW_{128}) = 1.26\cdot10^9`).

**7. The two mechanisms are one classification, seen from two ends.**
Extending a set by a pair produces a Möbius involution; its branch divisor (fixed pair) is
degenerate in exactly two ways — centre of gravity zero (antipodal: cover-pulling) or at the poles
`\{0,∞\}` (boundary-hiding). The census of dangerous *functionals* (two-point evaluations) lands on
the same two configurations. *Consequence*: R144–147's mechanisms, R174–177's crystals, and
R295's census are one theorem; when the writing passes come, they should be written once.

**8. The crystal is the locus `|e_1| = 1` — every vector cancelled but one.**
On the circle, conjugation is inversion, so the reciprocal identity `e_1e_{m-1} = e_m` says the
centre of gravity lies *on* the unit circle; the classification (`n = 2^v`: non-negative vanishing
sums are antipodally symmetric) is two lines. The exceptional point is simultaneously the unmatched
leaf of the dyadic tree and the unit-modulus centroid: **the defect of a perfect matching is where
angular meets radial**. *Consequence*: Open 174-A′ is proved at the archimedean place, and the only
char-`p` escape is a sparse `𝔭`-divisibility — the two gates were never two.

## III. Why methods failed — the negative insights, each now a theorem-grade statement

**9. Vanishing sums are invisible to magnitudes.**
The count's sign is a middle-third parity = a square-root branch = a Maslov index; every failed
method (moments, theta bounds, LP, SDP, entropy) bounded the absolute value and therefore could
only ever recover the density term. *Consequence*: any future technique must be a cancellation
statement; if a step passes to `|\cdot|`, it has already lost.

**10. Positivity ends at one bit per coordinate — and the campaign stood 0.005 past the line.**
Fugacity `x = \tfrac12` is simultaneously the positivity threshold (`1+2x\cos θ ≥ 0`), the
Plancherel point (the model set's diffraction), and the Perron–Frobenius boundary of the transfer
operator; the Lee–Yang zeros enter the circle there and sweep to `μ_3` at `x = 1`. The campaign's
weight `q = 0.5052` is `0.0052` supercritical — which is *why* positivity closed on both flanks
(156-A, R158). *Consequence*: work at `\tfrac12` and buy the crossing with the derivative
(`(2q)^h = 3.76`, i.e. 1.91 bits, by the trivial bound `w ≤ h`) — never fight the sign upstairs.

**11. Ridge cannot certify Lasso.**
Upstairs is a Gaussian theta (smooth, `ℓ^2`, no corners); downstairs is a sparse count (`ℓ^0/ℓ^1`,
all corners); the `e^γ = 1.781` cap on the certificate route is that mismatch, *measured*.
*Consequence*: never certify the downstairs half with a smooth `ℓ^2` object — it cannot see the
corner the extremal sits on.

**12. The kissing toolbox was aimed one shell too low.**
The first shells cancel exactly (`N_1(𝔭̃) = N_1(ℤ^h) = 2h` — one free torsion orbit each); the gap
is the higher-shell orbit counts `M_m`. LP and SDP certify precisely the shell that drops out —
which is why they always landed a few tenths of a bit short and never at zero. *Consequence*: the
gate is a shells-≥2 statement with a first-shell *credit*, and kissing-number technology is the
right species pointed at the wrong term.

**13. Transfer laws do not transfer suprema.**
The horizon is exactly solvable (max = mean as an identity; the Krawtchouk law gives every rung's
mean and `L^2` in closed form), and one finite difference later the pointwise identity becomes an
`L^∞` question. Differentiation kills constants: the horizon's exactness *is* "the fluctuation is
zero," and one rung down the fluctuation is the whole problem. *Consequence*: solve-at-the-horizon
is the right organising principle and cannot by itself cross the last step.

**14. The wall is the selection problem.**
Memory, chords, pencils — every conservation law ends in an exact total and a Markov "at most
so-many," never "which one." Both of the prize's quantifiers converge on a single selection (a
clean prime leaves nothing for any word to load), and every remaining open item — the seam, Lemma
D's margins, M's residue, G2's Hecke point — is the same gap in different clothing.
*Consequence*: no fourth conservation law will finish; selection needs an input that distinguishes
the designated instance, and for a concrete field that input exists — one certified
ternary-exclusion computation (301-A).

## IV. The structural discoveries

**15. The degeneracy of each rung is the next rung.**
The memory recursion `m_a|Z_a| = P'_a + (n-m_a+1)|Z_{a+1}|` is exact: the amnesia locus of the
rung-`a` descent *is* the rung-`(a+1)` list, the tower is a tower of base loci, and the recursion
is Berlekamp–Massey's counting shadow (memory = nonzero discrepancy, amnesia = zero). *Consequence*:
"the prize says almost every solution remembers its last step" — and the crystal is `2^{123}` of
legally restored amnesia, four bits under the allowance.

**16. The ladder collapses onto rung 1.**
`Z_a(W) = \bigcap_q Z_1(q(S)W)`: rung `a` is the base of an `(a-1)`-plane of *modified words*, so
extremality upstairs forces the whole plane into the rung-1 zoo — and linear families inside the
zoo are classifiable (eval words are fixed points of the shift pencil; few-slot stays few-slot).
*Consequence*: there is no rung-2 or rung-3 program; there is one program, a finite classification
of planes, and per-rung set-to-codeword bookkeeping.

**17. The extremals saturate conservation laws and reproduce themselves.**
The pancake partition *is* the pencil sum rule at equality (all other phase-pencil members provably
empty); phase and eval trade memory against multiplicity at constant product (`|R| = m\binom nm/n`
both ways); and both families are link-stable — their derived functionals are themselves, one level
down. *Consequence*: the mixture question is scale-invariant down the triangular tower, whose base
floors are exhaustively verified; blending destroys (a blend's zero set is a fresh hyperplane), and
only rung-2 bases can fund overshoot.

**18. The dangerous configurations pay for themselves.**
At odd co-level, parity forces every full dodger to be a square inversion carrying its own fixed
point into the `Q`-count (payment demanded ≈ 0.51, carried 1); the heavy chord-lines place their
load at dihedral points where it is safe; the equality mechanism of the whole memory lemma is the
Legendre symbol summing to zero over one orbit. *Consequence*: the classification's equality cases
police themselves — the open residue is bias, not existence.

**19. Hensel lifts the domain and not the relations — the gap is a height.**
`μ_n` is finite étale over `ℤ[1/2]`: literally the same object at every place. An additive relation
has no local avatar at all. *Consequence*: every technique that lifted worked (certificate, norm,
fold); every technique that transferred a count failed; cohomology organises the shadows and cannot
close the gap, because heights are not a cohomological functor.

**20. One vector, one prime — and the prize sits past the last Fermat prime.**
`|N(D_ε)| ≤ 128^{64} = 2^{448} < 2^{508}`: each sparse relation serves at most one admissible
prime, to the first power (five lines; densities `2^{-46.2}` and `2^{-113.0}` follow). And
`Φ_{2^v}(2) = F_{v-1}` is prime exactly for `n ≤ 32`: at `n = 256` there is **no canonical
instance** — the concrete arithmetic form of the pointwise wall. *Consequence*: the haystack has
one needle per prime; averaging is nearly free and perfectly useless for the named prime.

**21. The vacuum was the toll of a road no longer taken.**
The `+3.32`-bit residual — the central-binomial fluctuation determinant, the campaign's one-loop
ghost — was the price of the completion-*packing* route. The ternary-Banaszczyk route never packs:
it closes with 0.94 bits to spare, conditional on cleanliness, whose average room is 127 bits.
*Consequence*: a 3.32-bit deficit was traded for a selection problem, and the trade is strictly
favourable for almost all fields and any certified one; the SDP/design and landing programs move to
the backup route.

**22. The prize and post-quantum cryptography share one lattice, in opposite directions.**
The needed certificate is ternary-vector exclusion in `ℤ[ζ_{256}]`-Ring-SIS — the deployed ring —
in the *easy* direction: we need one instance provably empty where cryptography needs instances
practically unsearchable. *Consequence*: for a concrete field the seam is an uncomputed
certificate, not an open problem; and a proof of the prize would hand the lattice world an
unconditional structural fact about its favourite ring.

## V. How to work on this problem — the method insights

**23. Parameters at the end pays compound interest.** The S2 program, built at general `(n,m)`,
was reusable verbatim when the ladder collapsed onto modified words at other levels (302). Plugging
`n = 256` early would have cost the whole collapse.

**24. Check every bound against the known extremal before believing it.** The `2^{63}` telescoping
slip briefly "disproved" the phase class; the first R275 run counted sets where codewords were
meant; the pencil Markov was vacuous until the base was subtracted. Three catches, one discipline.

**25. Cancel; do not average.** The session's three deepest results (280-A, 281-A/B, 284-A) all
came from summing about a centre of gravity and watching signs vanish — the user's directive,
confirmed by outcome. Averaging was priced dead a hundred rounds ago and stayed dead.

**26. Corrections are fuel.** Eight corrections this session, each owned within a round, several
caught by the round's own demanded check — and three of them (279-B′, the set/codeword split, the
base-subtraction) *became* the sharper theorem.

**27. State everything self-similarly.** The fold transports, links reproduce extremals, the
triangle descends two degrees a step: any statement worth proving here is worth stating at all
levels at once, because the proof will want the level below.

---

*The one-sentence residue of all of it:* **the prize is a one-bit question about whether one named
prime is transparent to a structure that every other prime can see is empty — and everything else
is now bookkeeping around that sentence.** The prize is not proved.
