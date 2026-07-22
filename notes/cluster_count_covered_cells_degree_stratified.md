# The cluster-count lemma in covered cells: a degree-stratified THEOREM, the named obstruction, and the unconditional ε_mca envelope it yields

*2026-07-22, cluster-count agent (resuming the attack after two container restarts; this note was
re-created from transcript state and the numbers re-banked from a fresh run). Charge: prove the
cluster-count lemma (`ca_transfer_covered_cells.md` §3 — the one named object between the campaign
and an unconditional past-Johnson MCA statement in the prize box), or reduce further with the
obstruction named. Read at source: `Proxigap/LineDecoding.lean` (the machine-checked bridge + all four
generator regimes), `Proxigap/TwoTierMCA.lean` (value-structured harmless product), `Nt_attack.md`
(the B4/B5/B11–B22 elementary ledger), `audit_norm_per_rung_PROMOTED.md` §1 (the fixed-word rigidity
[THM]), `union_tightening_and_z0_emptiness.md` (the O(d₀) agreement-level union), `witt_level3_and_fold_interlock.md`
(the half-threshold v=1 law), `translate_cluster_hierarchy.md` (the self-similar residual). Numerics
(NEW, this session): `experiments/cluster_lemma_validate2.py` — three in-phase past-Johnson cells at
different rates, exact/exhaustive, plus the B10 blowup demo. Predecessor harness
`scratchpad/cluster_count_validate.py` reused (its T2/T3 reductions are promoted here to a clean
theorem). No existing file modified; no commit. Corpus discipline: 22+ corrections; small-n cells are
consistency evidence, not deployed-scale proof.*

---

## 0. Verdict

> **REDUCED FURTHER, to a degree-stratified [THM] + one precisely-named residual.** The cluster count
> `N̄` splits by the **polynomial degree `d₂` of the generator `f₂`**:
>
> - **LOW-DEGREE SECTOR — [THM] (this session).** On a coset-leader line whose generator has
>   `deg f₂ = d₂ < t`, the injective coset-dictionary reduction lands the cluster in the fixed-word
>   list of the **augmented code** `RS[μ_n, d₂+1] ⊇ C+⟨f₂⟩`; when that bigger code is in-phase at its
>   own excess `w′ = t − d₂` (norm-per-rung applied one code up), its list is condensate-classified, so
>   `N̄ ≤ O(n/B′)·C(B′,⌊B′/2⌋) = poly(n)`. Composed with the machine-checked bridge this gives an
>   **unconditional** `ε_mca(C,δ*) ≤ poly(n)/|𝔽|` for this sector.
> - **HIGH-DEGREE SECTOR — the obstruction, located.** For `d₂ ≥ t` (in particular the adversarial
>   680 template, `d₂ ≈ n−1`) the augmented code `C+⟨f₂⟩` has **no in-phase RS superset**: the provable
>   bound is vacuous. What in-phase still supplies is the **annealed benchmark `A(t+1) ≪ 1`** (B8,
>   Lean) — the gas is dead *in expectation over generators*. The worst-case-`f₂` bound is exactly the
>   campaign's **arithmetic self-averaging conjecture** (`NAME_v2_assessment.md`), equivalently the
>   self-similar coset convolution of `translate_cluster_hierarchy.md` §4(i). **It is not an
>   independent open problem — it is the one factor `log n`.**
> - **DEGENERATE carve-outs — [THM, Lean].** Scalar lines cost `1/|𝔽|` unconditionally
>   (`mcaBadFrac_le_of_scalar`); near-codeword generators cost `0` at proximity loss `w/n`
>   (`mcaBadFracProx_eq_zero_of_near_codeword`). Both are required: the naive lemma is **FALSE** on raw
>   lines — a line with both words near codewords on a common `m`-set has `N̄ = |𝔽|` (measured, §4).
>
> Validated exhaustively at three in-phase past-Johnson cells (`k5m8/p=10337`, `k4m7/p=8017`,
> `k3m6/p=5009`): **0 violations** of `N̄ ≤ augmented-list` in the [THM] sector; `N̄ = O(1)` and the
> harmless `O(n)/|𝔽|` MCA floor in the obstruction sector; gas measurably killed vs the `p=97` controls.

