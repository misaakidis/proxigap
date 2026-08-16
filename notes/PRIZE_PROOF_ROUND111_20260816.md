# THE PRIZE — ROUND 111: the class count is a lattice Gaussian, and Banaszczyk bounds every class by the crystal
**2026-08-16.** Primes, complex numbers, number theory, analytic geometry, analytic continuation —
and they converge on one object. The weight that the fold puts on a ternary vector turns out to be
`q^{‖u‖²}`, a **Gaussian in the ternary norm**. That makes every syndrome class a **shifted lattice
theta value**, and Banaszczyk's inequality `ρ(L+t) ≤ ρ(L)` then bounds *every* class by the zero
class *unconditionally*. The whole remaining attack-side residual collapses to one number.

> **A. THE EXACT FORMULA (111-A, verified class by class at 44 primes).** With `h = n/2`,
> `L = {r ∈ ℤ^h : Σ r_i α^i ≡ 0 mod p}`, and `W(k) := C(h−k, (s−k)/2)`:
>
> > **`N(λ) = Σ_{u ∈ (L + t_λ) ∩ {−1,0,1}^h, k(u) ≡ s (mod 2)} W(k(u))`**
>
> *(For `S ⊆ μ_n` of size `s`, `Σ_{v∈S} v = Σ_i u_i(S)α^i` with `u_i(S) = [α^i∈S] − [−α^i∈S]`; the
> `h−k` pairs with `u_i = 0` are wholly in or wholly out, and exactly `(s−k)/2` are in.)*
>
> **Two immediate corrections to the programme's own target:**
> - **only weights `k ≡ s (mod 2)` matter.** At the prize `s = 130`, so **odd-weight ternary
>   relations are invisible.** Measured: at `n=16`, `p ∈ {241,337,401,433,881}` each carry 16
>   ternary relations and still have `N(0) = crystal` exactly — every relation has odd weight.
> - **the criterion was never "no relations".** `W(k)/W(0) ≈ 2^{−k}`, so a relation of weight `k`
>   contributes `2^{−k}` of a crystal. **One relation can never break anything.**
>
> **B. THE THEOREM (111-B, unconditional).** `k(u) = ‖u‖²` for ternary `u`. Let
> `q := max_{k>0}(W(k)/W(0))^{1/k}` and `σ := √(π/ln(1/q))`, so `q^{‖x‖²} = e^{−π‖x‖²/σ²} = ρ_σ(x)`.
> Then `W(k(u)) ≤ W(0)ρ_σ(u)`, dropping the cube only adds terms, and **Banaszczyk** gives
> `ρ_σ(L+t) ≤ ρ_σ(L)`:
>
> > **`max_λ N(λ) ≤ C(h, s/2) · ρ_σ(L) = crystal · Σ_{r ∈ L} q^{‖r‖²}`.**
>
> **C. THE PRIZE NUMBERS.** `n=256, s=130, p ≈ 2^{255}`: `q = 0.5052 = 2^{−0.9851}`, `σ = 2.1450`,
> `crystal = 2^{124.149}`, target `2^{127}`. So the entire residual is
>
> > **`ρ_σ(L∖0) = Σ_{r ∈ L, r≠0} q^{‖r‖²} ≤ 6.215`.**
>
> The cyclotomic norm certificate gives `‖r‖² ≥ p^{2/φ(n)} = 15.83`, i.e. **`≥ 16`**, so each term is
> `≤ q^{16} = 2^{−15.76}`: **a violation needs `≥ 2^{18.40} = 345,146` lattice vectors at the minimum
> norm.**
>
> **D. THE PROVED DENSITY (111-C).** `β_r ∈ 𝔭 ⟹ p | N(β_r)`, a nonzero integer with
> `|N(β_r)| ≤ (‖r‖²)^{φ(n)/2}` (AM–GM), so each `r` kills at most `log|N(β_r)|/log P` primes `≥ P`:
>
> > **density of bad primes `≤ 2^{−107.53}`** — against **R105's `2^{−36.7}`** for the old criterion.
> > **A 70.8-bit improvement, and it is proved, not heuristic.**

---

## 1. Why this is the right object, in one line each

- **Primes.** The certificate `‖r‖² ≥ p^{2/φ(n)}` is `p ≤ |N(β_r)|`: a prime dividing a norm.
- **Complex numbers.** AM–GM on the `φ(n)` archimedean embeddings — R98/R105/R110's move, now
  applied to *all of `ℤ^h`* rather than to ternary vectors, which is where it was under-used.
- **Number theory.** `L` is an index-`p` sublattice of `ℤ^{128}`; `ρ_σ(L)` is its theta series.
- **Analytic geometry.** `W(k) ≤ W(0)q^{‖u‖²}` converts a combinatorial weight into a Gaussian;
  the class count becomes the Gaussian mass of a coset.
