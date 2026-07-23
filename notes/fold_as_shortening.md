# Can the FRI fold substitute for Jo's agreement-set shortening? — the refined C1 lead, adjudicated

*2026-07-23, Track-A depth agent (FRI). Charge: rigorously assess the refined lead from
`jo_1432_fulltext_audit.md` §3 — can the FRI fold (decimation `μ_n → μ_{n/2}`) replace Jo's
agreement-set shortening as the "move below Johnson" reduction, with the per-fold transfer controlled
by norm-rigidity (`log p`/fold, T1) instead of the exponential combinatorial `C(n,t)/C(T,t)`? Jo's
engine read in full at source (`scratchpad/jo1432.txt`; Thm 2.3, 3.1, 3.2, Cor 3.3, Thm 3.4, §5.4).
Tools: norm-rigidity T1, the covered-cell cluster machinery, and the KNOWN fold-descent result
`fold_descent_contraction.md`. New numeric: `experiments/fold_radius_check.py`. Companions:
`descent_e2_dial_attempt.md`, `jo_degree_count_route.md`, `cluster_count_covered_cells_degree_
stratified.md`, `multiround_union_soundness_audit.md`. Per `RESEARCH_METHODOLOGY.md` §7. No file
modified; no commit.*

---

## CORRECTION 2026-07-23 (post independent-judge review; `judge_fold_as_shortening.md`)

*Per `RESEARCH_METHODOLOGY.md` §6 — recorded, not silently rewritten. The judge confirmed the
OBSTRUCTION is SOUND (the standard 2-power FRI fold is genuinely foreclosed as a shortening
substitute) and the localization (Λ₀ unconditional, failure on N̄/gas) is clean. One MAJOR framing
overclaim is retracted; three arms are sharpened:*

- **[MAJOR — retract "maximally cornered from four independent angles"].** This note closes ONLY the
  **structure-preserving-reduction subspace** (raise-rate shortening ∪ rate-preserving fold) as a
  route to constant-width-past-Johnson on smooth `μ_n`. It does **NOT** corner **C1 the inequality**,
  which remains **OPEN** (`FLAGSHIP_PROOF_LEDGER.md` §6, `self_averaging_synthesis_2026-07-23.md` §1),
  with the corpus's **#1/#2 ranked DIRECT vehicles — degree-6 character-SDP (SDP-3) and big-monodromy
  Layer-2 — untouched by this negative and still live.** The "four angles" tally was also wrong:
  moments + fold-descent are **two faces of ONE** self-averaging wall; Jo-shortening is a
  **different, EXPONENTIAL** barrier (about a different method on general `L`, not our arithmetic);
  the `e₂`-degree route is **INCONCLUSIVE, explicitly not a corner** (`jo_degree_count_route.md` §0).
  Corrected status: *the reduction routes are foreclosed; C1 stays open via the direct routes.*
- **[MINOR — wrong-direction arm, strengthened].** Lead with the **exact identity `2δ_J − δ_J² =
  1−ρ`**: a parent at Johnson folds **generically to exactly capacity**, at every rate and every
  scale (+ monotonicity of `δ↦2δ−δ²` ⇒ any parent *strictly* past Johnson folds *past* capacity).
  The `δ_J > γ_J` inequality is true but **not** the operative reason; demoted to a secondary remark.
- **[MINOR — transfer arm, softened].** The §3 `|Γ|=N̄` transfer-blowup imports
  `fold_descent_contraction`'s `Λ_max` law onto a **related-but-distinct** object, in mild tension
  with `jo_degree_count_route`'s "inconclusive" on that same `|Γ|`. Re-tagged **[DERIV, related-object
  — weaker than the wrong-direction arm]**; the foreclosure rests **primarily on the airtight
  wrong-direction/overshoot arm**.
