# HANDOFF — THE RS PROXIMITY-GAP PRIZE TRACK

*Written at commit `3fd21ca`. This is the orientation document for anyone picking up the attack on
the Ethereum Foundation prize (eprint 2026-680, Arnon–Boneh–Fenzi). It supersedes no note; it points
at all of them. Everything below is either **[P]** proved, **[M]** machine-verified, or explicitly
flagged open.*

---

## 0. READ THIS FIRST — environment hazard

**The local working tree of this container is SHARED with an unrelated concurrent research process**
(the long-running "code crystal" physics program, commits tagged `R1`…`R300+`). At least once it
reset the local checkout backward and overwrote `notes/` with its own files, which made every
`ORCH_*.md` in this track invisible to a filesystem read and caused one agent to conclude, honestly
but wrongly, that this entire track had never been written.

**The repository itself was never damaged — `origin/main` is authoritative and complete.** Read the
notes with `git show origin/main:notes/ORCH_....md`, not with `cat`/`Read`, unless you have first
confirmed local `HEAD` matches `origin/main`. Do not `checkout`/`reset`/`pull` in the shared tree
without checking who else is live in it. This handoff was committed via plumbing
(`hash-object` → `update-index` with a private `GIT_INDEX_FILE` → `commit-tree` → `push`) precisely
to avoid touching it.

## 1. THE PROBLEM AND THE CANDIDATE

`𝒞 = RS[𝔽, ℒ, k]`, `ℒ` a smooth 2-power multiplicative coset, `ρ = k/n ∈ {1/2, 1/4, 1/8, 1/16}`,
`k ≤ 2^40`, `|𝔽| < 2^256`, `ε* = 2^{−128}`. Two grand challenges: the **list** challenge (largest
`δ*` with `|Λ(𝒞^{≡m}, δ*)| ≤ ε*|𝔽|`, a field-proportional budget) and the **MCA** challenge
(largest `δ*` with `ε_mca(𝒞, δ*) ≤ ε*`, an absolute budget). Both are two-sided: a construction
*and* a bound. Flagship instance `n = 2^20`, `k = 2^19`, budget `ε*|𝔽| = 2^{128}` as `|𝔽| → 2^{256}`.

> **THE CANDIDATE: `δ* = 520191/2^{20} = 1/2 − 1/256 − 1/n`** (agreement `≥ 528385 = 129g+1`,
> `g = 4096`). It sits one lattice step below the rung-256 shell. The MCA candidate lands on the
> **same lattice point** at `|𝔽| → 2^{256}` (`⌊δ_mca·n⌋ = 520191`, verified).

Quantization convention is the paper's own (their Remark 4.2): `δ*` lives on `n^{−1}ℤ`, which is why
a single lattice step is the whole game.

## 2. WHAT IS PROVED

### 2a. Construction side — closed and sharp

**THE PRODUCT-PIN THEOREM** (`ORCH_the_product_pin.md`). For `f = αx^{s−1} + βx^{ρs}` on `μ_s`, the
list at radius `1−ρ−1/s` is **exactly** `C(s, ρs+1)/s`. Agreement sets correspond to complements `B`
with `|B| = b = (1−ρ)s − 1` (always odd) and a **pinned product** `∏B = (−1)^{b+1}β/α`. The pin is a
condition in the **group** `μ_s`, not the field — which is why it is free rather than Lam–Leung
rigid, and why the count is exact and `q`-invariant. Level-exact, and it lifts along `x ↦ x^g` to
every rung. **[P]**, verified to the unit at 12 fields; ladder `u = 8 → 7`, `16 → 715`,
`32 → 17,678,835`.

This theorem **refuted the program's own previously banked `δ* = 0.49609375`** (the list there is
`≥ 2^{243.66}`, far over budget) and produced the candidate in §1.

### 2b. Upper-half machinery

