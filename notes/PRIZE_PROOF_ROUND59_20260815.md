# THE PRIZE, RIGOROUSLY — ROUND 59: what is going on at the band, and why everything stops at Johnson
**2026-08-15.** Instruction: understand the band mechanically, transfer, prove the prize; work the
end-to-end chains analytically and say which are dead. Corpus consulted first (`negative_ledger`,
938 claims) and used for inspiration, not authority.

> **THE BAND, MECHANICALLY.** `𝒞 = RS[𝔽,ℒ,k]` is the set of functions on `μ_n` with Fourier support
> in the **band** `[0,k)`. So `f` is `δ`-close to `𝒞` iff some error `e` with `|supp e| ≤ δn` matches
> `f̂` **outside** the band: `σ := f̂|_{[k,n)} = ê|_{[k,n)}`. That is a **statics problem** — `n−k`
> equilibrium equations, and the unknowns are `δn` error **positions** and `δn` error **values**.
> Maxwell's rule, run three ways, gives three of the four named radii **exactly**:
>
> | pricing of one error | `dof/n` | isostatic point | name |
> |---|---|---|---|
> | position + value = **2** | `2δ` | `2δ = 1−ρ` | **unique decoding** `(1−ρ)/2` |
> | position at its **entropy**, value in `𝔽^×` | `H₂(δ)/log₂q + δ log_q(q−1) = **H_q(δ)**` | `H_q(δ) = 1−ρ` | **the Elias radius** = list-decoding capacity |
> | same, with an over-bracing budget `ε*\|𝔽\|` | — | `n(H_q(δ)−(1−ρ)) = 127/log₂q` | **`δ*`, the prize's answer** |
>
> Checked to machine precision at all four rates. **The information-theoretic bound is Maxwell's
> counting rule with the positions priced in field-units** — and the factor 2 in unique decoding is
> R57's factor 2 again: an error is a compound datum, exactly as a band constraint is a complex one.
>
> **AND THREE INDEPENDENT CHAINS DIE AT EXACTLY `1−√ρ`.** (a) The complete metric/tensegrity SDP for
> the list has dual value exactly the Johnson bound — proved here by `S_L`-symmetrization, in closed
> form. (b) The moment ladder degrades: 1st → Elias, 2nd → Johnson, 3rd → `1−ρ^{1/3}`. (c) The
> list-to-MCA reduction's proximity loss `δ ↦ 1−√(1−δ)` maps **capacity exactly onto Johnson**:
> `1−√(1−(1−ρ)) = 1−√ρ`. **A perfect list bound at capacity buys MCA only up to Johnson.**

---

## 1. The error framework

`e` has `t = δn` errors. Each is two data: **where** and **how much**. The syndrome is `n−k`
equations. So

> **`f − ss = 2t − (n−k)`.**

- `2t < n−k`: **over-braced**, `ss = n−k−2t > 0`. The syndrome is redundant; the solution is unique.
  This is Berlekamp–Massey, and `2t ≤ n−k ⟺ δ ≤ (1−ρ)/2` is **the unique-decoding radius as
  Maxwell's isostatic point.**
- `2t > n−k`: **a mechanism** with `f = 2t−(n−k)` floppy modes. **The list is the mechanism's
  configuration space.**

Singleton/Prony price an error once and reach `1−ρ`; Maxwell prices it twice and reaches
`(1−ρ)/2`. **The whole gap between a code's distance and its unique-decoding radius is that
doubling** — the same doubling as R57's `d₀ ≤ 2w` and for the same reason: a compound constraint
costs two degrees of freedom, not one.

## 2. The information-theoretic bound is the same count in field-units

A position is not a field element. Choosing `supp(e)` costs `log_q C(n,t)`; a value is a **nonzero**
field element and costs `log_q(q−1)`. Then

> **`dof_q/n = H₂(δ)/log₂q + δ·log_q(q−1) = H_q(δ)`  — an identity, by the definition of `H_q`.**

