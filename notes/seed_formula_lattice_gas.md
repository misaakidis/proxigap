# The seed formula, and why our object is a lattice gas (Matsubara–Matsuda) with an uncertainty principle

*2026-07-21. The main derivation of the day, w-general and verified, plus its exact placement in
the lattice-gas / spin framework the two referenced papers formalize. The physics is not
analogy here — the partition-function equivalence is Matsubara–Matsuda's theorem, and the
seed-pinning mechanism is a Fourier uncertainty principle. Scripts: `experiments/seed_formula.py`,
`accumulation_scaling.py`. Companion to `crystallization_measured.md`,
`accumulation_and_the_w2_caveat.md`.*

---

## 1. The seed formula (w-general, derived and verified)

Write the syndrome as the low-frequency DFT of the occupation: `p_j(M) = Σ_{i∈M} ζ^{ij} =
\hat{1_M}(j)`, so `z = (\hat{1_M}(1),…,\hat{1_M}(w))` fixes the **first `w` Fourier modes** of
the weight-`m` indicator. Let `d₀ =` least power of two exceeding `w`, and partition `μ_n` into
`n/d₀` cosets of `μ_{d₀}`.

> **Lemma (core-invisibility) [THM].** A `μ_{d₀}`-coset has `\hat{1}(j) = ζ^{aj}·d₀·[d₀ \mid j]`,
> so `p_j = 0` for all `j = 1..w` (since `0 < j < d₀`). A full coset lives entirely in the
> frequencies that are multiples of `d₀` — invisible to modes `1..w`.
> *Verified: `w = 2,3,4,6`, `d₀ = 4,8`, all cosets.*

> **Theorem (fibre = seed) [THM].** Writing `M = core(M) ⊔ seed(M)` with `core` = the union of
> the fully-occupied cosets, `p_j(M) = p_j(seed(M))` for `j = 1..w`. The fibre of `M` depends
> **only on its seed**. *Verified: `p(M) = p(seed(M))` for every subset in every tested case.*

> **Exact fibre formula.** With `t(S)` = number of cosets the seed touches,
> ```
>     G(z)  =  Σ_{valid seeds S : p(S)=z}  C( n/d₀ − t(S), (m−|S|)/d₀ ) .
> ```
> The empty seed gives the condensate `Λ₀ = C(n/d₀, m/d₀)`; nonempty seeds give the gas.

So the fibre distribution **factorizes**: the seed carries all the low-frequency (syndrome)
content, and the core is a *free* choice of high-frequency coset fillings. The count is
(low-frequency structure fixed by the seed) × (free high-frequency coset completions).

## 2. Matsubara–Matsuda: this is a lattice gas, exactly

Matsubara & Matsuda (*A Lattice Model of Liquid Helium, I*, PTP 16, 569, 1956) prove the grand
partition function of a hard-core lattice boson gas **equals** that of a spin-½ system in a
field. Our object is literally that model: `μ_n` is the lattice, an `m`-subset `M` is a
hard-core occupation (each site 0/1), `|M| = m` fixes the magnetization, and the syndrome `z`
fixes the low-momentum density modes. Their dictionary transfers verbatim:

| Matsubara–Matsuda | here |
|---|---|
| off-diagonal (XY) order = superfluid | equidistributed `G(z)` = liquid, `Λ_max = poly` |
| diagonal (Ising) order = crystal, density modulation at a wavevector | a syndrome `z*` with anomalous `G(z*)`, `Λ_max` super-poly |
| the ordered wavevector | the peak syndrome — measured **commensurate** (`z=0`/coset strata) |

This is why the crystallization language of `ROTON_SOFTENING.md` and
`crystallization_measured.md` is legitimate rather than metaphorical: the partition-function
equivalence is a theorem, and "crystallization" is diagonal long-range order in the exact spin
image. The measured fact that the peak is always commensurate (`crystallization_measured.md`)
is, in this language, that the only diagonal order available is at lattice-commensurate
wavevectors — the condensate — which the torsion-coset theorem bounds.

## 3. The seed-pinning mechanism is a Fourier uncertainty principle

The sharpest measured signal (`accumulation_scaling.py`): at fixed `(n,m)`, as `w` grows,
`max_z #{seeds : p(S)=z}` collapses to `1` and `Λ_max` collapses to `O(1)`:

```
    n=16, m=8:   Λ_max = 198, 8, 6, 2, 2, 2, 2   for w = 1..7
    n=16, m=10:  Λ_max = 136, 5, 3, 1, 1, 1, 1
```

