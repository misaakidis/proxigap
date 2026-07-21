# Audit: the norm-per-rung sharpening — PROMOTED TO [THM], with corrected constants and a corrected prize-box corollary

*2026-07-21, adversarial audit agent (dispatched jointly against `norm_per_rung_and_orbit_slices.md` §2,
the inherited §8 rung step of `heights_and_the_window.md`, and the challenge-box stake of
`scratchpad/680_quantifier.md`). Every derivation below redone from scratch; numerics in
`experiments/audit_norm_rung_independent.py` (new, this audit; norm computed as `Res(Φ_n, f_D)` via
sympy, independent of `norm_rung_check.py`'s ring arithmetic). Verdict: **PROMOTE**, two quantitative
corrections to the dispatching documents, no load-bearing error found.*

---

## 1. The promoted theorem

> **[THM] (large-p rigidity, norm-per-rung form).** Let `n = 2^v`, `1 ≤ w < n`, `γ = w/n`, `p ≡ 1
> (mod n)` prime, `d₀` = least 2-power `> w`, `B = n/d₀`. For `M ≠ M' ⊆ μ_n`, `|M| = |M'| = m`,
> `E_w(M) = E_w(M') = z`, write `k = |M Δ M'| ≤ min(2m, n)`, `n_r = n/2^r`, `w_r = ⌊w/2^r⌋`,
> `k_r = k/2^r`. If
> ```
>     log₂ p  >  A_r := (n_r / (4⌈w_r/2⌉)) · (1 + log₂ k_r)
> ```
> for every `0 ≤ r ≤ ⌊log₂ w⌋` with `k_r ≥ 2`, then `f_D = 1_M − 1_{M'}` is constant on
> `μ_{d₀}`-cosets. Uniformizing over pairs (`K = min(2m,n)`, or `K = n` for full `m`-uniformity):
> every fibre is a single coset-exchange class of size exactly `C(t+u, t)`; `Λ_max` = the char-0
> value `≤ C(B, ⌊B/2⌋)` (`= Λ₀ = C(B, m/d₀)` when `d₀ | m`); the block-free stratum is
> `E_w`-injective. Uniform in `m` and `z`.
>
> **Uniform sufficient forms** (all [THM], this audit):
> 1. *unconditional:* `log₂ p > (3/(4γ))(1 + log₂ K)`;
> 2. *absorbed:* `log₂ p > (1/(2γ))(1 + log₂ K)` whenever `K ≤ w³/54` (the note's `K ≤ w²/8`
>    is valid but conservative — it implies `w³/54` for `w ≥ 7`; `w ≤ 6` checked numerically);
> 3. *exact:* for `w = 2^a` or `3·2^a` the per-rung max IS rung 0 `= (1/(2γ))(1+log₂K)` (w even).
>
> Versus §8/§9's `(4/γ)(1+½log₂K)`: factor ≈ 4 at large `K`.

**Proof chain as re-derived (audit points (i)–(iv) of `norm_per_rung` §2.5).**

- **Odd-class dichotomy [(i),(ii) — PASS].** `N := N_{ℚ(ζ_{n_r})/ℚ}(f(ζ_{n_r})) = ∏_{c odd} f(ζ^c)
  = Res(Φ_{n_r}, f) ∈ ℤ`. `N = 0 ⟺ Φ_{n_r} | f` (odd `c` ⟹ `ζ^c` primitive; minimal polynomial;
  Eisenstein irreducibility of `X^{n_r/2}+1`). Otherwise: *lower bound* — the odd window indices
  `j ∈ {1..w_r}` are `⌈w_r/2⌉` **distinct** elements of `(ℤ/n_r)^×` (odd, `< n_r`); each gives
  `v_𝔭(f(ζ^j)) ≥ 1` at the **same** split `𝔭` (`𝔭 = (p, ζ − g)` carried down the tower, `e = f = 1`
  so `v_p = v_𝔭` on `ℚ`); remaining conjugates are algebraic integers (`v ≥ 0`); so
  `v_p(N) ≥ ⌈w_r/2⌉`, no ramification double-count. *Upper bound* — `Σ_{j odd}|f(ζ^j)|² =
  (n_r/4)Σ_e(c_e − c_{e+n_r/2})²` (re-derived exactly; equals the full mass `n_r k_r` only for
  perfectly anti-aligned antipodes) `≤ n_r k_r`; AM–GM over the `n_r/2` odd factors:
  `|N| ≤ (2k_r)^{n_r/4}`. **Simplification over §8:** only primitive roots enter `N`, so the
  `Φ₁/Φ₂`-stripping of §9 item 1 never arises.
- **Rung step / descent [(iv) — PASS, re-derived independently of both prior passes].**
  `Φ_{n_r} | f ⟹ f(e+n_r/2) = f(e)` (deg `< n_r`, monic divisor); odd syndromes vanish in char 0;
  `S_{2j'}(f) = 2·S_{j'}(f̄)` with `2` invertible mod `p` — the collision hypothesis is
  **equivalent** to the descended one with `w_{r+1} = ⌊w_r/2⌋`, `k_{r+1} = k_r/2` **exactly**
  (support = antipodal pairs of equal values; odd `k_r` ⟹ no collision, a strengthening);
  `f̄ ≠ 0 ⟺ f ≠ 0`. Pullback telescopes: `f_D = f^{(r+1)}·(X^n−1)/(X^{n_{r+1}}−1)`; accumulated
  over all rungs `∏_{r ≤ r*}Φ_{n/2^r} = (X^n−1)/(X^B−1)` ⟹ `f_D` constant on classes mod `B` =
  `μ_{d₀}`-cosets. Nonzero class value `±1` = full coset in `M∖M'` or `M'∖M` ⟹ block-free pairs
  force `f_D = 0`. Endgame `C(t+u,t)` inherited from §9 item 8 (re-checked; `Λ_max = Λ₀` needs
  `d₀ | m`, else char-0 max — caveat carried forward).
- **Threshold accounting [(iii) — PASS with refinement].** Rungs with odd `w_r` and rungs with
  `2^r | w` have `A_r ≤` rung-0's headline; slack occurs **only** at even-`w_r` mid-rungs
  (`w mod 2^r ≠ 0`), coefficient ratio `< (w_r+1)/w_r ≤ 3/2` (worst `w_r = 2`), giving uniform
  form 1. Absorption of the slack by the `k_r`-decay: need `2k ≤ (w/(w_r+1))^{w_r+1}`; `u·log₂(w/u)`
  is concave, minimized at the endpoint `u = 3` (`w_r = 2`): `k ≤ w³/54` **[THM]**. **The §9 risk
  item (last rung) is discharged**: `n_{r*}/4 ≤ 1/(2γ)` with reduced `log₂k_{r*}` — the last rung
  can never bind; the binding slack rung is the mid-rung `w_r = 2` (`w` just below `3·2^r`).

## 2. Numeric record (all in `experiments/audit_norm_rung_independent.py`)

| check | result |
|---|---|
| conventions, 1760 block-free pairs, independent `Res(Φ_n, f_D)` implementation (cells of the note incl. `p_min` and the measured-death `p=97` empties) | **0 failures** on all four claims; `N=0 ⟺` antipodal symmetry exact; budget ratios 0.82–0.94 — the p_min gas runs at 82–94% of its norm budget [MEASURED, reproduces the note] |
| original `norm_rung_check.py` re-run | reproduces its recorded rows verbatim |
| **MITM `n=16, w=4, p=1153`** — in-phase for all `k ≤ 16` **only** under the sharpening (exact rung max `2^10 = 1024`; §8 needs `2^24`) | full `2^16` enumeration: **0 block-free collisions**; unique multi-fibre `{evens, odds}`, size `2 = C(2,1)` exactly; all collisions coset exchanges. A conclusion-biting **w = 4** in-phase cell (the §9 record's bite cells were both `w=2`). Limited power (truth collapses from `p ≈ 97`) — a consistency cell, honestly labeled |
| absorption sweep, `w ≤ 4096`, dense `k` | 0 violations of `w²/8` and of `w³/54`; empirical boundary ≈ `w³/54`, near-tight at `w = 3·2^r − 1` (e.g. `w=47`: `K_max = 2048` vs `w³/54 = 1923`); worst slack ratio **1.244** `< 3/2`; headline exactness at `w = 2^a, 3·2^a` confirmed |
| note's consistency-cell threshold | `n=16, w=4, K=12`: per-rung bits 9.17/7.17/2.58 ⟹ `p > 576` ✓ ("~578") |

## 3. External consistency against ePrint 2026/680 §3.2 (work item 3) — PASSES in full

| limitation | domain type | why it cannot bite the phase |
|---|---|---|
| Cor 3.8 (Elias volume) | any | super-constant only for `γ < H_q(δ)·stuff/log₂p`; in-phase `γ·log₂p ≥ 4 ≫ 1` — sub-constant with margin |
| Thm 3.9/3.10 (ST20; BDG24/AGL23) | any | **necessity, same direction**: `|Σ| ≥ 2^{α/η}` forced for `O(1)` lists — the theorem's `exp(Θ(1/γ))` field is the *forced shape*; surplus over necessity = the `(1+log₂k)` factor = exponent_race's log n gap, externally corroborated [DERIV] |
| Thm 3.11 (GLMRSW22), Thm 3.6 (AGL24) | random domains | not `μ_n` |
| Thm 3.12 (BKR06) | extension fields | paper's own scope note: inapplicable to prime fields |
| **Thm 3.13 (GHSZ02, "all sufficiently large p")** | **full `F_p`, `n = p`** | vanishing rate, `γ ~ p^{α−1}`; in-phase would need `~p^{1−α}` bits of `p` vs actual `log₂p` — outside by **both** domain type and `p`-vs-`n` scaling, at every `p` |
| Thm 3.14 (JH01) | `|L| = j+1` (can be smooth) | radius = 1 point at the distance-2 boundary ⟹ `w = m − k_RS = 0`: the zero-constraint degenerate corner, outside `w ≥ 1` |
| **Thm 3.15 (KKH26) + Table 1 row 4 ("large enough F")** | **smooth 2-power `μ_n`, valid at in-phase `p`** | `γ = Θ_c(1/log n)`, list `C(s,r) ≥ n^c` — **witnesses are unions of `μ_m`-cosets = exactly the theorem's coset-exchange classes**; the theorem's in-phase bound there is `≥ C(s,r)`; its `O(1)` is *at constant γ* — at `γ ~ 1/log n`, `Λ₀` itself is `n^{Θ(c)}`. **Sharp consistency: KKH realizes, from below, exactly the char-0 value the theorem pins from above.** Confirms the scope reading `Λ_max = Λ₀ (char-0 value)`, NOT `O(1)` uniform in `γ` |

## 4. The prize-box corollary — stands, with two corrections to `680_quantifier.md`

**Correction 1 (units conflation, the corpus's recurring failure mode by name):** the challenge's
`k ≤ 2^40` is the RS **dimension**; the theorem's `k` is `|MΔM'| ≤ min(2m, n)` — at `ρ = 1/16,
γ = 0.15`: `log₂K ≈ 42.8`, threshold ≈ **146 bits, not 137**. **Correction 2 (missing
constraint):** the list challenge demands `Λ ≤ 2^{−128}|F|`; summing fibres over agreement sizes,
`log₂p ≥ 128 + log₂(n·C(B,⌊B/2⌋)) ≈ 172–175 bits` — **binding above the phase threshold at
mid-strip**. Corrected table (`K = min(2m,n)`, exact rung max, both constraints):

| ρ | n | γ* | Johnson gap `√ρ−ρ` | strip | mid-strip need (bits) | margin to 256 |
|---|---|---|---|---|---|---|
| 1/2 | 2^41 | 0.0820 | 0.2071 | (0.082, 0.207) | 171.6 | **84.4** |
| 1/4 | 2^42 | 0.0828 | 0.2500 | (0.083, 0.250) | 172.6 | **83.4** |
| 1/8 | 2^43 | 0.0835 | 0.2286 | (0.084, 0.229) | 173.6 | **82.4** |
| 1/16 | 2^44 | 0.0844 | 0.1875 | (0.084, 0.188) | 174.6 | **81.4** |

All four strips nonempty against their own per-rate Johnson gaps (the dispatched "~119 bits of
margin" becomes **~81–84**; qualitative stake unchanged). In radius terms at `ρ = 1/2`: `δ` covered
up to `0.418` vs Johnson `0.293` (capacity `0.5`). Concrete witness field (constructed, sympy-prime):
`p = 671493303108171974259871708267970470422512963001·2^41 + 1` (`≈ 2^199.9`, `≡ 1 mod 2^41`);
similarly a `2^200`-scale `p ≡ 1 mod 2^44`. **Caveats:** the fibre↔codeword-list dictionary
(`w = m − k_RS`) and the interleaving transfer are [RECALLED corpus], not re-audited here; the
challenge also demands the matching attack side (largest `δ*`), which this theorem does not supply.

**Deployed table confirmed** (exact engine, ±0.001 vs the note): Goldilocks strips `(0.087, 0.207)`
at `n=2^10` … `(0.195, 0.207)` at `n=2^24` (`ρ=1/2` cap); BabyBear/KoalaBear only `n=2^10`
(`γ* ≈ 0.178`), empty from `n = 2^12`. Rate caveat: the 0.207 cap is `ρ=1/2`'s; other rates need
`γ* < √ρ−ρ` for that rate.

**Endpoint (failure mode confirmed, quantified):** at `γ = 1/log₂n` the threshold
`≈ ½log₂n(1+log₂n)` bits **exits the 2^256 box at `n = 2^23`** (253 bits at `2^22`, 990 at `2^44`).
The asymptotic (R★) endpoint is untouched — the theorem remains a `(γ,p)`-phase statement. One
wrinkle for the record: for `n ≤ 2^22` the box *contains* in-phase cells at `γ = 1/log₂n`
(bounded-`n` coverage of the endpoint scale only).

## 5. Filter and ROOT (HANDOFF §3b)

1. `γ → 1/log p`: fails as endpoint attack (phase recedes quasipoly — computed above); passes as
   `(γ,p)`-phase theorem. Same honest concession as §8.5.
2. No equidistribution anywhere: passes (𝔭-adic valuation vs archimedean norm; no character sums).
3. Beats Johnson at `B = 4`: in phase, radically — and now **inside the prize-declared box**, the
   first past-Johnson statement in the declared interest zone.
- ROOT: consumes `Φ_{2^s}`-irreducibility (full char-0 Galois rigidity, beyond the rank-1 shadow)
  at every rung, paired with archimedean smallness. Passes.

## 6. Ledger

| claim | status |
|---|---|
| odd-class dichotomy, both bounds | [THM] (re-derived; audit points i–ii closed) |
| rung step: descent equivalence, nonzero preservation, k-halving, pullback | [THM] (re-derived from scratch, independent of §7 and §9) |
| uniform threshold `(1/(2γ))(1+log₂K)` under `K ≤ w³/54`; `(3/(4γ))(1+log₂K)` unconditional | [THM] (this audit; note's `w²/8` valid-but-conservative) |
| headline exact at `w = 2^a, 3·2^a`; last rung never binds; binding slack rung is `w_r = 2` | [THM] + [MEASURED] |
| conventions on 1760 real pairs, independent implementation; 82–94% budget | [MEASURED, 0 failures] |
| MITM `p=1153` in-phase cell: 0 block-free, exact `C(t+u,t)` fibre | [MEASURED] |
| no 680-§3.2 limitation intersects the phase; KKH26 = the theorem's own coset-exchange classes | [VERIFIED at source (680.txt) + DERIV] |
| AGL23 necessity ⟹ exp(1/γ) field forced; surplus = one log n factor | [DERIV; α's ℓ-dependence untracked] |
| challenge-box strip, corrected margins 81–84 bits; witness primes | [MEASURED = computed; dictionary caveat RECALLED] |
| 680_quantifier.md margin figure (~119 bits) | **CORRECTED** (units conflation + missing ε*-budget line) |
| endpoint exits box at `n = 2^23`; asymptotic (R★) untouched | [MEASURED = computed] |

**Scope caveats carried forward:** numeric cells small (`n ≤ 32` for real-pair checks, `n = 16`
for the in-phase cell) — asymptotic content rests on the algebra; `Λ_max = Λ₀` literal only when
`d₀ | m`; `lit_sweep25` (Sinnott/Weber/Baker–Yu) prior-art skim still outstanding before
publication-grade novelty claims; `w = 2` played no evidentiary role in this audit's new cells.

**The programme question is unchanged** — and now externally bracketed: AGL23 says `Ω(1/γ)` bits
are necessary, this theorem gives `(1/(2γ))(1+log₂k)` sufficient; the distance is exactly the one
factor `log n` that `exponent_race.md` proved per-pair arguments cannot close. Find the collective
argument, or prove per-pair is all there is.