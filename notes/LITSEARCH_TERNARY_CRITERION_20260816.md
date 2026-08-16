# LITERATURE SEARCH — the ternary criterion has a name, and R92's comparison was too generous
**2026-08-16.** First online search of the session. Target: the binding quantities of R85–R92.

> **THE HEADLINE.** The programme's ternary criterion — *does `Σ d_i α^i ≡ 0 mod p` have a nonzero
> solution with `d ∈ {−1,0,1}`?* — is, verbatim, the classical problem of **"sums of roots of unity
> vanishing modulo a prime"**, and it has a dedicated reference: **Dvornicich & Zannier, *Sums of
> roots of unity vanishing modulo a prime*, Archiv der Mathematik 79(2):104–108, 2002.** (Every
> `±α^i` is a `256`-th root of unity since `−1 = α^{128}`, so a weight-`b` ternary relation *is* a
> vanishing sum of `b` roots of unity mod `p`.)
>
> **AND A CORRECTION I OWE.** R92 §2 compared the measured `max_λ T_2 = 1` against
> "Heath-Brown–Konyagin's `n^{2/3} = 40.3`" and reported the literature as **short by a factor
> 1.4**. The actual theorem (Garcia–Voloch 1988, simplified and improved by Heath-Brown–Konyagin
> 2000 via Stepanov) is
>
> > **`|G ∩ (G+μ)| ≤ 4·|G|^{2/3}`** for `|G| < (p−1)/((p−1)^{1/4}+1)`,
>
> i.e. **`4 × 40.3 = 161`** at `n = 256`, against an allowance of `28.6`. **The literature falls
> short by a factor 5.6, not 1.4.** I dropped the constant. (HBK improved the constant; I do not
> have its value, so 161 is an upper estimate of the gap, not the final word.)

---

## 1. What the search found, and what it is worth

| result | statement | bearing |
|---|---|---|
| **Lam–Leung / Conway–Jones** | if `z_1+…+z_k = 0` with `z_i` of order dividing `N = ∏p_j^{α_j}`, then **`k = Σ a_j p_j`**, `a_j ≥ 0` | For `N = 2^a`: `k = 2a_1`, so `k` is even and the relation decomposes into antipodal pairs. **This is R85's ℚ-side statement**, which I derived from the `ℤ`-basis property — the literature form is standard and slightly stronger |
| **Dvornicich–Zannier 2002** | the mod-`ℓ` analogue; per secondary sources it "obtains the same inequality as Conway–Jones, yielding a classification of such congruences" | **The exact reference for our criterion.** Paywalled; I could **not** obtain the precise statement, so I record no consequence from it |
| **Garcia–Voloch 1988; Heath-Brown–Konyagin 2000** | `\|G ∩ (G+μ)\| ≤ 4\|G\|^{2/3}`, by **Stepanov's method** | Covers our `b=2` row (`T_2(λ) = #{y ∈ H : λ/(1+y) ∈ H}` is of this shifted-dilate form). Gives **161** against an allowance of **28.6** |
| **Shkredov–Vyugin 2012** | `\|R ∩ (R+μ_1) ∩ … ∩ (R+μ_k)\| ≪_k \|R\|^{1/2+α_k}`, `α_k → 0`, for `1 ≪_k \|R\| ≪_k p^{1−β_k}` | **Multi-shift intersections beat the `2/3` exponent**, approaching `\|R\|^{1/2} = 16 < 28.6` at `n=256`. Different quantity from ours, but the right family, and it shows `2/3` is not the ceiling |
| **Shkredov** | `E⁺(Γ) ≪ \|Γ\|^{5/2}` for `\|Γ\| ≤ p^{2/3}` | Gives `max` multiplicity `≤ √E⁺ ≈ 2^{10}` at `n=256` — weaker than Garcia–Voloch here |
| **2026: additive decompositions of multiplicative subgroups** (arXiv 2608.02568) | if `H = A+B` with `\|A\|,\|B\| ≥ 2` then `\|H\| = 4` | A *classification*, not a quantitative bound; **does not apply** to our representation-function question |

## 2. What this changes in the programme

