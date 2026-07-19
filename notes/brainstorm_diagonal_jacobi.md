# Brainstorm round 2: the diagonal-system face of (V), and four spin-offs

*2026-07-19. A deliberate widening pass over (V) after `properties_of_V.md` /
`plan_V.md` froze the two-track plan. Five candidate ideas, each with a status
and a falsifiable next step. Ideas I and II are the headline: they expose a
literature axis every sweep so far missed, and may make Track A's A2
computation executable in software.*

## I. (V) is a mean-value statement for SYSTEMS OF DIAGONAL EQUATIONS [VERIFIED identity]

Since `s = (p−1)/d`, the subgroup is the set of d-th powers: `μ_s = (𝔽_p^×)^d`.
Substituting `a = x^d`:

  `P(ξ) = \frac1d\sum_{x∈𝔽_p^×} ψ\big(ξ_1 x^{d} + ξ_2 x^{2d} + \cdots + ξ_w x^{wd}\big)`,

and the energies transfer exactly:

  `d^{2k}\,R_k \;=\; \#\{(x,y)∈(𝔽_p^×)^{2k} : \textstyle\sum_i x_i^{jd} = \sum_i y_i^{jd},\ 1\le j\le w\}`

**[VERIFIED to the integer: p=41,d=2 → 12480 = 780·2⁴; p=97,d=3 → 163296 =
2016·3⁴.]** So (V) is equivalently: *the mean value of the lacunary Vinogradov
system with exponents in the arithmetic progression `d·{1,…,w}` over the full
multiplicative group is diagonal + annealed.* Three consequences:

1. **New literature axes, unsearched by sweeps #1–#13** (all sweeps searched
   "subgroup" formulations): systems of diagonal equations over finite fields
   (Weil 1949 counts diagonal equations by Jacobi sums; Davenport–Lewis
   simultaneous diagonal equations; the finite-field systems literature),
   sparse/fewnomial exponential sums and their moments (Bourgain's Mordell
   revisited, Cochrane–Pinner), and mixed-degree Vinogradov systems in char 0
   (Brandes–Parsell, Wooley) for structural transfer.
2. **The sparsity is FIXED (w monomials) while the degree grows (wd ~ w√p)** —
   exactly the shape fewnomial bounds (and OSV Remark 1.3) are sensitive to.
   The prize regime `w = Θ(s)` keeps sparsity = Θ(s): still growing, but the
   `k ≤ w` diagonal-exactness now reads as a *fewnomial moment identity*.
3. The FRI fold `x ↦ x²` acts on the exponent lattice `d·{1..w}` by doubling
   `d` — the tower is a sequence of diagonal systems with doubling common
   difference. (See V below.)

**Next step (cheap):** lit sweep #14, strands 1–2 of the prompt below.

## II. Jacobi sums / Stickelberger / Adolphson–Sperber: A2 may be a digit computation [ARGUED, high leverage]

Weil's original method evaluates diagonal-equation counts EXACTLY in Jacobi
sums. For the system above, `d^{2k}R_k` therefore has a closed form: main term
+ a finite sum over character tuples of products of Jacobi sums, each of known
archimedean size `p^{1/2}` per factor. Then:

- (V) becomes: *the Jacobi-sum products never conspire* — no character tuple
  makes the product achieve archimedean size ≫ the diagonal, beyond the
  resonant tuples (which are exactly the P4 selection-rule/pairing tuples).
- The **p-adic valuations of Gauss/Jacobi sums are EXACT combinatorics**
  (Stickelberger; Gross–Koblitz via p-adic Γ; Adolphson–Sperber Newton
  polygons; Wan's decomposition/generic-Newton-polygon theorems for
  L-functions of exponential sums — and our phase `Σξ_j x^{jd}` is a
  one-variable lacunary phase squarely inside that theory). The A2 target
  ("show the twist-isotypic weight is ≤ 5, reproducing the measured
  `p^{5/2}`") may reduce to a **digit-sum computation** — checkable in Sage,
  no arithmetic geometer required. The measured `p^{5/2}` and the Salié
  `d = 2` anomaly (P8/P9) become *predictions about digit sums* — a second,
  independent falsification channel.
- **Davenport–Hasse product relation**: the product `∏_{j<d} g(χρ^j)` over the
  full coset of characters trivial on `μ_s` has a closed form — this is a
  known EXACT identity about precisely the twist family `{T_j}` whose joint
  law is the missing object (P2/P18). It will not give joint independence by
  itself, but it is a nontrivial exact constraint on the family that the
  joint-Larsen formulation should incorporate.

**Next step:** sweep #14 strands 3–4; then attempt the w=2, k=3 Jacobi
decomposition symbolically (a Sage/Wolfram task, plan item A2′).

## III. OOD + rigidity: a conditional soundness theorem for STIR/WHIR [ARGUED, Track B]

Out-of-domain sampling analyses consume a list-size bound (that is their
circularity with the open problem). But the rigidity picture says the list is
not amorphous: the extremal family is the deg-≤m polynomial cosets (P5/P6).
**Conditional theorem target:** *if rigidity holds (lists beyond gas reach are
deg-≤m-coset-carried), then OOD-based protocols (STIR/WHIR shape) get full
soundness with the union bound taken only over the CONDENSATE — which is
proven-poly.* An OOD response at random `α ∉ μ_n` pins the deg-≤m impostor
family: a deg-≤m polynomial is determined by its structure, so the prover's
OOD answer either commits to one list element or breaks agreement. This
upgrades the detector program (passive flagging) to a *soundness proof
conditioned on one named conjecture* — the cleanest protocol consumption of
the rigidity work. **Next step:** state and prove the conditional lemma at
toy scale (extends B1; new plan item B6).

## IV. A2 goes numerical: zeta data instead of cohomology [ARGUED]

Via II, the twist-isotypic weights are readable from EXACT point counts of the
matching variety over `𝔽_p, 𝔽_{p²}, 𝔽_{p³}` — and with the Jacobi-sum closed
form these counts are products of known quantities, not brute-force
enumerations. A script that assembles the L-factor of the `k=3` stratum
symbolically would settle A2's `w=2` case *numerically-exactly* (integer
identities, not floating regression). **Next step:** after sweep #14 confirms
the decomposition shape, write `experiments/jacobi_weights_w2.py`.

## V. Hasse–Davenport down the FRI tower [SPECULATIVE]

The fold `x ↦ x²` doubles `d`, and the Hasse–Davenport lifting/product
relations connect Gauss sums across exactly such index changes. If the
Jacobi-sum expression of `R_k` at level `ℓ` relates to level `ℓ+1` by an HD
identity, the fold tower becomes an exact recursion on the arithmetic side —
the degree-reducing descent that `stepanov_cube.md` proved impossible
geometrically might exist *arithmetically* (on Gauss-sum valuations, where
squaring acts on characters, not on curves). Fragile, but it is the first
candidate mechanism for A4 (w-uniformity) that is not blocked by the
fold-blindness obstruction, because it lives on the dual side.
**Next step:** one falsifiable identity: express `R_2` at `(s, d)` and
`(s/2, 2d)` via Jacobi sums and check whether an HD relation links them —
a Sage afternoon.

## Priority ordering of the round

II > I > III > IV > V. II is the potential shortcut (A2 executable, second
falsification channel); I is its literature foundation; III is the best new
Track-B item; IV and V are concrete follow-ons gated on II.
