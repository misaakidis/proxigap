# A Stepanov attack on the ±1-cube / level-set kernel

*2026-07-19. A detailed, honest attack plan on the list-challenge kernel (K),
via its bounded-height-RS-codeword face (`coding_reframe.md`). The point of this
framing: the level-set reduction converts the `k = Θ(s)`-variable system (which
is [NOT FOUND] as Stepanov-for-systems) into a **2-variable curve** problem per
configuration — classical Stepanov / subgroup-points-on-a-curve territory — and
it is factorization-aware, so `s = 2^v` can enter (it must, `bilinear_2power.md`).
This is a plan with a stated open step and stated obstacles, not a proof.*

## Target

The dominant kernel term (w general, d = w+1) is the level-set count

  `P_{w+1} = Σ_A Y_A,   Y_A = #{c ≠ 0 : ∏_A(x) − c splits into w+1 distinct roots in μ_s}`,

`A` ranging over (w+1)-subsets of μ_s, `∏_A(x) = ∏_{a∈A}(x−a)`. Goal:
`Y_A ≤ poly(w)` for generic `A`, with the condensate (`∏_A = x^{w+1} − const`,
the μ_{2^j}-coset case) subtracted. Then `P_{w+1} ≤ (#A)·poly = poly · annealed`,
and the same for higher `d` (one algebraic layer up).

## Step 1 — reduce the value distribution to a collision count (single polynomial)

For a fixed `A`, the level sets of `f := ∏_A` on μ_s partition μ_s. Writing the
fiber sizes `n_c = |f^{-1}(c) ∩ μ_s|`,

  `Σ_c n_c = s`,  `Y_A = #{c : n_c = w+1}`,  and  `E(A) := Σ_c n_c(n_c−1) = #{(x,y)∈μ_s² : f(x)=f(y), x≠y}`.

Since each size-`(w+1)` fiber contributes `(w+1)w` to `E(A)`,

  **`Y_A ≤ E(A) / (w(w+1))`.**

So it suffices to bound the **collision count** `E(A)` — the number of `μ_s×μ_s`
points on the plane curve `Γ_A : f(x) = f(y)`. This is the crucial simplification:
`Y_A` (a value-distribution statistic of a degree-`(w+1)` polynomial) is controlled
by a **2-variable** subgroup-points-on-a-curve count, not a `k`-variable system.

## Step 2 — the curve, and its diagonal

`Γ_A : ∏_A(x) − ∏_A(y) = 0` factors as `(x − y)·G_A(x,y)`, `G_A` symmetric of
degree `2w` (the divided difference). The diagonal `x = y` gives `s` points (all
of μ_s). The content is the **off-diagonal** count

  `E'(A) = #{(x,y) ∈ μ_s² : G_A(x,y) = 0}`.

Annealed: a degree-`2w` curve meets μ_s×μ_s in `≈ (2w)·s²/p` points (each of the
`s` values of `x` gives `≤ 2w` roots `y`, a `1/p`-fraction of which lie in μ_s).
At `s ≈ √p`: annealed `E' ≈ 2w·s²/p ≈ 2w`. So the target is `E'(A) ≤ poly(w)` —
i.e. the off-diagonal collisions are annealed.

## Step 3 — the Stepanov auxiliary polynomial (per A)

Adapt Heath-Brown–Konyagin / Mit'kin (`#{x∈μ_s : g(x)∈μ_s}`) to the curve. At an
off-diagonal solution `(x,y)`: `x^s = 1`, `y^s = 1`, and `G_A(x,y) = 0`. Build

  `F(x,y) = Σ_{0≤i,j<I} c_{ij} x^i y^j · (x^s−1)^{a}(y^s−1)^{b} ·⟨corrections⟩`,

a nonzero polynomial of controlled bidegree `< D` that vanishes to order `≥ M` at
each off-diagonal μ_s-solution. The multiplicity `M` is manufactured, as in HBK,
by using `x^s ≡ 1`, `y^s ≡ 1` to trade high derivatives for low-degree
expressions on the curve, and the relation `G_A(x,y)=0` to reduce along `Γ_A`.
A nonzero `F` vanishing to order `M` at `E'(A)` points forces

  **`E'(A) · M ≤ D`,  hence  `E'(A) ≤ D/M`.**

Choosing `I, a, b, M` to balance (as in the classical single-variable case,
`M ≈ s/2`, `D ≈ s·poly(w)`) targets `E'(A) ≤ poly(w)`. The non-vanishing of `F`
is the usual crux (a Wronskian / linear-independence argument over 𝔽_p[x,y]).

## Step 4 — where `s = 2^v` must enter

Two places the 2-power structure is forced (and useful):

1. **The condensate is the curve degeneration.** When `∏_A = x^{w+1} − const`
   (the μ_{2^j}-coset A), `G_A(x,y)` acquires the subgroup symmetry `x ↦ ζx`,
   `Γ_A` degenerates (contains μ_s-cosets as components), and `E'(A)` is genuinely
   large — the Stepanov non-vanishing fails exactly there. This is *correct*: those
   `A` are the condensate, counted separately (Sivek, poly). The construction must
   detect and exclude precisely the `x^{w+1}−const` locus — and for `s = 2^v` that
   locus is the antipodal tower (clean), whereas for odd `q | s` extra degenerations
   appear (the μ_q-cosets, `bilinear_2power.md`) that a factorization-blind
   Stepanov would miss. So 2-power-ness enters as *which curve degenerations to
   subtract*.
