# FRI deployment benchmark: what our theorems change for a real FRI deployer, priced against the tools

*2026-07-23, Track-A depth agent (FRI). Charge: assemble OUR FRI-relevant results, benchmark
them against the parameter sets that are actually deployed/published, and answer the spine
question — what would a FRI deployer do differently tomorrow because of our theorems. EXTENDS
(does not re-derive) `deployed_field_design_and_ledger.md`, `it_lens_for_fri_starks.md`,
`crites_stewart.md`, `FRI_TRANSFER.md`, `security_bits_ledger.md`,
`audit_norm_per_rung_PROMOTED.md`, `cluster_count_covered_cells_degree_stratified.md`,
`incomplete_splitting_delineation.md`, `THE_FORMULA.md`. Every external number was fetched AT
SOURCE this session (ethSTARK 2021/582 full text via the liamzebedee mirror; RISC Zero
proof-system-in-detail.pdf; SP1 docs; Plonky3 `fri/src/config.rs`; Stone/Stwo docs; STIR
2024/390) and is tagged `[VERIFIED src]`; anything I could not pin is `[UNVERIFIED]`. Numerics:
`experiments/fri_pricing_table.py` (new, pure stdlib) regenerates every number below. Corpus
discipline: epistemic tags per `RESEARCH_METHODOLOGY.md` §3; pun guard; admissibility rule. No
existing file modified; no commit (orchestrator commits).*

---

## CORRECTION 2026-07-23 (post independent-judge review; `judge_fri_deployment.md`)

*Recorded per `RESEARCH_METHODOLOGY.md` §6 — the retraction is a first-class output, not a
silent rewrite. Verdict was SOUND-WITH-CORRECTIONS; the quantitative spine (factor-2, +25 proved
bits at ethSTARK, 31-bit emptiness) reproduced independently and stands.*

- **[MAJOR — F1] FRI fold lines are NOT in the unconditional `[THM]` half of the
  list→proximity-gap transfer.** The original draft wrote five times that the degree-stratified
  cluster [THM] (R2) discharges the transfer for "low-degree / **fold-native**" generator lines.
  That is wrong: a *general adversarial* δ-far word has fold generator `f_o` of degree `≈ n/2 ≫ t`
  — the **high-degree obstruction = self-averaging** sector. Per R2's own source
  (`cluster_count_covered_cells_degree_stratified.md` §8), fold lines enter the [THM] sector
  **only under an unproven child-rate degree-capping descent (the `e₂`-dial)**. The [THM] half is
  therefore **scalar / near-codeword / low-degree (`d₂ ≲ 0.8t`) lines ONLY**; FRI fold lines are
  in the **conjectural half** (open, pending the descent). All five sites are corrected below, and
  the ethSTARK/Goldilocks deliverable is downgraded from "actionable now" to **"not yet
  deployable" — the worst-case fold transfer at `δ*` is OPEN**.
- **[MINOR — F2/F3]** The headline verdict now carries the conditional-on-transfer caveat; §0.3 and
  §5.3 now state plainly that moving to `δ*` is **not proved-sound today**.
- **[MINOR — F4]** The `log₂p ≳ 60` threshold is the `n=2^24, ρ=1/2` end (50.7 at `n=2^20`; 42 at
  `ρ=1/4`); the `(ρ,n)`-dependence and the thin `ρ=1/4` 31-bit strip at `n ≲ 2^14` are now stated.
- **[NIT — F5/F6]** "~25–30% recovery" → "~15–27% (≈18% at ρ=1/2, peak ≈27% near ρ=1/4)"; added
  that R2's low-degree sector is *itself* large-field-gated, so the 31-bit negative holds for R2
  too (no swallowed contribution).

---

## 0. Verdict, front-loaded

> **Every high-performance FRI system in production prices soundness at CAPACITY under a
> conjecture that has since been disproved at its boundary — and the honest unconditional floor
> at their published query counts is exactly HALF the bits they claim. Our covered-strip theorem
> is a genuine THIRD option (a *proved* radius past Johnson; the soundness-bits recovery of part
> of the missing factor-2 is conditional on the list→proximity-gap transfer), but it bites ONLY
> for base fields of ≳ 60 bits (at large deployed `n, ρ=1/2`) — which among deployed systems means
> ethSTARK's 61-bit field and Goldilocks deployments. For the 31-bit small-field systems that
> dominate today (RISC Zero, SP1, Plonky3-BabyBear/KoalaBear, Stwo/M31) our worst-case strip is
> EMPTY at every deployed domain size; we add nothing to their worst-case pricing, and saying so
> precisely is the product.**

Three sharpest takeaways:

1. **The tools all live in regime (b).** ethSTARK (conjectured mode), RISC Zero, SP1 Turbo,
   Plonky3, Stone, Stwo — every one prices each FRI query as `log2(1/ρ)` bits (capacity), i.e.
   "blowup `2^k` ⟹ `k` bits/query" `[VERIFIED src]`. That is the up-to-capacity list-decoding
   conjecture (BCIKS Conj 8.4 / DEEP-FRI Conj 2.3 / ethSTARK Conj 1), and it is **disproved at
   the boundary** (Crites–Stewart 2025/2046 = our saturation boundary, KKH 2026/782,
   Diamond–Gruen 2025/2010; `crites_stewart.md`). The unconditional Johnson floor at the *same*
   query count is `½·log2(1/ρ)` bits/query — **exactly 2× fewer bits, at every rate** (the
   corpus's factor-2, `security_bits_ledger.md`, reproduced here at source: ethSTARK's own
   paper quotes conjectured `s=41` vs proven `s=104` for 100-bit at ρ=1/4).

