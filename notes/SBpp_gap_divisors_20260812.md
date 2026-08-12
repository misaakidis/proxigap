# S-B″ ATTACKED — the statement was at the wrong level; the right one is elementary
**2026-08-12.** Attacks `notes/SYNTHESIS_three_certificates_20260812.md` §7.
Code `experiments/SBpp_gap_divisors.py`, data `notes/data_SBpp_gap_divisors.txt`.

> **First, a correction to my own statement.** I posed S-B″ as *"`ker Ψ` misses `{−1,0,1}^{n/2}`"* —
> the **level-0** lattice. That is the wrong object: at the prize's `δ ≈ r_E` that lattice contains
> about `2^{296 265}` box points while the actual solution set is empty. Forcing level-0 rigidity
> first — what Theorem B does — asks for something a factor `1.585` too strong, on top of the
> `≈ 6` determinant-vs-counting loss. **The residual factor is `9.49`, not `6`.**
>
> **Second, the right statement is much prettier**, and it comes with four elementary
> characteristic-free theorems, all verified exhaustively (25/25 cells, zero failures):
>
> > **S-B″.** Let `n = 2^b`, `μ_n ⊂ 𝔽_p`. Classify the monic `F | x^n − 1` of degree `s` whose top
> > `h` coefficients below the leading term vanish — a **gap of length `h`**. Conjecture:
> > `F(x) = Q(x^M)`, `M` the least power of two exceeding `h`, apart from `poly(n)` exceptions.
> > **One long gap forces periodic gaps.**

---

## 1. `r_E` is exactly a counting threshold — and nothing else

`{v ∈ 𝔽_p^n : v̂(i) = 0, i = 1..h}` is an MDS code `𝒟_h` of dimension `n−h` (a GRS code: the
spectrum vanishes on `h` consecutive frequencies). A tube/agreement set is a **weight-`j` binary
vector in `𝒟_h`**. The annealed count is `C(n,j)/p^h`, and

> `C(n,j)/p^h = 1  ⟺  n·H₂(δ) = h·b  ⟺  δ = 1 − ρ − H₂(δ)/b  ⟺  **δ = r_E**.`

**Verified to `10^{−16}` at all four rates** (`data` §0): the `q`-ary entropy inverse and the fixed
point of `1−ρ−H₂(δ)/b` agree exactly. `h` at `r_E` is `4112 / 3357 / 2260 / 1408`.

> **So the ceiling is not a coding-theoretic constant. `r_E` is precisely where the expected number
> of binary codewords in the codimension-`h` MDS code crosses one.** That is the cleanest statement
> of the prize's answer this program has produced, and it makes the residual gap arithmetic:

| certificate | threshold on `h·b` (at `ρ=1/2, δ≈1/2`) | in units of `n` |
|---|---|---|
| **truth** (counting binary vectors in `𝒟_h`) | `n·H₂(δ)` | **1.00 n** |
| level-0 counting (`3^{n/2}/p^{h/2} < 1`) | `n·log₂3` | 1.58 n |
| **determinant at level 0** (Theorem B) | `(n/2)·log₂(δn)` | **9.50 n** |

> **Residual factor `9.49 = 1.585 × 5.99`** — the first factor is the price of reducing to level 0
> at all, the second is determinant-versus-counting *within* level 0. My earlier "factor 6" was only
> the second.

## 2. Four elementary theorems — no norms, no cyclotomic input, no characteristic hypothesis

All four are proved below and verified exhaustively over all `2^{16}` subsets at `n = 16`, for
`p ∈ {17, 97, 193, 641, 3169}` and `h ∈ {1,2,3,4,7}` — **25 cells, zero failures**.

> ### D1 (minimum-weight classification) [PROVEN]
> A solution of weight exactly `h+1` has `e₁ = … = e_h = 0` and degree `h+1`, so
> `z_A(x) = x^{h+1} − c`: `A` is a fibre of `x ↦ x^{h+1}`, which has `h+1` elements in `μ_n` iff
> `gcd(h+1, n) = h+1`. **Hence the weight-`(h+1)` solutions are exactly the cosets of `μ_{h+1}`, and
> they exist iff `(h+1) | n`.**

Verified including the negative direction: at `h = 2` (`h+1 = 3 ∤ 16`) the weight-3 solution count is
`0` in every cell; at `h = 1, 3, 7` it is `n/(h+1) = 8, 4, 2`.

> ### D2 (decomposition) [PROVEN]
> `𝒮 := {A : 1_A ∈ 𝒟_h}` is closed under **complement** (`1 ∈ 𝒟_h`), **disjoint union**, and
> **nested difference** (`1_{A∖B} = 1_A − 1_B` is still `0/1`). Peeling minimal elements one at a
> time therefore shows: **every solution is a disjoint union of minimal solutions.**

In char 0 the minimal solutions are exactly the `μ_M`-cosets, so D2 **reproduces Theorem A's count
`C(n/M, j/M)` with no cyclotomic argument at all.** Verified: at `p = 641, 3169` the minimal count is
exactly `n/M` — `8, 4, 4, 2, 2` for `h = 1,2,3,4,7` (`M = 2,4,4,8,8`). Dead on.

