# The collar bound: a collective (non-moment) inequality, one theorem with three phases, and where the collective log n cannot come from

*2026-07-21, synthesis session, second note (after `notes/norm_per_rung_and_orbit_slices.md`).
Everything [DERIV — UNVERIFIED, needs adversarial audit] unless marked. Written against the
frontier as of commit `5585f14`: §8 recursion is now [THM], and the re-audit localised the
residual gap — theorem exponent vs entropy truth = exactly one factor `log n`, **per-pair height
arguments provably capped** (Parseval tight per frequency, window spent once across rungs), so
**the missing factor must be collective**, while joint counting is barred by the moment
impossibilities. This note brainstorms the collective directions systematically: one mechanism
survives (§1–2), four die for recorded reasons (§3), and the wall gets a sharper name (§4).*

---

## 1. The surviving collective mechanism: off-window budget ⟹ syndrome repulsion ⟹ Singleton

Fix a fibre and its member set. For any pair, the odd-class norm chain
(`norm_per_rung_and_orbit_slices.md` §2.1) gives, when the difference is not antipodally
symmetric (`Φ_n ∤ f_D`, so `N ≠ 0`):

```
    v_total := Σ_{c odd} v_𝔭(f_D(ζ^c))  ≤  A₀ := (n/4)·log₂(2k) / log₂p .
```

The window consumes `⌈w/2⌉` of that budget. **The remainder is a hard cap on how often two
same-fibre members may agree at odd off-window frequencies**: an agreement at off-window odd
`j₀` is one more unit of `v_total`. So with `s* := ⌊A₀⌋ − ⌈w/2⌉`:

