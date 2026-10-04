# (Refl) at level 4 — rigidity lane: the merge rule telescopes exactly, and what it bounds at every rung

*Started 2026-10-04 (session proxigap-21) beside the 2-adic lane (`DRAFT_refl4_20261002.md`, §§1–98), the Lucas lane
(`DRAFT_refl4_lucas_20261004.md`, L0–L17), the Galois lane (`DRAFT_refl4_galois_20261004.md`, Γ0–Γ12) and the theorems lane
(`DRAFT_refl4_theorems_20261004.md`, Θ0–Θ9). Brief: apply the rigidity of the wall expansion (Lucas L14) to bound the collisions
of the fold induction (L7, `REFL4_WHAT_TO_PROVE_20261004.md` §5) at every rung. I write only to this file and cite the others by
section number. Scripts in `notes/o026_scripts/refl4_rigidity_20261004/` (`rigid.py` the tools, `census.py` + `analyse.py` the
census, `fold.py` the lifts of the failing fold); harness `experiments/o026ga_rigidity_rungs.py`. Status tags as in the campaign.
**The prize is not proved.***

**Reading of the brief.** The fold induction goes rung by rung, `m = 8, 16, …, n`; at the rung `m` the configuration folded to the
`2m`-gon has *collisions* (antipodal pairs, `k_l ≡ k_i + m \pmod{2m}`), the merge rule removes them, and what the induction has to
control at that rung is the exact order `e_m` of the certificate at the primitive `2m`-th roots and the near roots attached to them.
"Rigidity" is L14's statement that the certificate near a wall is a sum of one explicit term per wall, so that it can vanish only by
a tie. Here: the merge rule gives that sum *exactly* (R2), every wall coefficient has an explicit valuation in the `2`-adic
ultrametric of the configuration (R3), and the consequences for `e_m` at every degenerate rung are a theorem plus a census (R4–R5).
Along the way L14.2 turns out to be false as stated (R2.3) and the datum the Lucas lane called uncontrolled, `𝒮_5` at an antipodal
configuration, is controlled (R3.2).

*Notation.* `Φ = Φ_{n_1}(σ_1, …, σ_{n_1})` the universal certificate (`G'' = Φ(t^{k_1}, …, t^{k_{n_1}})`, integer coefficients);
`n_1 = 2r + 3`; `y_i = σ_i + σ_i^{−1}`, `c_i = σ_i^2 + σ_i^{−2} = y_i^2 − 2`; the merge rule `Φ_{n_1}(…, σ, −σ, …) = −c_σ^2\,Φ_{n_1−2}(\text{rest})`
(2-adic §7.5, Lucas L3.1); the walls `W_{il} = \{σ_l = −σ_i\}`. `v_m` is the valuation of `K_m = ℚ(ζ_{2m})` with `v_m(2) = m`, at the point
`t = ζ_{2m}`; `v = v_n` at the horizon. **The ultrametric:** `M_{il} := 2^{v_2(k_i − k_l)}`, `4 ≤ M_{il} ≤ n/2` for admissible configurations
(`k ≡ 1 \pmod 4`, distinct modulo `n`), with `M_{il} ≥ \min(M_{ij}, M_{jl})`; `M_{ii} := ∞`.

---

## R1. The collision data of a rung, in the ultrametric `[P]`

**R1.1 Distances.** At the rung `m`, for `t = ζ_{2m}` and `k, k'` odd: `v_m(t^{k'} − t^{k}) = v_m(t^{k'−k} − 1) = \min(M_{kk'}, m)` if
`M_{kk'} ≠ m`, and `t^{k'} = −t^{k}` (collision) if `M_{kk'} = m`; `v_m(t^{k'} + t^{k}) = \min(M_{kk'}, m)` likewise, with the roles of
`= m` and `> m` exchanged (coincident points, `M > m`, are at distance `m` from the wall: `σ + σ = 2σ`). Hence, for points not in one
class modulo `m`: `v_m(y_{k'} ± y_k) = \min(M, m) + 2` (the extra `2` is `v(1 ± σ^{−1}σ'^{−1})`, `k + k' ≡ 2 \pmod 4`), `v_m(c_k) = 4`
(`c = σ^{−2}(σ^4 + 1)`, `4k ≡ 4 \pmod 8`), and a wall distance `v_m(σ_l + σ_i) = \min(M_{il}, m)`. So **the whole metric geometry of a
configuration at every rung is the one ultrametric `M`, truncated at `m`.** (Admissibility's second half, `k_i ≢ −k_l \pmod n`, is automatic
for `k ≡ 1 \pmod 4` and `n ≥ 8`: `k_i + k_l ≡ 2 \pmod 4`.)