- **Analytic continuation.** Banaszczyk's inequality *is* Poisson summation:
  `ρ_σ(L+t) = (σ^h/det L)Σ_{y∈L*}e^{−πσ²‖y‖²}e^{2πi⟨t,y⟩}`, and the phase can only shrink the sum.
  The theta functional equation is the proof.

## 2. The exact formula, verified

`experiments/prize_round111_weighted_ternary_20260816.py` compares the formula against the exact DP
`N(λ)` at every prime `p ≡ 1 (16)` up to 4000, **class by class, all `p` classes**: **44 of 44 exact,
zero mismatches.** The same run gives:

| `p` | 17 | 97 | 113 | 193 | 241 | 257 | 337 | 353 | 401 | 577 | 881 | ≥ 929 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `N(0)` | 758 | 198 | **102** | 102 | 70 | 70 | 70 | 102 | 70 | 102 | 70 | 70 |
| `argmax_λ N` | 0 | 0 | **1** | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| #relations | 384 | 64 | 64 | 32 | 16 | 0 | 16 | 32 | 16 | 16 | 16 | 0 |
| min weight | 3 | 4 | 5 | 5 | **5** | — | **7** | 6 | **5** | 6 | **7** | — |

> **CORRECTION — the max-class law is FALSE as an unconditional statement.** At `(n,p) = (16,113)`
> the maximum class is `λ = 1` with `N(1) = 120 > N(0) = 102`. The failure sits **below the
> background threshold** (`C(16,8)/p = 113.9` exceeds the crystal `70` there); from `p = 193` on —
> i.e. once `p > C(n,s)/crystal = 184` — the argmax is `0` in every row. **The law needs the
> threshold hypothesis, and R83/R87 stated it without one.**

The bolded min-weights are the odd ones: those primes carry relations and are *still* unexceptional
for `N(0)`, which is §A's parity claim measured.

## 3. The chain, verified numerically

`experiments/prize_round111_banaszczyk_20260816.py`:

- **`max_λ N(λ) ≤ crystal·ρ_σ(L)` holds in all 25 rows tested** (`n=16`, `p ≤ 1297`), using a
  *truncated* `ρ` (box `R=3`), which is a lower bound on `ρ` — so the check is conservative.
- **Banaszczyk measured**: over 3,078 cosets at six primes, `max_t ρ_σ(L+t)/ρ_σ(L) = 1.000000`,
  attained only at `t = 0`.
- **The certificate measured**: `λ_1(L)² ≥ ⌈p^{2/φ(n)}⌉` in every row (e.g. `p=1297`: `⌈6.001⌉=7`,
  measured `8`).
- **Truncation converges**: `R=3 → R=4` moves `ρ` by `< 0.5%` at every prime.
- The measured `ρ_σ(L)` sits **below** the random-lattice value `1+(θ(q)^h−1)/p` at every prime
  (e.g. `p=1297`: `1.506` vs `1.943`) — the real lattices are slightly *better* than random.

## 4. The domain law — and what the 2.85-bit deficit actually is

At `|𝔽| = 2^{255}` held fixed, with `s = h+2`:

| `n` | 16 | 32 | 64 | 128 | **256** | 512 |
|---|---|---|---|---|---|---|
| `log₂ crystal` | 5.81 | 13.48 | 29.08 | 60.62 | **124.15** | 251.66 |
| `λ_1(L)² ≥` | 2^{63.8} | 2^{31.9} | 62,758 | 251 | **16** | **4** |
| `log₂ ε` available | 121.2 | 113.5 | 97.9 | 66.4 | **2.64** | — |
| `log₂` proved density | −363 | −345 | −311 | −243 | **−107.5** | — |

> **At `n = 512` the crystal alone is `2^{251.66}`, already past the `2^{127}` target — there is no
> `ε` at all.** The prize's `n = 256` is **the last doubling before this method's domain ends**, and
> the `2.85` bits the programme has been circling since R83 (`2^{127}` vs `C(128,65) = 2^{124.15}`)
> are exactly the room left at that last rung. *Threshold is a parameter; difficulty is a domain* —
> the HANDOFF's slogan, now with the domain's edge located to within one doubling.

## 5. What this supersedes

- **Open 109-A is superseded.** It asked for an `L¹` bound `mean_w|e_s(z(w))| ≤ 2^{127}` on the
  spectrum. 111-B bounds `max_λ N(λ)` **directly**, without passing through the Fourier side at all.
  The `L¹` route was a lossy path to the same statement.