2. **Our theorem is Goldilocks-class-only, and I can say exactly where it stops.** The
   covered-strip radius `δ* = 1−ρ−γ*`, `γ* = (1+log₂n)/(2log₂p)`, is past Johnson **iff**
   `γ* < γ_J = √ρ−ρ`. The field threshold is `(ρ,n)`-dependent: `log₂p > 60.4` at `n=2^24,ρ=1/2`,
   `50.7` at `n=2^20,ρ=1/2`, `42.0` at `n=2^20,ρ=1/4` (so "`≳60`" is the conservative
   large-domain/`ρ=1/2` end). At every deployed `n ≥ 2^16` and *every* rate the strip is **nonempty
   for ethSTARK-p (61-bit) and Goldilocks (64-bit)** and **empty for the multiplicative 31-bit
   hosts — BabyBear / KoalaBear (`f=1`, `n | p−1`)** `[MEASURED]` (the sole such nonempty cells are
   vanishingly thin, only at `ρ=1/4, n ≲ 2^14` — below deployed scale).

   **`[CORRECTION 2026-07-25 — M31 is carved out of the "31-bit empty" statement.]`** An earlier
   phrasing of this bullet read "empty for BabyBear/KoalaBear/**M31** (31-bit)", which contradicts
   this note's own Stwo table row and footnote (§7) and the judge-reviewed transfer. M31-circle is
   **not** a `log₂p = 31` substitution: the `f = 2` conjugate zero is an independent factor of the
   norm, so `v_p(N)` doubles and the budget reads `γ*_circle = (1+log₂n)/(2 log₂ p²)` — 62
   effective bits, giving the **nonempty** strip `(0.169, 0.207)` at `n=2^20, ρ=1/2`
   (`circle_ecfft_domains.md` §1.3 + `incomplete_splitting_delineation.md` §3, assembled and
   carried through in `circle_covered_strip_transfer.md`; deployed-code transport audited and
   judge-reviewed in `xline_rs_transport_audit.md` / `judge_xline_transport.md`). Per that note's
   own `[MAJOR — F2]`, the benchmark's considered position was `N/A(circle)` — **unpriced**, never
   "31-bit empty"; the naive 31-bit reading (`γ* = 0.339`) is a strawman. Scope of the carve-out:
   it is a **worst-case list-size budget** at the deployed rate, on the same footing as
   Goldilocks — **not a claimable soundness radius**, since the list→proximity-gap conversion
   remains gated (and for the FRI-native fold shortcut is resolved **negative**, not merely open;
   `circle_covered_strip_transfer.md` §6.1 F6). Two further residuals: the `f=2` gain is a
   constant factor (one octave), degenerate at the residue endpoint; and it falls back to the
   31-bit reading on the sub-dominant conjugation-symmetric stratum `A = A^{-1}` (§6.2).

   So the small-field turn (2026/1371) moves *away* from where our worst-case theorem has purchase
   **for the multiplicative `f=1` hosts**, while the circle branch of that same turn keeps a
   Goldilocks-equivalent list budget. This is not a defect to hide; it is the honest scope, and it
   is dictated by the base field **and its residue degree** `f`.

3. **What a deployer does tomorrow is a field/domain/placement decision — and for the one live
   in-scope case (ethSTARK / Goldilocks-FRI) it is a *research* recommendation, NOT yet
   deployable.** In the covered strip our [THM] proves the *list size* `Λ_max = Λ₀` (the list is
   exactly the fold fibres); converting that to a *soundness* radius past Johnson recovers
   **~15–27% of the factor-2 (≈18% at ρ=1/2, peaking ≈27% near ρ=1/4)** — but only through the
   **list→proximity-gap transfer** (the one named open lemma, `ca_transfer_covered_cells.md`). The
   degree-stratified cluster [THM] discharges that transfer **only for scalar / near-codeword /
   low-degree (`d₂ ≲ 0.8t`) generator lines**; **FRI fold lines — the deployment-relevant case —
   are the still-OPEN high-degree half** (covered only under the unproven child-rate degree-capping
   descent, `cluster_count...§8`). So moving a deployment to `δ*` today rests on an unproved
   proximity-gap statement, not a theorem. Everything past the strip is still the same single
   conjecture the campaign gates on.

---

## 1. OUR results relevant to FRI soundness pricing (exact statements, tags, locations)