- **[MINOR — ECFFT/non-2-power hatch, more foreclosed].** Every algebraic decimation is `≥2`-to-1;
  the 2-to-1 fold **already** overshoots to capacity, and **higher radix overshoots MORE**
  (`δ'=1−ρ^{d/2}`, e.g. `d=3,4,8 → 0.875,0.9375,0.9961` at ρ=¼) — so "higher-radix ⇒ smaller jump"
  is **backwards**; and ECFFT abandons `μ_n`, forfeiting norm-rigidity = reproducing shortening's
  smoothness loss. It is *more* foreclosed, not a live lead.

*(The `δ'=δ` non-growth exception is the already-discharged antipodal/near-codeword carve-out, now
named. The two "independent reasons" in §0 below are retained but re-scoped: reason 1 (overshoot) is
airtight and primary; reason 2 (transfer) is a weaker related-object arm.)*

---

## 0. Verdict, front-loaded

> **OUTCOME: (b) OBSTRUCTION. The standard 2-power FRI fold does NOT substitute for Jo's shortening:
> it fails even before the transfer question — the fold moves the radius the WRONG way (airtight),
> with a weaker supporting transfer arm.** This forecloses the **structure-preserving-reduction
> subspace** — the two candidate reductions to constant-width past Johnson, Jo's combinatorial
> **shortening** (exponential transfer, and it destroys smoothness) and our arithmetic **fold** (wrong
> direction) — **but does NOT corner C1 the inequality** (which stays open; see scope note below).
>
> **Scope, stated up front:** this closes the **structure-preserving-reduction subspace**
> (shortening ∪ fold), *not* C1 the inequality. **C1 remains OPEN**, its live attacks being the
> corpus's #1/#2 **direct** vehicles — degree-6 character-SDP (SDP-3) and big-monodromy Layer-2 —
> which are not structure-move reductions and are **untouched** by this negative.
>
> 1. **Direction / overshoot [DERIV + MEASURED — the AIRTIGHT, PRIMARY disqualifier].** Shortening's
>    mechanism is a **rate INCREASE**: removing `t` coords sends `(n,K) → (n−t, K−t)`, raising the rate
>    so a fixed past-Johnson budget lands *within* the shortened code's Johnson boundary — the regime
>    where BCHKS (Jo Thm 2.3) gives a poly bound. The fold **PRESERVES the rate**: `(n,K) → (n/2, K/2)`,
>    child rate `= K/n`. By the peel the generic child error is `δ' = 1−(1−δ)² = 2δ−δ²` (the `ν→ν²`
>    support law; `δ'=δ` only for fibre-paired = antipodal error = the already-discharged
>    near-codeword carve-out). The **exact identity** `2δ_J − δ_J² = 1−ρ` (all rates, all scales)
>    means **a parent at Johnson folds generically to EXACTLY capacity**; by monotonicity of
>    `δ↦2δ−δ²`, any parent *strictly* past Johnson folds *past* capacity, and the nearest-codeword
>    distance saturates at the covering radius. **Measured** (`fold_radius_check.py`, exact): `δ=δ_J →
>    δ'≈1−ρ` in one step, jumping the whole strip. A recursion through a child at the covering radius
>    (KKH/Crites–Stewart-refuted, bad-count saturated) is **vacuous**; and there is no "partial fold"
>    to tune the landing. **This arm is airtight and is the foreclosure.**
> 2. **Transfer arm on the moving cluster [DERIV, related-object — WEAKER than arm 1].** Even granting
>    a fold-descent framing, the descent multiplicity for the **`Λ_max` counting object** is
>    super-constant: `fold_descent_contraction.md` proved (measured tight) `Σ_u log₂ C_u ≈ n/p^γ`,
>    needing `p ≥ n^{1/γ}` where the truth needs `p ≥ 2^{1/γ}` — the gas re-pays the fibre-multiplicity
>    entropy at each of the `log n` rungs. **Caveat (do not overstate):** that law is proven for
>    `Λ_max` on `μ_n`, a **related-but-distinct** object from the bad-parameter count `|Γ|=N̄`;
>    `jo_degree_count_route.md` leaves the `|Γ|`-transfer's `h`-scaling **inconclusive**. So this arm
>    is a `[DERIV, synthesis]` importing the `Λ_max` law onto `N̄`, not a co-equal `[THM]`-grade corner.
>    T1's "`log p` per fold" provably bounds only the fixed-word fibre `Λ₀` (a negligible slice, `≤ 6`
>    of `|Γ| ~ 2.7·10⁴`). **The foreclosure does not depend on this arm** — arm 1 alone closes it.
>
> **The honest localization (clean, per the judge):** the fold *does* give a poly transfer on the
> `Λ₀` slice — that is exactly why the low-degree/scalar/near-codeword sectors are `[THM]`. The
> failure is precisely and only the `N̄`/gas slice, identical to the descent and degree-count findings.
> The negative does **not** strengthen the positive; it closes a *strategy* (reduce below/past
> Johnson by a structure move), leaving C1 open for the direct routes.

