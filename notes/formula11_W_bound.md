# Remaining Formula 11 gate: bound `#w`

**Date:** 2026-07-26
**Status:** `|Surv| = O(1)` closed (Theorem S₁₆); this note isolates the last term.
**Depends on:** `formula11_Surv_affine.md`

---

## Decomposition (now unconditional in the lift factor)

```text
Exc(n,p) = O(n²) + Σ_{w-collisions} Θ(|Surv|) = O(n²) + O(#w),
```

with implied constant `≤ 16` from Theorem S₁₆ (`formula11_Surv_affine.md`).  Branch `(i)` is
`O(n²)` via `Z₃ ≤ n²`.  Conj:SA on this route ⇔

> **Conjecture W.** `#w(n,p) := #` of unordered pairs of distinct 3-multisets `{U,V} ⊂ μ_{n/2}`
> with `Σ U = Σ V` satisfies `#w = O(n²)` uniformly for window primes `p ∈ [n², 4n²]`.

(Measured: `#w = Θ(n)` per prime at `n ≤ 64`, so even `O(n)` may be true.)

---

## Why this is easier than Conj:SA itself

Let `m = n/2`.  Then `#w` counts sum-collisions in `μ_m` at primes
```text
p ∈ [n², 4n²] = [4 m², 16 m²],
```
i.e. **at least 4× above** the window floor `m²` of the half-order subgroup.  The original
Conj:SA asks for `Exc(m,p) = O(m³)` down to `p ∼ m²`; here we only need the collision count
(not the full excess weight) and only for `p ≥ 4 m²`.

Heuristic: `binom(m+2,3)² / p` candidate pairs collide in a random model →
`#w ≪ m⁶ / (m²) = m⁴` crude, or with one sum constraint `≪ m³` — still above budget.
With both the ambient `μ_m`-structure and `p ≥ 4m²`, measured `#w ∼ c·n = c'·m`.

---

## Attack options for Conjecture W

1. **Incidence on `μ_m × μ_m`:** `#{(U,V): ΣU=ΣV, U≠V}` via Fourier on the circle subgroup;
   the sum-map `Sym³(μ_m) → 𝔽_p` has fibres controlled for large `p/m²`.
2. **Recursion stop:** Formula 11 at level `m` with `p ≥ 4m²` may force branch (ii) at the
   *next* fold to be empty (no further descent), leaving only branch (i) = `O(m²)`.
3. **Energy / Szemerédi–Trotter** on the moment curve `(x, x²)` restricted to `μ_m` — same
   geometry as the Newton fibre count, but with room `p/m² ≥ 4`.

---

## Measurement (sample)

| n | p | `#w` | `#w/n` | `p/(n/2)²` |
|---|---|---|---|---|
| 16 | 337 | 8 | 0.5 | 5.3 |
| 32 | 1217 | 32 | 1.0 | 4.8 |
| 32 | 1249… | 16 | 0.5 | ≥4.9 |
| 64 | 4481… | 32–64 | 0.5–1.0 | ≥4.4 |

**Sharpening (measured):** `#w/n ∈ {1/2, 1}` on every sampled window prime with
`#w > 0`.  So Conjecture W may be as strong as `#w ≤ n`, with the ratio governed by an
orbit index (cf. Theorem O / `#fibres ≡ 0 (mod n/2)`).

### Translation structure `[MEASURED]`

Identifying `μ_{n/2} ≅ ℤ/(n/2)ℤ`, the circle acts by translation on 3-multisets.  Empirically
every nonempty `#w` set is a union of **full translation orbits of size `m = n/2`**:

| n | p | `#w` | `#orbits` | orbit size |
|---|---|---|---|---|
| 16 | 337 | 8 | 1 | 8 |
| 32 | 1217 | 32 | 2 | 16, 16 |
| 32 | 1249 | 16 | 1 | 16 |
| 64 | 4481 | 32 | 1 | 32 |
| 64 | 5441 | 64 | 2 | 32, 32 |

So `#w = (#orbits)·(n/2)` with `#orbits ∈ {1, 2}` in all samples — equivalently
`#w ∈ {n/2, n}`.

**Conjecture W′ (strong).** The number of translation orbits of level-`(n/2)` sum-collisions
is `O(1)` (perhaps `≤ 2`) for window primes.  This implies `#w = O(n)` and Conj:SA with room.

No window prime with `#w > n` in the census so far.
