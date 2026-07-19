# Settling the `m ↔ δ`, `w ↔ ρ` dictionary — and where the crossover lands

*2026-07-20. Closes the open question flagged in `handoff_scorecard_b.md` §5.
Script: `../experiments/dictionary_m_w_delta_rho.py`. 680 vocabulary per
`../map_680.md`.*

## 1. The dictionary (source of truth: `core_object.md`)

> `E_w : {M ⊂ μ_n : |M| = m} → 𝔽_p^w`, `M ↦ (e_1(M),…,e_w(M))`, **`w = m − k`**
> `δ*(ε*) = sup{1 − m/n : Λ_max(m) ≤ ε* q}`

With `ρ = k/n` the rate and `capacity = 1 − ρ`:

| quantity | in `(δ, ρ)` |
|---|---|
| `m` (agreement size) | `(1 − δ)·n` |
| `κ` (tuple size in `R_κ`) | `= m = (1 − δ)·n` |
| `w` (retained power sums) | `m − k = (1 − δ − ρ)·n` |
| `w/n` | **`capacity − δ`** |

So `w/n` is exactly the **gap to capacity**. That is the clean way to hold it.

## 2. My §5 speculation is REFUTED and withdrawn

`handoff_scorecard_b.md` §5 guessed `w = n − k`, giving
`κ ≤ w ⟺ δ ≥ ρ` and a claim that (V)'s content sits at **high rate**.

With the true `w = m − k`:

    κ ≤ w  ⟺  m ≤ m − k  ⟺  k ≤ 0,

impossible for any code of positive dimension. **`κ > w` always.**

> **Newton triviality never bites in the prize regime**, and the high-rate claim
> is withdrawn entirely (**D1 CONFIRMED**, 10/10 parameter points).

This also *retroactively explains round 1*: it used `κ=3, w=4`, i.e. `k = −1` —
**not a code at all**. The "arithmetically empty" result was inevitable because
the parameters were outside the admissible region, not merely unlucky.

Sanity check on the seed: `w=2, κ=3` ⟹ `k = κ − w = 1`. The seed is a
**dimension-1 code** — the minimal nontrivial case, consistent with its role.

## 3. Where the diagonal/gas crossover lands

`N/D = n^κ/(κ! p^w)`. Substituting the dictionary and Stirling:

    gas ⟺ (1−δ)(1 − ln(1−δ)) > (capacity − δ)·ln q

so the crossover locus is

> **`capacity − δ_× = c(ρ)/ln q`, with `c(ρ) = ρ(1 − ln ρ)`** (`δ → capacity`).

**D2 CONFIRMED**: solving `N/D = 1` numerically (no Stirling),
`(capacity − δ_×)·ln p` is flat to `<0.5%` across `n = 2¹⁰ … 2²⁰` and matches
the closed form to `~1%` at `p = 2¹²⁸`:

| ρ | measured (p=2¹²⁸) | `ρ(1−ln ρ)` |
|---|---|---|
| 0.500 | 0.849 | 0.847 |
| 0.250 | 0.602 | 0.597 |
| 0.125 | 0.391 | 0.385 |

> ⚠️ **SUPERSEDED BY §7.** The constant `c(ρ) = ρ(1−ln ρ)` is a **Stirling
> artifact** of counting *tuples* (`n^κ/κ!`) instead of *subsets* (`C(n,m)`).
> With the exact binomial the crossover is the fixed point
> `capacity − δ_× = H₂(1−δ_×)/log₂ q`, and it coincides **exactly** — not
> approximately — with the linter's audited floor. §4's "within 2%" understates
> the result. Keep §3–4 only as the record of how it was found.

## 4. The corroboration: this reproduces the **reserve**

`map_680.md` records the repo's conjectured band location as
**`reserve ≈ H₂(ρ)/log₂ q`** (§7.5, `[conj]`), alongside 680 Thm. 4.17 [KKH26]'s
**necessity** `δ_min − Θ(1/log n)`.

Converting the crossover to bits: `c(ρ)/ln 2 = ρ·log₂(1/ρ) + ρ·log₂ e`, versus
`H₂(ρ) = ρ·log₂(1/ρ) + (1−ρ)·log₂(1/(1−ρ))`. These agree **to first order in ρ**:

| ρ | `c/ln2` | `H₂(ρ)` | ratio |
|---|---|---|---|
| 1/2 | 1.2214 | 1.0000 | 1.221 |
| 1/4 | 0.8607 | 0.8113 | 1.061 |
| 1/8 | 0.5553 | 0.5436 | **1.022** |
| 1/16 | 0.3402 | 0.3373 | **1.008** |
| 1/64 | 0.1163 | 0.1161 | 1.0015 |

> **The (V)-side diagonal/gas crossover reproduces the conjectured reserve
> `H₂(ρ)/log₂ q` — same functional form, ratio → 1 as `ρ → 0`, within 2% at the
> deployed rate ρ = 1/8.**

Two independent derivations — one from moments of `E_w` on `μ_n`, one from the
list-budget/audit side — land on the same locus. That is meaningful
corroboration of the reserve conjecture's *form*. It is **not** a proof that the
two quantities are identical: "gas dominates `R_κ`" means accidental power-sum
coincidences outnumber diagonal ones, which is suggestive of, but not yet
chained to, a list-size blow-up.

## 5. Consequence for the prize window at deployed parameters

KoalaBear `p = 2³¹ − 2²⁴ + 1`, `n = 2²⁰`:

| ρ | Johnson | capacity | `δ_×` | gas sliver | as % of window |
|---|---|---|---|---|---|
| 1/2 | 0.2929 | 0.5000 | 0.4594 | 0.0406 | 19.6% |
| 1/4 | 0.5000 | 0.7500 | 0.7204 | 0.0296 | 11.8% |
| 1/8 | 0.6464 | 0.8750 | 0.8552 | 0.0198 | **8.6%** |
| 1/16 | 0.7500 | 0.9375 | 0.9250 | 0.0125 | 6.7% |

> **The prize window (Johnson, capacity) splits in two.** The lower ~80–93% is
> **diagonal-dominated** — where (V) predicts no excess coincidences and the
> challenge should hold. The upper `Θ(1/log q)` sliver is **gas-dominated** —
> and that is precisely the band where 680 Thm. 4.17 says `ε_ca` blows up.

The crossover is **strictly inside the window at every tested rate** (D3), so
this is not an academic distinction: it is a concrete prediction that the
above-Johnson challenge is answerable on smooth domains **up to
`capacity − Θ(1/log q)`, and no further**.

## 6. What this changes

1. **§5 of the scorecard is withdrawn.** No high-rate restriction; `κ > w`
   always; Newton triviality is a statement about *inadmissible* parameters.
2. **Round 1's emptiness is explained structurally** — `κ=3, w=4` is `k = −1`.
   Add to the standing checklist: **verify `k = κ − w ≥ 1` before running
   anything.**
3. **The `w`-growth target sharpens.** `w = Θ(n)` means `capacity − δ = Θ(1)`,
   i.e. the *deep interior* of the window — comfortably diagonal-dominated. The
   fold recursion is therefore aimed at the regime where (V) is most likely
   true, which is the right place for it.
4. **Outreach**: any draft may now quote the window split and the
   `capacity − Θ(1/log q)` prediction. It must **not** claim the crossover *is*
   the reserve — only that the two loci coincide in form (§4 caveat).

---

## 7. CORRECTION: the crossover **is** the audited floor, exactly

*Script: `../experiments/crossover_is_the_reserve.py`. This supersedes §3–4.*

### 7.1 Where §3's constant came from

§3 computed `N/D` with the **tuple** count `n^κ/κ!`. The prize counts
**`m`-subsets**: the average fiber of `E_w` is `A = C(n,m)/p^w`, and gas ⟺ `A > 1`.
For `m` a constant *fraction* of `n` — which is the prize regime,
`m = (1−δ)n` — those differ by exactly

    log₂C(n,m) = n·H₂(α)   vs   log₂(n^m/m!) = n[α log₂(1/α) + α log₂e],   α = m/n,

i.e. by `n[(1−α)log₂(1/(1−α)) − 1.4427α]` — **precisely** the `H₂(ρ)` vs
`ρ(1−ln ρ)/ln2` gap §4 observed, vanishing as `α → 0`. It was my approximation,
not a real gap.

### 7.2 The exact statement

    gas ⟺ C(n,m) > p^w ⟺ H₂(1−δ) > (capacity − δ)·log₂ q

> **`capacity − δ_× = H₂(1 − δ_×)/log₂ q`** — a fixed point, since
> `1 − δ_× = ρ + (capacity − δ_×)`.

The reserve `H₂(ρ)/log₂ q` is its **first-order form** (`gap → 0`). Measured
ratio `gap / (H₂(ρ)/log₂q)`: `0.997` (ρ=1/2), `1.050` (1/4), `1.095` (1/8) —
stable in `n` to 4 digits, and exactly `H₂(ρ+gap)/H₂(ρ)` (at ρ=1/8:
`H₂(0.144)/H₂(0.125) = 1.094` vs measured `1.0949`). At ρ=1/2 the correction
vanishes because `H₂` is flat at its maximum.

### 7.3 It is the **same inequality** as the shipping linter

`linter/stark_lint.py::mint_margin` is

    log2binom(n,m) + budget_bits − (m − k + ext)·log2(p)

so `unsafe_floor_agreement` at `budget_bits = 0, ext = 0` **is** the gas/diagonal
crossover. Verified against the shipping code:

> **R2 CONFIRMED — `diff = 0` at 8/8 points** (`n = 2¹⁶,2²⁰`; `ρ = 1/2,1/4`;
> KoalaBear and Mersenne-31). Not "the same locus to within a step" — *the same
> integer*.

**So the (V)/moment side and the audited list-budget side are not merely
corroborating: at budget 0 they are one inequality.** The audited floor is that
same inequality with the list-budget and extension-degree terms restored.

### 7.4 The budget terms are negligible at deployed scale

R3, KoalaBear `n = 2²¹`: restoring `(ext, budget) = (1,0), (4,100), (5,128)`
moves `δ_floor` by `≤ 10⁻⁶`. Reason: those terms are `O(100)` bits against a
binomial term of `~n·H₂ ≈ 10⁶` bits. **The reserve/crossover identification is
robust to budget details at deployed parameters.**

### 7.5 What this changes

1. **Upgrade the claim.** §4 said "corroboration of the reserve's *form*". The
   truth is stronger: **identity at budget 0**, verified against shipping code.
   Two derivations — moments of `E_w` on `μ_n`, and the pigeonhole list-budget
   floor — are the same counting inequality read two ways.
2. **Use the fixed point, not `H₂(ρ)/log₂q`**, when quoting numbers: the
   first-order form is 9% off at ρ = 1/8.
3. **The window-split numbers stand** (§5) with minor revision: at ρ=1/8,
   `δ_× = 0.8558` (was 0.8552), sliver `0.0192` (was 0.0198).
4. **P3 is now trivial**: the linter *already computes the band edge*. The
   `w`-band readout the handoff asks for is a presentation change — report
   `w/n = capacity − δ` and which side of `unsafe_floor_agreement(…,0,0)` the
   parameters sit on — **not new math**.
