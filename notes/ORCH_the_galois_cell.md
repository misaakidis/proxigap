# THE GALOIS CELL: the maximality gap is no longer uniformly open. **Theorem 25 closes the `(2,0)`
# cell completely, at every rung, by a Galois argument: `3·W_{2,0} = p_1³ − p_3` and `p_3 = τ_3(p_1)`,
# so the minor vanishes iff `τ_3(x) = x³` for `x = σ_1(A)`; iterating the automorphism `u/4` times
# (`ord_u(3) = u/4`) gives `x = x^{3^{u/4}}`, and in a domain that forces `x = 0` or `x ∈ μ_u`.** For
# `a` even the parity map kills the `μ_u` branch, so `𝒱_{2,0} = {lifts}` exactly. The characterization
# is **sharp and predicts its own exceptions**: at `u = 16` for odd `a = 3, 5, 7` the locus is
# `112, 336, 560` subsets, **all of them the `σ_1 ∈ μ_u` branch and none of them lifts** — machine-
# confirmed as an exact set equality for every `a = 2…8`. Two more cells fall in one line each
# (`(a,a−2)` directly, `(a−1,a−3)` by duality). **And the cells that resist have a structural reason:
# `W_{2,0}` involves only `p_1, p_3`, whose multipliers are units mod `u` — one rung, Galois-pure —
# while `W_{3,1}` drags in `p_2` and `p_4`, which are fold images at rungs `u/2` and `u/4`.**
#
# **BIT-GAIN 0.0000.** No bound moves. But maximality's open item goes from one undifferentiated
# family to `3` proved cells, `a−4` open ones, and a stratification that says which is which and why.

*Round output. **[P]** proved, **[M]** machine-verified this round. §5 lists what is not claimed.*

---

## 1. Theorem 25 — the `(2,0)` cell, closed **[P]**

Throughout `u = 2^κ ≥ 8`, `ζ = ζ_u`, `A ⊆ ℤ/u` with `|A| = a`, `σ_j = σ_j(A)`, and
`p_j = Σ_{i∈A} ζ^{ji}` the power sums.

**Lemma 25.0.** `3·W_{2,0} = p_1³ − p_3`, and `p_3 = τ_3(p_1)` where `τ_3 ∈ Gal(ℚ(ζ_u)/ℚ)` is `ζ ↦ ζ³`.

*Proof.* Newton: `σ_1 = p_1`, `σ_2 = (p_1²−p_2)/2`, `σ_3 = (p_1³−3p_1p_2+2p_3)/6`. Then
`W_{2,0} = σ_2σ_1 − σ_3σ_0 = p_1(p_1²−p_2)/2 − (p_1³−3p_1p_2+2p_3)/6 = (p_1³ − p_3)/3`.
For the second: `3` is odd hence a unit mod `2^κ`, so `τ_3` is a well-defined automorphism and
`τ_3(p_1) = τ_3(Σ_{i∈A}ζ^i) = Σ_{i∈A}ζ^{3i} = p_3`. □
Verified at `u = 8, 16, 32`, both identities, all sampled `A` **[M]**.

**Theorem 25.** Put `x = σ_1(A)`. Then
> `W_{2,0}(A) = 0 ⟺ x = 0 or x ∈ μ_u`.

*Proof.* By Lemma 25.0 the condition is `τ_3(x) = x³`. Apply `τ_3` repeatedly:
`τ_3^n(x) = x^{3^n}` by induction (`τ_3^{n+1}(x) = τ_3(x^{3^n}) = τ_3(x)^{3^n} = x^{3^{n+1}}`).
The order of `3` in `(ℤ/2^κ)^*` is `2^{κ−2} = u/4` for `κ ≥ 3` (verified `u = 8 … 2048` **[M]**), so
`τ_3^{u/4} = id` and `x = x^{3^{u/4}}`. Since `ℤ[ζ_u]` is an integral domain,
`x·(x^{3^{u/4}−1} − 1) = 0` gives `x = 0` or `x^{3^{u/4}−1} = 1` — i.e. `x` is a root of unity in
`ℚ(ζ_{2^κ})`, whose group of roots of unity is exactly `μ_{2^κ} = μ_u`.
Conversely `x = 0` and `x = ζ^m` both satisfy `τ_3(x) = x³` (`τ_3(ζ^m) = ζ^{3m} = (ζ^m)³`). □