| # | result | exact statement | tag | proved / located in |
|---|---|---|---|---|
| R1 | **Covered-strip past-Johnson list bound (norm rigidity)** | For `n=2^v`, `p≡1 (mod n)`, gap `γ=(1−ρ)−δ` with `γ ∈ (γ*, γ_J)`, `γ*=(1+log₂n)/(2log₂p)`: every collision difference is `μ_{d₀}`-coset-constant, so `Λ_max = Λ₀ = C(n/d₀, m/d₀)` (char-0 value; `= C(B,⌊B/2⌋)` bound), the block-free stratum is `E_w`-injective, and the worst-case list **is** the set of FRI folding fibres. Sufficient field: `log₂p > (1/(2γ))(1+log₂K)`, `K=min(2m,n)` (exact for `w=2^a, 3·2^a`); unconditional form `(3/(4γ))(1+log₂K)`. | **[THM]** | `audit_norm_per_rung_PROMOTED.md` §1 (promoted, constants corrected, independent re-derivation); prize-box margins **81–84 bits** §4 |
| R2 | **Degree-stratified cluster theorem (unconditional MCA / proximity gaps past Johnson for bounded-degree generator lines)** | In a covered cell, for a coset-leader line `{f₁+γf₂}` whose generator has `deg f₂ = d₂ < t` with `RS[μ_n,d₂+1]` in-phase at excess `w′=t−d₂`: the cluster count `N̄ ≤ O(n/B′)·Λ₀′ = poly(n)`; composed with the machine-checked bridge, `ε_mca(C,δ*) ≤ poly(n)/|𝔽|` **unconditionally** for scalar / near-codeword / low-degree (`d₂ ≲ 0.8t`) lines. **FRI fold lines are NOT in this [THM] sector** — a general adversarial fold generator has `d₂ ≈ n/2 ≫ t` (high-degree obstruction = self-averaging); fold lines enter only under the still-OPEN child-rate degree-capping descent (`§8`, the `e₂`-dial). Chain `ε_pg ≤ ε_ca ≤ ε_mca` (MCA is the per-fold proximity-gap error; interleaved MCA is FREE, 680 Thm 4.7). | **[THM]** (low-degree/scalar/near-cw sector; LEAN bridge); obstruction (`d₂≥t`, incl. general fold lines) = self-averaging conjecture | `cluster_count_covered_cells_degree_stratified.md` §2.3, §6, **§8**; bridge `Proxigap/LineDecoding.lean` |
| R3 | **Delineation `f = ord_n(p)`** | The corpus's "missing factor `log n`" is the residue degree `f=ord_n(p)`: `f=1 ⟺ n|p−1 ⟺ complete splitting ⟺ FFT-friendly` (THE ROOT). Frobenius forces the defining set to the `p`-cyclotomic closure `Ū`, `|Ū|≈(2/3)wf`; death threshold `∝ 1/(fγ)`. At `f=1` (all deployed FRI) `|Ū|=w` is the minimum — complete splitting **minimizes** the forced list, which is exactly why FFT-friendliness is the hard locus. | **[THM]** (Frobenius forcing; 0/271960); **[DERIV]** (missing-log n = f) | `incomplete_splitting_delineation.md` §1,§4,§7 |
| R4 | **Saturation boundary = Crites–Stewart corrected-conjecture boundary** | Provably-broken floor `γ_sat = H(μ)/log₂p` (binds iff `p<n²`); independently, Crites–Stewart's corrected list-decoding-capacity bound `δ < 1−H_q(ρ)` is `γ > H_q(ρ)−ρ` — **identical to 6 decimals** (0.032258 at `q=2^31,ρ=1/2`; loss `1/log₂q`). The open window is exactly `(γ_sat, γ_J)`. | **[VERIFIED, exact]** (two independent derivations agree) | `crites_stewart.md`; `THE_FORMULA.md` §3 |
| R5 | **The two-term formula** | `log₂Λ_max ≈ max(nH(μ) − γn·log₂p, H(μ)/(2γ))` = source-entropy−capacity (field-limited, term 1) vs invisible-entropy (domain-limited, term 2); reproduces `γ_sat` (term 1) and `γ_c=H(μ)/(2log₂n)` (term 2, = KKH). Which term binds = which field. 31-bit fields are field-limited; Goldilocks domain-limited. | **[DERIV]**, exact for boundaries | `THE_FORMULA.md`; `it_lens_for_fri_starks.md` §1 |
| R6 | **Base-vs-extension lever decomposition** | The extension `𝔽_{p^f}` governs the union-bound term `n/|𝔽_e|` (cheap to lower); the **base prime `p`** governs `Λ_max`, `γ*`, `γ_sat` — the entire covered-strip apparatus is a **base-field** statement, invariant under widening the challenge extension. | **[VERIFIED src] + [DERIV]** | `deployed_field_design_and_ledger.md` §1 |
| R7 | **Exceptional-prime setup inspection** | A classified sparse family (measured `{1217,1249,2113,2273,2657}` at `n=32`) carries sub-threshold arithmetic-accident collisions; a designed prime can be screened (PTE-resultant / cube-triple, `3∤s`). At deployed `n≥2^16, p≥2^31` the accident density is `~n³/p² < 2^{−10}` — **negligible; not worth a screening step at deployed scale.** The one surviving hygiene rule: **pure 2-power domains only** (mixed radix admits coset condensates the fold cannot kill). | **[MEASURED]** (Poisson `n³/p²`) | `deployed_field_design_and_ledger.md` §3.4; `adversarial_parameter_mining.md` |
| R8 | **List size is subtracted bit-for-bit** | `λ = t·log₂(1/(1−δ)) − log₂Λ_max`: `Λ_max` is the adversary's residual entropy, subtracted from security. In the covered strip `Λ_max=Λ₀` is O(1)–O(n) and field-size-suppressed. | **[THM/DERIV]** | `FRI_TRANSFER.md` §1 |

---

## 2. How deployed systems actually price soundness (all [VERIFIED src] this session)

**The one universal fact.** Every high-performance deployment prices the FRI query phase as
`per-query = log₂(1/ρ)` bits — "blowup `2^k` ⟹ each query contributes `k` bits" — which is the
**capacity / up-to-capacity list-decoding** accounting, i.e. proximity radius `δ = 1−ρ`.

- **ethSTARK 2021/582 `[VERIFIED src]`** (base `p=2^61+20·2^32+1`, `log₂p≈61`, extension `e∈{2,3}`,
  rate `ρ=1/4`, grinding `ζ=20`). Two explicit modes:
  - *Conjectured* (Conjecture 1, toy problem; §5.10.1 eq. 19): `λ ≥ min{ζ + R·s, log₂|K|} − 1`,
    `R=log₂(1/ρ)`. Acceptance `= 1/|F| + ρ^s`. Query counts: **`s=31`@80b, `s=41`@100b, `s=55`@128b**.
  - *Proven* (Theorem 3 eq. 10, BCI+20 Thm 8.3, Johnson `√ρ(1+1/2m)`): query counts **`s=79`@80b,
    `s=104`@100b, `s=140`@128b**. — *This is the factor-2 (plus commit-phase) at source, in one paper.*
