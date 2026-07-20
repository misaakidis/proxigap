# Annulus R_3: can Shkredov's E_3 method extend the anchor below p^{3/4}? (2026-07-20)

*Builds on `notes/anchored_ladder_field_design.md` (the two-speed ladder) and
`notes/lit_sweep20_pointwise_FF_circle_annulus.md` §1A/A2 + "Annulus question".
Task: does Shkredov FFA 30 (2014) — additive `E_3` asymptotic in the annulus —
extend to the Vinogradov `R_3`, and does it move the ladder anchor down from
`p^{3/4}`? Numerics reuse `experiments/ladder_rung_census.py`. Tags per discipline.*

---

## 0. What Shkredov's `E_3` actually is (normalization pinned)

Shkredov's `E_3(Γ)` is the **third additive energy**, not "one linear equation":
```
E_3(Γ) = Σ_λ r_{Γ−Γ}(λ)³ = #{x_1−x_2 = x_3−x_4 = x_5−x_6 : x_i ∈ Γ}
       = (1/p²) Σ_{a+b+c=0} |Γ̂(a)|²|Γ̂(b)|²|Γ̂(c)|²,   Γ̂(a)=Σ_{x∈Γ}e_p(ax).
```
Three equal differences = **two LINEAR constraints** among six variables ⟹ annealed
main term `|Γ|^6/p²` — this is why the sweep's `s^6/p²` is correct (verified by the
Fourier identity above; the coordinator's "one linear equation" is a slip — it is two).
`M(Γ) := max_{a≠0}|Γ̂(a)|` is the max **linear** exponential sum over `Γ`.

**Contrast with the programme's `R_3`** (the object we care about):
```
R_3 = #{Σa = Σb, Σa² = Σb² : a,b ∈ μ_s³} = (1/p²)Σ_{t,w}|P(t,w)|^6,
      P(t,w)=Σ_{a∈μ_s}e_p(ta+wa²).
```
Both are sixth moments with the SAME annealed term `N_3 = s^6/p²`, and both carry a
genuine diagonal (`E_3`: the `λ=0`/near-diagonal `O(s³)`; `R_3`: `D_3=6s³−9s²+4s`).
**The difference is the constraint type:** `E_3` has TWO LINEAR constraints (equal
differences); `R_3` has ONE LINEAR + ONE QUADRATIC (`Σa` and `Σa²`). Equivalently,
`R_3` is the `E`-type sixth moment of the **parabola-lift** `B = {(a,a²):a∈μ_s} ⊂ 𝔽_p²`,
`R_3 = (1/p²)Σ_{ξ∈𝔽_p²}|B̂(ξ)|^6`, where `E_3(Γ)` is the sixth moment of `Γ ⊂ 𝔽_p`.
The quadratic constraint is exactly what makes `R_3` hard and `E_3` (comparatively) not.

---

## 1. Where Shkredov's `E_3` asymptotic is nontrivial (s-range verdict)

```
E_3(Γ) = s^6/p² + O(s³ log³s) + O(p^{1/3} M^{4/3} s^{5/3} log³s),   M ≪ s^{5/8+o(1)} (Kerr–Shparlinski, s>p^{1/4}).
```
Require each error `= o(s^6/p²)`:
- **diagonal term** `s³log³s = o(s^6/p²) ⟺ p² = o(s³) ⟺ s ≫ p^{2/3}` (M-INDEPENDENT).
- **M-term**, with `M≪s^{5/8}`: `p^{1/3}s^{5/6}s^{5/3} = p^{1/3}s^{5/2} = o(s^6/p²) ⟺ p^{7/3}=o(s^{7/2}) ⟺ s ≫ p^{2/3}`.

Both floor at **`p^{2/3}`** — and the diagonal floor is unconditional (independent of `M`
quality): below `p^{2/3}` the `s³` term alone exceeds the main term, because there the
diagonal genuinely dominates (`s³ ≥ s^6/p² ⟺ s ≤ p^{2/3}`). At `s=p^{2/3}` the Kerr–
Shparlinski `M`-term is exactly borderline (`M∼p^{5/12}`, threshold `p^{5/12}`), so even a
perfect `M`-bound cannot push below `p^{2/3}`.

> **Verdict 1.** Shkredov's `E_3` asymptotic is nontrivial precisely for
> **`s ∈ (p^{2/3+ε}, p^{3/4})`** — the **upper half** of the annulus. This is exactly
> the **Rung-dense** range of `anchored_ladder_field_design.md §1(c)`. The lower half
> `(√p, p^{2/3})` (the Rung-critical range where the prize lives) is untouched **even
> for the additive `E_3`**: there `N_3` is not the main term, so an `N_3`-asymptotic is
> vacuous by construction.