**Corollary 25.1 (the cell).** If `a` is **even** then `𝒱_{2,0} = {lifts}`, at every rung.

*Proof.* Under `φ : ℤ[ζ_u] → 𝔽₂`, `ζ ↦ 1`, we have `φ(x) = a mod 2 = 0`, while `φ(ζ^m) = 1`. So the
`μ_u` branch is empty and `x = 0`, which by Lemma 7.1 says exactly that `A` is antipodally closed. □

**This also explains the hypothesis.** Last round I flagged "`a` even" as load-bearing without knowing
why. Theorem 25 says why: for `a` odd the `μ_u` branch is *not* empty, and it is the whole locus.

### 1.1 The theorem predicts its own exceptions **[M]**

Exhaustive at `u = 16`, all `a`, cell `(2,0)`:

| `a` | `|𝒱_{2,0}|` | `|{σ_1 = 0}|` | `|{σ_1 ∈ μ_u}|` | `|lifts|` | `𝒱 = {σ_1=0} ⊔ {σ_1∈μ_u}` |
|---|---|---|---|---|---|
| 2 | 8 | 8 | 0 | 8 | ✓ |
| **3** | **112** | **0** | **112** | **0** | ✓ |
| 4 | 28 | 28 | 0 | 28 | ✓ |
| **5** | **336** | **0** | **336** | **0** | ✓ |
| 6 | 56 | 56 | 0 | 56 | ✓ |
| **7** | **560** | **0** | **560** | **0** | ✓ |
| 8 | 70 | 70 | 0 | 70 | ✓ |

Exact set equality in all seven cases. The odd-`a` rows are the ones that matter: the locus is large,
contains **no lifts at all**, and is **entirely** the `μ_u` branch — precisely as Theorem 25 says. A
statement that only got the even rows right would be a coincidence; this one accounts for both.

## 2. Two more cells, one line each **[P]**

**Theorem 26 (the `(a,a−2)` cell).** `W_{a,a−2} = σ_aσ_{a−1} − σ_{a+1}σ_{a−2} = σ_aσ_{a−1}`, since
`σ_{a+1} = 0`. And `σ_a = ∏_{i∈A}ζ^i` is a root of unity, hence nonzero. So `W_{a,a−2} = 0 ⟺
σ_{a−1} = 0`. Duality gives `σ_{a−1} = σ_a·σ_1(−A)` with `−A = {−i : i ∈ A}`, and `−A` is antipodally
closed iff `A` is. Therefore
> `𝒱_{a,a−2} = {lifts}` for `a` even, and `𝒱_{a,a−2} = ∅` for `a` odd. □

(The `a` odd case follows because an antipodally closed set has even size.) Measured `(6,4) = 56 =`
lifts at `u=16, a=6` **[M]**.

**Corollary 27 (duality within the family).** `A ↦ A^{−1}` sends `σ_j ↦ σ_aσ_{a−j}`, hence carries the
cell `(k+2,k)` to the cell `(m+2,m)` with `m = a−k−3`. So Theorem 25 transfers for free to `k = a−3`,
i.e. the cell `(a−1, a−3)`. Measured at `a = 6`: `(5,3) = 56 =` lifts **[M]**.

**Score on the `i−k=2` family.** The clean cells are `k = 0, 1, …, a−2` (`a−1` of them). Proved:
`k ∈ {0, a−3, a−2}`. At `a = 6` that is `{0,3,4}` of `{0,1,2,3,4}` — leaving the single dual pair
`(3,1) ↔ (4,2)`. At the prize `a = 126` it leaves `121` cells.

## 3. Why the rest resist — a stratification, not a shrug **[P] [M]**

The Galois argument works on `(2,0)` for a specific reason, and the reason is checkable.

> `3·W_{2,0} = p_1³ − p_3` — multipliers `{1, 3}`, **both units mod `u`**.