**R1.2 Collisions, merges, degeneracy.** Fold to the `2m`-gon; a class `x` modulo `m` has `a_x` points on the lift `x` and `b_x` on
`x + m`. The collision number is `κ_m = Σ_x a_xb_x`, the merge number `p_m = Σ_x \min(a_x, b_x)` (the merge rule applied `p_m` times
leaves the *reduced configuration* of `q_m = n_1 − 2p_m` points, with multiplicities `|a_x − b_x|`, 2-adic §68.4), and
> `Φ(C^{(m)}) = ∏_{\text{merged pairs}}(−c_{i}^2)\;Φ_{q_m}(\text{reduced configuration})` exactly; `v_m(c_i^2) = 8`.
`q_m` is odd; **the rung is degenerate iff `p_m ≥ r`, i.e. `q_m ∈ \{1, 3\}`** (`Φ_1 ≡ Φ_3 ≡ 0`). In the binary tree of the residues
`k_i \bmod 2^s`, a pair with `M_{il} = m` branches at the node of level `\log_2 2m`; `p_m` is the sum of `\min(a, b)` over the nodes of
one level, and `Σ_m κ_m = \binom{n_1}{2}`.

**R1.3 How many rungs can be degenerate, for all horizons at once.** `Σ_{m ≥ 8} p_m ≤ f(n_1) := \max` over binary trees with `n_1`
leaves of `Σ_{\text{nodes}}\min(a, b)`, attained by the balanced tree: `f(5) = 5`, `f(7) = 9`, `f(9) = 13`, `f(11) = 17`
(`f(L) = \max_a[\min(a, L−a) + f(a) + f(L−a)]`). A degenerate rung needs `p_m ≥ r`, so
> **the number of degenerate rungs `m ≥ 8` is at most `⌊f(n_1)/r⌋`: `5` for `n_1 = 5`, `4` for `n_1 = 7, 9, 11`, independent of the horizon.**
`[T]` on the census (R5): every configuration of the `32`-gon has exactly two (`8` and `16`); at `64`, `2` or `3`; at `128`, `1` or `2`.

---

## R2. The merge rule telescopes: the exact wall expansion `[P]`, and L14.2 corrected `[P]`/`[T]`