So the sweep's "partial refutation" is precise: the annulus is covered for additive
sixth-moment statistics only *down to `p^{2/3}`*, not to `√p`.

---

## 2. Does the method extend to the joint `R_3`? (structural verdict)

The programme decomposition `R_3 = Σ_{u,v} N(u,v)²` (`N(u,v)=#{a∈μ_s³: Σa=u,Σa²=v}`)
is the `𝔽_p²`-analogue of `E_2`-over-differences. Walk the four requested points.

**(a) The analogous operator EXISTS.** Shkredov's engine is the convolution-by-`Γ`
operator on `ℓ²(𝔽_p)`; its eigenvalues are `Γ̂(a)`, **constant on the `d=(p−1)/s` cosets
`aΓ`** (multiplicity `s`), and `E_3 = tr` of a Schatten-3-type functional in these
eigenvalues. The `R_3` analogue is **convolution-by-`B`** on `ℓ²(𝔽_p²)`, `B` = the
parabola-lift; eigenvalues `P(t,w)`, and `R_3 = ‖P‖_6^6`. The coset structure lifts: `P`
is constant on the **twisted-dilation orbits** `(t,w) ↦ (tγ, wγ²)`, `γ∈μ_s` (orbit size
`~s`, `~p²/s` orbits) — the exact 2D analogue (this is the corpus's brainstorm-B orbit
invariant). **The operator/eigenvalue/multiplicity scaffold transfers.**

**(b)+(c) The bootstrap input is present and EXACT.** Shkredov feeds the fourth moment
`E_2(Γ)` (additive energy) into the sixth-moment bootstrap, and only has it as a *bound*
(`E_2 ≈ s^{5/2}`). The `R_3` analogue of `E_2(Γ)` is the **fourth moment of `P`**,
`(1/p²)Σ_{t,w}|P|^4 = R_2 = 2s²−s` — **EXACT and Lean-proved** (`Proxigap/DiagonalEnergy.lean`).
This is *strictly better* than Shkredov's situation: the bootstrap input the method needs
is not just available, it is the sharpest possible (`R_2 = D_2` exactly, no error term).

**(d) Where it breaks: the `M`-input becomes the mixed-quadratic pointwise sum.** The
method's off-diagonal error is controlled by the max eigenvalue. For `R_3` that is
```
M_2 := max_{(t,w)≠(0,0)} |P(t,w)| = max_{(t,w)≠0} |Σ_{a∈μ_s} e_p(ta+wa²)|.
```
This is **exactly the corpus's missing input (II)** — the pointwise wall. Two sub-cases:
- `w=0` (pure linear, `P(t,0)=Γ̂(t)`): Kerr–Shparlinski `≪ s^{5/8}` — available.
- `w≠0` (**mixed** quadratic, the generic case): completing the square,
  `P(t,w) = e_p(−t²/4w) Σ_{y∈μ_s+t/2w} e_p(w y²)` — a pure quadratic phase over an
  **additively-shifted** subgroup `μ_s + c`. Shifted-subgroup sums are the Bourgain
  Problem-5 wall; **no pointwise power-saving is known at `s≈√p`.**

So the break is precisely at `M_2` for the mixed phase. But note two mitigations that
matter for the ANCHOR (not the prize):

1. **In the range `s ∈ (p^{2/3}, p^{3/4})`** the subgroup is well above `√p`. Ostafe–
   Shparlinski–Voloch (`lit_sweep20 §A5`, arXiv:2211.07739) give, for a **genuine**
   subgroup `G` of order `τ ≥ p^{3/7+ε}` and any fixed `f` of degree `n`,
   `Σ_{x∈G}e_p(f(x)) ≪ τ p^{−η_n(ε)}`. Our sum `Σ_{a∈μ_s}e_p(ta+wa²)` **is** over the
   genuine subgroup `μ_s` with fixed `f(a)=wa²+ta` (deg 2), and `p^{2/3} > p^{3/7}`, so
   OSV *applies in this range* and supplies a power-saving `M_2 ≪ s·p^{−η_2(ε)}`.
   **CAVEAT [must verify]:** the sweep flags OSV for the specific mixed phase "case-by-
   case, not packaged"; the exponent `η_2(ε)` and its degradation as `τ→p^{3/7}` must be
   checked against the method's required threshold. (The completion view above shows the
   sum is *also* a shifted-subgroup sum, which is hard — so whether OSV's genuine-subgroup
   form or the shifted-subgroup obstruction governs at `p^{2/3}` is the crux to confirm.)
