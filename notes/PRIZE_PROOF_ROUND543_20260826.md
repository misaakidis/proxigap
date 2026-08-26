# PRIZE ROUND 543 — the readout is a **palindrome**; its centre is the defect; the centre drifts by exactly the accumulated carry

**2026-08-26. Rigidity lens, R499's isometry as the standing direction.** Following the method
rule *whenever you see reciprocals, go to the horizon where they disappear, then telescope*. At the
horizon `σ_{−1}` stops being an operator and becomes **reading the stream backwards**, and
everything the last three rounds called "twisted-real" is just the palindrome's centre.
Verification: `experiments/r543_palindrome_and_drift.py` (all blocks pass).

---

## 1. The move sum's reciprocity `[P; verified 10224/10224]`

With `S(j) := Σ_{i\ odd} e_i(B)·e_{j−i}(R)`, `R = T∖B`: apply `σ_{−1}`, use reciprocity on **each**
part (`e_{b−i}(B) = e_b(B)σ_{−1}(e_i(B))`, likewise `R`), substitute `i ↦ b−i` — parity-preserving
iff `b` is **even** — and `e_b(B)e_r(R) = e_m(T)`:

> ### `σ_{−1}(S(j))·e_m(T) = S(m−j)`

Hence `S(j) = 0 ⟺ S(m−j) = 0`. **At the horizon this is not a conjugation statement at all**:
`σ_{−1}` on the domain is inversion, on the locator it is reversal, so the identity says only that
the readout stream `(S(0),…,S(m))` is a **palindrome**.

## 2. The centre is the defect, and it is half price `[P; verified 1584/1584]`

A palindrome's involution `j ↔ m−j` has exactly one fixed point when `m` is even — the centre. There

> ### `S = e_m(T)·σ_{−1}(S)` — **twisted-real automatically, for every `B` and every `R`.**

So `S = 0` is a condition on a **real** element: codimension `φ(n)/2`. Off the centre it is a
general element and costs `φ(n)`; the mirror condition `S(m−j) = 0` is *implied*, hence free.

> ### **The palindrome's centre is a half-price condition; everywhere else costs double.**

## 3. This locates the kernel exactly `[M exhaustive, n = 16, m = 8]`

| case | mechanism | outcome |
|---|---|---|
| `b = 0` | nothing moved | always |
| `b = m` | `R = ∅`, so `S(j) = e_j(T)·[j` odd`]` | invisible ⟺ **`j` even** (the global involution) |
| `0 < b < m`, **`b` odd** | `i ↦ b−i` flips parity — **no self-reciprocity**, no palindrome | full codimension → **empty** |
| `0 < b < m`, `b` even, `j ≠ m/2` | reciprocity pairs `S(j) ↔ S(m−j)`, not to itself | full codimension → **empty** |
| `0 < b < m`, `b` even, **`j = m/2`** | `S` automatically twisted-real | half codimension → **populated** |

Measured: the kernel is nonzero at `b ∈ {0, 8}` for every `j` (trivial + involution at even `j`) and
at `b = 4` **only at `j = 4 = m/2`** (1024). Every other cell is empty. *The table is the fixed
point of the reversal, not an artefact of `n = 16`.*

## 4. The palindrome is fold-stable `[P; verified 312 + 228 + 212 checks, 0 violations]`

`E_T(z) = D_U(z)·G(z²)` with `D_U(z) = A(z²) + zB(z²)`, `|U| = u = 2t`. Then:

- `ε_{u−i} = ε_u·σ_{−1}(ε_i)` **splits by parity** (`u` even), so `A` and `B` are each palindromes:
  `a_{t−k} = ε_uσ_{−1}(a_k)`, `b_{t−1−k} = ε_uσ_{−1}(b_k)`.
- **A product of palindromes is a palindrome** (one index substitution), so `A·G` and `B·G` are.
- `m = 2t + 2m′` is **always even**, so the level-0 palindrome never mixes the two bands.

