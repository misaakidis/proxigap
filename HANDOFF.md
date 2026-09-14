# HANDOFF — 2026-08-13

> ## ⚠ STALE — 2026-08-13. Do not use as the current state.
>
> This handoff **predates the (O1)–(O6) scoreboard entirely** and speaks a vocabulary
> ("the strip `(δ_B, r_E)`", "arithmetic transversality") that no later document uses. It
> caused a wrong answer in a session on 2026-09-11. Its history is still worth reading; its
> *status claims* are not.
>
> **Current reading order:** `PRIZE_GRAPH.md` (the scoreboard, reading rule "a later statement
> always wins") → `notes/HANDOFF_NS1003_20260907.md` (the operative lane handoff) → the live
> ledgers `STATE.md`, `THE_GENERAL_CHAIN.md`, `THE_BOOLEAN_CHART.md` → the round note
> `notes/PRIZE_PROOF_NS1003_20260907.md`.
>
> **Two corrections that post-date everything below**, both in
> `notes/AUDIT_COMPLETE_CHAIN_SCOPE_20260911.md` and `THE_OCTAVE_CHAIN.md`:
> `THE_COMPLETE_CHAIN.md`'s "two hypotheses" headline is scoped to cyclotomic lines; and
> `THE_REDUCTION.md` (2026-08-16) is stale for the same reason this file is.

State of the attack on the Ethereum Foundation **Proximity Prize** (ePrint 2026/680), repo
`misaakidis/proxigap`, branch `main`. Written for a successor picking this up cold. Supersedes
the 2026-08-12 handoff in full.

---

## 0. One-paragraph state

The prize asks for the largest `δ*` with `ε_mca(RS[𝔽,ℒ,k], δ*) ≤ 2^{−128}`, two-sidedly, for
smooth `ℒ = μ_n` (`n = 2^{20}`), `ρ ∈ {1/2,1/4,1/8,1/16}`, `|𝔽| < 2^{256}`. **The program's
answer: `δ* = min(r_E, δ_rung)` — the δ-curve sandwich.** The whole problem is one monoid
homomorphism (the moment map `Φ_h`; Newton's identities are its logarithm): the **attack side is
closed** — the crystal staircase `L(δ)` (an explicit, `n`-free, fold-invariant family) is a proven
lower bound on `q·ε_mca` at every radius, at all four rates, for all but `2^{−20}` of admissible
fields — so `δ* = r_E − Θ̃(1/n)` (the old community headline) is **false below rate 1/2**; the
ceiling is the rung at `ρ ≤ 1/4` and `r_E` at `ρ = 1/2`, which sits *on* the crystal–gas phase
boundary to 16 grid steps. The **bound side** is closed at the two flanks: by the height mechanism
(Theorems B/B′) for `δ ≤ δ_B ≈ 0.463/0.714/0.841/0.905` (model case), and — in proof-shape — by
the Fourier mechanism above `r_E`. **The open problem is the strip `(δ_B, r_E)`, width ≈ 0.033 at
every rate**, where a two-mechanism no-go is now computed: Fourier has an additive error floor
`exp(n^{1−o(1)}) ≫` the budget `exp(88)`, and the height bite is scale-invariant under the fold.
The remaining mathematics is one **arithmetic transversality principle** — *away from their
common ramification at 2, the multiplicative and additive structures of `𝔽_p` meet generically* —
whose ramified side is fully computed (Theorems A, V, W) and whose split side is the open strip.
**The newest structural fact** (2026-08-13, `AG_KNOTS_GRIDS_ULTRAMETRIC`): the open half is exactly
*counting torsion points of `μ_n` on a codimension-`h` subvariety `V^{gap} ⊂ 𝔾_m^j`* — Laurent's
theorem in char 0 (and Theorem A **is** that theorem for `V^{gap}`, computed exactly), unlikely
intersections in char `p`. That identification names a **third mechanism, Stepanov's method**,
which is neither Fourier nor height and therefore not covered by the no-go. The literature brief
has since been **executed** (`LITREVIEW_20260813_stepanov_novelty.md`): nothing exists past
curves/codimension 1, so the third mechanism must be a new theorem; and the **tower round**
(`TOWER_MASSGAP_20260813.md`) proved the gap diagonalizes along the fold tower (Theorem T), the
per-level **asymmetry mass gap** (Theorem S: every non-crystal solution carries `≥ p^{2h/n}`
antisymmetric mass at each asymmetric level, pointwise, every field), and the exact symmetric
recursion — reducing the census to asymmetric-at-top counts at a single generic scale.

## 1. Read in this order

**The current picture (start here):**

| # | file | what it is |
|---|---|---|
| 1 | `LANDING.md` | Neutral community picture; verbatim definitions/theorems; no repo research. |
| 2 | `notes/CLASSIFICATION_and_geometry_20260813.md` | **The fundamental question**, the geometry (fat point at 2, contact at ∞, the family `Spec ℤ[x]/(x^n−1)`), and Theorem W (the `v₂`-minima classification). |
| 3 | `notes/DELTA_SANDWICH_20260813.md` | **The sandwich frame**: crystal staircase (proven, `n`-free) vs gas curve; the phase table; the `r' = ρN+1` pin; the unconditional sub-capacity attacks. |
| 4 | `notes/TRANSVERSALITY_attack_20260813.md` | **The current front**: the provability phase map, the two-mechanism no-go, the measured Fourier floor, the hybrid ledger. |
| 4b | `notes/TOWER_MASSGAP_20260813.md` | **Newest structure theorems**: Theorem T (gap diagonalizes along the fold tower by `v₂(frequency)`), U″ (Newton floor `\|S\| ≥ h+1` on the asymmetric part), **Theorem S (asymmetry mass gap `‖d_ℓ‖₂² ≥ p^{2h/n}`, every level, every field, pointwise)**, and the exact symmetric recursion `N(n,h) = N(n/2,⌊h/2⌋) + N_asym`. Zero violations, four forced-symmetry predictions confirmed. |
| 4c | `notes/SUMMARY_elementary_chain_20260813.md` (+ its note map) | The parallel session's elementary chain: T1→gcd→U′→G→mixed cell; two candidate finishes killed; the Padé/Hankel form of the one-chord cell. |
| 4d | `notes/LITREVIEW_20260813_stepanov_novelty.md` | **The executed literature brief**: Stepanov real at `h=1` (Garcia–Voloch/HBK, not Vyugin–Shkredov); **nothing past curves/codim 1 exists**; char-`p` ZP is conjectural (Leitner); **novelty of (a)+(b) confirmed absent** from CS25/KKH/BCH⁺25/BCI⁺20 (both versions); "BCI⁺20 Lemma 3" = BCH⁺25 Lemma 6.1, J. ACM has no such lemma. |
| 5 | `notes/AG_KNOTS_GRIDS_ULTRAMETRIC_20260813.md` | **Where the problem lives in mathematics**: S-B″ = torsion points on `V^{gap} ⊂ 𝔾_m^j` (Laurent in char 0, unlikely intersections in char `p`) — and with it the **third mechanism (Stepanov)** that evades the no-go; the ultrametric dictionary (crystal = clopen, V/W tropical, level equipartition). |
| 6 | `notes/UNIFICATION_moment_map_20260813.md` | One object (moment map; Newton = log), one principle (certificates = places of the product formula), one threshold (pigeonhole), one gap (first vs second moment over places). |

**The chain that got here (read as needed):**

| # | file | contribution |
|---|---|---|
| 7 | `notes/PRIZE_SYSTEMATIZATION_20260812.md` | N1–N4 normalizations; field-size phase diagram; the TUBE chain. |
| 8 | `notes/DERIVATION_the_best_bound_20260812.md` | ⚠ has a supersession banner — read it first. The tagged derivation; Johnson floor by a new elementary route. |
| 9 | `notes/STEP_char0_rigidity_proved_20260812.md` | Theorem A (crystal classification) + A′; the char-`p` gap isolated. |
| 10 | `notes/STEP_SB_is_KKH_lemma1_20260812.md` | The map `Ψ`; KKH Lemma 1 = its injectivity; second moment priced and closed. |
| 11 | `notes/THEOREM_B_norm_descent_20260812.md` | Theorem B (Galois/norm descent, sharp); **the coset ladder** and its `2.008×` deficit law. |
| 12 | `notes/L2_gamma_distinctness_20260812.md` | ⚠ banner — its shortfalls were artefacts. Theorem C (count bad *fields*). |
| 13 | `notes/SBpp_gap_divisors_20260812.md` | S-B″ corrected statement; `r_E` = pure counting threshold (10⁻¹⁶); D1–D4. |
| 14 | `notes/SBpp_minimal_count_20260812.md` | Theorem B′ (one-line resultant, sharp in weight); R2–R5; the measured threshold law; **Conjecture MW** (binary min distance of `𝒟_h` is `M`). |
| 15 | `notes/BRAINSTORM_five_lenses_20260813.md` | Five-lens convergence: finite-field VMVT; BGK; the dilation-averaging correction. |
| 16 | `notes/PFREE_universal_discriminant_20260813.md` | The universal discriminant `d_i(A)`; Conjecture R (crystal at the ramified prime); the arithmetic incidence divisor `𝒯` (the better tube). |
| 17 | `notes/V2_iterated_fold_law_20260813.md` | **Theorem V**: `v₂(d₁(A)) = ord_{x=1}(P_A mod 2)` — the ramified fibre computed. |
| — | `refs/REFS_THE_LANDSCAPE.md` + digests (incl. `DIGEST_gs99…`, `DIGEST_glstw…`) | Sources; the `ε ↔ h/n` dictionary; convention warnings. |
| — | `notes/LIT_RESEARCH_PROMPT_20260813.md` | **Next action #1, ready to hand off.** Self-contained brief for a literature agent: the Stepanov/unlikely-intersections fetch, the [CS25]/[KKH26] novelty check, then circulants, equidistribution, pattern theorems, RM. |
| — | `notes/LIT_RESEARCH_PROMPT_SMOOTH_DOMAIN_20260908.md` | **Ready to hand off (2026-09-08).** Self-contained brief for a literature agent on the *arithmetic of the smooth domain*: which properties of `μ_{2^m}` / `ℤ[ζ_{2^m}]` the `(K1)` programme (NS1003 §51–§58) has not used — prime-power uncertainty and vanishing coefficients (is the keystone already in the literature?), exact `2`-adic valuations (Stickelberger, Ax–Katz/McEliece, `q`-binomial supercongruences for the `Q`-law), the cyclotomic `ℤ_2`-tower (Coleman's norm operator, Iwasawa at `2`, cyclotomic units), `𝔽_2[ℤ/2^a]` and `ℤ_4`-negacyclic codes, zero-sum counting over `ℤ/2^m`, cyclic sieving — plus a broad scan of how smooth domains are used in lattice crypto, STARKs, quantum synthesis, sequences, signal processing, physics and combinatorics, deliverable a property map. |
| — | `notes/LITREVIEW_20260908_smooth_domain.md` | **The answer to that brief (2026-09-08), run.** Six scanners + one in-session sweep. Headlines: `(K1)`/`(K1_p)` are **not** in the literature (that literature studies Fourier *minors*, a two-index object; `e_j(T)` is one-index); **§54's Frobenius identity IS Coleman's norm operator** at `p=2` (Coates–Sujatha Prop. 2.2.3), though Coleman's interpolation theorem does not apply to non-units; §58's law is **not** an Iwasawa `μ,λ,ν`; every divisibility theorem in range is a **floor**, and `(T4)` needs a ceiling. Delvaux–Van Barel obtained in full (`refs/lit/delvaux_vanbarel_2006_rank_deficient_fourier.txt`). Detail in `notes/litreview_20260908/`; twelve citation corrections in §5. |
| — | `notes/LITREVIEW_20260908_smooth_domain_broad.md` | The broad sweep, outside the brief: our vanishing condition **is** cyclotomic divisibility of a subset-sum mask, the object of the integer-tiling literature (Coven–Meyerowitz, primary); a **new rung** follows — vanishing at `r` levels of the fold tower forces `2^r \mid \binom{|T|}{j}` (`experiments/ns1003aa_tiling_corollary.py`, PASS); design-of-experiments aberration theory and its complementary-design identities; and a fence — `ℤ[ζ_{2^m}]` is not `ℤ[G]`-free (wild ramification), so Galois averaging cannot stay `2`-integral. |

## 2. The proof chain, with honest status

Setup: `ℒ = μ_n ⊂ 𝔽_p^×`, `𝒞 = RS[𝔽_p,ℒ,k]`, `h = j − k`, `r_E = H_q^{−1}(1−ρ)`,
`Φ_h(A) = (p₁(A),…,p_h(A))` the moment map, budget `ε*q = 2^{b−128}`.

| step | statement | status |
|---|---|---|
| **T1** | line safety ⟺ few binary vectors in the gap code per `γ`-fibre (tube = augmented list) | **PROVEN** |
| **N=log** | agreement sets = zero-sum subsets of the moment curve; Newton = truncated logarithm | **PROVEN**, verified exactly |
| **A** | char-0 kernel = the crystal (`∏_{μ_M}(1−azt) = 1−a^M t^M`); count `C(n/M, j/M)` | **PROVEN** (one line, any `n`, any window) |
| **B/B′** | `p^h \| Res(P_A, x^n−1)`, `\|Res\| ≤ s^{n/2}` ⟹ char-0 structure or `h·b ≤ (n/2)log₂s` | **PROVEN, sharp** (AM–GM attained) |
| **C** | ≤ `\|D\|·ν` bad fields per family (count fields, not norms) | **PROVEN**; closed L2 |
| **L1** | the coset ladder: exact list `C(N, ρN+1)` at rung `δ_N = 1−ρ−1/N`, **no correlated agreement**, `r' = ρN+1` pinned | **PROVEN** |
| **L2** | `γ`-distinctness at every rate: `N ≤ 64` unconditional (every admissible field), `N = 128` for `b > 192`, beyond: all but `2^{−20}` of fields | **PROVEN** |
| **SANDWICH (lower)** | `L(δ) ≤ q·ε_mca(δ)` at every `δ` — the crystal staircase stands to the ceiling | **PROVEN** (mod L2 field caveat) |
| **SANDWICH (upper)** | `q·ε_mca(δ) ≤ poly·(L(δ)+A(δ)+1)` | **OPEN** = S-B″ = transversality |
| **R** | `r_E` **is exactly** where `C(n,j)/p^h` crosses 1 | **PROVEN** (10⁻¹⁶) |
| **D1–D4, R2–R5** | min-weight, decomposition, reconstruction, Schur form; `m ≤ n·m₀/(h+1)`; no weight-`(h+1)` solutions at the prize | **PROVEN**, characteristic-free |
| **V** | `v₂(d₁(A)) = ord_{x=1}(P_A mod 2)` — contact order with the char-2 fat point | **PROVEN**, 0 mismatches (exhaustive n=16, sampled n=32) |
| **W** | classification of achievable `v₂` minima: anchored-run congruences + `min support = 2^{popcount(v)}` | **PROVEN**, 0 mismatches (all cells m=4, 71k checks m=5) |
| **AG** | S-B″ = **torsion points of `μ_n` on `V^{gap} ⊂ 𝔾_m^j`** (codim `h`); char 0 = Laurent/Manin–Mumford, and **Theorem A *is* Laurent for `V^{gap}`, computed exactly**; char `p` = unlikely intersections / finite-field Zilber–Pink | **IDENTIFICATION** (exact; unlocks the third mechanism) |
| **CLOPEN** | crystal = the clopen sets of the 2-adic ultrametric on `μ_{2^b}`; Theorems V/W are the tropical (unique-minimum) half; fold-balance = tree-profile equidistribution | **PROVEN** (restatement, exact) |
| **EQUIPART** | `N(1−ζ^d) = 2^{n/ord}`, hence `Σ_{i≠j} v₂(ω^i−ω^j) = n·b = v₂(disc(x^n−1))`, **each fold level contributing exactly `n`** | **PROVEN**, verified exactly (n = 16, 32) |
| **T** | the gap **diagonalizes along the fold tower**: `p_k(A)=0, k≤h` ⟺ per level `ℓ`, odd `k ≤ h/2^ℓ`: odd moments of the difference vector `d_ℓ` vanish (`v₂(k)=ℓ` conditions constrain `d_ℓ` alone); char-0 per-level rigidity is one line (`deg E < deg Φ_m`) | **PROVEN**, 0 mismatches (all 65 535 masks) |
| **U″** | asymmetric part `S = A\(−A)` has ALL odd power sums ≤ `h` vanishing (not just `e₁`); Newton ⟹ `\|S\| = 0` or `\|S\| ≥ h+1` (`= h+1` only for `h` even) | **PROVEN**; tight at `(17, h=2)` |
| **S** | **asymmetry mass gap**: `d_ℓ = 0` or `‖d_ℓ‖₂² ≥ p^{4⌈h_ℓ/2⌉/m} ≈ p^{2h/n}` — every level, every field, pointwise (integrality + Parseval/AM–GM on the odd Galois package) | **PROVEN**; 4 forced-symmetry predictions confirmed |
| **RECUR** | `N(n,j,h) = [j even]·N(n/2,j/2,⌊h/2⌋) + N_asym`; census telescopes to asymmetric-at-top counts across scales | **PROVEN**, verified exactly every cell |
| **Conjecture MW** | binary minimum distance of `𝒟_h` is `M` (not `h+1`) | **MEASURED 32/32**, open (route: RM tower) |
| **Threshold law** | accidentals ⟺ `h·log₂p < n(1−1/M)` | **MEASURED 4/4**, open |
| **Conjecture R** | structure = ramification at 2; gas = split equidistribution | structural half **PROVEN** (V+W); gas half open |

**Ceiling = `min(r_E, rung)` [PROVEN, mod the L2 field caveat]. Floor = flanks proven; the strip
`(δ_B, r_E)` open.** ⚠ Naming: **Theorem W** (v₂ classification) ≠ **Conjecture MW** (binary min
distance) — the letters collided historically; keep them distinct.

## 3. The single open problem — arithmetic transversality on the strip

> **The strip** (`notes/data_transversality_regimes.txt`): at `n = 2^{20}, b = 255`:
> | `ρ` | `δ_B` (height flank) | `r_E` (Fourier flank) | width | grid steps |
> |---|---|---|---|---|
> | 1/2 | 0.46296 | 0.49608 | 0.03312 | 34 724 |
> | 1/4 | 0.71433 | 0.74680 | 0.03247 | 34 047 |
> | 1/8 | 0.84099 | 0.87284 | 0.03186 | 33 407 |
> | 1/16 | 0.90494 | 0.93616 | 0.03122 | 32 732 |

**The no-go (computed, `TRANSVERSALITY_attack` §2):** the Fourier mechanism carries an additive
error floor `≳ exp(n^{1−o(1)})` (measured emerging already at `n = 32`: the max `t≠0` term grows
`200 → 963 → 17 181` as `p` grows while the main term shrinks) against a budget of `exp(88)`; the
height mechanism's bite `h·b > (n/2)log₂s` is scale-invariant under the fold (both sides halve),
so descent alone cannot move `δ_B`. **A proof on the strip must be a genuine hybrid.** The named
target: the **fold-balance lemma** — Fourier control showing solutions have balanced deep folds
(`‖ε^{(ℓ)}‖² ≤ poly·s/2^ℓ`), which would let B′ bite at depth `ℓ` with `log s_ℓ = log s − ℓ`
instead of `+2ℓ` (the entry-growth ledger is the obstruction bookkeeping).

**The escape from the no-go (`AG_KNOTS_GRIDS_ULTRAMETRIC` §1):** the no-go is a no-go *for the two
mechanisms we have*. The AG identification names a **third** — **Stepanov's method** (auxiliary
polynomials with high-order vanishing, exploiting `x^{|H|} = 1`), which is neither Fourier nor
height: its savings are polynomial in `|H|`, it works mod `p`, and it carries **no archimedean
budget and no additive-error floor**, so neither leg of the no-go applies. It already has proven,
pointwise, unconditional small-subgroup instances at our lowest Vinogradov cell (subgroup additive
energy; linear equations in subgroups). The research question the prize poses in this language:
extend Stepanov from curves / single equations to the codimension-`h` complete intersection
`V^{gap}`, with the fold self-similarity as the auxiliary structure no generic variety has.

Equivalent forms of the open statement (pick your dialect): pigeonhole-sharpness of `Φ_h` modulo
the crystal; `m₀ = O(1)` minimal zero-sums through a point; flatness of the incidence divisor `𝒯`
away from 2 up to annealed transversality; no large prime concentrating in the universal
discriminant `Δ_{n,j,h}` beyond annealed; finite-field VMVT for `μ_n`; BGK cancellation of
`G(t)` off crystal directions in the large-deviation regime.

## 4. Next actions, in priority order

**Ordering changed twice on 2026-08-13.** The literature prompt was executed by the parallel
session (`LITREVIEW_20260813_stepanov_novelty.md`): **novelty of the ceiling results is
confirmed** (absent from CS25/KKH/BCH⁺25/BCI⁺20, both versions), and **no third mechanism exists
off the shelf** — every Stepanov-type theorem stops at curves / single equations / one variable;
char-`p` Zilber–Pink is conjectural. So the third mechanism must be a **new theorem**, and the
tower round (`TOWER_MASSGAP`) produced its sharpest posed form.

1. **The Dobrowolski-shaped level attack** (`TOWER_MASSGAP` §5): a level condition is exactly
   *"`E ∈ ℤ[x]`, `deg E < m/2`, height ≤ `2^ℓ`, `E(w^k) ≡ 0 (mod p)` at the `⌈h_ℓ/2⌉` odd
   powers `w^k`"* — one variable, one polynomial, vanishing points constrained by `x^m = 1`.
   Attempt a Stepanov/Dobrowolski hybrid there (auxiliary polynomial exploiting the subgroup
   relation among the vanishing points, targeting a *count* of such `E` below the box bound).
   This is strictly cleaner than the `Q_d + f` cell of `SUMMARY_elementary_chain` §8.
2. **Exploit the mass gap + recursion for counting.** Every non-crystal solution = symmetric
   tower down to a first asymmetric level carrying a heavy set `S` (`|S| ≥ max(h_ℓ+1, ½p^{2h/n})`,
   odd power sums vanishing). Count heavy-`S` configurations: the odd-gap problem at forced-large
   support, where D3-type determinacy and the GV/HBK curve bounds have the most room. The
   coupling (symmetric part solves the even-gap problem *sourced by* `fold(S)`) is the remaining
   identity — quantify the source's crystal-direction mass.
3. **The hybrid: prove the fold-balance lemma.** The route the no-go leaves open *within* the two
   known mechanisms. Precise want: for all but an annealed-small fraction of level-0 solutions,
   `‖ε^{(ℓ)}‖² ≤ poly(n)·s/2^ℓ` for `ℓ` up to `≈ log(δn) − 2H₂(δ)` — then re-run Theorem B′ at
   depth `ℓ` and recompute `δ_B`. Restated in tower language: typical towers have per-level
   difference supports near the annealed profile (Theorem S bounds them *below*; balance bounds
   them *above*).
4. **Exhaustive `n = 24`** test of the threshold law (`accidental ⟺ h·log₂p < n(1−1/M)`) — the
   cheapest decisive experiment on the strip's true shape. (Note `n = 24` is not a 2-power; the
   tower results T/U″/S apply verbatim only to the 2-part of the fold; use as an off-family probe.)
5. **Conjecture MW via the Reed–Muller tower** (self-contained coding theory; the most likely
   near-term full theorem; it is the factor-two making `C(128,64) = 2^{124}` fit the budget).
6. **The Kesten pattern-theorem round** (`AG_KNOTS_GRIDS_ULTRAMETRIC` §2): prerequisites are
   verified (the solution set is a monoid under disjoint union, D2; crystal pairs `{a, a+n/2}` are
   an always-insertable local pattern). Target: *minimal solutions have a strictly smaller growth
   rate* — a soft form of `m₀ = O(1)`. Expectations bounded: pattern theorems give rate
   separation, not `O(1)`.
7. ~~Fetch the circulant-determinant literature; the J. ACM version of BCI⁺20~~ — **done by the
   lit review**: Newman/Kaiblinger constrain value sets, not fixed-`p` multiplicity statistics
   (the wanted statement is not in the literature); J. ACM BCI⁺20 has **no Lemma 3** — the
   attributed lemma is BCH⁺25 Lemma 6.1. Both items closed.
8. **The cofactor case** (`deg f₁ > |A|`) — needed for any genuine *list-decoding* statement on
   the smooth domain (the ladder is mca-only), and it explains the measured 132 optimum.
9. **Close FLAG L** (`DERIVATION` §2.2): the degenerate incidence term at rates 1/8, 1/16.

## 5. Running / incomplete at handoff time

- Nothing running. `experiments/transversality_regimes.py` was re-run in full this round so that
  `notes/data_transversality_regimes.txt` carries the **corrected** reading (the first run's
  trailing prose was the pre-registered guess that the data refuted); the numbers were unchanged.
  Everything is committed and pushed through this handoff's commit.

## 6. Hazards, and corrections already earned (do not re-make these)

1. **`gcd` modulo `Aut(𝒞,ℒ)`** — the reversal `T(f)(x) = x^{k−1}f(1/x)`; use
   `Cell.fiber_gcd_mod_aut`.
2. **The fiber tube is not `C(s,r)`** — `γ` absorbs `e₁`.
3. **"BCI⁺20 Lemma 3" does not exist in ePrint 2020/654** — KKH's own numbering; proof pointer is
   BCH⁺25 §6.
4. **Two "capacities"** — `δ_min ≈ 1−ρ` vs `r_E`; the answer lives on the distinction — and now a
   **third**: the rung `δ_N`. Ceiling = `min(r_E, rung)`.
5. **Off-by-one conventions** — BCI⁺20 `k` = degree; ABF26/CS25 `k` = dimension. Repo uses ABF26.
6. **[CS25] Conjectures 2/5 have a printed typo** (`δ` both sides).
7. **The `r' = ρN+1` pin** — the single-free-`γ` crystal attack exists only AT rungs; do not
   interpolate between rungs without the (unverified) nested-coset construction.
8. **Superseded notes carry banners** — `DERIVATION` §0 and `L2_gamma_distinctness` header. Read
   banners before quoting numbers. The second moment is *spent* (blind to the zero fibre); the
   dilation-averaging lever is *void* (automorphism fixes the crystal).
9. **Concurrent sessions have reset local `main` mid-turn — twice.** Recovery: branch a backup at
   your stray commit, `git reset --hard origin/main`, checkout your files from the backup,
   re-commit. **Always `git fetch && git rev-parse HEAD origin/main` immediately before
   committing.**
10. **Name collision:** Theorem W (v₂-minima classification) vs Conjecture MW (binary min
    distance). Distinct statements.
11. **High-`v₂(p−1)` primes are maximally accidental — Theorem C's exceptional set is not
    uniform.** Measured (`data_ag_grids_ultrametric.txt`): the addition grid's additive energy
    plateaus at exactly `n² − 2n` above trivial for every prime *except* the Fermat prime
    `p = 65537`, which spikes (1344 vs 960 at `n = 32`; 11 648 vs 3968 at `n = 64`). There
    `p − 1 = 2^{16}`: the whole multiplicative group is a 2-tower, the crystal floods the field.
    **Consequence: never read an "all but `2^{−20}` of fields" statement as covering a *specific*
    field of large `v₂(p−1)`** — the bad set concentrates there. Any prize-scale claim naming a
    concrete `p` must check `v₂(p−1)` separately.

## 7. Standing instructions from the principal

- **No subagents** without explicit permission; **never Fable** for subagents.
- **Don't poll** background jobs — one blocking wait (or a background waiter), report when done.
- Commit and push to `main` each round; keep the tree clean at end of turn.
- The handoff freeze (2026-08-13, several rounds) is **lifted** as of this commit.

## 8. The numbers (`n = 2^{20}`, `b = 255`, budget `2^{127}`)

| `ρ` | Johnson | `δ_B` (height flank) | rung `δ_{N*}` | `r_E` | **ceiling** | phase | window |
|---|---|---|---|---|---|---|---|
| 1/2 | 0.29289 | 0.46296 | 0.4960938 (`N*`=256) | **0.4960786** | 0.4960786 | GAS | 0.03312 |
| 1/4 | 0.50000 | 0.71433 | **0.7460938** (256) | 0.7467988 | 0.7460938 | CRYSTAL | 0.03247 |
| 1/8 | 0.64645 | 0.84099 | **0.8710938** (256) | 0.8728448 | 0.8710938 | CRYSTAL | 0.03186 |
| 1/16 | 0.75000 | 0.90494 | **0.9355469** (512) | 0.9361568 | 0.9355469 | CRYSTAL | 0.03122 |

Closed form on the crystal branch (`n`-free): `δ* = 1 − ρ − 1/N*`, `N*` = first power of two with
`C(N, ρN+1) > 2^{b−128}` (≈ `(b−128)/H₂(ρ)` rounded up dyadically). The ladder's deficit is
`b/(b−128) = 2.008×` Elias's at every rate. `ρ = 1/2` sits ON the crystal–gas phase boundary:
its two crossings differ by `n/(255·256) ≈ 16` grid steps (`b = 255` vs `N* = 256`). Minimum
support for `v₂ = v` is `2^{popcount(v)}` (Theorem W); the ramified prime carries `≤ 2^{n/2−1}`
of the universal discriminant (Theorem V).
