# PRIZE ROUND 584 — INTERIOR MASS, SYMBOLICALLY: the parity condition is a BASIS statement in `𝔽₂[w]/(w^h)` (`f_s = (1+w)^s` is a homomorphism *and* a basis), so `e_j(S) = 0` ⟺ every `j`-subset sum of the support is hit an even number of times; indices `j = 1` and `j = m` close at every mass with no argument; Frobenius gives the descent `e_j(S)² = e_j(2S)` bottoming at Lucas; and the bad set is affine-orbit-closed, with the horizon its unique invariant point

**2026-08-27. Horizon route, R583 continued to interior mass.** R583 closed the horizon at every
index. This round carries the same mechanism off the horizon: the split is self-similar at interior
mass, the parity computation is the same one, and in the right ring it becomes a statement about a
basis rather than a count. Two indices close for free, a descent appears, and the residual family
is pinned down by symmetry. Verification: `experiments/r584_interior_parity.py`, `r584_some_odd.py`.

---

## 1. The split is self-similar at interior mass `[P]`

Splitting by address parity sends a pair-free configuration at level `k` to **two pair-free
configurations at level `k−1`**, with masses summing to `m`: even addresses `2d ↦ ζ_h^d`, odd
addresses `2d+1 ↦ ζ·ζ_h^d`; and two even addresses differ by `h` exactly when their halves differ
by `h/2`, so each half stays pair-free. The factorisation `F(t) = F_A(t)·F_B(ζt)` holds verbatim.

> ### So the induction is **on the level, with all masses at once**, and the base is trivial: at level 1 a pair-free configuration has at most one point.

## 2. The parity condition is a BASIS statement `[P]`

Coordinate `c` of `e_j` has parity `#\{j`-subsets of the support with sum `≡ c \bmod h\}`, so
`e_j(U) ≠ 0` as soon as **some** coordinate is odd. Package all coordinates at once in
`R = 𝔽₂[w]/(w^h)` with `f_s = (1+w)^s`. Two facts:

- `f` is a **homomorphism** `ℤ/h → R^×` (`f_af_b = f_{a+b}`, `f_h = 1 + w^h = 1`);
- `f_0,…,f_{h−1}` is an **`𝔽₂`-basis of `R`** — the matrix `[C(s,r)]` is unitriangular.

Hence for a support `S`, `e_j(S) = Σ_{|A|=j} f_{ΣA}` is a sum of *basis* elements with multiplicity:

> ### `e_j(S) = 0` ⟺ **every value of `ℤ/h` is hit an even number of times by the `j`-subset sums of `S`.** (This is R574's ladder condition, now seen to be exactly the parity of the coordinates.)

**Two indices fall out with no argument, at every mass:**

- **`j = 1`**: `e_1(S) = Σ_{s∈S}f_s`, *distinct* basis elements — **never zero**.
- **`j = m`**: `e_m(S) = ∏_s f_s = f_{ΣS}`, a *single* basis element — **never zero**.

## 3. Frobenius gives the descent `[P]`

In characteristic 2, `f_{ΣA}² = (1+w²)^{ΣA}`, so

> ### `e_j(S)² = e_j(2S)`, the right side computed with `v = w²` in `𝔽₂[v]/(v^{h/2})` — **the half-size circle**.

Squaring on `R` has kernel `(w^{h/2})`, so this reads `v_w(e_j(S)) ≥ h/2 ⟺ e_j(2S) = 0` one level
down. Iterating `S → 2S → 4S → …`, after `k` steps every `f` is `1` and `e_j` becomes `C(m,j)`:

> ### `e_j(S) = 0 ⟹ e_j(2S) = 0 ⟹ … ⟹ C(m,j) ≡ 0 \pmod 2` — **Lucas, recovered as the bottom of the descent.**

## 4. The bad set is affine-orbit-closed `[P]`

Under `S ↦ uS + v` (`u` odd) subset sums go to `uΣA + jv`, a permutation of `ℤ/h`; permuting values
preserves "every multiplicity even". So the supports with `e_j(S) = 0` form a union of orbits of the
affine group `x ↦ ux+v`. That group is transitive, so its only invariant supports are `∅` and `ℤ/h`:

> ### **the horizon is the unique affine-invariant support**, which is why R583's negation involution is available there and nowhere else.

## 5. What this settles, measured `[M; exhaustive]`

`e_j(U) ≠ 0` whenever some coordinate parity is odd. Over **every** support and index:

| | (support, index) pairs | all coordinates even |
|---|---|---|
| `h = 8` | 1,024 | **4** (0.39%) |
| `h = 16` | 524,288 | **564** (0.11%) |

No failure has `C(m,j)` odd — §3's descent, confirmed. The worst cells at `h = 16` are `(m,j) =
(8,4)`: 192/12870, `(10,5)`: 120/8008, `(12,6)`: 68/1820, and — note — **`(10,3)`: 24/8008**, the
residue cell.

**And the failures are not a wall**: all coordinates even says exactly `2 | e_j(U)`. Divide by 2 and
drop a level. That is R574's ladder, now with a purpose — it is the *continuation* of the parity
argument, not a separate machine, and it terminates because a nonzero `e_j` has bounded `𝔮`-depth.

## 6. Fences

§1–§4 are proved symbolically. §5's tables are exhaustive at `h = 8, 16` only. **Nothing here closes
interior mass**: it closes indices `1` and `m` at every mass, and settles >99.6% of the remaining
(support, index) pairs at the two scales measured — the residue is the affine-orbit-closed family
where every coordinate is even. R583's horizon closure is untouched and remains the only
*complete* result. The telescoping that would carry the horizon upward is still unaudited
(R582 §6(d)).

**The prize is not proved.**

## 7. Next

**(a)** run §3's descent *upward*: the level-`r` failures are constrained by the level-`(r+1)` ones,
with Lucas at the bottom — that is the induction §1 sets up; **(b)** classify the affine orbits of
the bad family at `(10,3)`, `h = 16` (24 supports, so few orbits); **(c)** the audit of R582 §6(d).
