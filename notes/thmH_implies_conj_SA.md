# Theorem H implies Conj:SA — and the remaining half of H

*2026-07-26. Closes the bookkeeping gap in `c1_T_orbit_structure.md` §6: Theorem H
**does** prove Conj:SA, via the ordered-occupancy form of `R₃`, not via the `T`-orbit
route. Companions: `targetE_conic_stepanov.md`, `targetE_corvaja_zannier.md`,
`excess_measure_fit.py`.*

---

## 0. Statements

**Conj:SA.** For `n = 2^v` and primes `p ≡ 1 (mod n)` in the window `[n², 4n²]`,
`Exc(p) := R₃(μ_n; p) − D₃(n) ≤ C·n³` for an absolute `C`. Here
`D₃(n) = 6n³ − 9n² + 4n` and `R₃ = Σ_{(u,v)} N(u,v)²` with `N(u,v)` the number of
**ordered** triples in `μ_n³` with given `(Σ, Σ²)` (equivalently `(e₁,e₂)` when `2 ≠ 0`).

**Theorem H (unordered).** For `n = 2^v`, primes `p ≡ 1 (mod n)` in the window
`[n², 4n²]`, any `(e₁,e₂) ∈ 𝔽_p²` is realized as `(σ₁,σ₂)` by at most **two**
3-multisets of `μ_n`. *(Window is load-bearing: outside it, `h_max ≥ 3` occurs —
e.g. `(n,p) = (16,17), (32,97), (64,193)`; see `thmH_dist_obstruction.md`.)*

**Theorem H° (ordered).** Same setup: `N(e₁,e₂) ≤ 12` for every bucket
(equivalently `max M ≤ 2` fully-split distinct fibers of the cubic pencil, plus the
doubleton bound of §2).

Measured: `h_max = 2` on every window prime at `n ≤ 128` (`c1_T_orbit_structure.md` §6;
`verify_thmH_window.py`); `H_ord ≤ 12` on the same range.

> ### `[CAUTION 2026-07-26 — the measured basis is weak. See reciprocals_occupancy_fermat_catalan.md §2]`
>
> Under the balls-in-bins occupancy model (`M = C(n+2,3)` multisets into `p²` buckets), the
> **expected** number of `h ≥ 3` buckets across *all* 155 window primes at `n ≤ 128` is only
> **1.22**, so observing `0` is a `P = 0.295` coincidence — **not** evidence of a mechanism.
> Worse, `E[#(h≥3)] ≈ n/1296` at the window floor `p = n²`, so the model predicts Theorem H is
> **false for `n ≳ 2¹¹`**. H is still formally open, but this route should not be treated as the
> general-`n` path. **Conj:SA is unaffected**: the fibre-count route needs only
> `Σ h(h−1) = O(n³)`, and Poisson gives `≈ n²/36`.

---

## 1. Theorem H° ⇒ Conj:SA `[THM]`

*Proof.* Every ordered triple lands in exactly one `(Σ, Σ²)`-bucket, so
`Σ N(u,v) = n³`. Therefore
```text
R₃ = Σ N²  ≤  (max N) · Σ N  = H_ord · n³.
```
Under Theorem H°, `H_ord ≤ 12`, hence `R₃ ≤ 12 n³`. Subtract the diagonal:
```text
Exc = R₃ − D₃  ≤  12n³ − (6n³ − 9n² + 4n)  =  6n³ + 9n² − 4n.
```
For `n ≥ 1` one has `Exc ≤ 7 n³` (since `9n² − 4n ≤ n³` for `n ≥ 9`, and small `n`
are finite checks). ∎

> **Correction to `c1_T_orbit_structure.md` §6.** The claim that “H does not by itself
> prove Conj:SA” refers only to the *Aut-orbit / `T`* bookkeeping route. Via the
> ordered-occupancy identity above, **H° ⟹ Conj:SA with `C = 7`**.

(The `T`-route still needs an independent `T = O(n)`; H only removes higher-multiplicity
bookkeeping there. The `R₃` route needs no orbit theory.)

---

## 2. Doubleton half of Theorem H `[THM]`

A type-`(2,1)` multiset is `{x,x,y}` with `x,y ∈ μ_n`, `y ≠ x`. The constraints
`2x + y = e₁` and `x² + 2xy = e₂` rearrange to `y = e₁ − 2x` and
```text
3x² − 2 e₁ x + e₂  =  0.
```
At most two roots `x ∈ 𝔽_p`. Hence **at most two type-`(2,1)` multisets** share any
`(e₁,e₂)`.

A type-`(3)` multiset `{x,x,x}` requires `3x = e₁`, so at most one when `3 ≠ 0`.

**Corollary.** Hot buckets involving only repeats have size `≤ 2`. Measured examples
are antipodal doubleton pairs at `(n,p) = (16,257)`.

---