- **The second-moment route is dead, and now quantified.** In the antipodal model
  (`c_i = 2cos(2πwα^i/p)` i.i.d., which is exact for the first two moments) `E[e_s] = C(h,s/2) =`
  **the crystal**, and `E[e_s²] = Σ_k C(h,k)2^k C((n−2k)/2,(s−k)/2)²`. The Cauchy–Schwarz loss
  `log₂(sd/crystal)` is

  | `n` | 8 | 16 | 32 | 64 | 128 | 256 |
  |---|---|---|---|---|---|---|
  | loss (bits) | 0.82 | **2.12** | 4.48 | 9.16 | 18.51 | **37.22** |

  — it **doubles with every doubling of `n`** (`≈ 0.145·n` bits). **R109's comfortable margins were
  measured at `n=16`, where the loss is 2 bits; at the prize it is 37.** Small-`n` measurement
  systematically understates this problem, and this table is the correction factor.
- **CORRECTION to R109's table.** Five of its eight primes — `17, 97, 113, 353, 577` — are
  *exceptional* (`N(0) ≠ crystal`), including `p = 577`, the row carrying its highest ratio `1.215`
  (there `N(0)/crystal = 102/70 = 1.457`). R109 read the rising ratio as a trend in `p`; it is
  substantially a trend in **exceptionality**.

## 6. The self-reciprocal form (the structure that made this visible)

`P_w(T) = ∏_{v∈μ_n}(1+Tz_v)` factors over `ℝ` as `∏_{i<h}(1 + c_iT + T²)`, `c_i = 2cos(2πwα^i/p)`,
because `μ_n = −μ_n` makes the alphabet closed under conjugation. Hence, **verified on 75
configurations with zero failures**: `e_s(z(w)) ∈ ℝ`, `e_j = e_{n−j}`, and `P_w(x) ≥ 0` for every
real `x` (each factor has discriminant `c_i²−4 ≤ 0`). `E(w)` being *real* is what makes `N` the
Fourier transform of a real measure and lets the ternary bookkeeping close.

## 7. What remains

> **Open 111-A.** For the prize's `(p,α)`: **`Σ_{r ∈ L∖0} q^{‖r‖²} ≤ 6.215`**, `q = 0.5052`.
> Known: every term is `≤ 2^{−15.76}`; a violation needs `≥ 2^{18.40}` minimum-norm vectors;
> the random-lattice value is `2^{−114.07}`; all but `2^{−107.53}` of primes satisfy it.

Two sub-questions this opens, both new:

1. **Minimum-norm rigidity.** For `‖r‖² = 16` at the prize, `p ≤ |N(β_r)| ≤ 16^{64} = 2^{256} = 2p`,
   so `N(β_r) ∈ {±p, ±2p}` and the AM/GM ratio of the 64 conjugates of `β_r\overline{β_r}` is
   `≤ 2^{0.016}`: **all 64 conjugate moduli lie within about `±2.4` of `16`.** Exact equality is
   impossible (`β\barβ = b ∈ ℤ` would force `p | b^{64}`, hence `p | b ≤ 16`). This is R110's
   rigidity in quantitative form and it is a codimension-63 condition on `r`.
2. **Kissing number.** Bounding `#{r ∈ L : ‖r‖² = 16}` by `2^{18.40}` would finish 111-A outright.
   Generic lattice theory does not reach it (the packing bound `(1+2R/λ_1)^h` gives `2^{237}`, and
   Minkowski's second theorem gives nothing at `det = p`); the arithmetic of `β_r` must be used.

## 8. Fences

§A is proved and verified exhaustively (44 primes, every class, zero mismatches) but only at
`n = 16`. §B is a four-line proof whose only non-elementary input is Banaszczyk's inequality
(standard, via Poisson summation); the numerical check uses truncated `ρ`, which makes it
conservative but not a proof of tightness. §C's `λ_1(L)² ≥ 16` follows from
`Tr(β\barβ) = φ(n)Σr_i²` (verified: 0 non-integer norms and 0 AM–GM violations in 4,000 random
vectors) plus `|N(β_r)| ≥ p` — and the forward implication `r ∈ L ⟹ p | N(β_r)` was checked with
**0 failures in 5,100 trials** (the converse fails 177 times, from the other primes above `p`,
which only makes §D's count conservative). §D's density is a genuine theorem but it is a statement
about **most primes**, not about *the* prime the prize fixes — the same gap R105 had, now 70.8 bits
smaller. §4's table holds `|𝔽| = 2^{255}` and `s = h+2`; the prize's `s = 130 = h+2` ✓, but other
rungs of R94's staircase were not recomputed. §5's antipodal model is exact for the first two
moments only. **The safety side did not move at all this round. The prize is not proved.**

*(Housekeeping: the `n = 8..64` sampling run for the superseded Open 109-A ratio is still in the
background; its result no longer bears on the target, since 111-B does not pass through `mean|E|`.)*
