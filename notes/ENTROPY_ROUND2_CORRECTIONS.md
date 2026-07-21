# Entropy, round 2: two corrections to `ENTROPY_AND_CRITICAL_TEMPERATURE.md`

*2026-07-21. Prompted by the question "if it grows while it should reduce, could we have blended
the signs?" — a correct suspicion. There was no arithmetic sign error, but there were **two
mis-identifications**, one of which invalidates the headline claim of the previous note. Both
are now settled by exact computation. Net: the entropy accounting improves, the "phase
transition" language is withdrawn.*

---

## Correction 1 — `γ` is not a gap in the BCS sense; `1/(2γ)` is the SYSTEM SIZE

The previous note mapped the proximity gap `γ` onto the BCS gap `Δ` because **both are called
"gap"** — a name-pun, not a structural mapping. That produced the paradox the question spotted
(BCS: condensate grows as the gap *opens*; ours: `Λ₀` grows as `γ` *closes*).

The correct identification, **verified exactly**:

```
    B  :=  n/d₀  =  1/(2γ)          (number of μ_{d₀}-blocks = effective system size)
    log₂ Λ₀  =  B·H(μ) − ½log₂(πB/2)          (standard extensive entropy of a B-site system)
```

| `γ` | `B = n/d₀` | `1/(2γ)` | `B·H(μ)` | `log₂Λ₀` measured |
|---|---|---|---|---|
| 1/16 | 8 | 8 | 8.0 | 6.1 (= 8 − 1.9 Stirling) |
| 1/64 | 32 | 32 | 32.0 | 29.2 ✓ |
| 1/256 | 128 | 128 | 128.0 | 124.2 ✓ |

Identical for `n = 2^14` and `2^18` — `B` depends only on `γ`, not on `n`, which is why the
earlier "scale-free in `n`" observation held. **There is no inversion and no paradox:** `Λ₀`
is the state count of a `B`-site system at density `μ`, and smaller `γ` simply means *more
sites*. The BCS analogue of `Δ` is not `γ` but the condensation gap `log(Λ_max/A)`, which does
open as the system orders — correct direction.

**A real consequence, not just bookkeeping.** At *constant* `γ`, `B = 1/(2γ) = O(1)`:

```
    γ = 1/8  → B = 4  → Λ₀ ≤ 2⁴ = 16
    γ = 1/16 → B = 8  → Λ₀ ≤ 2⁸ = 256          all O(1) in n
```

> **The condensate has no thermodynamic limit at constant gap** — it is an `O(1)`-site system.
> This is *why* `Λ₀ = O(1)` (banked), now with a reason rather than a computation. It also means
> the condensate **cannot** be the source of difficulty in the challenge regime. The gas, by
> contrast, has `Θ(n)` degrees of freedom (the seed space) and is where any genuine
> thermodynamic limit — and any real transition — must live.

The KKH boundary is then: **`γ_c` is where the effective system size `B` first diverges**
(`B ≈ log n → ∞`), so `B·H(μ)` crosses `log n`. That is a finite-size threshold, sharper and
more honest than "critical temperature".

## Correction 2 — the "freezing transition at `k* ≈ 12`" is WITHDRAWN

The previous note's headline claim was a measured freezing transition. **It was
over-interpretation of a trivial asymptotic.** For *any* distribution,

```
    (1/k)·log₂ Z(k)  =  log₂ Λ_max  +  (log₂ N_max)/k  +  o(1/k) ,
```

where `N_max` = **ground-state degeneracy** = number of fibres attaining the max. Verified to
the digit:

| case | `Λ_max` | `N_max` | `log₂N_max` | fitted slope of `f(k)−log₂Λ_max` vs `1/k` |
|---|---|---|---|---|
| `n=32,m=8` | 28 | **1** | 0.00 | **0.00** ✓ |
| `n=32,m=6` | 11 | **32** | 5.00 | **5.00** ✓ |
| `n=32,m=5` | 7 | **32** | 5.00 | **5.00** ✓ |
| `n=16,m=6` | 5 | **48** | 5.58 | **5.59** ✓ |

So the `m=8` case "froze at `k≈12`" only because `N_max = 1` (a unique maximal fibre at `z=0`);
the pure-gas cases have `N_max = 32 = n` — a full `μ_n` **dilation orbit** of maximal fibres —
and decay as `5/k`, never plateauing. **There is no phase transition in `k`.** The claims
"freezing at `k* ≈ 12`" and "the condensate is what freezes" are both withdrawn.

**What replaces them is better, because it is exact and it scales.** The moment order at which
moments become informative is

```
    k*  ≈  log₂ N_max  ≈  log₂ n              (N_max = dilation orbit, size dividing n)
```

not a universal constant. This *explains* the corpus's measured circularity onset `k ≈ 8–16`
(at those `n`, `log₂n ≈ 5–10`) rather than fitting it, and it **predicts `k*` grows with `n`** —
strengthening the barrier: the minimum moment order any moment-based argument must control is
not a fixed 12 but `Θ(log n)`, diverging with problem size. Second-moment methods (`k = 2`) are
not merely below a threshold; they fall further behind as `n` grows.

## What survives from the previous note, unchanged

- **`k` is inverse temperature, exactly** (`Z(k) = Σ_z e^{−kE(z)}`, `E = −log G`); `Λ_max` is the
  ground state; `Λ_max = 2^{−H_∞}` says the residue is a zero-temperature quantity. ✓
- **The entropy balance for `γ_c`**, now better founded: `poly ⟺ B·H(μ) ≤ C log₂ n` with
  `B = 1/(2γ)`, giving `γ_c = H(μ)/(2C log₂ n)`. ✓ (Verified scale-free in `n`.)
- **Coding-theory entropy governs both ends of the window**: GV `= 1 − H(δ)` with GV threshold
  `=` Johnson threshold **[THM, banked]** at the provable end; the entropy balance at the
  refuted end. The residue is the gap between two entropy-determined boundaries. ✓
- **Third law, now exact and measured**: residual entropy `= log₂ N_max = log₂ n = O(log n)` —
  *not* extensive. The ground-state degeneracy is a dilation orbit, so the system satisfies a
  third-law-type bound on degeneracy, measured rather than assumed. (Note this bounds the
  ground-state *degeneracy*, not the ground-state *energy* `log Λ_max` — which is the residue and
  remains open. Stated explicitly to prevent conflating the two.)

## Assessment

The question caught a genuine defect. The previous note's most striking claim — a measured
freezing transition — was an artifact of `N_max = 1` in the one case I highlighted, and the
"critical temperature" framing rested on a name-pun between two different kinds of gap. Both
withdrawn.

What is left is more solid than what was lost: an exact identification of `1/(2γ)` as the
effective system size (with the consequence that the condensate cannot be the difficulty at
constant gap), an exact ground-state-degeneracy law replacing the fitted crossover, and a
sharper barrier statement — `k* = Θ(log n)`, growing.

This is the eleventh correction of the session and the second to an over-interpreted physics
framing. The pattern is consistent enough to note as a rule: **physics analogies here are
reliable when they are exact correspondences (the Matsubara–Matsuda lattice-gas mapping, `k` as
inverse temperature, the seed/core Fourier decomposition) and unreliable when they rest on
shared vocabulary ("gap", "freezing", "condensate"). Check which kind before building on one.**
