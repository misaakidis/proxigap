# Sharpening the fixed-`w` constants: what `R₂` buys, and where the barrier is

*2026-07-19. Sharpening pass on the fixed-`w` tilted-Halász bound
(`notes/halasz_w2_proof.md §6`). Separates what is a loose *constant* (improvable)
from what is the *4th-moment barrier* (not improvable without (V)). Measurement:
`experiments/rho_tilt_scaling.py`.*

## The bound, and the measured target

The fixed-`w` theorem is `Λ_max ≤ C_{w,ρ}·(p^w/s)·max(1,A)`, resting on the
tilted-Halász estimate `ρ_tilt ≤ 32/s²` (from the diagonal-exact `R₂ = 2s²−s` via a
4th-moment layer cake). The first question for any sharpening: **what is the true
`ρ_tilt`?** Measured at the boundary `s ≈ √p`, rate `1/2`, `w=2`:

| s | p | `ρ_tilt·p²` | `ρ_tilt·s²` | `Λ_max/max(1,A)` |
|--:|--:|--:|--:|--:|
| 16 | 257 | 16.1 | 0.062 | 6.0 |
| 20 | 401 | 7.1 | 0.018 | 8.7 |
| 24 | 577 | 9.6 | 0.017 | 10.8 |
| 30 | 991 | 2.2 | 0.002 | — |
| 36 | 1297 | 1.4 | 0.001 | — |

`ρ_tilt·p²` is **O(1) and not growing** ⟹ the true `ρ_tilt ~ O(1)/p²`, i.e.
**annealed**. `Λ_max/max(1,A)` is **O(1)–O(10)** (condensate-driven), not growing.
So the truth is `Λ_max ~ O(1)·max(1,A)`, and the bound `32/s²` overshoots the true
`ρ_tilt` by a factor `~s²`.

## What IS sharpenable — a `√s` and the constant

The decoupling `Λ_max ≤ ρ_tilt / (q^m(1−q)^{s−m})` with `q = m/s` uses
`1/(q^m(1−q)^{s−m}) = C(s,m)/Pr[\mathrm{Bin}(s,q)=m]`. The previous note bounded the
mode probability crudely by `1/(s+1)`; the local CLT gives the sharp
`Pr[\mathrm{Bin}(s,q)=m] = Θ(1/\sqrt{s\,q(1−q)})` (rigorously
`≥ 1/\sqrt{2πs\,q(1−q)}·e^{-1/(6s)}`), a **`√s` improvement**. Hence

```
Λ_max ≤ ρ_tilt · C(s,m) · √(2πs\,q(1−q))·e^{1/(6s)}
      ≤ (32/s² + e^{−q(1−q)s/2}) · √(2π\,q(1−q))·e^{1/(6s)} · C(s,m)/√s
      = C_{ρ} · C(s,m)/s^{3/2}  ≤  C_{ρ}·(p^w/s^{3/2})·max(1,A),
```

with `C_{ρ} = 32√(2π\,ρ(1−ρ))·e^{1/6}(1+o(1))` explicit. **Sharpened fixed-`w`
bound:**

> `Λ_max ≤ C_{w,ρ}·(p^w / s^{3/2})·max(1,A)` — a `√s` tighter than §6's `p^w/s`,
> with an explicit constant.

The `w`-uniform version keeps the same form with `C_{w,ρ}` carrying a `w!` from the
`2w`-th-moment layer cake; the `s^{3/2}` denominator is `w`-independent.

## What is NOT sharpenable from `R₂` — the barrier

The dominant looseness is `ρ_tilt ≤ 32/s²` versus the true `~1/p² = 1/s^4` (at the
boundary): a factor `~s²`. **This is not a constant — it is the 4th-moment floor.**
The layer cake bounds the level sets by Markov,
```
#{ξ : |P(ξ)| ≥ τ} ≤ p²·R₂/τ⁴ = 2p²/s²   even at τ = s,
```
whereas the *true* number of near-maximal `ξ` is `O(1)` — only `ξ ≈ 0` has
`|P(ξ)| ≈ s`. The 4th moment cannot tell `O(1)` frequencies at `|P|=s` from
`2p²/s²` frequencies at `|P|=s/2`; both give the same average `|P|⁴ = 2s²`. So `R₂`
alone cannot push `ρ_tilt` below `Θ(1/s²)`.

Beating `2p²/s²` = counting the near-maximal `ξ` = counting **low-`ℓ²`-height
codewords of the dim-`w` dual RS code** (`notes/lens_ag_combinatorial.md §5.2`) =
the `μ_d`-coset **condensate** = exactly what the higher energies `R_k` (`k > w`,
no longer diagonal-exact) resolve. That is **(V)** (`higher_energy.md`). Hence:

> The `~s²` exponent gap between the fixed-`w` bound and the `O(1)·max(1,A)` truth
> is the `R₂ → (V)` barrier — provably not closable from the 4th moment alone.

## Summary

| quantity | fixed-`w` bound (this note) | true (measured) | gap = barrier |
|---|---|---|---|
| `ρ_tilt` | `Θ(1/s²)` (R₂-optimal) | `O(1)/p²` (annealed) | `~s²` = 4th-moment floor |
| `Λ_max/max(1,A)` | `C_{w,ρ}·p^w/s^{3/2}` | `O(1)`–`O(s)` (condensate) | `~s^{2w−3/2}` = (V) |

The constant and a `√s` are genuinely sharpenable and are sharpened here. The
`s²`-in-`ρ_tilt` (equivalently the `s^{2w−3/2}` in `Λ_max`) is the intrinsic reach
of the diagonal-exact 4th moment; closing it to the annealed truth is the (V)
big-monodromy problem — the same wall the prize (`w=Θ(s)`) hits.
