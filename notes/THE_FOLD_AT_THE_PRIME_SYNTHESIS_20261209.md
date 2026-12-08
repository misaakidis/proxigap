# The fold at the prime: synthesis, intuition, and the conjectured mechanism (2026-12-09)

Session synthesis of round note §§385–392. Tags follow `AGENTS.md`. Everything marked `[C]` or `[D]` is a guess or a
reading, not a result. **The prize is not proved.**

The guiding prompt was: *map the cyclotomic of the prime onto infinity, with the proximity gap being the shift or
pinhole.*

## 1. One picture

Send a pole `β` to infinity (`σ_β(x) = 1/(x − β)`). The pole value `V_U(β) = ∏_{y∈U}(β − y)` becomes the group-law
product of the shifted labels `σ_β(μ_n)`. At `β = 0` the shift is zero and every subset with the same product has the
same value: the pinhole is shut (the group law, the horizon). Moving `β` off the centre opens it.

Over `F_r` with `r ≡ 1 (mod 4)` the plane is Lorentzian (`u = x + iy`, `v = x − iy`, circle `uv = 1`): the group-law pair
`{0, ∞}` is the light cone, the mirror swaps the light rays (`𝔭 ↔ 𝔭̄`), the fold doubles rapidity, and a 3-swap pole is
the Laguerre slope `β = v(Δ)/u(Δ)` of the orthocentre difference (§§385–386). The smooth side `r − 1 = 2³²·(primes < 2^{28})`
carries the polygon and the fold tower; the circle side `r + 1` contains a prime of 163.94 bits and has no small
subgroups.

## 2. What is proved or computed

| result | tag | where |
|---|---|---|
| 3-swap pole `β = Δ*/Δ`; swaps share a pole iff `Δ′/Δ ∈ K⁺`; ≤ 5 swaps per pole off special poles | `[P]+[T]` | §385 |
| 3-swaps: `r` adds no coincidence for `n ≤ 128` (product formula + Jensen deficit) | `[P]+[T]` | §386 |
| 3-swaps: no accident at `n = 256` (all 56,228,361 poles exactly mod `r`) | `[T]` | §387 |
| swap gas: per-pole counts = characteristic-0 clusters + accidents; Poisson for `s ≥ 5` at the horizon | `[P]+[T]` | §388 |
| Landau-type orbit bound: ≤ `⌊B/log₂ r⌋` accidents per Galois orbit | `[P]` | §388 |
| bad poles are shadows of small algebraic points; `D·h` is fold-invariant; 4-swaps sealed for `n ≤ 32` | `[P]+[T]` | §389 |
| fibre² ≤ energy; budget `126.86` is one bit above `½ log₂ C(256,128) = 125.84`; safe once `W(β) ≤ 3.12` | `[P]+[T]` | §390 |
| `1 + W(β) = E_{χ,ψ,θ} ∏_y (1 + cos φ_y)` exactly: `W` is phase dependence; fold recursion `[X]` | `[P]+[T]+[X]` | §391 |
| bad pole needs `≈ 1.26 s` independent relations at one scale (weighted Odlyzko) | `[P]` | §391 |
| relations = the curve `β ↦ (β − y)` meeting subgroups of `𝔾_m^n`; structured set finite (BMZ); accidents vertical | `[P]+[T]` | §392 |

## 3. Intuition

- **Structure is consonance.** Labels whose shifted values sit in a small subgroup (a small equal temperament) resonate:
  the group law, the folds (2-power subgroups, one bit per octave), and characteristic-0 clusters. Everything else is
  dissonant and costs the full `log₂ r` per condition. A Maxwell demon with budget `126.86` bits can buy cheap structured
  flips but not one generic flip.
- **The prime is a lattice of index `r`.** Short vectors miss it (Liouville). Coincidences that are small in every
  embedding cannot be divisible by `r`; this is why the prime behaves exactly as characteristic 0 for short swaps at
  low levels, and why the leak appears only through the last folds.