2. **Degree reduction via the fold.** The bidegree `2w = Θ(s)` is the real enemy:
   subgroup-points-on-curve bounds (García–Voloch `|R∩(R+μ)|≤4|R|^{2/3}`,
   Corvaja–Zannier / Makarychev–Vyugin `≪ |R|^{2/3}`) scale with degree², so a
   naïve bound gives `(2w)²·s^{2/3}`, useless at `w = Θ(s)`. The fold `x ↦ x²`
   maps `Γ_A` on μ_{2^v} to a lower-degree curve on μ_{2^{v-1}} (the coefficients
   of `∏_A` push to `∏_{A²}` on the folded subgroup). Iterating down the tower is
   the mechanism to trade the single degree-`2w` curve for `v = log s` curves of
   bounded degree — the only route by which the Stepanov degree stays controlled.
   This is the load-bearing, and unverified, use of `s = 2^v`.

## Honest obstacle assessment

- **Fixed-A, bounded-w:** the 2-variable Stepanov for `E'(A) ≤ poly(w)` at
  `s ≈ √p` is *classical-adjacent* (HBK/Mit'kin/García–Voloch) and should be
  provable. This already gives the kernel for **bounded excess `w`** — a real, if
  narrow, new case.
- **Uniformity over the family {∏_A}:** the construction must be uniform in the
  coefficients of `∏_A`. The condensate (`x^{w+1}−const`) is the non-uniform
  locus; away from it the family is generic, but a *uniform* non-vanishing `F` is
  unwritten. **[open]**
- **`w = Θ(s)` (the deployed reserve regime):** the degree-`2w` curve defeats the
  naïve subgroup-curve bound; only the **fold-tower degree reduction** (Step 4.2)
  could rescue it, and that reduction is unproven. **[the real wall]**

## Lit-sweep-#12 validation of this plan

The recon confirms the obstacle map exactly:
- **Bounded `w`:** Makarychev–Vyugin / Corvaja–Zannier give
  `#{(x,y)∈μ_s² on curve} ≪ D³·|H|^{2/3}` (or `|H|²/p`) — so `E(A) ≤ poly(w)` at
  fixed degree `D = w+1`. **Closes bounded excess `w`**, as anticipated.
- **`w = Θ(s)`:** the same bound gives `D³·s^{2/3} ≍ s³·s^{2/3} = s^{11/3} ≫ s²`
  — *worse than trivial*. **[NOT FOUND]** — no subgroup-curve bound survives
  degree `Θ(|H|)`.
- **Fold-tower degree reduction (Step 4.2):** **[NOT FOUND]** — no precedent for
  relating a curve count on `μ_{2^v}` to a lower-degree one on `μ_{2^{v-1}}`; FRI
  fold identities are for codeword *evaluations*, not plane-curve point counts.
  This is confirmed as the single load-bearing gap.
- **Uniform-over-family Stepanov:** **[NOT FOUND]** (MV handles only scaling
  orbits of a fixed curve, not all `∏_A`).
- The level-set reduction `Y_A ≤ E(A)/(w(w+1))` and the interior/2-power/dual-cube
  inputs were independently **validated** (sweep #12 Part II).

## The fold-tower reduction is not just missing — it is structurally blocked for the gas [decisive]

A dedicated recon (Weil descent/GHS, trace-zero/Frobenius towers, Garcia–
Stichtenoth Kummer towers, Corvaja–Zannier, Igusa/motivic, Kummer surfaces)
confirms: **no precedent** reduces a subgroup-restricted plane-curve count under
`x ↦ x²`. The nearby "descent/tower/Frobenius" literatures optimize a *different*
morphism (constant-field Frobenius `x↦x^q`, or places of a function-field tower),
not the multiplicative squaring on `μ_s ⊂ 𝔽_p^×`. Corvaja–Zannier bounds exactly
`X ∩ μ_m²` but is **static in `m`** (`m↦2m` *worsens* it); there is no
degree-reducing recursion.

And there is an **algebraic obstruction**, not merely an absence: under the cover
`μ_s → μ_{s/2}`, `x ↦ x²`, a general `G(x,y) = Σ a_{ij}x^i y^j` pulls back to an
equation in `(u,v)=(x²,y²)` only after clearing radicals / taking a resultant in
the Kummer extension — which typically **raises** the bidegree. Degree *reduction*
requires `G` to already be a polynomial in `x², y²` — i.e. `G` **fold-invariant**.

**This is the punchline.** Fold-invariance is exactly what defines the
**condensate** (`∏_A = f(x²)`, the μ_{2^j}-coset locus). So the fold-tower degree
reduction works *precisely* on the condensate configurations — which we already
count in closed form (Sivek, poly) — and gives **no leverage on the gas** (the
generic, non-even `∏_A`), which is the entire open part. The fold route is
**structurally blocked for the gas by the same fold-invariance that defines the
condensate.** The fold is the axis of the *structure*, not a tool against the
*noise*.

## Verdict and first sub-goal

This framing is the most promising because its open step is an *equidistribution /
subgroup-curve* estimate (a tool we have in bounded degree), it is factorization-
aware (the condensate degenerations are exactly the odd/2-power coset loci), and
the level-set reduction has already removed the multivariate-system obstruction
that blocked the primal Dickson/Vinogradov route. It is **not** a proof: the
fold-tower degree reduction for `w = Θ(s)` is the load-bearing open lemma.

**Concrete first sub-goal (provable, worth doing):** prove `E'(A) ≤ C(w)` for a
*fixed generic* `A` at `s ≈ √p` via a 2-variable Stepanov / García–Voloch
argument — closing the kernel for **bounded `w`**, and pinning down exactly which
curve degenerations (the condensate loci) must be excluded. Then attack uniformity
over `A`, then the fold-tower degree reduction for large `w`. Feeds the LIST
challenge; independent of the MCA track.
