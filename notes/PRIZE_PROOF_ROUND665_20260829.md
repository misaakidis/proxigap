# THE PRIZE — ROUND 665 (2026-08-29): **THE CHERRY STRATA DERIVED** — one master split equation, two branch laws, and the h=32 census reproduced exactly as (anchor law) ∪ (two branches); the twin law confirmed as a blind prediction at h=64

**Script:** `experiments/r665_cherry.py` (master equation on 3000 random splits at h=32,64;
both branch laws exhaustive at both conductors — the h=64 twin check is a **prediction** at a
conductor with no census; the 656-member accounting asserted set-exactly).

---

## 1. THE MASTER SPLIT EQUATION `[P]`

Split `T = U ⊔ C`, `U` a union of full ⟨3⟩-orbits, `C` the cherry, `u = e₁(U)`, `γ = e₁(C)`.
Expanding `σ₃f + f³ + f·e₂(T)` the mixed cubes `u²γ, uγ²` cancel in pairs against `f·e₂` cross
terms, and Newton applied to `C` alone gives `σ₃γ + γ³ + γe₂(C) = e₃(C)`. What remains:

> ### `(♦)  u·(1 + u² + e₂(U) + e₂(C)) + γ·e₂(U) + e₃(C) = 0` — exact, for every split.

`C = ∅` recovers the invariant equation (R664). For `|C| ≤ 2`, `e₃(C) = 0` identically — **pairs
and points are the free cherries**; a bigger cherry pays its own `e₃` as a source term. The
equation says: *the base's defect times `u`, plus the cherry's carry seen through `u`, plus the
cherry's shadow of the base's carry, must balance.*

## 2. BRANCH A — pair over a parity class `[P, all conductors]`

`U` = one shell₀-coset (a parity class): `u = xw^{h−2}`, `e₂(U) = x²w^{h−4}`, both nearly socle.
In `(♦)`: `u·(1+x^{p+q})` dies (depth `h−2` plus ≥ 2), `u·x²w^{h−4}` dies, and all that survives is

> `γ·e₂(U)` at depth `2^{v₂(q−p)} + (h−4)` — zero **iff `v₂(gap) ≥ 2`.**

> ### `T = (parity class) ∪ {p,q}` is a collision **⟺ the pair's gap has `v₂ ≥ 2`.**

This **unifies three of R663's classes into one law seen from three centerings**: the half-run
family (40 — gap `2a`, `v₂ = 2`), the deep-point family (24 — the `q ∈ {0, h/2}` case), and the
gap-8 pairs previously filed as invariant (32 — the pairs that are secretly orbits), plus the
Gaussian `gap = h/2` class. At h=32: 112 sets, = the whole mass-18 non-orbit-union census.

## 3. BRANCH C — the twin, and why its base must be double-anchored `[P at κ=5; predicted & confirmed at κ=6]`

`U = {0, h/2} ⊔ full shell_{κ−4} ⊔ one deep half-shell`. Three exact cancellations:
- the two **unit carries annihilate**: `e₂(A_J) + e₁(z)e₁(g) = 2·x^{h/2} = 0` — a double anchor
  is carry-neutral (which is exactly why it is *illegal* as an invariant solution);
- every deeper `e₂` term cancels in pairs: **`e₂(U) = 0` on the nose** — so the `γ·e₂(U)` term
  vanishes for *any* cherry;
- `u² = (anchor)² = x^{h/4·2}w^{h/2}` is the base's only defect.

`(♦)` collapses to `(1+x^{p+q}) + u² ≡ 0 (mod Ann(u))`: **the pair's carry must complete the
anchor's Frobenius square.** Working it out: `p+q ≡ h/2 (mod h)`.

> ### The twin cherry is a **virtual core**: two odd points whose midpoint sits at `h/4` — exactly where the `s`-anchor would stand. One point falls in each odd half-shell and the gap is `≡ 2 mod 4` automatically.

Verified exhaustively at h=32 **and at h=64, where the base was constructed from the derivation
and the law held on all 992 cases — a genuine prediction of the window calculus at a conductor
no census can reach.**

## 4. THE ACCOUNTING `[verified set-exactly]`

At h=32: invariant stratum (anchor law, all translates): **336**; branch A: **112**; branch C:
**256**; overlaps `inv∩A = 48` (the secretly-invariant pairs), all others disjoint:

> ### `invariant ∪ branch A ∪ branch C = the census. 656 = 656, as sets.`

Every Boolean collision at h=32 is now *derived*, not enumerated: the anchor law (R664's window
reading) plus two branch laws of one master equation.

## 5. WHAT REMAINS

- **Completeness at general κ**: the three laws generate collisions at every conductor; that they
  generate *all* of them is verified only at h ≤ 32 (and against the invariant stratum at κ ≤ 8).
  New cherry branches with richer bases may open at κ ≥ 6 (more room between levels) — the next
  measurement is a targeted base×cherry sweep at h=64; the next theorem is the quadratic-form
  (Arf) argument that `(♦)` has no other solution branches with `|C|` small, and no solutions at
  all with `|C|` large.
- **The kill**: classification in hand, safety(3) needs `F ∉ Ψ(V_S)` per family. R661 closed the
  Gaussian-pair slice; branch A/C members are explicit at every conductor, so the same
  fold-and-confine template now has exact targets.

**Safety(3) is not proved; the prize is not proved.** What changed: the Boolean-phase
classification at h=32 is complete and derived — census by law, not by search — and the window
calculus has made its first confirmed prediction at an unreachable conductor.
