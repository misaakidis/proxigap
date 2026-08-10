# THE PIN HIERARCHY: the `u = 32` spectrum lands on **every registered value, to the unit** —
# `j = 3..8` reads `0, 7, 0, 0, 0, 1` against the predicted `0, 7, 0, 0, 0, 1`, at the rung where
# level 4 is **not** forced by unique decoding (`b/2 = 7.5`). **[M-x]** The dyadic level law is
# confirmed where it could have died: parity holds (nothing at any odd level) and the dyadic half
# holds (level 4 `= 7 = C(8,3)/8`, the rung-8 shell). Support forcing appeared a third time unasked —
# the `7` lives **only** at `t = {0,12} = {0,a}`, the level-2 support `{0,14}` reads `0` at every
# level `3–8`, and `{0,11}`, the *matched odd* support for `j = 5`, is `0` throughout:
# **parity beats support-matching.**
#
# The round's theorem ranks the pins against each other, which is what maximality will eventually
# need:
#
# > **Theorem 13 (the pin hierarchy).** At level `j` the boundary conditions are exactly two: the
# > **product pin** `∏A = P`, valued in the group `μ_u`, with fibre `C(u,a)/u`; and the **sum pin**
# > `σ_1(A) = S`, valued in the field but antipodally rigid, with fibre `C(2P₀+j, P₀)`,
# > `P₀ ≤ ⌊a/2⌋`. **The product pin dominates by `2^{u/2}`-ish, and at level 1 the domination is
# > decisive: `a = b = u/2−1` is ODD, so no support is fully paired and the sum-pin fibre is capped
# > at `C(b, (b−1)/2)`.**
#
# At the `256`-rung that reads `2^{243.66}` against `2^{123.17}` — a ratio of `2^{120.49}` — and it
# has a consequence worth stating in the prize's own terms:
#
# > **The product pin is the UNIQUE level-1 boundary family over budget.** It exceeds `ε*|𝔽| = 2^{128}`
# > by `115.66` bits; the sum-pin family sits `4.83` bits **under** it. **The shell is not merely the
# > largest obstruction at the candidate radius — it is the only one.** That is why `δ*` is set by one
# > lattice step below the 256-rung and by nothing else.

*Adjudication of `EXPT_the_dyadic_level_spectrum_at_u32.md` (`19d80fe`) plus one theorem. **[P]**
proved, **[M-x]** the experimentalist's. Short round.*

---

## 1. LEDGER — the spectrum

| level `j` | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| predicted | `17 678 835` | `715` | **0** | **7** | **0** | **0** | **0** | **1** |
| measured | ✔ | ✔ | **0** | **7** | **0** | **0** | **0** | **1** |

Six new values, six hits. The two that carry weight: **level 3, 5, 7 all zero** (parity), and
**level 4 `= 7` exactly** (dyadic). At `u = 16` the level-4 entry was independently forced by unique
decoding and therefore proved nothing about the law; at `u = 32`, `b/2 = 7.5`, so nothing forces it
but the tower. One `lambda_upto(·,13)` call returns all six levels at ≈28 s per syndrome — cheaper
than the level-2 run, as hoped.

**The third appearance of support forcing.** Level 4's `7` appears only at `t = {0,12}`, which is
`{0,a}` for `a = 16−4`. The support `{0,14}` that carries `715` at its own level reads `0` at levels
`3–8`. And `{0,11}` — the support one would pick by matching the *odd* level `j = 5` — is `0`
throughout. **Matching the support does not help if the parity is wrong.**

**Coverage, as the agent stated it and unchanged by me:** the `(∏,Σ)` family at five supports at
`q = 65537`. The 1-sparse row, a random-dense control, other 2-sparse supports, 3-sparse, and
`q = 12289` were all cut by wall-clock. **This confirms the law's values on the family the law names;
it does not re-test maximality at `u = 32`.**

## 2. THEOREM 13 — the pin hierarchy

*Setup.* By Theorem 6, a level-`j` syndrome admits at most one multiplicative window, and a
**boundary** condition is one whose window is supported at `{0,a}` (giving `∏A = P`, since
`λ_0 = ±∏A`, `λ_a = 1`) or at `{a−1,a}` / `{0,1}` (giving `σ_1(A) = S` on `A` or on `A^{−1}`).

*Proof.* The product-pin fibre is `C(u,a)/u` up to the character correction
`±C(u/2,a/2)/u` (only `d | a` contributes, `ORCH_the_tower_theorem.md` §4). The sum-pin fibre is an
antipodal-swap class, `C(P₀+P₁,P₀)` with `P₁ = P₀ + (u−2a)/2` (Corollary 7.2); at level `j`,
`u − 2a = 2j`, so the fibre is `C(2P₀+j, P₀)` with `P₀ ≤ ⌊a/2⌋`, maximal at full pairing. **At level
1, `a = b = u/2 − 1` is odd**, so full pairing is impossible, `P₀ ≤ (b−1)/2`, `P₁ = P₀+1`, and the
fibre is at most `C(b, (b−1)/2)`. ∎