The reason is a **DFT uncertainty principle**: fixing more low-frequency Fourier coefficients of
a sparse (weight-`m`) 0/1 function pins it. This is exactly formulation (R5): a difference
`1_M − 1_{M'}` with vanishing DFT on `w+1` consecutive frequencies must be "spread", so few such
`M, M'` coexist. And it is exactly where the **2-power domain fights back**: Tao's uncertainty
principle `|supp f| + |supp \hat f| ≥ n+1` is sharp only for **prime** `n`; for `n = 2^v` it
fails badly, and the functions that defeat it are precisely the **subgroup/coset indicators** —
the cores of §1. So:

> The seed-pinning that would force `Λ_max = O(1)` is a Fourier uncertainty principle; the cores
> (coset fillings) are exactly the low-uncertainty functions that a 2-power group admits, and
> they are the condensate. **The uncertainty principle holds on the seeds (which contain no full
> coset) and fails on the cores (which are unions of cosets).** This is `THE_ROOT.md`'s
> "2-smoothness is the enemy" made quantitative: the enemy is precisely the failure of the DFT
> uncertainty principle on `ℤ/2^v`, confined to the coset sublattice.

> **⚠ CORRECTION (2026-07-21, later same day).** The paragraph below calls this reformulation a
> *route*. That was over-optimistic and is **downgraded to a restatement**. Uncertainty principles
> bound `|supp f|` *from below*; converting a count of collisions into an UP statement passes
> through the differences `δ = 1_M − 1_{M'}`, and an UP lower bound on `|supp δ|` **is** the
> minimum-distance property — which we proved caps exactly at Johnson (GV = Johnson). So the UP
> route *is* the distance route. Donoho–Stark (`|supp f|·|supp f̂| ≥ n`, valid on every abelian
> group) is far too weak here in any case: our `m ≈ n/2` is not sparse, and it yields only
> `|supp δ| ≥ 1`. What would be needed is the **structural/inverse** version ("any `δ` whose `δ̂`
> vanishes on `w+1` frequencies is close to coset structure"), and the corpus already records
> **no inverse theorem** (`ace3daa`), consistent with counting-genericity.
>
> **One thing survives and is worth keeping:** Donoho–Stark's **equality case is exactly the
> coset indicators** — so the condensate is precisely the UP-extremal set. That is an independent
> structural confirmation of core-invisibility, from a third direction.

This reframes the residue cleanly: **prove a restricted uncertainty principle — that a weight-`m`
seed (no full `μ_{d₀}`-coset) with `w` prescribed low-frequency modes is nearly determined
(poly-few).** The cores are handled separately (coset counting, `dim H`). This is a concrete,
`μ_n`-specific statement, immune to the parabola witness (which is not a 2-power subgroup), and
it is the polynomial-method target of `PROOF_STRATEGY.md` §3 in Fourier clothing.

## 4. Starling flocks (Attanasi et al., Nat. Phys. 2014): the non-Poisson structure has a source

The starling paper shows a broken continuous symmetry with a **conserved conjugate** yields
undamped, *inertial* (ballistic) propagation — `∂_t²φ = c_s²∇²φ` — rather than diffusion; the
system *remembers*. The relevance is to the Poisson-vs-structured tension
(`PHYSICS_REALITIES.md` §3): a purely thermal (Poisson) gas would have no memory, but we measure
the gas is **not** pure Poisson — it carries structured translate-cluster content
(`crystallization_measured.md` §4). The starling mechanism names the origin: a conservation law
(here, the exact `|M|=m` and the coset/high-frequency structure conserved by core-invisibility)
produces inertial, non-thermal structure. The condensate + its translates are the "inertial"
(remembered) part; the residual is the thermal part. This is consistent with the two-fluid
split and explains *why* the gas is not structureless Poisson — the caveat that made the naive
cluster-expansion-because-Poisson argument fail.

## 5. Net

- **[THM, w-general, verified]** the core-invisibility lemma and the exact seed formula
  `G(z) = Σ_seeds C(n/d₀−t, (m−|S|)/d₀)`; the fibre depends only on the seed.
- **[Exact framing]** our object is the Matsubara–Matsuda lattice gas / spin-½ model;
  crystallization = diagonal order; the measured commensurate peak = lattice-commensurate order
  = the condensate.
- **[Reformulation]** residue ⟺ a **restricted DFT uncertainty principle** on seeds (weight-`m`,
  no full coset, `w` fixed low modes ⟹ poly-few); cores handled by coset counting. This is
  `μ_n`-specific, parabola-immune, and is the §3 polynomial-method target in Fourier form.
- **[MEASURED, small n]** seed-pinning: `max seeds/fibre → 1` and `Λ_max → O(1)` as `w` grows —
  the uncertainty principle in action, but at `w` outside the (empty-for-small-`n`) challenge
  window. Transfer to `w = γn` at large `n` is untested; it is the residue.
- **[Analogy, sourced]** the gas's non-Poisson structure is the "inertial/remembered" part
  (starling), consistent with the two-fluid split and with why Poisson-based convergence fails.
