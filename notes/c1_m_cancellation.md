# M-cancellation attack — orbit fold, alignment, phase energy

*2026-07-24. Script: `experiments/c1_m_cancellation.py`.
Parent: `c1_hc2_dual.md`. C1 [OPEN].*

---

## 1. Setup

Fold dual `B=A|_{DC=0}` onto `μ_n`-orbits in the M-band. Measure:

| quantity | meaning |
|---|---|
| `IPR_M` | `Σ_O mass_O² / S₂(M)²` — dual mass concentration |
| `neff` | `1/IPR` |
| `align` | phase coherence of top-12 M orbits at the primal max site |
| `E₄ᴹ/S₂(M)²` | kurtosis excess from pure-M 4-fold alone |
| `\|B\|/maj` | top orbit vs Newton maj |
| `phCancel` | `|S₄(B_M)| / S₄(\|B_M\|)` — phase cancellation in 4-fold |

---

## 2. Empirics  [EMP]

### Key cells

| cell | E₄/S₂² | E₄ᴹ/S₂ᴹ² | IPR | align | \|B\|/maj | phCancel |
|---|---|---|---|---|---|---|
| liquids | ~0.2 | ~0–0.3 | ~0.05–0.13 | 0.3–0.7 | 0.4–0.8 | **0.01–0.05** |
| ★ | 1.20 | **−0.31** | 0.09 | 0.51 | 0.23 | 0.02 |
| **(24,7,73)** | **4.55** | **3.82** | 0.09 | **0.18** | 0.66 | **0.08** |
| near-FALSE | ~0.7–1.3 | ~0.1–0.3 | ~0.07–0.14 | 0.7–0.8 | — | 0.03 |
| tiny-F hiC | large | **>5** | ~0.1 | high | — | 0.16 |

### Census F<0.9 (161 cells)

| cut | result |
|---|---|
| `IPR_M` high | **does not separate SOFT** (SOFT IPR=0.09, mid of pack) |
| `align>0.5` | **excludes SOFT** (align=0.18 — *less* aligned at max site) |
| `E₄ᴹ>3` | 10 cells: SOFT + tiny-F artifacts |
| `E₄ᴹ>4` | 5 cells: **all artifacts**, SOFT at 3.82 slips under |

**Refuted as SOFT detectors:** dual IPR, max-site phase alignment of top orbits,
Newton `|B|/maj` ratio.

**Surviving signal:** `E₄ᴹ/S₂ᴹ² ≈ 3.82` at SOFT (M 4-fold excess), with
**weaker phase cancellation** (`phCancel≈0.08` vs ~0.02–0.05 liquids). The
disease is **4-wise phase structure on M**, not 2-wise mass concentration.

★ again differs: `E₄ᴹ < 0` (M under-Wick); kurtosis from Q.

---

## 3. Refined proof target

**(MC).** For dens≥6 mid-band (exclude tiny-F / `p∼n` artifacts), `F<0.9`,
except `(24,7,73)`:

    E₄ᴹ := S₄(B_M) − 3 S₂(M)²   satisfies   E₄ᴹ ≤ 3 S₂(M)²,

and cross Q/U/M terms do not push total `E₄` above `3 S₂²`.

Equivalent: the M-band 4-linear form stays within Wick ± O(S₂²), i.e.
**character-sum cancellation among additive quadruples** `ξ₁+ξ₂+ξ₃+ξ₄=0` in M.

Not equivalent to small IPR (empirically false). Need additive-combinatorial
/ Weil estimates on

    Σ_{ξ₁+ξ₂+ξ₃+ξ₄=0, ξ∈M} B_{ξ₁} B_{ξ₂} B_{ξ₃} B_{ξ₄}

with `B_ξ = [t^m]∏_a(1+t ψ(ξ·(a,a²)))` controlled by Newton–Gauss.

Tiny-F cells can have huge `E₄ᴹ` while nonzero-site `κ₄/σ⁴≤3` — keep them
out of the mid-band statement or use nonzero-site κ₄ directly there.

---

## 4. Status

| claim | status |
|---|---|
| SOFT = large `E₄` from M | **[EMP]** keep |
| IPR / max-site align detect SOFT | **[REFUTE]** |
| Newton maj tightness detects SOFT | **[REFUTE]** |
| weaker `phCancel` at SOFT | **[EMP]** mild |
| prove M 4-wise Wick bound (MC) | **[OPEN] P0** |

C1 [OPEN].
