# What the "orbits" are (six different ones), and the Delsarte/Cohn–Elkies majorant attempted — with the one identification that came out of it

*2026-07-26. Two things. §1 disambiguates "orbit", which I have used today in six distinct senses.
§§2–4 actually run the LP/majorant recommendation from
`hmax_is_probably_3_and_the_techniques_that_could_work.md` §5 — verdict: **the moment-only LP is
hopeless and the majorant needs a non-moment constraint**, but setting it up correctly produced a
clean new identification of the object. Script: `experiments/lp_majorant_and_max_S.py`.*

---

## 1. Glossary: six "orbits"

| # | name | group | acts on | size | why it matters |
|---|---|---|---|---|---|
| **O1** | **dilation orbit** | `λ ∈ μ_n`, weights `(1,2)`: `(s,q) ↦ (s/λ, q/λ²)` | the syndrome plane `F_p²` | `n` | `R(s,q)` is **exactly constant** on these. So `k`-fold fibres come in packets of `n` — this is the orbit correction in every rate estimate. Also `\|S(u,v)\|` is constant on them. |
| **O2** | **permutation orbit** | `S₃` | ordered triples | `o(A) ∈ {1,3,6}` | `D₃ = Σ_A o(A)²`; the generic `o = 6` is why `h_max = 2` reads as `max G = 12`. |
| **O3** | **weighted-scaling orbit** | `λ ∈ F_p^*`, same weights | `F_p²` | `≈ p` | decomposes as `(p−1)/n ≈ n` **cosets** × `n` copies (each an O1 orbit). The coset count is what caps Vyugin–Makarychev at `h ⩽ n`. Invariant: `t = q/s²` — Formula 1's invariant. |
| **O4** | **`μ_q` orbit / `ω`-orbit** | `μ_3 ⊂ μ_n` when `3 │ n` | `μ_n` | `3` | `{x, xω, xω²}` all land at `(e₁,p₂) = (0,0)`, giving `h_max = n/3`. The only source of *large* fibres, and absent for `n = 2^v` (Lam–Leung). |
| **O5** | **Galois orbit** | `(ℤ/N)^*` | torsion points in char 0 | `φ(N)` | the engine of Beukers–Smyth. **Trivial here** (`μ_n ⊂ F_p`) — this absence is the gap. |
| **O6** | **inversion line** | `A ↦ A^{-1}`, weights `(1,1)` | `F_p²` | `n` | a `k`-fold collision maps to `k` syndromes **collinear through the origin**. Transverse to O1. The only char-`p` substitute for O5 found so far. |

`[The one that does the work in every estimate is O1.]`

---

## 2. The majorant, set up correctly `[DERIV]`

`ν(z) = #{x ∈ μ_n³ : Σ(x) = z}`, so `R₃ = Σ_z ν(z)²`, and by Plancherel
`R₃ = (1/p²)Σ_{u,v}\|S(u,v)\|⁶` with `S(u,v) = Σ_{t∈μ_n}e_p(ut+vt²)`.

For **any** `F : F_p² → ℝ` with `F ⩾ δ₀` pointwise (no condition on `F̂`, because `ν ⩾ 0`):

```text
     R₃  =  Σ_{a,b} ν(a)ν(b) δ(a−b)  ⩽  Σ_{a,b} ν(a)ν(b) F(a−b)  =  (1/p²) Σ_w F̂(w) \|S(w)\|⁶ .
```

`F = δ` gives **equality**, so the majorant cannot beat the truth; its only job is to let us evaluate
the right-hand side from *partial* information about `\|S\|`. So the question is: **what do we
actually know about `\|S\|`, and is it enough?**

### 2a. What is known, verified to 9 decimals `[MEASURED]`

```text
     Σ_w \|S(w)\|²  =  n p²                    EXACT   (ratio measured 1.000000000)
     Σ_w \|S(w)\|⁴  =  (2n² − n) p²            EXACT   (ratio measured 1.000000000)  ← this is R₂, i.e. 2-universality
     \|S(0,0)\| = n ;  Weil gives \|S\| ≪ √p ≈ n  — TRIVIAL at the critical scale n ≍ √p
     \|S\| is constant on O1 orbits
```

The fourth moment being *exactly* `R₂ = 2n²−n` is the 2-universality of `φ_{u,v}` in spectral form.
**We know moments 2 and 4 exactly and moment 6 not at all** — that is the whole problem in one line.

---

## 3. Result 1: the moment-only LP is hopeless `[MEASURED]`

Maximise `Σ_w a_w³` over `a_w ⩾ 0` subject to the two exact moments. The optimum is
`(Σa²)^{3/2}`, giving:

| `n` | LP bound on `R₃` | as a multiple of `n³` |
|---|---|---|
| 16 | `2.84×10⁶` | **693 n³** |
| 32 | `1.04×10⁸` | **3 185 n³** |
| 64 | `3.14×10⁹` | **1.20×10⁴ n³** |

Growing like `n`. **Moment constraints alone give nothing** — as they must, since they cannot see
that `ν` is the count of an actual algebraic set.

---

## 4. Result 2: the `ℓ^∞` route, quantified — the "one log" is a **Gaussian maximum** `[MEASURED — new]`

Hölder against the exact fourth moment: `Σ\|S\|⁶ ⩽ max\|S\|²·Σ\|S\|⁴`, so

