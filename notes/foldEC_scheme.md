# The fold-efficient-congruencing scheme (structural side, from scratch) (2026-07-21)

*Construction round. Build the μ_{2^v}-analogue of Wooley efficient congruencing as a formal
system. Inputs: `lit_sweep24 §2A` (EC needs TDI + congruence filtration + key inequality);
`kappa6_census_hua_comparison.md` (the dictionary: p-adic nesting ↔ fold tower, congruence classes
↔ antipodal cosets, key inequality ↔ ⅛-rung, ill-conditioned branch ↔ antipodal condensate).
Banked inputs used: diagonal [2]-descent [THM], `R_2=2s²−s` [Lean], Wick split
(`connected_lag_parseval.md`), antipodal condensate `E_ℂ=15s³−45s²+40s` (`char0_E_exact.md`),
excess monotonicity [THM]. Numerics: `experiments/fold_identity_check.py`. Adversarial: the
efficiency factor is the residual; the density caveat is real. Tags per discipline.*

Throughout: `μ_m ⊂ 𝔽_p^×` the order-`m` subgroup (`m=2^w | p−1`), fold `φ:x↦x²` (image `μ_{m/2}`,
2-to-1, fiber `{x,−x}`), `κ` the number of variables per side (`κ=3` is the prize), the system
```
(L)  Σ_{i=1}^κ x_i = Σ_i y_i,        (Q)  Σ_i x_i² = Σ_i y_i²,     x,y ∈ μ_m^κ,
R_κ(μ_m) = #solutions,   excess(μ_m) = R_κ − D_κ,   D_3 = 6s³−9s²+4s.
```

---

## 1. TDI + filtration + orthogonality, fold-style

**(TDI).** The system `(L),(Q)` is translation–dilation invariant: if `(x;y)` solves it, so does
`(qx+ξ; qy+ξ)` for `q∈𝔽_p^×, ξ∈𝔽_p` (both power sums are affine-covariant). The *dilation* part
`x↦qx` is the multiplicative action that preserves `μ_m` when `q∈μ_m` — the native symmetry.

**(Filtration = the fold tower).** The congruence filtration `p^a⊂p^{a+1}⊂⋯` of `ℤ`-EC is replaced
by the **2-adic fold tower**
```
μ_m = μ_{2^w} ⊃ μ_{2^{w−1}} ⊃ ⋯ ⊃ μ_2 = {±1} ⊃ μ_1,     φ^ℓ: μ_m ↠ μ_{m/2^ℓ}.
```
A "level-`ℓ` congruence class" is a coset of `μ_{2^ℓ}` in `μ_m` (there are `m/2^ℓ` of them); the
level-1 class is the **antipodal pair `{x,−x}=x·μ_2`** (the fold fiber). Refinement `ℓ→ℓ+1`
halves the class, mirroring `p^a→p^{a+1}`.

**(Orthogonality).** Additive characters `e_p(t_1 u + t_2 u²)` on `𝔽_p²` detect `(L),(Q)`:
`R_κ = (1/p²)Σ_{t}|P(t)|^{2κ}`, `P(t)=Σ_{x∈μ_m}e_p(t_1x+t_2x²)` — the corpus's seed.

---

## 2. The fold identity — the engine [THEOREM, verified exactly]

Fixing the folded (level-1) values `c_i=x_i²∈μ_{m/2}` turns `(Q)` into the **linear** constraint
`Σc=Σd` on `μ_{m/2}`, and `(L)` into a **signed square-root** constraint. Let `√c∈μ_m` be a fixed
root of `c` (the other is `−√c`), and
```
M(c,u) = #{ε∈{±1}^κ : Σ_i ε_i√c_i = u}     (antipodal sign-count),
⟨M(c),M(c')⟩ = Σ_u M(c,u)M(c',u) = #{ε,ε'∈{±1}^κ : Σ_i ε_i√c_i = Σ_j ε'_j√c'_j}.
```
> **Fold identity.**  `R_κ(μ_m) = Σ_{c,c'∈μ_{m/2}^κ : Σc=Σc'} ⟨M(c),M(c')⟩.`

**Verified** (`fold_identity_check.py`, exact integers, `κ=2,3`, four primes): e.g.
`p=97,m=16,κ=3`: `R_direct=R_fold=23776` (`D_3=22336`, excess `1440`); `κ=2`: `496=496=D_2`.

This is the fold-EC recursion base: the degree-2 mean value on `μ_m` = a **one-linear-constraint**
mean value on the folded group `μ_{m/2}` (`Σc=Σc'`), weighted by the **antipodal signed-root
collision count** `⟨M(c),M(c')⟩`. The missing second constraint (`Σc²=Σc'²`) reappears when `c` is
folded again — the tower telescopes.

---

## 3. The conditioned mean values `K_{a,b}` (Wooley shape)