---

## 1. Jo's shortening at source — the mechanism, and the open problem it names `[VERIFIED source]`

**The shortening map (Jo §3.1, Lemma 3.1).** For `C = RS_{<K}(F,L)` and `S ⊆ L`, `|S| = t < K`:
subtract the interpolant of `w|_S`, divide by the vanishing polynomial `P_S`; the result `Q_S(w)`
lives on `L∖S` and `Q_S` sends `RS_{<K} → RS_{<K−t}`. Badness is preserved: a bad `z` witnessed by
`A` with `S ⊆ A` is bad for `C_S = RS_{<K−t}(F, L∖S)` at the same budget `E`, with shortened
agreement threshold `T−t`.

**The transfer (Jo Thm 3.2).** `B_C(E) ≤ [C(n,t)/C(T,t)] · max_{|S|=t} B_{C_S}(E)`. The factor
`C(n,t)/C(T,t)` is "the price of not knowing which coordinates occur in a bad witness"; for **fixed
`t`** and `T = Θ(n)` it is `O(1)`.

**Crossing Johnson via RATE INCREASE (Jo §3.2, eq 13; Thm 3.4).** Shortened parameters
`(N, d_t, T_t) = (n−t, K−1−t, T−t)`; the shortened Johnson surplus `T_t² − N·d_t = T²−nd +
t(n+d−2T)` is **linear in `t`** with positive coefficient `n+d−2T > (√r−1)²K−1`. Starting **negative**
(past parent-Johnson), it becomes **positive** (within `C_S`-Johnson) once `t = t_{r,h} =
⌊2h√r/(√r−1)²⌋ + 1 = Θ(h)`. Then BCHKS's below-Johnson bound (Thm 2.3) gives `B_{C_S}(E) = O_{r,h}(K⁶)`,
and the fixed-`t` transfer is `O(1)` — yielding `B_C(E) ≤ A_{r,h} K⁶` at `h` steps past Johnson.

**The barrier at constant width (Jo §5.4, verbatim `[VERIFIED source]`):**
> *"The main unresolved problem is asymptotic: obtain a positive constant relative improvement beyond
> Johnson for Reed–Solomon codes on a prescribed smooth subgroup while keeping the bad-parameter
> count sufficiently small. Shortening `Θ(n)` coordinates incurs an exponential transfer [factor].
> Progress therefore requires new structural information about agreement sets on smooth domains."*

At `h = Θ(n)` (constant width) `t = Θ(n)`, transfer `C(n,t)/C(T,t) ≈ r^{Θ(t)} = r^{Θ(n)}` —
exponential — for **any** `L`. And shortening `μ_n` on `t` points yields `μ_n∖S`, **no longer a
subgroup** — so it *destroys* the arithmetic norm-rigidity needs. (This retracts the earlier
"borrow Jo's engine × norm-rigidity"; the engines are incompatible.) `[DERIV = Jo §5.4]`

---

## 2. The fold ↔ shortening dictionary, made precise `[DERIV]`

