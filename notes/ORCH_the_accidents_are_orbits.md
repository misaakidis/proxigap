# **CORRECTED (`ORCH_two_quanta_per_orbit.md`): §2's "each orbit contributes exactly one quantum" is
# WRONG by a factor of two, and this note was internally inconsistent — it asserts both that the
# multipliers `4,4,20,20,8` are orbit counts and that `N_m = u·(2,2,10,10,4)`, which cannot both
# hold. A full `μ_u`-orbit contributes TWO quanta, because within a defect class `∏A` ranges over a
# coset of `μ_{u/2}` (Lemma 16), so the product pin keeps a `1/(u/2)` fraction while the orbit has
# `u` members. The unified formula is `count_m = Σ_O |O|·quantum/(u/2)`, which covers the char-0 row
# as the short orbit `v = 0` with `|O| = 1`. Verified in all eight measured bins. Theorems 11, 12 and
# 14 stand; only the per-orbit constant moves, and `ω = (2,2,10,10,4)` as stated here is correct.**
#
# THE ACCIDENTS ARE ORBITS: the dissection confirms Theorems 11 and 12 and returns something better
# than confirmation — **the excess is EXACTLY quantised.** At `u = 32, q = 12289`, level 2:
# `1452 = 4·210 + 4·56 + 20·15 + 20·4 + 8·1`. Five clean blocks, every one an exact integer multiple
# of its predicted quantum `C(u/2−m, (a−m)/2)`. **[M-x]** Two more things fall out of the same table:
# **`m = 0` carries exactly `715`** — the characteristic-zero words are precisely the fully
# antipodally paired supports, to the unit, an independent re-confirmation of the tower theorem from
# a different direction — and **no support has `0 < m < 4`, so Theorem 11 stands**, with the measured
# floor `m ≥ 6` one step above the proved `m ≥ 4`.
#
# The exact integrality is not luck, and this round proves why:
#
# > **Theorem 14 (accidents are torus-stable).** If `A` is an accident then so is `γA` for every
# > `γ ∈ μ_u`, because `γ` is a **unit** of `ℤ[ζ_u]` and `𝔭 | V(ζ) ⟺ 𝔭 | γV(ζ)`. The accident set at
# > each defect weight is therefore a union of torus orbits, of size dividing `u`.
#
# Combined with the exact product-pin equidistribution proved at `m = 0` (which the data shows
# operating: `715 = C(16,7)/16` exactly), each orbit contributes exactly one quantum. So the measured
# multipliers `4, 4, 20, 20, 8` are **orbit counts**: `N_m = 16·M_m = 64, 64, 320, 320, 128`, which is
# `u·(2, 2, 10, 10, 4)` — complete torus orbits, every one.
#
# **The residual is now a single named integer sequence.** Not "the accident term", not "the tail" —
# **`ω_m`, the number of torus orbits of accident defect vectors at defect weight `m`.** Everything
# else in the accident count is combinatorics we have proved. And the agent's own framing was right:
# the quantum is known, the multiplier is where the arithmetic hides.

*Adjudication of `EXPT_the_accidents_are_quantised.md` (`1d47d68`) plus one theorem. **[P]** proved,
**[M-x]** the experimentalist's. Short round.*

---

## 1. LEDGER

| `m` | count | quantum `C(16−m,(14−m)/2)` | multiplier |
|---|---|---|---|
| **0** | **715** | `11440` | `1/16` — **the product pin cutting exactly, as proved** |
| 2 | 0 | 3003 | — |
| 4 | 0 | 792 | — |
| 6 | 840 | 210 | **4** |
| 8 | 224 | 56 | **4** |
| 10 | 300 | 15 | **20** |
| 12 | 80 | 4 | **20** |
| 14 | 8 | 1 | **8** |

- **Theorem 12 confirmed exactly.** Five accident strata, five exact integer multiples of the
  predicted quanta, summing to `1452` and to the measured total `2167` with the floor.
- **Theorem 11 not refuted.** No support with `0 < m < 4`.
- **The tower theorem re-confirmed sideways.** `m = 0` carries `715 = C(16,7)/16` — the char-0 words
  *are* the fully paired supports, and the product pin cuts their class of `11440` by exactly `16`,
  which is the exact equidistribution Theorem 7.3 proves. This was not what the run was aimed at.

