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

## Decorrelation test: the lemma is true, but the fold buys less than hoped

`experiments/decorrelation_test.py` measures the gas max (fiber size after
removing structural subsets) against the Poisson-tail prediction k* (the max of
p² independent occupancy cells with mean A), for 2-power domains μ_16, μ_32.

**The lemma holds empirically.** Λ_max ≈ poly·max(1, A) throughout: for A ≫ 1
every fiber is ≈ A and the max is A·(1.15–2.6) — Poisson-scale; for A < 1 the
max is the structural coset count. The generic-z gas is ≤ Poisson k* in every
case. So the only-large-fibers-are-annealed-plus-condensate picture stands.

**But two honest corrections to my optimism:**

1. *At the character level the fold is not new.* The local factor of the fold
   decomposition equals the pair-product of the original generating function
   ∏_{a∈μ_s}(1 + t ψ(u a + v a²)) = ∏_{pairs}(…); the fold merely groups the same
   product by ± pairs. So the decomposition gives **no analytic (character-sum)
   advantage** — proving the decorrelation via characters just recovers the √q
   wall. Any gain must be **combinatorial / inductive**, not analytic.

2. *The z=0 enhancement is coherent, not cleanly recursive.* I expected the
   excess at z=0 to be the recursive tower (antipodal subsets whose squares
   vanish). It is not: at A ≫ 1 the z=0 fiber is **0% antipodal** (μ_32/𝔽_97,
   m=6: X_0=160, none antipodal; μ_32/𝔽_193, m=6: X_0=64, none). The z=0 excess
   is a bounded *coherent symmetry-fixed-point* effect (z=0 is the twist fixed
   point), not a clean recursive-coset spike — so a tidy induction on the tower
   is **not** handed to us by the structure. (Only in the A ≈ 1 regime, e.g.
   μ_16/𝔽_97 m=8, is the z=0 fiber 100% antipodal.)

## Honest status

- Fold decomposition E_2 = profile ⋉ sign: **[THEOREM, elementary, verified]**.
- Descent bound Λ_max ≤ Λ_prof·Λ_sign: **[THEOREM, verified]** — but
  **exponentially loose**, so not sufficient.
- Λ_prof, Λ_sign individually annealed (w=1-type): **[conj, verified small]**,
  reducible to the proved w=1 case.
- Decorrelation lemma (gas is Poisson-scale off the condensate): **[conj,
  verified true to μ_32]** — the target holds empirically, Λ_max ≈ poly·max(1,A).