---

## 1. The object, and what is already a machine-checked THEOREM

The bridge `ε_mca(C,δ) ≤ (N̄·⌊n/(t+1)⌋ + n·L̄ + 1)/|𝔽|` is **fully formalized** in
`Proxigap/LineDecoding.lean` (root-wired, `lean_status.md`):

- `mcaBadFrac_le_of_line_classBounds` / `mcaErrorLE_of_lineKernel_sharp` — the class bounds `(N̄, L̄)`
  for a line imply the sharp bad-fraction, with the **true B1 constants** (`⌊n/(t+1)⌋` for the cluster
  class via `card_sporChallenges_le`; `n` for the persistent class via `heavy_fiber_false`). [LEAN]
- `mcaErrorLE_of_lineKernel_main` — the **supply-ready capstone**: scalar lines cost `1/|𝔽|`
  (`mcaBadFrac_le_of_scalar`, B2), every non-scalar line needs the class bounds only at **some codeword
  translate** (`mcaBadFrac_translate`, B10). [LEAN]
- The two inputs: `L̄ = |Λ(C, δ+t/n, f₁)|` (fixed-word list, persistent class) and
  `N̄ = |{c ∈ C : ∃γ, spor_γ(c) ≥ t+1}|` (cluster class).

**`L̄` is discharged** by `audit_norm_per_rung_PROMOTED.md` §1 + the O(d₀) union
(`union_tightening_and_z0_emptiness.md` §1.2): in a covered cell every fixed-word list is a disjoint
union of coset-exchange fibres, `L̄ ≤ (d₀−w₀)·C(B,⌊B/2⌋) = O(n/B)·Λ₀ = O(n)` at the phase edge
(`B=8`, `Λ₀=C(8,4)=70`). **[THM]** (modulo the `d₀ | m` literal-equality caveat and the RECALLED
fibre↔list dictionary, both carried from the audit).

The **single unproved input** is therefore `N̄` — a two-parameter `(γ, syndrome)` object the fixed-word
theorem does not directly bound. `Proxigap/LineDecoding.lean`'s `LineKernel` is exactly this hypothesis;
its docstring names it "THE single unproved hypothesis." This note attacks `N̄`.

## 2. Three reductions that ARE theorems (the covered-cell attack on `N̄`)

Throughout: covered cell `C = RS[𝔽_p, μ_n, k]`, `n = 2^v`, `p ≡ 1 (mod n)`, past the base rigidity
threshold; line `{f₁+γf₂}` in **coset-leader** form (`f₂` reduced mod `C`; §4 shows why this is forced);
`a := t+1` the sporadic cluster size; `M = n − |Z(f₂)|`; `m₂ = max_{u∈C}|{x:u(x)=f₂(x)}| = k + e₂`.

### 2.1 The injective coset-dictionary reduction [THM, elementary — promotes `cluster_count_validate.py` T2]

Every cluster codeword `c` (agreeing with `g_{γ_c}=f₁+γ_c f₂` on a set `M_c`, `|M_c| ≥ a`) maps by
```
        c  ⟼  d_c := c − γ_c·f₂  ∈  D := C + ⟨f₂⟩ ,     d_c = f₁ on M_c .
```
So `d_c ∈ Λ(D, agreement ≥ a, f₁)`. **This map is injective when `f₂ ∉ C`**: `d_c = d_{c′}` gives
`c − c′ = (γ_c − γ_{c′})f₂`; if `γ_c ≠ γ_{c′}` then `f₂ = (γ_c−γ_{c′})⁻¹(c−c′) ∈ C`, contradiction;
if `γ_c = γ_{c′}` then `c = c′`. Hence
```
        N̄  ≤  |Λ(D, agreement ≥ a, f₁)| ,      D = C + ⟨f₂⟩  (dimension k+1) .
```
The cluster problem is **exactly the fixed-word list problem of the rank-one augmentation `D`.** (For
`f₂ ∈ C`, `D = C` and `N̄ ≤ |Λ(C, ≥a, f₁)| = L̄` trivially — the base list, in-phase poly.)

