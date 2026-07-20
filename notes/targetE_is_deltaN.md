# Target E's LO bound and `δ_N` are the same object — and Target E is `√p` weaker

*2026-07-20. `targetE_fold_LO_litcheck.md` reduces Target E to a single 3-term
signed-root Littlewood–Offord bound. `fold_moment_recursion.md` §14/§18 reduces
direction (b) to `δ_N`. **They are the same statement at `κ = 3`** — and Target E
needs a bound `√p` times weaker than the one direction (b) has been chasing.*

---

## 1. The identification

| | Target E (`targetE_fold_LO_litcheck.md`) | `δ_N` (`fold_moment_recursion.md` §18.1) |
|---|---|---|
| atoms | `√A_i ∈ μ_{2^v}` | `r_i = rep(c_i) = √c_i ∈ μ_n` |
| alphabet | `(ε,δ) ∈ {±1}³ × {±1}³` | `δ ∈ {±1}^{2κ}`, `κ = 3` |
| condition | `∑A = ∑B` | `∑c_i = ∑c'_i`, i.e. `∑r_i² = ∑r'^2_i` |
| counted | sign patterns with `∑ε_i√A_i = ∑δ_j√B_j` | `S = #{δ : ∑δ_jρ_j = 0}` |
| restriction | beyond the diagonal | non-diagonal |

Identical line by line. Hence

    LO  =  E[S | Sol, non-diag] / 4^κ      at κ = 3.

**Verified numerically** (`experiments/targetE_is_deltaN.py`), computing both
from one enumeration:

| p | n | nd pairs | nd S | `E[S\|Sol,nd]` | **LO** | annealed `1/p` | need `1/s` | LO/(1/s) |
|---|---|---|---|---|---|---|---|---|
| 97 | 16 | 3072 | 1440 | 0.46875 | **0.00732** | 0.01031 | 0.0625 | **0.117** |
| 193 | 32 | 82464 | 23424 | 0.28405 | **0.00444** | 0.00518 | 0.0312 | **0.142** |
| 97 | 16 (κ=2) | 48 | 0 | 0 | 0 | — | — | *vacuous* |
| 193 | 16 | 2592 | 0 | 0 | 0 | — | — | *vacuous* |

`LO < 1/p` on both informative rows — the `δ_N ≤ 0` signature.

## 2. The payoff: Target E is `√p` weaker than `δ_N`

- `δ_N ≤ o(1)` says `LO ≈ 1/p` (annealed).
- **Target E only needs `LO ≤ C/s`**, and `s ∼ √p`.

So `1/p` beats `C/s` by a factor `p/s ∼ √p`. Measured slack at these points:
`LO/(1/s) = 0.117, 0.142`, i.e. Target E's requirement is met with **7–8× room
already at `p ≈ 100–200`**, and the asymptotic room is `√p`.

> **`δ_N ≤ o(1)`  ⟹  Target E, with a factor `√p` to spare.**

**This is the actionable consequence.** Direction (b) has spent 21 sections
pursuing `δ_N ≤ o(1)` — a *sharp*, annealed-level statement, and §17 showed the
character route to it is circular. **Target E does not need sharpness.** It needs
only `LO ≤ C/s`: a bound `√p` off annealed. A crude Littlewood–Offord argument
that could never reach annealed may still clear `C/s`.

That reframes the search: stop trying to prove the atoms are annealed, and try to
prove only that they are not `√p`-times-worse than annealed.

## 3. Which arity the evidence actually covers

`fold_moment_recursion.md` §21's exact enumeration — the strongest evidence, up
to `10¹⁰` pairs — is at **`κ = 4, 5`**. Target E is `κ = 3`. The corpus's only
`κ = 3` point is §14.5's `(16,257,3)`, `δ_N = −1.000`, which is **vacuous** (no
off-diagonal completion exists at all).

The informative `κ = 3` evidence is the two rows above: `δ_N = −0.359`
(`p=97,n=16`) and `−0.152` (`p=193,n=32`), both with thousands of non-diagonal
completions. **They are the only non-vacuous `κ = 3` data in the corpus**, and
they are what Target E actually rests on.

**Done** — see §5.

## 4. Scope

The identification is at `κ = 3` — Target E's arity. Whether the general-`κ`
`δ_N` and the fold-descent tower are the same object at every rung is not
established here; `b12b443`'s descent makes `w = 2` the base, and `R_3` is the
first stratum above it, so the two lines meeting at `κ = 3` is expected rather
than coincidental. But "expected" is not "checked".

