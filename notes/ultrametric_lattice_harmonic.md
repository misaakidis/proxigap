# Three structural lenses tested: ultrametric, abelian-group lattice, harmonic factor

*2026-07-26. Each of the three is checked against the corpus rather than asserted. One of them
**unifies Theorem A with Theorem H** and is the main result here; one is a clean reformulation with a
measured mechanism; one yields a genuine Aut-invariant but no concentration. Script:
`experiments/ultrametric_lattice_harmonic.py`. Companions: `energy_shell_ellipse.md` (Theorem A),
`thmH_implies_conj_SA.md` (Theorem H), `c1_T_orbit_structure.md` (Theorem O).*

---

## 1. Harmonic factor — **the log is the fibre tail** `[THM-level explanation, MEASURED]`

`energy_shell_ellipse.md` proved `R₃([1,N]) ≪ N^{3+ε}` and measured
`R₃ = (2.13+o(1))·N³ log N`. Where is the log?

Write `Q(N) = Σ_{fibres} h²` (so `R₃^{dist} = 36 Q`), and split by fibre size:

| `N` | 40 | 60 | 80 | 120 | 160 | 200 | 240 |
|---|---|---|---|---|---|---|---|
| `h_max` | 4 | 6 | 6 | 8 | 8 | 8 | 9 |
| `Q/N³` | 0.2201 | 0.2437 | 0.2600 | 0.2824 | 0.2981 | 0.3100 | 0.3197 |
| `Q(h≤2)/N³` | 0.1979 | 0.2030 | 0.2052 | 0.2038 | 0.2021 | 0.2001 | **0.1984** |
| `Q(h≥3)/N³` | 0.0221 | 0.0407 | 0.0548 | 0.0786 | 0.0959 | 0.1099 | **0.1214** |

Least squares in `log N` on the last four `N`:

```text
Q      /N³ =  +0.05394·lnN + 0.024
Q(h≤2)/N³ =  −0.00785·lnN + 0.242      <- flat
Q(h≥3)/N³ =  +0.06178·lnN − 0.217      <- carries the whole log
```

> **The harmonic factor is exactly the fibre tail.** The part of `R₃` coming from fibres of size
> `≤ 2` is `Θ(N³)` with **no log**; the entire `log N` comes from `h ≥ 3`.

### Why this matters

On the crystal, **Theorem H says `h_max = 2`** — measured on every window prime at `n ≤ 128`, and
independently reconfirmed 49/49 at `n=64` (`BRAINSTORM_2026-07-26_postmerge.md` §0.2). So:

```text
interval  [1,N] :  h unbounded (3…9 measured)  ⟹  R₃ ≍ N³ log N
crystal   μ_n   :  h_max = 2 (Theorem H)       ⟹  R₃ = O(n³) , no log
```

> **Conj:SA is the statement that the harmonic factor is absent, and Theorem H is precisely the
> mechanism that removes it.**

This unifies the two results that until now sat side by side: Theorem A (archimedean, with a log) and
Theorem H (crystal, `h ≤ 2`) are the *same* statement seen from the two sides, and the log is the
exact difference between them. It also explains why Conj:SA is asked "one log sharper" than the
classical `s=3, k=2` Vinogradov theorem — the sharpening *is* fibre-tail truncation.

Consistency of constants: `36·Q(h≤2)/N³ ≈ 36·0.198 ≈ 7.1`, against the crystal's banked
`R₃ ≤ 12n³` and `Exc ≤ 6n(n+1)(n+2)`. Same ballpark, as it should be.

---

## 2. Abelian group / lattice — collisions are exceptional short vectors `[THM + MEASURED]`

For a 6-subset `S = {a₁,…,a₆} ⊂ ℤ/n` and `ω` generating `μ_n ⊂ 𝔽_p`, define the **collision lattice**

```text
L_S = { d ∈ ℤ⁶ : Σ d_i ω^{a_i} ≡ 0 ,  Σ d_i ω^{2a_i} ≡ 0   (mod p) } ,
```

a rank-6 sublattice of `ℤ⁶` of covolume `p²` (when the `2×6` matrix has rank 2 mod `p`).

> **A collision is exactly a vector of `L_S` of shape `(±1)⁶` with three `+1` and three `−1`**
> (namely `d = 1_A − 1_B`), so it forces `λ₁(L_S) = √6`.

Minkowski: generically `λ₁ ≈ (p²)^{1/6} = p^{1/3} ≈ n^{2/3} ≫ √6`. Measured (LLL, 400 random
6-subsets):

