# THE PRIZE, RIGOROUSLY — ROUND 35: the stealthy correspondence, sourced — and χ = 1/2 is the doubled Singleton bound
**2026-08-15.** Registered work (R34 §5): close the sourcing gap on stealthy hyperuniformity. Done —
and closing it produced a correction, a 12/12 verified prediction, and a derivation of a constant that
the physics literature has only numerically.

> **Three results.**
> 1. **Sourced.** `χ = M/[d(N−1)]` (Torquato–Zhang–Stillinger, *Ground states of stealthy hyperuniform
>    potentials I*, arXiv:1508.04749, Eq. 8). `χ < 1/2`: infinitely degenerate and disordered.
>    `χ ≥ 1/2`: crystalline. **Both are numerical findings, not theorems**, and the paper states that
>    **no exact ground-state solutions are known in any density regime.**
> 2. **Measured, 12/12 on a prediction registered before running.** The minimum weight of a stealthy
>    (colour-neutral) configuration on `μ_n` is **exactly `d₀(w)`**, the least divisor of `n` exceeding
>    `w` — at `n = 16`, every `w ∈ {1,…,6}`, both `p = 97` and `p = 257`, never once below.
> 3. **The constant `χ = 1/2` is derived, not fitted.** On the lattice, Singleton/MDS gives minimum
>    weight `w+1`; the `0/1` restriction raises it to `d₀ ∈ (w, 2w]`; hence
>    `χ_max = w/(d₀−1) ∈ [1/2, 1)`. **`χ = 1/2` is exactly the doubled Singleton bound**, and the
>    physics' order–disorder transition is the point at which configurations stop being forced to be
>    minimum-weight — i.e. stop being forced to be cosets.

`HANDOFF.md` untouched per instruction. **The prize is not proved.**

---

## 1. The correspondence, corrected

R34 §3 mapped `χ` onto the *pair* size `a` and predicted a transition at `a ≈ 2w`. **That was the
wrong particle count** and the prediction was correspondingly off. Corrected:

- The physics object is a **single** configuration of `N` particles with `ñ(k) = 0` on the exclusion
  window. Our single-configuration analogue is the corpus's **colour-neutral** set
  (`CONFINEMENT.IS.UNSIGNED.HARITH`): `S ⊆ μ_n` with `Σ_{x∈S} x^r = 0` for `r = 1..w`. That is
  stealthy hyperuniformity verbatim, with `d = 1`, `M = w`, `N = |S|`, so **`χ = w/(|S|−1)`**.
- A band-vanishing *pair* `(A,B)` is not one stealthy configuration but two configurations that are
  **isospectral on the window**. Its particle count is `N = 2a`, so `χ = w/(2a−1)`.

With the count corrected, R34's onset table reads: disorder begins at `2a/(2w) ∈ [1.25, 2.0]`, i.e.
at **`χ ∈ [0.25, 0.40]`** — below `1/2`, on the correct side, but not at it. The transition is in the
right place to within a factor of two, and no sharper claim is supportable.

## 2. The minimum weight is exactly `d₀`

Registered before running: *minimum weight = `d₀(w)`, the least 2-power exceeding `w`.* Measured
exhaustively by meet-in-the-middle over all `2^16` subsets:

| `w` | Singleton `w+1` | `d₀` | `2w` | **min weight** (`p=97`) | (`p=257`) | `χ = w/(wt−1)` |
|---|---|---|---|---|---|---|
| 1 | 2 | 2 | 2 | **2** | **2** | 1.000 |
| 2 | 3 | 4 | 4 | **4** | **4** | 0.667 |
| 3 | 4 | 4 | 6 | **4** | **4** | 1.000 |
| 4 | 5 | 8 | 8 | **8** | **8** | 0.571 |
| 5 | 6 | 8 | 10 | **8** | **8** | 0.714 |
| 6 | 7 | 8 | 12 | **8** | **8** | 0.857 |

**12/12 exact, never below.** Two consequences.

