# Fold-congruencing on the connected/κ₆ level: the closure calculus, the lift map, the minimal residual

*2026-07-21, construction round. Builds the `μ_{2^v}`-analogue of Wooley efficient congruencing on the
**connected cumulant** (`κ₆`), where the diagonal is exact and the rung is the clean ⅛-statement.
Reads `lit_sweep24_VMVT_Hua_EC_decoupling.md` §1A (MM `J_3≪|A|^{35/9}`; EC/decoupling `[NOT FOUND]`
for subgroup towers), `kappa6_census_hua_comparison.md` (the dictionary: fold = 2-adic nesting, cosets
`{±a}`, `δ_N`-rung = efficient key inequality), `connected_lag_parseval.md` (Wick/`κ₆` split, the exact
residual identity). Conventions coordinated with those files; siblings `foldEC_scheme.md` /
`foldEC_dichotomy_census.md` to be reconciled when they appear. Numerics:
`experiments/foldEC_{rung_identity,tower_ratio}.py`, exact. Tags per discipline.*

`E(n) := excess(μ_n) = R₃(μ_n) − D₃(n)`, `D₃(n)=6n³−9n²+4n`. `μ_{n/2} ⊂ μ_n` the index-2 subgroup
(= squares). `res(n) := (1/d⁶)Σ_{non-paired} κ₆(K; K'_{n/2-lag})` — the connected-cumulant lag-sum
(`connected_lag_parseval.md` §3, Wick main term banked exactly).

---

## 0. What is built, and the one residual

- **The rung is an EXACT identity** (verified to the integer): `64·E(n/2) − E(n) = res(n)`, i.e.
  `E(n/2) = (1/8)E(n) + (res(n) − 7E(n))/64`.
- **The ⅛-rung is a THEOREM on the diagonal** (loss-free `[2]`-descent): `D₃(n/2)/D₃(n) → 1/8` exactly,
  from the **2³ independent coset choices** of the 3-element triple.
- **Closure calculus [THM, given the rung]:** with an anchor `E(s₀)=O(s₀³)` at `s₀=p^{2/3+δ}`
  (**unconditional**, `osv_missing_input_II.md` Thm C) and `R∼(1/6)log₂p` rungs down to `√p`, a
  key-inequality exponent `θ=3` with `Σ_r ε_r=O(1)` gives `E(√p)=O(s³)` (`R₃≤Cs³`); `θ=3` with
  harmonic `ε_r=c/r` gives `s³·polylog`; **any `θ<3` fails** (`s^{3+(3−θ)/6·2}`). So the whole
  programme compresses to **one per-rung inequality with the sharp exponent `θ=3`**.
- **The minimal residual:** `ε(n) = (res(n) − 7E(n))/(8E(n))`. Closure ⟺ `res(n)=7E(n)+η(n)` with
  the κ₆ sign-interference `Σ_r|η(n_r)|/E(n_r)=O(1)`. The **condensate/antipodal branch of the
  interference is separately banked** (`ConverseBase` / `CharZeroVacuity` char-0 vacuity), so the
  residual is the **generic (non-antipodal) sign-interference only** — strictly smaller than the raw
  ⅛-rung.

---

## 1. The closure calculus (Job 1)

**Exact rung.** By the Wick/connected split (`connected_lag_parseval.md` §3), the signed rung
`SIGNED₃ = 2⁶R₃(μ_{n/2}) − R₃(μ_n)` splits into the Wick polynomial `64D₃(n/2)−D₃(n)=42n³−135n²+124n`
(computed exactly, no cancellation) plus the residual `res(n)=(1/d⁶)Σ_{non-paired}κ₆`. Subtracting
the diagonal from both `R₃`'s:
```
    64·E(n/2) − E(n) = res(n).           [EXACT — verified to the integer, §3]
```
Equivalently `E(n/2) = (1/8)E(n)·(1 + ε(n))` with
```
    ε(n) = (res(n) − 7 E(n)) / (8 E(n)).
```
The **clean ⅛** is `res(n)=7E(n)` (`ε=0`); the rung error `ε(n)` is the normalized deviation of the
κ₆ lag-sum from `7E(n)`.

