# THE MINOR LOCUS: maximality attacked analytically, and the equidistribution question reformulated.
# **Four results.** (1) **Theorem 19, the parity law** — the interior minor `W_{i,k}` is *nonzero for
# every subset* whenever `i ≢ k (mod 2)`, at every rung, by a two-line mod-2 argument. Measured to be
# **exact** (it predicts precisely the empty cells) at `u = 16` for all `a = 2..8`. (2) **Theorem 20, the
# λ² layer** — a second λ-adic layer forces `Σ_{i∈A} i ≡ 0 (mod 2)` on a further family of cells, and
# it flags **exactly** the cells whose locus is lift-only. (3) **The sum-pin is dominated** — Lemma 7.1
# one rung down bounds the σ₁-fibre by `2^59.67` against the product-pin's `2^117.15` at `u = 256`:
# **domination by 2^57.48**, so the σ₁ direction is not the binding constraint. (4) **Theorem 21, the
# accident window** — an accident at `(p, ω)` requires `p | Res(Φ_u, X)`, a nonzero integer of size
# `≤ a^{u/2}`. **This replaces thin-subgroup equidistribution by resultant divisibility**: an elementary
# statement about prime factors of a bounded integer, not an analytic one about how a sum distributes.
#
# **BIT-GAIN 0.0000.** No bound on `δ*` or on `Λ_max` moves. What moves is the method: two of the four
# residuals now have elementary formulations, and the parity law is the first *total* obstruction in
# this program — it kills a family of cells outright rather than bounding them.

*Round output. **[P]** proved, **[M]** measured this round, **[S]** scanner-sourced. Provenance is
marked per claim. §6 lists what is **not** claimed.*

---

## 0. A framing correction I owe

I have been calling this object "the minor **variety**" and asking for its **decomposition**. That is
wrong and it was steering me toward the wrong tools. The object is

> `𝒱_{i,k} = { A ⊆ ℤ/u : |A| = a, W_{i,k}(A) = 0 }`,  `W_{i,k} = σ_iσ_{k+1} − σ_{i+1}σ_k`,

a subset of the **finite** set of `C(u,a)` subsets. There is no scheme, no dimension, no irreducible
decomposition — the "coordinates" `A` are not free parameters. It is a **counting and rigidity**
question, and the tools that work on it are congruences and vanishing-sum theorems, not algebraic
geometry. Everything below is elementary as a consequence, which is the point: the algebraic-geometry
framing had me looking for machinery when a mod-2 map suffices.

Throughout, `u = 2^κ`, `ζ = ζ_u`, and `ℤ[ζ] = ℤ[x]/(x^{u/2}+1)`. Set `λ = 1 − ζ`, so `(λ)^{u/2} = (2)`
and the residue field `ℤ[ζ]/λ` is `𝔽₂`. At level 2 in the prize configuration, `a = u/2 − 2`.

## 1. Theorem 19 — the parity law **[P]**

**Theorem 19.** Let `A ⊆ ℤ/u`, `|A| = a`. If
> `C(a,i)·C(a,k+1) + C(a,i+1)·C(a,k) ≡ 1 (mod 2)`,

then `W_{i,k}(A) ≠ 0`. In particular the locus `𝒱_{i,k}` is **empty** — no subset at all, lifted or
otherwise.

*Proof.* Reduction mod `λ` is a ring map `φ : ℤ[ζ] → 𝔽₂` with `φ(ζ) = 1`. Hence
`φ(σ_j(A)) = Σ_{|S|=j} 1 = C(a,j) mod 2`. Applying `φ` to `W_{i,k}` gives the displayed expression. A
ring map sends `0` to `0`, so `φ(W) = 1` forces `W ≠ 0`. □

Two lines. What makes it bite is Lucas: `C(a,j)` is odd exactly when `j` is a submask of `a` in binary.

**The submask fact.** At level 2 in the prize configuration `a = u/2 − 2 = 2^{κ−1} − 2`, whose binary
form is `1…10`. Its submasks are **exactly the even integers `≤ a`**. Verified `κ = 3..20` **[M]**
(`experiments/minor_locus.py`), and immediate from the binary form: the mask has a `1` in every
position except the last, so a submask is any number `≤ a` with last bit `0`.

