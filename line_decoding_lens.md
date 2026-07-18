# The program through the line-decoding lens

*2026-07-18. A reframing of `addressing_680.md` around the architecture of
Boneh's proximity-prize lecture (ABF ePrint 2026/680 companion talk). The
substance is unchanged; the organizing notion is now line decoding, because
the talk makes a point our earlier framing under-used: **line decoding is
what gets proved, MCA is what gets used, and the relation between them is a
short pigeonhole that remains valid above the Johnson bound** (confirmed
explicitly in the talk's Q&A). Tags as before: [proved] = Lean or
member-verified elementary proof; [audited] = independently replayed
computation; [conj] = conjecture with stated evidence.*

## 1. The talk's architecture, and where we live in it

The lecture organizes the field as a ladder — proximity gap, correlated
agreement, CA with linear constraints, mutual correlated agreement, line
decoding — and then collapses it: the strongest rung (line decoding, GG25
Def. 3.1 / 680 Def. 4.21) is what coding theorists actually prove, and the
relation theorem (680 Thm. 4.22) converts (δ, a, n+1)-line decodability into
ε_mca ≤ a/|𝔽| by an n+1-subsets-of-[n] pigeonhole. The million-dollar
picture is then a single question: **what happens to the green squares —
codewords close to a line — above the Johnson bound?** Below Johnson the
close codewords are few and structured; at capacity they provably explode;
in between is the prize.

Our program has, without using this vocabulary, been producing structure
theorems and exhaustive censuses of exactly those green squares. Three
identifications make the reframing precise.

**(i) The line-decoding witness U(γ) is our census object.** Def. 4.21
quantifies over assignments U: 𝔽 → 𝒞 of a close codeword to each challenge,
and asks that any U achieving Pr_γ[Δ(f₁+γf₂, U(γ)) ≤ δ] ≥ a/|𝔽| be
β-collinear: U(γ) = u₁ + γu₂ on a β-fraction. Our cluster census
(`experiments/cluster_census.py`) enumerates, exactly and for every
challenge simultaneously, **every value any such U can take** — a codeword
δ-close to the line at challenge γ is precisely a (γ, c) cluster of
agreement (1−δ)n, and the census finds all of them.

**(ii) Collinear families are the degenerate class of the dichotomy.** The
line dichotomy lemma (`dichotomy_lemma.md`) [proved] splits every close
codeword into: members of explicitly parameterized γ-families c_γ = c⁰ + γc¹
— which are **lines inside the code**, i.e. exactly the collinear witnesses
the b-side of line decodability asks for — and sporadic codewords, each of
which can be δ-close to the line at no more than (n−|Z|)/t challenges
(agreement affine in γ: one challenge per point, or all of them). The
persistent all-γ structure is supported exactly on the zero set of f₂ — for
FRI lines, the antipodal-symmetry locus of the committed word.

**(iii) The prize band's failure mode is priced.** At capacity the talk
cites the negative results; our audited floor locates the breakdown
quantitatively for production parameters (KoalaBear n = 2²¹, ρ = 1/2:
list predicate fails for δ ≥ 0.467828, reserve ≈ 2⁻⁵ below capacity, and
the transition completes within ~1.5 agreement steps) [audited]. The
Θ(1/log n) distance from capacity that KKH26 makes necessary is, on our
two-fluid conjecture, also sufficient with constant c ≈ 0.68 [conj].

## 2. The reframed central claim

**On a line through arbitrary words, every close codeword is either
collinear-with-an-explicit-family or sporadic; the families are exactly
countable, and the sporadic population is (conjecturally, with exhaustive
small-scale evidence) the annealed count.** [dichotomy: proved; census
evidence: N_t tracks C(n−|Z|,t)·p^{6−t} over four orders of magnitude at
p ∈ {97,193}, with zero beyond-annealed clusters on random lines, plants
recovered exactly and isolated 6/6, and the collinear-family class itself
Poisson-priced — two vanishing conditions ≈ m/p² on generic lines, one
condition ≈ m/p + C(12,6) structural on scalar lines.]

In the talk's terms: above the Johnson bound, we find empirically that the
green squares near a line consist of collinear families plus an
annealed-rare sporadic remainder. Line decodability above Johnson — the
question the lecture prices at a million dollars — is exactly the statement
that this picture is not an artifact of small parameters.

## 3. The conditional pipeline to the MCA challenge

The talk supplies the missing downstream step, and its robustness above
Johnson is the hinge:

  cluster bound N_t ≤ poly · annealed  [open]
   ⟹ (δ, a, n+1)-line decodability of smooth-domain RS above Johnson,
      with explicit a: sporadic codewords cover ≤ N_t·(n−|Z|)/t challenges
      in total, so any witness U exceeding that coverage must draw the
      rest from γ-families, and a family present at (1−δ)n persistent
      agreement is collinear at every challenge — q ≥ n+1 members
      [bridging lemma: PROVED — `bridging_lemma.md` B1/B2; the persistent
      class is a list of the generator restricted to Z, the sporadic class
      is challenge-capped by the dichotomy, and scalar lines are handled
      by the scaling automorphism at the price of one |Λ(𝒞,δ)| factor]
   ⟹ ε_mca ≤ a/|𝔽| above Johnson, by the relation theorem as-is
      (680 Thm. 4.22; the talk's Q&A confirms it holds for all δ, and for
      degree-d curves with dn+1 in place of n+1).

We stress what is and is not claimed. Nothing here solves either grand
challenge. What the reframing shows is positioning: the dichotomy lemma and
census place one quantitative object — the sporadic cluster count of a
line — between the current state of knowledge and an above-Johnson MCA
bound, with every other step either proved, audited, or a theorem quoted
from the survey. The same object, in its windowed per-rung form, is the
kernel of the descent program (`notes/rung_theorem.md`, kernel-equivalence
lemma); closing it once closes it in both framings.

## 4. What the lens adds to the protocol story

The lecture's extractor analysis charges ε_mca + |Λ(𝒞^{≡2},δ)|/|𝔽| +
(1−δ)^t and draws the design tension: larger δ means fewer spot checks and
shorter proofs, but both error terms grow. Our floor-and-cliff arithmetic
sharpens this tension into a design rule [audited]: near the reserve the
list term grows ≈ log₂|𝔽| bits per 1/n of radius, so no affordable increase
in spot checks, samples, or alphabet buys measurable δ past the floor —
budget spent there buys security margin at fixed δ, never radius. Aggressive
smooth-domain parameter sets past the floor are not underprovisioned; they
are on the wrong side of an audited wall.

On the talk's folded-RS open problem (MCA to capacity, but the alphabet
blow-up negates the SNARK gains): our reserve is the same tradeoff seen from
the other side. Smoothness — the property that makes RS encoding fast — is
exactly what forces the structured families that cap δ* at capacity −
Θ(1/log n); folding and subspace-design escape the cap by paying in
alphabet. The c/log n law [conj] is a price tag on FFT-friendliness itself;
domain or alphabet engineering can shift where the price is paid, not
whether.