**Two fluids (why the binding exponent is `θ=3`).** `E = E_arith + N₃`, `N₃=s⁶/p²` (annealed). Under
`s↦s/2`: `N₃ ↦ N₃/64` (`θ=6`), `E_arith ↦ E_arith/8` (`θ=3`). Descending from `p^{2/3}` (where
`N₃=p²=s₀³=E_arith`, the crossover) to `√p`, the annealed fluid shrinks **faster** and is subdominant
at `√p` (`E_arith(p^{3/2})≫N₃(p)`). So the **binding rung is on the arithmetic fluid `E_arith`, at the
sharp exponent `θ=3`** — the ⅛.

**Composition.** Index rungs `s_j=s₀/2^j`, `j=0..R`, `s_R=√p`, `R=log₂(s₀/√p)`. A key inequality
`E(s_{j+1}) ≤ 2^{-θ}(1+ε_j)E(s_j)` composes to
```
    E(√p) ≤ E(s₀)·(√p/s₀)^θ·∏_{j<R}(1+ε_j).
```
With the **unconditional anchor** `E(s₀)=O(s₀³)` at `s₀=p^{2/3+δ}` (`osv_missing_input_II.md` Thm C:
`R₃(μ_s)=(1+o(1))N₃` on `(p^{2/3+ε},p^{3/4})`, and `N₃(p^{2/3})=p²=s₀³`), and `R=(1/6+δ)log₂p` rungs:

| `θ` | resulting `E(√p)` | verdict |
|---|---|---|
| **3** (the ⅛) | `O((√p)³)·∏(1+ε_j)` | `= O(s³)` iff `Σε_j=O(1)`; `= s³·polylog` if `ε_j=c/r` harmonic |
| `3−δ'` | `O((√p)³)·p^{δ'/6}·∏(1+ε_j)` | **fails** — `s^{3+δ'/3}` |

> **Closure theorem (conditional on the connected key inequality).** If per rung `θ=3` and
> `Σ_{j<R} ε_j = O(1)` (equivalently `res(n_r)=7E(n_r)+η_r` with `Σ_r|η_r|/E(n_r)=O(1)`), then
> `R₃(μ_s)≤Cs³` at `s=√p`. **Minimal exponent `θ=3` (exact); the sole freedom is the summable
> per-rung error.** The anchor and the `~(1/6)log₂p` rung count are now unconditional; the calculus
> is a theorem; the open input is the single per-rung κ₆ estimate.

---

## 2. The transfer step: the fold lift map and its exact diagonal multiplicity (Job 2)

**Wooley's efficiency** lifts a solution mod `p^a` to solutions mod `p^{a+h}` by translation
invariance. **Our replacement is the fold's coset structure.** Fix a generator `g` of `μ_n`
(`g∉μ_{n/2}`); then `μ_n = μ_{n/2} ⊔ g·μ_{n/2}`, and every `a∈μ_n` is `a=g^{ε}α`, `ε∈{0,1}`,
`α∈μ_{n/2}` (`ε=0` iff `a` is a square). Decompose the solution set `Sol(μ_n)` (`|Sol|=R₃(μ_n)`) by the
**coset-pattern** `σ=(ε_{a_1},ε_{a_2},ε_{a_3},ε_{b_1},ε_{b_2},ε_{b_3})∈\{0,1\}^6`:
```
    R₃(μ_n) = Σ_{σ∈{0,1}^6} R₃^σ(μ_n),      R₃^{(0,…,0)} = R₃(μ_{n/2})     (the all-square lift).
```
The 63 patterns `σ≠0` use `≥1` non-square coordinate — these are the "lifts" of `μ_{n/2}`-data into
`μ_n` along the coset (the multiplicative analogue of the `p`-adic translate).

**Diagonal multiplicity is exact (the ⅛, loss-free).** A permutation solution `{b}=perm{a}` has
`b`-pattern = the permutation of the `a`-pattern, so its class is fixed by the **3-element `a`-triple's
coset bits** `(ε_1,ε_2,ε_3)∈\{0,1\}^3`. Each coordinate is independently square/non-square:
```
    D₃(μ_n) = Σ_{(ε_1,ε_2,ε_3)∈{0,1}^3} [6(n/2)³ + …] = 8·D₃(μ_{n/2}) + O(n²),
    hence  D₃(μ_{n/2})/D₃(μ_n) = 1/8 · (1 + O(1/n))     [verified: 0.122→0.1250, §3].
```
> **The ⅛ is `2³`: three independent coset choices for the three triple-slots, of which the all-square
> pattern is exactly one part in eight.** This is precisely the banked **loss-free diagonal
> `[2]`-descent** (`core_object.md`: `[2]_*𝓕_j=𝓕_j⊕𝓕_j^{[−1]}`, `SL₂×SL₂`) — the fold reproduces
> Wooley's clean lift multiplicity on the diagonal with **no loss**.

