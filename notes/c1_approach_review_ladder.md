# Approach review — HC₂ → π₁ ladder: keep, cut, close

*2026-07-24. After Wick-ladder Soft location. C1 [OPEN].*

---

## 1. What we were trying to do

Certificate target (unchanged):

```text
dens≥6, F<0.9  ⟹  N̄ ≤ poisMax,   except Exc = {(24,7,73)}.
```

Attack chain actually run:

```text
max / pois
  ← HC₂ (κ₄/σ⁴≤3)          [emp: Soft unique violator]
  ← E₄ ≤ 3 S₂² on dual
  ← Soft = M-phase disease
  ← E₄¹ = E₄(|B|e^{i m arg π₁}) > 3  [Soft unique]
  ← E₄(π₁^m/m!) = W(m) > 2.2         [Soft unique]
  ← Soft = m < cool_k on (24,73)     [cool_k=8]
```

Each arrow is **empirically sharp** on the scanned mid-band. The object
got cleaner (pure Gauss ladder). The **proof** did not: we still lack
analytic control of `W(m)` or of the lifts back to max.

---

## 2. Keep

| item | why |
|---|---|
| Certificate shape `F<0.9` except Soft | stable across ops≤5e8 |
| Soft ≠ ★ (M vs Q); Soft ≠ liquid (same π₁, different `m`) | mechanism |
| Dual identities / Plancherel / ρ₂↔κ₄ | verified 43/43 |
| `W(m)` / `cool_k(n,p)` Soft fingerprint | arithmetic, checkable |
| Finite Exc list strategy | prize band is finite |

---

## 3. Cut / do not reopen

| dead end | note |
|---|---|
| dual `|B|` IPR / L⁴ / Gowers-of-mass | miss Soft |
| Newton maj as max cert | liquids fail, Soft can pass |
| circ(`arg B`, `m arg π₁`) alone | many calm high-circ cells |
| mean `ζ=p₂/p₁²` | Soft=liquid |
| Soft = deformed π₁ vs `(24,8,73)` | **same π₁** |
| deeper Soft anatomy (more probes) | diminishing returns |

---

## 4. Honest gaps

1. **Lift gap.** `W≤2.2 ⇒ E₄¹≤3 ⇒ κ₄≤3 ⇒ N̄≤pois` is chained by
   empirics, not theorems. Soft is the unique mid-band violator at every
   layer — suggestive but not a proof.

2. **Scope gap.** Ladder facts are for ops≤2e8 mid `F∈[0.15,0.9)`.
   Widen `(n,p)` scan for `cool_k≥8` before claiming uniqueness of `(24,73)`.

3. **Drift risk.** Further Soft microscopy does not close C1. Prefer:
   (a) classify Soft by finite `(n,p)` arithmetic, (b) prove `W≤2.2` off
   that class, (c) prove one lift step analytically.

---

## 5. Close plan (ordered)

1. **Soft Exc closed as arithmetic (emp→lemma):** Soft-shaped =
   dens≥6 ∧ `m < cool_k` is only `(24,7,73)` through ops≤5e8; only
   `(24,73)` has `cool_k−m6min>0` among index∈{2,3}.
2. **Structural Soft (idx=3):** Soft = unique mid-band cell with
   `ΔPR≳2.8` / `W(P²R^{m−2})>1.5` (`c1_index3_polarize.md`). Prefer
   proving `W(P²R^{m−2})≤1.5` off Soft, or Soft-unique by `(n,p)=(24,73)`.
3. **Lift lemma (minimal):** `W(m)≤2.2 ⇒ E₄¹≤3` under `F<0.9`, or
   directly `W(m)≤2.2 ⇒ κ₄/σ⁴≤3` (0 holes mid-band emp).
4. **HC₂ → max:** already emp on band via `C_*≤1.5`; keep as second
   stage (HC½ / Markov optimize).

P0: bound Soft-driver cross form `P²R^{m−2}` off `(24,73)`; then lift.
