# Can we compose the proved edges into a proof? — the assembled conditional theorem

*2026-07-20. Auditing `objects.md` and `notes/RESULTS.md` for whether the banked
edges compose into a proof of the smooth-domain prize. **Answer: they compose into
a complete *conditional* proof — a proof skeleton in which every plumbing step is
[THEOREM]/[Lean] or a bounded [DERIV], and exactly ONE mathematical input is open:
the conditioned mean-energy bound (face (c) / the δ_N family / (V) Layer 2). They do
NOT compose into an unconditional proof, because that one input is genuinely open
(= Bourgain Problem 5 at the critical size), and the cross-domain search
(`lit_sweep19`) confirms no external tool closes it.** This note writes the skeleton
down explicitly so the single hole is unambiguous.*

## Target

Smooth-domain prize: `Λ_max(m) ≤ poly(s)·max(1,A)` for `𝒟 = μ_s`, `s=2^v`, at the
prize radius (`w = Θ(s)`, constant rate).

## The chain, each step tagged with its banked edge

| # | Step | What it gives | Status / source |
|---|---|---|---|
| **1** | **Locator correspondence** | `Λ_max = max_z X_z`: the RS list = the max `E_w`-fiber, *exactly* (bijection both ways). Reduces the list challenge to a fiber-count. | **[THEOREM, Lean]** `Proxigap/Locator.lean` |
| **2** | **Fold split of the Vinogradov system** | `R_κ(w,μ_s) = Σ_{(c,c')∈Sol} S(c,c')`; `a↦a²` folds `(w,s)→(w/2,s/2)`, a `t=log₂w`-rung tower. | **[THEOREM]** verified 48/48, `fold_moment_recursion.md` §1 |
| **3** | **Diagonal-exactness + `2^κ` bookkeeping** | each rung's diagonal contributes exactly (`R_k=D_k` for `k≤w`; the `2^κ` normalization is loss-free); `D_3=6s³−9s²+4s`, `E_ℂ=15s³−45s²+40s` closed-form. | **[THEOREM, Lean]** `PowerSumRigidity.lean`, `D3Assembly.lean`, `Char0Assembly.lean` |
| **4** | **Char-0 antipodal baseline** | over `ℂ` the only vanishing signed sums are antipodal (Lam–Leung at 2) — the exact baseline the excess is measured against. | **[THEOREM, Lean]** `ConverseBase.lean` `vanishing_iff` |
| **5** | **Fixed-`w` tilted-Halász closure** | at *fixed* `w`, `Λ_max ≤ C_{w,ρ}(p^w/s)max(1,A)` — closes the base/low-`w` rung; the decoupling layer is Lean. | **[PROVED paper + Lean]** `halasz_w2_proof.md`, `TiltedDecoupling.lean` |
| **6** | **Fixed-`w` signed anti-concentration** | `S ≤ 32p²/s² + p²e^{−s/8}` (`O(p^w/s^w)` general) — the arithmetic input of step 5, resting only on step 3. | **[THEOREM]** `halasz_w2_proof.md` |
| **⋆** | **Per-rung off-diagonal bound** `δ_N ≤ O(1)` | the tower's *only* non-bookkeeping content: the fold's off-diagonal excess per rung is bounded. Binding case `w=2` = **face (c)**. | **[OPEN]** — `targetE_facec_conditioned_energy_attack.md`, `fold_moment_recursion.md` §14 |

## The assembled statement

> **Conditional theorem.** *Assume `δ_N ≤ O(1)` uniformly per rung (steps ⋆; the
> binding case is face (c) at `w=2`). Then the smooth-domain prize holds:*
> `Λ_max ≤ poly(s)·max(1,A)` *for `μ_s`, `s=2^v`, `w=Θ(s)`.*
>
> *Proof.* Step 1 reduces to the max fiber; step 2 folds the `w=Θ(s)` system down a
> `log₂w`-rung tower; steps 3–4 make each rung's diagonal exact and loss-free; step ⋆
> bounds each rung's off-diagonal by `(1+δ_N)`, so the tower multiplies to
> `∏(1+O(1)) = poly(s)`; steps 5–6 close the base rung. ∎ (modulo the two [DERIV]
> plumbing gaps below.)