Let `f_ℓ(t;χ)=Σ_{x∈χ·μ_{2^ℓ}}e_p(t_1x+t_2x²)` be the level-`ℓ`-conditioned sum on a coset `χ`.
Mirroring Wooley's two-index `K_{a,b}(X)` (one block pinned coarse at level `a`, one fine at `b>a`),
define for the `κ=3` system
```
K_{a,b} := max_{χ_a,χ_b}  (1/p²) Σ_t | f_a(t;χ_a) |²·| f_b(t;χ_b) |²·|P(t)|²      (0 ≤ a ≤ b ≤ w),
```
so `K_{0,0}=R_3(μ_m)` (nothing pinned; `μ_{2^0}=μ_1` cosets are points ⇒ full sum reappears after
summing cosets) and `K_{w,w}` pins to single points (the diagonal). The **fold-congruencing step**
pushes conditioning one level finer using the identity of §2: matching `(Q)` among level-`a`-pinned
variables forces them (via `x²=y² ⟹ x=±y`) into a common level-`(a+1)` **antipodal-refined** class.
The clean combinatorial content lives in the fold identity, so we state the key inequality there.

---

## 4. The KEY INEQUALITY (fold-congruencing step) — the central conjecture

Split the fold-identity sum by the arithmetic type of the vanishing signed-root relation
`Σε_i√c_i − Σε'_j√c'_j ≡ 0`:

- **CONDENSATE (concentrated / ill-conditioned):** the relation holds **in char 0** — i.e. the
  multiset `{ε_i√c_i}∪{−ε'_j√c'_j}` of `2κ` roots of unity in `μ_m` is a genuine vanishing sum,
  hence (Lam–Leung / `char0_E_exact.md §2`) an **antipodal pairing** `{ω,−ω}`. These are
  `p`-independent and **exactly enumerable**: the char-0 count is `E_ℂ = 15s³−45s²+40s`.
- **GAS (well-conditioned / spread):** the relation holds **only mod `p`** (a `p`-specific
  coincidence, not antipodal). This is the excess residual.

> **Key Inequality (conjecture, fold-EC efficiency).** For `m=2^w ≈ √p`, there is a fixed
> efficiency gain `θ>0` (`2^{−θ}<1`) such that the GAS part of the off-diagonal obeys
> ```
>   Σ_{c,c' : Σc=Σc',  relation is mod-p-only}  ⟨M(c),M(c')⟩_conn  ≤  2^{−θ} · 8 · excess(μ_{m/2}),
> ```
> and hence, adding the exactly-counted condensate `Cond(m) ≤ E_ℂ`-scale,
> ```
>   excess(μ_m)  ≤  8·(1+2^{−θ})·excess(μ_{m/2})  +  Cond(m).      (★)
> ```
> Equivalently the descent form: `excess(μ_{m/2}) ≥ (1/8)(1−o(1))·excess(μ_m) − Cond`, i.e. the
> **⅛-rung with an efficient (non-lossy) constant** — Wooley's efficient key inequality verbatim,
> with the ill-conditioned branch **banked** rather than fought.

Normalizations: the `8=2^κ⁻... = 2³` is forced (`D_3(m)=8D_3(m/2)+O(m²)`; the fold multiplies the
`κ=3` diagonal degrees of freedom by `2^κ/2^{...}` — the same `(s/2)³=s³/8` scaling as the ladder).
`2^{−θ}` is the *efficiency*: naive coset splitting gives `θ=0` (the lossy `×2/rung`); Wooley's
gain is `θ>0` bounded below along the tower with `Σ_rung 2^{−θ_r}=O(1)`.

---

## 5. What is PROVED from banked facts, and the exact residual

**(P1) The fold identity §2** — exact, verified. `[THM]`

**(P2) κ=2 is exact — the efficiency step is VOID at `w=2`.** For `κ=2`, `(L),(Q)` pin the pair
`{x_1,x_2}` as a multiset over `𝔽_p` (an algebraic identity, no room for a mod-`p`-only coincidence),
so `R_2=D_2=2s²−s`, `excess₂≡0` — the **GAS is empty** and (★) holds with the residual term zero.
Verified (`fold_identity_check.py`: `R_2=D_2` at every prime). So the scheme's residual efficiency
step is *correctly void* at the base degree — the mandatory κ=2 sanity. `[THM, banked R_2]`

**(P3) The condensate branch is banked exactly.** By `char0_E_exact.md §2`, a vanishing sum of
roots of unity in `μ_{2^v}` is exactly an antipodal cancellation, counted by `E_ℂ=15s³−45s²+40s`
(Lean target; verified `s≤256`). So `Cond(m)` in (★) is **not an adversary to be bounded — it is
enumerated.** This is the corpus's decisive advantage over `ℤ`-EC, where the ill-conditioned branch
must be shown rare by hand. `[THM/enumerated]`

**(P4) The diagonal / symmetric part is loss-free.** The `c'=c` diagonal and the antipodal-matched
symmetric part of `⟨M(c),M(c')⟩` are exactly the `(ℤ/2)^κ`-symmetric pieces handled by **diagonal
[2]-descent** (`[2]_*𝓕_j=𝓕_j⊕𝓕_j^{[−1]}`, loss-free `[THM]`) and reproduced in closed form by the
**Wick + κ₄κ₂ split** (`connected_lag_parseval.md §3`: `= 42s³−135s²+124s`). So the main term needs
no bound. `[THM]`