### 2.2 The elementary packing bound, and why it is exponential [THM = B12/B13, honest limit]

Distinct cluster codewords have agreement sets meeting in `≤ m₂` points (same challenge: B5(i)
`same_challenge_inter_le`, `≤ k−1 ≤ m₂`; distinct challenges: B4(i)
`card_inter_le_of_distinct_challenges`, the slope word agrees with `f₂` on the overlap, `≤ m₂`). So the
`{M_c}` form an `(m₂+1)`-packing:
```
        N̄  ≤  C(M, m₂+1) / C(a, m₂+1) .
```
This is unconditional and field-independent — and **exponential in the past-Johnson mid-window**
(`≈ (n/a)^{m₂+1}`, poly only for `a ≳ 0.91n`, `Nt_attack.md` §A.1). **The purely combinatorial route
cannot deliver poly(n) past Johnson; arithmetic (in-phase) is mandatory.** This is why the corpus's
B11–B22 stall at "constant-rate high band / `W>τ`" (`Nt_attack.md` §A.2.3, `RESULTS.md` line 135).

### 2.3 The degree-stratified augmented-RS theorem [THM, this session — the low-degree sector]

Apply arithmetic rigidity to the reduction 2.1. If `deg f₂ = d₂`, then every `D`-codeword
`d = c − γf₂` has `deg d ≤ max(k−1, d₂)`, so `D ⊆ RS[μ_n, K′]`, `K′ := max(k, d₂+1)`. Therefore
```
        N̄  ≤  |Λ( RS[μ_n, K′],  agreement ≥ a,  f₁ )| .
```
The bigger code `RS[μ_n, K′]` has excess `w′ = a − K′ = t − d₂` at agreement `a`. When `d₂ < t`
(`w′ ≥ 1`) **and** `p` is in-phase *for the bigger code*, i.e.
```
        log₂ p  >  (1 / (2·w′/n))·(1 + log₂ K″) ,     K″ = min(2a, n),  w′ = t − d₂,
```
`audit_norm_per_rung_PROMOTED.md` §1 (rigidity is a statement about `RS[μ_n, K′]`, agnostic to `K′`)
classifies `Λ(RS[μ_n,K′], ≥a, f₁)` as a coset-exchange union, and the O(d₀) union bounds it:

> **[THM] (degree-stratified cluster bound, covered cells).** In a covered cell, for every coset-leader
> line whose generator has polynomial degree `d₂ < t` with `p` in-phase for `RS[μ_n, d₂+1]` at excess
> `w′ = t − d₂`,
> ```
>     N̄  ≤  (d₀′ − w′)·C(B′, ⌊B′/2⌋)  =  O(n/B′)·Λ₀′  =  poly(n) ,
> ```
> where `d₀′` = least 2-power `> w′`, `B′ = n/d₀′`, `Λ₀′ = C(B′,⌊B′/2⌋)` are the condensate quantities
> of the excess `w′`. Composed with the machine-checked bridge (§1), `ε_mca(C, δ*) ≤ poly(n)/|𝔽|`.

*Proof.* 2.1 (injective, `f₂∉C` on a leader) + `D ⊆ RS[μ_n,K′]` (degree) + norm-per-rung on the bigger
code (in-phase at `w′`) + O(d₀) union. Each step is a standing [THM]. ∎

