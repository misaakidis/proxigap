# Target E, the ℓ∞ refinement: a bounded max fiber gives the sufficient `≍`-form for the prize domain

*2026-07-20. Continues `targetE_proofs.md`. The strongest positive result of the
direct-`J_3` line: reduce Target E (in the form the prize actually needs) from an
ℓ² energy bound to an ℓ∞ **max-fiber** bound, and show that fiber is **bounded**
exactly in the FFT/prize regime, with the unbounded spikes confined to a
degenerate case the prize excludes. Script:
`experiments/targetE_maxfiber_linfty.py`.*

## The reduction to an ℓ∞ statement

`R_3 = Σ_{u,v} N(u,v)²` and `Σ_{u,v} N(u,v) = s³` (all ordered triples), so

  `R_3 ≤ \big(\max_{u,v} N(u,v)\big)\cdot s³ = 6\,(\max M)\,s³,`

where `N(u,v) = 6\,M(u,v)` and `M(u,v) = ` number of fully-split fibers of the
cubic pencil `g_{u,v}(r)=r³−ur²+vr` on `μ_s` (Thm 2 of `targetE_proofs.md`; over
`ℂ`, `M≤1` by route1a). Therefore

> **`\max_{u,v} M(u,v) = O(1)` `⟹` `R_3 ≤ C\,s³ ≤ C'\,D_3`** — Target E in the
> **sufficient `≍`-form** (the `O(1)`-constant option; the tilted-Halász
> assembler tolerates constants, `targetE_excess.md §4` option 2,
> `higher_energy.md`).

This is a genuinely smaller object: an **ℓ∞** bound on the fiber count, not the
**ℓ²** energy `R_3`. And it is the *sufficient* target — the prize needs
`Λ_max ≤ \mathrm{poly}\cdot\max(1,A)`, so a constant `C'` is fine; the uniform
`(1+o(1))` form is **not** required.

## The max fiber is bounded in the prize regime (measured)

`max fiber = 6\,\max M` over the **prize window** `p∈[0.5s²,4s²]`, `d=(p−1)/s ≥ 8`
(so `d ∼ \sqrt p`, the FFT-smooth regime), for `s=2^v`:

| `s` | 16 | 32 | 64 | 128 | 256 |
|---|---|---|---|---|---|
| `#` primes scanned | 17 | 28 | 55 | 85 | 30 |
| `\max_p` max-fiber | 9 | 12 | 18 | 12 | 12 |
| **`\max_p M`** | **1** | **2** | **3** | **2** | **2** |

> **`\max M ≤ 3` across `s = 16…256`, with no growth.** Hence `R_3 ≤ 18\,s³`
> (`= 3\,D_3`) throughout the prize regime: **Target E (`≍`-form) holds for the
> FFT domain `s=2^v`.**

## The unbounded spikes are the degenerate `d=2` case, which the prize excludes

A naive wide scan (all `p ≥ s+1`) *does* find `\max M ∼ s`: e.g. `s=128`, `p=257`
gives a fiber of size `129 ≈ s` (22 triples sharing one `(u,v)`). **But that prime
has `d=(p−1)/s = 2`:** `μ_s` is the group of **quadratic residues**, `p ≈ 2s` so
`s ≫ \sqrt p` — the degenerate `d=2` (Salié) case the corpus already flags as
special (`monodromy_w2_problem.md` verification table; the `d=2` row is "the
control case: any general argument must break here"). It is **not** an FFT/smooth
domain and not a prize parameter. Filtering `d ≥ 8` removes every such spike and
leaves `\max M ≤ 3`.

> **The bad primes for Target E are exactly the small-`d` degenerate ones; the
> prize regime `d ∼ \sqrt p` avoids them.** This resolves the earlier "`s=2^v`
> worst case in doubt" worry (`targetE_mechanism_audit.md`): that scan mixed in
> small-`d` primes. Restricted to the prize regime, the max fiber is bounded.

## Relation to the earlier `Θ(s³)` excess worry

`targetE_excess.md §4` reported `\max_p \mathrm{excess} = Θ(s³)` (no decay), read
as a threat. Reconciled: with `\max M ≤ 3`, `excess = 36\,Σ_{u,v}M(M−1)` can still
reach `Θ(s³)` — via **many** `(u,v)` with `M=2`, not one large fiber — and that is
`R_3/D_3 ≤ 1 + O(1)`, exactly the `≍`-form (measured `\mathrm{excess}/D_3 ≤ 0.06`,
`targetE_excess.md §4`). **The `Θ(s³)` excess is compatible with, not a
counterexample to, the sufficient form.** The `(1+o(1))` uniform form may genuinely
fail; it is not what the prize needs.

## What is proved, what is measured, what remains

- **Proved:** `R_3 ≤ 6(\max M)s³` (elementary); `\max M ≤ 1` over `ℂ` (route1a);
  so `\max M=O(1) ⟹` Target E (`≍`).
- **Measured:** `\max M ≤ 3` for `s=2^v`, `s=16…256`, prize window; spikes only at
  `d=2`.
- **Open (but a cleaner target than `R_3`):** *prove* `\max M = O(1)` for `s=2^v`,
  `d ∼ \sqrt p`. This is a **value-distribution/Stepanov** statement — a cubic
  `r³−ur²+vr` cannot take `≥ 4` values each three times on `μ_s` when `d` is large
  — the ℓ∞ (bounded-multiplicity) analogue of lit sweep #17's ask, and strictly
  smaller than bounding the energy. The degenerate `d=2` shows the hypothesis
  `d ∼ \sqrt p` (or `d` large) is necessary.

## Status

| item | status |
|---|---|
| `R_3 ≤ 6(\max M)s³`; `\max M=O(1)⟹` Target E (`≍`) | **[THEOREM]** |
| `\max M ≤ 3` for `s=2^v`, prize window, `s≤256` | **[MEASURED]**, no growth |
| unbounded spikes `⟺` degenerate `d=2` (QR subgroup) | **[MEASURED/EXPLAINED]** |
| `Θ(s³)` excess is `≍`-compatible, not a counterexample | **[THEOREM/CLARIFICATION]** |
| **`\max M=O(1)` for `d∼\sqrt p`** (the sufficient prize statement) | **[OPEN]** — value-set/Stepanov, ℓ∞, cleaner than `R_3` |