- **RISC Zero `[VERIFIED src proof-system-in-detail.pdf]`**: BabyBear, extension `e=4` (`|K|≈2^124`),
  rate `ρ=1/4`, **`nqueries=50`**, fold `tᵢ=16`, `d_final=256`. Query error term `(1−θ)^{nqueries}`
  with `θ=1−ρ(1+1/2m)` — **capacity**, **conjectured** (Conj 8.4 [BCIKS] + Conj 2.3 [DEEP-FRI]).
  On-chain verifier targets **96 bits**. No explicit query-PoW in the core spec.
- **SP1 `[VERIFIED src succinct docs]`**: two products.
  - *SP1 Turbo*: BabyBear, `num_queries = 100/log_blowup`, `pow=16`, **conjectured** 100 bits
    ("despite recent attacks on proximity gaps, these parameters still conjecturally provide 100
    bits").
  - *SP1 Hypercube*: KoalaBear, **proven soundness, operating in the UNIQUE-DECODING regime**
    (relies on 2020/654 proximity-gap *theorems*, radius `δ<(1−ρ)/2`, BELOW Johnson). The one
    deployed system that refuses the conjecture — and pays for it in the decoding regime.
- **Plonky3 `[VERIFIED src fri/src/config.rs`]**: `FriParameters{log_blowup, num_queries,
  commit_proof_of_work_bits, query_proof_of_work_bits, …}`; the code's own soundness comment:
  *"Soundness bits based on the ethSTARK conjecture = `log_blowup·num_queries +
  query_proof_of_work_bits`"* — explicitly **conjectured**. Production ≈ `log_blowup=1`
  (`ρ=1/2`), `num_queries=100`, `pow=16` `[VERIFIED src]`. Fields: BabyBear / KoalaBear /
  Goldilocks.
- **Stone / Cairo `[VERIFIED src]`**: blowup 16 (`ρ=1/16`, `R=4`), FRI steps 2–4, "each query
  contributes `n` bits for blowup `2^n`" — **conjectured**. Exact deployed query count / grinding
  is deployment-specific `[UNVERIFIED]` (representative `s=24, ζ=24` used in the table).
- **Stwo `[VERIFIED src]`**: Circle STARK over **M31 (`p=2^31−1`)**; default **96 bits of
  conjectured** soundness "against the FRI list-decoding regime", plus an interaction-phase PoW.
  M31 has `v₂(p−1)=1` — **no multiplicative 2-power domain at all**; the FRI domain is a `2^k`
  subgroup of the order-`(p+1)` circle group.
- **STIR 2024/390 `[VERIFIED src]` / WHIR 2024/1586 `[VERIFIED src]`** (algorithmic baselines):
  STIR query complexity `O(log d + λ·log log d)` vs FRI `O(λ·log d)`; concrete at 128 bits,
  deg `2^26`, `ρ=1/4`: STIR **114 KiB** vs FRI **211 KiB** argument. WHIR supports distances
  beyond unique decoding, fewer rounds than BaseFold, verify in hundreds of µs. **Both rest on the
  SAME list-decoding regime and the SAME conjectured-vs-provable toggle as FRI** — they reduce the
  *query count per bit* (verifier cost / proof size), not the soundness *regime*. So our theorem
  informs them identically to FRI: it prices the per-query bit, which STIR/WHIR then amortize.
- **Binius (2023/1784 Ligero-Binius; 2024/504 FRI-Binius) `[VERIFIED src]`**: binary tower fields,
  **additive** NTT over `𝔽_2`-linear subspaces (no multiplicative 2-power subgroup). Analyzed in
  the list-decoding regime up to the **Johnson** bound (Diamond–Gruen interleaved proximity gap).

---

## 3. The central table (regenerated by `experiments/fri_pricing_table.py`)

Query-phase security bits from each system's **actual** `(ρ, s, ζ)`, priced three ways. Leading
query term `s·(bits/query) + ζ`; the list-size term `−log₂Λ_max` (O(1)–O(n), field-size-
suppressed) and the additive commit-phase / interleaving terms are omitted — so **absolute
numbers run above the systems' published bits by the ~20–25 commit/list bits, but the (a):(b):(c)
comparison at fixed `s` is exact.** `[MEASURED = computed]`.

```
system                        field        rho    s  zeta  (a)proven (b)conj (c)ours   strip
ethSTARK (conj, 2021/582)     ethSTARK-p  0.250   41   20      61      102     71     (0.172,0.250)
ethSTARK (proven, 2021/582)   ethSTARK-p  0.250  104   20     124      228    149     (0.172,0.250)
RISC Zero zkVM                BabyBear    0.250   50    0      50      100    EMPTY   g*=0.34>gJ=0.25
SP1 Turbo                     BabyBear    0.500  100   16      66      116    EMPTY   g*=0.36>gJ=0.21
SP1 Hypercube                 KoalaBear   0.500  100   16      66      116    EMPTY   g*=0.35>gJ=0.21
Plonky3 (BabyBear, prod)      BabyBear    0.500  100   16      66      116    EMPTY   g*=0.34>gJ=0.21
Plonky3 (Goldilocks, prod)    Goldilocks  0.500  100   16      66      116     75     (0.164,0.207)
Stone/Cairo (rho=1/16)        Goldilocks  0.0625  24   24      72      120     75     (0.164,0.188)
Stwo (M31 circle)             M31         0.500   96    0      48       96    (0.169,0.207)†  f=2 twisted
```

† Circle domain, not multiplicative μ_n: the strip is written (`circle_covered_strip_transfer.md`)
via the 62-bit f=2 twisted budget — [THM-grade **list size**]. The x-line↔RS transport audit is now
DONE and judge-reviewed (`xline_rs_transport_audit.md`, `judge_xline_transport.md`): the deployed
Stwo two-sided/Chebyshev code maps by a `z^d` Hamming isometry onto the *literal* RS[F_{p²},D,K] at
the deployed dimension K=2d+1, and Stwo's twin-coset domain is a union of full μ_{d₀}-cosets so the
same Λ₀ classification applies (Experiment D verified). So this row now stands on the **same footing
as Goldilocks** — a Goldilocks-equivalent worst-case **list-size** budget at the deployed rate,
conditional only on the shared self-averaging soundness gate (not a claimable soundness radius).
Honest residual (`twin_coset_rigidity.md`, judge-reviewed): the twin-coset Λ₀ *upper bound*
(block-free rigidity) is strongly evidenced — [THM] fold-descent recursion + exhaustive in-strip
injectivity incl. the pure-2-power p=127 — but the per-rung injective *base case* on the two-arc
domain is OPEN (the subgroup norm bound doesn't transfer verbatim; the coupling-elimination proof
route was tried and refuted), so "same γ*" rests on numerics.

- **(a) PROVEN** = unconditional Johnson floor at that `s`: `½log₂(1/ρ)` bits/query. This is what
  is actually proved today.
- **(b) CONJECTURED** = capacity, `log₂(1/ρ)` bits/query — the number each system publishes/assumes.
  `(b)/(a) = 2.00` at every rate `[MEASURED]`.
- **(c) OURS** = covered-strip past-Johnson [THM]: `−log₂(ρ+γ*)` bits/query, valid iff `γ*<γ_J`.
  Strictly between (a) and (b). **EMPTY at every 31-bit field**; nonempty (Goldilocks/ethSTARK-p).

The gap detail, per rate at `n=2^20`:

```
  rho   R=log2(1/rho) proven b/q conj b/q ratio  ours@Goldi ours@61b
  0.500     1.000       0.500     1.000   2.00     0.591     0.573
  0.250     2.000       1.000     2.000   2.00     1.272     1.244
  0.125     3.000       1.500     3.000   2.00     1.791     1.751
  0.0625    4.000       2.000     4.000   2.00     2.142     2.092
