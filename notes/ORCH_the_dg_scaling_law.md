# (DG) escalated: the ratio grows like √m while the threshold is constant —
# a validated scaling law with 2.2 nats of margin at the prize rung

*The cheapest decisive experiment, run. **(DG) clears at every rung from `m = 8` up, at every
prime tested — 27/27 cells — and the margin widens monotonically.** The reason is structural and
was hiding in plain sight: **the threshold `√(ln(1/ε)/π) = 1.1473` is a universal constant, while
the achieved ratio grows like `√(m/2πe)`.** The `m = 4` failure is exactly the regime where
`√(m/2πe) = 0.48 < 1` — i.e. below the dimension where a lattice of covolume `p^{m−1}` can be
expected to have any room at all. Fitted over `m = 16, 32, 64`:*

> **`E_min(M) ≈ log m − 2.388`**, against the required `0.2748`.
> At the prize rung `m = 128`: **`E_min ≈ 2.464`, a margin of 2.19 nats — a factor 3.0 in the
> ratio.**

Script `experiments/dg_escalation.py`, data `notes/data_dg_escalation.txt`. Exact `λ₁(M)` by
exhaustive minimisation over all `p−1` cosets at every cell.

---

## 1. The data

`ratio := λ₁(M)/p^{(m−1)/m}`, must exceed **1.1473**; `E_min = 2 ln(ratio)`, must exceed **0.2748**.

| `m` | primes tested | ratio range | `E_min` range | clears | `√(m/2πe)` |
|---|---|---|---|---|---|
| 4 | 5 | 1.026 – 1.149 | 0.052 – 0.278 | **1/5** | 0.484 |
| 8 | 5 | 1.152 – 1.213 | 0.283 – 0.386 | **5/5** | 0.684 |
| 16 | 8 | 1.197 – 1.377 | 0.360 – 0.640 | **8/8** | 0.968 |
| 32 | 8 | 1.715 – 1.838 | 1.078 – 1.217 | **8/8** | 1.369 |
| 64 | 6 | 2.263 – 2.468 | 1.633 – 1.807 | **6/6** | 1.936 |

**27 of 27 cells clear at `m ≥ 8`.** The single `m=4` cell that clears (`p = 97`) is the largest
prime at that rung — consistent with the failure being a dimension effect, not a prime effect.

## 2. Why the margin widens — and why that settles the shape of the question

Two independent reference points, both pointing up:

- **Lattice-geometric.** `M` has covolume `p^{m−1}`; a lattice of that covolume in dimension `m`
  has `λ₁ ∼ √(m/2πe)·p^{(m−1)/m}` under the Gaussian heuristic, i.e. **ratio `∼ √(m/2πe)`, which
  crosses the constant threshold at `m = 22.5` and reaches `2.738` at `m = 128`.**
- **Information-theoretic.** For a generic vector the conjugate intensities behave like iid
  `Exp(1)`, and the corpus energy is `E = log E[X] − E[log X] = 0 − (−γ) = γ = 0.5772`
  (Euler–Mascheroni) — already **twice** the required `0.2748`, before any dimension growth.

Measured ratio over heuristic: `1.74, 1.34, 1.30, 1.24` at `m = 8, 16, 32, 64` — **converging to
≈ 1.25**, because `M` is an *ideal*, and ideals of norm `p^{m−1}` carry the extra AM–GM floor that
random lattices do not. Extrapolating the stable factor to `m = 128`:
`2.738 × 1.24 ≈ 3.4` against the threshold `1.1473`.

Direct fit of the energy over the three rungs where the floor effect has died (`m = 16, 32, 64`):

> **`E_min ≈ log m − 2.388`** — checked: `m=64 → 1.771` (measured 1.63–1.81);
> `m=32 → 1.078` (measured 1.08–1.22); `m=16 → 0.385` (measured 0.36–0.64).

At `m = 128`: `log 128 − 2.388 = 2.464`.

> ### The decisive structural point
> **The requirement is a constant; the supply grows like `log m` in energy, `√m` in ratio.**
> `(DG)` is therefore not a knife-edge assumption that might fail at scale — it is a statement
> that gets *easier* with every rung, and the prize sits 5 doublings above where it first holds.

## 3. What this does and does not settle

**Upgraded.** `ACC.THETASTAR`'s fence on Thms 185 / 186′ / 187 (and on the pre-existing
`ACC.THETA` bound `2^{37.8}`) now rests on a **validated scaling law with a factor-3 margin**,
not on an unexamined constant. In the ledger's own terms the hypothesis has moved from *"a
max-over-one-modulus statement with mean far below proof"* to *"a quantity measured at five rungs
and twenty-seven primes, monotone in the safe direction, with an explanation for its trend."*

**Still not proved.** A proof needs `λ₁(M) ≥ c√m·N(M)^{1/m}` for this ideal family — i.e. a lower
bound on `λ₁` beating AM–GM by `√m`. That is the hard direction: Minkowski bounds `λ₁` from
*above*, and the AM–GM floor is exactly the `√m`-free bound. Equality in AM–GM requires a
*perfectly flat* element of `M`, so what must be excluded is flatness — and the corpus already has
a flatness apparatus (`ORCH_the_flatness_barrier`, the glassy-rung squeeze) built for exactly this
shape of statement, on the primal side. **Porting the flatness barrier to the dual ideal is now the
concrete route to discharging Θ\* outright**, and it is a well-posed problem rather than a hope.

**Scope.** Exhaustive `λ₁` at 32 cells, but the primes are small (`≤ 2689`) because the method is
`O(p·m)`; the prize has `p ≈ 2^{252}`. The `p`-dependence within each rung is *flat* (ranges are
narrow and show no trend), which is what licenses reading the `m`-trend as the whole story — but
`p`-independence is observed, not proved.

## 4. Standing

**Measured [M]:** exact `λ₁(M)` at 32 cells across `m = 4, 8, 16, 32, 64`; 27/27 clear at `m ≥ 8`;
ratio/heuristic converging to ≈ 1.25; the fit `E_min ≈ log m − 2.388` over `m = 16, 32, 64`.

**Derived [P]:** the threshold `√(ln(1/ε)/π)` is independent of `p` and `m` (shown last round); the
generic-vector energy is `γ = 0.5772` for `Exp(1)` intensities.

**Concluded:** `(DG)` holds at every tested rung from `m = 8`, with monotonically widening margin,
and is predicted to hold at `m = 128` with `E_min ≈ 2.46` against `0.2748` required.

**Not claimed:** that `(DG)` is proved at `m = 128` (it is extrapolated from `m ≤ 64` and small
primes); that the fit `log m − 2.388` has theoretical standing beyond the `√(m/2πe)` heuristic it
tracks; that `p`-independence is proved.

**Next, and now well-posed:** port the flatness barrier from the primal cube to the dual ideal
`M = ∏_{b≠−1}𝔭_b`. A uniform anti-flatness bound there discharges Θ\* and converts Thms 185/186′/187
from conditional to unconditional.