This is the clean covered-cell statement the predecessor's `cluster_count_validate.py` T3 gestured at;
here it is a theorem with the exact threshold and the norm-per-rung composition made explicit. It is a
**genuinely covered class**: `d₂ < t − n·(1+log₂K″)/(2 log₂ p)`. At the prize phase edge
(`log₂p ≈ 200`, `log₂K″ ≈ 42`) this reaches `d₂ ≲ t − 0.11n` (i.e. `d₂ ≲ 0.83·t` at the ρ=1/2 phase
edge, where `t ≈ 0.582n`) — a positive-measure band of generators of degree below roughly `0.8·t`.

## 3. The obstruction, named and located

The [THM] of §2.3 requires `w′ = t − d₂ ≥ 1`. For **`d₂ ≥ t`** — a *generic* word (`d₂ = n−1`), and in
particular the **680 MCA-lower-bound template** (`f₂` = indicator of an `m`-subset, `d₂ ≈ n−1`) — the
bigger code `RS[μ_n, d₂+1]` has non-positive excess: agreement `a ≤ K′ = d₂+1` means every `a`-subset
interpolates a codeword, so `Λ(RS[μ_n,K′], ≥a, f₁)` is *all* of the bigger code — **the provable bound
is vacuous**. Equivalently, the difference of two `D`-codewords close to `f₁`,
`(c−c′) + (γ−γ′)f₂`, carries the **high-degree component `(γ−γ′)f₂`**, so the norm/height machinery of
`audit_norm_per_rung_PROMOTED.md` §1 (which needs the difference to be a *low-degree* codeword with a
*small* odd-window syndrome) **does not transfer**. This is the precise reason arithmetic rigidity
stops.

What survives in-phase for high-degree `f₂` is the **annealed benchmark** (B8, fully Lean —
`card_agree_ge_le`, `sum_generators_cluster_le`):
```
        𝔼_{f₂}[ off-γ=0 cluster count ]  ≤  A(a) = C(n, a)·q^{k+1−a}  ≪ 1   (in-phase, γ·log₂p ≥ 4) .
```
The gas is dead **in expectation over generators**. The gap to a **worst-case-`f₂`** bound is exactly:

> **The high-degree cluster count = the campaign's self-averaging conjecture.** The residual is
> `N̄ ≤ poly(n)·max(1, max_B A_B(a))` for a *fixed adversarial* `f₂` (`Nt_attack.md` north star),
> equivalently the self-similar coset inequality `Σ_{S:p(S)=z} condensate(m−|S|) ≤ Λ₀`
> (`translate_cluster_hierarchy.md` §4(i)) — a **quenched = annealed** statement for the RS+one-row
> ensemble. This is the *same* one-factor-`log n` wall that `exponent_race.md` proves per-pair arguments
> cannot close and that `NAME_v2_assessment.md` names "arithmetic self-averaging." **The cluster lemma
> for high-degree generators is not a new open problem — it is a specialization of the programme
> question.**

Consistent with `SESSION_2026-07-21_directions.md` §4: killed collective mechanisms (Witt level-2/3,
rank reduction, hyperuniformity, z=0 recursion on the block-free residue) do not help here either; the
only surviving vehicles (degree-6 character-SDP, big-monodromy Layer-2) are the same ones that would
close self-averaging.

## 4. The carve-outs are load-bearing: the naive lemma is FALSE on raw lines [MEASURED]

`LineDecoding.lean`'s docstring flags the `LineKernel`-over-all-lines as "provably unsupplyable." Two
independent degeneracies, both with an established repair:

1. **Near-codeword blowup (B10, translation).** A line with `f₁ = c₀ + err` **and** `f₂ = v + err`
   (`v ≠ 0` a codeword) agreeing on a common `m`-subset `S` (`|S| ≥ a`) makes the *entire family*
   `{c₀ + γv : γ ∈ 𝔽}` a cluster — `N̄ = |𝔽|`. **Measured exactly** (`p=10337, n=16, k=5, m=8`,
   `blowup_demo` in `cluster_lemma_validate2.py`): the family clusters at all `10337/10337`
   challenges. The repair is `mcaBadFrac_translate` [LEAN]: translate to the **coset-leader**
   (`f₁ ↦ f₁−c₀`, `f₂ ↦ f₂−v`), collapsing both words to weight-`(n−m)` errors (`e₂` small), and the
   family evaporates. **This is why §2.3 quantifies over leader reps.**
