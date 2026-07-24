# Pure Gauss E₄(π₁^m) — Soft is a hot m-slice, not a special π₁

*2026-07-24. Script: `experiments/c1_gauss_e4_pi1.py`.
Parent: `c1_newton_split_e41.md`. C1 [OPEN].*

---

## 1. Correction  [EMP — important]

`(24,7,73)` Soft and `(24,8,73)` liquid share the **same** `π₁`
(same `n,p`). Their `E₄(π₁^k/k!)` curves as functions of `k` are
**identical**:

```text
k     3    4    5    6    7     8     9
E4   6.98 3.11 3.09 5.52 2.64  1.60  1.04
```

Soft is the **m=7 slice** (2.64>2.2); liquid is the **m=8 slice** (1.60).
Soft is not a deformed Gauss sum vs its neighbor — it sits one step left
on a shared hot Wick ladder.

---

## 2. Mid-band uniqueness still holds  [EMP]

dens≥6, `F∈[0.15,0.9)`, 114 cells:

| cut | cells |
|---|---|
| `E₄(π₁^m/m!) > 2.2` | **only Soft** |
| `> 2.0` | Soft + `(26,7,53)` at 2.12 |

Lower-`m` slices on `(24,73)` are hotter (`m=6→5.52`) but fail the dens≥6
gate (`C(24,6)/p²` too small). So Soft = **first dens≥6 sample of the
`(24,73)` hot ladder**.

---

## 3. Wick ladders by `(n,p)`  [EMP]

| `(n,p)` | peak `E₄` at `k≥3` | at Soft-like `k≈7` |
|---|---|---|
| **`(24,73)`** | 6.98 at k=3; bump 5.52 at k=6 | **2.64 at k=7** |
| `(24,97)` | 12.18 at k=3 | 0.12 at k=7 (cool) |
| `(26,53)` | 2.24 at k=3 | 2.12 at k=7 (near cut) |
| `(32,97)` ★ | ≤0.42 | −0.22 |
| `(22,67)` | 1.59 at k=9 | −0.59 at k=7 |

`(24,73)` is arithmetically special among prize `(n,p)`: persistent heat
through `k=7`. Note `p−1=72=3n` — `μ_n` has index 3 in `𝔽_p^×`.

Crude majs (`L¹`, `L^∞`) are useless (≫10). IPR of `|π₁^m|` does not
separate Soft/liq slices (same `π₁`, different `m` only).

---

## 4. Refined P0

Prove for dens≥6 mid `F<0.9`:

```text
E₄( 1_M · π₁(n,p)^m / m! )  ≤  2.2,
```

except `(n,m,p)=(24,7,73)`.

Equivalent form: bound the **Wick ladder**

```text
W_{n,p}(k) := E₄(1_M · π₁(n,p)^k / k!)
```

for integers `k` that arise as prize `m` with dens≥6; show `W≤2.2` except
the Soft rung `W_{24,73}(7)`.

Analytic content: `π₁(ξ)=Σ_{a∈μ_n} ψ(ξ·(a,a²))` is a complete
exponential sum over a cyclic subgroup; `W(k)` is the 4-linear form of
its `k`-th power on M. Weil/Katz on the associated sheaves, or
explicit evaluation when `(p−1)/n` is small (Soft: index 3).

---

## 5. Status

| claim | status |
|---|---|
| Soft/liq share `π₁`; differ by `m` | **[EMP]** |
| Soft unique mid dens≥6 with `W(m)>2.2` | **[EMP]** |
| Soft = deformed π₁ vs liquid | **[REFUTE]** |
| `(24,73)` ladder hot through k=7 | **[EMP]** |
| prove `W_{n,p}(m)≤2.2` off Soft | **[OPEN] P0** |

C1 [OPEN].
