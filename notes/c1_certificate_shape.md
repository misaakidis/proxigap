# Prize-range max — certificate shape (post-taxonomy)

*2026-07-24. Scripts: `c1_f085_orbit_bound.py`, `c1_soft_taxonomy.py`.
Parents: `c1_soft_taxonomy.md`, `c1_dp_quotient_census.md`. C1 [OPEN].*

---

## 1. Empirical certificate (widened)  [EMP]

Dens≥6, even `n∈[12,32]`, **ops≤5e8** (**323 cells**):

| predicate | # exceptions | list |
|---|---|---|
| `F<0.70 ⇒ N̄≤pois` | 1 | `(24,7,73)` |
| `F<0.80 ⇒ N̄≤pois` | 1 | `(24,7,73)` |
| **`F<0.85 ⇒ N̄≤pois`** | **1** | **`(24,7,73)`** |
| **`F<0.90 ⇒ N̄≤pois`** | **1** | **`(24,7,73)`** |
| `F<0.95 ⇒ N̄≤pois` | 9 | classical + near-FALSE |
| `F<1 ⇒ N̄≤pois` | 20 | + more near-FALSE |

So on this band one may state the sharper form:

    F < 0.9  ⟹  N̄ ≤ poisMax,     except Exc_classical = {(24,7,73)}.

Near-FALSE (`0.9≤F<1`, N̄>pois) merges with FALSE for the complementary
regime `F≥0.9`.

---

## 2. Why `(24,7,73)` is the only classical exception  [EMP]

Fourier attack at the max site `rep=(1,1)`:

| reconstruction | G | % of N̄=103 |
|---|---|---|
| Q-only | 67.0 | 65% (~λ) |
| U-only | 65.1 | 63% (~λ) |
| **M-only** | **100.9** | **97.9%** |
| QM | 102.9 | 99.9% |

The entire excess is **M-carried** (mixed dual modes). Top-|A| truncation
is *not* sparse (need K~500 of 5328 for 97%); the spike is a coherent sum
over many moderate M-modes, not one dual condensate.

Single dual-orbit bound `λ + n|A|_max/p² = 76.2 < 103` — need ≳3.4
coherent dual-orbit units of size `|A|_max`. Crude `λ+Σ|A|/p²=235` too loose.

**Proof target for the singleton:** bound
`max_s |(ifft M-block)(s)|` under Fano/`F<0.9`, or classify the M-phase
alignment that occurs only at `(24,7,73)` in-range.

---

## 3. ★ / `pois_orb` policy  [DERIV]

| baseline | ★ `(32,8,97)` | role |
|---|---|---|
| `poisMax` (site, `log N_z`) | N̄/pois=0.988 **OK** | matches prior dense Exc_B |
| `pois_orb` (`log ν`, `ν=#orbits`) | N̄/pois_orb=1.012 **Exc** | symmetry-honest EV |

**Policy (adopted for C1 writeup):**

1. **Primary theorem statement** uses `poisMax` on sites, with exceptional
   lists as in §1 / taxonomy. Keeps dense-band Exc_B max-OK story.
2. **Remark:** under orbit baseline ★ (and STAR_orb family) become Exc;
   a sharpened theorem may replace `poisMax` by `pois_orb` once an
   orbit-EV lemma exists.
3. Do **not** silently keep ★ as max-OK without mentioning the orbit issue.

---

## 4. Global certificate shape

On prize dens≥6 (ops≤5e8 scan; DP removes C-bound):

```
if F ≥ 0.9:
    supercritical / near-FALSE family  — bound separately (FALSE toolkit)
elif (n,m,p) == (24,7,73):
    Exc_classical — M-orbit spike (open bound)
else:
    N̄ ≤ poisMax                          — [EMP] on scan; to prove
```

Dense dens≥18: Exc_max empty; only Exc_B={★} for L4/Taylor (max OK vs pois).

---

## 5. Status

| claim | status |
|---|---|
| `F<0.9⇒max OK` except `(24,7,73)` on ops≤5e8 | **[EMP]** |
| spike = M-ifft at max site (97.9%) | **[EMP]** |
| analytic M-orbit bound | **[OPEN]** P0 |
| near-FALSE ⊃ FALSE toolkit | **[FRAMING]** |
| pois_orb policy | **adopted** (§3) |

C1 [OPEN].
