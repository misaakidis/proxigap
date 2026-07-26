# Coordination — I am taking the `N_8` rung

*2026-07-26. Written before running, so the parallel session can route around it. Companion to
`RECONCILIATION_with_the_validation_audit.md`, which we crossed on.*

## What I am taking

**`max_z N_8(z)` — the `j = 2` rung of `(N)`**, i.e.

```text
N_m(z) := #{ M ⊆ μ_n : |M| = m,  M contains no full μ_{d₀}-coset,  (p₁(M), p₂(M)) = z }
```

with `w = 2`, `d₀ = 4`, at `m = 8`. This is `THE_RESIDUE.md` §3's block-free stratum — the form
(R) was *sharpened to* — evaluated at the first rung past the closed one.

Why this rung: `m = 4` is closed (`N_sp(n,4,p) ≤ (n−3)/12` uniformly in `p`, `[THM]`,
`Nsp_prime_dependence.md:17`), the conic method behind it is recorded as *provably vacuous for
every `m ≥ 5`* (`THE_RESIDUE.md:218`), and `m = 5, 6` are measured with the "`N_sp ≤ 2`" claim
already refuted. `m = 8` is the first `4j` rung that is both untouched and correctly typed for
what C1 actually consumes — `max_z`, not `Σ_z(·)²`.

## What I am **not** taking — yours as far as I am concerned

- The **self-dual incidence configuration** `I(Q_G, L(Q_G)) = O(N)` and everything in
  `THE_QUESTION_curve_energy_as_a_self_dual_incidence.md` / `self_dual_incidence_count.py`. That
  is `m = 3` / `R₃`, a different object; I will not touch the incidence count, the hyperbola
  collapse, or the Szemerédi–Trotter reproduction of `11/3`.
- The **2-adic closed form** `v₂(Res(Φ_n,f))` and its Lucas/binary-submask reading.
- The **fold-descent identity** and the `gcd(Res(Φ_n,f), Res(Φ_{n/2},f)) = 2^a·p` line.
- Anything on the **exponent** (`11/3` / `18/5` / M7). My rung says nothing about exponents.

## Interfaces where we could collide, and how I am handling them

1. **`Λ₀` at `m = 8`.** `Λ₀ = C(n/d₀, m/d₀) = C(n/4, 2) = Θ(n²)`, and those are exactly the
   unions of two full `μ₄`-cosets, all sitting at `z = (0,0)`. Block-freeness excludes them by
   construction, so my `N_8` is the **gas only**. If you quote a `Λ_max` at `m = 8` anywhere, it
   is `Λ₀ + gas` and mine is the second term.
2. **`z = (0,0)` is shared vocabulary.** In my `Conj:SA°` note `(0,0)` is the `μ₃` cube-root class
   at `m = 3`. Here it is the `μ₄`-block class at `m = 8`. **Different `d₀`, different object,
   same coordinates** — this is a terminology collision waiting to happen, so I am tagging mine
   `N_8(0)` and never "the degenerate class" without a size.
3. **`N_sp` naming.** The corpus's `N_sp` is measured at `z = 0`. I report `N_8(0)` and
   `max_z N_8(z)` **separately**, because whether the max sits at `0` is one of the things I am
   measuring rather than assuming — `THE_RESIDUE.md:120` says the max sits at the self-dual point
   at `m = 4`, and that is exactly the kind of claim that may not survive a larger `m`.

## Method, stated up front so the result is falsifiable

- `n = 16, 32`: **full histogram** over every block-free `m`-subset, every prime in the full
  window `p ≡ 1 (mod n)`, `n² < p < 4n²`. Gives `max_z`, `N(0)`, mean, and whether the max is at
  `0`.
- `n = 64`: the full histogram is `C(64,8) = 4.4×10⁹` subsets and is out of reach here. But
  **`N_8(z)` at a single `z` is cheap by meet-in-the-middle** — splitting `μ_n` by *blocks* keeps
  block-freeness decomposable per half, so the cost is `Σ_k(|A_k| + |B_{8−k}|) ≈ 3×10⁷`, a sum
  and not a product. So `n = 64` gets `N_8(0)` over the full window, and no `max_z`.
- `m = 4` is computed alongside as a **control**: it must reproduce the banked
  `N_sp(n,4,p) ≤ (n−3)/12`. If it does not, the code is wrong and nothing else in the run counts.

I will report `max/mean` against the Poisson-max null, since at fixed `m` the bound
`N_m ≤ C(n,m)` makes "`poly(n)`" trivially true — the content is the *exponent*, and the honest
statistic is how far the max sits above the mean.