Both power sums are therefore Galois conjugates of one another *at the same rung `u`*: the identity
never leaves `ℚ(ζ_u)`'s Galois orbit, which is exactly what lets `τ_3` close the loop.

The next cell is not like that. Expanding (verified exactly, `u = 16`, `a = 4,5,6` **[M]**):

> `24·W_{3,1} = p_1⁵ − 2p_1³p_2 + 3p_1p_2² − 4p_1²p_3 − 4p_2p_3 + 6p_1p_4`

— multipliers `{1,2,3,4}`. And `p_2 = Σ_{i∈A}ζ^{2i}` is **not** a Galois conjugate of `p_1`: doubling
is not invertible mod `2^κ`. It is the **fold** — `p_2` is the rung-`u/2` sum of the doubled set, and
`p_4` the rung-`u/4` sum. So `W_{3,1}` lives across **three rungs of the tower**, and no single
automorphism can close it.

> **The clean cells stratify by how many rungs of the fold tower they touch, and the Galois argument
> closes exactly the rung-pure ones.**

That is a radial statement — rung is the radial coordinate, per `ORCH_the_radial_coordinate.md`
Theorem 24 — and it says what a proof of the remaining cells has to do: descend the tower rather than
act on it. It also predicts that `(a,a−2)` should be easy (it is: `σ_{a+1} = 0` collapses it to a
single `σ`), and that the mid-family cells are the hard ones, which is what we see.

## 4. Where this leaves maximality

| | before this round | after |
|---|---|---|
| `i − k` odd | **empty**, proved (Thm 19) | unchanged |
| `i − k = 2`, `k = 0` | open | **proved** (Thm 25) |
| `i − k = 2`, `k = a−3` | open | **proved** (Cor 27) |
| `i − k = 2`, `k = a−2` | open | **proved** (Thm 26) |
| `i − k = 2`, other `k` | open | **open**, with a named obstruction (§3) |
| `(a,0)` | proved | unchanged |
| `i − k ≥ 4` even | dirty (non-lift solutions exist) | unchanged |

The λ-depth route from `ORCH_the_radial_coordinate.md` §5 remains the other live attack on the open
cells, and it is complementary: it is uniform in `k` but conjectural in the depth bound, while
Theorem 25 is unconditional but only reaches rung-pure cells.

## 5. Standing

**BIT-GAIN 0.0000.** `δ*` does not move; `Λ_max` does not move; no ledger row changes. Maximality is
still open, and closing it would not by itself move a bound either — it removes one of the four
residuals in the handoff, nothing more.

**Proved [P]:** Lemma 25.0; Theorem 25 (the exact characterization `𝒱_{2,0} = {σ_1 = 0} ⊔ {σ_1 ∈ μ_u}`,
every rung `u ≥ 8`); Corollary 25.1; Theorem 26; Corollary 27.

**Measured [M]:** both identities of Lemma 25.0 at `u = 8,16,32`; `ord_u(3) = u/4` for `u = 8…2048`;
the exact set equality of §1.1 for `a = 2…8` at `u = 16`; the `(5,3)` and `(6,4)` loci; the `W_{3,1}`
power-sum expansion.

**Not claimed:**
- **the remaining `a−4` cells of the `i−k=2` family** — still open, and at the prize rung that is
  121 of 125 cells. The three closures are the ends of the family, not the bulk;
- that the rung-stratification in §3 *proves* the mid-family cells are hard — it identifies a genuine
  obstruction to *this* argument, not a lower bound on difficulty;
- the λ-depth law `D = (κ−1)(κ−2)` from the previous round, which remains a fit to three points;
- any consequence for `δ*`, `Λ_max`, `ω_m`, the MCA count, or the non-aligned sector.

**Note on method.** The odd-`a` rows in §1.1 are the reason to trust Theorem 25. I had been treating
`a` odd as a nuisance case to be excluded by hypothesis; it is instead the theorem's confirmation,
because it is where the second branch is *all* of the locus. Hypotheses that exclude a regime are
worth less than theorems that describe it.
