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

- **Composed result (list face) — CORRECTED in §8.** The binding constraint is not the subgroup
  size but the **factor DEGREE**. The rung `w_j→w_j/2` has a forced-Gauss factor of degree
  `⌊w_j/2⌋≈n_j/2`, which **grows with the subgroup**; OSV's saving `η_d` decays super-exponentially
  in `d` (`η_2≈0.056, η_4≈10^{−4}`). So OSV closes **only the `w=4` (degree-2) rung, and only on
  `τ≥p^{3/7}`**; BGK closes the `w=2` (degree-1) rung at **every** density; the **entire high-`w`
  bulk (`w≥6`, degree `≥3`) is uncovered by any subgroup-sum method, at any density**. The composed
  `Λ_max≤poly(s)·max(1,A)` is therefore **banked-except-one-named-lemma**: the high-`w`/sparse rungs
  reduce to one conditioned-energy lemma at `κ=Θ(√p)` that subgroup sums provably cannot supply
  (either the fixed-`n` induction's degree-stability [PLAUSIBLE], or the large-`κ` sparse MM bound
  [NOT FOUND at large `κ`]). See §8. (Earlier draft's "OSV closes the near-critical band" was wrong:
  that band has the *highest* degree.)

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

## 7. Pass/fail summary (superseded by §8 — the degree correction)

| face / band | rungs | thresholds | verdict |
|---|---|---|---|
| conic `R_3` (`κ=3,w=2`) | 1 | T1 ✗, T3 vacuous, `η=1/54<1/4` | **FAIL — unreached** |
| list, critical band `[p^{3/7},√p]` | top `≈1/7` | T1 ✓ T2 ✓ T3 ✓ **but Tdeg ✗ (§8)** | **PARTIAL — see §8** |
| list, sparse tail `(1,p^{3/7})` | `≈6/7` | T1 ✓ T3 ✓, **T2 ✗** | **OSV silent** |
| list, base `w=O(1)` | last few | fixed-`w` closure | **PASS — [PROVED+Lean]** |

> **§8 CORRECTS this table.** The critical-band "PASS" above assumed the per-rung error is degree-2.
> It is not: the rung's forced-Gauss factor has degree `⌊w_j/2⌋≈n_j/2`, which **grows with the
> subgroup**, and OSV's saving `η_d` decays super-exponentially in `d`. So OSV closes only the
> **degree-≤2** rungs (`w∈{2,4}`), not the high-`w` bulk. Read §8 for the true verdict.

---

## 8. Tail analysis — the degree correction, and the true residual

*Follow-up task: close/characterise the sub-`p^{3/7}` tail. Reading the OSV proof internals
(`fetch_OSV_Shkredov_2003.md`) changes the picture for the whole tower, not just the tail.
Scripts: `experiments/tower_tail_w4.py`, `experiments/tower_tail_w2_largekappa.py`.*

### 8.1 The per-rung factor degree, and OSV's two internal limits

At the rung `R_κ(w_j,μ_{n_j})→R_κ(w_j/2,μ_{n_j/2})` the even layer `Sol` is the `⌊w_j/2⌋`-condition
Vinogradov system `{Σc^m=Σc'^m : m=1..⌊w_j/2⌋}` on `c∈μ_{n_j/2}`. The unpicked-atom **forced-Gauss
factor** therefore detects **all `⌊w_j/2⌋` even frequencies**:
```
   Σ_{c∈μ_{n_j/2}} e_p(η_1 c + η_2 c² + … + η_{⌊w_j/2⌋} c^{⌊w_j/2⌋})  =  S(μ_{n_j/2}; f),  deg f = ⌊w_j/2⌋.
```
The censusA "only `W(η,ν)` degree-2 objects appear" is the **`w=2`** special case (`⌊2/2⌋=1` even
condition ⇒ `deg=1` in `c`). For general `w_j` the degree is `⌊w_j/2⌋`, and since the fold keeps
`w_j≍n_j`, **`deg ≈ n_j/2` — it grows with the subgroup.** OSV's exponent for degree `d`
(`fetch_OSV` eq. 1.5/1.6):
```
   η_d(ε) ≥ c·(7ε/9)^{d−1}/(d−2)!  ⟹  η_2(1/14)≈5.6e−2, η_3≈3.1e−3, η_4≈8.6e−5, η_8≈2.3e−12.
```
**Super-exponential decay:** OSV gives no usable saving past `d≈3`. And the degree-`d` **subgroup
floor** rises with `d`; for `d=2` (Lemma 3.7, `S≪τ^{20/27}p^{1/9}`, Corvaja–Zannier `p^{2/3}` curve
count) it is
```
   τ^{20/27}p^{1/9} < τ  ⟺  τ > p^{(1/9)/(7/27)} = p^{3/7}   (CZ-tight; the 4th-moment/MRSS route is
   worse, p^{20/31}).  So p^{3/7} is the degree-2 floor, NOT an artifact.
```

### 8.2 Rung-by-rung, by degree (this replaces §3b's density-only table)

`w_j = w_0/2^j` runs `Θ(√p),…,8,4,2` up the fold; the forced-Gauss degree is `⌊w_j/2⌋ = …,4,2,1`.

| rung (top→base) | `deg` in `c` | tool | needs | verdict |
|---|---|---|---|---|
| `w_j≥6` (bulk) | `≥3` | OSV | `η_{≥3}≈10^{−3}…0` AND `τ≥`(rising floor) | **UNCOVERED** — `η_d→0` even at `τ=√p` |
| `w_j=4` | `2` | OSV Lemma 3.7 | `τ≥p^{3/7}` | covered on `[p^{3/7},√p]`; **sparse `τ<p^{3/7}` uncovered** (CZ-tight) |
| `w_j=2` | `1` | **BGK** | `τ≥p^{δ}`, **any `δ>0`** (BGK `δ'(δ)>0`) | **BANKED at every density**, incl. deep sparse |