| rung | product pin `C(u,b)/u` | sum pin `≤ C(b,(b−1)/2)` | ratio |
|---|---|---|---|
| `u = 16` | `2^{9.48}` (`715`) | `2^{5.13}` (`35`) | `2^{4.35}` |
| `u = 32` | `2^{24.08}` | `2^{12.65}` | `2^{11.42}` |
| **`u = 256`** | **`2^{243.66}`** | **`2^{123.17}`** | **`2^{120.49}`** |

This is the level-1 counterpart of the tower theorem's level-2 statement, and it explains the
measured level-1 extremum directly: the maximum `715` at `u = 16` is attained by a 2-sparse pin
*because* the product pin beats the sum pin by `2^{4.35}` there, and the gap widens like `2^{u/2}`.

## 3. THE CONSEQUENCE FOR `δ*`

`ε*|𝔽| = 2^{128}`. At the `256`-rung: the product pin is over by `115.66` bits, the sum pin is under
by `4.83`. **Among level-1 boundary families the shell is the unique obstruction at the candidate
radius.** Combined with the dyadic level law (levels `2^m` computed, everything else empty) and the
sparsity floor (accidents individually capped below the char-0 floor), the picture at the candidate
radius is now:

| what sits at `δ*` | size | status |
|---|---|---|
| level-1 product pin at rung 256 | `2^{243.66}` | **excluded by the `1/n` step** — this defines `δ*` |
| level-1 sum pin at rung 256 | `≤ 2^{123.17}` | under budget by 4.83 bits **[P]** |
| level-2 at rung 256 (= rung-128 shell) | `2^{117.15}` | under by 10.85 bits **[P]** |
| levels `4, 8, 16, 32, 64` | `2^{54.62} … 1` | under by ≥ 73 bits **[P]** |
| every non-power-of-2 level | `0` | **[P]** char 0 |
| accidents, per class | `≤ 2^{111.18}` | below the char-0 floor **[P]** |
| accidents, class count | heuristic `2^{93.80}` | **open** |
| non-aligned sector at the top scale | annealed `2^{−371}` | **open** |

## 4. WHAT IS NOT PROVED, SHARPENED

The hierarchy covers **boundary** conditions. A 2-sparse syndrome with support `{s,e} ⊆ [1,a]`
— strictly interior — has *both* windows full, and the level-2 conditions read
`λ_s/λ_e = λ_{s−1}/λ_{e−1} = t` with `t` valued in `𝔽_p`: no group structure, and for the `σ_j` with
`j ≥ 2` no antipodal handle either, since Lemma 7.1 then constrains the `j`-fold **product multiset**
`M_j(A)` rather than the indicator `1_A`. Eliminating `t` leaves the single quadratic
`λ_sλ_{e−1} = λ_{s−1}λ_e` — a `2×2` minor of the locator's Hankel shift. **Measurement says these
families are empty at large `q` (the exhaustive `u = 16` sweeps at `q ≤ 97`, and every large-`q` row
since); I have no proof, and I am not claiming the minor variety is small.** That is the precise
remaining gap between Theorem 13 and a maximality theorem, and it is now a statement about one
quadratic rather than about syndromes in general.

## 5. Standing

**BIT-GAIN 0.0000** on banked bounds. The dyadic level law is confirmed at the rung that could
refute it; Theorem 13 ranks the two boundary pins and identifies the shell as the *unique* level-1
family over budget at the candidate radius.

**Owned:** Theorem 13 and its proof; the reading that parity beats support-matching; the reduction of
the maximality gap to the interior `2×2` minor.

**Not claimed:** maximality at `u = 32` (the agent's coverage caveat stands verbatim); the interior
minor variety; the accident class count; the non-aligned sector.

**Dispatched:** (a) the lumpiness dissection, now a check on Theorems 11–12 rather than an
exploration — bin the surviving supports at `u = 32, q = 12289` by antipodal-pair count `P₀`,
predicted defect weights `m = a − 2P₀ ≥ 4` with quanta `C(16−m,(14−m)/2) = 792, 210, 56, 15, 4, 1`;
**a support with `m < 4` refutes Theorem 11 outright.** (b) The cheap coverage rows the agent
identified — 1-sparse and random-dense at `u = 32`, ≈28 s each — which close the standing coverage
caveat in the cell where the spectrum was measured.
