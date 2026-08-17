# THE PRIZE — ROUND 241 (analytic): the packing curve to full separation — **the bits are lost in the mesoscopic band `[34, 68]`** (each rigidity step of 2 is worth ≈ 2.9 bits; the curve's two ends are both proved, by the Wronskian at 34 and by pencil-disjointness at 126); **the symmetry: `68 = 2·34` — the needed radius is exactly one fold of the proved one**, and the difference splits into sectors `d = u + 2f` (descent + flip = the two chiralities, each owing 34); **the problem converges at half-separation**, between rigid (34) and random (≈ 95)

**2026-08-18.** Instruction: what happens to the packing radii approaching 128; where are the
bits lost; their symmetries; where does the problem converge. The curve is computed, the loss
localized, the symmetry found — and it hands R242 a concrete theorem to attempt.

---

## 1. The packing curve (general nodes, `±`-free universe)

Separation `d₀ ≤ |KΔK′|` gives shadows of size `t = 64 − d₀/2` and the bound
`B(d₀) = \log₂[C(128,t)·2^t/C(63,t)]`:

| `d₀` | 34 | 40 | 50 | 56 | 64 | **68** | 76 | 96 | 126 |
|---|---|---|---|---|---|---|---|---|---|
| `t` | 47 | 44 | 39 | 36 | 32 | 30 | 26 | 16 | 1 |
| `B` | **116.2** | 106.5 | 91.7 | 83.3 | 72.5 | **67.4** | 57.7 | 34.0 | **2.0** |

Slope `≈ −1.45` bits per unit of separation: **one rigidity step (`Δd₀ = 2`) ≈ 2.9 bits**; the
budget `2^{68}` is crossed at `d₀ ≈ 67` — radius 66–68, as R227 §2 estimated. At the far end the
curve converges to `B(126) = 2`: at full disjointness at most `≈ 4` configurations — **which is
the pencil lemma's own answer** (227-A: disjoint split members of a linear family
`≤ ⌊\text{universe}/63⌋`). Both ends of the curve are theorems; the middle is the gate.

## 2. Where the bits are lost

- **In the radius, almost exactly.** Proved separation 34 (the Wronskian degree count,
  `deg W = q−1 < 16`, exhausted at `d₀ = 34`–38); needed 68; the gap
  `(68−34)/2 × 2.9 ≈ 49 ≈` the 48-bit width. The loss is not spread over the argument — it
  *is* the unproved radius band `[34, 68]`, seventeen exchange-defect steps.
- **Packing charges planting nothing.** The sixteen `𝔽_p`-conditions (worth `≈ 16 \log p` bits
  in truth) enter the packing count with weight zero — the whole `𝔽_p`-wall sits in this
  uncharged column; the radius band is its combinatorial shadow.
- **The LP-gap reading.** Short-range algebra (gcd/Wronskian: exact, perturbative) holds to 34;
  long-range disjointness (pencil/coprimality) holds at 126; the mesoscopic band is the
  classic gap between algebraic short-range bounds and the entropic long-range truth — the
  same anatomy as the sphere-packing LP frame the campaign mapped in R178–186.
- **Parseval = the curve at radius ≈ 47.** The second-moment bound `2^{93.7}` equals `B(d₀ ≈ 47)`
  — Parseval buys thirteen radius steps without proving any radius. The combined frontier is
  `\min(B(\text{proved } d₀), 2^{93.7})`; radius proofs only beat Parseval past `d₀ ≈ 48`.

## 3. The symmetries of the loss

> ### **`68 = 2·34`: the needed radius is exactly one fold of the proved radius.**

And the fold acts on differences by sectors. Per antipodal pair-slot a difference is *descent*
(one configuration occupies the slot, the other doesn't — survives squaring) or *flip* (both
occupy, opposite signs — annihilates under squaring): `d = u + 2f`. Under the transfer the
image separation is `u`; flips vanish into the quadratic layer (`F_e = ∏φ^{±2}`: the flip
sector's coincidence equations are exactly square/Legendre equations). So the fold-doubling
symmetry decomposes the needed radius:

> ### radius 68 = **34 from the descent sector** (level-down rigidity pulled back through the transfer: if the transferred images are distinct co-planted level-128 configurations, `u ≥ 34`) **+ 34 from the flip sector** (pure-flip differences live in the quadratic/Legendre layer — the balance wall's combinatorial face). The two chiralities of the whole campaign — radial/descent and angular/sign — each owe exactly one proved radius.

Other symmetries recorded: the curve's ends are exchanged by the gcd ↔ coprimality duality
(both proofs are "polynomial systems can't share too much/must share nothing"); the shadow
size `t` and its complement mirror the Johnson-scheme structure; and the whole curve is the
`±`-free slice of the Johnson bound, the `2^t` factor being the sign entropy.

## 4. Where the problem converges

Random `±`-free pairs sit at `E|KΔK′| ≈ 95` (`E|K∩K′| = 63·(63/128)/2 ≈ 15.5`) — the truth is
deep inside the budget. The gate asks only that planting cannot compress the typical pairwise
distance from ≈ 95 below 68 — **less than halfway from random toward the rigid floor 34**:

```
34 ————————— 68 ——————————— 95 ————— 126
rigid       budget         random    disjoint
(proved)   (needed)       (truth)   (proved)
```

The problem converges at the fold of its own rigidity radius — and hands R242 its task:
**the descent theorem** (transferred images of co-planted pairs are co-planted at level 128,
distinct unless the difference is pure flip) — which would reduce the entire remaining radius
band to the flip sector, i.e. to the quadratic layer where the Legendre/balance machinery
(235-B, 238-A, 240-A) already lives.

## Fences

The table is Stirling-grade (±0.3 bits); the slope and crossing points inherit that. §2's loss
accounting is exact where it cites theorems (Wronskian exhaustion at 34–38; pencil at 126;
Parseval at 93.7) and interpretive in the LP reading. §3's sector decomposition `d = u + 2f` is
exact combinatorics; the descent-sector claim is *conditional on the descent theorem*, stated
as R242's target, not proved — the transfer of planting to the image configuration must be
derived from 192-A's recursion, and the level-128 system's own node count and rigidity radius
must be established there. The random-separation figure is a mean, not a tail bound. **No
bound moved. The prize is not proved — the missing bits have an address (the band `[34, 68]`),
a symmetry (`68 = 2·34`, one fold), and a decomposition (descent + flip) that names the two
theorems standing between the campaign and the downstairs gate.**