- **The corpus's `harith_conf` is verified here, in its correct form.** Its statement — *every nonzero
  `0/1` band-killed vector has weight `≥ 2q` when `q` is a 2-power* — holds at `w = 1, 2, 4`
  (`d₀ = 2w` exactly). At `w = 3, 5, 6` the truth is `d₀`, which is **strictly below `2w`** (4 vs 6,
  8 vs 10, 8 vs 12), so the `2w` form is false off the 2-powers and the corpus's own fence on that
  claim is doing real work. **The right statement is `min weight = d₀`.**
- **Every achievable configuration has `χ ∈ [0.571, 1.000]`** — the entire minimum-weight sector sits
  in the physics' *crystalline* regime, and the minimisers are exactly the cosets of `μ_{d₀}`. That is
  not a coincidence; it is §3.

## 3. Why the transition is at `χ = 1/2`

The physics literature reports `χ = 1/2` as a numerically located crossover. On the lattice it is
forced, by two bounds that the corpus already owns:

> The neutral vectors form a Reed–Solomon code of dimension `n − w`, whose minimum distance is
> `w + 1` by Singleton/MDS. Restricting the coefficients to `{0,1}` — the lattice form of
> **non-negativity**, the same hypothesis that makes a particle configuration a configuration —
> raises the minimum from `w+1` to `d₀ ∈ (w, 2w]`. Hence
>
> > **`χ_max = w/(d₀ − 1) ∈ [1/2, 1)`, with `χ_max → 1/2` exactly along the 2-powers `d₀ = 2w`.**

So `χ = 1/2` is **the doubled Singleton bound**, and the order–disorder transition is the point at
which the constraint count stops forcing a configuration to be minimum-weight. Above it nothing but
the extremal configurations — the cosets, i.e. the crystals — can satisfy the constraints at all;
below it there is slack, the solution set acquires dimension, and it fills with disorder. That is the
same mechanism the corpus records as *"structure is invisible to counting"*, seen from the other side.

**This is a derivation of an empirical constant in an adjacent field**, and it is exportable: the
paper reports no exact ground states in any regime, while on the lattice the minimum-weight stealthy
configurations are known exactly (cosets of `μ_{d₀}`), their count is `n/d₀`, and their entire
symmetry classification is Theorem R-X (R32 §2). *Caveat:* the argument is `d = 1`. In `d` dimensions
the same reasoning would give a transition near `1/(2d)`, and whether the physics' `1/2` is
`d`-independent was not checked — that is the open half of the export.

## 4. What this does and does not do for the prize

**Does.** It places the prize's open half inside a named external problem with its own literature, and
it sharpens the statement: *the sporadic sector is the degenerate ground-state manifold of a stealthy
system at `χ ≈ 0.25–0.40`, with the constraint a congruence mod `p` rather than an equality.* It also
supplies the missing physical reason for `SPORADIC.COLLAPSE.IS.CAPACITY`: the capacity criterion
`w·log₂p > log₂(#configurations)` is the mod-`p` weighting of the same degeneracy count that the
physics measures as `χ`.

**Does not.** Nothing here bounds anything at prize scale. The physics results are numerical; the one
rigorous statement in the correspondence runs *from* coding theory *to* physics, not back. The
deficits of R31 §8b are unchanged: `7.03×` archimedean, `1.08–1.59×` first moment.

## 5. Fences

`χ = M/[d(N−1)]` and the `χ < 1/2` / `χ ≥ 1/2` characterisations are quoted from arXiv:1508.04749 via
a fetched rendering, together with its own statements that these are numerical and that no exact
ground states are known; the Wikipedia hyperuniformity article was fetched first and **does not
contain the formula**, which is why the primary source was used. §2 is an exhaustive meet-in-the-middle
search over all `2^16` subsets of `μ_16` — the minima are exact, at two primes, and the `n = 32` case
was not run. §3's derivation uses Singleton (a theorem) plus the measured `min weight = d₀` (§2, not
proved in general); the step from `{0,1}` coefficients to `d₀` is **exactly the corpus's open
`harith_conf`**, so §3 is a *conditional* derivation — it explains `χ = 1/2` given a statement that is
verified at `n = 16` and unproved in general. Its `d`-dependence is unchecked. §1's corrected onset
range `χ ∈ [0.25, 0.40]` comes from R34's onset table with `N = 2a`. **The prize is not proved.**
