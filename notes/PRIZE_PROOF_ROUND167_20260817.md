# THE PRIZE — ROUND 167: LO route implications — safety IS anti-concentration, measured; the smooth domain is the maximally-dispersing increment system; and the design reads cleanly in Littlewood–Offord terms

**2026-08-17.** Pushing the Littlewood–Offord route (R160/163/166) for concrete implications, not
just placement. Measured at `n = 32`, `h = 16`, `p = 1000033` (certificate `p^{1/8} = 5.62`):

| `m` | #signed sums | **max fiber** `max_λ N_m` | mean | **max/mean** |
|---|---|---|---|---|
| 2 | 480 | **1** | 0.0005 | 2083 |
| 3 | 4,480 | 1 | 0.004 | 223 |
| 4 | 29,120 | 2 | 0.029 | 68.7 |
| 5 | 139,776 | 3 | 0.140 | 21.5 |
| 6 | 512,512 | 5 | 0.512 | 9.76 |
| 7 | 1,464,320 | 9 | 1.464 | 6.15 |
| 8 | 3,294,720 | 14 | 3.295 | **4.25** |

## 1. The central implication: safety = anti-concentration, and it is measured

The attack quantity is `max_λ N_m(λ) = mean × (max/mean)`. The mean is fixed by counting
(`C(n,m)(p−1)^m/p` — the tiny heuristic). **So the entire attack lives in the ratio max/mean —
the Littlewood–Offord concentration factor — and it is measured to COLLAPSE from 2083 to 4.25 as
the weight grows.** This is exactly Halász's mechanism: as more terms of a dispersed increment
system participate, the fiber landscape flattens toward the Gaussian attractor. The safety half,
in LO language, is:

> ### `max_λ N_m(λ) ≤ mean · poly(n)` for the binding weights — "the fiber landscape is flat" —
and the flatness is not a hope but an observed, monotone, fast collapse. **The LO route converts
safety from "no word beats the crystal" (a statement about `2^{p^{256}}` words) into "the
concentration factor of one fixed dispersed increment system is subexponential" — a statement
about the *increments*, checkable in principle, immune to the word-space obstruction (R165).**

## 2. The design implication: the smooth domain is the maximally-dispersing choice

The increments are `{αⁱ}` — a **geometric progression mod `p`**. Multiplicatively this is the
*most dispersed* possible increment system (a GAP has additive structure; a geometric
progression is its multiplicative opposite — sum-product). In LO terms, geometric-progression
increments are the **worst case for concentration**, i.e. the **best case for safety**. So:

> **FRI's smooth domain is, from the Littlewood–Offord view, engineered to be maximally
> anti-concentrating — except for the single pairing the involution forces (`αⁱ, −αⁱ`), which is
> the one unavoidable additive relation and is exactly the crystal.** The design is "maximal
> dispersion minus the one forced pairing", and `ε*` is set one loop above that forced pairing's
> fiber. This is the cleanest account yet of *why the domain is what it is*: not an arbitrary
> smooth set, but the extremal anti-concentrator compatible with the 2-power FRI folding.

## 3. The tower implication: the fiber growth is supply-gated and slow

Max fiber `1,1,2,3,5,9,14` for `m = 2..8` — sub-exponential, tracking the count of available
low-norm relations (R166's supply-gating), not the ambient `2^m`. Each new unit of fiber costs a
new relation, and relations are certificate-starved. The concrete tower target sharpens: **bound
`max_λ N_m` by the cumulative low-norm relation count**, which the certificate + shell counts
control unconditionally at the low weights and the theta suppresses at the high ones. The
measured shape is the function the sparse-Halász induction must reproduce.

## 4. The rung-3/rung-4 split, in LO terms

- **Rung 4** needs `max/mean ≤ 2^{poly}` at the binding weights — the *existence* of
  subexponential flatness. Measured collapse (2083 → 4.25) is direct evidence; 122 bits of slack
  absorb the poly. **This is what the LO route can deliver.**
- **Rung 3** needs the **sharp leading constant** of max/mean — flatness at `(1+2^{−2.85})`
  precision, i.e. that *nothing* concentrates beyond the forced pairing by more than one loop.
  This is the inverse-LO stability statement (R165): the extremal fiber is the crystal, and
  near-extremal fibers are near-crystal. Frontier-grade.

## 5. Two caveats the measurement exposes

- **The nome, not the raw fiber, is what the theta weights.** Safety uses `Σ_m N_m q^m`, not
  `max_m N_m`; the LO max-fiber bounds must be assembled with the Gaussian weight (R166's tower
  does this). Max/mean flatness per shell is necessary but the weighted sum is the target.
- **The `p`-dependence.** max/mean at fixed `m` scales like `mean^{−1}·(fiber)` and the mean
  falls with `p`; the *ratio* is what must be `p`-uniform. The measured collapse is at one `p`;
  the sparse-Halász theorem must give it uniformly — that uniformity is precisely the sparse
  regime's novelty (classical Halász is `p`-free because dense).

## 6. Net

The LO route's implication is a **reframing of safety as a measured, monotone flatness of one
fixed increment system's fiber landscape** — replacing the intractable all-words quantifier with
a concentration question about the domain itself, which the data show behaving exactly as the
route needs (fast collapse of max/mean, supply-gated slow fiber growth, exact fiber-1 base). It
delivers rung 4 in principle and isolates rung 3 as the sharp-stability endpoint. And it explains
the domain: the maximally-dispersing increment system minus the one forced pairing.

## Fences

Measurements: one prime per size, exact enumeration through `m = 8` at `n = 32` (fibers exact,
not sampled, up to `3.3M` sums). The max/mean collapse is unambiguous in the measured range;
extrapolation to the prize's binding weights (`m ≈ 60–92`) is *not* measured — the claim is that
the trend + the certificate base + the theta weight assemble to the bound, which is the
unproven sparse-Halász content. §2's "maximally dispersing" is a qualitative sum-product
statement, not a proved extremal characterization. §4–5 are analysis of what the route needs, not
new bounds. **No bound moved. The prize is not proved.**