**Every step except ⋆ is [THEOREM]/[Lean]** — so the *entire* mathematical content of
the smooth-domain prize is concentrated in the single input ⋆, and ⋆ is now known
(this session) to be a **pure mean/aggregate-energy bound with no condensate tail**
(`targetE_facec_conditioned_energy_attack.md` Addendum 2), whose unconditioned case
is published (MRSS/HBK) and whose conditioned mean is measured non-inflating (ratio
`≤1.11`, including at the worst prime).

## Honest gaps in the plumbing (secondary, not the crux)

The skeleton has two [DERIV] joints that are *not* the open core but must be
acknowledged before calling it a clean reduction:

1. **The tower base is a small subgroup.** For `w=Θ(s)` the fold lands on
   `μ_{s·2/w} = μ_{O(1)}`, so the fixed-`w` Halász closure (step 5, needs `s` large)
   does not literally apply at the base; the base is instead a direct terminal
   estimate (`fold_moment_recursion.md` §11.3, `R_κ(1,μ_c)/D ≈ κ^{(c−1)/2}/p` poly).
   **[DERIV]**, not [THEOREM]. (Alternatively: stop the descent at `w=2` on `μ_{√s}`,
   where step 5 *does* apply, at the cost of `√s`-size — a bookkeeping choice.)
2. **Inter-power-of-two `w`.** The fold natively gives `w=2^j`; the deployed
   `w=(1−δ−ρ)n` is `Θ(n)` but not exactly a power of two. Covered in principle by the
   direction-(b) bookkeeping but **not re-verified** (`targetE_w2_to_wn_transfer.md`).