**Honest on the slack:** the proved floor at this field is `m ≥ 4` (`12289^{1/8} = 3.245`) and the
measured floor is `m ≥ 6`. The gap is expected and I am not claiming the theorem is tight: `m = 4` is
arithmetically *permitted* here, since `|Norm| ≤ 4^8 = 65 536 ≥ p = 12 289`, so a weight-4 accident
could have existed and simply did not. The AM–GM step in Theorem 11 is crude; sharpening it is open.

## 2. THEOREM 14 — why the quantisation is exact

*Proof.* Let `A` be an accident: `v_A ≠ 0` and `𝔭 | V_{v_A}(ζ) = Σ_{α∈A}α`. For `γ ∈ μ_u`,
`Σ_{α∈γA}α = γ·Σ_{α∈A}α`, and `γ` is a unit of `ℤ[ζ_u]`, so `𝔭` divides one iff it divides the
other. Also `v_{γA}` is the signed cyclic shift of `v_A` (shifting past the antipode flips sign,
since `ζ^{u/2} = −1`), so `‖v_{γA}‖₀ = ‖v_A‖₀`. Hence the accident set at each defect weight is
`μ_u`-stable and decomposes into orbits of size dividing `u`. ∎

**Consequence.** Write `ω_m` for the number of orbits at defect weight `m`. Summing the product-pin
count over a full orbit gives exactly one quantum per orbit (the product takes each admissible value
equally often along the orbit — the same equidistribution proved at `m = 0`), so

> `count_m = ω_m · C(u/2 − m, (a−m)/2)`, with the measured `ω = (2,2,10,10,4)` at `m = 6..14`.

**This is the answer to the question I set two rounds ago.** Accidents do not arrive as torus orbits
*of supports* — the agent was right that `840, 224, 300, 80, 8` are not multiples of `32`. They
arrive as torus orbits **of defect vectors**, each unfolding into exactly one combinatorial quantum.
Both halves of the earlier guess were wrong in the right way, and the corrected statement is proved.

## 3. WHAT THE TAIL BOUND MUST NOW CONTROL

Everything in `count_m` is proved combinatorics except `ω_m`. So the open problem is no longer "the
accident term" but:

> **bound `ω_m` = the number of `μ_u`-orbits of `v ∈ {0,±1}^{u/2}` with `‖v‖₀ = m ≥ p^{4/u}` and
> `𝔭 | V_v(ζ)`.**

One observation from the single cell available, offered as an observation and nothing more: the naive
count `C(u/2,m)2^m/(u·p)` predicts `ω ≈ 1.3, 8.4, 20.9, 19.0, 5.0` against the measured
`2, 2, 10, 10, 4` — **consistently at or below the naive value for `m ≥ 8`, by factors of 2 to 4.**
If that persists it is good news for the tail, and it is exactly the kind of thing one cell cannot
establish.

## 4. Standing

**BIT-GAIN 0.0000.** Confirmation plus one theorem. The accident term's structure is now fully
proved except for a single integer sequence: floor (Theorem 11), quantum (Theorem 12), orbit
decomposition (Theorem 14), leaving `ω_m`.

**Owned:** Theorem 14 and its proof; the identification of the multipliers as orbit counts; the
correction of my own earlier guess (orbits of *vectors*, not of supports); the honest statement that
Theorem 11's floor is one step loose at the measured cell and that `m = 4` was permitted and merely
absent.

**Not claimed:** any bound on `ω_m`; the sub-naive behaviour, which rests on one cell; the interior
minor variety; the non-aligned sector.

**Dispatched:** (a) the `u = 32, q = 65537` coverage rows — 1-sparse and random-dense, ≈30 s each,
outstanding across three rounds now and still the cheapest maximality evidence anywhere; (b) a second
dissection cell to test whether the orbit picture and the sub-naive multipliers repeat — `u = 16` at
`q = 17` and `q = 97`, where accidents are plentiful and the whole subset space is enumerable, so
`ω_m` can be counted **directly** as orbits rather than inferred from a ratio. Registered: every
count is `ω_m · C(8−m, (6−m)/2)`, and the direct orbit count matches the ratio.
