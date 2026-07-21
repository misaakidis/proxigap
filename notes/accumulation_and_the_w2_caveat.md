# Accumulation is benign at w=2 — and why that is a corner result, not the challenge

*2026-07-21. A course-correction, in the corpus's adversarial-honesty tradition. The
crystallization / translate-cluster / accumulation experiments of today
(`crystallization_measured.md`, `translate_cluster_hierarchy.md`) were all run at **w=2** —
fixing only `p₁, p₂`. `THE_RESIDUE.md` §7 explicitly flags the `w=2` object as the degenerate
corner that does not bear on the challenge. This note separates what survives (a w-general
*structural* result) from what does not (the w=2 *numerics*). Script:
`experiments/accumulation_scaling.py`.*

---

## 1. The measurement, stated honestly

At `w=2`, challenge-regime primes, `m = 4..8`, `n = 16,32,64`: `Λ_max` tracks the top
single-seed cluster within a **bounded factor 1.00–1.38**, with matching growth exponent
(`Λ_max ~ n^{α}`, `α` = the top-cluster exponent, or below it for `m=6`). So **seed-accumulation
adds no growing factor** — the enhancement over the top single cluster is `O(1)` in `n`.

That is a real measurement. But it is at `w=2`, and here is why that matters.

## 2. Why w=2 is the wrong corner — quantified

The condensate is `Λ₀ = C(n/d₀, m/d₀)` with `d₀ =` least power of two exceeding `w`.

- **w = 2** (all my experiments): `d₀ = 4`, so at the challenge density `m = n/2`,
  `Λ₀ = C(n/4, n/8)` is **exponential** — `log₂ Λ₀ ≈ 61, 252, 1019` at `n = 256, 1024, 4096`.
  The `w=2` object at `m ≈ n/2` is *already in the bad regime*; `Λ_max` there is genuinely
  exponential, and that is correct, not a failure. By monotonicity `Λ_max(m,2) ≥ Λ_max(m,γn)`,
  so `w=2` is only a (very weak, exponential, vacuous) upper bound on the challenge.
- **challenge, w = γn**: `d₀ ≈ γn`, so `n/d₀ ≈ 1/γ = O(1)` and `Λ₀ ≤ 2^{1/γ} = O(1)` at
  constant gap. The condensate is bounded; the whole question is whether the gas/accumulation
  stays polynomial on top of an `O(1)` condensate.

So my accumulation numerics (`m = 4..8`, `w = 2`) are all at **small `m` in the degenerate
corner**, where `Λ₀` is small and polynomial for an unrelated reason (small `m`, not large `w`).
They do **not** test the challenge regime, and brute force cannot: constant `γ` needs `w ≈ γn`,
i.e. `m, w` both `Θ(n)`, where `C(n, m)` is astronomical. This is the same computational wall
that put `N_sp` at `m ≈ n/2` out of reach.

## 3. What actually survives — the w-general structure

The **structural** decomposition is not a w=2 artefact. Power sums are additive:
`p_j(M) = p_j(S) + p_j(M∖S)` for every `j`, so for **any** `w`:

> **[THM, w-general]** The fibre at `z = (p₁(S),…,p_w(S))` receives, from subsets containing a
> seed `S`, exactly the `w`-condensate of size `m−|S|` on `μ_n∖S`. The fibre distribution is a
> convolution of translated condensates; each cluster activity is a coset count
> `C(n/d₀, (m−|S|)/d₀)`; the empty seed (`z=0`) gives the top cluster `Λ₀`.

This holds at `w = γn` exactly as at `w = 2`; only the *value* of `Λ₀` changes (`O(1)` at the
challenge vs exponential in the corner). The w=2 numerics *illustrate* the structure and
confirm the decomposition law concretely, but the structure itself needs no numerics — it is
additivity.

## 4. The right reformulation — and it IS w-general

The transferable content is a **ratio**, not an absolute bound:

> residue `⟺` `Λ_max / Λ₀ ≤ poly(n)`, uniformly in `m` and at `w = γn`.

Because `Λ_max = Λ₀ + gas`, this is `1 + gas/Λ₀ ≤ poly` — the gas is at most polynomially larger
than the condensate. At the challenge `Λ₀ = O(1)`, so this demands `gas ≤ poly`. What the `w=2`
numerics show is that *the ratio is bounded (≈1.0–1.4) in the corner they can reach* — the
accumulation and background sit just above the condensate, not exponentially above it. Whether
that ratio stays bounded at `w = γn` is **not tested and not implied**; it is the residue.

## 5. Net — honest ledger

- **Survives [THM, w-general]:** the translate-cluster hierarchy and the coset-count activities;
  the reformulation `residue ⟺ Λ_max/Λ₀ = poly`.
- **Corner-only [MEASURED, w=2, small m]:** accumulation enhancement bounded by ≈1.4, no growth
  in `n`. Illustrative, not challenge-relevant on its own.
- **Not tested, not implied:** transfer of "accumulation benign" to `w = γn`. Brute force
  cannot reach it.
- **Correction to today's framing:** `crystallization_measured.md` and
  `translate_cluster_hierarchy.md` should be read with "at `w=2`" attached to every numerical
  claim; their *structural* claims (hierarchy, activities are coset counts) are w-general and
  stand. I over-reached in presenting the numerics as challenge-adjacent; they are corner
  measurements that confirm a w-general structure.

The genuine advance of the day is the structure and the `Λ_max/Λ₀` reformulation, both
w-general. The numerics are honest illustration of a degenerate corner, and I am recording that
plainly so the next session does not mistake them for evidence in the challenge regime.