**R2.1 The identity.** Fix `r` disjoint pairs `P_s = \{i_s, l_s\}` in any order and let `C_s` be the configuration with the pairs
`P_1, …, P_s` merged (`σ_{l_j} ↦ −σ_{i_j}` for `j ≤ s`); `C_0 = C`, and `Φ(C_r) = 0` because `r` merges leave three points. By the merge
rule applied `s − 1` times, `Φ(C_{s−1}) = ∏_{j<s}(−c_{i_j}^2)\,Φ_{N_s}(i_s, l_s, i_{s+1}, l_{s+1}, …, f_1, f_2, f_3)`, `N_s = n_1 − 2(s−1)`, and
`Φ(C_s)` is the same expression with `σ_{l_s} = −σ_{i_s}`. Telescoping,
> **`Φ(C) = Σ_{s=1}^{r} ε_s\,∏_{j<s}(−c_{i_j}^2)\,Δ_s`, `ε_s := σ_{l_s} + σ_{i_s}`, `Δ_s := \dfrac{Φ_{N_s}(…, σ_{l_s}, …) − Φ_{N_s}(…, −σ_{i_s}, …)}{σ_{l_s} + σ_{i_s}} ∈ ℤ[σ^{±1}]`**
(the divided difference along the point `l_s` between its actual position and its antipode; the division is exact since the numerator
vanishes at `σ_{l_s} = −σ_{i_s}`). There is no remainder. `v(ε_s) = M_{P_s}`; `v(∏_{j<s}(−c^2)) = 8(s−1)`. **Only the last term is explicit:**
`Φ_5(i_r, l_r, f)` vanishes at `σ_{l_r} = −σ_{i_r}`, so `Δ_r = Φ_5(i_r, l_r, f_1, f_2, f_3)/(σ_{l_r} + σ_{i_r})` and the last term is
`Φ(C_{r−1})`, the certificate with the first `r − 1` pairs merged, of valuation **`V_S := v(Φ_5(S)) + 8(r − 1) = Σ_{a<b ∈ S} M_{ab} + 20 + 8(r − 1)`**,
`S = \{i_r, l_r, f_1, f_2, f_3\}` (2-adic §4's law for five points). It depends only on the five-point subset `S`, not on the order or
the matching of the other pairs. The terms `s < r` are `ε_s` times a divided difference of a certificate with `≥ 7` points — the point
derivative `D_{l_s}` of L7.4/L8.1 in finite form — and are *not* explicit.

**R2.2 The rigorous inequality.** `v(Φ(C)) ≥ \min_s\big(M_{P_s} + 8(s−1) + v(Δ_s)\big)` for every ordered choice of pairs, with equality
when the minimum is unique (Lemma 9.2). Equivalently, writing the identity as `Φ(C) − Φ(C_{r−1}) = Σ_{s<r} ε_s∏_{j<s}(−c^2)Δ_s`:
**the certificate equals its deepest explicit degeneration `Φ(C_{r−1})` up to the non-explicit terms; if those are deeper, `v(Φ(C)) = V_S`.**
This is the form in which rigidity can be used off the walls.

**R2.3 L14.2 is false as stated** `[T]`. L14.2 asserts `v(Φ(C)) ≥ \min_j(M_{P_j} + v(A_j))` with `A_j` the first-order Taylor coefficient at the
wall intersection, `A_j = ∏_{j'≠j}(−c^2)∏_f(σ_f^2 − σ_{i_j}^2)∏_{a<b}(σ_{f_a} + σ_{f_b})𝒮_5(i_j, −i_j, f)`, whose valuation is explicit
(R3.1): `v(A_j) = 8(r−1) + 2Σ_fM_{f i_j} + Σ_{a<b}M_{f_af_b} + 20`. Already for `n_1 = 5` this fails: for `C = [1, 5, 9, 13, 17]` at horizon
`32` the true value is `v = Σ_{\text{pairs}}M + 20 = 84`, while the pair `(1, 9)` kept at `1` with free points `\{5, 13, 17\}` gives
`M_P + v(A) = 8 + 2(4 + 4 + 16) + (8 + 4 + 4) + 20 = 92 > 84`. The reason is in R2.1: the first-order term counts `M_{f, i_j}` twice where
the exact term has `M_{f,i_j} + M_{f,l_j}`, and the second-order Taylor terms are not deeper — they carry the difference. On the census
the oriented inequality fails for `1792/1792` five-point configurations at `32` (some orientation always overshoots), holds for all
`1024` seven-point configurations at `32`, and fails for `51/66` at `64`, `20/20` nine-point at `64`, `18/20` at `128`; "equality when the
minimum is unique" fails on `1024/1024` at `32` (`n_1 = 7`: unique minimum `100`, true value `108`). What survives of L14 is L14.1 (the
first-order expansion *at* a degenerate point, where all `ε_s = 0` and R2.1 reduces to it: `Δ_s(ζ) = ∏_{j≠s}(−c^2)A_s`), the velocity law,
and the rigidity principle in the exact form R2.1–R2.2. (Reported to the Lucas lane; the retraction is theirs to write.)

---

## R3. The explicit valuations: every wall coefficient is a five-point datum, and the five-point datum is controlled `[P]`/`[T]`