- **Two phase transitions.** In level, at `φ(n)·m_∞(s) = log₂ r` (the seal), and in swap length, at `#swaps(s) = r`
  (`s* = 32`, the random-energy-model freezing point, which coincides with the fibre code's distance and the hand-off to
  the query check). Between them is the window `4 ≤ s ≤ 31`: unsealed but subcritical.
- **The energy identity makes all lengths one problem.** Long swaps are weighted by `2^{−2s}` and cost nothing; only
  medium swaps at a single pole can matter, and they must be exponentially many (`≈ 2^{2s}`) to hurt.

## 4. The conjectured mechanism `[C]`

> **At a fixed prime, the shifted-label curve meets subgroups of the torus only where characteristic 0 forces it,
> because every additional meeting is a codimension-≥2 event whose cost is paid in the norm of an ideal, and the ideals
> that could pay it are supported on small primes.**

In one chain:

1. **Reduction (proved).** Prize fibres ≤ `√(C(n,N)(1 + W(β)))` (§390), so it suffices that `W(β) ≤ 3.12` at every pole
   off the structured set.
2. **Rank (proved).** `W(β) > 3.12` forces `≈ 1.26 s` independent short relations at `β` (§391): a point of `C_n` on a
   subgroup of codimension `k ≥ 2`, an unlikely intersection.
3. **Characteristic 0 (theorem, cited).** By Bombieri–Masser–Zannier these points form a finite set `S_n` of bounded
   height: the structured poles, whose `W` is computed exactly (`W = 0.67` at the heaviest `n = 16` pole).
4. **The prime (conjectured).** A non-structured unlikely intersection at `r` is a vertical point of
   `C_n ∩ T_{v_1} ∩ T_{v_2}` over `𝔭`, i.e. `𝔭 ⊇ J`, the elimination ideal; hence `r | N(J)`.
5. **Small-prime support (guess, data at `n = 16`).** `N(J)` is a product of small primes (odd part 1 for 95.5% of
   triples, maximum `2^{17.5}`), and it shrinks as more relations are added (`k ≈ 1.26 s ≥ 6` for `s ≥ 5`).

**The guessed proof.** Bound the vertical part by an effective, fixed-prime Bombieri–Masser–Zannier statement: points
of `C_n` on subgroups cut out by characters of ℓ₁-length `≤ 2s` and codimension `≥ 2` have height `≤ h(s, n)`; the
elimination ideal of `k` such relations then satisfies `log₂ N(J) ≤ φ(n)·h′(s, k)`, and since `h′` decreases with `k`
(more relations, smaller common part), `log₂ N(J) < log₂ r` for `k ≥ 1.26 s` and all `5 ≤ s ≤ 40` at `n = 256`. Then
`r ∤ N(J)`, no accidental bad pole exists, and `W ≤ 3.12` off `S_{256}`. Together with a finite check of `W` on
`S_{256}` (computable from the BMZ height bound), this would prove the safe side at the BLS12-381 scalar.

**Why it might be true.** At `n = 16` the common part of two resultants is almost always trivial, the large ones are
squares of small inert primes, and the codimension-2 (Ekedahl) rate makes large primes negligible. The step from data to
proof is the effective bound on `N(J)` in terms of `k`: a statement about the arithmetic intersection of many horizontal
divisors on the arithmetic surface over `ℤ[ζ_n]`, where more divisors should leave less room to meet over a large prime.

**What would refute it.** A non-structured pole at the `n = 16` or `n = 32` horizon, in the frozen phase
(`p ≫ #swaps`), carrying `≥ 3` independent short relations with `p | N(J)`; or `N(J)` for `k ≥ 6` relations growing like
the individual resultant norms rather than collapsing.

## 5. Next actions

1. `N(J)` as a function of the number `k` of relations (`k = 3 … 6`) at `n = 16, 32`: does it collapse to 1?
2. Compute `S_{32}` and `W` on it; check the structured poles stay well below 3.12.
3. Literature: effective Bombieri–Masser–Zannier / unlikely intersections with explicit height bounds; reductions of
   unlikely intersections modulo primes.
4. Frozen-phase C census at the horizon (`p ≈ 2^{24}`, `n = 16`): test step 4 directly.

**Status.** The prize is not proved.
