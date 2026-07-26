# Spin–statistics: the problem is purely bosonic, and `D₃` is a Bose artifact

*2026-07-26. Prompted by the spin–statistics theorem. Its mechanism — exchange ≡ 2π rotation through
the double cover `SU(2) → SO(3)`, giving the exchange phase `(−1)^{2s}` — has an exact analogue here,
because the fold **is** a double cover. The result is one theorem, one clean negative, and one
selection rule. Companions: `exc_is_a_sixth_moment.md` (Formulas 6–7),
`exc_as_a_newton_fibre_count.md` (10–11), `gauss_jacobi_expansion_of_the_moment.md` (12).
Tags: `[THM]` proved · `[MEASURED]` this session · `[CONJ]` · `[NO-BRIDGE]` refused.*

---

## 1. The double cover is the fold `[THM]`

`μ_n → μ_{n/2}`, `x ↦ x²`, has deck group `{±1}`. So functions on `μ_n` carry a `ℤ/2`-grading —
**even** and **odd** under `x ↦ −x` — and this is the structural slot that "symmetric vs
antisymmetric" occupies. Formula 11's square-root signs `ε ∈ {±1}⁶` are exactly the lifts through
this cover, i.e. the analogue of spinor degrees of freedom.

## 2. The odd sector vanishes identically `[THM]`

Substituting `x ↦ −x` (a bijection of `μ_n` since `−1 ∈ μ_n`):

```text
S(−u, v)  =  Σ_{x∈μ_n} e_p(−ux + vx²)  =  Σ_{x∈μ_n} e_p(ux + vx²)  =  S(u, v) .
```

This is Formula 1 at `λ = −1`, but the reading is new: **`S` is purely even, and its odd component is
identically zero.** Two consequences, both explaining things the corpus had only observed:

- **Formula 6's cosines were forced.** The `ε`-sum gave `∏_i 2cos(2πux_i/p)` with the signs `σ_i`
  dropping out. That is the *symmetric* combination `e_p(+ux) + e_p(−ux)` of the two lifts. There is
  no `sin` partner to be had — not by choice of method, but because `S⁻ ≡ 0`.
- **`D₃` is a Bose-statistics artifact.** On the permutation-diagonal the summand collapses to a
  **square**, `(c(w₁)c(w₂)c(w₃))² ≥ 0` (Formula 7) — no cancellation available. That squaring is
  exactly the symmetry of the lift. An antisymmetric lift would carry a sign and cancel; §2 says none
  exists.

> **So the irreducibility of `D₃` is not a technical nuisance — it is the statistics.** The one
> structural route to cancelling a diagonal is closed on general grounds.

## 3. The quadratic twist reaches the odd sector — and gains nothing `[MEASURED 11/11]`

The way to an odd sector is to **twist by the quadratic character** `χ` of `μ_n` (`χ(g^k) = (−1)^k`,
i.e. `χ = +1` exactly on `μ_{n/2}`). Then `S_χ(−u,v) = −S_χ(u,v)`, genuinely odd, and expanding the
sixth moment gives the **signed** collision count. Since `χ` is multiplicative,
`s(A) := ∏_{a∈A} χ(a) = χ(e₃(A))`, and:

```text
Exc^χ  =  2 Σ_{colliding pairs} o(A) o(B) · s(A) s(B) ,      s(A)s(B) = χ( e₃(A) e₃(B) ) .
```

So the entire question is the sign `s(A)s(B) = ±1`. Measured across **both full windows**:

| `n` | `p` | `Exc` | `Exc^χ` | signs |
|---|---|---|---|---|
| 16 | 257, 337 | 144, 576 | **+144, +576** | all `+` |
| 32 | 1217 | 4608 | **+4608** | all `+` |
| 32 | 1249, 2017, 2113, 2273, 2593, 2689, 3137, 4001 | 1152–2304 | **all `+`** | all `+` |
| | **totals** | **22 608** | **+22 608** | 312 `+` / 0 `−` |

> **`Exc^χ = Exc` exactly.** The twist produces no cancellation whatsoever. The fermionic route is
> both structurally closed (§2) and, where it can be forced open by a twist, empirically empty.

## 4. The failure is a selection rule `[CONJ — and the honest count is 12, not 312]`

That every pair carries `+1` says

```text
χ( e₃(A) )  =  χ( e₃(B) )        for every collision,
```

i.e. **`e₃(A)/e₃(B)` is a square in `μ_n`** — a selection rule on *precisely* the coefficient that
`exc_as_a_newton_fibre_count.md` §2 identified as the one missing datum. The shift
`c = e₃(B) − e₃(A)` of Formula 10 connects two elements of the **same `μ_{n/2}`-coset**.

`[CAUTION — correcting the obvious over-reading]` The 312 pairs are **not** 312 independent
observations. Translation shifts every exponent by `t`, sending `Σexps ↦ Σexps + 3t` in *both* `A` and
`B`, so `s(A)s(B)` is translation-invariant and is constant on orbits. With 1 orbit per prime except
2 at `p=1217`, there are **12 independent data points**, all `+1` — odds `2^{-12} ≈ 1/4096` under a
random model, not `2^{-312}`. Suggestive, not established.

And even if proved it is worth only a **factor 2**, not the factor `n` at issue: it halves the
candidate range for `e₃`. Recorded as a lead, not a route.

## 5. Bosonic / fermionic dictionary `[DERIV]`

| statistics | our object |
|---|---|
| bosonic state, occupation numbers | 3-**multiset** `A`; `Sym³(μ_n)`; symmetric functions `e₁,e₂,e₃` |
| multiplicity weight | `o(A) ∈ {1,3,6}` |
| Pauli-allowed (no double occupancy) | `o(A) = 6`, i.e. `A` multiplicity-free |
| exclusion enforced by | `X^n − 1` **squarefree** (`p ∤ n`) — which is why Formula 10's divisor form (`f_A \| X^n−1`) sees *only* the `o(A)=6` states |
| exchange phase | trivial: `S⁻ ≡ 0` (§2) |

The measured per-fibre weights `2o(A)o(B) ∈ {18, 36, 72} = 2·3·3, 2·3·6, 2·6·6` show all three
sectors populated — boson–boson, boson–fermion, fermion–fermion pairs all occur.

## 6. `[NO-BRIDGE]` — refused

The theorem's actual hypotheses have no counterparts here: **Lorentz invariance** (no spacetime),
**positive energy relative to a vacuum** (our `H = P_W` has spectrum `{0,1}` and, by Proposition D, an
empty ground-state sector), **positive-definite Hilbert metric** (no Hilbert space at issue), and
**analytic continuation to Euclidean time** (nothing to continue). Nor is there a spin: our double
cover is the isogeny `[2] : 𝔾_m → 𝔾_m`, not `SU(2) → SO(3)`, and with no rotation group there is no
`(−1)^{2s}` and no exchange-rotation equivalence. **What transfers is only the `ℤ/2`-grading of a
double cover** — and that much transfers exactly.

## 7. Next

1. Try to *prove* §4: does `e₁(A)=e₁(B)`, `e₂(A)=e₂(B)` force `χ(e₃(A))=χ(e₃(B))`? Worth 20 minutes
   of algebra; if false, the 12 points are an `n≤32` accident and should be recorded as such.
2. Test §4 at `n=64`, where the orbit count may exceed 2 and give more independent points. (Same
   `n=64` enumeration already queued by two other notes.)
3. §2 closes the "cancel the diagonal" family of approaches on general grounds. That strengthens the
   case for the Formula 6/11 target as stated: the diagonal is `O(n³)` and *stays*, so the work is
   entirely on `W_off`.