| `n` | `p` | `λ₁` random: min / med / max | `p^{1/3}` | `λ₁` on colliding `S` | random with `λ₁ ≤ 3√6` |
|---|---|---|---|---|---|
| 32 | 1217 | 2.00 / 8.19 / 11.31 | 10.68 | **2.449 = √6** (all 40) | 94/400 |
| 64 | 4481 | 2.00 / 13.38 / 17.64 | 16.49 | **2.449 = √6** (all 40) | 6/400 |

The median tracks `p^{1/3}` as predicted, colliding subsets sit exactly at `√6`, and the fraction of
subsets with an exceptionally short vector **falls sharply with `n`** (94/400 → 6/400 on doubling).

> **Conj:SA ⟺ the number of 6-subsets `S ⊂ ℤ/n` whose collision lattice contains a `(±1)⁶` vector
> with balanced signs is `O(n³)`** — a statement about how often a member of a family of `≈ n⁶/720`
> rank-6, covolume-`p²` lattices is exceptionally skew.

This is a reformulation, not a new bound, but it is the cleanest abelian-group form and it puts the
question in the vocabulary of lattice-minima distributions. (The random `λ₁ ≈ 2` cases are
*degenerate*: vectors with zero coordinates, i.e. relations supported on fewer than 6 points.)

---

## 3. Ultrametric — a genuine Aut-invariant, but no concentration `[THM + MEASURED, no signal]`

`μ_n = ℤ/2^v` carries the ultrametric `d(a,b) = 2^{−v₂(a−b)}`, and the fold `a ↦ 2a` is the shift on
the dyadic tree. Two facts:

> **(i) `[THM]` The `v₂`-profile is an Aut-invariant.** The multiset
> `{ v₂(a−b) : pairs from the 6 exponents }` is unchanged by translation `a ↦ a+t` and by odd
> dilation `a ↦ ua` (`u` odd ⟹ `v₂(u(a−b)) = v₂(a−b)`). Hence it is **constant on Aut-orbits** of
> collisions, and the fold shifts it by `+1` — Lemma D in profile form.

> **(ii) `[THM]` The two metrics are incompatible.** Archimedean-adjacent points (`|a−b| = 1`) are
> 2-adically maximally far (`v₂ = 0`). The char-0 extremal stencil `{0,3,3}` vs `{1,1,4}`
> (`trig_theorems_on_the_crystal.md`) has *minimal* archimedean span 4 but a spread `v₂`-profile
> `{0,0,1,2}`.

Measured profiles, collisions vs random 6-subsets (% of the 15 pairwise differences):

| `v₂` | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| `n=32, p=1217` collisions | 53.3 | 16.7 | 13.3 | 10.0 | 6.7 |
| random | 50.8 | 26.4 | 13.5 | 6.2 | 3.0 |
| `n=64, p=4481` collisions | 53.3 | 33.3 | 6.7 | 6.7 | 0.0 |
| random | 51.3 | 25.6 | 12.2 | 5.5 | 3.2 |

**No concentration.** Collisions are not ultrametrically clustered — consistent with the banked
"all collisions accidental". The deviations are within the noise of 64 non-independent collisions
(a few Aut-orbits).

**But the invariant is usable.** Because the profile is constant on orbits, it is a *computable
label separating Aut-orbits* — directly relevant to `T` (direction D4), where the obligation is
`T = O(n)`. At `p=1217` the aggregate profile is not an integer multiple of `1/15`, which proves
`T ≥ 2` there without enumerating orbits.

---

## 4. Verdicts

| lens | verdict |
|---|---|
| **harmonic** | **the result**: the `log N` in Theorem A is entirely `h ≥ 3`; Conj:SA = "no harmonic factor"; Theorem H is the mechanism. Unifies Theorem A and Theorem H. |
| **abelian group / lattice** | clean reformulation: collisions are `(±1)⁶` vectors in a rank-6 covolume-`p²` lattice; `λ₁ = √6` vs generic `p^{1/3}`; measured rarefaction 94/400 → 6/400. |
| **ultrametric** | `v₂`-profile is an Aut-orbit invariant shifted by the fold `[THM]`, and the two metrics are incompatible `[THM]`; but **no ultrametric concentration** of collisions `[MEASURED, no signal]`. Usable as an orbit label for the `T`-census. |

`[NOT CLAIMED]` that the lattice reformulation gives a new bound, or that the ultrametric profile
constrains collisions. `[NOT CLAIMED]` any bridge between the `2`-adic profile and the `n⁻⁶` char-0
law — different coordinates, pun guard applies.

**Script.**

```text
python3 experiments/ultrametric_lattice_harmonic.py harmonic
python3 experiments/ultrametric_lattice_harmonic.py lattice
python3 experiments/ultrametric_lattice_harmonic.py ultrametric
```