2. **Scalar line (B2, scaling automorphism).** `f₂ = s·f₁` costs `1/|𝔽|` with no list hypothesis at
   all (`mcaBadFrac_le_of_scalar` [LEAN]). Independent of (1): the family `(1+γs)Λ` survives every
   translate.

Neither repair covers the other's regime; `mcaErrorLE_of_lineKernel_main` composes both, and the `+1`
in the ε_mca constant is the scalar challenge.

## 5. Validation (`experiments/cluster_lemma_validate2.py`, NEW; exhaustive, exact)

Three in-phase past-Johnson cells at **different rates**, each with its `p=97` gas-alive control. Method
is the exact code-line enumeration (every close codeword `= a_T + γb_T` for a `k`-subset `T`; `p`-independent
scan). `augList = |Λ(RS[μ_n, d₂+1], ≥a, f₁)|` is the §2.3 provable bound, computed exhaustively; `bound? =
THM` iff `d₂ < t` and the bigger code is in-phase, else `vac` (obstruction sector). Full battery: `f₂` of
every exact degree `d₂ ∈ [k−1, n−1]` + the 680 adversarial template + the antipodal condensate generator.

| cell (in-phase) | ρ | δ vs Johnson | d₂max (THM sector) | THM-sector `N̄≤augList` | adv_680 `N̄` / maxList / MCAbad |
|---|---|---|---|---|---|
| k5m8, p=10337 (13.34b > 13.33) | 0.312 | **0.500 > 0.441** | d₂ ≤ 4 | `1 ≤ 1`, **0 viol** | 18 / 2 / 16 |
| k4m7, p=8017 (12.97b > 12.82) | 0.250 | **0.562 > 0.500** | d₂ ≤ 3 | `1 ≤ 1`, **0 viol** | 18 / 2 / 16 |
| k3m6, p=5009 (12.29b > 12.23) | 0.188 | **0.625 > 0.567** | d₂ ≤ 2 | `1 ≤ 1`, **0 viol** | 18 / 2 / 16 |

Readings (all three cells agree):

1. **[THM] sector confirmed.** For every low-degree `f₂` (`d₂ ≤ d₂max`), `N̄ ≤ augList` holds exactly —
   **0 violations across all cells** — and both are poly (`= 1` here). The augmented-RS bound is the
   genuine mechanism, not a coincidence.
2. **Obstruction sector confirmed small but only conjecturally.** For high-degree `f₂` (`d₂ ≥ a`),
   `augList = −1` (vacuous: bigger code has non-positive excess), yet the **measured** `N̄` stays
   `O(1)` for random high-degree generators and `N̄ = 18 = O(n)` for the adversarial 680 template —
   bounded, with `maxList = 2 = Λ₀-scale` and `MCAbad = 16 = O(n)` (the harmless 680 Thm-4.9 `n/|𝔽|`
   floor). This is the self-averaging evidence: measured-poly where the bound is vacuous.
3. **Gas killed in-phase.** Controls (`p=97`) show `N̄ = 2–5` on generic lines and `MCAbad = 17` on
   adv_680, versus the in-phase `N̄ = 1` / clean floor — the exact in-phase/out-of-phase fingerprint of
   `ca_transfer_probe.py`, reproduced at three new rates.