| result | statement | note |
|---|---|---|
| **Tower theorem** | `Φ_{2^κ}(z) = z^{u/2}+1` forces any vanishing integer relation among `u`-th roots of unity to satisfy `x_i = x_{i+u/2}`. Hence equal-sum subsets differ by **antipodal pairs**; the sum pin **is** the fold; pairs ↔ `μ_{u/2}` via `{γ,−γ} ↦ γ²`; the product pin descends to the product pin; a character computation gives **exact** equidistribution (the obstruction needs a 2-power `d ∣ P₁`, and `P₁ = u/4+1` is odd). **Level-2 at rung `u` = the level-1 shell at rung `u/2`, `C(u/2, u/4−1)/(u/2)`, attained on `ψ`-lifts.** | `ORCH_the_tower_theorem.md` |
| **Dyadic level law** | Lifts have `λ^A(z) = λ^S(z²)` — locator supported on **even indices only** — so level-`j` conditions decimate to level-`j/2` at rung `u/2`. A lift needs `j` even; iterating, **lifted strata survive iff `j = 2^m`**, and level `2^m` at rung `u` = shell at rung `u/2^m`. All other levels empty. | `ORCH_the_dyadic_level_law.md` |
| **Level ladder (Thm 8)** | One antipodal cap covers every level `j ≥ 2` at once: `≤ C(128,63) = 2^{124.15}` at the prize rung. Closes joint `J2` in char 0. | `ORCH_the_level_ladder_closes.md` |
| **Spread theorem** | `Λ(c) ≤ N(c) ≤ spread(c)·C(u,b)/u` for syndromes with a live endpoint; bounds **all** agreement levels simultaneously. `2^{123.13} < 2^{128}` at `u = 128`. Endpoint hypothesis proved **necessary**. | `ORCH_the_spread_theorem.md` |
| **Support compression** | Any linear code, any `m`, `δ < δ_min`: `\|Λ(𝒞,δ)\| ≤ ε*\|𝔽\| ⟹ \|Λ(𝒞^{≡m},δ)\| ≤ ε*\|𝔽\|`. **Interleaving is free** below `δ_min`; supersedes the paper's Lemma 2.10 there, answering their §7 tightness question in this regime. | `ORCH_the_two_obligations.md` Thm 1 |
| **Norm ledger A + B** | (A) At `ρ=1/2`, `b = 2^{κ−1}−1` is all-ones, so `C(b,j)` odd ∀`j` (Lucas) and `σ_j(B) ≠ 0` in char 0 via `ℤ[ζ] → 𝔽₂`. (B) `Z_j(p) ≤ C(u,b)·log₂C(b,j)/log₂p` via the Galois-invariant integer `P_j = ∏_B σ_j(B)`. Closes the exceptional-prime channel at `ρ=1/2`, 5.1–6.1 bits margin. | `ORCH_the_norm_ledger_discharge.md` |
| **1-sparse vanishing** | The 1-sparse family is empty in char 0 at **every** level and rung, because `maxgap(2^κ − j) = j` exactly (binary submask identity) and Theorem A forbids the surviving `σ`. Retroactively reclassifies the program's first level-1 record (`672 = 16·42`) as 100% arithmetic accident. | `ORCH_the_one_sparse_vanishing.md` |
| **Pin hierarchy (Thm 13)** | Product pin beats sum pin by `2^{120.49}` at `u=256`, because at level 1 `a = b = u/2−1` is **odd** so no support is fully paired. **The product pin is the unique level-1 family over budget** (`+115.66` bits) — the sum pin sits `4.83` bits **under**. | `ORCH_the_pin_hierarchy.md` |
| **Interior lifting (Thm 18)** | Interior 2-sparse syndromes are lifted too. Parity law: the minor `σ_iσ_{k+1} = σ_{i+1}σ_k` is satisfied by every lift iff `i ≡ k (mod 2)`. Interior values are base-rung symmetric-function-ratio fibres — and the **product pin is simply the ratio with the largest fibre**, so boundary dominance is *computed*, not assumed. | `ORCH_the_interior_is_lifted.md`, `ORCH_the_interior_core_is_char_zero.md` |
| **Accident structure** | Floor: every mod-`p` accident has defect weight `m ≥ p^{4/u}` (Parseval + AM-GM on `\|Norm(V(ζ))\|`), so accidents vanish once `p > a^{u/4}`. Quantum: an accident of weight `m` carries exactly `C(u/2−m, (a−m)/2)` supports. Torus-stable (units preserve divisibility) ⟹ `μ_u`-orbits; **two quanta per orbit** via the coset lemma. Retrodicts the measured evaporation *and its granularity*. | `ORCH_the_sparsity_floor.md`, `ORCH_the_accidents_are_orbits.md`, `ORCH_two_quanta_per_orbit.md` |
| **Line dichotomy (MCA)** | For `\|S\| ≥ k+1`, `γ ↦ (f₁+γf₂)\|_S mod 𝒞\|_S` is **affine** ⟹ either the pair jointly agrees on `S` (never a witness) or **at most one** `γ` works. Bad `γ`s inject into agreement sets: `ε_mca·\|𝔽\| ≤ #{line agreement sets}`, **losslessly, at `δ*` itself**. | `ORCH_the_line_dichotomy.md` |
| **Lemma 9** | Supports ≠ words. Evaluation syndrome: `N = C(u−1,a−1) = 3003` supports vs `Λ = 1` word. **Every level count in this program must be a word count.** | `ORCH_the_floor_is_reached.md` |