| axis | Jo shortening (remove `t` coords) | FRI fold (decimate `μ_n → μ_{n/2}`) |
|---|---|---|
| code map | `RS_{<K}(L) → RS_{<K−t}(L∖S)` | `RS_{<K}(μ_n) → RS_{<K/2}(μ_{n/2})` |
| length, dim | `(n−t, K−t)` | `(n/2, K/2)` |
| **rate** | `(K−t)/(n−t)` **> K/n (INCREASES)** | `(K/2)/(n/2) = K/n` **(PRESERVED)** |
| domain structure | `L∖S` **not a subgroup** (smoothness destroyed) | `μ_{n/2}` **still a subgroup** (smoothness preserved) |
| **effect on the word's radius** | budget `E` fixed; word moves **within** `C_S`-Johnson (rate ↑ ⇒ Johnson threshold drops below the retained agreement) | error `δ → ~2δ` (peel: child = `fold_γ(c) + folded error`, `wt ≤ wt(e)`); word moves **toward capacity**, *more* past Johnson |
| granularity | `O(1/n)` per coordinate (fine); `t=Θ(h)` to reach `h` steps | **Johnson → capacity per step** (identity `2δ_J−δ_J²=1−ρ`); overshoots (numeric §4) |
| "which coordinates" price | `C(n,t)/C(T,t)` (`= r^{Θ(t)}`, exp at `t=Θ(n)`) | **none** — fold is a canonical 2-to-1 map (no coordinate choice) |
| the fold's actual price | — | **fibre multiplicity** `C_u`; T1 bounds one fixed-word fibre (`log p`), NOT the moving cluster (§3, weaker arm) |

**The decisive mismatch (direction) — the airtight foreclosure.** Shortening's power is that raising
the rate brings the *fixed* budget *within* Johnson, where a poly bound exists. The fold keeps the
rate and pushes the word *farther past* Johnson: the generic child error obeys `δ' = 2δ − δ²`, and
the **exact identity `2δ_J − δ_J² = 1−ρ`** sends a Johnson-radius parent to *exactly capacity* (all
rates, all scales), with any strictly-past-Johnson parent going *past* capacity (monotonicity). They
move in **opposite directions** on the rate/distance-to-Johnson axis, so the fold cannot play
shortening's role ("reduce to a within-Johnson code where BCHKS applies"); the set of parents whose
child lands *inside* the strip is exactly the *within-Johnson* parents, where BCHKS already applies
and there is nothing to reduce. There is no "partial fold" to tune the landing, and no coordinate-
choice transfer (a genuine improvement over shortening's `C(n,t)/C(T,t)`) — but that gain is moot,
because the child sits at the refuted covering radius and the recursion is vacuous.
*(Secondary remark: the inequality `δ_J > γ_J`, i.e. `(1−√ρ)²>0`, also holds, but it is not the
operative reason — the identity + monotonicity is. The step from Johnson `δ_J·√ρ` exactly equals the
strip width `γ_J = √ρ·δ_J`.)*

---

## 3. The transfer arm (secondary) `[DERIV, related-object — weaker than the §0/§2 wrong-direction arm]`

*This arm is NOT the foreclosure — arm 1 (overshoot) alone closes the route. It is recorded because
it is suggestive, but its certainty is inherited from a **related-but-distinct** object, so it is
tagged `[DERIV, synthesis]` and reconciled below with `jo_degree_count_route.md`'s "inconclusive."*

The coordinator's hope: the fold's transfer = fibre multiplicity, and T1 bounds it at `log p` per
fold (the fibre is one coset-exchange class in the frozen strip), so poly where shortening is
exponential. **This holds for the `Λ₀` slice; on the moving cluster it is at best synthesis:**

- **The fixed-word fibre (`Λ₀`) transfer is poly [THM].** In char 0 the fold lift is unique
  (`fold_descent_contraction.md` §1.1, `C_u = 1`), reproducing `Λ = Λ₀` exactly; in the frozen strip
  T1 makes each fibre a single coset-exchange class. This is exactly why the scalar/near-cw/low-degree
  sectors are unconditional (`cluster… §6`).
- **The descent of the `Λ_max` counting object is super-constant [THM/MEASURED, on `Λ_max`].**
  `fold_descent_contraction.md` proved, and measured tight (§3.1, §5), that the descent multiplicity
  obeys `Σ_u log₂ C_u ≈ n/p^γ` (bisection-verified ratio 0.61–1.43; exhaustive `p≈n²` corroboration):
  contracts to poly **only if** `γ·log₂ p ≳ log₂ n`, i.e. `p ≥ n^{1/γ}`, vs the truth's `γ·log₂ p ≳ 1`
  — loss `= log₂ n = #rungs`, extremal at the duality fixed point `m=n/2` (where the gas lives).
- **⚠ The cross-object caveat.** That law is for **`Λ_max` on `μ_n`** (the collision/condensate count).
  The bad-parameter count `|Γ| = N̄` (moving-cluster) is *linked* to it through the coset-dictionary
  reduction but is **not the same object**, and `jo_degree_count_route.md` §0/§4 — explicitly about
  `|Γ|`'s `h`-scaling — leaves it **UNRESOLVED** (T1 provably reaches only the `Λ₀` slice, `≤ 6` of
  `|Γ| ~ 2.7·10⁴`). So the step "`|Γ|`-transfer loses `log n`" is a **`[DERIV, synthesis]`** importing
  the `Λ_max` law onto `N̄`, in mild tension with that parallel note.