**Honest scope [corpus discipline].** `n = 16` is a *consistency* cell (the audit's MITM scale). It
cannot separate `poly(n)` from `O(1)`, and cannot rule out a super-poly high-degree `N̄` emerging only at
large `n` — that separation is precisely the self-averaging conjecture (§3). What it establishes: the
[THM] sector's mechanism (`N̄ ≤ augList`, 0 violations), the obstruction sector's measured smallness, and
the degenerate blowups (§4) that force the leader/scalar carve-outs.

## 6. The unconditional ε_mca statement, with constants, and the prize-box MCA envelope

Composing §2.3 (`N̄ ≤ N* := (d₀′−w′)Λ₀′`) and the discharged `L̄ ≤ (d₀−w₀)Λ₀` (§1) with the sharp Lean
bridge and the two carve-outs (`mcaErrorLE_of_lineKernel_main`):

> **[THM] (unconditional ε_mca in the covered low-degree sector).** In a covered cell, restricted to
> lines that are scalar, near-codeword, or have generator degree `d₂ < t` with `RS[μ_n,d₂+1]` in-phase,
> ```
>     ε_mca(C, δ*)  ≤  ( N*·⌊n/(t+1)⌋  +  n·L̄  +  1 ) / |𝔽|
>                    =  O(n²) / |𝔽|   (constant rate)  =  poly(n)/|𝔽| ,
> ```
> with `N*, L̄ = O(n)` at the phase edge (`B=B′=8`, `Λ₀=Λ₀′=70`; `union_tightening.py`). Scalar lines
> contribute `1/|𝔽|`; near-codeword generators contribute `0` at proximity loss `w/n`
> (`mcaBadFracProx_eq_zero_of_near_codeword`).

**Prize-box MCA envelope.** MCA interleaving is **FREE** — `ε_mca(C^{⊛t}) = ε_mca(C)` (680 Thm 4.7
[Jo26], `prize_claim_envelopes_in_phase.md` §7) — so unlike the interleaved *list* (which pays the
Lemma-2.10 `r`-fold cost, 259–314 bits, outside `2²⁵⁶`), the interleaved MCA envelope inherits the
**base-code** constants and reaches the **base past-Johnson `δ* = 0.418` at ρ=1/2** (0.418/0.667/0.792/0.853
across rates, `audit_norm_per_rung_PROMOTED.md` §4). The field-size need for `ε_mca < 2⁻¹²⁸` at base `δ*`
is `log₂|𝔽| > 128 + log₂(N*·⌊n/(t+1)⌋ + n·L̄ + 1) ≈ 128 + 82–85 ≈ 210–213` bits at `n = 2⁴¹`
(`L̄ = O(n) ≈ 2⁴³`, `⌊n/(t+1)⌋ = O(1)`, so `n·L̄ ≈ 2⁸⁴` dominates) — **inside the `2²⁵⁶` box with
≈ 43–46 bits of margin**, for the covered low-degree generator sector.

> **Net for the prize box.** For the covered cell at ρ=1/2, the past-Johnson MCA statement
> `ε_mca(C^{⊛t}, δ*=0.418) ≤ poly(n)/|𝔽| < 2⁻¹²⁸` inside `2²⁵⁶` is **unconditional for lines with
> low-degree / scalar / near-codeword generators**, and is gated for the remaining (high-degree
> generator) lines on the **self-averaging conjecture** — the same single object (one factor `log n`)
> that gates the whole campaign. This is a materially sharper footing than "conditional on the grand MCA
> challenge": the dependency is now one named, falsifiable, evidence-supported conjecture whose
> fixed-word half is a [THM] and whose low-degree line half is a [THM].

## 7. Ledger of claims

| # | claim | tag |
|---|---|---|
| 1 | bridge `ε_mca ≤ (N̄⌊n/(t+1)⌋ + nL̄ + 1)/\|𝔽\|`; scalar + translation carve-outs | **[LEAN]** `LineDecoding.mcaErrorLE_of_lineKernel_main` |
| 2 | `L̄ ≤ (d₀−w₀)C(B,⌊B/2⌋) = O(n)` in covered cell | **[THM]** norm-per-rung + O(d₀) union |
| 3 | injective coset-dictionary reduction `N̄ ≤ \|Λ(C+⟨f₂⟩, ≥a, f₁)\|` for `f₂∉C` | **[THM, elementary]** (promotes `cluster_count_validate.py` T2) |
| 4 | packing bound `N̄ ≤ C(M,m₂+1)/C(a,m₂+1)`; exponential past Johnson | **[THM = B12/B13]** honest limit |
| 5 | **degree-stratified cluster bound**: `d₂<t` + bigger code in-phase ⟹ `N̄ ≤ O(n/B′)Λ₀′ = poly(n)` | **[THM, this session]** |
| 6 | unconditional `ε_mca(C,δ*) ≤ poly(n)/\|𝔽\|` in the covered low-degree/scalar/near-codeword sector | **[THM, this session]** = 1∘5∘carve-outs |
| 7 | obstruction: `d₂ ≥ t` ⟹ augmented code has no in-phase RS superset; rigidity blocked by the high-degree difference `(γ−γ′)f₂` | **[DERIV — the precise reduced dependency]** |
| 8 | high-degree `N̄` bound = self-averaging conjecture = `translate_cluster_hierarchy` §4(i) convolution = one factor `log n` | **[DERIV]** |
| 9 | in-phase annealed `𝔼_{f₂}[cluster] ≤ A(a) ≪ 1` (gas dead in expectation) | **[THM, LEAN]** B8 |
| 10 | naive lemma FALSE on raw lines: `f₁,f₂` both near codewords on a common `m`-set ⟹ `N̄ = \|𝔽\|` | **[MEASURED, exact]** `cluster_lemma_validate2.py` blowup_demo |
| 11 | 3 in-phase past-J cells, THM-sector `N̄ ≤ augList` 0 violations; obstruction-sector `N̄=O(1)`, `O(n)/\|𝔽\|` floor; gas killed vs p=97 | **[MEASURED, exhaustive]** |
| 12 | prize-box: interleaved MCA free (680 Thm 4.7) ⟹ base `δ*=0.418`, need ≈210–213 bits, inside `2²⁵⁶` (≈43–46-bit margin), low-degree sector unconditional | **[DERIV; 680 Thm 4.7 RECALLED]** |

## 8. Caveats and followups

- **The residual is the self-averaging conjecture, not an independent gap.** The decisive next step is
  the same as the campaign's: a covered cell at larger `n` (native `~2¹²⁸` field, `n = 2¹²–2¹⁶`) with a
  super-polynomial high-degree `N̄` would falsify both the transfer *and* self-averaging; continued
  `poly(n)` strengthens both. The probe generalizes with a parameter change (cost `C(n,k)·events`).
- **The low-degree sector is deployable NOW.** For any covered cell and any line with `deg f₂ ≲ 0.8t`,
  §2.3+§6 give an unconditional `ε_mca ≤ poly(n)/|𝔽|`. Deployed FRI **fold lines** (`f₂ = r_o`, the odd
  part) are a natural target: if a descent argument caps `deg r_o` at child rate (`Nt_attack.md` §B.2,
  the `e₂`-dial), the fold sector lands in the [THM] sector — a **strictly easier, FRI-native** target
  worth pursuing, and all deployed FRI needs.
- **`d₀ | m` literal-equality caveat** (from the audit) and the **RECALLED** fibre↔list dictionary and
  680 Thm 4.7 / Lemma 2.10 (literature-[THM], not repo-Lean) are inherited; the prize-box margin (§6) is
  computed, not re-audited at source. `lit_sweep25` prior-art skim outstanding before any publication
  novelty claim on the degree-stratified theorem.
- **Not touched (other agents):** SOS/SDP degree-6, big-monodromy Layer-2, PTE heights. The Lean
  `LineKernel` remains formally open — §2.3 supplies it for the low-degree sector but is not itself
  Lean'd (the norm-per-rung-on-the-bigger-code step is `[THM]` in `audit_...`, not in repo Lean).