Isostatic ⟺ `H_q(δ) = 1−ρ` ⟺ **the Elias radius**. Verified (`f − ss` and `H_q(δ)−(1−ρ)` agree to
`10^{−16}` at all four rates, and the isostatic `δ` matches LANDING §4's tabulated Elias values):

| `ρ` | unique dec. | Johnson | **Elias = isostatic** | capacity | **`δ*` (budget `2^127`)** | LANDING |
|---|---|---|---|---|---|---|
| 1/2 | 0.2500000 | 0.2928932 | **0.4960786** | 0.5000000 | **0.496079080** | 0.4961 |
| 1/4 | 0.3750000 | 0.5000000 | **0.7467988** | 0.7500000 | **0.746799252** | 0.7468 |
| 1/8 | 0.4375000 | 0.6464466 | **0.8728448** | 0.8750000 | **0.872845247** | 0.8728 |
| 1/16 | 0.4687500 | 0.7500000 | **0.9361568** | 0.9375000 | **0.936157283** | 0.9362 |

> **`δ*` is the over-bracing budget.** The prize does not ask where the framework becomes a
> mechanism; it asks where the mechanism's configuration space grows from `1` point to `ε*|𝔽| = 2^127`
> points. That is `n(H_q(δ) − (1−ρ)) = 127/log₂q = 0.498`, and at `n = 2^20` it sits `10^{-7}` above
> the Elias radius. **Upper bound on `δ*`: settled, and it is the information-theoretic bound.**

## 3. So the glass question *is* the prize

Everything above is **annealed** — a first moment. The prize needs the **quenched** statement: not
the average list but the maximum over `f`.

> **"The band does not become glassy" ⟺ quenched = annealed ⟺ `δ* =` the Elias radius.**

There is no separate no-glass lemma to prove and then apply; proving no condensation *is* proving
the safety half. (The corpus reaches the same place from the other side: `LIST.RANDOMLIKE.CLOSES.EXACT`
— *"random-like list behaviour would close the grand list challenge at exactly one grid point."*)

What the mechanics adds is **where to look**. Within a *fixed* support `E` with `|E| ≤ n−k` the map
`e ↦ ê|_{[k,n)}` is injective (a nonzero codeword needs weight `≥ n−k+1`), so **there are no floppy
modes inside a support** — all the entropy is in the *choice* of support. Hence:

> **Condensation can only mean: the solution-bearing supports cluster.** In characteristic zero
> they cluster completely — R-C says they are exactly the coset unions. Mod `p` they do not: R58 §4
> measured, exhaustively at `s = 6, w = 3`, that **20 736 of 22 560 solutions have trivial point
> group**, and the generic stratum matched its first moment to `0.86×` and `1.19×` at the two
> `n = 256` cells. **That is a direct, extendable measurement of quenched-vs-annealed** and it is the
> right experiment to scale.

## 4. Theorem R-T — the metric world is exactly Johnson

Embed words by `emb(x)[i,a] = [x_i = a]`: `|emb(x)|² = n` and `|emb(x)−emb(y)|² = 2d_H(x,y)`. The
list is then a **framework on a sphere**: a bar `O–c` of length² `n`, cables `f–c` of length²
`≤ 2δn`, struts `c–c'` of length² `≥ 2κ`, `κ = n−k+1`. Connelly's certificate is a PSD stress —
a weighted Laplacian `Ω ⪰ 0`, non-negative on cables, non-positive on struts, with

> `0 ≤ trace(ΩG) = Σ_{i<j} ω_{ij}|p_i−p_j|² ≤ n·Σω_{Oc} + 2δn·Σω_{fc} + 2κ·Σω_{cc'}`,

a contradiction whenever the right side is negative.

> **The certificate SDP is `S_L`-invariant, convex, with a linear objective — so averaging over `S_L`
> sends any certificate to a symmetric one of the same value.** The symmetric cone has four scalars
> `(γ, γ₀, β, α)`; its PSD conditions are `γ+β ≥ Lα` on `1^⊥` and a `2×2` minor
> `(Lγ+γ₀)(γ₀+Lβ) ≥ γ₀²`; and minimising the objective in closed form gives
>
> > **a certificate exists ⟺ `L > κ / (n(1−δ)² − (k−1))`,**
> >
> > **finite ⟺ `δ < 1 − √((k−1)/n)` — exactly the Johnson radius.**

Verified: the closed form matches a numerical search over the stress cone in **99 of 100** cells
(one boundary cell at `n=32, k=8, δ=5/16, L=3` where the numerical descent stalls), and the
threshold reproduces `1−√((k−1)/n)` to 12 decimals at all six cells tested including `n = 2^20`.

> **So every consequence of "the list is Euclidean, lies on a sphere, and satisfies these distance
> bounds" is Johnson and nothing more.** This is `JOHNSON.THREE.CONSTRAINTS` (i) — *"must be
> ARITHMETIC not metric"* — re-derived as an exact SDP duality rather than as a family of failures,
> and it **closes the rigidity route to the list bound before it is spent**. Mechanics diagnoses the
> band; it cannot bound the list.

## 5. Line decoding is second-order rigidity — the three-body affine lemma

The one route the community itself names ([GG25] Thm 4.22, LANDING §11) has an exact mechanical
reading. Let `γ` be bad with decoded codeword `u_γ` and agreement set `S_γ`. On `S_γ`,
`u_γ = f₁ + γf₂` **pointwise**, so `γ ↦ u_γ(x)` is affine at every site — the question is whether it
is affine *as a codeword*. That is exactly the difference between a first-order mechanism and a
sequence of unrelated equilibria along a load path.

> **Lemma (three-body).** For bad `γ₁,γ₂,γ₃`, the combination
> `(γ₂−γ₃)u_1 + (γ₃−γ₁)u_2 + (γ₁−γ₂)u_3` is a codeword vanishing on `S_1∩S_2∩S_3`. Hence
> **either it vanishes identically (the map is affine on the triple) or `|S_1∩S_2∩S_3| ≤ k−1`.**

**Consequence.** If every triple is affine, `γ ↦ u_γ` is one global affine map `U₀ + γU₁`, and then
`f₁ = U₀`, `f₂ = U₁` on `{x : N(x) ≥ 2}` — a *joint* agreement set of density
`(1−δ) − δ/(B−1)`. **With `B ≥ 2^127` bad `γ`'s the proximity loss is `2^{−127}·δ`: correlated
agreement with no loss worth naming.**

**Where it saturates.** Counting `Σ_x C(N(x),3)` two ways bounds the non-affine fraction by
`ν ≤ m(1−(m/n)²)/(m−k+1)`, `m = (1−δ)n`, and `ν < 1 ⟺ (1−δ)³ > (k−1)/n ⟺ **δ < 1 − ρ^{1/3}***.
That is exactly LANDING §4's *"1.5 Johnson"* row and [GKL24]/[BGKS20]'s radius for general linear
codes — **re-derived from scratch in four lines**, which validates the method and locates its
ceiling. At Johnson the bound already reads `ν ≥ 1.25–1.71`: **vacuous.** The `t`-body version is
worse, not better (`ν ≲ (1−(1−δ)^t)/(1−ρ)`), which is the moment ladder's known direction.

## 6. Chain D dies by an identity

[GCXK25] Thm 5.1 converts a list bound into MCA at the price `δ ↦ 1 − √(1−δ)`. But

> **`1 − √(1 − (1−ρ)) = 1 − √ρ`.**

**The proximity loss maps capacity exactly onto Johnson.** So even a perfect list bound *at capacity*
delivers MCA only up to `1−√ρ`, and the Elias radius — strictly below capacity — lands strictly
*below* Johnson:

| `ρ` | Elias | image `1−√(1−Elias)` | Johnson | clears Johnson? |
|---|---|---|---|---|
| 1/2 | 0.4960786 | 0.2901258 | 0.2928932 | **no**, short by 0.00277 |
| 1/4 | 0.7467988 | 0.4968090 | 0.5000000 | **no**, short by 0.00319 |
| 1/8 | 0.8728448 | 0.6434117 | 0.6464466 | **no**, short by 0.00303 |
| 1/16 | 0.9361568 | 0.7473279 | 0.7500000 | **no**, short by 0.00267 |

This is the sharpest available explanation of why the literature stops at Johnson from the
list-decoding side: **the reduction's loss is exactly calibrated to undo capacity into Johnson.**
[ABF26] Thm 5.4 already says the loss cannot be removed in general; §6 prices what removing it
would buy — everything.

## 7. The chain audit

| chain | statement → target | status | exact failure point |
|---|---|---|---|
| **A. metric / tensegrity** | Euclidean embedding + distance bounds → `L` | **DEAD** | Thm R-T: SDP dual value **is** `1−√ρ` |
| **B. moment ladder** | 1st/2nd/3rd moments → `L` | **DEAD** | 1st = Elias (annealed only); 2nd = Johnson; 3rd = `1−ρ^{1/3}` < Johnson; higher worse |
| **C. spin glass / replica** | Parisi/Guerra → no condensation | **DEAD** | no coupling distribution to interpolate in — the disorder is a **boundary condition** on a fixed Hamiltonian (corpus `DISORDER.IS.BOUNDARY.NOT.COUPLINGS`, confirmed by §1: `𝒞`, `μ_n`, the band are identical in every instance) |
| **D. list bound ⟹ MCA** | [GCXK25] Thm 5.1 | **DEAD** | §6: `1−√(1−(1−ρ)) = 1−√ρ`; capacity ↦ Johnson identically |
| **E. CA ⟹ list bound** | [BCHKS25] Thm 5.2 / [CS25] Thm 5.3 | **circular** | small CA error *requires* list bounds ≈ field size; the two are near-equivalent |
| **F. MCA ⟹ shortened-RS list** | corpus `MCA.REDUCES.TO.SHORTENED.LIST` (machine-checked) | **LIVE** | needs `L_b ≤ 2^108` for RS on `Z(f₂)` — an **arbitrary**, non-smooth domain |
| **G. line decoding** | [GG25] Thm 4.22 = second-order rigidity | **LIVE** | §5's lemma; needs a non-moment argument to pass Johnson |

**Three of the four dead chains stop at exactly `1−√ρ`, by three unrelated mechanisms** — an SDP
dual value, a second-moment barrier, and a square-root reduction loss. That coincidence is the real
content of "the Johnson wall".

## 8. Correction to R58 §5

**R58 §5 claimed the `C_g` family (Cor C.7[g]) was not in the corpus. It is.**
`UMIN.NOGO.COSET.CLASS` carries exactly this class — *"agreement sets differing by unions of full
`μ_E`-cosets off one fixed broken coset"* — with the same count `C(n/E − 1, n/(2E))` and the same
step values `2^{250.67}` (`u = 256`) and `2^{123.17}` (`u = 128`) that R58 computed as
`log₂C(255,128)` and `log₂C(127,64)`. It further proves the class is a **no-go** for the next
doubling, with the shortfall identified exactly as the Stirling defect `½log₂(64π) + 1 = 4.83` bits.

What survives from R58 §5: the **identification** of that class with [ABF26] Cor C.7 — C.7 is its
`g = 2` case — which gives it a published derivation through Lemma C.5, plus the one-line proof and
the 4/4 end-to-end verification. **The `δ*` numbers do not move**, and R58 §5's table should be read
as reproducing the banked value from the construction side, not improving it. R58's headline claim
of a new construction is withdrawn.

## 9. What is promising

1. **Scale the quenched-vs-annealed measurement (§3).** This is the prize's actual content and R58
   §4 already has the apparatus: exhaustive solution counts stratified by point group, against the
   first moment. Two `n = 256` cells gave `0.86×` and `1.19×` on the generic stratum. Push `n`, and
   push `w`, and watch for the first cell where the quenched count outruns the annealed one.
   **A single such cell would be the condensation the safety half must exclude.**
2. **Chain F, with the observation that it lands on the one case the literature can do.** The
   shortened code lives on `Z(f₂) ⊆ μ_n` — an **arbitrary** evaluation set, and arbitrary/random
   domains reach capacity ([AGL24], LANDING §5.1). The obstruction is that `Z(f₂)` is adversarial,
   not random: **the gap is exactly derandomization** ([ABF26] §7.6). Worth stating as the reduction
   it is.
3. **Chain G with a non-moment count.** §5's lemma is exact and the moment step is what is lossy.
   The affine classes partition the bad `γ`'s into "lines"; the largest line has size `≥ √(1−ν)·B`
   by convexity. **What is needed is a bound on the number of distinct lines that does not go
   through a moment** — that is the same demand as `JOHNSON.THREE.CONSTRAINTS` (ii), stated on a
   smaller object.
4. **Do not** re-enter: the metric/SDP/tensegrity world (§4 is a certificate, not a failure); the
   moment ladder; the spin-glass toolkit; Chain D.

## 10. Fences

§1–§2 are elementary and the identity `dof_q/n = H_q(δ)` is exact by definition of `H_q`; the
identification of the isostatic point with the Elias radius is a restatement of the first-moment
bound (LANDING Cor 3.8), **not a new bound** — its value is that it prices the three named radii in
one currency and explains the factor 2. §2's `δ*` row is the **upper** bound on `δ*` and inherits
the first moment's status; the safety half is untouched. §4's Theorem R-T is proved for the
symmetric cone and extended to all stresses by symmetrization; the numerical check agrees 99/100
with one boundary stall, and the theorem's hypotheses are exactly the three metric facts listed —
a certificate using more (e.g. that the `c` are *codewords*, not just points) is not covered.
§5's lemma is exact; the `1−ρ^{1/3}` derivation is asymptotic in `B` (large-`B` binomials) and
reproduces a published radius rather than improving it. §6 is an identity, but it bounds only the
[GCXK25] reduction as stated, not every conceivable list-to-MCA route. §3's measurement claim rests
on R58 §4's two `n = 256` cells and is evidence, not proof. §8 withdraws an R58 claim. **The prize
is not proved.**