**R3.1 Reduction to five points.** At a point where the configuration is maximally merged at the rung `m` (the `p_m` collision pairs
on their walls), a `k`-fold mixed derivative `∂^k Φ/∂ε_{s_1}⋯∂ε_{s_k}` in `k` distinct wall coordinates equals, by the merge rule on
the other `p_m − k` pairs, `∏(−c^2)` times the same derivative of `Φ_{2k + q_m}`. So for `q_m = 3` the first derivatives are
derivatives of `Φ_5` (the `A_s`), for `q_m = 1` the second mixed derivatives are derivatives of `Φ_5` (the *double-wall coefficients*
`Ã_{sj} = ∂^2Φ_5/∂ε_s∂ε_j` at `(i_s, −i_s, i_j, −i_j, f)`), while the first derivatives vanish (`Φ_3 ≡ 0`). Writing
`Φ_5 = ∏_{a<b}(σ_a + σ_b)\,R̃_5` (`R̃_5 ∈ ℤ[σ^{±1}]`, exact since each wall factor divides `Φ_5` by the merge rule),
> `A_s = ∏_{j≠s}(−c_{i_j}^2)·∏_{\text{9 pairs of } S_s \text{ other than } P_s}(σ_a + σ_b)·R̃_5(i_s, −i_s, f)`, `S_s = \{i_s, l_s, f_1, f_2, f_3\}`;
> `Ã_{sj} = ∏_{j'≠s,j}(−c^2)·∏_{\text{8 pairs of } \{i_s, l_s, i_j, l_j, f\} \text{ other than } P_s, P_j}(σ_a + σ_b)·R̃_5(i_s, −i_s, i_j, −i_j, f)`.
With R1.1: **`v_m(A_s) = 8(r−1) + Σ_{\text{9 pairs}}\min(M, m) + v_m(R̃_5)`**, `v_m(R̃_5) = 20` (R3.2), in which only `2Σ_f\min(M_{fP_s}, m)` depends on `s`
(`M_{f i_s} = M_{f l_s}` when `f` is not in the class of the pair); **`v_m(Ã_{sj}) = 8(r−1) + 4\min(M_{P_sP_j}, m) + 2\min(M_{fP_s}, m) + 2\min(M_{fP_j}, m) + v_m(R̃_5)`**.
A coefficient vanishes identically exactly when one of its pair factors is `0`: a free point in the class modulo `m` of a pair (`σ_f = ±σ_i`),
or two merged pairs in one class. Call such a term *dead*.

**R3.2 `R̃_5` has valuation exactly `20` at every antipodal configuration** `[T]`, `[P]` via §4. `v_m(R̃_5) = 20` — i.e. `v(Φ_5(S)) = Σ_{a<b}\min(M_{ab}, m) + 20`,
the ten `+2`'s of R1.1 being `v(1 + σ_a^{−1}σ_b^{−1})` and `R̃_5/∏(1 + σ_a^{−1}σ_b^{−1})` the unit (normalisation corrected 2026-10-04, later; the numbers were always these) — at every admissible five-point configuration, every singly antipodal one `(σ, −σ, f_1, f_2, f_3)` and every
double wall `(σ, −σ, σ', −σ', f)`, at every rung `m = 8, 16, 32, 64, 128`, coincident points allowed (`t2.py`: `40` samples per rung, the
wall values computed as the coefficient of `ε` resp. `εε'` by dual numbers through the construction, `wall_coefficient` in `rigid.py`;
every nonzero case gave exactly `20`, the zero cases are the dead terms). This is what the 2-adic and theorems lanes argued from the
proof of §4 — the Taylor argument only uses `σ_i = t(1 + δ_i)`, `v(δ_i) ≥ 4`, and the antipode has `δ' = −2 − δ` of the same valuation
— and what the Lucas lane called the gap of L14 ("`v(𝒮_5)` at antipodal configurations is not controlled"). It is controlled: **the only
way a wall coefficient fails is to vanish identically.**

---

## R4. The exact order at a degenerate rung: the rigidity theorem `[P]` and what the census says `[T]`

