# ★(32,8,97) κ₄ — axis multiplet excess, not BEC / not unstructured bulk

*2026-07-24. Scripts: `star_kappa4_diagnose.py`, axis multiplet scan.
Follows `b_kappa4_dens18.md`. C1 [OPEN].*

---

## 1. Headline

Taylor-(B) fails at ★ with `κ₄/λ≈745` (need ≈178). Facts:

| test | ★(32,8,97) | notes |
|---|---|---|
| N̄ / poisMax | **0.99** | C1 max conclusion still holds |
| R=N̄/λ | 1.11 | ordinary |
| top spikes | all on `s₂=0` | linear axis |
| `#{(s₁,0): G=N̄}` | **32 = n** | full equal multiplet |
| neutralize that multiplet | `κ₄/λ: 745 → 167` | Taylor-(B) **holds** (need≈214) |

**Not** Exc/BEC (`N̄≤poisMax`). **Not** unstructured bulk (κ₄ tracked by the
axis multiplet class). Crude leave-top-8 looked bulk only because the class
has size 32.

---

## 2. Multiplet is not unique to ★ — excess size is

n-fold `s₂=0` multiplets at height N̄ also appear on good liquids:

| cell | dens | #axis@N̄ | N̄−λ | κ₄/λ | Taylor-(B) |
|---|---|---|---|---|---|
| ★(32,8,97) | 122 | **32** | **128** | **745** | FAIL |
| (24,12,73) | 59 | **24** | 44 | 16 | OK |
| (24,12,97) | 31 | **24** | 46 | 35 | OK |
| (32,8,193) | 27 | 0 | — | −8 | OK |

Order-of-magnitude: multiplet contribution ∼ `n (N̄−λ)⁴ / (p² λ)` matches
★ (∼800) and (24,12,73) (∼30). So the geometry is common; ★ fails because
**ultra-dense + tight Fano (F=0.76)** makes `(N̄−λ)⁴` eat the headroom
`12(1−F)/θ*²`.

---

## 3. Consequences

1. Empirical dense-band **max bound OK at ★**; L4 certificate fails, conclusion need not.
2. **(B) target:** bound the `s₂=0` axis multiplet’s contribution to κ₄, or bound
   `N̄_axis−λ` under dens≥18 — not a general 4-cumulant Weil problem.
3. Do not exclude ★ as Exc for condensation; optionally flag as
   “axis-multiplet / ultra-dense certificate exception” while keeping N̄ control.

---

## 4. Next

1. Prove `G(s₁,0)` is n-periodic / equal on a coset (explain multiplet size = n).
2. Bound `max_{s₁≠0} G(s₁,0) − λ` in the dens≥18 band.
3. That ⇒ κ₄ multiplet term ⇒ Taylor-(B) off a classified ultra-dense list (or none).

C1 [OPEN].