**Corollary 19.1.** At level 2, `i ≢ k (mod 2) ⟹ 𝒱_{i,k} = ∅`, **at every rung**.

*Proof.* Say `i` even, `k` odd. Then `i, k+1` are both even hence submasks, so the first product is `1`;
`i+1, k` are both odd hence not submasks, so the second is `0`. `φ(W) = 1`. Symmetrically for `i` odd,
`k` even. □

**This is the first *total* obstruction in the program.** Every previous result bounded a count; this
one empties a cell. And it is rate-independent and rung-independent: no `u`, no `p`, no field enters.

### 1.1 The parity law is exact, not merely sufficient **[M]**

At `u = 16` I computed `𝒱_{i,k}` exhaustively over all `C(16,a)` subsets for every `a = 2..8` and every
cell `(i,k)`, `1 ≤ i ≤ a`, `0 ≤ k < i`, in char 0:

| `a` | cells | Theorem 19 kills | **measured empty** | agree? |
|---|---|---|---|---|
| 2 | 3 | 2 | 2 | ✓ |
| 3 | 6 | 3 | 3 | ✓ |
| 4 | 10 | 2 | 2 | ✓ |
| 5 | 15 | 8 | 8 | ✓ |
| 6 | 21 | 12 | 12 | ✓ |
| 7 | 28 | 7 | 7 | ✓ |
| 8 | 36 | 2 | 2 | ✓ |

**Theorem 19's kill set equals the empty set exactly, for all seven values of `a`.** Not "contained in" —
equal. Every cell it does not kill has a solution. So at this rung the mod-`λ` layer is a complete
answer to *which cells are empty*. Whether that exactness persists at every rung is **not claimed** —
it is a measurement at `u = 16`.

## 2. Theorem 20 — the λ² layer **[P]**

The parity law says nothing when `i, k` have the same parity, because both products vanish mod 2. The
natural refinement is the next `λ`-adic layer.

**Theorem 20.** For `A ⊆ ℤ/u` with `|A| = a`, write `T(A) = Σ_{i∈A} i ∈ ℤ`. Then
> `σ_j(A) ≡ ε_j + λ·δ_j (mod λ²)`,  `ε_j = C(a,j) mod 2`,  `δ_j = C(a−1,j−1)·T(A) mod 2`.

*Proof.* `ζ^m = (1−λ)^m ≡ 1 − mλ (mod λ²)`. This is well defined in `m mod u`: changing `m` by `u`
changes the value by `uλ`, and `2 | u` gives `λ | u`, so `uλ ≡ 0 (mod λ²)`. Summing over the `j`-subsets
`S ⊆ A` with `s(S) = Σ_{i∈S} i`,
`σ_j ≡ C(a,j) − λ·Σ_{|S|=j} s(S)`, and `Σ_{|S|=j} s(S) = C(a−1,j−1)·T(A)` since each element of `A`
appears in `C(a−1,j−1)` of the `j`-subsets. Finally, for a rational integer `N`, `λN ≡ 0 (mod λ²)` iff
`λ | N` iff `2 | N`; and `C(a,j) ≡ ε_j (mod λ²)` because an even integer lies in `(λ)^{u/2} ⊆ (λ²)` for
`u ≥ 4`. □

**Corollary 20.1.** Suppose `C(a,i)` and `C(a,k)` are odd and `C(a,i+1)`, `C(a,k+1)` are even — the
case Theorem 19 cannot see. Then
> `W_{i,k}(A) ≡ λ · T(A) · (C(a−1,i) + C(a−1,k)) (mod λ²)`.

Hence if `C(a−1,i) ≢ C(a−1,k) (mod 2)`, then `W_{i,k}(A) = 0` **forces `T(A) ≡ 0 (mod 2)`**.

**Consistency with the lifts.** An antipodal lift is `A = B ⊔ (B + u/2)` with `|B| = a/2`, so
`T(A) = 2Σ_{i∈B} i + (a/2)(u/2)`, and `(u/4 − 1)(u/2)` is even for `u ≥ 4`. So `T` is even on every
lift — the layer never contradicts the family we are trying to isolate. **[P]**