**R4.1 Theorem (leading coefficient at a degenerate rung).** Let `m ≥ 8` be a rung with `q_m ∈ \{1, 3\}`, `k_0 := (5 − q_m)/2 ∈ \{1, 2\}`,
`ζ = ζ_{2m}`, and write `G'' = (t^m + 1)^{e_m}Q_m`. Along `t = ζ(1 + ρ)`, `t^{m} + 1 = −mρ + O(ρ^2)` and `ε_s(t) = −d_sζ^{k_{i_s}}ρ + O(ρ^2)`
with `d_s = k_{l_s} − k_{i_s}`, `v_2(d_s) = \log_2 m`. Expanding R2.1 (or L14.1) at the merged point:
> `e_m ≥ k_0`, and the coefficient of `ρ^{k_0}` is **`𝒱_1 = −Σ_s d_sζ^{k_{i_s}}·∏_{j≠s}(−c_{i_j}^2)·A_s(ζ)` for `q_m = 3`, `𝒱_2 = Σ_{s<j} d_sd_jζ^{k_{i_s}+k_{i_j}}·∏_{j'≠s,j}(−c^2)·Ã_{sj}(ζ)` for `q_m = 1`**
(the diagonal terms `ε_s^2∂_s^2Φ` vanish for `q_m = 1`: merging the other `r` pairs leaves `Φ_3 ≡ 0` in `σ_{l_s}`). Hence
> **`e_m = k_0 ⟺ 𝒱_{k_0} ≠ 0`, and then `v_m(Q_m(ζ)) = v_m(𝒱_{k_0}) − k_0\,m\log_2 m`; a sufficient condition is that among the live terms the
> explicit valuation `v_m(A_s)` (resp. `v_m(Ã_{sj})`) has a unique minimum, and then `v_m(Q_m(ζ)) = \min_s v_m(A_s) + 8(r−1)`** (resp. with `Ã`),
all `d_s/m` being odd and all `c_{i}` of valuation `4`. If every term is dead, `𝒱_{k_0} = 0` and `e_m > k_0`.
This is the rigidity at a rung: *the collision multiplicity is the merge count's `k_0` unless two walls are at the same explicit distance
and their units cancel.* The quantity that decides is, for `q_m = 3`, the sum `Σ_f\min(M_{fP_s}, m)` of the rungs at which the pair `P_s`
separates from the three free points; for `q_m = 1`, `2\min(M_{P_sP_j}, m) + \min(M_{fP_s}, m) + \min(M_{fP_j}, m)`.

**R4.2 Census** `[T]` (`census.py`, `analyse.py`; the full `32`-gon, `1792 + 1024` configurations; `66` configurations at `64` with
`n_1 = 7` — the six of §68/L8/L9 and `60` random — `20` with `n_1 = 9`; `20` at `128`; every rung `8 ≤ m ≤ n`). Per degenerate rung-row,
by the type of the minimum among live terms:

| type | rows | `e_m = k_0` | `v_m(Q) = \min + 8(r−1)` | `v_m(Q) >` |
|---|---|---|---|---|
| unique minimum, `m ≥ 16` | `1792 + 23 + 22 + 6 + 4 + 10 + 4 = 1861` | all | all | — |
| unique minimum, `m = 8` | `1` | all | all | — |
| tie, `m ≥ 16` | `1024 + 21 + 9 + 10 + 2 + 2 = 1068` | all | — | all (`≥` is the law: the harness's random sample has one nine-point configuration at rung `16` with equality) |
| tie, `m = 8` | `5 + 1 + 1 + 1 = 8` | `7` | — | `7` |
| all terms dead | `1792 + 1024 + 50 + 7 + 18 + 16 + 3 = 2910` | none: `e_m − k_0 ∈ \{1, 2\}` | — | — |

So: **a unique explicit minimum gives the order and the cofactor valuation exactly, at every rung including `8`; a tie never cancels
the leading coefficient at any rung `≥ 16` (and once at `8`, one nine-point configuration), it can only raise the cofactor valuation;
the order exceeds `k_0` only when every explicit term is dead,** i.e. when the reduced configuration has a class of three or more
points at the rung (reduced multisets `[1]` from `(3,2)` or `(2,1)`-type classes, `[2,1]`, `[1,1,1]` with a triple class), and then by
`1` or `2`. The exact-zero law `e_m > 0 ⟺ q_m ≤ 3` (§68.4) holds on every row (`q_m ≥ 5 ⟹ e_m = 0` on all `2816 + 237` non-degenerate rows,
reduced configurations with coincident points included).

**R4.3 What the census does not settle** `[C]`. Why a tie never cancels for `m ≥ 16`: the tied terms are `d_s∏_{j≠s}(−c^2)A_s` with the same
valuation and different units, and their sum keeps the valuation iff the units do not add to `0` modulo `π_m`; with `d_s/m` odd and
`c_{i_j}^2/c_{i_s}^2` a unit times `π^0`, the residue of each term is a product of the residues of its pair factors `(σ_a + σ_b)/π^{\min(M,m)}` —
a Boolean quantity of the configuration modulo `2m` that I have not reduced to a formula. The all-dead case: the next order's
coefficient contains both explicit repeated-index terms and the double-wall Hessian of `Φ_7` (R6), and `e_m − k_0 ∈ \{1, 2\}` is measured only;
by class profile `(a_x, b_x)` at the rung it is `2` when the surviving point is alone in its class (`((2,2),(1,0))`, `((3,3),(1,0))`, `((4,2),(1,0))`:
`260/260`) and `1` when it shares a class with merged pairs (`((2,1),(1,1))`, `((2,1),(2,0))`, `((3,1),(2,1))`, `((3,2),…)`, `((2,1),(2,1),(1,0))`
at rung `16`: `1606/1606`), with `((2,2),(2,1))` giving `1` on `1054` rows and `2` on `2` `[M]`.

**R4.4 The parity rule for ties** `[P]`/`[T]`. The residue field of `K_m = ℚ(ζ_{2m})` at `2` is `𝔽_2`, so every element of valuation `V`
has residue `1` after division by `π_m^V`: **a tie of `j` minimal explicit terms keeps the valuation iff `j` is odd; for `j` even the leading
coefficient is strictly deeper than the minimum.** This is the whole first digit of R4.3: the "units" cannot be chosen, they are all `1`.
`[T]` every tie in the census is a two-term tie and raised the cofactor valuation (`1057` rows at rung `16`, `11` at `32`, `7` at `8`); the one
equality case, `[41,109,117,101,29,21,69,65,17]` at rung `16`, is a three-term tie (`56, 56, 56`), as the rule requires. `[M]` How far an even tie sinks (every even tie of the census, rungs `≥ 16`, `1077` rows): when a third live term sits `g` above the tie
with `g = 8`, the excess `v_m(Q) − \min − 8(r−1)` is exactly `g` on `1044/1044` rows — the sunk pair hands the valuation to the next explicit
wall (Lemma 9.2 again), so the second digit is not even visible; when the gap is `≥ 40` or there is no third term, the excess is a genuine
second-digit quantity, `16` on `9` rows (all with the two tied pairs separated at rung `16`), and `16, 24, 32, 40, 48, 56` scattered on
`17` rows with the tied pairs separated at rung `8` — no function of the ultrametric alone. What the rule does
not say is how much deeper an even tie goes — that is the second digit, the Boolean function of the configuration modulo `2m` of R4.3 — and
in particular whether it can go to infinity (it did once, at rung `8`, never at `m ≥ 16`).

---

## R5. The five-point bounds at every rung: the certificate against its deepest degeneration `[T]`/`[D]`

By R2.1 the explicit term of every ordering is `Φ(C_{r−1})`, of valuation `V_S = Σ_{a<b∈S}\min(M_{ab}, m) + 20 + 8(r−1)` for the five-point
subset `S` kept. On every non-degenerate rung (`q_m ≥ 5`, the merged pairs taken out exactly, `S` running over the five-point subsets
of the reduced configuration) the census gives
> **`\min_S V_S ≤ v_m\big(Φ_{q_m}(\text{reduced})\big) + 8p_m ≤ \max_S V_S`** on every row below the horizon (`2816` at `32`; `11 + 15 + 35 + 1 + 4 + 14 + 2 + 5 + 16 + 20 = 123` at `64`/`128`),
> and at the horizon on every configuration **except exactly the two near-certificates** of L9.1 (`[−63,−59,−55,−47,−31,−27,49]`: `v = 212`,
> `\max_S V_S = 188`; `[−63,−59,−55,−31,−27,−15,17]`: `v = 196`, `\max = 188`), which exceed the upper bound.
At horizon `32` the upper bound is an equality for all `2816` configurations (`v = 108 = \max_S V_S` for every seven-point one).
`[D]` The reading: *the certificate of an admissible configuration is never deeper than its deepest five-point degeneration times the
deep-hole factors of the discarded pairs — except when it has an attached root at the horizon,* which is what a near-certificate is
(L9.1: a block of `64` roots on the horizon circle, or `96` beyond it). So the bound `v ≤ \max_S V_S` is the quantitative form of
"no attached root at the horizon", a horizon-free statement in the ultrametric alone; and since it fails exactly on the near-certificates,
**the attached roots are exactly the excess of the certificate over its explicit degenerations**, i.e. the non-explicit terms of R2.1
cancelling the explicit one — the double-wall Hessian again. The lower bound `v ≥ \min_S V_S` held on every row.

**R5.1 The failing fold, all lifts** `[T]` (`fold.py`, the `128` lifts `k_i + 64ℓ_i` of the fold `\{1, 17, 33, 49, 5, 37, 9\}` of Γ3/L9.1, one
Galois representative of the `1024`; `\max_S V_S = 188` for every lift). Exactly `64` lifts have `v = w_0` — all with `v = 164 ≤ 188` — and
exactly `64` have `v ≠ w_0`, **every one of them with `v > 188`**: `(v, w_0) = (196, 212)` on `16`, `(196, 220)` on `8`, `(196, 228)` on `4`,
`(196, 244)` on `2`, `(196, 252)` on `2`, `(212, 196)` on `16`, `(220, 196)` on `8`, `(228, 196)` on `8`. So on this family
> **`v > \max_S V_S ⟺ v ≠ w_0`:** a configuration exceeds its deepest five-point degeneration exactly when it has roots on or beyond the horizon circle.
The near-certificates with `v < w_0` (a block beyond the horizon, L9.1) are also above the five-point bound, so the bound detects the
*presence* of horizon roots, not their side of the circle.

**R5.2 The whole `64`-gon** `[T]` (Galois lane, Γ13.5, on its exhaustive orbit census: `45,760` orbits, all `1,464,320` seven-pair configurations;
their run used the constant `36`, i.e. `8(r−1)` with `r = 3`, so their margins are shifted by `8` from the ones below, which use `28`). On the
`45,728` passing orbits (`v = w_0`) the bound holds everywhere, with margin `\max_S V_S − v ∈ \{0, 8, 16, 24, 32, 40, 48, 56, 64\}` on
`5216, 2944, 2624, 9472, 640, 14592, 1024, 3072, 6144` orbits — equality on `5216`. On the `32` failing orbits `\max_S V_S = 188` and every
lift exceeds it (`v ∈ \{196, 212, 220, 228\}`). So on the entire `64`-gon
> **`v(G''(ζ_{128})) > \max_S V_S ⟺ v ≠ w_0`,** and `\min_S V_S ≤ v ≤ \max_S V_S` on all `1,463,296` configurations with `v = w_0`.
The crude all-pairs bound `v ≤ Σ_{\text{all pairs}}M + 20` also holds there, and the five-point bound is sharper by `8` to `72`.

---

## R6. One order beyond: the first datum that is not five-point `[P]`/`[D]`

At a degenerate rung with `q_m = 3` the coefficient of `ρ^2` is `Σ_s d_s^2(\cdots)∂_s^2Φ + Σ_{s<j}d_sd_j(\cdots)∂_s∂_jΦ`; the diagonal
terms reduce to `Φ_5` (`∂_s^2Φ_5(i_s, ·, f)` at the wall `= 2∂_σ[∏_{9}(σ_a+σ_b)R̃_5]`, explicit), the mixed terms to the **double-wall Hessian of
`Φ_7`** at `(i_s, −i_s, i_j, −i_j, f_1, f_2, f_3)` — seven points, two walls, no further merge possible. Likewise at `q_m = 1` the `ρ^3`
coefficient has explicit repeated-index terms and a triple-wall datum of `Φ_7`. So **rigidity reaches exactly one order past the merge
rule at every rung: the leading order is five-point and explicit (R4.1), the next is the Hessian of `Φ_7` between two walls.** The attached
roots at a rung (L8.2(ii): no attached root iff `v(𝒱_{k_0+j}) ≥ v(𝒱_{k_0}) − j\,v_m(ρ\text{-radius})`) and the excess of R5 at the horizon are
properties of that Hessian; this is the same object the 2-adic lane (§94, "the expansion about the degenerate shadow") and the Galois lane
(Γ11.3) locate the anomaly in, now with everything below it made explicit.

---

**R6.1 The wall value of `R̃_5`, exactly** `[P]` (`r5spec.py`, `r5recover.py`, `R5wall_poly.json`: recovered as a four-variable Laurent
polynomial from one specialisation `σ_i = t^{101^i}`, all exponents `≡ 1 \pmod 4`, unique balanced-base-`101` decomposition). Centred by
its middle monomial, `R̃_5(σ_1, −σ_1, σ_3, σ_4, σ_5)` has **`94` terms with coefficients in `\{±1, ±2\}` (`88` odd), exponents of `σ_1` in
`\{−4, −2, 0, 2, 4\}` and of each free point in `[−2, 2]`**; it is symmetric in the free points, even in `σ_1` (invariant under `σ_1 ↦ −σ_1`,
the whole pair flipped), **anti-symmetric under the total inversion `σ ↦ σ^{−1}`**, and *not* invariant under `σ_1 ↦ σ_1^{−1}` alone — so it
is **not** a function of the pair through `c_1 = σ_1^2 + σ_1^{−2}` only (the theorems lane's guess): it involves `σ_1^2 − σ_1^{−2}` as well, the
quarter-turn-odd datum of the pair. At the coincident configuration (all five points at `x`) it is
> `R̃_5(x, −x, x, x, x) = x^{−6}(x^4 − 1)(c_x + 2)(c_x − 18)`, `c_x = x^4 + x^{−4}`,
of valuation `4 + 4 + 8 = 16` at a root of unity — below the `20` of every admissible or antipodal point, as `𝒮(x,…,x) = (x^4−1)^3(x^8 − 62x^4 + 1)`
of §4 is in its normalisation. The second digit of a tie (R4.3) is the difference of two such values at `(i_1, −i_1, f)` and `(i_2, −i_2, f)`;
with the polynomial in hand that is a finite computation not yet done. (Specialisation facts asserted in the harness: `74` terms at
`k = (101; 37, 61, 89)`, coefficient histogram `\{±1: 29, ±2: 7, ±3: 1\}`, `σ_1 ↦ −σ_1` invariance.)

**R6.2 Handoff (2026-10-04, end of session).** Pending: the per-rung analysis of the Galois lane's `5216` equality orbits (`eqrun.py` → `eq64.json`,
then `analyse.py eq64.json`; prediction: unique or odd explicit minimum at every degenerate rung, no even tie without a third wall `8` above).
Next: (i) the second digit of an even tie from R6.1, i.e. `v_m` of `d_1c_{i_2}^2A_1 − d_2c_{i_1}^2A_2` beyond the minimum as a function of the
configuration modulo `2m`; (ii) the five-point upper bound R5 as a theorem — by R2.1 it is `v(Σ_{s<r}ε_s∏(−c^2)Δ_s) ≥ V_S` for the maximising `S`,
a statement about the point derivative `Δ_s` of a seven-point certificate; (iii) the theorems lane's Θ14 receded-face steps are the same two
items in the face language. The user's thesis (rung series, `0` when summed `2`-adically, exact collision count when truncated at the prize
prime, PNT in progressions for the statistics) should organise (i)–(ii): write every rung count as a term of `Σ_m m·(\cdot)`.