So the earlier "OSV closes the critical band" is **wrong**: the critical band is exactly where
`w_j` (hence the degree) is **largest** (`≈√p`), so OSV's `η_d` is astronomically small there.
**OSV closes only the `w=4` rung (degree-2, `τ≥p^{3/7}`); BGK closes the `w=2` rung (degree-1) at
all densities; every `w≥6` rung is uncovered by any subgroup-sum method, at any density** — because
the degree grows with the subgroup and no subgroup-sum estimate survives `deg ≈ |H|`.

**"Complete to `μ_{2n_j}`" does not help.** Lifting `Σ_{c∈μ_{n_j/2}}e_p(f(c))=½Σ_{y∈μ_{n_j}}e_p(f(y²))`
**doubles the degree** (`deg f(y²)=2 deg f`) while only doubling the subgroup — net neutral
(discussion-log §4: the squaring up-tower is "exactly trivial at every rung"). It re-enters range
only if `n_j≈p^{3/7}` already, and then costs the degree it saves.

### 8.3 Numerics — sparse rungs are favourable, but not via subgroup sums

- **`w=4` rung, exact non-diagonal `δ_N`** (`tower_tail_w4.py`): at every accessible sparse pair
  (`n=8,16`; `p=97…4289`; `κ=3,4`) there are **zero non-diagonal even-solutions** — the rung is
  diagonal-only, `δ_N=−1`. Sparse rungs are favourable, but by the **small-domain / Newton**
  mechanism (§11.1), *not* by cancellation in a degree-2 sum.
- **`w=2` rung, large-`κ` via `|P|^{2κ}`** (`tower_tail_w2_largekappa.py`): `δ_N<0` for moderate
  `κ`, and for `n≥16` it **decreases as `p` grows** (sparser ⇒ less gas ⇒ more favourable) — the
  "sparse is easier" intuition confirmed *where gas exists*. (For `n=8` the ratio is
  density-independent — too small to host gas; and for `κ≳n` the `κ≫n` endgame dominates and the
  `2^κ` normalisation breaks, so those entries are not informative.)
- The tower's actual regime `κ=Θ(√p)≫n_j` stays numerically unreachable (§12.3 barrier).

### 8.4 The true residual, and the final composed status

The subgroup-sum route (OSV/BGK/CZ) **cannot** close the high-`w` rungs: the forced-Gauss degree
`⌊w_j/2⌋≈n_j/2` grows with the subgroup, past every saving. So the OSV-note's Theorem B
("closes the whole tower for `κ>81`") holds **only for the `w=2` seed** it literally analyses; the
reduction of `w=Θ(√p)` down to that seed is where the content sits, and it needs **one** of:

- **(A) the fixed-`n` induction** (`conditioned_Rk_route` §2): keep `n=√p` (in OSV range) and grow
  `w`, *provided each `w`-step's error stays degree-2*. **REFUTED** (`w_induction_stability.md`,
  2026-07-21): the `w`-rung's core object is `W_M(η,ν)=Σ_r e_p(Σ_{m≤⌊w/2⌋}η_m r^{2m}+νr)`, degree
  `2⌊w/2⌋ = w` — verified exactly (chain=brute at `w=2,4`; degree-8 core at `w=8`). "Only `w=2`
  objects appear" was a single-constraint (`w=2`) artifact. Degrees accumulate; OSV degree-2 does
  **not** iterate. So option (A) is closed negatively.
- **(B) a large-`κ` sparse/high-degree conditioned-energy bound** for `μ_{n_j}` directly — the
  Mudgal–Mansfield sparse family (`R_3≤s^{4−1/9}`) **at `κ=Θ(√p)`**, which is established only at
  `κ=3`. **[NOT FOUND at large `κ`.]**

> **Final composed status — banked-except-one-named-lemma.**
> `Λ_max ≤ poly(s)·max(1,A)` for `μ_s` at prize radius decomposes into rungs of which:
> - the **`w=2` (degree-1) rungs are fully banked at every density** — BGK (any `τ≥p^ε`) + 1-form
>   FJLS/censusA forced-Gauss lever [THM];
> - the **`w=4` (degree-2) rung is banked on `[p^{3/7},√p]`** — OSV Lemma 3.7 [THM];
> - the **entire high-`w` bulk (`w≥6`, degree `≥3`) and the sparse `w=4` rungs reduce to ONE named
>   lemma:** *the conditioned additive-energy / anti-concentration bound for `μ_{n_j}` at moment
>   order `κ=Θ(√p)` with `⌊w_j/2⌋` constraints* — equivalently, either **(A)** degree-stability of
>   the fixed-`n` `w`-induction, or **(B)** the large-`κ` sparse MM bound. Subgroup-sum technology
>   (OSV/BGK/CZ) **provably does not supply it** (degree `≈|H|`).
> The `κ=3` conic `R_3≤Cs³` remains a separate, unreached object (`η=1/54<1/4`).

**Net vs the prior audit:** OSV's contribution shrinks from "the near-critical band" to "the `w=4`
degree-2 rung on `[p^{3/7},√p]` (plus the `w=2` seed, which was BGK's anyway)." The named residual
is **not** a density gap — it is a **degree** gap intrinsic to the fold, and it is the same shape
whether the subgroup is critical or sparse.