- `s* < 0`: no non-symmetric pair can even afford the window — the rigidity phase (this *is*
  the norm-per-rung theorem's dichotomy, recovered).
- `s* ≥ 0`: any two non-symmetric members agree in at most `s*` of the `L = n/2 − ⌈w/2⌉` odd
  off-window frequencies. Their off-window syndrome vectors in `𝔽_p^L` have pairwise Hamming
  distance `≥ L − s*` — **a code**, and Singleton gives at most `p^{s*+1}` members pairwise
  non-symmetric.

This is collective and it is not a moment: it counts members, not pairs, and the input is
per-pair divisibility, not an averaged statistic.

**The symmetric branch closes into a recursion.** "Difference is antipodally symmetric" is a
*linear* condition, hence an equivalence relation on the fibre: members fall into classes with
symmetric within-class differences and non-symmetric cross-class differences. Cross-class
representatives obey the Singleton count. Within a class, fix a base member; the map
`M_i ↦ f̄_{i0}` (descended difference) is injective into rung-1 difference vectors — still
`{−1,0,1}`-valued (symmetry preserves this, the §8 [THM] rung step), still window-vanishing at
rung 1 — so the same generic/symmetric split applies at scale `(n/2, w/2, k/2)`, same `p`.
Classes symmetric **all the way down** are block-constant by Claim A, i.e. coset-exchange
moves: class size `≤ Λ₀`-type `= O(1)`. Termination is the condensate.

> **Collar bound [DERIV — UNVERIFIED].** For every `z`, uniformly in `m`, with
> `A_r = (n_r/4)log₂(2k_r)/log₂p`, `s*_r = ⌊A_r⌋ − ⌈w_r/2⌉`:
> ```
>     Λ(z)  ≤  Λ₀ · ∏_{r=0}^{⌊log₂w⌋}  max(1, p^{s*_r + 1})
> ```
> (a rung contributes 1 exactly when `s*_r < 0` — then cross-class pairs are impossible and
> the fibre is a single symmetric class at that rung).

**Three phases in one statement:**

| phase | condition | conclusion |
|---|---|---|
| rigidity | `s*_r < 0` at every rung | `Λ = Λ₀` — reproduces the norm-per-rung theorem exactly |
| collar | `s*_r` small `≥ 0` | `Λ ≤ Λ₀·p^{Σ(s*_r+1)}` — poly(`p`); meets the prize budget `ε*q = ε*p²` within about one integer step of the phase boundary |
| entropy | `s*_r` large | bound degrades to `≈ 2^{(n/2)log₂k − w·log₂p}` — worse than trivial well below the boundary; the collar does **not** attack the endpoint |

Summed over rungs the exponent is `Σ s*_r ≈ (n/2)log₂k/log₂p − w` — i.e. the collar's reach
below the rigidity boundary is an `O(1/γ)`-bit collar, not a new exponent regime. **[MEASURED
= computed]** (`collar` snippet, this session): Goldilocks `n=2^{20}, γ≈0.2, k=n`: total
exponent 0 (`Λ = Λ₀`, matching the §2 phase table); `γ=1/8`: 2.1M bits — vacuous, as the wall
demands; measured small cells: valid and loose (no violation anywhere).

### 1.1 The repulsion connection — turning the flagged anomaly into a prediction

Commit `5585f14` flags: *block-free syndrome repulsion, sub-random by ≥90×, at `n=16, w=3,
p=97`, conditional-null re-check dispatched.* Compute the collar at that exact cell:
`A₀ = 2.78`, harvest `2` ⟹ **`s*₀ = 0` — the cell sits exactly at the collar edge.** There
the mechanism forces the strongest repulsion short of impossibility: a non-symmetric
same-fibre pair must have *simple* `𝔭`-zeros at `j = 1, 3` and **no other odd-frequency
agreement at all** (`v_total ≤ 2`, both units consumed by the window at multiplicity one).

Two consequences for the dispatched re-check:

1. If the ≥90× deficit survives the conditional-null re-check, it has a candidate mechanism
   that is *not* an anomaly: at `s* ≈ 0`, window-collisions are maximally budget-constrained
   — the norm budget suppresses the collision rate below the naive `1/p^w` null, because the
   null ignores the archimedean ceiling.
2. **Distinguishing test** (cheap, on the `p=17` cell where pairs exist, `s* = 2`): sampled
   non-symmetric same-fibre pairs must show `≤ 2` agreements over the six odd off-window
   frequencies `{5,7,9,11,13,15}` — zero pairs with `≥ 3` — and the analogous per-class caps
   at even frequencies (each valuation class `V_s` has its own norm `N_s` and budget
   `A_s = (n_s/4)log₂(nk/|V_s|·2/…)/log₂p`, so repulsion is predicted **class by class**, not
   globally). A conditioning artifact would show no class structure; the budget mechanism
   must.

## 2. Why this matters even though it does not close the gap

- It is the **first collective counting inequality in the corpus that is not a moment** — the
  named barrier ("joint counting barred by moment impossibilities") does not reach it: no
  averaging over `z`, no fibre-size profile, no convex body. Input = per-pair divisibility;
  output = member count via code distance.
- It gives the rigidity theorem the right **boundary behaviour**: instead of a cliff at the
  phase boundary, `Λ ≤ Λ₀·p^{O(1)}` in a collar just below it, meeting the prize budget in
  the first step. If the challenge quantifier over `p` (still unresolved, `heights` §7(f))
  lands near the boundary, the collar is what covers the near side.
- It converts the freshest measured signal (repulsion) from anomaly to prediction with a
  falsifying test (§1.1.2).
- Audit note: the derivation inherits everything from the promoted [THM] plus the
  norm-per-rung sharpening [DERIV—UNVERIFIED]; new steps needing audit are (i) the
  symmetric-equivalence quotient (linearity of the symmetry condition on differences),
  (ii) injectivity of `M_i ↦ f̄_{i0}` per class, (iii) the Singleton application (distinct
  vectors at distance `≥ L − s*`), (iv) the `s* < 0 ⟹ single class` branch replacing the
  `+1`.

## 3. Collective routes tried and dead, with the reason each dies (so nobody re-walks them)

1. **Pairwise Vandermonde / transfinite diameter.** Product of all pairwise `N(f_{ij})` over
   the fibre: harvest `(Λ²/2)·⌈w/2⌉·log p`, archimedean cost via Hadamard/Fekete
   `≈ (Λ²/2)·Σ_{odd j} log R_j` with `R_j = max_i |f_i(ζ^j)|` — per-pair-slot the *same*
   comparison, and the max over the fibre makes `R_j` slightly worse than the per-pair
   Parseval. Transfinite diameter of a disk saves constants, never a `log`. Dead: cost
   scales with harvest.
2. **Multivariate interpolation determinants** (all `w` syndrome lifts as coordinates,
   graded monomial basis, `𝔭`-adic confluence). The determinant's `𝔭`-valuation and its
   archimedean size are *both* `≈ Σ|a|` (sum of monomial degrees), so the balance reduces to
   `log p` vs `log(house) = log m` **per degree unit, independent of `w`** — reproducing the
   one-constraint threshold `p > m^{n/2}`, far worse than the window theorem. Dead: house
   bounds forget the frequency structure that makes the window argument work; the `w`
   constraints buy nothing in this encoding.
3. **Fibre as a constant-weight code + packing.** The rigidity theorem makes near pairs
   block-exchanges, so gas members are pairwise `≥ T = p^{2γ}/2` apart (Hamming) — a
   constant-weight code of minimum distance `T`. But Johnson/Plotkin bite only at
   `T ≳ 2m(1−μ)` = the typical distance, which is the per-pair threshold again; below it
   such codes are exponentially large (GV) — this is GV=Johnson wearing a new hat. Dead,
   with one salvage: the *cluster decomposition* (fibre = block-exchange clusters pairwise
   `T`-separated) is a correct intermediate structure and matches the measured "bounded
   structured connected clusters" (`4a5dffb`).
4. **Energy / second moment.** `Λ_max ≤ √E` with `E = Σ_z G(z)²`; `E` random-sized would
   give the challenge at half the capacity window — but bounding `E` *is* the `m`-uniform
   count for the difference system: circular, and moment-barred. Dead (and already implicit
   in the corpus's moment extremality row).
5. **Linear relations among fibre locators.** Any `m−w+2` members are linearly dependent
   (`σ`'s lie in an affine subspace of dim `m−w`), giving unit-equation-type relations among
   squarefree divisors of `X^n−1`. Mason–Stothers is empty against squarefree objects
   (maximal radicals) — same death as the pair version, now from triples. Dead.

## 4. The wall, sharpened: where a collective log n would have to live

The gap factor is `log n = log k` = the per-frequency Parseval cost `log₂(2k)`. Measured
(`norm_per_rung` §2.3): actual gas pairs run at **82–94% of the AM–GM budget** — the slack
is *not* in the archimedean estimate. So a collective gain cannot come from tightening the
per-pair analysis (confirming the re-audit's cap from the measurement side). What remains:

- **Encoding duality, stated as the obstruction.** The exponent encoding (`f_D`) has tiny
  coefficients (`±1`) but full support `k`; the locator encoding (`σ_M − σ_{M'}`) has tiny
  degree (`≤ m−w−1`) but no small char-0 lift (symmetric-function coefficients are arbitrary
  mod `p`). The height argument pays `log k` per frequency precisely because it lives on the
  exponent side. **A mixed encoding exposing a collision as simultaneously
  coefficient-small and degree-small would delete the `log k` — none is known.** The ninth
  encoding (`block_product_encoding.md`) should be re-read against exactly this criterion
  (it was judged by "does it come with an inequality"; the sharper question is "does it mix
  the two smallnesses").
- **The rungs' harvest is `w` split across `log n` classes; the entropy truth corresponds to
  `w` per class.** A collective argument worth trying must make *different fibre members
  spend their windows at different classes* — the fibre-wide object should harvest
  `Σ_members w` against an archimedean cost shared across members. The Vandermonde fails
  this (cost also sums); an object with *sublinear* cost in the member count is the precise
  ask. Recorded as the target spec for the next attempt.

## 5. A new external-search target: divisors in short intervals

The mechanism note's locator reading, pushed one step: fixing the top `w` coefficients of a
monic degree-`m` polynomial is exactly the **short-interval** condition in `𝔽_p[X]`
(interval of size `p^{m−w}` around a monic base). So

> `Λ_z` = the number of **divisors of `X^n − 1`** of degree `m` in a short interval of
> `𝔽_p[X]`; the challenge: max over intervals is `poly(n)` at interval codimension `γ·n·(…)`.

This is the function-field analogue of Erdős/Tenenbaum's `H(x, y, z)` (divisors of an
integer in an interval), and short-interval statistics in `𝔽_q[X]` are the
Keating–Rudnick / Katz equidistribution industry (variance of factorisation statistics via
monodromy — geometric char-`p` input, **not** the `√p`-per-constraint character-sum bound,
so filter 2 does not obviously kill it; the known regime mismatch is `q → ∞` at fixed
degrees vs our `m ~ n` large). Concrete sweep question, not on any do-not-re-run list:
*max/moments of divisor-counting of a **fixed split polynomial** (`X^n−1`) in short
intervals or arithmetic progressions of `𝔽_q[X]` — anything beyond the mean?* Hits would be
gold either way (a bound = a fifth-source cousin; a proven exponential max = counterexample
pressure). Also the integer-side analogue: `H(x,y,z)`-type results for integers with
divisors restricted to a fixed set of primes (friable/`S`-unit divisors in intervals).

## 6. Net

1. **Collar bound** [DERIV—UNVERIFIED]: `Λ ≤ Λ₀·∏_r max(1, p^{s*_r+1})` — collective,
   non-moment, three phases; recovers the rigidity theorem at `s* < 0`; poly in the collar;
   meets the prize budget one step below the boundary; vacuous at the endpoint (respects the
   wall). Audit points §2(i)–(iv).
2. **Repulsion demoted from anomaly to candidate theorem-effect**: the flagged cell sits at
   `s* = 0` exactly; distinguishing per-class test specified for the `p=17` cell (§1.1).
3. Four collective dead ends recorded with reasons (Vandermonde, interpolation determinants,
   packing, energy; plus locator linear relations).
4. The wall named precisely: per-frequency `log k` is measured-tight; deleting it needs a
   mixed coefficient-small/degree-small encoding, or a fibre-wide object with sublinear
   archimedean cost per member — the target spec for any next collective attempt.
5. New external target: divisor counts of `X^n−1` in short intervals of `𝔽_p[X]`
   (Erdős `H(x,y,z)` / Keating–Rudnick corner — unsearched).
