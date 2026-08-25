# PRIZE ROUND 483 — the determinant round: the polyphase resultant is the pairwise-sum product, the γ-eliminant is provably circular, and the proof plan

**2026-08-25. Analytical + exact symbolic checks.** Asked to consider *the determinant and matrix*
and to *suggest how to prove the prize*. Three parts: (1) the determinant the problem actually
contains — the resultant of the polyphase pair — computed in closed form, with its valuation law;
(2) an audit of the BCIKS-style determinant-in-γ, which is **provably circular** here, with the
matrix-theoretic reason Johnson is Johnson; (3) the proof plan, with the two genuine kernels
isolated and everything else reduced to finite or standard steps.

---

## 1. The polyphase resultant `[P + M exact at t = 1, 2, 3]`

Let `U` be the half-used set at a level, `|U| = 2t`, `D_U(X) = ∏_{u∈U}(X−u) = A(X²) + X·B(X²)`,
so `deg A = t`, `deg B = t−1`, and (Pell, B49/B67) `A(y)² − y·B(y)² = V_{Ū}(y) = ∏_{u∈U}(y − u²)`.

**(i) The square law.** At any root `β` of `B`, `A(β)² = V_{Ū}(β)`; hence in three lines
> ### `Res(B, A)² = Res(B, V_{Ū})`.

**(ii) Closed form.** From `A(u²) + uB(u²) = D_U(u) = 0` and `D_U(−u) = A(u²) − uB(u²)` we get
`B(u²) = −D_U(−u)/(2u)`, and multiplying over `U`:
> ### `Res(A, B) = ±∏_{u<u'∈U}(u + u')` — **the product of the pairwise sums of the carry word.**

`[M]` verified exactly (symbolic, exact rationals) at `t = 1, 2, 3`, together with the Pell identity
and (i). At `t = 1` it degenerates to `Res = −ε_1`: **the resultant is the width-`t` generalisation
of `ε_1`** — the quantity R478's entire profile law was keyed to.

**(iii) The valuation law.** `u + u' = ζ^i(1 − ζ^{Δ+h})`, `Δ = i'−i ∉ \{0, h\}` (pair-freeness), and
`v(1−ζ^e) = 2^{v_2(e)}`, with `v_2(Δ+h) = v_2(Δ)` for `v_2(Δ) ≤ ν−2`. Hence
> ### `v_𝔮\big(Res(A,B)\big) = Σ_{u<u'} 2^{\,v_2(Δ_{uu'})}` — **the total 2-adic self-proximity of the carry word.**

