# THE PRIZE — ROUND 91: Open 90-A expanded — the duality route is not independent, and the programme converges to one problem
**2026-08-16.** R90 left "prove square-root cancellation for the `b ≥ 1` part" as the target.
Expanding it settles what it is. Script `experiments/prize_round91_lo_20260816.py`.

> **THEOREM 91.1.** With `h = n/2`, `c_i(u) = z_i + \overline{z_i}`, and
> `W_b(λ) := p^{−1}Σ_u χ(−uλ)·e_b(c(u))`:
>
> > **`W_b(λ) = T_b(λ) := #{d ∈ {−1,0,1}^h : ‖d‖₀ = b, Σ_i d_i α^i = λ}` — exactly**,
>
> and therefore **`N(λ) = Σ_b C(h−b, (s−b)/2)·T_b(λ)`**, which is R85 Theorem 85.1 verbatim.
> **Verified: `W_b = T_b` for every `b` and every `λ` to `1.8×10^{−15}`, and the reassembly of
> `N(λ)` exactly (integer equality), at three parameter sets.**
>
> **So Open 90-A *is* the ternary criterion.** The duality route (P-M1's route (ii)) is **not
> independent** of the moment and transposition routes — it is the same statement in Fourier
> clothing.
>
> **THE PROGRAMME HAS CONVERGED.** Four routes, one problem:
>
> | route | round | terminus |
> |---|---|---|
> | moments, unweighted | P-M1 | fails by `4×10³`–`4×10⁴` |
> | moments, weighted/conditioned | R88 | *is* R87's recursion |
> | the transposition | R86 | needs a one-body bound = the group structure |
> | duality / characters | R89–R91 | `W_b = T_b` — **the ternary count** |
>
> **AND SMOOTHNESS IS EXACTLY WHAT MAKES IT WORK.** At `n = 12` (not a power of two)
> `h = 6 > φ(12) = 4`, so the `α^i` are **not** a `ℤ`-basis, `ℚ`-relations exist, and the law
> **fails**: max `N = 39` against a crystal of `15`. At `n = 8` it holds exactly. **The law is a
> theorem about 2-power domains — i.e. precisely the prize's smooth setting.**

---

## 1. The expansion

`∏_{i<h}(1 + c_iT + T²) = Σ_s e_s T^s` with, for each `s`,

> `e_s(u) = Σ_b C(h−b, (s−b)/2)·e_b(c(u))`

(choose the `b` factors contributing `c_iT`, then `(s−b)/2` of the remaining `h−b` contributing
`T²`). And

`e_b(c) = Σ_{|B|=b} ∏_{i∈B}(z_i + \bar z_i) = Σ_{(B,ε)} χ(u·Σ_{i∈B}ε_i α^i)`,

a sum over **signed** `b`-subsets. Fourier-inverting kills every signed subset whose value differs
from `λ`:

> `W_b(λ) = Σ_{(B,ε)} p^{−1}Σ_u χ(u(V_{B,ε} − λ)) = #{(B,ε) : V_{B,ε} = λ} = T_b(λ)`. ∎

**Verified** at `(n,p) = (8,17), (8,41), (12,13)`: `W_b(λ) = T_b(λ)` for all `b, λ` (max error
`1.8×10^{−15}`), and `N(λ) = Σ_b C(h−b,(s−b)/2)T_b(λ)` reproduced with **zero** integer error.

## 2. What this closes, and what it leaves

R90 hoped route (ii) was independent leverage — a character sum where Weil-type cancellation could
be imported. It is not: the character sum *evaluates* to the ternary count. **P-M1's last named
route is therefore also spent as an independent idea**, and the honest state of the programme is:

> **THE SINGLE REMAINING PROBLEM.** For `n = 2^a`, `α ∈ 𝔽_p` of order `n`, `h = n/2`:
>
> > **bound `max_λ Σ_{b≥1} C(h−b,(s−b)/2)·T_b(λ)` below `C(h, s/2)`**
>
> equivalently, in its three exactly-equivalent forms:
> - **lattice:** `L_p = {d ∈ ℤ^h : Σd_iα^i ≡ 0}` (rank `h`, determinant `p`) has few short
>   vectors in the ternary cube (R85);
> - **arithmetic:** `p` is not exceptional — `p ∤ N(α_d)` for nonzero ternary `d` (R85 §D);
> - **probabilistic:** the Littlewood–Offord concentration of signed sums of `μ_n` is small (§3).
>
> Everything known about it: **certificate** `p > (n/2)^{n/4} = 2^{448}` at `n=256` (proved,
> R85 §D — 193 bits short of the prize's field); **first moment** `3^{n/2}/p = 2^{−52.1}` (R85);
> **weighted background** `(C(n,s)−crystal)/p = 2^{−3.37}`, which is the statistic that actually
> governs the transition (R88 §4); **measured**: the excess tracks the background to 3–9% and then
> drops discontinuously to exactly 0 (R88), and the law holds in 55 divisible cases with 0
> counterexamples (R87, R88).

## 3. The one new handle: Littlewood–Offord

`max_λ T_b(λ)` is precisely the **Littlewood–Offord concentration** of the signed sums
`Σ_{i∈B} ε_i α^i`. That names a body of theory the programme has not used:

- **Forward LO / Erdős**: for distinct nonzero `a_i`, concentration is `≤ C(b,⌊b/2⌋)/2^b` —
  square-root-type, and exactly the scale R90 needed.
- **Inverse LO** (Tao–Vu; Nguyen–Vu, including `𝔽_p` versions): *large concentration forces the
  `a_i` into a generalized arithmetic progression.* So either the concentration is small (done), or
  **`{α^i}_{i<h}` has strong additive structure**.
- **And multiplicative subgroups are additively unstructured** — the sum-product circle
  (Heath-Brown–Konyagin, Bourgain–Konyagin): a multiplicative subgroup cannot look like a GAP.

> **That is a dichotomy of exactly the right shape**, and unlike every other route it is not a
> restatement of the ternary count — it is an *implication* about it, with existing literature.

**Measured concentration** (`max_λ T_b · p / Σ_λ T_b`, i.e. max over average):

| `(n,p)` | `b=1` | `b=2` | `b=3` | `b=4` |
|---|---|---|---|---|
| (8,17) | 2.12 | 1.42 | 1.59 | 1.06 |
| (8,41) | 5.12 | 1.71 | 1.28 | 2.56 |

i.e. within a small constant of uniform — the behaviour inverse LO would predict for an
unstructured set. Small parameters, so this is orientation, not evidence.

## 4. Why the prize's smooth domain is not incidental

`h = n/2` equals `φ(n)` **exactly when `n` is a power of two**. Then `1, α, …, α^{h−1}` is a
`ℤ`-basis of `ℤ[ζ_n]`, so the only ternary relation over `ℚ` is `d = 0`, and every extra solution
must come from the reduction mod `p`. Break that and the law breaks:

| `n` | `h` | `φ(n)` | crystal `C(h,s/2)` | measured max `N` |
|---|---|---|---|---|
| 8 | 4 | 4 | 6 (`s=4`), 4 (`s=6`) | **6, 4** — exact |
| **12** | **6** | **4** | 15 (`s=4`), 20 (`s=6`) | **39, 72** — fails |

> **The crystal law is a theorem about 2-power domains.** That the prize specifies *smooth*
> (power-of-two multiplicative) domains is therefore not a convenience of the application — it is
> the hypothesis the whole structure rests on.

## 5. Fences

Theorem 91.1 is an elementary rearrangement plus Fourier inversion; the verification is exhaustive
in `(b,λ)` but at `h ≤ 6` and uses complex floating point (errors `≤ 1.8×10^{−15}`; the reassembly
check is exact integer). §2's "single remaining problem" is a claim about *this programme's*
routes, not about all possible proofs — a genuinely new idea is not excluded, and R86's Chain V
(the syndrome/hole formulation) remains a reformulation nobody has pushed. §3's inverse-LO
dichotomy is **named, not applied**: I have not checked whether the quantitative forms
(`ε`-dependence, the GAP rank/size bounds) are strong enough at `h = 128`, `p ≈ 2^{255}`, and the
`𝔽_p` inverse theorems are typically stated for concentration `≫ p^{−1+δ}`, which may not cover
the regime we need. §4's `n=12` control is a single non-2-power case. **The prize is not proved.**