```

Reading of a single row — **ethSTARK proven-mode, `s=104`, ρ=1/4**: Johnson proves `124` (query
term); our covered strip proves `149` at the *same* 104 queries — **+25 proved bits**, or
equivalently the same proved target at fewer queries — because `δ*=0.578 > δ_J=0.5`. That is the
campaign's deployed-parameter delta made concrete on a real published parameter set, **conditional
on the list→proximity-gap transfer** (§5, `ca_transfer_covered_cells.md`).

---

## 4. What our theorem adds — and does NOT add — per system (the honesty column)

| system | field bits | does our covered strip reach it? | what we add |
|---|---|---|---|
| **ethSTARK** (conj/proven) | 61 | **YES** `(γ*,γ_J)=(0.172,0.250)` at ρ=1/4, n=2^20 | a *proved* radius past Johnson for the *list size*; recovers ≈24% of the factor-2 at ρ=1/4 (`b/q 1.00→1.24`) **as soundness bits only conditional on the transfer** (open for the worst-case fold line) |
| **Plonky3-Goldilocks, Miden, Polygon** | 64 | **YES** `(0.164,0.207)` at ρ=1/2, n=2^20 | same: +proved bits past Johnson in the strip; the ledger's 26 queries / 15.5 bits at n=2^20 (`deployed_field_design_and_ledger.md` §4.1) |
| **Stone/Cairo** (if run over ≥60-bit base) | 64 | **YES** `(0.164,0.188)` at ρ=1/16 | strip narrower at low rate but nonempty |
| **RISC Zero** | 31 (BabyBear) | **NO — EMPTY** (`γ*=0.34 > γ_J=0.25`) | **nothing** to the worst-case pricing; only the low-weight m-lens sector (`min-wt≤4`) is covered, which is not the deployed worst case |
| **SP1 Turbo / Hypercube** | 31 (Baby/Koala) | **NO — EMPTY** | nothing to worst-case pricing; Hypercube is already proven (unique decoding), below Johnson |
| **Plonky3-BabyBear/KoalaBear** | 31 | **NO — EMPTY** | nothing to worst-case pricing |
| **Stwo / Circle-M31** | 31, circle | **N/A** — no multiplicative 2-power domain | our multiplicative-domain strip does **not literally apply**; needs the **f=2 twisted-crystal** analog (`circle_domain_frobenius.md`, the conjugation/`f=2` case is closed in the corpus but the *covered-strip* transfer to the circle domain is not written) |
| **Binius** | binary tower, additive | **N/A (opposite geometry)** | on additive domains the **BKR subspace-polynomial bad configurations are NATIVE** (`it_lens_for_fri_starks.md` §3.2, `condenser_lower_bound_verdict.md`): the only known worst-case super-poly RS list construction lives exactly on `𝔽_2`-linear subspaces. Our multiplicative classification (BKR → block-full binomials = `Λ₀`) has no additive analog; a Binius deployer's soundness question has the **opposite shape**, and our results do not transfer |

**The pattern.** Our worst-case theorem has purchase exactly where the base field is large
(`log₂p ≳ 60`). The industry's small-field turn (BabyBear/KoalaBear/M31, 2026/1371) is a move
*out of* that regime for prover-throughput reasons. So for the systems with the most momentum, our
honest contribution is a **precise negative**: the past-Johnson worst-case list bound is empty at
your parameters, so do not read it as covering you — your soundness past Johnson remains the open
conjecture, and the m-lens only certifies the low-weight sector. **The negative holds for R2 too,
not just R1:** R2's low-degree [THM] sector needs the *augmented* code `RS[μ_n,d₂+1]` in-phase,
which is itself a large-field condition — even a descent-capped child-rate fold line (`d₂≈0.25n`)
needs `log₂p > 31.6` at `n=2^20`, above BabyBear's 30.9. So at 31-bit fields R2 contributes only
its unconditional degenerate carve-outs (scalar → `1/|𝔽|`, near-codeword → `0`), never the
worst/realistic generator sectors. No back-door contribution survives at 31-bit.

---

## 5. The spine question — what a FRI deployer does differently tomorrow

1. **Field choice (base vs extension).** The proved-past-Johnson frontier is a **base-field**
   property (R6). Widening the challenge *extension* (cheap) lowers the `n/|𝔽_e|` union term but
   moves neither `Λ_max` nor `γ*`. To get *proved* past-Johnson coverage you must enlarge the
   **base prime**: Goldilocks (64-bit) is the sweet spot among deployed fields (optimal among
   64-bit; `γ*` depends only on `log₂p, n`), and a native `~2^128` base (`21·2^124+1`) triples the
   strip at `n=2^24` at ~1-order-of-magnitude prover cost (`deployed_field_design_and_ledger.md`
   §3.3). **A BabyBear/KoalaBear deployer who wants *proved* (not conjectured) soundness past
   Johnson cannot get it by extension tricks — it requires leaving the 31-bit base.**

2. **Domain choice.** Pure 2-power multiplicative domains only (mixed radix admits coset
   condensates the fold cannot kill; R7). Circle-M31 and Binius-additive sit outside our
   multiplicative theory — a deployer on those domains should not import our strip; the additive
   case is *adversarially worse* (BKR native), the circle case is open pending the f=2 transfer.

3. **Parameter placement inside the covered strip — a research target, NOT a deploy-today
   recommendation.** For a Goldilocks/ethSTARK-class deployment, the *goal* is to place the
   proximity parameter at `δ* = 1−ρ−γ*` (top of the covered strip): a Goldilocks deployment at
   `n=2^20, ρ=1/2` would move from `δ_J=0.293` to `δ*=0.336` and prove the same target with 26
   fewer queries (13%). **But this is not proved-sound today.** The move rests on R1's *list-size*
   bound plus the list→proximity-gap transfer at `δ*`, and that transfer is **OPEN for the
   worst-case (high-degree) fold line** (only scalar/near-cw/low-degree lines are [THM], R2). So a
   deployer sitting at `δ*` now would be relying on an unproved proximity-gap statement, not a
   theorem — "no conjecture consumed" holds only *after* the transfer is discharged. Until then,
   Johnson (`δ_J`) is the honest proved radius. (Pushing all the way to capacity is both unproved
   and, per `FRI_TRANSFER.md` §5, self-defeating past the condensate-tax optimum `γ≈1/26`.)

4. **Setup inspection.** At deployed `n≥2^16, p≥2^31` the exceptional-prime screen is **not worth
   running** — accident density `<2^{−10}` (R7). The one live hygiene rule is structural: pure
   2-power domain. (The screen matters only for adversarially *planted* small fields, which the
   mining study found effectively impossible at deployed scale.)

5. **What remains conjecture, and exactly which one.** Deploying at capacity assumes the
   **up-to-capacity correlated-agreement / list-decoding conjecture** (BCIKS 8.4 / DEEP-FRI 2.3 /
   ethSTARK Conj 1 / WHIR 4.12), which is **disproved at the boundary** and must carry an explicit
   *constant* margin below `1−ρ` (a `Θ(1/log n)` margin is exactly the refuted scale,
   `security_bits_ledger.md` §4.3). Our covered strip removes the conjecture **only inside
   `(γ*,γ_J)` for Goldilocks-class fields, and only modulo the list→proximity-gap transfer** — the
   single named lemma (`ca_transfer_covered_cells.md` §3), whose fixed-word half is [THM] (R1) and
   whose **scalar / near-codeword / low-degree (`d₂ ≲ 0.8t`) line half is [THM] (R2)**, leaving the
   high-degree generator half — **which includes the general adversarial FRI fold line (`d₂ ≈ n/2`;
   covered only under the open child-rate degree-capping descent)** — = the arithmetic
   self-averaging conjecture = the campaign's one factor `log n`.

---

## 6. What is NOT claimed (the fence)

1. **We do not claim any deployed system is insecure.** Every statement is about *counting* and
   *which soundness is proved vs conjectured*. No adversary runtime, no attack. The capacity
   deployments are conjecturally sound; we price the conjecture, we do not break it
   (`FRI_TRANSFER.md` §6).
2. **We do not claim covered-strip bits for any 31-bit deployment.** The strip is EMPTY at the
   multiplicative 31-bit hosts BabyBear/KoalaBear for all `n≥2^16`; the m-lens covers only the
   low-weight sector, not the deployed `m≈ρn` worst case. **M31-circle is the one carve-out and it
   is still not a bits claim:** it has a nonempty `f=2` *list-size* budget (§2 CORRECTION
   2026-07-25, §7 table footnote), but the list→proximity-gap conversion is gated — and negative
   for the FRI-native fold shortcut — so no covered-strip *soundness bits* are claimed there
   either. Do not read R1 as covering RISC Zero / SP1 / Plonky3-small-field /
   Stwo.
3. **The (c) bits are conditional, and the FRI-relevant case is the OPEN half.** They require the
   list→proximity-gap transfer at `δ*`. R1 proves the *list size*; the transfer to the *soundness
   error* is [THM] only for the **scalar / near-codeword / low-degree (`d₂ ≲ 0.8t`)** line sector
   (R2), and gated on self-averaging for the high-degree sector — **which includes the general FRI
   fold line** (`d₂ ≈ n/2`, covered only under the still-open child-rate degree-capping descent,
   `cluster_count...§8`). So for the deployment-relevant object (the fold) the transfer is **open**,
   not proved. The table's (c) column is "what proved-past-Johnson list size buys *if* the transfer
   holds" — a research target, not a deployed guarantee.
4. **Absolute bits in §3 are leading-term.** They omit the additive commit-phase / interleaving /
   list-size terms (~20–25 bits), which is why they exceed the systems' published targets. Only the
   (a):(b):(c) ratio at fixed `s` is exact. For a system's true published bits, use its own formula.
5. **Circle STARKs and Binius are outside the multiplicative theory.** For M31-circle the f=2
   twisted covered strip is now WRITTEN (`circle_covered_strip_transfer.md`, 2026-07-23,
   judge-corrected): the abstract circle code carries a Goldilocks-budget strip (62-bit reading,
   [THM]-grade list size), but the *deployed* x-line/Chebyshev code numbers remain
   transport-conditional (x-line↔RS dictionary unaudited) — it prices the `N/A` cell, it does not
   overturn this fence. Additive/binary domains unchanged (BKR bad configs native — the contrast
   is adversarially *against* the deployer, not for).
6. **Stone/Stwo exact query counts are `[UNVERIFIED]`.** The rate and the capacity-pricing rule are
   `[VERIFIED src]`; the specific `s, ζ` used are representative, not the exact production values.
7. **STIR/WHIR are query-count optimizations, not regime changes.** We do not claim our theorem
   changes their asymptotics; it prices the per-query bit they amortize, identically to FRI.

---

## 7. Ledger

| claim | tag |
|---|---|
| R1 covered-strip past-Johnson list bound `Λ_max=Λ₀`, `γ*=(1+log₂n)/(2log₂p)`, margins 81–84 bits | **[THM]** `audit_norm_per_rung_PROMOTED.md` |
| R2 degree-stratified cluster [THM]: unconditional `ε_mca≤poly/|𝔽|` for scalar/near-cw/low-degree (`d₂≲0.8t`) lines ONLY; general FRI fold lines (`d₂≈n/2`) are the open self-averaging half; chain `ε_pg≤ε_ca≤ε_mca` | **[THM]** (low-deg sector; + LEAN bridge) `cluster_count_covered_cells_degree_stratified.md` §8 |
| R3 delineation `f=ord_n(p)`; missing log n = residue degree; `f=1` is the hard locus | **[THM]** (Frobenius) + **[DERIV]** `incomplete_splitting_delineation.md` |
| R4 saturation boundary = Crites–Stewart corrected boundary, identical to 6 decimals | **[VERIFIED, exact]** `crites_stewart.md` |
| every high-perf deployment prices each query as `log₂(1/ρ)` bits (capacity/conjectured) | **[VERIFIED src]** (ethSTARK, RISC0, SP1, Plonky3, Stone, Stwo) |
| ethSTARK: conj `s=41`@100b vs proven `s=104`@100b at ρ=1/4; `λ≥min{ζ+R·s,log₂|K|}−1` | **[VERIFIED src]** 2021/582 eq.19, Thm 3 |
| RISC Zero: BabyBear e=4, ρ=1/4, nqueries=50, θ=capacity, Conj 8.4/2.3 | **[VERIFIED src]** proof-system-in-detail.pdf |
| SP1 Turbo BabyBear conjectured 100b; SP1 Hypercube KoalaBear proven unique-decoding | **[VERIFIED src]** succinct docs |
| Plonky3 conj soundness = `log_blowup·num_queries + query_pow` (code comment) | **[VERIFIED src]** fri/src/config.rs |
| Stwo M31 circle, 96b conjectured; M31 has `v₂(p−1)=1`, no mult 2-power domain | **[VERIFIED src]** Stwo docs |
| STIR `O(log d+λ log log d)` vs FRI `O(λ log d)`; 114 vs 211 KiB @128b, deg 2^26, ρ=1/4 | **[VERIFIED src]** 2024/390 |
| Binius additive domains; BKR bad configs native; list-decoding regime up to Johnson | **[VERIFIED src]** 2023/1784, 2024/504 + `it_lens_for_fri_starks.md` §3.2 |
| conjectured→proven gap `(b)/(a)=2.00` at every rate | **[MEASURED]** = `security_bits_ledger.md` §1.2 |
| covered strip nonempty iff `log₂p≳60`; EMPTY at all 31-bit deployed fields; nonempty ethSTARK-p/Goldilocks | **[MEASURED]** `experiments/fri_pricing_table.py` |
| ethSTARK proven-mode: +25 proved *list-size* bits at s=104 from covered strip (δ*=0.578 vs δ_J=0.5) | **[DERIV from THM]** — soundness-bit conversion CONDITIONAL on list→gap transfer, OPEN for the worst-case fold line |
| recovery fraction of the factor-2 in the strip: ~15–27% depending on rate (≈18% at ρ=1/2, peak ≈27% near ρ=1/4; ~5–7% at ρ=1/16) | **[MEASURED]** `experiments/fri_pricing_table.py` |
| R2 low-degree [THM] sector is itself large-field-gated (`log₂p>31.6` even for descent-capped fold `d₂≈0.25n`) → 31-bit negative holds for R2 too | **[MEASURED]** (judge recompute, upheld) |
| circle-M31: f=2 twisted strip written (`circle_covered_strip_transfer.md`) — abstract-code Goldilocks-budget strip [THM-grade list size], deployed x-line numbers transport-conditional; Binius still N/A (opposite geometry) | **[DERIV + THM corpus budget]** |
| exceptional-prime screen negligible at deployed scale (`n³/p²<2^{−10}`) | **[MEASURED]** `deployed_field_design_and_ledger.md` §3.4 |

## 8. Caveats and followups

- **The single deliverable that converts (c) from conditional to unconditional** is the
  list→proximity-gap transfer at `δ*` in covered cells — [THM] for the scalar / near-codeword /
  low-degree (`d₂ ≲ 0.8t`) line sector (R2), but **OPEN (gated on self-averaging) for the general
  FRI fold line**, whose generator is high-degree (`d₂ ≈ n/2`). The concrete open sub-task: a
  descent argument capping the FRI fold generator's degree at child rate (`cluster_count...` §8,
  the `e₂`-dial) would land the *fold sector* — all a deployed FRI verifier actually needs — in the
  [THM] sector. **This is the highest-value FRI-native open task surfaced here, and until it is
  discharged the deployment recommendation (§5.3) is a research direction, not a deploy-today
  guarantee.**
  **RESOLVED 2026-07-23 — NEGATIVE (`descent_e2_dial_attempt.md`, judge-corrected per
  `judge_open_attack_round.md`):** the e₂-dial is **not turnable**. The degree-stratified theorem
  has exactly two [THM] escape sectors — **low-degree** and **low-weight/near-codeword** — and the
  worst-case fold generator's error part `e_o` is **high in both dual coordinates**: `deg e_o =
  n₂−1` for any non-antipodal error (measured exact at n=16/32/64, two primes), and `wt(e_o) ≈
  2δ*n` — a constant fraction, not sparse. The near-codeword carve-out genuinely *applies* to the
  fold line (via the peel identity) but is **vacuous**: its cost-0 radius `δ* + wt(e_o)/n ≈
  2–3·δ*` exceeds the RS covering radius `1−ρ`, so no qualifying word exists. All rescue branches
  collapse onto closed corpus negatives (packing bound exponential past Johnson; tower recursion =
  the list-object descent losing `log n`/rung). The OPEN case is precisely the
  **high-weight-odd-part / folding-vulnerable** fold line (`wt(e_o)/n > γ`; high degree is
  necessary but not sufficient), gated on **arithmetic self-averaging with no FRI-native
  shortcut** — the (c)-column's conditionality is irreducible by FRI-specific structure.
  By-product [THM]: the fold-peel identity `Fold_γ(c+e) = Fold_γ(c) + (e_e + γ e_o)` isolates the
  obstruction in the single object `e_o`.
  **PROTOCOL-LEVEL (2026-07-23, `deployment_reachability_amortization.md` +
  `multiround_union_soundness_audit.md`, `[VERIFIED src]`):** the negative is not a per-fold
  artifact — FRI's multi-round structure does NOT rescue it. FRI soundness is a *union* of
  per-round proximity gaps (ethSTARK Thm 3 = BCIKS Thm 8.3, error `∝ (Σᵢ tᵢ)/q`); BCIKS batching is
  within-round, not across the r independently-challenged rounds, so one un-provable fold-sector
  term (one "lucky laundering fold") breaks the union, and the laundered word is never re-caught.
  Q2: the gap is a **proof-gap, not a vulnerability** — worst-case `N̄ = O(n)` measured, no known
  attack (n ≤ 64 scale caveat). At-source re-read (`paper_readiness_verification.md`, [VERIFIED-ABSTRACT]):
  2026/858 proves soundness up to *capacity* via a list-size-avoiding route (its "halving" is a 2×
  query cost, NOT a δ/2 radius) so it **complements** our worst-case-list result, does not subsume it;
  2026/861 orthogonal; concurrent Jo 2026/1432 occupies the past-Johnson-MCA headline at a narrow
  O(1/n) radius (MCA-count, not our constant-width worst-case list strip). PDFs still blocked.
- **The circle-STARK transfer** (f=2 twisted covered strip for Stwo/M31) is **WRITTEN and the
  transport audit is DONE** (`circle_covered_strip_transfer.md`, `xline_rs_transport_audit.md`, both
  judge-reviewed): the deployed Stwo two-sided/Chebyshev code inherits the covered-strip Λ₀ list
  budget exactly (via the `z^d` isometry onto literal RS at dim K=2d+1, and the twin-coset =
  union-of-full-cosets Λ₀ transfer, Experiment D). So Stwo now stands on the **same footing as
  Goldilocks** for the worst-case **list-size** budget — the only remaining conditionality is the
  universal self-averaging soundness gate, identical to Goldilocks/ethSTARK. Residual: twin-coset
  block-free *rigidity* upper bound is strongly evidenced ([THM] fold-descent + exhaustive in-strip
  numerics incl. p=127) but the per-rung base case is OPEN (coupling-elimination route refuted); the
  structured Λ₀ *count* is proved.
- **Absolute-bit calibration**: a follow-up could plug our `−log₂Λ₀` and the commit-phase terms
  into ethSTARK's exact eq.10/eq.19 to produce the *system's-own-units* bit delta (rather than the
  leading-term comparison), sharpening the ethSTARK/Goldilocks recommendation to a production
  number.
- **Not re-audited at source this session**: the fibre↔codeword-list dictionary and 680 Thm 4.7 /
  Lemma 2.10 (RECALLED corpus); `lit_sweep25` prior-art skim on the degree-stratified theorem still
  outstanding before any publication novelty claim.
