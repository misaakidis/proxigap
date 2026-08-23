# PRIZE ROUND 467 — the horizon end reduced: the rung is the number of missing cells, the Pell equation has `a` parameters, and the cascade proves a sub-case

**2026-08-23. Analytical + confirming checks.** Executes R466's named target with the technique that
gave rigidity at every rung (uniform per-level structure + pair-free non-degeneracy). Three proved
reductions and one proved sub-case; the residue is one middle coefficient.

---

## 1. The reduction `[P]`

The odd polyphase part satisfies `2x·B(x²) = V_T(x) − V_{−T}(x)`, whose coefficients are `±e_j(T)`
for **odd `j`** (the even ones cancel identically, since `e_j(−T) = (−1)^je_j(T)`). Hence

> ### horizon-end emptiness ⟺ **no odd-index elementary symmetric function of a fully pair-free configuration vanishes.**

The two ends are classical: `e_1(T) ≠ 0` is the pair-free vanishing-sum theorem (item 60), and
`e_{m−1}(T) = e_m(T)·e_1(T^{−1}) ≠ 0` since inversion preserves pair-freeness (item 28). **So the
content is the middle**, and at the equator it is the single statement `e_{m/2}(T) ≠ 0`.

## 2. A sixth face of the rung `[P + M]`

With `m = h − a`, a fully pair-free configuration occupies `h − a` distinct cells, so its folded
image **misses exactly `a` points** of `μ_h`. Verified at `(n,a) = (8,2), (16,2), (16,3)`.

> ### At the horizon end, **the rung is the number of missing cells** — and therefore the Pell equation is explicit with exactly `a` parameters:
> `S(y)² − y·O'(y)² = G(y) = \dfrac{1 − y^h}{∏_{i=1}^{a}(1 − b_iy)}`  (`S, O'` the polyphase halves).

(The rung was already codimension, spectral gap, untouched cells, and the fold's fixed point; this
is the sixth guise, and the most computationally useful: **at the horizon the fold data is `a`
numbers**.)

## 3. The cascade proves a sub-case `[P + M]`

Apply R452's digit cascade to a pair-free `T`. Since `h` is even, each chosen address is congruent
mod 2 to its cell, so
> `σ(T) ≡ Σ_{\text{used cells}} b ≡ −(b_1 + ⋯ + b_a) \pmod 2`

(the full cell-sum `Σ_{b<h} b = h(h−1)/2` being even for `k ≥ 3`). The level-1 digit of `e_j(T)` is
`C(m−1, j−1)·σ(T)`, and `C(m−1,j−1)` is odd exactly for `j ≡ 1 \pmod 4` (the gate, R452). Hence:

> ### If the missing cells have **odd** total (`b_1 + ⋯ + b_a` odd), then `e_j(T) ≠ 0` for every `j ≡ 1 \pmod 4`.

`[M]` no violations in every instance at `(8,2), (16,2), (16,3)` — and, more strongly, **zero
odd-`j` vanishings at all** among all fully pair-free configurations at those parameters,
consistent with R466's `n = 32` measurement (0 of 1,966,080).

## 4. What remains of the horizon end

```
j = 1 and j = m−1        classical (pair-free sum + reciprocity)          [P]
j ≡ 1 (mod 4), σ odd     the cascade's level-1 gate                       [P]
j ≡ 3 (mod 4) or σ even  deeper digits of the same cascade                [O]
```

The residue is *one* coefficient class, on an `a`-parameter explicit Pell equation — the smallest
open statement the chain has produced. And it is the same object as the main open term: the
equator, the root certificate, the longest path.

## 5. Why this matters for the squeeze

R466 closed the horizon end empirically; §1–§3 make it a statement about **odd-index symmetric
functions of a pair-free set**, with two of its three cases proved. Since the near-horizon strata
are classically classified (`±1`-sum theory) and the origin end is proved (crystal, descent, square
stratum), the census's open region is a *finite interval of middle strata* with **proved boundary
conditions on both sides** — the shape R466 predicted, now with the horizon boundary two-thirds
proved rather than measured.

## 6. Owed

(i) The `j ≡ 3 (mod 4)` / even-`σ` case, via the level-2 digit of the cascade (the machinery is
R452 §1 verbatim, with `G` explicit in `a` parameters — a strictly easier instance than the general
cascade); (ii) then the near-horizon strata by the same route with `a+1, a+2, …` missing cells;
(iii) the middle.

## Fences

§1 and §2 are proved (§2 verified at three parameter sets). §3 is proved and its instances
checked. §4's residue is honest: the horizon end is not yet a theorem, but its open part is one
coefficient class on an `a`-parameter equation. **The prize is not proved.**
