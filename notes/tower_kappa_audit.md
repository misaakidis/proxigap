# Fold-tower per-rung `κ` audit — discharging Theorem B's hedge

*2026-07-20. Audits whether every rung the FJLS→`δ_N` route needs clears OSV Theorem B's
threshold (`osv_missing_input_II.md` §6). Sources: `fold_moment_recursion.md` §§1–2,11,19;
`targetE_deltaN_unification.md`; `smooth_prize_composition.md`. Companion to
`censusA_conditioned_Rk_attempt.md` (the forced-Gauss second proof). Tags per corpus discipline;
~50% retraction rate. **This note discharges the hedge PARTIALLY: OSV closes the per-rung `δ_N`
on the near-critical density band; the sub-`p^{3/7}` tail and the `κ=3` conic face are NOT reached.**

---

## 0. Verdict (read first)

- **The tower is FIXED-`κ`** [fold §11.2, verified]: a rung sends `(w,n)→(w/2,n/2)` and **leaves
  `κ` unchanged**. So "which `κ`" is a property of the *target*, not the rung. Two targets:
  - **Conic / 6th-moment face:** `κ=3`, `w=2` — the sharp `R_3≤Cs³`. Every rung has `κ=3`.
  - **List max-fiber face:** `κ=m=Θ(n)=Θ(√p)`, `w=Θ(n)` [fold §11.2: "the agreement parameter is
    `κ=m=Θ(n)` and `w=Θ(n)`"]. Every rung has `κ=Θ(√p)`.

- **The `κ>81` threshold (T1) is satisfied on the LIST face at every rung** (`κ=Θ(√p)≫81`) and
  **fails outright on the conic face** (`κ=3`). FJLS applicability (`80kM≤2κ`) tells the same story:
  satisfiable at `2κ=Θ(√p)`, **vacuous at `2κ=6`**.

- **The binding constraint is NOT `κ` — it is OSV's subgroup-size floor (T2): `n_j≥p^{3/7+ε}`.**
  The fold halves the subgroup each rung, so T2 holds only for the **top `≈(1/14)log₂p` of the
  `≈(1/2)log₂p` rungs — the near-critical band `ρ_j∈[p^{−1/14},1]` (≈ the top 1/7)**. Below
  `p^{3/7}` the descent is subcritical and outside OSV's proven range.

- **Composed result (list face).** locator[THM] + fold split[THM] + diagonal-exactness[THM] +
  **OSV per-rung `δ_N` on the critical band `[p^{3/7},√p]` [THM, on OSV]** + subcritical tail
  [DERIV/MM] + fixed-`w` base[THM] ⟹ the smooth-domain **LIST** bound `Λ_max≤poly(s)·max(1,A)`
  becomes unconditional **on the hard near-critical band**, discharging `smooth_prize_composition.md`'s
  hole ⋆ there. Two residuals remain: (i) the **sub-`p^{3/7}` sparse tail at list-`κ`**
  (OSV out of range; the corpus's density-fold/MM covers it at `κ=3` but its extension to
  `κ=Θ(√p)` is **[DERIV], not verified**), and (ii) the two plumbing joints (small-subgroup base,
  inter-`2^j` `w`).

- **NOT reached: the `κ=3` conic face `R_3≤Cs³`.** It is a separate low-moment object, off the
  list tower. The `max²·ℓ⁴` route needs `η≥1/4` (square-root cancellation); OSV gives `η=1/54`,
  the measured truth is `≈0.20`; **both `<1/4`** (`osv` §1b/§7). Unreached, unconditionally.

---

## 1. The rung recurrence and the fixed-`κ` fact

Fold split [THM, verified 48/48]: `R_κ(w,μ_n)=Σ_{(c,c')∈Sol}S(c,c')`, `Sol` = even-layer solutions
(the `⌈w/2⌉` conditions `Σc_i^l=Σc'^l_i`), `S` = signed sign-layer count over the `2κ` reps. The map
`a↦a²` folds `(w,n)→(⌊w/2⌋,n/2)`. **`κ` is invariant** (a `κ`-tuple folds to a `κ`-tuple —
fold §11.2). Iterating `t=log₂w` rungs lands on `μ_{n/w}` (fold §2, §11.3).

Per-rung consumption, target moment `κ` fixed, rung index `j=0..t−1`:

| symbol | value at rung `j` | note |
|---|---|---|
| moment order `κ` | **fixed** (`=3` conic, `=m=Θ(√p)` list) | fold §11.2 |
| system size `w_j` | `w_0/2^j`, `w_0=Θ(n_0)` (list) or `=2` (conic) | halves each rung |
| subgroup `n_j` | `n_0/2^j`, `n_0=s≈√p` | halves each rung |
| code `k_j=κ−w_j` | grows as `w_j↓`; `κ−k_j=w_j` | dictionary §19.1 (`k=κ−w`) |
| density `ρ_j=n_j/√p` | `2^{−j}·ρ_0`, `ρ_0≈1` | subcritical for `j≥1` |
| per-rung error object | degree-2 mixed sum `W(η,ν)` on `μ_{n_j}` | conditioned-`R_k` §7 (single-constraint reduction) |

The per-rung `δ_N` (fold's off-diagonal, `smooth_prize_composition` step ⋆) is the conditioned-`R_k`
lemma of `censusA`/`conditioned_Rk_route` §7 on the rung subgroup `μ_{n_j}`: its off-diagonal is
carried by the **degree-2** object `W(η,ν)=Σ_{r∈μ_{n_j}}e_p(ηr²+νr)` (the "only `w=2` objects appear"
theorem, §7 I2). So each rung asks exactly for OSV Theorem A on `μ_{n_j}`.

## 2. The three gate conditions per rung

For OSV Theorem B to close rung `j`'s `δ_N`:

- **T1 — moment threshold `κ>81`** (OSV §6: `2κ/54>3`). Uniform in the rung (κ fixed).
- **T2 — subgroup floor `n_j≥p^{3/7+ε}`** (OSV Thm 1.1 hypothesis `τ≥p^{3/7+ε}`). Rung-dependent.
- **T3 — FJLS applicability `80k_FJLS M≤2κ`** to convert `E[R_{k_FJLS}]` control into `δ_N`
  (`k_FJLS≥1`, `M≈log p`). Depends on `κ`, not the rung.

The `censusA` **forced-Gauss second proof** replaces T2 by the weaker `n_j>p^{ε}` **only at `w=2`**
(there the unpicked-atom factors are degree-1 unshifted sums = BGK, valid for any `n_j>p^ε`, and
`κ−k_FJLS=Θ(√p)` crushes the correction). For `w_j>2` the unpicked-atom factors acquire the
even-layer frequencies and are again degree-`≥2` OSV sums — so the second proof does **not**
lower the T2 floor off the `w=2` base. **Take-the-min:** on `[p^{3/7},√p]` use OSV (degree-2, all
`w`); at the `w=2` base use either.

## 3. Per-rung pass/fail

### 3a. Conic face (`κ=3`, `w=2`) — FAIL at the only rung
`κ=3`: **T1 fails** (`3<81`) and **T3 vacuous** (`80·1·1=80>6=2κ`). OSV Theorem A still gives
`max|W|≤n·p^{−1/54}`, but the conic route needs `max|W|≤C√n` i.e. `η≥1/4` (`osv §1b`); `1/54<1/4`.
**`R_3≤Cs³` is not reached by any rung of this face.** (This is `smooth_prize_composition` ⋆'s
"binding case `w=2` = face (c)" read at `κ=3`; at `κ=3` OSV does not touch it.)

### 3b. List face (`κ=m=Θ(√p)`) — PASS on the critical band, out-of-range below `p^{3/7}`

| rung band | `n_j` | `ρ_j` | `w_j` | T1 `κ>81` | T2 `n_j≥p^{3/7}` | T3 FJLS | verdict |
|---|---|---|---|---|---|---|---|
| top (critical) | `√p` | `≈1` | `Θ(√p)` | ✓ (`Θ(√p)`) | ✓ | ✓ (`k=1,M≈log p`) | **OSV closes** |
| upper band | `[p^{3/7},√p)` | `[p^{−1/14},1)` | `Θ(n_j)` | ✓ | ✓ | ✓ | **OSV closes** |
| ── OSV floor ── | `p^{3/7}` | `p^{−1/14}` | `Θ(p^{3/7})` | ✓ | boundary | ✓ | last OSV rung |
| sparse tail | `(1,p^{3/7})` | `<p^{−1/14}` | `Θ(n_j)` | ✓ | **✗ (out of range)** | ✓ | **OSV silent** — MM/density-fold at `κ=3` only |
| base | `O(1)` | — | `O(1)` | ✓ | ✗ | — | fixed-`w` Halász closure [PROVED] / §11.3 terminal [DERIV] |

Rung count: total `t=log₂w_0≈(1/2)log₂p`; OSV-covered `j≤(1/14)log₂p` (since `n_j≥p^{3/7} ⟺
2^j≤p^{1/14}`). **Covered fraction ≈ `(1/14)/(1/2)=1/7`** — the top ≈14% of the descent (the
near-critical, genuinely hard band). The remaining ≈6/7 of rungs are subcritical: OSV is out of
range; they sit in the "proved sparse" regime — but that proof is `R_3` (MM `s^{4−1/9}`, `κ=3`),
and its extension to the list-face `κ=Θ(√p)` is asserted by the density-fold synthesis
(`core_object.md`, discussion §4) **but not verified here** — **[DERIV]**.

## 4. The composed statement

> **Theorem (composed, list face — conditional only on the sparse-tail [DERIV]).** For the
> smooth-domain code `𝒞=RS[𝔽_p,μ_s,k]`, `s=2^v≈√p`, at prize radius `w=Θ(s)`:
> ```
>   Λ_max(m) ≤ poly(s)·max(1,A)
> ```
> holds, with every step [THEOREM]/[Lean] **except** the sub-`p^{3/7}` sparse-tail rungs at
> `κ=Θ(√p)`:
> 1. **Locator** `Λ_max=max_z X_z` [THM, Lean `Locator.lean`].
> 2. **Fold split** to a `t=log₂w`-rung tower, `κ=m=Θ(√p)` fixed [THM, 48/48].
> 3. **Diagonal-exactness + `2^κ`** loss-free bookkeeping [THM, Lean].
> 4. **Per-rung `δ_N`** on the critical band `n_j∈[p^{3/7},√p]`: `κ=Θ(√p)≫81` (T1),
>    subgroup in OSV range (T2), degree-2 error, FJLS with `k=1,M≈log p` (T3) ⟹
>    `δ_N=o(1)` **[THM, on OSV Thm A/B]** (and, at the `w=2` base, independently by the
>    `censusA` forced-Gauss/BGK second proof).
> 5. **Sparse tail** `n_j<p^{3/7}`: subcritical; `δ_N` bounded by the density-fold/MM sparse
>    regime **[DERIV — established at `κ=3`, not verified at `κ=Θ(√p)`]**.
> 6. **Base** `w=O(1)`: fixed-`w` tilted-Halász closure `Λ_max≤C_{w,ρ}(p^w/s)max(1,A)`
>    [PROVED+Lean `TiltedDecoupling.lean`].
> The tower telescopes `∏(1+o(1))=poly(s)` (step 3's `2^κ` cancels the diagonal).

**What OSV genuinely buys (net new, unconditional):** the *hard* rungs of the list tower — the
near-critical band `[p^{3/7},√p]`, exactly where `max|W|` was the open wall — are now closed. This
is `smooth_prize_composition`'s single hole ⋆ discharged **on the band that carries the difficulty**,
leaving only the (easier, subcritical) tail and the known plumbing joints.

## 5. Adversarial precision — what the composition does NOT reach

1. **The `κ=3` conic face `R_3≤Cs³` / the sharp Gaussian `C=6`.** Off the list tower (κ=3, not
   `Θ(√p)`). Needs `η≥1/4`; OSV gives `1/54`, truth `≈0.20`; both `<1/4`. The `max²·ℓ⁴`
   interpolation is provably dead here (`osv §1b`), and below `p^{2/3}` even a full `max|W|≤θs`
   gives only `R_3≪s^4` by crude Hölder (`annulus_R3_extension.md` §2d). **[OPEN].** This is the
   "`w=2` base `R_3`" the task flags: it is a *different object* from the list tower's `w=2` base
   (`R_{Θ(√p)}(2,μ_{O(1)})`), which is the small-subgroup terminal, not `R_3`.
2. **The sub-`p^{3/7}` list-face rungs.** OSV's subgroup floor is a hard `p^{3/7}` (the
   Corvaja–Zannier `p^{2/3}` curve-count feeding OSV's induction — `osv §7`). No rung below it is
   an OSV object. Their control at `κ=Θ(√p)` is a `[DERIV]` on the sparse regime, not banked.
3. **The `≍`-sharp constant.** Even where closed, the route gives `Λ_max≤poly(s)·max(1,A)` (the
   prize's `≍`-form), **not** the sharp `R_3=6s³` law — that is the full `|P|`-equidistribution
   (Layer 2 monodromy), which no `max|W|` power saving delivers (`smooth_prize_composition` §"hole
   in spectral form").
4. **Plumbing joints** (`smooth_prize_composition` §"gaps"): the small-subgroup base is a `[DERIV]`
   terminal, and inter-`2^j` `w` (deployed `w=(1−δ−ρ)n` not a power of two) is unre-verified.

## 6. Cross-references / dependencies imported

- OSV Theorem A (`max|W|≤n·p^{−1/54}`, `n_f=2`, coefficient-uniform, `n≥p^{3/7+ε}`) and Theorem B
  (`κ>81`) — `osv_missing_input_II.md` §5–6, on Ostafe–Shparlinski–Voloch arXiv:2211.07739.
  **The `p^{3/7}` floor and `n_f=2` degree are load-bearing for this audit.**
- `censusA_conditioned_Rk_attempt.md` — the forced-Gauss bound `|T(η,ξ)|≤(2κ)^{2k}h^{2k}|Ĝ(η)|^{2(κ−k)}`
  [THM, verified tight] = OSV's cited second proof; supplies the `w=2` base independently via BGK.
- `smooth_prize_composition.md` steps 1–6/⋆; `fold_moment_recursion.md` §§1–2,11,19;
  `targetE_deltaN_unification.md` (prize LO `=` `δ_N` at `κ=3`, the conic identification).

## 7. Pass/fail summary

| face / band | rungs | thresholds | verdict |
|---|---|---|---|
| conic `R_3` (`κ=3,w=2`) | 1 | T1 ✗, T3 vacuous, `η=1/54<1/4` | **FAIL — unreached** |
| list, critical band `[p^{3/7},√p]` | top `≈1/7` | T1 ✓ T2 ✓ T3 ✓ | **PASS — OSV closes** |
| list, sparse tail `(1,p^{3/7})` | `≈6/7` | T1 ✓ T3 ✓, **T2 ✗** | **OSV silent — [DERIV] sparse/MM at large `κ`** |
| list, base `w=O(1)` | last few | fixed-`w` closure | **PASS — [PROVED+Lean]** |