**Verification.** The lemma itself was checked directly — dividing `σ_j − ε_j` by `λ` in `ℤ[ζ]` and
comparing the quotient mod `λ` against `δ_j` — over **26 026 instances** spanning `u = 8, 16, 32`,
`a = 1..8`, sampled subsets, all `j`: **0 failures** **[M]**.

### 2.1 The λ² layer predicts which cells are dirty **[M]**

The striking part is at the level of *cells*, not subsets. At `u = 16`, `a = 6 = u/2 − 2`:

| cell `(i,k)` | `C(a−1,i)` mod 2 | `C(a−1,k)` mod 2 | Cor. 20.1 flags? | `|𝒱_{i,k}|` | lift-only? | all solutions have `T` even? |
|---|---|---|---|---|---|---|
| (2,0) | 0 | 1 | **yes** | 56 | **yes** | yes |
| (4,0) | 1 | 1 | no | 296 | no | no |
| (4,2) | 1 | 0 | **yes** | 56 | **yes** | yes |
| (6,0) | 0 | 1 | **yes** | 56 | **yes** | yes |
| (6,2) | 0 | 0 | no | 392 | no | no |
| (6,4) | 0 | 1 | **yes** | 56 | **yes** | yes |

(56 = the number of antipodal lifts at `u = 16`, `a = 6`.)

**The four flagged cells are exactly the four lift-only cells; the two unflagged cells are exactly the
two that admit non-lift solutions.** And across all `a = 2..8`, the flagged set is **disjoint from the
dirty set** every time **[M]**. So Corollary 20.1 is a *proved* criterion that, at this rung, separates
the clean cells from the dirty ones with no error.

This is worth stating plainly: **the λ-adic filtration stratifies the minor locus, layer by layer.**
Layer 1 (mod `λ`) empties the odd-difference cells. Layer 2 (mod `λ²`) identifies which of the
remaining cells are lift-only. That is a method, not a one-off — layers `λ³, λ⁴, …` are available and
computable by the same expansion.

## 3. The `(a,0)` cell, in one line **[P]**

`W_{a,0} = σ_aσ_1 − σ_{a+1}σ_0 = σ_aσ_1`, since `σ_{a+1} = 0`. And `σ_a = ∏_{i∈A} ζ^i` is a root of
unity, hence nonzero. So

> `W_{a,0}(A) = 0 ⟺ σ_1(A) = 0 ⟺ Σ_{i∈A} ζ^i = 0 ⟺ A is antipodally closed` (Lemma 7.1).

`𝒱_{a,0} = {lifts}`, exactly, at every rung, with no measurement. Matches the measured `(6,0) = 56`. ✓

## 4. The sum-pin is dominated by the product-pin **[P]**

Maximality asks whether the pinned family is the largest thing satisfying the constraints. The two
constraints in play pin a **sum** (`σ₁`) and a **product** (`∏B` in the group `μ_s`). Which binds?

By Lemma 7.1 applied **one rung down** (at rung `u/2`), the `σ₁`-fibre is a union of antipodal-swap
classes, so its size is at most `C(u/4 − 1, u/8)`. The product-pin fibre is `C(u/2, u/4 − 1)/(u/2)`
from the product-pin theorem.

| rung `u` | log₂ product-pin fibre | log₂ σ₁-fibre (Lem. 7.1 at `u/2`) | **domination** |
|---|---|---|---|
| 16 | 2.81 | 1.58 | 1.22 |
| 64 | 24.08 | 12.65 | 11.42 |
| **256** | **117.15** | **59.67** | **57.48** |
| 1024 | 498.17 | 250.67 | 247.50 |

**The product pin dominates by `2^57.48` at the prize rung, and the gap grows.** So the `σ₁` direction
is not the binding constraint on maximality, and a maximality argument may work modulo the product pin
alone. That is a genuine simplification of the target: one constraint instead of two.