> **[DERIV, synthesis — weaker arm] The fold-DESCENT transfer for the `Λ_max` counting object loses a
> factor `log n` (one per rung), needing `p ≥ n^{1/γ}` `[THM/MEASURED]`; importing this onto the
> bad-parameter count `|Γ| = N̄` is suggestive but not established (the `|Γ|`-transfer is inconclusive
> per `jo_degree_count_route.md`). This arm SUPPORTS but does not carry the verdict; the foreclosure
> is the wrong-direction/overshoot arm, which is airtight.**

---

## 4. Numeric: the fold overshoots the strip in one step (`experiments/fold_radius_check.py`) `[MEASURED]`

Exact (exhaustive nearest-codeword) parent→child relative-error map `δ → δ'` on smooth `μ_n`, one
fold, code `RS_{<K} → RS_{<K/2}`. Note `strip-top = δ_J + γ_J = 1−ρ = capacity = covering radius`.

| cell (ρ) | δ_J | parent δ | child δ' | landing |
|---|---|---|---|---|
| n=16 k=4 (¼) | 0.500 | 0.312 | **0.500** | to strip bottom (Johnson) |
| n=16 k=4 (¼) | 0.500 | **0.500 (=δ_J)** | **0.750** | **AT strip-TOP = capacity (refuted/saturated)** |
| n=16 k=2 (⅛) | 0.646 | 0.375 | 0.750 | jumped past into strip, near top |
| n=16 k=2 (⅛) | 0.646 | 0.625 (≈δ_J) | 0.750 | near strip-top |
| n=32 k=4 (⅛) | 0.646 | 0.656 (≈δ_J) | **0.875** | **AT strip-TOP = capacity (refuted/saturated)** |