## 5. Epistemic discipline

The lecture closes with a request that submissions be correct rather than
plentiful. Our repository is built around that constraint, and it is worth
stating the discipline because it is the product: every claim carries a
[proved]/[audited]/[conj] tag; the Lean development is zero-sorry with the
axiom footprint stated; the audited numbers were replayed independently of
their source and are recomputed by a self-testing tool; experiments register
their predictions in the file header before the first run, and the one
mispredicted quantity we have had (the Poisson rate of degenerate subsets)
is recorded as such. We claim no solution to either grand challenge; we
claim one proved structure theorem for lines, one audited wall, and one
precisely posed count standing between them and the prize's own relation
theorem.

## Artifact index

Dichotomy and reduction: `dichotomy_lemma.md` (+ `experiments/verify_dichotomy.py`,
exhaustive at p = 17). Census: `experiments/cluster_census.py` (exact, all
challenges, p ∈ {97,193}). Floor and cliff: `notes/audit_rsmca_unsafe.md`,
`linter/stark_lint.py` (self-testing). 680 crosswalk: `map_680.md`.
Narrative in survey notation: `addressing_680.md`. Lean layer: `Proxigap/`
(challenge predicates, Johnson-regime list bounds for every interleaving
arity, deep-regime protocol bound, KKH appendix, certified protocol break).
