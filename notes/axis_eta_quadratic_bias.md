# Axis excess = quadratic zero bias η + orbit scatter δ

*2026-07-24. Derivation. Parents: `b_u_quotient_dft.md`, `axis_multiplet_formulas.md`.
C1 [OPEN].*

---

## 1. Exact split  [DERIV]

Orbit heights `g_{[s]} = G(s₁,0)` on `Γ = F_p^*/μ_n`. Fibre mean `λ=C/(p²−1)`,
quadratic zero mass `Z=r(0)=#{S:Σa²=0}`. Set

    η := Z/p − λ,
    δ_{[s]} := g_{[s]} − Z/p,
    ε_{[s]} := g_{[s]} − λ = δ_{[s]} + η.               (♠)

Checked: `ε=δ+η` to machine precision on ★ and controls.

**Mass identity for η:**

    η = (r(0) − C/p)/p + C/(p²(p²−1)).

The second term is `O(λ/p²)` (negligible). The first is the **normalized
quadratic-bin bias**:

    r(0) − C/p = p^{-1} Σ_{v≠0} A(0,v),
    A(0,v) = Σ_{|S|=m} ψ(v Σ a²).

So `η ≈ p^{-1}(r(0)−C/p)` measures failure of cancellation in `Σ_{v≠0} A(0,v)`
— the **signed** (A1) bias at the zero bin, not the RMS mass `Q`.

---

## 2. Quartic expansion  [DERIV]

Axis contribution to the fibre 4th central moment:

    Σ_{s₁≠0}(G−λ)^4 = n Σ_{[s]∈Γ} ε_{[s]}^4
                     = n Σ_{[s]} (δ_{[s]}+η)^4
                     = n ( Σδ⁴ + 4η Σδ³ + 6η² Σδ² + 4η³ Σδ + ν η⁴ ).

`δ` is the convolution remainder from `(♡′)` (`β∗τ` on `Γ`); `η` is global.

---

## 3. ★ is η-dominated  [EMPIR + formula]

| cell | Q | r(0)−C/p | η | max\|δ\| | (nν η⁴)/((p²−1)λ) | full axis m₄/λ |
|---|---|---|---|---|---|---|
| ★(32,8,97) | 0.62 | **10648** | **110** | 24 | **1326** | **1503** |
| (24,12,97) | 0.23 | 3218 | 33 | 17 | 43 | 65 |
| (24,12,73) | 0.02 | 1157 | 16 | 38 | 2 | 37 |
| (32,8,193) | 0.04 | 3961 | 21 | 12 | 3 | 6 |

At ★, **η-only is ~88% of axis m₄**; orbit scatter `δ` is a correction. So the
Taylor-(B) blow-up is essentially

    n ν η⁴ / ((p²−1) λ)  with  η ≈ (r(0)−C/p)/p,

i.e. a **large quadratic occupation at 0**, amplified by ultra-dense `λ` and by
`ν=(p−1)/n` orbits each shifted by `η`.

At `(24,12,73)`, `η` is small and `δ` dominates — different regime (low `Q`).

---

## 4. Cauchy link to Q  [DERIV]

    |r(0)−C/p| = |p^{-1} Σ_{v≠0} A(0,v)|
               ≤ p^{-1} √(p−1) √(Σ_{v≠0}|A|²)
               = √( C Q (p−1) ).

Hence

    |η| ≤ √(C Q (p−1))/p + O(λ/p²) ≈ √(Q λ (1−1/p)).

(★: RHS≈√(0.62·1118)≈26 on the loose form without √(p−1) mismanagement —
careful: `√(CQ(p−1))/p = √(CQ)·√(p−1)/p ≈ √(CQ)/√p` ≈ `√(Qλ)`.)

    √(C Q (p−1))/p = √(Q C /p · (p−1)/p) ≈ √(Q λ).

★: `√(Qλ)≈26` but actual `|η|=110` — **the CS bound is NOT sharp / wait**:

`√(CQ(p-1))/p = √(10518300·0.618·96)/97 ≈ √6.24e8 / 97 ≈ 24980/97 ≈ 257`,
and `√(Qλ)=26` omitted the factor `√(p−1)/√p·√p/1` incorrectly. Correct CS:
`|η|≲257` on ★ (true 110). Useful but not tight enough alone to feed `(♯)` under
headroom (~ need `η ≲ (headroom·λ·p²/(nν))^{1/4}`).

---

## 5. Correct (B) target at ★  [DERIV]

**Primary:** bound the signed zero-bias

    Σ_{v≠0} A(0,v) = p(r(0)−C/p) = O( p · η · p) …
    |Σ_{v≠0} A(0,v)| = |p(r(0)−C/p)| ≲ p² |η|.

Enough for Taylor-(B) via `(♠)`+η-term: need

    n ν η⁴ / ((p²−1) λ)  ≤  12(1−F)/θ*² − (δ-budget).

On dens≥18 with room, this is a bound on `|Σ_{v≠0} A(0,v)|` of strength
about `|Σ A| ≪ p √(C) / dens^{c}` — stronger than RMS (`Σ|A|² = C p² Q`)
which allows complete phase alignment.

**Secondary:** bound `δ` via finite DFT of `β·τ` on `Γ≅C_ν` (★: `C_3`).

Reconnection: ★'s (B) failure is not a new 4th-moment mystery; it is the
**(A1) signed bias** `Σ_v A(0,v)` feeding κ₄ through the axis shift `η`, with
μ_n-symmetry spreading that shift across `ν` full orbits of size `n`.

---

## 6. Status

| item | status |
|---|---|
| ε=δ+η exact | **[DERIV]+checked** |
| η≈(r(0)−C/p)/p | **[DERIV]** |
| ★ axis m₄ ≈ η-term | **[EMPIR]** |
| CS \|Σ A\| via Q | **[DERIV]** (too loose for (♯)) |
| bound \|Σ_{v≠0} A(0,v)\| for (B) | **[OPEN]** |
| C_ν bound on δ | **[OPEN]** secondary |

C1 [OPEN].