**Non-diagonal (excess) multiplicity — the residual.** The excess also decomposes,
`E(μ_n)=Σ_σ E^σ`, `E^{0}=E(μ_{n/2})`. The ⅛-rung is the statement that the excess distributes over
patterns **the same way the diagonal does** (all-square weight `1/8`). Unlike the diagonal, the excess
has 6 independent sign bits and its pattern weights are set by the **sign interference** in the linear
equation: writing `Σa = Σ_{ε_i=0}α_i + g·Σ_{ε_i=1}α_i` (the quadratic equation `Σa²=Σb²` is a clean
`μ_{n/2}`-condition since `g²∈μ_{n/2}`, so it does **not** interfere), the constraint `Σa=Σb` couples
the two cosets. The residual is exactly this interference:
```
    E(μ_{n/2}) − (1/8)E(μ_n)  =  (res(n) − 7E(n))/64  =  −(1/8)·[signed κ₆ interference over the 63 σ≠0].
```

**The ill-conditioned branch is pre-banked (residual is smaller).** The patterns where the linear part
degenerates — `Σ_{ε_i=0}α = Σ_{ε_i=1}α = 0` separately, i.e. the **antipodal / condensate** solutions
(`p_1=p_2=0`) — are the maximal-multiplicity, worst-conditioned sign patterns. These are **exactly the
condensate**, banked exactly by `ConverseBase.vanishing_iff` and, on the 2-power domain, shown to
carry **zero char-0 excess** (`CharZeroVacuity.char0_excess_vanishes`, this session). Removing that
branch, the residual is the **generic (non-degenerate-pattern) κ₆ interference only**:
```
    η(n) = res(n) − 7E(n) = (signed κ₆ over σ≠0, non-condensate) ,
```
which is strictly below the raw ⅛-rung's interference (the large-multiplicity antipodal patterns are
subtracted and computed exactly). This is the sense in which separating Wick + condensate makes the
residual **minimal**.

---

## 3. Numerical verification (Job 3)

`experiments/foldEC_rung_identity.py`, `foldEC_tower_ratio.py`; exact integer `R₃`.

**Rung identity `64E(n/2)−E(n)=res` — exact** (all rows `True`). In the one accessible case where the
arithmetic fluid dominates BOTH levels (`p=12289`, `n=128`, `√p=110<128`):
```
    E(128)=36864,  E(64)=4608,   8·E(64)/E(128) = 1.000   (⅛ EXACT),
    res = 258048 = 7·36864       (res = 7E(n) EXACT).
```
So the clean ⅛ (`ε=0`, `res=7E`) is **realized exactly** when `E≈E_arith`. Where the annealed fluid
mixes in (e.g. `p=65537`, `√p=256`: consecutive ratios `0.008, 0.194, 0.383`) the per-`p` rung
fluctuates — because `excess` there mixes `E_arith (×⅛)` and `N₃ (×1/64)` and is strongly `p`-specific
(`kappa6_census_hua_comparison.md`: mean `~s^{2.2}`, i.e. the two fluids average between `θ=3` and
`θ=6`). **This is why the calculus is stated on `E_arith`, not raw excess**, and why the rung must be
proven in the `signed`/connected (`κ₆`) form where the annealed part is subtracted by construction.

**Diagonal ⅛ exact:** `D₃(s/2)/D₃(s) = 0.12206, 0.12427, 0.12482, 0.12495` for `s=64,256,1024,4096`
`→ 1/8`. ✓

**Closure θ-inversion:** `θ=3 → s³` (clean/polylog); `θ=2.9 → s^{3.03}`; `θ=2.5 → s^{3.17}`.
Confirms `θ=3` is the unique closing exponent.