**Read:** the child values match the **exact identity `δ'=2δ−δ²`** and its Johnson evaluation
`2δ_J−δ_J²=1−ρ` — a parent at Johnson folds straight to `δ' = 1−ρ` (capacity = covering radius) in
ONE step, jumping the whole covered strip (width `γ_J`); a parent *past* Johnson folds *past*
capacity (monotone), pinning the nearest-codeword distance at the covering radius. The child sits in
the up-to-capacity-refuted zone, its bad-count saturated, so a fold-recursion bound through it is
**vacuous**. The fold cannot be tuned to land at an intermediate covered radius (no "partial fold"),
so it cannot realize shortening's fine `O(1/n)` control. `[MEASURED, n≤32 exact; the identity
`2δ−δ² / 2δ_J−δ_J²=1−ρ` is structural, not scale-dependent]`

---

## 5. Honest outcome (STEP 3)

**Taxonomy verdict: (b) OBSTRUCTION — the standard 2-power FRI fold does not substitute for Jo's
shortening as a reduction to constant-width past Johnson on smooth `μ_n`.** The foreclosure rests on:

1. **Wrong direction / overshoot [AIRTIGHT — this is the foreclosure]** (§2, §4): shortening raises
   the rate to reach *within* Johnson (fine, `O(1/n)`/coord); the fold preserves the rate and, by the
   exact identity `2δ_J−δ_J²=1−ρ` (+ monotonicity), sends any at/past-Johnson word to capacity or
   beyond — landing the child in the refuted covering-radius zone where the recursion is vacuous.
2. **Transfer arm [SUPPORTING, weaker]** (§3): the fold-*descent* of the `Λ_max` object loses `log n`
   per rung (`fold_descent_contraction` `[THM/MEASURED]`); importing this onto `|Γ|=N̄` is
   `[DERIV, synthesis]`, in tension with `jo_degree_count_route`'s "inconclusive" — so it supports but
   does not carry the verdict.

**Scope of the negative — what is and is NOT cornered (per the judge).** This closes the
**structure-preserving-reduction subspace** (raise-rate shortening ∪ rate-preserving fold): the two
candidate reductions that "move the word below/past Johnson by a structure move" both fail — Jo's
**shortening** by an *exponential* transfer (and smoothness destruction), our **fold** by the
*wrong-direction overshoot*. These are **different barriers**, not one wall: shortening's is
`r^{Θ(n)}` (combinatorial, general-`L`, smoothness-loss); the fold's is the capacity overshoot. The
`N̄`/gas self-averaging wall itself is real, but only the *reduction approaches to it* are foreclosed
here.

> **C1 the inequality remains OPEN** (`FLAGSHIP_PROOF_LEDGER.md` §6, `self_averaging_synthesis_2026-
> 07-23.md` §1). Its corpus-ranked **#1/#2 live vehicles — degree-6 character-SDP (SDP-3) and
> big-monodromy Layer-2 — are DIRECT positivity/monodromy attacks, not structure-move reductions, and
> are untouched by this negative.** ⚠ **Retraction:** the prior "C1 maximally cornered from four
> independent angles" is withdrawn — moments + fold-descent are two faces of one self-averaging
> phenomenon, Jo-shortening is a different (exponential) barrier, and the `e₂`-degree route is
> *inconclusive, not a corner*. There are not four independent obstructions, and C1 is not maximally
> cornered.

What Jo §5.4 asks for ("new structural information about agreement sets on smooth domains") is
therefore **not** the fold (which we already have and which overshoots); it is exactly the direct
positivity/monodromy content C1 still needs.

**Why no fold variant revives it.** A revival needs (i) the child in the strip *interior* and (ii) a
poly `N̄`-transfer. (i) is refuted by the identity: the generic `d`-to-1 decimation error is
`δ'=1−(1−δ)^d`, which at Johnson is `1−ρ^{d/2} ≥ 1−ρ` — **every** algebraic decimation overshoots to
capacity, and **higher radix overshoots MORE** (`d=3,4,8 → 0.875,0.9375,0.9961` at ρ=¼), so the
"higher-radix ⇒ smaller jump" hope is *backwards*; the 2-to-1 fold is already minimal-jump. The only
non-growth case `δ'=δ` is fibre-paired (antipodal) error = the **already-discharged near-codeword
carve-out**, not the open family. And an **ECFFT/isogeny** decimation lands on **curve points, not
`μ_n`** — forfeiting norm-rigidity T1, i.e. reproducing exactly shortening's smoothness loss. So the
non-2-power hatch is *more* foreclosed, not a live lead. `[DERIV]`

---

## 6. Ledger