2. **Below `p^{2/3}` (incl. `√p`) the method is inapplicable regardless of `M_2`,** because
   `N_3` is not the main term there (`D_3 ≫ N_3`). Even a full pointwise resolution
   `M_2 ≤ θs` (constant saving) gives only `R_3 ≤ M_2²R_2 + N_3 ≈ θ²s²·2s² = O(s^4)` by
   crude Hölder at `√p` — NOT `s³`. The prize needs **square-root cancellation**
   `M_2 ≲ √s` (handoff's "`√(s log p)`"), far beyond OSV's `s·p^{−η}`. So no version of
   this method reaches the prize at `√p`.

> **Verdict 2 (structural).** Shkredov's operator method transfers structurally to `R_3`
> — operator, eigenvalues, multiplicity, and the bootstrap input (`R_2 = 2s²−s`, exact,
> *better* than his) are all in hand. The single missing ingredient is a **uniform
> pointwise bound on the mixed quadratic sum `M_2 = max_{(t,w)≠0}|Σ_{a∈μ_s}e_p(ta+wa²)|`**,
> and it is needed **only in the range `s ∈ (p^{2/3+ε}, p^{3/4})`** to extend the anchor,
> where OSV (τ ≥ p^{3/7+ε}) is a *candidate* supplier (verification pending). The method
> **cannot** reach below `p^{2/3}`.

### The clean conditional statement (the extension, if the lemma holds)

> **Conditional Anchor-Extension.** *Assume* `M_2(s,p) := max_{(t,w)≠(0,0)}|Σ_{a∈μ_s}
> e_p(ta+wa²)| ≪ s·p^{−η}` for some fixed `η>0`, uniformly for `s ∈ (p^{2/3+ε}, p^{3/4})`
> (a specific OSV-type mixed-quadratic subgroup bound). *Then*, via Shkredov's operator
> bootstrap with the exact input `R_2 = 2s²−s`,
> ```
> R_3(μ_s) = (1+o(1)) N_3 = (1+o(1)) s^6/p²   for   s ∈ (p^{2/3+ε}, p^{3/4}),
> ```
> i.e. `excess(μ_s) = (1+o(1))N_3`. **This moves the ladder anchor from `p^{3/4}` down to
> `p^{2/3+ε}`**, closing the entire Rung-dense open family.

The **exact missing lemma** is the mixed-quadratic pointwise bound above — a *specific,
checkable* OSV-adjacent statement, NOT the full `√p` wall, and NOT square-root cancellation.

---

## 3. Ladder budget & field design with the extended anchor

### The anchor extension makes the SINGLE (1/8)-rung reach the prize

`anchored_ladder_field_design.md §1(c)` found: anchored at `s_0=p^{3/4}`, even the ideal
uniform `(1/8)`-rung reaches only `R_3(√p) ≤ Cs^{7/2}` (because `excess(s_0)≈N_3(s_0)=
s_0^6/p²` and `8^{−R}·excess(s_0) = s_0³p^{−1/2} = p^{7/4}`). **With the anchor at
`s_0 = p^{2/3+ε}`** (the two-fluid crossover, where `N_3 ≈ s_0³`, i.e. `ρ_exc=O(1)`):
```
excess(√p) ≤ Π(1+ε_r)·8^{−R}·excess(s_0),   R = log_2(p^{2/3+ε}/p^{1/2}) = (1/6+ε)log_2 p,
8^{−R} = p^{−(1/2+3ε)},   excess(s_0) ≈ N_3(p^{2/3+ε}) = p^{2+6ε},
⟹  excess(√p) ≤ O(1)·p^{−(1/2+3ε)}·p^{2+6ε} = O(p^{3/2+3ε}) = O(s^{3+6ε}).
```
> **Budget verdict.** The conditional extension **dissolves the two-speed complication**.
> With the anchor at the crossover `p^{2/3+ε}`, the *single* uniform `(1/8)`-rung (the
> Rung-critical / δ_N ask, `~(1/6)log_2 p` rungs) suffices to reach `R_3(√p) ≤ C_ε
> s^{3+6ε}` — the prize up to `ε` in the exponent. The Rung-dense `(1/64)`-family is no
> longer a separate open ask; it is replaced by the Shkredov+OSV extension. **Open work
> shrinks from "two rung families across `(√p,p^{3/4})`" to "one δ_N rung family across
> `(√p,p^{2/3})` + verify one mixed-quadratic pointwise lemma."**

### Numeric support (`ladder_rung_census.py`)

`excess/N_3` is measured `≈ 0.8–1.1` **robustly across the whole dense/annulus range**,
and `R_3/N_3 → 1` as `s` deepens (fixed check, `s=64,128`):

| `s` | `p` | `s≈p^α` | `R_3/N_3` | `D_3/N_3` | `excess/N_3` |
|---|---|---|---|---|---|
| 64 | 769 | 0.63 | 14.0 | 13.2 | **0.78** |
| 64 | 449 | 0.68 | 5.34 | 4.51 | **0.83** |
| 64 | 193 | 0.79 | 1.69 | 0.83 | **0.86** |
| 128 | 2689 | 0.61 | 21.6 | 20.4 | **1.14** |
| 128 | 641 | 0.75 | 2.10 | 1.16 | **0.94** |
| 128 | 257 | 0.87 | 1.13 | 0.19 | **0.94** |

`excess ≈ N_3` holds even down to `α≈0.61` (just below `p^{2/3}`), directly supporting the
conjectured `excess(s_0)=(1+o(1))N_3` anchor condition that the extension needs. (A clean
`R_3/N_3→1` display requires `s ≫ p^{2/3}` with margin, empty for `s≤256` at enumerable
`p`; the `excess/N_3≈1` invariant is the cleaner and sufficient witness.)

### Deployed-field table update (conditional extension `p^{3/4} → p^{2/3+ε}`)

| field | `p` | 2-part | `p^{3/4}` | `p^{2/3}` | uncond. provable (`≥p^{3/4}`) | **newly provable (conditional, `[p^{2/3},p^{3/4}]`)** |
|---|---|---|---|---|---|---|
| **BabyBear** `15·2^27+1` | `2^{30.9}` | `2^{27}` | `2^{23.2}` | `2^{20.6}` | `2^{24}–2^{27}` | **`2^{21}–2^{23}`** (3 octaves) |
| **KoalaBear** `2^{31}−2^{24}+1` | `2^{31.0}` | `2^{24}` | `2^{23.2}` | `2^{20.7}` | `2^{24}` | **`2^{21}–2^{23}`** |
| **Goldilocks** `2^{64}−2^{32}+1` | `2^{64}` | `2^{32}` | `2^{48}` | `2^{42.7}` | none | **still none** (`2^{32} < 2^{42.7}`) |
| provable-domain `3·2^{30}+1` | `2^{31.6}` | `2^{30}` | `2^{23.7}` | `2^{21.1}` | `2^{24}–2^{30}` | **`2^{22}–2^{23}`** (widens band to `2^{21}–2^{30}`) |

> **Field verdict.** The conditional extension newly certifies the **`2^{21}–2^{23}`
> domain band on all 31-bit deployed fields** (BabyBear, KoalaBear) — the mid-size NTT
> domains real deployments actually use. **Goldilocks gains nothing** (its 2-part `2^{32}`
> is below even `p^{2/3}=2^{42.7}`): every Goldilocks domain remains in the critical/below
> zone — structurally the hardest field, unchanged. The `2^{15}–2^{20}` band and all of
> Goldilocks stay open (Rung-critical / below `p^{2/3}`).

---

## 4. Honest verdict

- **E_3 (additive):** annulus covered **only down to `p^{2/3}`** — upper half — floored by
  the M-independent diagonal term. Sweep's "partial refutation" is exactly this half.
- **R_3 (Vinogradov):** the operator method transfers structurally, with the bootstrap
  input **already exact** (`R_2=2s²−s`, Lean). The one gap is the pointwise mixed-quadratic
  bound `M_2 ≪ s·p^{−η}`, needed only on `(p^{2/3+ε},p^{3/4})`; **OSV (τ≥p^{3/7+ε}) is a
  concrete candidate but must be verified for the specific phase `wa²+ta`** (the completion
  to a shifted-subgroup sum is the reason to doubt it — resolve this first).
- **Payoff if the lemma holds:** anchor `p^{3/4} → p^{2/3+ε}`; the two-speed ladder
  collapses to a **single** `(1/8)` δ_N rung family that now **reaches the prize**
  `R_3(√p) ≤ C_ε s^{3+6ε}`; deployed `2^{21}–2^{23}` bands become provable.
- **Hard limit:** nothing here (or in Shkredov, or OSV) touches `s ≤ p^{2/3}`. The prize
  at `√p` and the δ_N rung across `(√p,p^{2/3})` remain the genuine open core, and the
  pointwise input the prize itself needs is **square-root cancellation** (`M_2 ≲ √s`),
  far beyond any medium-size-subgroup method.

### External statement needing verification (priority)
**Ostafe–Shparlinski–Voloch for the mixed phase.** Confirm whether arXiv:2211.07739 (or
its lineage: Bourgain–Chang, Macourt–Shkredov–Shparlinski) yields
`max_{t,(w≠0)} |Σ_{a∈μ_s} e_p(ta+wa²)| ≪ s·p^{−η}` with an explicit `η>0` uniform for
`s ∈ (p^{2/3+ε}, p^{3/4})`, for the genuine-subgroup sum with a *fixed inhomogeneous
quadratic* — and whether the shifted-subgroup completion (`Σ_{y∈μ_s+c}e_p(wy²)`) blocks
it. This single check decides whether the anchor extension is real. Contacts (sweep #20):
Shkredov, Shparlinski, Kerr.