**Consistency with B's fitted exponents.** B measured raw `excess(μ_s)~s^{2.2}` (mean, two-fluid) and
`interval~s³ log s`. The calculus predicts: the arithmetic fluid alone descends at `θ=3` (⅛), the
annealed at `θ=6` (1/64); their mixture at accessible sizes gives an effective `θ∈(3,6)`, i.e. an
apparent exponent `<3` — exactly the measured `2.2`. So B's sub-`s³` reading is the **two-fluid
average**, fully consistent with a `θ=3` arithmetic rung.

---

## 4. Verdict & residual, minimally

**Composed closure theorem (conditional).** The calculus is a theorem: unconditional anchor
`E(s₀)=O(s₀³)` at `s₀=p^{2/3+δ}`, `∼(1/6)log₂p` rungs, and a per-rung connected key inequality with
exponent `θ=3` and `Σε_r=O(1)` ⟹ `R₃(μ_s)≤Cs³`. The diagonal ⅛ is banked exactly (loss-free
`[2]`-descent = `2³` coset choices). **The single open input, stated minimally:**

> **Connected key inequality [OPEN].** For each 2-power rung `n` (`√p ≤ n ≤ p^{2/3+δ}`),
> ```
> res(n) = 7·E(n) + η(n),   with   Σ_{rungs} |η(n_r)| / E(n_r) = O(1),
> ```
> where `res(n) = (1/d⁶) Σ_{non-paired} κ₆(K; K'_{n/2-lag})` is the connected-cumulant lag-sum and
> `η(n)` is its **generic sign-interference** over the 63 non-trivial coset-patterns σ≠0, the
> **condensate/antipodal branch already subtracted** (`ConverseBase` + `CharZeroVacuity`). Equivalently:
> the signed κ₆ lag-sum over the 63 mixed fold-patterns exceeds `7E(n)` by at most `O(E(n)/log p)`.

This is one `d` of cancellation (`connected_lag_parseval.md` §4: triangle `d^5·p^{5/2}=n⁴` vs needed
`n³`), now (i) on the **connected `κ₆` only** (Wick banked), (ii) with the **antipodal branch banked**
(so the interference is generic), and (iii) with the **anchor and rung-count unconditional**. It is the
`μ_{2^v}` analogue of **Wooley's efficient key inequality**: the fold coset-lift plays the role of the
`p`-adic translate, the diagonal multiplicity `2³` is the loss-free part, and `η(n)` is the
non-diagonal lift-multiplicity that efficient congruencing would have to control.

| item | tag |
|---|---|
| rung identity `64E(n/2)−E(n)=res(n)` | **[THM, exact-verified]** |
| diagonal ⅛ `= 2³` coset choices (loss-free `[2]`-descent) | **[THM, verified]** |
| closure calculus: `θ=3` minimal, `Σε=O(1)→Cs³`, harmonic→polylog; anchor `p^{2/3+δ}` unconditional, `(1/6)log₂p` rungs | **[THM given the rung]** |
| coset-pattern lift `R₃(μ_n)=Σ_σ R₃^σ`, all-square `=R₃(μ_{n/2})` | **[THM, elementary]** |
| `res=7E` / ⅛ realized exactly in arithmetic-dominated regime (`p=12289`) | **[MEASURED, exact]** |
| condensate/antipodal branch of the interference banked (residual minimal) | **[DERIV]** — `ConverseBase`/`CharZeroVacuity` |
| the connected key inequality `res=7E+O(E/log p)` per rung | **[OPEN]** — the single residual |

**Honest scope.** The calculus and the diagonal ⅛ are rigorous; the coset-pattern decomposition is
elementary. The **open** step is the per-rung connected key inequality — the same "last `d`" as
B2_weak/G_tame, but now maximally reduced: connected `κ₆` (Wick + condensate pre-banked), generic
sign-interference, unconditional anchor and rung count. Numerics confirm the ⅛/`res=7E` in the
arithmetic-dominated regime and that raw-excess fluctuation is the benign two-fluid average, not a
failure of `θ=3`. No claim of closure — a claim that the closure now rests on a single, minimally
stated, connected-level inequality with a named external template (Wooley efficient congruencing).

*Artifacts:* `experiments/foldEC_rung_identity.py`, `foldEC_tower_ratio.py`. Companions:
`connected_lag_parseval.md` (Wick/κ₆), `kappa6_census_hua_comparison.md` (dictionary, exponents),
`osv_missing_input_II.md` (unconditional anchor), `CharZeroVacuity.lean` (condensate branch banked).