### 2c. The ledger at the candidate radius

| what sits at `δ*` | size | status |
|---|---|---|
| level-1 product pin, rung 256 | `2^{243.66}` | **excluded by the `1/n` step — this defines `δ*`** |
| level-1 sum pin, rung 256 | `≤ 2^{123.17}` | under by 4.83 bits **[P]** |
| level-2 at rung 256 (= rung-128 shell) | `2^{117.15}` | under by 10.85 bits **[P]** |
| levels `4, 8, 16, 32, 64` | `2^{54.62} … 1` | under by ≥ 73 bits **[P]** |
| every non-power-of-2 level | `0` | **[P]** char 0 |
| accidents, per class | `≤ 2^{111.18}` at `\|𝔽\|=2^{147}` | below the char-0 floor **[P]** |
| accidents, class count | heuristic `2^{93.80}` | **OPEN** |
| non-aligned sector, top scale | annealed `2^{−371}` | **OPEN** |

## 3. WHAT REMAINS OPEN — updated (see §3′ for the arc that moved items 1 and 2)

1. **`ω_m`, the accident orbit count.** Bound `#{v ∈ {0,±1}^{u/2} : ‖v‖₀ = m ≥ p^{4/u}, 𝔭 ∣ V_v(ζ)}`
   up to `μ_u`-orbits. **Still open — now triangulated as the genuine crux.** Confined to a proved
   weight window `[p^{4/u}, a] = [16, 126]` at the prize (`ORCH_the_count_window.md`, Thm 40). Reached
   from three independent frames, all landing on **thin-subgroup equidistribution**: the accident-norm
   character sum (Katz Mellin), the Johnson/second-moment route, and horocycle-flow equidistribution
   on the Bruhat–Tits tree (`ORCH_the_bochner_overdispersion.md`). Geometric tools (RIP/JL/coherence/
   Nyquist) proved off-axis — perfect over ℂ (`μ = 0` exactly), blind to the mod-`p` reduction where
   accidents live (`ORCH_the_sampling_reading.md`). The count is overdispersed (`Var/mean ≈ 50`), so
   the large sieve is blunted; the sharpest control is the deterministic window. **Height/valuation
   still short by ~110 bits even with the sharp norm** (`ORCH_the_sparse_recovery_axis.md`).