1. **R92 §2's gap figure is wrong and is corrected here**: factor **5.6**, not 1.4. The qualitative
   reading survives and strengthens — *even at the one row where a theorem exists, the literature is
   nowhere near the allowance, while the truth is 1.*
2. **The criterion is a named classical problem, not a bespoke object.** That is genuinely useful:
   R85's "ternary vectors of `L_p`", R91's "Littlewood–Offord concentration", and
   "vanishing sums of roots of unity mod `p`" are three names for one thing, and the third has a
   literature.
3. **Stepanov's method is the engine** behind the only applicable bound — and the corpus already
   carries Stepanov material (`stepanov_cube.md`, `lit_sweep12_Stepanov_E_collision.md`) developed
   for a different purpose. That is the concrete technical asset to re-aim.
4. **The `b = 64` row (R92's binding row) remains unaddressed by anything found.** Garcia–Voloch and
   HBK speak to `b = 2`; Shkredov–Vyugin to `k`-fold intersections with `k` fixed. Nothing found
   bounds the number of representations of `λ` as a **signed sum of 64 elements** of a
   multiplicative subgroup. That is the gap, and it is a gap in the literature, not just in this
   programme.

## 3. Actions, ranked

1. **Obtain Dvornicich–Zannier 2002** (Archiv der Mathematik 79:104–108) and read the exact
   inequality. It is the one reference that addresses our criterion directly, and everything I could
   find about it is second-hand. If its bound is of the form "`ℓ` bounded in terms of `k`", it
   speaks to exactly the exceptional-prime structure R84/R85 measured.
2. **Get Heath-Brown–Konyagin's improved constant** for `|G ∩ (G+μ)|`, to replace the `4` above and
   sharpen the `5.6`.
3. **Ask whether Shkredov–Vyugin's multi-shift machinery adapts to signed `b`-fold sums.** Their
   `|R|^{1/2+α_k}` is below our allowance at `b=2`; whether the method reaches `b ≈ 64` is the
   question that matters.

## 4. Fences

Everything in §1 is from search-result summaries and one open-access fetch; **only the Lam–Leung /
Conway–Jones counting statement and the Garcia–Voloch inequality were seen in a form I could quote,
and the Dvornicich–Zannier statement was not obtained at all** — it is recorded as an action, not
as an input. The identification of `T_2` with the `|G ∩ (G+μ)|` family is mine, from R92's algebraic
form `T_2(λ) = #{y ∈ μ_n : (1+y)^n = λ^n}`; the shifted-dilate translation should be checked against
the papers' exact hypotheses before being relied on. **No bound proved here; one previously reported
comparison corrected. The prize is not proved.**

## Sources

- [Sums of roots of unity vanishing modulo a prime — Dvornicich & Zannier, Arch. Math. 79 (2002)](https://link.springer.com/article/10.1007/s00013-002-8291-4)
- [Trigonometric diophantine equations (on vanishing sums of roots of unity) — Conway & Jones, Acta Arith. 30 (1976)](https://doi.org/10.4064/aa-30-3-229-240)
- [On additive shifts of multiplicative subgroups — Shkredov, arXiv:1102.1172](https://arxiv.org/abs/1102.1172)
- [Intersections of multiplicative subgroups and Heilbronn's exponential sum — arXiv:1302.3839](https://arxiv.org/abs/1302.3839)
- [Intersections of shifts of multiplicative subgroups — Math. Notes (2016)](https://link.springer.com/article/10.1134/S0001434616070154)
- [On a question of Cochrane and Pinner concerning multiplicative subgroups — arXiv:1008.0723](https://arxiv.org/pdf/1008.0723)
- [Additive decompositions of multiplicative subgroups in prime fields: a self-contained approach — arXiv:2608.02568](https://arxiv.org/html/2608.02568)
- [On Vanishing Sums of Roots of Unity in Polynomial Calculus and Sum-Of-Squares — MFCS 2022](https://drops.dagstuhl.de/storage/00lipics/lipics-vol241-mfcs2022/LIPIcs.MFCS.2022.23/LIPIcs.MFCS.2022.23.pdf)