| claim | tag |
|---|---|
| Jo shortening: `(n,K)→(n−t,K−t)`, rate ↑, `t=Θ(h)`, transfer `C(n,t)/C(T,t)=r^{Θ(h)}`, exp at `h=Θ(n)` | **[VERIFIED source]** (Thm 3.2/3.4, §5.4) |
| shortening destroys the subgroup (`L∖S` not smooth) ⇒ incompatible with norm-rigidity | **[VERIFIED source + DERIV]** |
| Jo §5.4 names constant-width-on-smooth-subgroup w/ small bad-count as THE open problem | **[VERIFIED source]** (verbatim) |
| fold preserves rate `(n/2,K/2)`; child Johnson = parent Johnson | **[DERIV]** |
| generic child error `δ'=2δ−δ²` (peel/`ν→ν²`; `δ'=δ` only for antipodal = discharged carve-out) | **[DERIV + MEASURED]** |
| **exact identity `2δ_J−δ_J²=1−ρ`**: parent at Johnson folds to EXACTLY capacity, all ρ, all scale; past-Johnson → past capacity (monotone) | **[DERIV, exact + MEASURED]** — the AIRTIGHT arm |
| one fold sends `δ=δ_J → δ'=1−ρ` (capacity=cover.radius=refuted), jumping the whole strip; recursion vacuous | **[MEASURED]** exact, n≤32 |
| fold-DESCENT transfer for the `Λ_max` object is super-constant (`Σ log C_u ≈ n/p^γ`, needs `p≥n^{1/γ}`) | **[THM/MEASURED]** = `fold_descent_contraction.md` (on `Λ_max`) |
| importing that onto `|Γ|=N̄` (bad-parameter count) | **[DERIV, synthesis]** — tension w/ `jo_degree_count_route`'s "inconclusive"; SUPPORTING, not the verdict |
| T1's `log p`/fold bounds only the `Λ₀` fixed-word fibre (negligible slice `≤6` of `|Γ|~2.7·10⁴`) | **[THM + MEASURED]** |
| every `d`-to-1 decimation overshoots (`δ'=1−ρ^{d/2}≥1−ρ`); higher radix worse; ECFFT forfeits `μ_n` | **[DERIV, exact]** |
| verdict: standard 2-power fold does NOT substitute for shortening; OBSTRUCTION (via the wrong-direction arm) | **[DERIV]** |
| **scope:** closes the structure-preserving-reduction subspace only; **C1 the inequality stays OPEN** | **[assessment; corpus: `FLAGSHIP` §6, `self_averaging_synthesis` §1]** |
| ⚠ RETRACTED: "C1 maximally cornered from four independent angles" (2 faces of one wall + 1 exp barrier + 1 inconclusive) | **[correction]** |
| C1's live vehicles = degree-6 SDP-3 (#1) + big-monodromy Layer-2 (#2), DIRECT, untouched by this negative | **[VERIFIED corpus rank]** |

## 7. Caveats and followups

- **The `Λ₀`-slice poly transfer is real** — this note does not weaken the unconditional
  low-degree/scalar/near-codeword sectors; it localizes the failure to the `N̄`/gas slice, consistent
  with every prior negative. (Judge-confirmed clean; the negative does NOT strengthen the positive.)
- **Scope is a strategy-negative, not a C1 verdict.** It forecloses the structure-preserving-reduction
  approach (shortening ∪ fold); **C1 the inequality remains OPEN** with its two direct vehicles
  (SDP-3, monodromy Layer-2) untouched. Do not read "the wall" as "C1 closed" — only the *reduction
  approaches to* the `N̄`/gas wall are foreclosed here.
- **Not an attack** — a proof-strategy negative, not a broken deployment. `|Γ|=N̄` is measured `O(n)`
  in-phase (`cluster… §5`); self-averaging appears to hold, unprovably.
- **The transfer arm (§3) is the weakest link** — it imports `Λ_max`'s descent law onto `N̄` by a
  synthesis the parallel note leaves inconclusive; the foreclosure does not rely on it.
- **Positioning (for the paper):** cite Jo §5.4 as the statement of the open problem; state that our
  covered-strip result is the "positive constant relative improvement on a smooth subgroup with small
  bad-count" Jo names as open — unconditional for the low-degree sector, gated on C1/self-averaging
  for the fold sector — and that the *reduction* approaches (shortening, fold) do not reach the fold
  sector, leaving it to the direct (SDP-3/monodromy) attacks.