---

## 5. Exact `κ = 3` enumeration `[MEASURED, exact]`

`experiments/deltaN_kappa3_exact.py`, §21's bucket-aggregation method (turning an
`h^{2κ}` pair count into `h^κ` work — at `h = 64` the pair count is `6.8·10¹⁰`).

| p | n | off-diag pairs | off `S` | `E[S\|Sol,nd]` | `E[S\|free]` | **`δ_N`** | `LO` | `LO·s` |
|---|---|---|---|---|---|---|---|---|
| 97 | 16 | 3 072 | 1 440 | 0.46875 | 0.73120 | **−0.3589** | 0.00732 | 0.117 |
| 193 | 16 | 2 592 | 0 | — | — | *vacuous* | — | — |
| 257 | 16 | 2 592 | 0 | — | — | *vacuous* | — | — |
| 97 | 32 | 169 344 | 84 480 | 0.49887 | 0.66103 | **−0.2453** | 0.00779 | 0.249 |
| 193 | 32 | 82 464 | 23 424 | 0.28405 | 0.33499 | **−0.1521** | 0.00444 | 0.142 |
| 449 | 32 | 46 464 | 4 608 | 0.09917 | 0.17179 | **−0.4227** | 0.00155 | 0.050 |
| 193 | 64 | 5 432 640 | 1 582 464 | 0.29129 | 0.33183 | **−0.1222** | 0.00455 | 0.291 |
| 449 | 64 | 2 694 720 | 281 088 | 0.10431 | 0.14397 | **−0.2755** | 0.00163 | 0.104 |
| 769 | 64 | 1 314 240 | 91 008 | 0.06925 | 0.08490 | **−0.1843** | 0.00108 | 0.069 |
| 257 | 128 | **266 274 624** | 62 763 264 | 0.23571 | 0.24903 | **−0.0535** | 0.00368 | 0.471 |
| 769 | 128 | 89 620 224 | 6 754 560 | 0.07537 | 0.08329 | **−0.0951** | 0.00118 | 0.151 |

**`δ_N ≤ 0` on all 9 informative rows**, exactly, with no estimator. The corpus
previously had **zero** non-vacuous `κ = 3` points.

**Two structural facts.**

1. **`δ_N → 0⁻` as `n` grows at fixed `p`** — `p=193`: `−0.152 → −0.122`;
   `p=449`: `−0.423 → −0.276`; `p=769`: `−0.184 → −0.0951`; matching §18.3's
   "converging to 0 from below".
2. **`LO ≈ 1/p`, essentially independent of `n`** — `p=193`: `0.00444, 0.00455`;
   `p=449`: `0.00155, 0.00163`; `p=769`: `0.00108, 0.00118`; against `1/p =`
   `0.00518, 0.00223, 0.00130`. That is the annealed value, as `δ_N ≤ 0` predicts.

**Consequence for Target E.** Its requirement is `LO ≤ C/s`. With `LO ≈ 1/p` the
margin is `C ≥ s/p`, which at the critical scaling `s ∼ √p` is `1/√p → 0`. So the
requirement is met with **growing** room as `p` grows — not merely satisfied at
small parameters.

### Limitation, and it is the important one

**The informative rows are all off-critical.** `s/√p` ranges over `[1.5, 8]`; the
critical value is `1`. The rows closest to critical — `n = 16` at `p = 193, 257`,
where `s/√p = 1.15, 1.00` — are exactly the **vacuous** ones: no off-diagonal
even-solution admits any sign completion there.

> **CORRECTED — see `notes/deltaN_finiteness.md`.** I read this as "the regime
> that matters is where the measurement empties out". **Wrong diagnosis.** The
> vacuity is not a critical-regime effect: scanning all 92 primes `≡ 1 mod 16`
> up to 6000 at `n = 16` gives off-diagonal completions for **only**
> `p ∈ {17, 97, 337}`, and it is not monotone in `p`. It is a **finiteness**
> phenomenon — the `α`-set in `ℤ[ζ_n]` is fixed and `p`-independent, so an
> accident needs `p ∣ N(α)`, which only finitely many `p` satisfy. The 9
> informative rows stand; the reason the others are empty is arithmetic.
