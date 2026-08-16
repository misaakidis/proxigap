# THE PRIZE — ROUND 114: 111-E is false, ideal lattices are perfectly balanced, and Lehmer's problem bounds the kissing number
**2026-08-16.** Olympiad discipline, applied to my own conjecture: **before proving it, test it against
the extremal objects the subject already knows.** The Leech lattice nearly breaks it; the extremal
48-dimensional lattice breaks it outright. The refutation then points at exactly which property of
the prime ideal was doing the work — and that property turns out to be provable, twice over: once by
Hadamard, once by the solved Lehmer problem for abelian extensions.

> **A. 111-E IS FALSE.** R113 guessed the last line must be
> `ρ_q(L∖0) ≤ C(θ(q)^h−1)/det(L)` for `λ_1² ≥ det^{2/h}`. Take `Λ_{48}` an extremal even unimodular
> 48-dimensional lattice (minimum 6, **52,416,000** minimal vectors), scale by `c² = 8/3`, and set
>
> > **`L = c·Λ_{48} ⊥ 4ℤ^{79} ⊥ 2^{63.04}ℤ`  —  dim 128, `det = 2^{255}`, `λ_1² = 16 ≥ p^{2/128}`,**
> > **and `ρ_σ(L∖0) = 485,879`, against the target `6.215`. A factor `78,183`.**
>
> **And the Leech version is a near miss**: `Λ_{24}` scaled to minimum 16 gives `ρ_σ(L∖0) = 4.979` —
> **`0.80` of the target.** The prize's whole `2.85`-bit slack is within `25%` of being consumed by a
> 24-dimensional block. *(Both computed exactly by the theta transformation, using unimodularity.)*
>
> **Independent confirmation: the LP is infeasible, in two lines.** A Cohn–Elkies certificate needs
> `g ≥ ρ_σ` on `‖x‖² ≥ 16` with `ĝ ≤ 0` off the origin; but `ĝ ≤ 0` a.e. makes `g` a negative
> multiple of a positive-definite function, so `g ≤ 0` everywhere — contradicting `g ≥ ρ_σ > 0`.
>
> **B. WHAT THE COUNTEREXAMPLE VIOLATES: IDEAL LATTICES ARE PERFECTLY BALANCED.**
> If `β ∈ 𝔞` attains `λ_1`, then `β, ζβ, …, ζ^{h−1}β` all have the same norm (multiplication by a
> root of unity is an isometry) and are `ℚ`-independent. Hence
>
> > **`λ_1(𝔞) = λ_2(𝔞) = ⋯ = λ_h(𝔞)`, and the minimal vectors span all `h` dimensions.**
>
> The counterexample's minimal vectors span **48 of 128**. *(Measured at `n=16`: exactly `16 = w_K`
> minimal vectors at every prime, spanning rank `8 = h`.)*
>
> **C. THEOREM 114-A — THE KISSING NUMBER AT THE CERTIFICATE NORM.** At the prize
> (`p ∈ [2^{254.55}, 2^{256})`, so `‖r‖² = 16` is the certificate value):
>
> > **`#{r ∈ L : ‖r‖² = 16} ≤ 512`.**
>
> *Proof.* `|N(β)| ≤ 16^{64} = 2^{256}` and `p | N(β)`, so `(β) = 𝔭𝔞` with `N(𝔞) ≤ 2`; since `2` is
> totally ramified there are at most **2** such `𝔞`. Two generators of the same ideal differ by a
> unit `u`; the AM/GM ratio `16/p^{1/64} ≤ 1.0109` forces `Σ_c(log(b_c/16))² ≤ 5.335` for the
> conjugate moduli, hence `Σ_c|log|σ_cu|| ≤ 26.13` and **`h(u) ≤ 0.10208`**. By
> **Amoroso–Dvornicich** (`ℚ^{ab}` has the Bogomolov property, `h ≥ (log 5)/12 = 0.13412`), `u` is a
> root of unity. So each ideal contributes one `μ_{256}`-orbit: `2 × 256 = 512`. ∎
>
> **R111 needed `≤ 345,146`. We get `512` — a factor `674` to spare**, and the norm-16 level now
> contributes at most `512·q^{16} = 0.0092` of the `6.215` budget.
>
> **D. HADAMARD RIGIDITY (the same conclusion, geometrically).** Balance gives 128 independent
> vectors of norm² 16 spanning `L'` with `det(L') = [L:L']·p ≥ p`, while Hadamard gives
> `det(Gram) ≤ 16^{128}`. Hence **`[L:L'] ≤ 2`** and **`det(Gram/16) ≥ 1/4`** — a Hadamard ratio of
> `1/2` **in dimension 128**. The eigenvalues then satisfy `Σ_i(log μ_i)² ≤ 5.335`: the
> minimal-vector Gram matrix is within log-Frobenius distance `2.31` of `16·I`.

---

## 1. Why testing against known extremal objects was the right move

