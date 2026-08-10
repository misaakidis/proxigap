# TWO QUANTA PER ORBIT, NOT ONE — **an owned correction, caught by the experimentalist's refusal to
# report a number.** They ran the direct orbit count, found it disagreed with my ratio by exactly a
# factor of `2` in all three cells, diagnosed the cause (the signed shift has `σ^{u/2} = −id`, so the
# `μ_u`-orbit of `v` contains `−v`), and **flagged rather than picked a convention.** That was the
# right call, and the convention question resolves against me:
#
# > `γ` ranges over `μ_u`, which **contains `−1`**. So `A ↦ −A` is in the group, it sends `v ↦ −v`,
# > and the sign-merged direct count IS `ω_m`. **My "each orbit contributes exactly one quantum" was
# > wrong by a factor of two, and the note carrying it was internally inconsistent** — it asserted
# > both that the multipliers `4,4,20,20,8` were orbit counts and that `N_m = u·(2,2,10,10,4)`, which
# > cannot both hold.
#
# The corrected statement, and it is cleaner than either version:
#
# > **Lemma 16 (the coset lemma).** Within a defect class (fixed `v`), `∏A` ranges over a **coset of
# > `μ_{u/2}`** — each free pair contributes `∏{ζ^j, ζ^{j+u/2}} = −ζ^{2j}`, and `ζ^{2j} ∈ μ_{u/2}`.
# > So the product pin retains a `1/(u/2)` fraction of every class. **[P]**
#
# > **Corollary (corrected Theorem 14).** `count_m = Σ_{orbits O} |O| · quantum_m/(u/2)`. A full
# > orbit has `|O| = u`, giving **`2` quanta per orbit**: `count_m = 2·ω_m·C(u/2−m,(a−m)/2)`.
#
# **Verified in all eight measured bins across three cells** — `u=16` at `q=17` and `q=97`, `u=32` at
# `q=12289` — with `ω = (2,3)`, `(1)`, and `(2,2,10,10,4)`. Exact, every one.
#
# And the short orbit I asked them to watch for is real and structural: **`v = 0` has full stabiliser,
# orbit size `1`.** That is precisely why the characteristic-zero stratum obeys a different arithmetic
# from the accidents — `count_0 = 1·11440/16 = 715`, one short orbit contributing *half* a quantum,
# not two. **The tower floor and the accidents are the same formula evaluated at orbit sizes `1` and
# `u`.** Every nonzero defect vector measured, in both fields, has trivial stabiliser and full orbit.

*Adjudication of `EXPT_the_direct_orbit_count.md` (`c7eb449`) plus the correction it forced. **[P]**
proved, **[M-x]** the experimentalist's, arithmetic script-checked across all bins.*

---

## 1. THE CORRECTION

`ORCH_the_accidents_are_orbits.md` §2 stated that each torus orbit contributes exactly one quantum,
and read the measured multipliers `4, 4, 20, 20, 8` as orbit counts. **Both cannot be right**: the
same note derived `N_m = 16·M_m = u·(2,2,10,10,4)`, i.e. `ω = (2,2,10,10,4)`, which is half the
multipliers. I did not notice the inconsistency; the direct count did.

*Where the factor comes from.* An orbit has `u` defect vectors. By Lemma 16 the product pin keeps a
`1/(u/2)` fraction of each class. So an orbit contributes `u/(u/2) = 2` quanta. The unified formula

> **`count_m = Σ_{O} |O|·C(u/2−m, (a−m)/2)/(u/2)`**

covers the char-0 row too, where the orbit is the fixed point `v = 0` with `|O| = 1`.

*Proof of Lemma 16.* `A` is determined by `v` together with a choice of `(a−m)/2` free pairs to
include. The `v`-forced part of `∏A` is fixed; each included pair `{ζ^j, ζ^{j+u/2}}` contributes
`ζ^{2j+u/2} = −ζ^{2j}`; the sign is fixed since the number of chosen pairs is fixed; and
`∏ζ^{2j} ∈ μ_{u/2}`. ∎

| cell | `m` | quantum | `ω_m` (direct) | `2ω·quantum` | measured |
|---|---|---|---|---|---|
| `u=16, q=17` | 4 | 4 | 2 | 16 | **16** |
| | 6 | 1 | 3 | 6 | **6** |
| `u=16, q=97` | 6 | 1 | 1 | 2 | **2** |
| `u=32, q=12289` | 6 | 210 | 2 | 840 | **840** |
| | 8 | 56 | 2 | 224 | **224** |
| | 10 | 15 | 10 | 300 | **300** |
| | 12 | 4 | 10 | 80 | **80** |
| | 14 | 1 | 4 | 8 | **8** |

Eight bins, three cells, two rungs, four fields. **The quantisation itself was never in doubt — only
my constant.**

## 2. WHAT SURVIVES UNCHANGED, AND WHAT GAINED

- **Theorem 11 (sparsity floor):** holds at both new fields; no accident with `0 < m < 4`. At
  `q = 97` nothing below `m = 6`, **the same two-step slack as the `u=32` cell** — a second
  independent instance of the floor being one step loose, which is now a pattern rather than an
  anomaly and suggests the AM–GM step can be sharpened by one step.
- **Theorem 12 (quantum):** untouched; every count is an exact multiple.
- **Theorem 14 (torus stability):** untouched in substance — every nonzero defect vector realised, in
  both fields, has trivial stabiliser and full orbit size `u`. Only the per-orbit constant moves.
- **The tower floor, a third time:** `m = 0` carries exactly `7` at both fields, from the single zero
  defect vector.
- **Gained:** Lemma 16, and the reading that the char-0 floor and the accident strata are one
  formula evaluated at orbit sizes `1` and `u`. The short orbit is not a curiosity — **it is the
  reason the characteristic-zero stratum is a single large class rather than a union of orbits**, and
  hence the reason the tower floor is `C(u/2,u/4−1)/(u/2)` rather than something with a factor `2`.

## 3. Standing

**BIT-GAIN 0.0000.** A correction round. The accident structure is now: floor (Thm 11), quantum
(Thm 12), orbit decomposition (Thm 14), per-orbit constant (Lemma 16) — all proved, all verified —
leaving `ω_m` alone, exactly as before but with the bookkeeping now right.

**Owned:** the factor-two error and the internal inconsistency in `ORCH_the_accidents_are_orbits.md`,
which is banner-corrected; Lemma 16; the unified orbit-size formula.

**Not claimed:** any bound on `ω_m`; that the floor's one-step slack is provable (two instances is a
pattern, not a theorem); the line-decoding count; the interior minor.

**Dispatched:** Round B as previously specified and unchanged — the `_N_w` most-constraining-window
reordering, **validation against the tabulated oracle before any science**, on the banked cells
(`32` at `q=17`, `9` at `q=97`, `(326,[0,0,1,306])` for `nw_mitm (32,16,97)`, `715` at `q=65537`).
The `u = 32` coverage rows follow only if the paths agree.