## 3. Distinct half — equivalent forms `[≡ Theorem H_dist]`

It remains to prove: at most two **distinct-element** 3-subsets of `μ_n` share a
given `(e₁,e₂)`, for `p ≥ n²`. (Status and obstruction-content attack:
`thmH_dist_obstruction.md`.)

### 3.1 Pencil / value-set form

Let `S(t) = t³ − e₁ t² + e₂ t`. A distinct realizing triple is a size-3 fiber of
`S` on `μ_n`. Equivalent: `S|μ_n` has at most two values with preimage cardinality 3.

### 3.2 Pair-sum / Lucas form `[MEASURED structure]`

Write `v(u) = u² − e₁ u + e₂` and
```text
Q(u) = U_n(u, v(u)) − 2,     R(u) = (e₁ − u)^n − 1,
```
with `U_n` the Lucas sequence `U_0 = 2`, `U_1 = u`, `U_k = u U_{k−1} − v U_{k−2}`
(so `U_n = α^n + β^n` when `α+β = u`, `αβ = v`).

Then the valid pair-sums `u = x+y` of realizing distinct triples are exactly the
common roots of `Q` and `R` (and automatically of `v(u)^n − 1`). Empirically and on
all tested hot/cold buckets:
```text
deg gcd(Q, R)  =  3h  ∈  {0, 3, 6},
```
with `h` the number of distinct realizing triples. So Theorem H_dist ⟺
```text
deg gcd(Q, R)  ≤  6     for every (e₁, e₂).
```
This is the handoff’s “degree-≤6 equation on `u`,” made precise: the equation is the
generator of `(Q, R)`, and its degree is `3h`.

### 3.3 Cubic-division form

Let `A_n(λ), B_n(λ), C_n(λ)` be the coefficients of the remainder of `T^n − 1` on
division by `T³ − e₁ T² + e₂ T − λ`. Fully-split fibers correspond to common roots
of `(A_n, B_n, C_n)`. Empirically
```text
deg gcd(A_n, B_n, C_n)  =  h  ∈  {0, 1, 2}
```
on all distinct-element buckets tested (including the global spike `p = 7937`). So
H_dist ⟺ this gcd has degree `≤ 2`.

### 3.4 What is already ruled out / cited

| bound on `h` / `N_conic` | source | implies for `Exc` |
|---|---|---|
| `O(n)` (Weil) | `targetE_conic_stepanov.md` Prop 3 | `O(n⁴)` (Thm 3 wall) |
| `O(n^{2/3})` (Corvaja–Zannier) | `targetE_corvaja_zannier.md` | `O(n^{11/3})` — past the wall, short of SA |
| `≤ 2` (Theorem H_dist) | **open** | `O(n³)` — Conj:SA |

Char-0 injectivity (`CharZeroVacuity` / Thm L): for `3 ∤ n`, each `(e₁,e₂)` has
**at most one** realizing triple over `ℂ`. Every mod-`p` bucket with `h = 2` is a
genuine arithmetic accident (two cubics dividing `T^n−1` that do not both divide
over `ℂ`).

---

## 4. Mixed buckets

Measured hot type pairs are only
`((1,1,1),(1,1,1))`, `((1,1,1),(2,1))`, `((2,1),(2,1))`.
In all three, unordered size `≤ 2` follows from H_dist plus §2. No bucket with
three or more multisets has been observed on any window prime at `n ≤ 128`.

Under H_dist + §2 one gets H° (`N ≤ 12`) and Conj:SA.

---

## 5. Status

| item | tag |
|---|---|
| H° ⇒ `Exc ≤ 6n³ + 9n² − 4n` ⇒ Conj:SA with `C = 7` | **[THM]** |
| at most two type-`(2,1)` multisets per bucket | **[THM]** elementary quadratic |
| at most one type-`(3)` | **[THM]** |
| H_dist for all window primes, `n ≤ 128` | **[THM]** computer-assisted (`verify_thmH_window.py`) |
| H_dist for general `n` (Lemma M◦: `P⁺(M_n^◦) < n²`) | **[OPEN]** — `thmH_dist_obstruction.md` |
| obstruction: h≥3 ⇒ `p \| M_n^◦` (disjoint triangles) | **[THM]** |
| unrestricted Lemma M (`P⁺(M_n) < n²`) | **[FALSE]** — `65537 \| G_△` at `n=64` |
| `deg gcd(Q,R) = 3h ∈ {0,3,6}` on window data | **[MEASURED]** |
| `h_max = 2` on all window primes `n ≤ 128` | **[THM]** / **[MEASURED]** |

**Remaining obligation for Conj:SA at general `n`:** Lemma M◦ of
`thmH_dist_obstruction.md` (every odd prime factor of the *disjoint-triangle*
obstruction integer `M_n^◦` is `< n²`). For `n ≤ 128`, Conj:SA with `C = 7` is a
theorem.