Both are poly-loss bookkeeping (inside (V)'s slack), not the `s^{2/3}` gap. The
`s^{2/3}` gap lives entirely in ⋆.

## Why the open input cannot be composed away (the honest ceiling)

Every banked edge that touches the core is a **reduction TO** ⋆, not a proof OF it:

- the conic route `R_3 ≤ s^{11/3}` and the record `6s³+O(s^{18/5})` are the *best
  bounds*, still `s^{2/3}`/`s^{3/5}` above ⋆'s target — and `targetE_stepanov_ceiling.md`
  proves the Stepanov ceiling is **exact** (no degree/subgroup-only argument beats it);
- the assembly conjecture `|⟨C3_J,C3_J'⟩| ≪ p^{6+ε}(p−1)^{5/2}` is literally "⋆ in
  final form" **[OPEN]**;
- (V) Layer 1 is [THEOREM/CITED] (Katz–Tiep), Layer 2 (coset mixing) **[OPEN]** = ⋆;
- `lit_sweep19` (cross-domain: Salié / folded-RS / dual-BCH / arithmetic-geometry /
  STARK-FRI) finds **nothing** that beats `s^{11/3}` or closes ⋆ — strong convergent
  validation that ⋆ is the true floor, its best-lead being a *method*
  (Stepanov-on-average over the `(u,v)` pencil), not an importable theorem.

So no composition of proved edges closes ⋆; they all pass through it. **This is the
ceiling: the corpus can assemble the whole prize around a single open lemma, and that
lemma is a named-hard critical-density problem.**

## The hole ⋆, in spectral form: it is the `|P|` equidistribution law (= Layer 2)

The frequency-side analysis (`P(ξ)=Σ_{a∈μ_s}ψ(ξ_1a+ξ_2a²)`, which is exactly the
`G(t,u)` of `targetE_facec_conditioned_energy_attack.md`) pins ⋆ sharply:

`R_3 = (1/p²) Σ_ξ |P(ξ)|^6`, and **`R_3 = 6s³ ⟺ |P(ξ)|/√s → complex Gaussian`**
(`E|Z|^6 = 3! = 6`). So the sharp form of ⋆ is the **equidistribution law** of the
family `{P(ξ)}` — precisely `(V)` Layer 2 / the assembly conjecture
`|⟨C3_J,C3_J'⟩| ≪ p^{6+ε}(p−1)^{5/2}` (RESULTS.md Track B/C, "the sole open core").
**The analytic face (c) (conditioned mean energy, FJLS) and the geometric Layer 2
(Deligne–Katz monodromy) are the same hole, two lenses.** Three facts this session
verified about it:

1. **The mass is in the moderate-deviation band, not the tail** (measured): the near-
   coherent tail `λ≥s^{0.9}` carries `~0.4%` of `Σ|P|^6`; the proved 4th moment
   controls only `λ≲√s` (`~2%`); the content is `λ∈[√s, s^{0.7}]`. **Consequences:**
   near-coherence rigidity / Diophantine / auxiliary-polynomial attacks target the
   wrong `~0.4%`; and moment-interpolation (`R_2`+Chebyshev) is *provably* excluded —
   truth decays like `e^{−λ²/s}` (verified: `N(λ)≈p²e^{−λ²/s}`), Chebyshev only
   polynomially. **The right target is bulk equidistribution → the monodromy route.**
   The FJLS/face-(c) route is *compatible* with this (it is aggregate/mean, not near-
   coherence rigidity; its sub-Gaussian `M`-term reaches the `e^{−λ²/s}` tail), and it
   targets the ≍-form `R_3≤Cs³`; the sharp `C=6` is the full equidistribution.

2. **Orbit quantization (a free sharpening, Lean-connected)** [VERIFIED]:
   `a↦ζa` gives `P(ζξ_1,ζ²ξ_2)=P(ξ_1,ξ_2)`, so `|P|` is constant on twisted
   `μ_s`-orbits — the frequency-side dual of `fiber_card_twist` (`Rigidity.lean`,
   Lean). Verified: `|G(ζt,ζ²u)|=|G(t,u)|` to `4·10⁻¹⁵`, and the large-values set is
   **orbit-closed** (2000/2000 cells: full orbit above threshold). So the `~22000`
   large cells at `s=32` are `~690` orbits of size `s` — `N(λ)` is quantized, turning
   the top of the range into a **finite orbit-dichotomy** ("≤ one non-trivial orbit
   near-coherent") rather than a counting estimate.

3. **A genuine alternative to bounding — classify (Idea 4).** The accident is exactly
   the `ℂ→𝔽_p` collapse `ℤ[ζ_{2^v}]=ℤ[ζ_{2^{v-1}}]⊕ζℤ[ζ_{2^{v-1}}]` → two conditions
   over `ℂ`, one mod `p` (since `ζ∈𝔽_p`), governed by which root `ζ`. The char-0
   baseline is already the Lean-checked exact count `E_ℂ=15s³−45s²+40s`
   (`Char0Assembly.lean`); the open part is a **Lam–Leung-style char-`p` classification
   of 6-term vanishing sums on 2-power domains** — count them exactly (as `R_2` was),
   rather than bound analytically. This is the fallback if the monodromy joint-Larsen
   step stalls.

**None of this changes the composition's verdict** — ⋆ remains the single hole — but it
identifies ⋆ as a *bulk-equidistribution law* (so the monodromy route is the natural
one), hands a free orbit-quantization (Lean-connected), and names the char-`p`
classification alternative. The corpus was right to call Layer 2 the sole open core;
the spectral profile confirms it and says where the mass is.

## Net

> **We CAN compose a proof — a conditional one.** The smooth-domain prize is
> `⟸ face (c)` with *every other step* [THEOREM] or [Lean] (locator, fold split,
> diagonal-exactness, antipodal baseline, fixed-`w` closure), plus two poly-loss
> [DERIV] joints. **We CANNOT compose an unconditional proof**, because face (c) is
> genuinely open (= Bourgain P5 at `√p`), and no banked edge or external tool closes
> it — they all reduce to it.

The value of the composition is exactly this: it certifies that **there is only one
hole**, names it precisely (a mean/aggregate-energy bound, no tail, unconditioned
case published), and shows the entire rest of the smooth-domain prize is already
assembled. The remaining work is not "prove several things" — it is "prove face (c)",
by the one live method the search leaves standing (Stepanov-on-average over the
pencil, `lit_sweep19` / `lit_sweep17`).

## Status

| item | status |
|---|---|
| composition into a **conditional** proof (skeleton, one hole) | **[THEOREM-of-reductions]** — steps 1–6 banked |
| the single hole = face (c) = δ_N family = (V) Layer 2 | **[OPEN]** — the sole mathematical input |
| two plumbing joints (small-subgroup base; inter-`2^j` `w`) | **[DERIV]** — poly-loss, not the crux |
| unconditional proof by composing banked edges | **impossible** — all edges reduce to the hole |
| the hole is closable by any banked/external tool | **[NO]** — `lit_sweep19`, Stepanov ceiling exact |