```text
     R₃  ⩽  max\|S\|² · (2n² − n)      and      Conj:SA  ⟸  max\|S\| ⩽ C√n  (with constant 2C²).
```

Measured `max\|S\|` off `(0,0)`:

| `n` | `p` | `max\|S\|/√n` | `max\|S\|²/n` | `2 ln p` | Hölder bound |
|---|---|---|---|---|---|
| 16 | 257 | 3.051 | 9.31 | 11.09 | `18.0 n³` |
| 32 | 1153 | 3.529 | 12.45 | 14.10 | `24.5 n³` |
| 64 | 4289 | 3.885 | 15.09 | 16.73 | `30.0 n³` |

> ### `[MEASURED — the log is identified]`
> **`max\|S\|² ≈ 0.9 · 2n ln p ≈ 3.6 n ln n`** — exactly the extreme value of an exponential variable
> with mean `n` sampled `p²` times. `max\|S\|/√n` therefore **grows like `2√(ln n)`, unbounded**, and
> the Hölder bound is
> ```text
>      R₃  ≲  4 n³ ln p  ≈  8 n³ ln n           (measured 18.0, 24.5, 30.0 × n³ vs 8 ln n = 22, 28, 33)
> ```
> **This is the corpus's "one factor `log n`", now measured and mechanistically identified: it is a
> Gaussian maximum over `p²` frequencies, not a defect of the interpolation.** No choice of majorant
> removes it, because it is a property of `\|S\|` itself.

So the Cohn–Elkies recommendation **fails as stated**: a majorant reweights frequencies but cannot
supply the missing information, and the two exact moments plus the true `max\|S\|` land exactly on
`n³ log n`. `[RECOMMENDATION WITHDRAWN — see §5 for what replaces it]`

`[The dyadic profile a majorant would have to exploit is remarkably stable across three octaves:]`

```text
     \|S\|/√n ∈ [0,1) :  63 % of (u,v) ,   2 % of Σ\|S\|⁶
                 [1,2) :  35 %          ,  57–61 %
                 [2,4) :  1.7 %         ,  37–42 %
```

---

## 5. What did come out of it: `R₃` is the **additive energy of a parabola** `[DERIV — new, and it names an unswept literature]`

Setting the majorant up forces one to name `S` correctly: `S = \hat{1}_Γ` where

```text
     Γ  =  { (t, t²)  :  t ∈ μ_n }  ⊂  F_p²        —  the μ_n-points of the PARABOLA.
```

Since `(a,a²) + (b,b²) + (c,c²) = (a+b+c, a²+b²+c²)` is exactly our syndrome:

> ```text
>      R₃  =  E₃(Γ)  =  the third-order ADDITIVE ENERGY of the μ_n-points of the parabola in F_p² .
> ```

This is a standard object in **incidence geometry over `F_p`**, not in the subgroup literature the
corpus has been sweeping. The relevant tools are Rudnev's point–plane incidence theorem and the
Murphy–Petridis–Roche-Newton–Rudnev–Stevens energy machinery, where energies of subsets of the
parabola are the model case (the parabola is *the* Szemerédi–Trotter object over `F_p`, and
`E(Γ_A)` is equivalent to collinear-triple counts).

> **This is a genuinely new address for the problem** — the corpus has swept subgroup exponential
> sums, Stepanov, gcd, Littlewood–Offord and hashing, all of which treat `μ_n` as a *multiplicative*
> object. The parabola framing treats `Γ` as a *point set in the plane* and asks an incidence
> question. `Γ` is special twice over (it lies on a conic **and** its coordinates lie in a
> multiplicative subgroup), and incidence bounds for such doubly-structured sets are exactly what
> Rudnev-type theorems are for. `[ACTION — the next sweep, and it scores C1 ✓ C2 ✓ C3 ~]`

`[CAUTION]` Rudnev's theorem gives exponents, not constants, and typically loses at the critical
scale `\|Γ\| ≈ √p` — the same place Weil dies. So the honest prior is *low for a constant, moderate
for a new exponent*. It has not been checked either way.

---

## 6. Status

| item | tag |
|---|---|
| six distinct senses of "orbit", disambiguated | **[GLOSSARY]** |
| the majorant inequality `R₃ ⩽ (1/p²)ΣF̂(w)\|S(w)\|⁶` for any `F ⩾ δ` | **[DERIV]** |
| `Σ\|S\|² = np²` and `Σ\|S\|⁴ = (2n²−n)p²` verified to 9 decimals | **[MEASURED ✓]** |
| moment-only LP gives `693n³, 3185n³, 1.2×10⁴n³` — grows like `n` | **[MEASURED — hopeless]** |
| **`max\|S\|² ≈ 2n ln p`: the "one log" is a Gaussian maximum over `p²` frequencies** | **[MEASURED — new, mechanistic]** |
| ⟹ `max\|S\|/√n ~ 2√(ln n)` is **unbounded**; Hölder lands on `≈ 8n³ ln n` | **[MEASURED]** |
| **Cohn–Elkies majorant recommendation — withdrawn**; it cannot supply missing information | **[DERIV]** |
| dyadic profile stable across three octaves (63 %/2 %, 35 %/59 %, 1.7 %/39 %) | **[MEASURED]** |
| **`R₃ = E₃(Γ)`, `Γ` = the `μ_n`-points of the parabola in `F_p²`** | **[DERIV — new address]** |
| incidence geometry (Rudnev point–plane, MPRNRS energies) — unswept | **[ACTION]** |
