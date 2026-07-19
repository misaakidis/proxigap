# Fold-tower descent: reducing the w=2 kernel to a correlation of two w=1 problems

*2026-07-19. A candidate route to the open list-challenge kernel for smooth
(2-power) domains μ_{2^v}, using the FRI fold as the descent axis. The
decomposition is exact and verified; the closing lemma is not proved, and the
naive product bound is shown here to be exponentially loose — so this reframes
the kernel, it does not solve it. Honest throughout.*

## The decomposition (exact)

For s = 2^v the fold a ↦ a² is 2-to-1 from μ_s onto μ_{s/2}, pairing {a, −a}
(since −1 = ζ^{s/2} ∈ μ_s). Index μ_{s/2} by j = 0,…,s/2−1 with b_j = ζ^{2j},
representative roots r_j = ζ^j, so the pair over b_j is {r_j, −r_j}. Given an
m-subset M, its **fold profile** is π_j = |M ∩ {r_j, −r_j}| ∈ {0,1,2}. Then

  Σ_{a∈M} a² = Σ_j π_j b_j            (a w=1 sum on μ_{s/2}),
  Σ_{a∈M} a  = Σ_{j: π_j=1} ε_j r_j   (a *signed* w=1 sum; pairs cancel, ε_j=±1),
  |M| = Σ_j π_j = m,

and M ↔ (π, ε) is a bijection. So **E_2 factors along the fold**: fixing
E_2(M) = (z_1, z_2) splits into
- a **profile** condition Σ_j π_j b_j = z_2 — an E_1 map with multiplicities
  {0,1,2} on the folded subgroup μ_{s/2}; and
- a **sign** condition Σ_{π_j=1} ε_j r_j = z_1 — a signed subset-sum over the
  representatives, on the support T = {j : π_j = 1}.

This is the protocol's own even/odd split: f(x)=f_even(x²)+x·f_odd(x²). The FRI
fold axis is the descent axis of the fiber. (Third appearance of the fold:
condensate = coset tower = fold tower = descent.)

## Verified (`experiments/fold_descent_test.py`)

The decomposition and the descent bound Λ_max(E_2, μ_s) ≤ Λ_prof · Λ_sign hold
exactly (μ_8, μ_16 over 𝔽_17 and 𝔽_97), with

  Λ_prof = max_{z_2} #{profiles π of weight m : Σπ_j b_j = z_2},
  Λ_sign = max_{T, z_1} #{ε ∈ {±1}^T : Σ_{j∈T} ε_j r_j = z_1}.

Both are poly at these sizes (Λ_sign ≈ annealed 2^{|T|}/p, no bad support
found; Λ_prof is the multiset-E_1 fiber, near-annealed), and the E_2 max sits at
z = 0 (the condensate).

## The honest problem: the product bound is exponentially loose

Λ_prof and Λ_sign are individually poly-relative-to-*their own* annealed values,
but those annealed values are exponential in s:

  Λ_prof ≈ (#profiles)/p ≈ 3^{s/2}/p,   Λ_sign ≈ 2^{s/2}/p,

so the product bound is ≈ (√6)^s/p² ≈ 2.449^s/p², whereas the truth is
Λ_max ≈ 2^s/p². The union-over-profiles bound is therefore loose by a factor
≈ (2.449/2)^s = 1.22^s — matching the observed ~10–30× gap at s=16, and
diverging with s. **So the loose product does not close the bound.** The descent
gives the right *structure*, not a sufficient inequality by itself.

## What the descent actually buys, and the closing lemma

The value is not the product bound; it is that **E_2 on μ_s is a coupling of two
w=1 problems** — the profile E_1 on μ_{s/2} and the signed E_1 on the support —
joined only through the support T = {π = 1}. If the two layers were independent,
the E_2 fiber would be their convolution and annealed. All the hardness is the
*correlation*: does a large profile fiber (many π at z_2) coincide with a large
sign fiber (many ε at z_1) on the *same* supports?

  **Closing lemma (target, unproved).** Uniformly over z_2, the profiles π with
  Σπ_j b_j = z_2 have signed-sum fibers Σ_{π=1} ε_j r_j = z_1 that telescope to
  the annealed count — i.e. the two w=1 layers decorrelate off the coset
  condensate.

This is a **relative / joint w=1 statement**: everything in it is degree-1 (linear
power sums, signed subset sums), the regime the census and the w=1 theory already
show is annealed. That is the reason to prefer it over the direct object: the
sweep-#9 obstruction was that B(a),C(a) are *degree-≥2* polynomials in free
variables (Dickson), where Stepanov-for-systems is [NOT FOUND]. The descent
replaces the degree-2 coupling by a **degree-1 correlation along the fold**,
which is a genuinely more structured — and plausibly more tractable — target.

## Honest status

- Fold decomposition E_2 = profile ⋉ sign: **[THEOREM, elementary, verified]**.
- Descent bound Λ_max ≤ Λ_prof·Λ_sign: **[THEOREM, verified]** — but
  **exponentially loose**, so not sufficient.
- Λ_prof, Λ_sign individually annealed (w=1-type): **[conj, verified small]**,
  reducible to the proved w=1 case.
- The closing lemma (decorrelation of the two w=1 layers off the condensate):
  **[open]** — the real target, now a degree-1 correlation statement on the fold
  tower, not a degree-2 multivariate Vinogradov. Induction w → w−1 down the
  tower would then close all w for 2-power domains, base case w=1 (proved).

Reframes the kernel for the FRI-relevant (2-power) domains onto the fold axis and
into the degree-1 world; does not solve it. General (non-2-power) s lacks the
clean tower. Independent of the MCA track; feeds the LIST challenge only.
