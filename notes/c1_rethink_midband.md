# Rethink — dense-band MAX is done; live gap is mid-band condensation

*2026-07-24. After Exc_B + non-Taylor dead-end. Corrects P0.*

---

## 1. What the ★ ladder achieved (keep)

| result | status |
|---|---|
| dens≥18 ⇒ F<1 (enumerable) | census |
| Taylor-(B) fails only at ★ | census |
| ★ N̄≤poisMax (0.988) | checked |
| Exc_B={★} dense-band **max** certificate | **DONE** |
| ★ structure (axis multiplet, η, cosets, Newton/μ=6) | explained |
| strict L4 / L≤1.22 / non-Taylor remove Exc_B | **REFUTED** |

Dense-band syndrome-gas **max** is a finite certificate. Further Newton /
Pascal / soft-L4 work does not change that and does not restore uniform L4
through ★. **Stop treating ★ L4 as P0.**

---

## 2. What “C1” still needs (syndrome-gas track)

C1 max = `N̄ ≤ poisMax` off a classified exceptional family.

| band | dens | max status |
|---|---|---|
| **Dense** ≥18 | certificate | **closed** (Exc_B max-OK) |
| **Mid** [6,18) | live | **condensation occurs** |
| Sparse <6 | known hard | separate |
| C>1.2e7 | unenumerated | caveat |

The dense-band chase answered the wrong remaining question. The live obstruction
to prize-range C1 **max** is mid-band cells with `N̄ > poisMax`.

---

## 3. Mid-band snapshot  [EMPIR]

Script path: mid-band census + known skips. Scope: even `n≤32`, `C≤1.2e7`,
dens∈[6,18).

| class | count | N̄>poisMax? |
|---|---|---|
| OK (F<1, Taylor-(B)) | 28 (incl. (32,8,257)) | **0** |
| FALSE (F≥1) | 6 | **5** of 6 |
| SOFT_B (F<1, ¬Taylor-(B)) | **1**: (24,7,73) | **yes** (1.048) |

**Condensation list** (`N̄/poisMax > 1`) in-scope:

| cell | dens | F | N̄/pois | type |
|---|---|---|---|---|
| (24,11,193) | 6.4 | 2.11 | **1.243** | FALSE |
| (24,12,193) | 6.9 | 2.13 | **1.146** | FALSE |
| (32,8,353) | 7.2 | 2.48 | **1.117** | FALSE |
| (30,8,211) | 12.3 | 1.96 | **1.100** | FALSE |
| (24,7,73) | 7.6 | **0.64** | **1.048** | **SOFT_B** |
| (28,8,197) | 7.6 | 1.36 | **1.015** | FALSE |

**Near-miss FALSE without condensation:** (28,9,197) dens=16.8 F=1.56
N̄/pois=0.953.

So mid-band failures are mostly Fano (F≥1), but **(24,7,73) is a second
Exc_B-like cell**: Fano OK, Taylor-(B) fails, and unlike ★ it **does** break
poisMax. That is the most interesting mid-band object.

---

## 4. New priority order

**P0 — Mid-band condensation.** Classify / bound the list above. Prefer
structural liquid predicate that excludes them (Fano + short Exc list), not
another Weil chase on ★.

**P1 — (24,7,73).** Unique SOFT_B with N̄>poisMax; compare to ★ (same
n=24 family, lower dens, max fails).

**P2 — Dense-band** stays as finished certificate (Exc_B max check). Optional
uniform L4 through ★ is **P∞**.

**P3 — C>1.2e7 / sparse / period Lemma-X** — separate tracks; do not conflate.

---

## 5. Status slogan

Dense-band C1 **max**: certificate-closed.
C1 overall [OPEN]: mid-band condensation + broader bands.

C1 [OPEN].