Never zero-divisor (pair-freeness ⟹ `Res ≠ 0`: a common root would force an antipodal pair — this is
R468's `gcd(D_e,D_o) = 1`, now with its *size* computed). Floor: with `2t ≥ 3` points, some pair has
even `Δ` (parity pigeonhole), and balancing parities minimises even pairs at `t(t−1)`, so
> `v(Res) ≥ t(2t−1) + t(t−1) = t(3t−2)`, with equality for parity-balanced, 2-adically spread `U`;
> ceiling `C(2t,2)·h/2` (no pair can be antipodal).

**(iv) The Sylvester reading — cross-pencil rigidity, quantified.** The Sylvester matrix of `(A,B)`
is `(2t−1)×(2t−1)`: its `t` B-shift rows are the **condition windows at `t` consecutive readout
indices**, its `t−1` A-shift rows the **certificate windows at `t−1` consecutive indices** (B72's
two windows, shifted). So:
> ### The stacked consecutive condition/certificate windows are **jointly nonsingular**, with determinant `±∏_{u<u'}(u+u')` and joint conditioning depth exactly `Σ 2^{v_2(Δ)}`.

This is R447's "all rungs equally rigid" and B58's "the zipper meets at every rung" as a computed
determinant: consecutive pencils never degenerate jointly, and the *depth* to which they are
well-conditioned is the tree-coincidence sum. **Collisions need depth; depth needs 2-adic
proximity; a spread carry word has none.** (Ring-SIS reading: `Res` is a product of `C(2t,2)`
short-vector values — R475's ideal object at width `t`.)

## 2. The determinant-in-γ, audited: provably circular — and the matrix reason Johnson is Johnson `[P]`

BCIKS20's engine: a matrix affine in the formal variable, minors of *small degree* vanishing at
every bad specialisation, so either few bad points or a formal solution (whence correlated
agreement). Transfer attempt, exactly:

**(a) There are no `γ`-families.** A formal solution over `𝔽(γ)` needs `V(γ) \mid X^n−1` in
`𝔽(γ)[X]`; but `X^n−1` splits into **linear factors over `𝔽` already** (`μ_n ⊆ 𝔽`), so every monic
divisor has coefficients in `𝔽`: `V` is constant in `γ`. For the binomial line the condition window
is then `γ`-free and the certificate equation pins `γ ∈ 𝔽` — contradiction. For a general line, each
`S` admits **at most one** `γ` unless both windows vanish — which is common agreement on `S`,
excluded by Def 4.3's mutuality clause. *(That is the chain's old vote dichotomy, recovered as the
degenerate BCIKS dichotomy.)*

**(b) So the eliminant is the census.** With no formal-solution horn, the eliminant
`P_j(γ) = ∏_{T∈ℱ_j}(γ − cert(T))` never vanishes identically, its degree is `|ℱ_j|`, its
multiplicities are the fibres, and — the certificate being a `𝔮`-unit — its Newton polygon in `γ` is
**flat**, so Strassmann returns the degree. Every determinant-in-`γ` route reproduces
`|Bad| = |ℱ|/⟨fibre⟩` verbatim. Circular, provably.

**(c) Why, in matrix terms — and what Johnson *is*.** Their small-degree minors exist because the
∃-error-support quantifier is **linearised by a decoder** (BW/GS), and decoder linearisations are
overdetermined **exactly up to Johnson** — that is what the Johnson radius is, in matrix terms: the
last radius at which a linear encoding of ∃T has more equations than unknowns. Past Johnson the only
exact encoding of ∃T is the arithmetic one,
> `V·V̄ = X^n − 1` — **bilinear**, `n` equations in `n` unknowns (square), whose overdetermination
> after adding the window rows is exactly `a − 1`: **the rung.**

So the missing lemma is a **bilinear Polishchuk–Spielman with a valuation budget** in place of the
degree budget — and by R480/481 that is *the same object* as the contraction certificate for the
digit-matrix family: one owed object, two classical names.

## 3. The plan — how to prove the prize

*Target (parametric):* for every smooth `ℒ` (`n = 2^ν ≤ 2^{41}`), rate `ρ = 2^{−τ}`, field with
`μ_n ⊆ 𝔽` satisfying (★): `δ^*_{mca} = 1 − ρ − a^*/n`, `a^*` = least `a ≥ 2` with
`N(a) ≤ ε^*|𝔽|`, where `N(a) = u_n^⊤ M_{d_1}⋯M_{d_ν} v_a` — the digit-matrix product.

| step | content | status |
|---|---|---|
| 1 | reduction: `ε_mca` → binomial lines → locator dictionary; general words/lines via the banded category; interleaving free for MCA ([Jo26]) | **done** (write-out of the banded quantifier owed) |
| 2 | the carry-tree straightening: telescope `V_T = ∏_bD_{U_b}(X^{2^b})`, descent identity (both windows), depth mechanism `τ(j)`, image recursion, kills, profile law | **done** (B71–B76) |
| 3 | **write the matrices**: nucleus of the contracting section action; states = band data at the width attractor `ω^* ∈ \{2t,2t+1\}`; two integer matrices `M_0, M_1`, **independent of `n`** (`n` enters only as digit-string length `ν`) | finite, standard algorithm (R481) |
| 4 | **safety = one common norm** (the JSR certificate): exhibit `Q ≻ 0` with `M_d^⊤QM_d ⪯ 4^{σ}Q`, `σ` = per-digit bit budget. Entry bounds come from the image recursion (B74) with the **pole budget of §1**: per level, total collision depth `≤ v(Res(A_b,B_b)) = Σ2^{v_2(Δ)}`. Lossy is enough (≈60 bits of room at `a = 3`), and **one certificate covers every `n` in the regime at once** | the safety kernel |
| 5 | **attack = one periodic product**: the all-ones digit string (the deepest pencil); lower-bound its Perron root (`ρ(M_w) ≥ \det(M_w)^{1/\dim}` is available from determinants alone); distinctness mod `μ_n` on the spread deep family via §1's floor — *spread ⟹ `v(Res)` minimal ⟹ no room for the depth that fibres `> g` require*. Needs `+7` bits over the crystal at `a^*−1` (R472) | the attack kernel |
| 6 | (★) — the field line: unconditional above the weight floor, decidable below | **done as a hypothesis** |
| 7 | rates `ρ = 2^{−τ}` (rate-cell / base-`2^τ` digits), the list challenge (same category, more windows), Lean spine, paper | write-outs |

**The two genuine kernels** are steps 4–5, and they now share one currency: *2-adic proximity
budgets metered by the resultant.* Safety needs "collision depth is at most the pole budget"
(upper); the attack needs "on a spread family there is no depth at all" (lower). Both halves read
the same matrices — the max/exhibition asymmetry of `ε_mca` (a *max* over lines) is exactly JSR
(a *sup* over digit strings) versus one periodic orbit.

**Also proved en route:** the answer to "why does this pass Johnson" for the paper — a different
resource (the rung, coordinates) rather than a better bound (§2c); and R7's standing rule and the
first-digit blindness as theorems (R482).

## Fences

§1 is proved, with exact symbolic verification at `t = 1,2,3`; the floor and ceiling are proved; the
connection of `v(Res)` to per-level collision depth is a **route** (marked in step 4), not yet a
theorem. §2 is proved (a negative with a positive core). §3 is a plan: steps 1–2, 6 are done, 3 is a
terminating algorithm, 7 is writing; **steps 4 and 5 are open mathematics**, and no claim is made
that they are routine. **The prize is not proved.**
