# Prize-range C1 max census — dens≥6

*2026-07-24. Script: `experiments/c1_prize_max_census.py`.
Parents: `c1_rethink_midband.md`, `b_exception_certificate.md`. C1 [OPEN].*

---

## Scope

Even `n∈[12,32]`, `m∈[⌈n/4⌉,n/2]`, `C≤1.2e7`, primes `p` with `n|(p−1)`,
`dens = λ/(2 log p) ≥ 6`. Full enumeration (no skips). Runtime ~22 min.

---

## Result  [EMPIR]

| quantity | value |
|---|---|
| total cells | **91** |
| F<1 | 83 |
| Exc_max (`N̄>poisMax`) | **7** |
| F<1 and N̄>poisMax | **1**: `(24,7,73)` |
| SOFT_B (F<1, ¬Taylor-(B)) | `(24,7,73)`, ★`(32,8,97)` |

### Exc_max (sorted by N̄/pois)

| cell | dens | F | N̄/pois |
|---|---|---|---|
| (30,8,271) | 7.1 | 2.15 | **1.263** |
| (24,11,193) | 6.4 | 2.11 | **1.243** |
| (24,12,193) | 6.9 | 2.13 | **1.146** |
| (32,8,353) | 7.2 | 2.48 | **1.117** |
| (30,8,211) | 12.3 | 1.96 | **1.100** |
| **(24,7,73)** | 7.6 | **0.64** | **1.048** |
| (28,8,197) | 7.6 | 1.36 | **1.015** |

Near-miss FALSE without condensation: `(28,9,197)` F=1.56 N̄/pois=0.953;
`(30,8,241)` F=1.16 N̄/pois=0.968.

★`(32,8,97)`: SOFT_B but N̄/pois=0.988 ≤ 1 (stays in Exc_B, not Exc_max).

---

## Certificate shape  [DERIV]

On this enumerable prize band:

1. **Predicate `F<1 ⇒ N̄≤poisMax`** holds with **unique** exception
   `Exc_max^F := {(24,7,73)}`.
2. The other six Exc_max cells all have `F≥1` (FALSE liquids).
3. Dense dens≥18: Exc_max empty; only SOFT_B is ★ with max still OK
   (`b_exception_certificate.md`).

So prize-range max = Fano liquid predicate + two short lists:

    Exc_max^F = {(24,7,73)},
    Exc_B     = {(32,8,97)}   (L4/Taylor only; max OK).

Caveat: `C>1.2e7` / odd `n` / dens&lt;6 still open. **Update (same day):** DP
removes the C-bound (`c1_dp_quotient_census.md`); on the extended band the
predicate `F<1⇒max OK` gains **11 more exceptions** — the unique-exception
shape above is C-bound-specific.

C1 [OPEN].