**(P5) Excess monotonicity** `excess(μ_{m/2}) ≤ excess(μ_m)` gives the trivial direction of (★) (the
`θ=0`, lossy inequality) unconditionally `[THM]` — the scheme must *beat* it by the gain `2^{−θ}`.

> **THE EXACT RESIDUAL STEP.** The single unproved ingredient is the **GAS efficiency** in the Key
> Inequality: that the mod-`p`-only signed-root collisions `⟨M(c),M(c')⟩_conn` (the well-conditioned,
> non-antipodal off-diagonal) sum to `≤ 2^{−θ}·8·excess(μ_{m/2})` with a fixed gain `θ>0`,
> `Σ_rung 2^{−θ_r}=O(1)`. This is *identically* the corpus's open per-rung `δ_N` / connected
> `κ₆`-cancellation (`connected_lag_parseval.md §5`) — now re-expressed as Wooley's efficient key
> inequality, with the ill-conditioned branch removed (P3) and the diagonal removed (P4). Measured
> support (`kappa6_census_hua_comparison.md`): the GAS is `~s^{2.2}` (mean), worst-case `≤ O(s³)`
> with room, localized on `~s^{0.7}` antipodal classes — the efficiency holds numerically; it is the
> *proof* of the constant `θ>0` uniform along the tower that is open.

---

## 6. Bookkeeping checks

**κ=2 (must be exact):** fold identity gives `R_2=D_2=2s²−s`; GAS empty; (★) exact with residual 0.
Verified `120,496` at `s=8,16`. ✓

**The `w=2` rung (the seed):** `κ=3`, one fold step `μ_m→μ_{m/2}`. Diagonal `8D_3(m/2)=8(6(m/2)³−…)`
matches `D_3(m)` to leading order (`6m³`); the condensate `Cond(m)` is the antipodal `E_ℂ`-part; the
GAS is the measured `excess ~ s^{2.2}`. At the critical prime the fold identity reproduces the exact
`excess` (`1440` at `p=97,s=16`), so the rung bookkeeping is exact — only the *bound* on the GAS is
conjectural. ✓

**Adversarial caveats (honest).**
1. **Density.** `μ_m` is `1/√p`-sparse with no `ℤ`-lift, so the level-`ℓ` classes (cosets of
   `μ_{2^ℓ}`) are thin — `ℤ`-EC's concentration input (each class richly populated) is *absent*.
   This is exactly why classical EC "does not apply to subgroups." The scheme's answer:
   `kappa6_census §1` shows the subgroup *truth* (`s^{2.2}`) is far below the interval (`s³log s`),
   so the transfer needs only "subgroup `≤` interval", not full EC strength — but this softening is
   an *assessment*, not a proof; the residual `θ>0` still must be established in the sparse setting.
2. **The `8` is scheme-level, not proven tight.** (★)'s constant `8(1+2^{−θ})` reproduces the ladder
   `(s/2)³=s³/8`; a wrong efficiency (`θ=0`) gives only the lossy monotonicity (P5), i.e. the
   `s^{7/2}` ceiling of `anchored_ladder_field_design.md §1c` — the scheme does **not** close the
   prize without `θ>0`.
3. **`K_{a,b}` exponential-sum form (§3) not fully reconciled with the fold identity (§2).** The
   combinatorial engine (§2) is exact and carries all content; the operator/mean-value packaging (§3)
   is stated schematically and its TDI-Hölder recursion is *not* verified to reproduce §2 term-by-term
   — a gap to close before quoting `K_{a,b}` recursions.

---

## 7. Net

The fold provides a **native 2-adic congruencing structure** and an **exact base identity** (§2,
verified): the degree-2 mean value on `μ_m` is a one-constraint mean value on `μ_{m/2}` weighted by
antipodal signed-root collisions. The EC dichotomy is realized as **char-0 (condensate, antipodal,
BANKED exact `E_ℂ`) vs mod-`p` (gas, well-conditioned, residual)** — and Wooley's hard ill-conditioned
branch is, here, *exactly enumerated* rather than fought. Proved from banked facts: the identity, the
κ=2 exactness (residual void at base degree), the condensate count, the loss-free diagonal ([2]-descent
+ Wick). **The single residual is the GAS efficiency `θ>0` — the fold-analogue of Wooley's efficient
key inequality, identical to the corpus's open `δ_N`/`κ₆` cancellation.** The construction's value is
that it names the missing step as *one bounded-below efficiency constant along the 2-adic fold tower*,
with the two hardest classical obstacles (ill-conditioned concentration, diagonal mixing) already
banked — the cleanest statement yet of exactly what a proof must supply.

### External statement worth a targeted check
A **subgroup / fold analogue of Wooley's efficient key inequality**: a fixed `θ>0`, uniform along the
2-adic fold tower of `μ_{2^v}`, bounding the mod-`p`-only (non-antipodal) signed-root collisions by
`2^{−θ}·8·excess(μ_{m/2})`. Adjacent templates: Wooley *Nested efficient congruencing* (LMS 2019);
Guo–Zorin-Kranich finite-field parabola decoupling. Contacts: Wooley, Pierce, Guo.
