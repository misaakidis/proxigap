# Flagship proof ledger — exact status of the load-bearing theorems

*2026-07-23. One place stating, for each flagship result, the EXACT hypotheses, what is proved
unconditionally `[THM]`, what is machine-checked in Lean, what is measured, and what is gated on C1.
Paper-critical: this is the honesty-of-status spine (`paper_v4_prep.md` §1 asks for it). Paper
numbering per `paper_v4_prep.md` §2 (T1..T5, C1). Sources cited per row; Lean status from the
sorry-audit in §7. No claim here that is not backed by a named source note or a Lean file.*

**Tag legend:** `[THM]` = paper-proved unconditionally (proof in the cited note) · `[LEAN k]` =
formalized, `k` = `sorry`/`admit` count in the relevant file(s) (0 = complete) · `[MEASURED]` =
numeric evidence only · `[DERIV]` = exact algebra · `[CONJECTURE]` · `[GATED: C1]` = unconditional
modulo the arithmetic self-averaging conjecture · `[OPEN]`.

---

## 0. The matrix (read first)

| # | result | unconditional? | Lean | the fence (what is NOT claimed) |
|---|---|---|---|---|
| **T1** | norm rigidity: each decimation step contributes a full `log p` | **[THM]**, audited *paper* proof | core `[LEAN 0]`; per-rung theorem is `proof_wanted` (statement-only, no proof — rests on paper) | not a prize *solution*; gives rigidity in the box, C1 still needed past the frozen strip |
| **T2** | v=1 law: mod-`p²` separation at half the T1 threshold | **[THM/DERIV]** | — (paper-proof) | on the measured rung-1 exception locus; `w=2` degenerate corner excluded |
| **T3** | delineation: missing `log n` = residue degree `f = ord_n(p)` | **[THM]** | Frobenius forcing verified `F_81` `[MEASURED]` | a *delineation*, not a prize attack; says nothing new about `f=1` directly |
| **T4** | degree-stratified cluster ⇒ unconditional MCA past Johnson | **[THM] low-degree sector only** | bridge `[LEAN 0]`, carve-outs `[LEAN 0]` | high-degree sector `[GATED: C1]`, now reduced (2026-07-23) to `\|Γ\|≤poly` (# live challenges) — deg is a red herring; RS-locator + second-moment routes proved DEAD; = C1 |
| **T5** | the `O(d₀)` agreement-level union | **[THM]** | — | a counting bound, not a proximity-gap by itself |
| **C1** | arithmetic self-averaging: quenched `Λ_max` = annealed over primes, no glass | **[CONJECTURE]** | — | THE open item; = the *corrected* convolution residual (`STATUS_convolution_residual_inequality.md`; the naive form is [RETRACTED]) |

**The single gate.** Everything unconditional stops at the *frozen strip* (above the melting curve,
`Λ_max = Λ₀` exactly). Past it, the only missing piece is **C1**, now sharply reduced to one
*corrected* inequality (verdict landed 2026-07-23, `STATUS_convolution_residual_inequality.md`): for
every `z ≠ 0` at in-phase `p`,
`Σ_{j≥1} N_{4j}(z)·C(n/4−j−1, m/4−j) ≤ Λ₀`, where `N_{4j}(z)` is a block-free seed-syndrome count one
size down — "the residue recursed." (The naive form `Σ_S C(n/4,(m−|S|)/4) ≤ Λ₀` is **FALSE** — it
over-counts; **[RETRACTED]**, see §6.) No other flagship result depends on an open conjecture.

---

## 1. T1 — norm rigidity `[THM]`

> **Statement (audited form, `audit_norm_per_rung_PROMOTED.md` §1).** Let `n = 2^v`, `1 ≤ w < n`,
> `γ = w/n`, `p ≡ 1 (mod n)`, `d₀` = least 2-power `> w`, `B = n/d₀`, `K = min(2m, n)`. If
> `log₂ p > (1/(2γ))(1 + log₂ K)` and `K ≤ w³/54` (or unconditionally `log₂ p > (3/(4γ))(1 + log₂ K)`),
> then every syndrome fibre is a single coset-exchange class: `Λ_max = Λ₀ ≤ C(B, ⌊B/2⌋)`, and the
> block-free stratum is `E_w`-injective. Per-decimation-step form: the bound is
> `A_r = (n_r/(4⌈w_r/2⌉))(1 + log₂ k_r)` at step `r`; **each decimation step contributes a full
> factor `log p`** to the rigidity.

- **Proof skeleton.** Norm `N(f_D) = Res(Φ_{n_r}, f_D) = ∏_{c odd} f(ζ^c) ∈ ℤ`. Two budgets:
  archimedean ceiling `|N| ≤ (2k_r)^{n_r/4}` (AM–GM over the `n_r/4` odd primitive factors) vs
  `𝔭`-adic floor `v_p(N) ≥ ⌈w_r/2⌉` (the odd window indices are distinct units, each contributing
  `≥1` at the same split prime). Ceiling `< p^{floor}` forces `N = 0`, i.e. `Φ_{n_r} | f_D`, i.e.
  `f_D` constant on `μ_{d₀}`-cosets. Descent over decimation steps `r` gives the per-step law. `[THM]`
- **Numeric.** `experiments/audit_norm_rung_independent.py` (norm as `Res(Φ_n, f_D)` via sympy,
  independent of the ring-arithmetic checker). `[MEASURED, corroborating]`
- **Prize box.** In the box the margin is **81–84 bits** of spare `log₂ p` over threshold
  (`audit_norm_per_rung_PROMOTED.md` §4; the older ~119/137-bit figures are superseded — see
  `paper_v4_prep.md` §5 resolution 1). `[THM + MEASURED]`
- **Lean.** `Proxigap/Rigidity.lean`, `Proxigap/PowerSumRigidity.lean` `[LEAN 0]` (genuinely proved);
  the per-rung theorem is recorded in `Proxigap/NormPerRung.lean` as **`proof_wanted`** (statement-only —
  no `sorry`, no proof, nothing added to the environment). So T1's `[THM]` status rests on the **audited
  paper proof**, not a Lean proof. (Correction 2026-07-23; see §7.)
- **Fence.** T1 freezes the crystal *above the melting curve*. It is not a prize solution: the box
  needs the frozen strip to reach the deployed `(n,w)`, and past the strip C1 is required.

## 2. T2 — the v=1 half-threshold law `[THM/DERIV]`

> **Statement (`witt_level3_and_fold_interlock.md` §0 Charge-1).** On the measured rung-1 exception
> locus, a depth-2 (mod-`p²`) accident is excluded at exactly **half** the T1 threshold: the fold
> sends an antipodally-symmetric difference `D` on `μ_n` to `D̄` on `μ_{n/2}` with halved window
> `w₁ = ⌊w/2⌋`, and `F_{2j'}(D) = 2·F̄_{j'}(D̄)` exactly, so odd folded-window coordinates pay
> `v_𝔭 ≥ 2` against the same archimedean cap — half the `p`-threshold.

- **Consequence.** The polynomial phase is `p > n^{Θ(1/γ)}`, **not** `p > Cn` — the separation
  survives to polynomially-large primes. `[DERIV]`
- **Fence.** Stated on the rung-1 exception locus; `w = 2` is the degenerate corner (excluded
  throughout). Level-3 (mod-`p³`) probe is **dead through level 3** `[MEASURED]` — no revival of the
  collective axis (same note §0 Charge-2).

## 3. T3 — delineation (the missing `log n` = `f`) `[THM]`

> **Statement (`incomplete_splitting_delineation.md` §1).** Because `δ_i ∈ F_p` and
> `φ(S_j(δ)) = S_{pj}(δ)` for Frobenius `φ`, a collision closes under `×p mod n`: the true defining
> set is the `p`-cyclotomic-coset closure `Ū = ⋃_{j≤w} {p^i j mod n}`. At `f = ord_n(p) = 1`
> (complete splitting, `n | p−1`) every coset is a singleton, `Ū = {1..w}` — no enlargement (the
> rank collapse of THE ROOT). For `f ≥ 3` the closure grows; `|Ū| ≈ (2/3) w f`, and the melting
> boundary scales `∝ 1/(f γ)`. **The corpus's missing factor `log n` is the residue degree `f`.**

- **Verified.** Frobenius forcing exact over `F_81` (`n=16, p=3, f=4`): 0 violations in 271,960
  closure evaluations; closure of `{1,2,3}` under `×3 mod 16` is `{1,2,3,6,9,11}`. `[MEASURED, exact]`
- **Fence.** A *delineation*, not a prize attack: everything gets *easier* as `f` grows and trivial
  at `f = Θ(log n)`. It says nothing new about `f=1` directly, but gives a second, arithmetic-side
  proof of the same phase boundary the heights `[THM]` found, and names the knob.

## 4. T4 — degree-stratified cluster theorem `[THM]` (low-degree) / `[GATED: C1]` (high-degree)

> **Statement (`cluster_count_covered_cells_degree_stratified.md` §0).** The cluster count `N̄`
> splits by the generator degree `d₂`. **Low-degree sector** (`d₂ < t`): the coset-dictionary
> reduction lands the cluster in the fixed-word list of the augmented code `RS[μ_n, d₂+1]`; when that
> is in-phase, `N̄ ≤ (d₀'−w')·C(B', ⌊B'/2⌋) = poly(n)`. Composed with the machine-checked
> line-decoding bridge `ε_mca ≤ (N̄⌊n/(t+1)⌋ + n L̄ + 1)/|F|` and the scalar / near-codeword
> carve-outs, this gives **unconditional** `ε_mca(C, δ*) ≤ O(n²)/|F|` past Johnson for the
> low-degree sector. **High-degree sector** (`d₂ ≥ t`, incl. the adversarial 680 template): no
> in-phase RS superset — the bound is vacuous; the worst-case-`f₂` gap is exactly C1.

- **Lean.** The line-decoding bridge (`Proxigap/LineDecoding.lean`, `ListToMCA.lean`,
  `TwoTierMCA.lean`, `CurveDecoding.lean`) is `[LEAN 0]`; the degenerate carve-outs
  (`mcaBadFrac_le_of_scalar`, `mcaBadFracProx_eq_zero_of_near_codeword`) are `[LEAN 0]`. The
  machine-checked bridge is load-bearing and complete.
- **Fence (load-bearing).** The *naive* cluster lemma is **FALSE** on raw lines — the scalar and
  near-codeword carve-outs are required, not cosmetic. The high-degree sector is `[GATED: C1]`; it
  is not an independent open problem, it is "the one factor `log n`" (= C1).
- **Sharpened (2026-07-23, `STATUS_high_degree_line_sector.md`).** The high-degree sector now has a
  **degree-independent reduction `[THM]`**: `N̄ ≤ |Γ|·Λ₀`, `Γ = {γ : ∃c∈C, agr(c,f₁+γf₂)≥a}` = the
  **live challenges**, `Λ₀ = O(n)` the per-word frozen-strip list (a `[THM]`). This keeps `C`
  in-phase and localizes **all** difficulty into `|Γ|` — `deg f₂` is a **red herring** — sidestepping
  the augmented-code obstruction. So the sole open sub-claim is `|Γ| ≤ poly(n)`, which **is** the
  convolution residual `N_{4j}(z)` of `STATUS_convolution` §3 (a divisor-of-`Xⁿ−1` hitting count) —
  *one problem, not two*. Two attack families proved **DEAD** `[THM negatives]`: the RS-locator /
  resultant route is **vacuous** past unique decoding (the syndrome window is too short for a
  Hankel minor); the **second-moment / any bounded-order concentration** is impossible (needs
  `Ω(n)` moments = the full worst case). The `e₂`-axis has a genuine **middle gap** (width
  `2δ−(1−ρ)`) past unique decoding where neither Lean carve-out applies — the deployed worst-case
  fold line can sit there. Deployed FRI fold reduces *generically + conditionally* to Lemma A2, not
  unconditionally (consistent with the parallel agent's descent-negative and
  `deployment_reachability_amortization.md`).

## 5. T5 — the `O(d₀)` agreement-level union `[THM]`

The block-free stratum's contribution over agreement levels unions to an `O(d₀)` term
(`union_tightening_and_z0_emptiness.md`). A counting bound feeding T4's `n L̄` term; not itself a
proximity-gap statement. `[THM]`

## 6. C1 — arithmetic self-averaging `[CONJECTURE]` — the only open gate

> **Statement (amended, `HANDOFF.md` §2, `NAME_v2_assessment.md`).** Over the prime ensemble the
> quenched worst-case `Λ_max(p)` equals the annealed/typical value up to a **sparse, classified,
> bounded** exceptional family of primes — "no glass phase" — past the Johnson radius.

- **Reduced to one inequality (corrected 2026-07-23).** The convolution-residual workflow
  (`STATUS_convolution_residual_inequality.md`) landed a retraction + a sharpened reduction:
  - **[RETRACTION]** the naive bound `Σ_{S: p(S)=z} C(n/4,(m−|S|)/4) ≤ Λ₀` is **FALSE** — the
    activity `C(n/4,·)` over-counts (lets the condensate reoccupy the seed's `τ(S)` touched cosets).
    Exact witnesses (`n=16,m=12,p=1153`: literal `15 > Λ₀=4`; true `G=1`). The honest activity is
    `C(n/4 − τ(S), (m−|S|)/4)` (the exact fibre decomposition, now `[THM]`).
  - **[REDUCED to C1]** with the correction, `Λ_max = Λ₀` reduces to: for every `z ≠ 0` in-phase,
    `Σ_{j≥1} N_{4j}(z)·C(n/4−j−1, m/4−j) ≤ Λ₀`; for `m ≤ n/2`, log-concavity collapses this to a
    total-seed-count bound `Σ_{j≥1} N_{4j}(z) ≤ (n/4−m/4+1)/(m/4)`. `N_{4j}(z)` is a syndrome-fibre
    count one size down. This IS C1 (a max-over-`z` statement; combinatorics gives only the mean, the
    mean→max gap is exactly the arithmetic equidistribution C1 asserts). `[REDUCED valid = THM; the
    sub-claim OPEN]`.
  - **In-phase is mandatory:** `(i)` fails out-of-phase (`p=97,113`; `Λ_max > Λ₀` at `z≠0`), so this
    is a phase statement, not a regime-free inequality. `[MEASURED, exact]`.
  - **Refinement (2026-07-23, `STATUS_…` §6):** above the **T1 block-free-injectivity threshold** the
    reduced sub-claim is **closed unconditionally** — `N_{4j}(z) ≤ 1` (T1) plus the Pascal identity
    `Σ_{j≥1} C(B−j−1,a−j) = C(B−1,a−1) < Λ₀`. So it is C1-open **only below** that threshold (three
    regimes measured: melted / intermediate `Λ_max=Λ₀`-but-non-injective / fully injective).
  - **Bookkeeping question RESOLVED (2026-07-23, from `audit_norm_per_rung §4`, not memory):** the
    deployed prize-box prime is `≈ 2^{199.9}` (≈200 bits), **above** both the injectivity threshold
    (≈146 bits at ρ=1/16, γ=0.15) and the list-size constraint (≈172–175 bits). Therefore **the
    fixed-word `Λ_max = Λ₀` at the prize box is a THEOREM** (T1 frozen strip + Pascal) — **not** gated
    on C1; the deployed base code is inside the frozen strip. **C1's genuine residual is exactly the
    T4 high-degree line sector**, where `C+⟨f₂⟩` (high-degree `f₂`) has no in-phase RS superset and so
    sits outside the frozen strip *for any `p`* — the one object that cannot be brought above the
    injectivity threshold. "In-phase" = "above the injectivity threshold" is precisely the hypothesis
    T1+Pascal needs, and the high-degree augmented code is the sole place it fails. Consistent with
    `cluster_count_…degree_stratified.md` §0. `[RESOLVED: fixed-word = THM at deployment; C1 = T4 high-degree sector only]`.
- **Evidence.** Exceptional family `{1217,1249,2113,2273,2657}` at `n=32` classified, `Λ_max` stays
  2; resultant discriminator predictive 5/5; capacity law Poisson-exact; adversarial parameter
  mining: planted-defect fields effectively impossible, defender wins. `[MEASURED]`
- **Two-track verdict (2026-07-23, `self_averaging_gate_after_two_tracks.md`).**
  - **Spin-glass/concentration route FORECLOSED `[DERIV]`.** No rigorous self-averaging tool
    (Guerra–Toninelli, Pastur–Shcherbina/Efron–Stein/McDiarmid, Ghirlanda–Guerra, ALR/KP) transfers:
    the arithmetic disorder is a single object with no i.i.d. block, and — the deepest reason —
    `Λ_max = max_z G(z)` is an **extremal / order-parameter** functional (the arithmetic analogue of
    `P(q)`, which is exactly what does *not* self-average in a glass), so concentration collapses the
    *mean* (= the annealed `A`, already owned) and recovering `max_z` costs a `~p²`-fibre union bound
    `≥ log p` = the one factor `log n`. Confirms + deepens T3 (second-moment impossible).
  - **Evidence-honesty correction `[RETRACTION-adjacent]`.** The affirmative evidence for C1 is
    **thinner than the headline suggested**: the "adv680 `N̄ = O(n)` harmless floor" measures a
    **near-codeword carve-out** generator (indicator, deg `n−1`, half weight), **not** the actual open
    family (high in BOTH degree and weight, where the carve-out is vacuous). The open family itself has
    **no direct worst-case measurement at separating scale**. The Track-3 "growth-law evidence for C1"
    is withdrawn (measured a counting convention on the wrong generator). Honest stance: no
    counterexample, clean structure, plausible truth, but **located doubt at the `max_z` step**.
- **First CORRECT open-family measurement (2026-07-23, `open_family_gamma_computation.md`).** Redone
  on the **right object** (sporadic `N̄` off `Z(f₂)` + `|Γ|`, not raw total) and the **right generator**
  (far-from-`C`, high in *both* coordinates; adv680 excluded as a labeled carve-out control), all four
  Track-3 traps audited-avoided. Result: `|Γ|` and `N̄` are **flat — `O(1)`, log-log slope `α=0.000`** —
  across `n=16/32/64`, and the `p`-robustness sweep plateaus at `1` across three decades of `p` (the
  quenched value, not an artifact); the reduction `N̄ ≤ |Γ|·Λ₀` held in every non-blowup cell. So the
  earlier "no measurement of the open family" gap is **filled at accessible scale, and it leans FOR C1**
  (no uptick). Caveats (binding): `n≤64` still **cannot separate poly(n) from `O(1)`** (not a separation,
  not a proof); and at deployed `ρ=1/2` the coset-leader sporadic `N̄ ≡ 0` (`a > n−k`, boundary-degenerate),
  so the flat evidence is mostly `k=2,4` / `ρ≈1/4`. `[MEASURED, exact — replaces the retracted Track-3
  evidence]`
  - **`[FLAG] RESOLVED (2026-07-23, `lean_Nbar_convention_resolved.md`).** `LineKernel`
    (`LineDecoding.lean` L248–252) defines `N̄` as the **sporadic/cluster count**
    `{c : ∃γ, sporAgr(f₁,f₂,γ,c) ≥ t+1}` (agreement *off* `Z(f₂)`) — the **post-split** count, NOT the
    raw total-agreement count. Track-3's `Θ(p)` used *total* agreement (a different object, the
    persistent/near-codeword family), discharged by `L̄` + codeword-translation invariance
    (`mcaErrorLE_of_lineKernel_upToTranslation`). The rs-locator reduction `N̄ ≤ |Γ|·Λ₀` uses the
    *sporadic* count too — so it, and `|Γ|≤poly = C1`, are on the **right object**; the gate is
    unchanged. Only a one-line wording fix to `cluster_count …§4` ("codeword translation") remains,
    non-blocking.
  - **Live routes (only these):** degree-6 character-SDP (positivity), big-monodromy Layer-2, and a
    correctly-defined `N̄` on a genuinely-two-coordinate generator at a native `~2^128` field
    (`n=2^12–2^16`). `[OPEN]`
- **Provability flag.** `⟨SDP-3⟩` (level-3 character SDP) gates whether C1 is *provable* by the SOS
  route; parked (environment-limited), cited "measurement in progress" (`paper_v4_prep.md` §1).

---

## 7. Lean sorry-audit (honest formalization status)

**CORRECTED 2026-07-23 (my earlier audit here was WRONG — a false-precision error; caught by the
C1-convergence sweep and re-verified at source).** The repo is **genuinely `sorry`-/`admit`-/
`axiom`-free (0 real sorries)**. The "16 files carry a sorry" I wrote earlier counted the **`sorry`
token in docstring prose** — the files literally say "Builds; zero `sorry`", and `grep` for an
actual proof-term sorry (`:= sorry` / `by sorry` / standalone) returns **0**. `native_decide` is the
only elevated-trust tactic used.

- **Fully machine-proved (real 0-sorry proofs), load-bearing:** the line-decoding bridge
  (`LineDecoding`, `ListToMCA`, `TwoTierMCA`, `CurveDecoding`), core rigidity (`Rigidity`,
  `PowerSumRigidity`), `Johnson`, `ProximityGap`, `Interleaving`, `Converse`/`CosetVanishing`,
  `Condensate`/`Converse` count, the MCA carve-outs, `Instances/*`, and the char-0 assembly files
  (`Char0Fibre`, `DiagonalCount`, `WickLayer`, etc. — all "builds, zero sorry").
- **`NormPerRung.lean` is `proof_wanted`, NOT a `sorry`:** it records the norm-per-rung / v=1 /
  fold-identity theorems as **statements without proofs** (via the `proof_wanted` command, which adds
  nothing to the environment and emits no `sorryAx`, preserving the 0-sorry discipline). So these
  specific theorems are **declared but not machine-proved**.

**Honest headline (corrected):** the machine-checked line-decoding bridge (T4 soundness) and core
rigidity are **genuinely Lean-proved (0 sorry)**. But **T1 (norm-per-rung) itself is `proof_wanted`
— its `[THM]` status rests on the AUDITED PAPER PROOF, not a Lean proof** — and the two headline
2026-07-23 closures (the frozen-strip sub-claim and the fixed-word prize-box `Λ_max=Λ₀`) inherit that
"audited paper theorem, not Lean-checked" caveat. State it this way in the paper.

---

## 8. What a reader should take away

1. Unconditional, machine-checkable: worst-case list decoding / proximity gaps PAST the Johnson
   radius for the frozen strip (T1) and the low-degree / FRI-folding sector (T4), with the soundness
   bridge in Lean.
2. Everything past the frozen strip and the high-degree sector reduces to **one** conjecture, C1,
   itself now reduced to a single self-similar coset-count inequality.
3. The physical/magnetic/holographic framing is NOT among the above — it is the paper's language
   (Hamiltonian, spectral gap, RG) plus a fenced analogy appendix; the contribution is the
   arithmetic soundness math in this ledger.

## 9. Positioning vs concurrent work + deployment status (added 2026-07-23)

**The positioning that survives prior-art (the honest headline).** The paper must NOT claim
"first past-Johnson MCA" — concurrent work **Jo, ePrint 2026/1432** owns that
(`concurrent_jo_1432_readthrough.md`, `[VERIFIED-ABSTRACT]`; PDF Cloudflare-blocked). Jo proves, for
RS on **arbitrary** evaluation sets, an unconditional MCA bound at Johnson + a *fixed* `h` steps
(`ε_mca = O_{r,h}(K⁶/q)`) — but only **`O(1/n)` past Johnson** in relative radius. The precise,
defensible framing this forces is stronger, not weaker:

> **Our contribution is the *arithmetic surplus*.** A general (non-arithmetic) method stalls a hair
> past Johnson (`O(1/n)`, Jo). The smooth-`μ_n` **arithmetic** (T1 norm rigidity, T3 the `f=ord_n(p)`
> delineation) buys a **constant-width** strip with worst-case *list-size equality* `Λ_max = Λ₀` —
> exactly the gap between the general-method boundary and what the domain's structure delivers. Jo
> marks the boundary; we are the surplus above it. `[DERIV, positioning; VERIFIED-ABSTRACT for Jo]`

**Novelty (paper-readiness sweep, `paper_readiness_verification.md`):** core claim = **PARTIAL-OVERLAP**.
Ours-and-unmatched: worst-case `Λ_max=Λ₀` across a *constant-width* strip (T1); the norm-rigidity
mechanism; the `f=ord_n(p)` delineation (T3). Not ours: the open problem itself, and
first-past-Johnson-MCA (concurrent Jo). The three "exact bridges" (Kyber incomplete-NTT=`f=2`,
RS/MDS=AME perfect tensors, Circle-STARK=`f=2` twist) are `[VERIFIED src]` prior-art restatements —
framing, not contribution; sole novel bridge-item = the circle-vs-Kyber degenerate-Frobenius
contrast `[COMPUTED]`.

**A fresh C1 lead from Jo (for the open gate, §6).** Jo's theorem quantifies over *every* affine line
— **including the high-degree fold line** T4's descent isolated — so it proves, unconditionally *at
the boundary* (`h` fixed), exactly the object C1 conjectures *across the strip*. This (a) confirms the
object is **not intrinsically un-provable**, and (b) reframes C1 as **"widen a Johnson+`O(1/n)` bound
to constant width"** = push Jo's fixed `h` to `h=Θ(n)`, controlling the `h`-scaling of the `O(K⁶)`
bad-parameter-locus degree. Top borrow candidate: **Jo's per-line bad-parameter degree count ×
our `μ_n` norm-rigidity**. `[HEURISTIC — gated on obtaining the Jo PDF to read the engine]`

**Why this is now THE lead (moment routes exhausted, `self_averaging_synthesis_2026-07-23.md`,
judge-verified).** The 2026-07-23 synthesis round proved the **moment/second-moment family is a
dead end**: the exponential-moment (MGF) sufficient-lemma that would close C1 is, at the
Chernoff-optimal order `s*=Θ(n log q)`, `Ω(n)`-moment control — which `STATUS_high_degree` §T3
proves **equals the full worst case**. So the "clean sufficient lemma" is *as hard as C1 itself*,
and every **bounded**-order moment is strictly too weak (`√M` vs `log M` dichotomy). This is a
durable **[THM, negative]** — it pins exactly why the `mean→max` step resists — and it means the
internal-moment attack is closed. The **degree-count route (Jo × norm-rigidity)** is therefore the
standing fresh lead; the round produced **no counterexample** (`n≤64`, licenses nothing asymptotic)
and **no advance** (a prior "n=256, 4× deeper" headline was a fabrication, **[RETRACTED]** by the
judges).

**Probe of the degree-count route (2026-07-23, `jo_degree_count_route.md`) — INCONCLUSIVE-AT-SCALE,
with two corrections that keep it precisely alive:**
- **[DERIV, correction — softens the "moment routes corner C1" framing above]** The moment-wall does
  **NOT** transfer to the degree-count route. At Johnson the excess `a−K = Θ(n)` already, yet Jo
  *proves* `O(K⁶)` there — so his algebraic-degree engine is strictly **stronger** than any moment
  bound, and the moment argument that killed the internal route would falsely kill Jo's own proven
  fixed-`h` result. So "all internal routes dead ⟹ C1 cornered" is too strong: the degree-count route
  is genuinely open, not a third dead end.
- **[DERIV + MEASURED, sobering]** The open object — the bad-parameter count `|Γ|` for the high-degree
  fold line — **is the moving cluster `N̄`**, which **T1/T3 norm-rigidity provably do NOT reach** (they
  bound only the fixed-word slice `Λ₀`; measured, `Λ₀ ≤ 6` is a negligible `O(1)` slice of `|Γ| ~
  2.7·10⁴`). So closing C1 by this route needs Jo's **actual `O(K⁶)` engine** (or a new
  degree-bounding tool), not norm-rigidity alone — the "× norm-rigidity" in the borrow candidate is
  aspirational until the engine is read.

**UPDATE — Jo PDF now read in full (`jo_1432_fulltext_audit.md`, `[VERIFIED source]`).** The engine
is **agreement-set shortening**, and the "borrow Jo's engine × norm-rigidity" idea is **RETRACTED**:
shortening `t=Θ(h)` coordinates gives an exponential transfer `r^{Θ(h)}` (Jo's own §5.4 barrier), and
shortening `μ_n` **destroys the subgroup structure** norm-rigidity needs — the two are incompatible,
not composable. Two upgrades: (a) **positioning** — Jo §5.4 states our *exact* target ("a positive
constant relative improvement beyond Johnson on a prescribed smooth subgroup, small bad-count …
progress requires new structural information about agreement sets on smooth domains") as HIS main
open problem, so our arithmetic-surplus framing is his boundary, not just ours; (b) **refined C1
lead `[HEURISTIC]`** — the fold `μ_n→μ_{n/2}` as a structure-preserving substitute for shortening.

**RESOLVED — fold-as-shortening FORECLOSED (`fold_as_shortening.md` + `judge_fold_as_shortening.md`).**
The fold cannot substitute for shortening: shortening *raises* the rate to land within-Johnson; the
fold *preserves* the rate and, by the exact identity `2δ_J − δ_J² = 1−ρ`, folds a parent at Johnson
generically to **exactly capacity in one step** (every rate/scale) — the wrong direction, overshooting
the whole strip. (The `|Γ|`-transfer arm is weaker/related-object; the overshoot arm is airtight.)
Every algebraic decimation is `≥2`-to-1 and overshoots *more* (`1−ρ^{d/2}`), and ECFFT abandons `μ_n`
(forfeits norm-rigidity) — so **no reduction variant works**.

**Net (judge-corrected — the earlier "maximally cornered / one live thread" was an OVERCLAIM).** What
is foreclosed is the **structure-preserving-REDUCTION subspace** (shortening ∪ fold). C1-the-inequality
stays **OPEN**, and the corpus's **#1/#2 DIRECT vehicles are untouched and live: the degree-6 SDP-3 and
the big-monodromy Layer-2** (neither is a reduction; both attack the coset-count inequality of §6
directly). The one-factor-`log n` wall on the `N̄`/gas slice is real, but only the *reduction approaches*
to it are closed; the direct attacks are the standing leads.

**Deployment status (this session, all judged).** The unconditional T1/T4 results, priced against
real deployed FRI (`fri_deployment_benchmark.md`, `ethstark_absolute_bits.md`): the covered strip is a
*proved third radius* between Johnson (proved, ½ bits/query) and capacity (conjectured-and-disproved-
at-boundary, full bits) — worth ~30% fewer queries in ethSTARK's own units (104→74 @ 100 bits),
**conditional on C1 for the deployment-relevant fold line** (soundness conversion), unconditional for
the low-degree sector. Empty at 31-bit long domains (field-gating `γ*<γ_J`, independent of C1);
revived at short DAS codewords; Stwo/Circle-M31 gets a Goldilocks-equivalent deployed list-size budget
(transport `[THM-grade]`, twin-coset count `[THM]`, rigidity upper bound strongly-evidenced-with-open-
base-case). Protocol-level: FRI's multi-round structure does **not** rescue the fold sector
(`multiround_union_soundness_audit.md`, `[VERIFIED src]` BCIKS union) — the conditionality is a
proof-gap, not a vulnerability (`N̄=O(n)` measured, no known attack, `n≤64` scale caveat).