> ### The reversal symmetry descends the tower intact, at every carry. What fails to descend is not the symmetry — it is the defect's membership in the fixed locus.

## 5. The centre map — and it derives 67a's trichotomy `[P]`

Level-0 centre `j = m/2 = t + m′`; its level-1 index is `⌊j/2⌋`; level-1's own centre is `m′/2`.

> ### On-centre ⟺ **`t ≤ 1`** (the floor absorbs `t = 1`); for `t ≥ 2` the centre drifts by `t/2` per level.

| 67a's regime | reciprocity reading |
|---|---|
| `t = 0` (the crystal) | centre maps to centre exactly |
| `t = 1` ("the band is a **unit** and divides out") | centre maps to centre — **the floor absorbs the odd shift** |
| `t ≥ 2` ("the band **couples**") | centre drifts; the defect leaves the fixed locus |

Item 67a analysed these as three regimes; B142(iii) found the same boundary at `t = 3` from the
self-paired middle coefficient; the width law found it a third way. **One cause: whether the floor
can absorb the carry's shift.** It also matches B136's dichotomy `u = 0` or `u ≥ a`.

## 6. The drift identity `[P; verified 1200 towers, 0 violations]`

With `D_b := 2^b·m_b/2` the level-`b` centre in level-0 units:

> ### `D_0 − D_b = Σ_{c<b} 2^c·t_c` — **the centre's displacement is the accumulated carry, exactly.**

A **pinned** tower has drift `0`: the defect stays dead-centre from horizon to root while `σ` halves
cleanly to the corner `σ = 0`. Carries displace it at rate `2^b t_b` — **doubling per level**, so a
carry near the horizon costs `2^b` times more drift than the same carry near the root. Depth is
cheap; the horizon is expensive — the same asymmetry as "signs cost `h` digits", on the other axis.

**Consequence for R499's seam.** Composition is loss-free while `t ≤ 1`: one straight path, half
price at every level. The first carry with `t ≥ 2` forfeits the discount **permanently**, since the
accumulated drift never returns to zero. That is B138's *"pinned at **every** level ⟺ coset union"*
re-derived from reciprocity — the pinned configurations are exactly the ones that keep the discount
all the way down, and exactly the ones B135 counts as `3^{N/2}`.

## 7. Corrections and fences

- **A guess of mine was wrong**: `drift ≤ σ_0/2` is **false** — off by exactly 1 in all eight test
  towers, because the summary metric counted the terminal corner's `u = 1` as drift. The correct
  relation is the identity of §6, not that inequality.
- **Two harness bugs, both caught by the checks, neither by inspection**: the fold `μ_n → μ_h` is
  `c ↦ c mod h`, **not** `2c mod n` (173 violations until fixed); and running the slack by the
  `a`-even recursion `σ′ = σ/2 − t` past the level where `a` turns odd makes every tower appear to
  overshoot (0 alive of 1600). Compute `σ_b = m_b − a_b` directly with `a_{b+1} = ⌈a_b/2⌉`.
- **§3 is exhaustive at `n = 16, m = 8` only.** §1–§2, §4–§6 are proved and verified; §5's
  trichotomy claim is arithmetic given the centre map.
- **A recall that corrects an earlier statement in this session**: I said the fibre's *lower* bound
  was missing. It is not — R490's band arithmetic has it (`rank_s ≤ 2^s` at coarse stages forces
  collisions by pigeonhole in a band, and retrodicts R470's measured profile as `min(l_s, 2^s)`).
  The caveat is that R490's statement is at rung 1 (unconditioned), where the total is the full
  entropy, so it shapes the fibre profile without bounding the census.

**The prize is not proved.**

## 8. Next

The tax is now explicit: each `t ≥ 2` carry costs `φ(n_b)/2` extra dimensions at every level below
its first appearance. **Whether that tax bounds the free strata is a dimension count, not a census**
— which is the first form of the safety question that item 15's vacuity theorems permit.