> ### D3 (reconstruction) [PROVEN]
> Comparing coefficients in `∏_{a∈A}(1−at) ≡ 1 (mod t^{h+1})` gives, for every `(s−h)`-subset
> `C ⊆ A`, `e_m(A∖C) = (−1)^m h_m(C)` for `m ≤ h`, i.e.
> > **`∏_{a ∈ A∖C}(X − a) = Σ_{i=0}^{h} h_{h−i}(C)·X^i`**  (`h_m` = complete homogeneous symmetric).
>
> **Any `s−h` elements of a solution determine the rest.** Hence
> > **`N_s ≤ C(n, s−h) / C(s, s−h)`** — and for fixed excess `e := s−h` this is `≤ (n/s)^e`,
> > **polynomial in `n`, unconditionally.**

> ### D4 (Schur form) [PROVEN]
> `A` is a solution iff **`h_h(B) = 0` for every `(s−h+1)`-subset `B ⊆ A`** — the vanishing of every
> maximal minor of the generalized Vandermonde with exponents `{0,…,s−h−1, s}`; the Schur function
> for that exponent gap is `s_{(h)} = h_h`. At `s = h+1` this reads
> `h_h(b₁,b₂) = (b₁^{h+1} − b₂^{h+1})/(b₁−b₂) = 0`, which **is** D1.

D4 lands the problem squarely in `[ST20a]`/`[GLSTW]`'s world — vanishing minors of generalized
Vandermonde matrices — from the opposite side.

### 2.1 What the accidental minimal solutions look like

The real content of S-B″ is the **accidental minimal** solutions (minimal, and not a coset):

| `p` | `h` | `s` | excess `e` | #minimal accidental | **D3 bound** | annealed `C(n,s)/p^h` |
|---|---|---|---|---|---|---|
| 17 | 1 | 3 | 2 | **32** | 40.0 | 32.94 |
| 17 | 1 | 4 | 3 | 80 | 140.0 | 107.06 |
| 17 | 2 | 5 | 3 | 16 | 56.0 | 15.11 |
| 97 | 1 | 4 | 3 | 16 | 140.0 | 18.76 |
| 193 | 1 | 5 | 4 | 16 | 364.0 | 22.63 |
| **641, 3169** | 1 | — | — | **0** | — | — |

Three readings. **(i)** They start at excess `e = 2` exactly — `e = 1` is closed by D1, with no
characteristic hypothesis. **(ii)** At the first accidental weight the **D3 bound is nearly tight**
(32 actual against 40) and the annealed count is nearly exact (32.94). **(iii)** They disappear
entirely once `p` is large enough — at `h = 1`, between `p = 193` and `p = 641`.

## 3. The reduction that matters

D2 turns the whole problem into a count of **minimal** solutions. In char 0 there are exactly
`n/M` of them (the `μ_M`-cosets), and `C(n/M, j/M)` is the full answer. At the prize we need the
weight-`j` count `≤ ε*q = 2^{b−128}`, and `C(128,64) = 2^{124}` is what the coset family supplies.
So:

> ### S-B″, REDUCED
> **`#{minimal solutions} ≤ O(n/M)`  ⟹  S-B″.**
> (In char 0 it is exactly `n/M`; measured exactly `n/M` at `p = 641, 3169`.)

This is a much better target than "count all solutions": minimal solutions have weight `≥ h+1`, are
irreducible, and D1 already classifies the lightest ones.

## 4. What S-B″ is, in three other vocabularies

- **Uncertainty principle.** `1_A : ℤ/n → 𝔽_p` has its DFT vanishing on the window `{1,…,h}`. For
  `n` prime, Tao's uncertainty principle would forbid this outright; for `n = 2^b` it fails exactly
  because of subgroups — and the subgroup-structured functions *are* our coset solutions. **S-B″ is
  the statement that over `𝔽_p` the only binary "combs" are the char-0 (crystal) combs**, up to
  `poly(n)` exceptions. This is the same object as the repo's `Uncertainty.lean` (combs as
  Donoho–Stark equality cases), now in char `p`.
- **Lacunary polynomials.** "A divisor of `x^n − 1` with one long gap is a polynomial in `x^M`" is a
  char-`p` analogue of the Lam–Leung theory of vanishing sums of roots of unity
  (`notes/vanishing_sums_literature_verdict.md`), which settles the char-0 case.
- **Binary codewords of an MDS code.** How many `0/1` vectors of weight `j` lie in a GRS code of
  codimension `h` over `𝔽_p`? Annealed `C(n,j)/p^h`; the question is a pointwise bound.

## 5. Status, honestly

**Not closed.** What this round delivers:

1. **A corrected statement** — the previous one was at the wrong level and would not have implied
   the prize even if proved.
2. **`r_E` identified exactly** as the binary-in-MDS counting threshold (verified to `10^{−16}`),
   which makes the ceiling a single counting statement and the residual gap arithmetic (`9.49`).
3. **Four unconditional, characteristic-free theorems** (D1–D4), verified 25/25. D1 closes excess
   `e = 1` outright; D3 is polynomial for any fixed excess — **exactly the regime where Theorem B's
   norm bound is weakest, so D3 and Theorem B are complementary, not competing.**
4. **A clean reduction**: S-B″ ⟸ `#{minimal solutions} = O(n/M)`.

**Fences.** Exhaustive verification is `n = 16` only, `h ≤ 7`, five primes. D1–D4 are proved in
general and use only `p > h` (for Newton in the `e_i ↔ p_i` step; D1/D3/D4 are direct and need not
even that). The measured claim "minimal weights never exceed `n/2 + 1`" is an observation at
`n = 16`, **not** a theorem, and I am not using it. Nothing here bounds the number of minimal
solutions pointwise — that is the whole remaining problem.