## R7. Status

- Proved: R1 (collision data in the ultrametric, the `⌊f(n_1)/r⌋` bound on degenerate rungs), R2.1–R2.2 (the exact telescoping and the
  rigorous inequality), R3.1 (every leading wall coefficient is a five-point datum with explicit valuation), R4.1 (the leading
  coefficient at a degenerate rung; `e_m = k_0` under a unique explicit minimum, with the cofactor valuation), R4.4 (an odd tie keeps the
  valuation, an even tie sinks: the residue field is `𝔽_2`).
- Computed: R3.2 (`v(R̃_5) = 20` at antipodal and double-wall configurations, rungs `8`–`128`), R6.1 (the wall polynomial, exact), R4.2 (the census: unique ⟹ exact, tie ⟹
  no cancellation at `m ≥ 16`, excess only when every term is dead), R5 (the five-point bounds, with the near-certificates as the only
  exceptions), R2.3 (L14.2 fails as stated; counterexample at `n_1 = 5`).
- Not proved: how deep an even tie sinks and why never to infinity at `m ≥ 16` (R4.3), the excess in the all-dead case, the five-point upper bound (R5) as a theorem — which would
  be (Core₂) with a number — and anything about the double-wall Hessian (R6). **Nothing here bounds anything at the prize parameters.
  The prize is not proved.**