2. **Maximality — the `i−k=2` family is CLOSED at every rung (Thm 41–42).** The interior minor
   `W_{i,k}` with `i−k=2` vanishes only on antipodal lifts, for all `a`, proved: **Theorem 41** (the
   odd-index valuation dichotomy `v_λ(σ_j) = s` for `j ≡ 1 mod 4`, `> s` for `j ≡ 3 mod 4`, by
   Galois + Newton induction) gives `v_λ(σ_j) ≠ v_λ(σ_{j+2})`, which is exactly the ultrametric
   separation that kills every `i−k=2` cell. Odd-difference cells empty by the parity law (Thm 19).
   Verified `u=16,32,64`. See `ORCH_the_valuation_ladder.md`, `ORCH_the_interior_closes.md`. **This
   closes open item 2 as the handoff stated it** ("localized to one quadratic, the interior minor
   `σ_iσ_{k+1}=σ_{i+1}σ_k`"). **Remaining maximality residual (a larger, separate object):** the
   `i−k ≥ 4` even cells are genuinely *dirty* (non-lift solutions exist, measured), so the full
   maximality-over-all-syndromes question includes those strata and the defect structure — not closed.
3. **`N_line` (MCA).** The reduction is lossless but supplies no bound. Requirement, cashed against
   the tower theorem: **at most `2^{10.85}` of the `|𝔽|` points on any line may carry a nonempty
   `δ*`-list.** Heuristically `≪ 1` (annealed `2^{−371}` per point); worst case open. Note the paper's
   own route (their Thm 5.1, `[GCXK25]`) carries a square-root loss sending `δ* = 0.4961 → 0.2901`,
   **below even the Johnson radius `0.2929`** — it proves nothing at `δ*`, which is why the lossless
   reduction was worth having.
4. **The non-aligned sector at top scale.** The general RS list-decoding problem at `δ* = 0.496`,
   beyond Johnson by `1.7×`. This is the paper's own Table 1 gap. **Why our machinery cannot reach
   it, proved:** the fold-deficiency identity `F ≥ u − t` is vacuous unless `u > t`; at the flagship
   (`t = 520191`) that holds only at `g = 2`, where it yields `F ≥ 4097` of `524288` — no constraint
   at all.

**Bottom line: lower half proved and sharp; upper half proved for the aligned/structured sectors and
open for the general one. Neither challenge is closed.** The two challenges are genuinely linked —
candidates coincide, and Theorem 15 ties MCA to a list count losslessly — but that is a tighter
relationship, not a joint solution, and it must not be reported as one.

## 3′. THE RECENT ARC — Theorems 19–40 and the instrument (added after 15 rounds past `3fd21ca`)

**Maximality program (Thms 19–37), notes `ORCH_the_minor_locus` → `ORCH_the_separation_theorem`:**
- **Thm 19 (parity law):** interior minor `W_{i,k} ≠ 0` for *every* subset when `i ≢ k (mod 2)`, via
  the mod-2 map `φ: ℤ[ζ]→𝔽₂`, `ζ↦1`. The program's first *total* obstruction.
- **Thm 24 (radial):** `v_λ(ζ^i−1) = 2^{v₂(i)}` — λ-depth *is* shell depth; the fold tower's `v₂`
  shells and the λ-adic filtration are one structure.
- **Thm 25 (Galois cell):** `W_{2,0}=0 ⟺ σ_1 = 0` or `σ_1 ∈ μ_u`, via `p_3 = τ_3(σ_1)` and
  `ord_u(3)=u/4`. Closes `(2,0)` at every rung.
- **Thm 28–29 (descent):** `∏(1+αt)=Π(t²)C(t)`; defect-2 subsets excluded from every `i−k=2` cell,
  every rung, because the descended Hankel minor is an odd-difference cell killed by parity.
- **Thm 34–35 (submask inversion):** `v_λ(σ_1(S)) = min{m : N_m(S) odd}`, `N_m` = superset-zeta
  transform; `N_m ≡ 0 ∀m<u/2 ⟺ S` antipodally closed (Möbius over the Boolean lattice).
- **Thm 36 (separation):** for `a ≡ 6 (mod 8)`, `v_λ(σ_3) > v_λ(σ_1)` while `v_λ(σ_2)=v_λ(σ_4)=0`, so
  `W_{3,1} ≠ 0` — because `p_3` and `3σ_1σ_2` share a λ-layer and `1+1=0` over `𝔽₂`. Closes `(3,1)`.
  **`a = 126 ≡ 6 (mod 8)`**, so it applies at the prize. **Maximality complete at `a=6`.**
- **Thm 37 (extremal law):** `v_λ(σ_1(S_m)) = (u/2)(1−1/m)` for the half-subgroup `S_m`, the maximum;
  Cor 35.1's ceiling `u/2−1` is attained. Sum-pin depth is *exponential* in κ (minor depth is
  quadratic — so the minor's shallowness is internal cancellation, not σ-depth).

**The instrument (`ORCH_the_bitmask_instrument`):** `v_λ(σ_1)` = a `κ`-pass XOR butterfly (the RM/ANF
transform), `O(u log u)` bit ops, no ring arithmetic. **Evaluated at the flagship rung `u=2^20` in
18 ms** — first object in the program computed there. Scope: `σ_1` only (Thm 35 fails for `j≥2`;
subset sums wrap). `experiments/bitmask_instrument.py`, `flagship_run.py`.

**Binary/coding reading (`ORCH_the_binary_reading`, `ORCH_the_distance_theorem`):**
- Pin family = **Graham–Sloane constant-weight code** `{B : Σi ≡ c (mod u)}`, min distance 4, perfect
  hash `I(B;h)=log₂u`. **Thm 39 (distance):** distinct list elements meet in `≤k−1` points, so the
  shell-list has distance `2(t−k+1)` (=4 at the shell). Proved — but `δ*` is *super-Johnson*
  (`t<√(nk)`), so the packing bound is vacuous; the arithmetic (tower) count beats the best distance-4
  packing by exactly `log₂(u/(u−b+1))=0.978` bits, certifying the arithmetic is combinatorially optimal.
- **Carry principle:** `v₂(C)=#carries` (Kummer); one carry costs `u/2` λ-layers, and the minor window
  is pre-carry — which is *why* the whole program reduced to `𝔽₂` submask combinatorics.

**`ω_m` triangulation (items above) — three independent frames, one wall.** Geometric/sampling tools
(RIP/JL/coherence `μ=0`/Nyquist) are *perfect over ℂ and blind to the mod-`p` reduction* where
accidents live. The count is overdispersed (`Var/mean≈50`), so the large sieve is blunted; sharpest
control is the deterministic window `[16,126]`. Constructive reading (B) — the field `p` is a free
parameter — is the live target, via the window not the second moment.

**Instrument-state addendum:** accident/count experiments **must** run at a 2-power rung; `u=12` is
degenerate (`deg Φ_12 = 4 < u/2`, structural half-vectors mask accidents). Use `u=16, 32`.

## 4. DEAD ENDS — do not re-run

- **Valuation/height on the accident term at the prize rung** — 190.5 bits short (§3.1). Proved unavailable, not merely unsuccessful.
- **The rank-deficiency reformulation of maximality** ("largest family of `a`-subsets whose locator vectors span a codim-`≥j` subspace") — **too lossy**: its answer is `≥ C(u,a)/2` because it counts supports, not words. Banked as a negative so the route is not re-opened.
- **The paper's Thm 5.1 route to MCA at `δ*`** — sqrt loss lands below Johnson.
- **Concentration conversions of the annealed first moment** — all refuted earlier in the program.
- **Stem/`W₂` confinement as a generic tool** — refuted (200/200 random).
- **Raw `PAIRS ≤ MISSES`** — refuted; only the level-exact form survives (10/10, untested at scale).

## 5. INSTRUMENT STATE AND LIMITS

- Evaluator: meet-in-the-middle (`nw_mitm`) with a table-free prime field path (`PrimeCtx`), plus a
  direct `L2` scanner for `u=16` (whole `8008`-subset space is enumerable without MITM).
- **Hard ceiling `q < 5.6×10^6` at `u = 32`** — beyond it the float64 exactness assertion fails.
  Going higher needs exact-integer or multi-modular arithmetic.
- `_N_w` filters on the **densest** window condition when `reorder=True` (the leading-condition
  default degenerates for 1-sparse and dense syndromes and explodes the survivor set). This is
  **not** a general speedup: `≥12×` on degenerate syndromes, `1.03–1.07×` elsewhere.
- Coverage limit at `u=32`: structured families only, one projective class each. Interior maxima
  there are **lower bounds, not maxima**.
- **Standing data convention: report the error-weight split alongside every nonzero count.** Supports
  and words were conflated twice in this program; the split makes it visible on the first line of
  output, and it caught a hidden stratum the round after it was introduced.

## 6. OWNED CORRECTIONS — the honest record

Kept because they are load-bearing for trusting the rest. The refuted-by-us list: the program's
banked `δ*`; my saturation-deficit prediction (both directions); raw `PAIRS ≤ MISSES` (my
specification error); `W₂` confinement; my "interior is empty" prediction. The arithmetic/bookkeeping
list: a factor-`u` overcharge in the conflict audit; the `F`-dichotomy scale-degeneracy, which
withdrew "residue (ii)" as posed and demoted it to the general problem; "one quantum per orbit" wrong
by exactly two; **supports-vs-words conflated twice, the second time after I had proved Lemma 9
myself and written the instruction forbidding it**; and an unverified timing estimate I amplified
into three notes.

Every one was caught by a measurement or by an agent refusing to report a number, not by
re-derivation. That is the mechanism to preserve.

## 7. WHERE THINGS LIVE

`notes/DIGEST_the_prize_paper.md` (self-contained digest of 2026-680 with the challenge statements),
then the `ORCH_*.md` chain in the order of §2b, then `EXPT_*.md` for the measurement notes and
`experiments/*.py` for the scripts. `notes/ORCH_the_validation.md` maps our results onto the paper's
own definitions clause by clause. Corpus ledger: MCP server `proxigap-corpus` (794 pre-existing
claims from the unrelated physics track; a curator sweep to register this track was in flight at
handoff — check `search_claims` for "tower theorem" before assuming it is or is not registered).

Co-Authored-By: Claude Fable 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01AJBzVHK7TMssF72dAqD5cq