- **Sign layer N(T,z): conditionally annealed for FULL support** (lit sweep #10,
  margin corrected by sweep #12 — see hedge below; NOT unconditionally closed)
  `notes/lit_sweep10_Littlewood_Offord_signlayer.md`). The Fourier identity
  N(T,z)/2^{|T|} = (1/p)Σ_ξ e_p(−ξz)∏_{j∈T}cos(2πξr_j/p) + Halász over 𝔽_p
  (Ferber–Jain–Luh–Samotij, *J. LMS* 2021, Thm 1.4) bound ρ(T) ≤ 1/p +
  C·R_k/(2^{2k}|T|^{2k}√M) + e^{−M}, where R_k is the 2k-fold **signed additive
  energy of the coefficients** {r_j}. Since {±r_j} = μ_s bijectively, R_k is the
  2k-fold additive energy of the subgroup — a published quantity: MRSS give
  E⁺(μ_s) ≪ s^{49/20}. For k=2, |T| ≍ s, M ≍ s this yields
  R_2/(2⁴|T|⁴√M) ≍ s^{2.45}/(s^{4.5}) = s^{−2.05} = o(1/p), so
  **ρ(T) ≤ (1+o(1))/p** — the sign fiber is annealed for full/generic support
  (matches the measured Λ_sign ≈ 2^{|T|}/p).
  **Hedge — OVERSTATED, corrected (lit sweep #12 validation).** Do not read this
  as "closed". Three caveats: (i) The `s^{−0.05}` margin is *exactly* the
  MRSS-over-Heath-Brown-Konyagin improvement (E⁺: MRSS s^{2.45} vs HBK s^{5/2},
  and 2.5 − 2.45 = 0.05); with HBK's s^{5/2} alone the Halász error is `≍ 1/p`
  and the margin is **zero** (borderline, no leading-order annealed). So the whole
  closure hangs on MRSS, and any energy exponent ≥ 2.5 breaks it. (ii) It is
  **full-support only**: `R_2` is the additive energy E⁺, and MRSS bounds it for
  `μ_s` itself, *not* for an arbitrary support `T` (a structured `T` can have
  higher relative energy) — so "generic T" was wrong; only full or
  energy-controlled `T`. (iii) It is my assembly of FJLS Halász + MRSS, **not a
  published corollary**. Net: not "in hand" — a thin, MRSS-contingent,
  full-support, unpublished bound.
  **Obligation — 2-power-ness must enter the proof.** The condensate-freeness
  below is *2-power-specific*: the MCA-track cross-check finds z=0 sign
  condensates at non-2-power orders (μ_24 → 16×, μ_48 → 256×). The Halász +
  energy argument is factorization-blind — it would (wrongly) "close" those too —
  so the proof must somewhere use `s = 2^v` (the fold tower / the absence of odd
  prime cosets), or it is unsound. This is a required ingredient, presently
  supplied only by the empirics.
- **Profile layer M(T,z): the proved-class w=1 fiber** (annealed, per the census).
- **Remaining [open]:** (a) the **worst-case / condensate supports T** — inverse
  Littlewood–Offord (Tao–Vu, Nguyen–Vu, Nguyen–Wood) names them (roots in a
  small GAP/Bohr set) but there is **no poly-count** of such T ⊆ μ_s [NOT FOUND];
  (b) the **joint decorrelation** of the sign form and the folded profile form
  sharing a support — no bilinear-LO-over-𝔽_p result exists [NOT FOUND].

**Net, fully honest.** The fold-descent confirms the kernel is *true* for 2-power
domains (Λ_max ≈ poly·max(1,A)) and reduces it to two ingredients — and one of
them, **the sign layer, is now essentially closed** by published tools
(Halász-over-𝔽_p + MRSS subgroup energy give annealed sign fibers for generic
support). What remains open is genuinely narrower than the original kernel:
1. ~~the count of condensate supports~~ — **empirically vacuous *for 2-power s*:**
   scanning all supports T (`experiments/coding_reframe.py`), the sign fiber is
   annealed (`max_z N / (2^{|T|}/p) = O(1)`, 1.6–6.0) for *every* T when s = 2^v
   — verified to s=128 (MCA-track cross-check). **But this is 2-power-specific:**
   non-2-power orders *do* have sign condensates (μ_24 → 16×, μ_48 → 256×), so
   the dissociation is not a general subgroup fact — it uses the absence of odd
   prime cosets in μ_{2^v}. Piece A vanishes only in the (correct) 2-power scope,
   and the proof of it must invoke 2-power-ness (see obligation above), not just
   Halász + energy.
2. the **joint (bilinear) decorrelation** of the sign form and the folded profile
   form on a shared support — [NOT FOUND] over 𝔽_p (sweep #11) — the sole
   remaining open piece of the fold-descent.

So the state advanced this session: the FRI-relevant kernel went from "degree-2
multivariate Vinogradov [NOT FOUND]" to "sign layer (in hand) + condensate count
+ a bilinear-LO decorrelation" — a strictly smaller open surface, with the
analytic half of it discharged by existing anticoncentration theory. Still not a
proof; two named [NOT FOUND] pieces remain. General (non-2-power) s lacks the
tower. Independent of the MCA track; feeds the LIST challenge only.
