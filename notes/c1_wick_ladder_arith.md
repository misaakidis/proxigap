# Wick ladder arithmetic — Soft is m < cool_k on index-3 (24,73)

*2026-07-24. Script: `experiments/c1_wick_ladder_arith.py`.
Parent: `c1_gauss_e4_pi1.md`. C1 [OPEN].*

---

## 1. Census (mid dens≥6, 114 cells)

`W(m)=E₄(π₁^m/m! on M)`, `index=(p−1)/n`,
`cool_k = min{k≥3: W(k)≤2.2}` (for that `(n,p)`).

| fact | value |
|---|---|
| `W(m)>2.2` | **only Soft** `(24,7,73)`, index **3** |
| Soft `cool_k` | **8** (`W(3)…W(7)>2.2`, `W(8)=1.60`) |
| liquid `(24,8,73)` | same ladder, `m=8=cool_k`, `W=1.60` |

So Soft = dens≥6 cell with **`m < cool_k(n,p)`** on the hot `(24,73)`
ladder. Neighbor liquid is the first cool rung.

---

## 2. Index pattern  [EMP]

`W(m)` by index (mid-band):

| index | # cells | max `W` |
|---|---|---|
| 2 | 6 | 2.12 `(26,7,53)` |
| **3** | 18 | **2.64 Soft** |
| ≥4 | rest | ≤1.00 |

Index 3 is the danger class but **not sufficient**: most index-3 cells
have `cool_k=3` (already cool) or sit at `m≥cool_k`. Only `(24,73)` has
`cool_k=8`, leaving room for dens≥6 `m=7` in the hot zone.

`corr(W,index)=−0.23` (weak); arithmetic is about **`(n,p)` ladder shape**,
not a linear index effect.

All `(24,*,73)` mid cells share `cool_k=8`; `W(m)` falls with `m`:

```text
m=7 Soft 2.64 | m=8 1.60 | m=9 1.04 | m=10 0.65 | …
```

---

## 3. Certificate shape

```text
W_{n,p}(m) ≤ 2.2    for dens≥6, F∈[0.15,0.9),
except (n,m,p)=(24,7,73).
```

Equivalent: for each prize `(n,p)`, either
`cool_k(n,p) ≤ m` for every dens≥6 fibre size `m`, or list Soft.

**(24,73)** is the unique scanned `(n,p)` with `cool_k ≥ 8` and a dens≥6
`m=7` below it.

---

## 4. P0 (analytic)

1. Compute / bound `cool_k(n,p)` from the exponential sums
   `π₁(ξ)=Σ_{a∈μ_n} ψ(ξ·(a,a²))`, especially when `index=(p−1)/n ∈ {2,3}`.
2. Prove `cool_k ≤ 7` except `(24,73)` (or ≤6 under dens≥6 constraints).
3. Soft exception: evaluate `W_{24,73}(7)` explicitly (finite check) or keep
   as classified Exc.

Collision form (sign/constant to pin): `π₁^k = Σ_{tup∈μ_n^k} ψ(ξ·Φ(tup))`
makes `W(k)` a normalized 4-fold collision excess of the `k`-tuple map
`Φ` on M — same genus as fibre `G` collisions, but **with replacement**
over `μ_n` (pure Gauss), no subset constraint.

---

## 5. Status

| claim | status |
|---|---|
| Soft unique `W>2.2` mid dens≥6 | **[EMP]** |
| Soft = `m < cool_k` on `(24,73)` | **[EMP]** |
| index 3 necessary-ish, not sufficient | **[EMP]** |
| prove `cool_k≤7` off `(24,73)` | **[OPEN] P0** |

C1 [OPEN].