The subject's extremal lattices are exactly the objects that stress a Gaussian-mass bound, and they
are tabulated. Scaling one to the certificate minimum and padding with `4ℤ^k` costs nothing in
`λ_1` and buys the block's whole theta:

| block | dim | min | minimal vectors | `log₂ det(block)` | `ρ_σ(L∖0)` | vs target `6.215` |
|---|---|---|---|---|---|---|
| Leech `Λ_{24}` | 24 | 4 | 196,560 | 24.00 | **4.979** | `0.80×` — near miss |
| extremal `Λ_{48}` | 48 | 6 | 52,416,000 | 33.96 | **485,879** | **`78,183×` — refuted** |

The mechanism is transparent once seen: `ρ_σ(M) ≈ σ^{dim}/det(M)` for a block whose determinant per
dimension is *below* `σ = 2.145`. The `Λ_{48}` block has `det^{1/48} = 2^{0.708} = 1.63 < σ`, so the
Gaussian sees `σ^{48}/det = 2^{18.9}` of its points. A **balanced** lattice of determinant `p` has
`det^{1/128} = 3.98 > σ` in every direction and sees `≈ 1`.

> **So the operative hypothesis was never `λ_1`; it is `det^{1/k}` of every sublattice — and the
> ideal structure supplies it through balance, not through the minimum.**

## 2. Balance, and the three things it is equivalent to

`λ_1 = λ_h` is one face of a single fact about `βℤ[ζ] ⊆ 𝔭`. The others, all verified:

- **AM–GM equality ⟺ the `ζ`-orbit is orthogonal.** The Gram of `{ζ^iβ}` in the coefficient
  embedding is `Tr(ζ^{i−l}ββ̄)/h`; if `ββ̄ = b ∈ ℤ` this is `b·Tr(ζ^{i−l})/h = 0` off the diagonal.
  **Measured: max off-diagonal / `‖r‖²` = `8.5×10^{−16}` over all balanced cases in 4,000 vectors.**
  So at equality `βℤ[ζ]` is a *scaled `ℤ^{128}`*, and `det = |N(β)| = (‖r‖²)^{64}` exactly.
- **⟺ an autocorrelation symmetry** (elementary, and the cleanest form). `|R(z)|²` is constant on the
  primitive `2h`-th roots of unity iff `z^h + 1` divides `R(z)R(1/z) − ‖R‖²`, which unwinds to
  > **`c_k = c_{h−k}` for `k = 1,…,h−1`,  where `c_k = Σ_i r_i r_{i+k}`.**
  **Measured: 0 mismatches in 6,000 vectors.**
- **⟺ the minimal-vector Gram is `16·I`** — the `det(Gram/16) = 1` end of §D.

## 3. Theorem 114-A's domain, and its shape at small `n`

The height bound is sensitive to how close `p` is to `2^{256}`:

| `log₂ p` | 254.0 | 254.4 | **254.55** | 255.0 | 255.5 | 255.9 |
|---|---|---|---|---|---|---|
| `h(u) ≤` | 0.1657 | 0.1409 | **0.1314** | **0.1021** | 0.0665 | 0.0276 |
| `< (log5)/12 = 0.1341`? | ✗ | ✗ | **✓** | **✓** | ✓ | ✓ |

> **The argument holds exactly for `log₂p ≥ 254.55`, and the prize's `|𝔽| ≈ 2^{255}` sits inside it**
> — one more instance of the prize's parameters landing just within a method's domain (R111 §4,
> R113 §3).

**Verified in shape at `n = 16`** (where `K = ℚ(ζ_{16})` has class number 1, so `𝔭` is principal and
the theorem predicts exactly one `μ_{16}`-orbit):

| `p` | 257 | 401 | 577 | 1153 |
|---|---|---|---|---|
| `λ_1²` | 5 | 5 | 6 | 7 |
| **# minimal vectors** | **16** | **16** | **16** | **16** |
| rank of their span | 8 | 8 | 8 | 8 |

`16 = w_K` exactly, in every row: one orbit, spanning everything. ✓

**Corollary.** If neither `𝔭` nor `𝔭𝔮_2` is principal, then `λ_1(𝔭)² ≥ 17`.

**Where the method stops.** Binary search on the same inequality: it survives to `‖r‖² ≤ 16.126` and
no further. Reaching R112's binding regime `‖r‖² ≈ 92` would need a log-unit lattice minimum of
`29.4` in `ℓ²`, against `3.03` from Amoroso–Dvornicich (and `≈ 9.4` from the regulator heuristic).
**The height route closes the minimum and nothing beyond it.**

## 4. Two exact side results

- **`ρ_σ(L)` depends only on `p`, not on `α`.** `σ_c : ζ ↦ ζ^c` acts on coefficient vectors as a
  **signed permutation** (because `ζ^{128} = −1` folds the exponents), hence as an isometry, and it
  carries `L_{α^c}` onto `L_α`. **Measured: exactly 1 distinct value of `ρ` over all 8 choices of `α`
  at each of 5 primes.** So R113 §6's "no averaging family" is not merely weak — **averaging over `α`
  is exactly vacuous**, because every `L_α` is the same lattice up to isometry.