## 5. Theorem 21 — the accident window, and what happens to equidistribution **[P]**

The other half of the round. Open item (A) is the accident orbit count `ω_m`, which
`ORCH_the_corpus_answers.md` identified with open item (D) via **thin-subgroup equidistribution** —
Katz's theorem for the full group, open for the thin subgroup. That identification stands. What
changes here is that the *object* has an elementary description that the analytic framing obscures.

**Setup.** Write `x ∈ {−1,0,1}^u` and `X(z) = Σ_{j<u} x_j z^j`. Then
> `#{x : Σ_j x_j ω^j ≡ 0 (mod p)}` for `ω` a primitive `u`-th root mod `p`

is exactly the count the `ω_m` character sum computes, since
`Σ_t ∏_j (1 + 2cos(2πt v_j/p)) = p·#{x ∈ {−1,0,1}^u : Σ x_j v_j ≡ 0}`. Split it:

- **structural** solutions: `Φ_u(z) | X(z)` in `ℚ[z]`. These vanish in char 0 and for **every** `p`.
  This is the pinned family.
- **accidents**: everything else — solutions that exist mod `p` but not in char 0.

**Theorem 21.** Let `X` be nonstructural with support size `≤ a`. Then
`R(X) := Res(Φ_u, X) = ∏_{ζ' primitive} X(ζ')` is a **nonzero rational integer** with
`1 ≤ |R(X)| ≤ a^{u/2}`. An accident at `(p, ω)` requires `p | R(X)`. Consequently:

> **(i) There are no accidents at all for `p > a^{u/2}`.**
> **(ii)** `Σ_{all p} Σ_{ω} (accident incidences) ≤ 3^u · log₂(a^{u/2}) = 3^u·(u/2)·log₂ a`,
> and `≥ #{x nonstructural : |R(X)| > 1}`.

*Proof.* `R(X) = 0` iff `Φ_u` and `X` share a root iff `Φ_u | X` (irreducibility), i.e. iff `X` is
structural. `|X(ζ')| ≤ a` for each of the `φ(u) = u/2` primitive roots gives the bound. `X(ω) ≡ 0 (mod p)`
with `Φ_u(ω) ≡ 0 (mod p)` means `Φ_u` and `X` share a root mod `p`, hence `p | Res`. (ii) is because a
nonzero integer `N` has at most `log₂|N|` prime divisors. □

**What this does to the analytic question.** The equidistribution framing asks *how the accident sum
distributes over a thin subgroup* — an open problem with no elementary handle. Theorem 21 says the same
count is **the number of primes dividing a bounded integer**. Those are not the same difficulty. The
second is elementary in form: the first moment is exactly computable, and the only unknown is how the
prime factors of `R(X)` are sized. **This is a reformulation, not a solution** — but it converts an
analytic unknown into an arithmetic one, and the arithmetic one has a measurable shape.

### 5.1 Measured: the accidents die, far below the bound **[M]**

At `u = 12` (`Φ_12 = z⁴ − z² + 1`), exhaustively over all `3^12 = 531 441` ternary vectors:

| quantity | value |
|---|---|
| structural (`R = 0`) | 2 025 |
| trivial bound `a^{u/2} = 12^6` | `2^{21.51}` |
| **max `|R(X)|` actually attained** | 1 024 = `2^{10.00}` |
| **largest prime `p ≡ 1 (mod 12)` admitting any accident** | **577** = `2^{9.17}` |

and a direct sweep over the 175 primes `p ≡ 1 (mod 12)` in `[200, 6000)` confirms it: accidents at the
small primes, and **165 of 175 primes have exactly zero accidents** — every prime above 577.

Two consequences, one useful and one cautionary.

**Useful:** the accident sector *is* empty above a threshold, and the threshold is a resultant bound.
So "how many accidents" is not an equidistribution question at all above the threshold — it is `0`.

**Cautionary:** the *trivial* bound is loose by `2^{11.5}` at `u = 12`, because
`|X(ζ')| ≤ a` cannot hold at all `φ(u)` conjugates simultaneously (Parseval:
`(1/u)Σ_{all ζ}|X(ζ)|² = a`). Two rungs of data **[M]**:

| `u` | trivial `u^{u/2}` | max `|R|` seen | slack | `log₂(max accident prime)/log₂(trivial)` |
|---|---|---|---|---|
| 8 | `2^{12}` | `2^{7.17}` | 4.83 bits | 0.59 |
| 12 | `2^{21.5}` | `2^{10.0}` | 11.51 bits | 0.43 |

The slack grows and the reach declines. **I am not extrapolating this.** Two points is not a trend, and
`u = 16` did not finish inside the time budget. At the prize rung `u = 256`, `a = 126`, the trivial
threshold is `126^{128} = 2^{893.1}`, comfortably above the prize ceiling `|𝔽| < 2^{256}` — so
**Theorem 21(i) does not empty the accident sector at the prize configuration.** Accidents survive
there, and the trivial bound is the wrong instrument for deciding by how much.

### 5.2 The open sub-item this creates, with its shape named

> **Sharpen `max |R(X)|` from `a^{u/2}` to the truth.** The trivial bound applies `|X(ζ')| ≤ a`
> pointwise; the truth is governed by the **Mahler measure** of `X`, and AM-GM over the conjugates is
> not tight. If the true exponent is below `256/128 = 2` bits per conjugate at `u = 256`, the accident
> sector at the prize is empty and open item (A) closes outright.

That is a concrete, elementary, checkable target — and it is a *different* target from thin-subgroup
equidistribution. **It does not close (D).** The corpus finding that (A) ≡ (D) analytically was about
the *equidistribution route to (A)*; Theorem 21 opens a second route to (A) that (D) does not share.
So the honest re-count is: **(A) now has two independent routes, one shared with (D) and one not.**
That is a strict improvement on the map, and it partially undoes the pessimism of the corpus round —
but only for (A).

## 6. Standing

**BIT-GAIN 0.0000.** `δ*` does not move; `Λ_max` does not move; no bound anywhere improves.

**Owned this round:**
- the framing correction in §0 — I had been calling a finite point set a variety and asking for its
  decomposition, which pointed at the wrong tools for several rounds;
- the observation that the trivial resultant bound is loose by `2^{11.5}` at `u = 12`, which means my
  first instinct — "Theorem 21(i) might empty the accident sector at the prize" — is **not** supported:
  at `u = 256` the threshold is `2^{893}`, far above the `2^{256}` ceiling, so it does not.

**Proved [P]:** Theorem 19 and Corollary 19.1 (the parity law, every rung); Theorem 20 and
Corollary 20.1 (the `λ²` layer); the `(a,0)` identity; `T` even on all lifts; the sum-pin domination
table; Theorem 21 (i) and (ii).

**Measured [M], not proved:** that Theorem 19's kill set *equals* the empty set (exactness at `u = 16`,
`a = 2..8`); that Corollary 20.1's flag set equals the lift-only set (`u = 16`); the resultant slack
figures at `u = 8, 12`.

**Not claimed:**
- that `𝒱_{i,k} = {lifts}` for the `i − k = 2` family — **this is the remaining gap in maximality.**
  For `(2,0)`, Newton's identities reduce `W = 0` to `p_3 = p_1³`, i.e. `Σα³ = (Σα)³`, which bounds
  every conjugate of `p_1` by `6^{1/3} = 1.817`. Kronecker's theorem needs `≤ 1`. **The argument falls
  short by that factor and I have not closed it.**
- that the `λ`-adic layers terminate, or that layer 3 says anything;
- that the parity law's exactness at `u = 16` persists at any other rung;
- that the accident sector is empty at the prize configuration — §5.1 shows it is not, under the
  bound available;
- any statement about thin-subgroup equidistribution itself, which remains untouched and open.

**Instrument note.** `u = 16` is the largest rung where the char-0 minor locus is exhaustively
computable (8 008 subsets at `a = 6`); `u = 32` at `a = 14` is `C(32,14) ≈ 4.7·10^8` and out of reach
by enumeration. Every "exact" claim above is at `u = 16` or proved; nothing is extrapolated across
rungs without saying so.
