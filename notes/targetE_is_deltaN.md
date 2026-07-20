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

Two of the four rows tested here are vacuous, so this is thin. A dedicated
`κ = 3` exact enumeration at the §21 scale is the obvious next measurement, and
unlike §21's it would be directly about Target E.

## 4. Scope

The identification is at `κ = 3` — Target E's arity. Whether the general-`κ`
`δ_N` and the fold-descent tower are the same object at every rung is not
established here; `b12b443`'s descent makes `w = 2` the base, and `R_3` is the
first stratum above it, so the two lines meeting at `κ = 3` is expected rather
than coincidental. But "expected" is not "checked".