- **The Mahler/resultant certificate.** Computing the resultant from the *roots* instead of the
  coefficients: `N(β) = Res(R, x^h+1) = a_d^h ∏_j(ρ_j^h + 1)`, so `|N(β)| ≤ 2^{deg R}M(R)^h` and
  > **`M(R) ≥ (p/2^{h−1})^{1/h} = 2` for every nonzero `r ∈ L`.**
  **Verified: 0 mismatches in 3,000 vectors, and the domination ratio reaches `1.0000`** (tight).
  Via Landau (`M ≤ ‖R‖_2`) this is weaker than AM–GM, but it constrains the **roots** of `R`, which
  the coefficient certificate does not.

## 5. The architecture of a proof, now visible

Grouping `L∖0` by the ideal generated:

> **`ρ_σ(L∖0) = Σ_{𝔞 : 𝔭𝔞 principal} Σ_{u ∈ O_K^*} q^{‖u·β_𝔞‖²}`**

Three arithmetic inputs, cleanly separated:

| input | supplies | status |
|---|---|---|
| **norm certificate** (AM–GM on conjugates) | `‖uβ‖² ≥ (p·N𝔞)^{1/64}` for every term | **proved** (R98/R111) |
| **unit group** (Lehmer / Bogomolov) | how many `u` survive per ideal | **proved at the minimum** (114-A); Amoroso–Dvornicich |
| **class group** (ideal counting in a class) | how many `𝔞` make `𝔭𝔞` principal | **missing** — needs Hecke `L`-functions at `Y = 2^{162}` against `√\|d_K\| = 2^{448}` |

The first two are now theorems in their range. **The third is the whole remaining gap**, and R113 §5
located why it is out of reach: the range is 285 bits below where the analytic theory starts.

## 6. Why 111-F (ideal lattices are theta-generic) should still be true

`disc(ℚ(ζ_{2^k})) = ±2^{(k−1)2^{k−1}}`, so the root discriminant is **exactly a power of two**:

> **`rd(ℚ(ζ_{2^k})) = |d_K|^{1/φ(n)} = 2^{k−1} = n/2`.**

| `n` | 16 | 32 | 64 | 128 | **256** | 512 |
|---|---|---|---|---|---|---|
| root discriminant | 8 | 16 | 32 | 64 | **128** | 256 |

Vlăduţ's lattices with exponentially large kissing numbers are built from number fields with
**bounded** root discriminant (the best known towers sit at `≈ 82.2`). At `n = 256` we are at `128`, already
past that, and the family gets worse with `n` — linearly.

> **The very feature that makes `ℚ(ζ_{2^k})` useless for dense packings — its root discriminant
> growing like `n/2` — is what makes its ideal lattices theta-generic.** That is the structural
> reason to believe 111-F, and it is the reason the counterexample of §A had to be built from a
> *unimodular* block rather than from an ideal.

## 7. Fences

§A's two lattices are exact constructions and the thetas are computed by the theta transformation,
which needs only unimodularity of the block — but the numbers depend on published values
(`Λ_{48}`: min 6, `N_6 = 52,416,000`, `N_8 = 39,007,332,000`) that I have taken from the literature
and not verified. **An earlier run of this computation used the reciprocal nome and gave `9.4×10^9`;
the corrected value is `4.86×10^5`. The refutation is unaffected; the Leech number changed from
"counterexample" to "near miss", and the near-miss reading is the corrected one.** §B is a two-line
proof and is verified at `n=16` only. §C's proof chain is complete but rests on Amoroso–Dvornicich's
`(log 5)/12`, which I have from the literature (J. Number Theory 80 (2000) 260–272) and not checked;
the constant is stated there as nearly sharp (an element of height `log 7/12` exists). The domain
`log₂p ≥ 254.55` is computed from my own explicit constants (`g(−A)` convexity step), each of which
is a valid but not optimal inequality, so the true domain is at least this large. §D is exact. §4's
`ρ`-independence is proved and verified exhaustively at `n=16`. §5's table is an organising claim,
not a theorem. §6 is a structural argument, not a proof — root discriminant governs *asymptotic*
packing families, and says nothing rigorous about one fixed lattice. (The script that produced §6
used `|d_K| = 2^{φ(n)(k−1)−1}`, one power of two too small; the correct discriminant is
`2^{(k−1)2^{k−1}} = 2^{896}` at `n=256`, giving root discriminant exactly `128` rather than
`127.31`. R113 §5's `√|d_K| = 2^{447.5}` should read `2^{448}`; nothing downstream changes.) **The counterexample kills my own
R113 conjecture; one new unconditional theorem (114-A) is proved, covering the minimum norm only.
The safety side is untouched. The prize is not proved.**
