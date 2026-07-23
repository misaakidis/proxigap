# JUDGE — `fold_as_shortening.md` + `fold_radius_check.py` (adversarial adjudication)

*2026-07-23. Adversarial judge, both directions. Charge: is the OBSTRUCTION airtight or overstated?
Is "C1 maximally cornered from four independent angles" honest? Is the non-2-power/ECFFT escape
hatch a live lead or a dead end? Reran `experiments/fold_radius_check.py` (reproduces); independently
re-derived the wrong-direction arithmetic; cross-checked against `fold_descent_contraction.md`,
`jo_degree_count_route.md`, `jo_1432_fulltext_audit.md`, `FLAGSHIP_PROOF_LEDGER.md` §6, and
`self_averaging_synthesis_2026-07-23.md`. No file edited; no commit.*

---

## 0. VERDICT, front-loaded

> **The core NEGATIVE is SOUND — the fold genuinely does not substitute for Jo's shortening — but
> the note's FRAMING overstates it in three places, and one arm rests on a synthesis leap.**
>
> 1. **Is the obstruction airtight?** The **wrong-direction / overshoot argument is CORRECT and in
>    fact CLEANER than the note states** — there is an *exact identity* `2δ_J − δ_J² = 1 − ρ`
>    (verified below and in the rerun): a parent at Johnson folds, generically, to *exactly capacity*
>    in one step, for every rate, at every scale. This is structural, not a numeric accident. So
>    "the fold overshoots to capacity" is airtight. **BUT** the note's *stated* justification for
>    "no room" — "`δ_J > γ_J` at every rate" — is a **true-but-irrelevant inequality**: it is not
>    what forecloses a fold-then-correct/tower argument. The real foreclosure is the identity plus
>    monotonicity of `δ ↦ 2δ − δ²`. Conclusion right, reason mis-stated (F3).
> 2. **Is "maximally cornered from four independent angles" honest? NO — this is the main overclaim.**
>    (a) The four angles are **not independent**: moments and fold-descent are two technical faces of
>    the *same* self-averaging / mean→max phenomenon; Jo-shortening is a **different, EXPONENTIAL**
>    barrier about a *different method* (and about general `L`, not our arithmetic); the `e₂`-degree
>    route is, by its own note (`jo_degree_count_route.md` §0), **INCONCLUSIVE — explicitly NOT a
>    corner** and "the one place still open." Counting an inconclusive route and an external
>    exponential barrier as two of "four cornering angles" oversells. (b) "**Maximally cornered**"
>    conflates *cornering the reduction-via-structure-move technique space* (what this note actually
>    does) with *cornering C1 the inequality* (`STATUS_convolution_residual_inequality.md`). The two
>    live DIRECT vehicles the corpus itself ranks #1/#2 — degree-6 character-SDP and big-monodromy
>    Layer-2 — are **not** structure-move reductions and are **untouched** by this negative. The
>    corpus's own authoritative status is **STILL OPEN** (`self_averaging_synthesis` §1). "Maximally
>    cornered" reads as more terminal than the corpus's own verdict (F1, F2).
> 3. **Is the escape hatch real? NO — it is a DEAD END for the stated goal, and MORE foreclosed than
>    the note argues** (so the one-line dismissal under-*argues* a correct conclusion). Any algebraic
>    decimation is `≥ 2`-to-1; the 2-to-1 generic error law `1−(1−δ)²` already sends `δ_J` to
>    capacity; **higher radix overshoots STRICTLY MORE** (`1−ρ^{d/2}`, verified), so the task's
>    "higher-radix ⇒ smaller jump" premise is *backwards*. ECFFT/isogeny decimation abandons `μ_n`,
>    so it forfeits norm-rigidity T1 — the *entire reason the fold was preferred over shortening* —
>    i.e. it reproduces exactly shortening's smoothness-destruction failure. No live lead by any
>    evidence; the note's conclusion is right, its justification thin (F4).
>
> **Net.** The taxonomy label **OBSTRUCTION is correct for the standard 2-power FRI fold.** The
> localization (Λ₀ unconditional, failure on N̄/gas) is **honest** and does not overclaim that the
> negative strengthens the positive (F5, clean). What should be **downgraded**: "maximally cornered
> from four *independent* angles" → "the *structure-preserving-reduction* subspace is closed; C1
> itself remains OPEN with two live direct vehicles"; and the `|Γ|=N̄` transfer-blowup arm should be
> flagged as **importing `fold_descent_contraction`'s `Λ_max` law onto a related-but-distinct object**,
> in mild tension with `jo_degree_count_route`'s "inconclusive" on the very same `|Γ|` (F6).

---

## 1. Re-derivation of the wrong-direction arithmetic (the primary disqualifier)

**The generic fold error law.** For `f = c + e` with `wt(e) = δn`, the peel
`Fold_γ(c+e) = Fold_γ(c) + (e_e + γ e_o)` makes the child error live on the *fibres hit* by `e`
under the 2-to-1 map `{y, −y} ↦ y²`. A child fibre is clean iff both its parent points are clean.
For generic (unpaired) error placement the hit-fraction is
```
    δ'  =  1 − (1−δ)²  =  2δ − δ²         (child relative error, generic).
```
This is the `ν → ν²` support law of `fold_descent_contraction.md` §2, and `fold_radius_check.py`'s
exhaustive nearest-codeword measurement confirms it (child δ' at the generic value, not the
worst-min).

**Is "~doubling" generic or worst-case? — GENERIC, and honestly bracketed.** The child weight
`≤ wt(e)` (support can only shrink under a 2-to-1 map), so `δ' ≤ 2δ` **always**. The full range is
`δ' ∈ [δ, 2δ]`: the *lower* end `δ'=δ` requires errors **paired within fibres** (antipodally
symmetric support) — which is exactly the **antipodal-condensate / near-codeword carve-out already
discharged** elsewhere in the corpus. For the *open* family (generic high-degree `e_o`) the errors
do not pair, so `δ' ≈ 2δ − δ²`. So the note's "~doubles the relative error" is **correct for the
relevant object**; the non-doubling case is precisely the already-excluded carve-out. *(The note
could say this explicitly; it currently asserts "generic" without naming that the exception = the
discharged antipodal stratum. Minor.)*

**The exact identity the note under-uses.** Substitute `δ_J = 1 − √ρ`:
```
    2δ_J − δ_J²  =  2(1−√ρ) − (1−√ρ)²  =  1 − ρ  =  capacity  =  covering radius (MDS).
```
Verified symbolically and numerically for `ρ ∈ {1/4, 1/8, 1/16, 0.3, 0.5, 0.9}` (all exact) and
reproduced by the rerun (`ρ=1/4`: δ_J=0.5 → child 0.750 = cap; `ρ=1/8`: δ_J=0.6464 → child 0.875 =
cap). **A parent exactly at Johnson folds generically to exactly capacity, at every rate, at every
scale — structural, not scale-dependent.** For a parent *strictly past* Johnson (`δ* > δ_J`, the
actual C1 object), monotonicity of `δ ↦ 2δ−δ²` gives `δ*' > 1−ρ`, i.e. **past capacity** — the
nearest-codeword distance then saturates at the covering radius (numeric: child pinned at cap). A
recursion through a child at the covering radius is **vacuous** (bad-count saturated / KKH–CS
refuted zone). **This arm is airtight.**

**The `δ_J > γ_J` claim — true, but NOT the operative reason (F3).** Check
`δ_J > γ_J ⟺ 1−√ρ > √ρ−ρ ⟺ (1−√ρ)² > 0`, true for `ρ<1` (verified). But this inequality does **not**
establish "no room for a fold-then-correct." The operative quantities:
- *step from Johnson* `= δ_J(1−δ_J) = δ_J·√ρ`, and *strip width* `γ_J = √ρ−ρ = √ρ·δ_J` — these are
  **exactly equal** (verified: `step@δ_J == γ_J` to machine precision at every ρ). So the step from
  Johnson equals the strip width and lands exactly at the top — again the identity, not `δ_J>γ_J`.
- "no room" is really: the set of parents whose child lands *inside* the strip `[δ_J, cap]` is
  `[δ_lo, δ_J]` with `δ_lo < δ_J` — i.e. those parents are **within Johnson**, where BCHKS already
  applies and there is nothing to reduce. Any parent *in the strip* maps *above capacity*. That is
  the real foreclosure, and it follows from the identity + monotonicity, not from `δ_J>γ_J`.

**So: is a fold-then-correct / partial / tower argument dismissed too fast?** For the standard
2-power fold, **no** — it is genuinely foreclosed (child past capacity ⇒ no controllable recursion,
and no "partial fold" exists to tune the landing). But the note reaches this via a mis-stated
inequality; the airtight statement is the identity `2δ_J − δ_J² = 1−ρ`. Recommend the note lead with
the identity and demote `δ_J>γ_J` to a footnote.

---

## 2. Numbered findings (with severity)

**F1 — "MAXIMALLY CORNERED" overstates; conflates technique-space with the C1 inequality. [MAJOR]**
`FLAGSHIP_PROOF_LEDGER.md` §6 and `self_averaging_synthesis_2026-07-23.md` §1 record C1 as **STILL
OPEN**, reduced to a concrete max-over-`z` coset-count inequality
(`Σ_{j≥1} N_{4j}(z)·C(n/4−j−1, m/4−j) ≤ Λ₀`), with **two live DIRECT vehicles ranked #1/#2**:
degree-6 character-SDP (SDP-3) and big-monodromy Layer-2. Neither is a "structure-move reduction to
a within-Johnson code," so **neither is touched by this note's negative.** What this note actually
closes is the *sub-space of reductions that move the word below/past Johnson by a structure move*
(shortening ∪ fold). That is a real but **partial** cornering. "Maximally cornered" should be
"the structure-preserving-reduction route is closed; C1 the inequality remains open, its live
attacks being direct-positivity (SDP-3) and monodromy, which this negative does not bear on."

**F2 — "FOUR INDEPENDENT ANGLES" oversells independence. [MODERATE-MAJOR]** Adjudicating each:
- *moments* (dead, `[THM negative]`) and *fold-descent* (this note / `fold_descent_contraction`,
  `log n`-lossy) are **two technical faces of one phenomenon** — the gas/moving-cluster fails to
  self-average, so mean→max costs a factor. The moment route's `log n` is `log M` from a union over
  `M=q^n` generators; the descent's `log n` is the number of RUNGS re-paying diagonal entropy.
  **Same underlying wall, genuinely different derivations** — defensible as "different techniques,"
  overstated as "independent obstructions."
- *Jo-shortening* is a **DIFFERENT barrier**: its cost is **EXPONENTIAL** (`r^{Θ(n)}`), not
  `log n`; it is a statement about **Jo's method on general `L`** and about **smoothness
  destruction**, not about our arithmetic's self-averaging. Lumping it under "the same one factor
  `log n` wall" (note §5) is a **conflation** — the note itself lists its cost as "exponential," in
  self-contradiction with "same … one factor log n."
- *`e₂`-degree* is, per `jo_degree_count_route.md` §0, **INCONCLUSIVE-leaning-obstruction, "NOT a
  third dead route … the one place still open."** Counting it as a cornering angle **directly
  contradicts its own source note.**
Honest count: **~2 dead internal routes (moments, fold-as-descent) that are faces of one wall, +1
external exponential barrier (Jo), +1 explicitly-inconclusive route.** Not "four independent."

**F3 — "no room" justified by the wrong inequality. [MINOR-MODERATE]** See §1. `δ_J > γ_J` is true
but not operative; the airtight statement is `2δ_J − δ_J² = 1−ρ` (exact) + monotonicity. Conclusion
unaffected; justification should be replaced.

**F4 — escape hatch dismissed correctly but under-argued. [MINOR]** See §3. The note's one-line
wave-away lands on the right answer (dead) but omits the two-line reason that actually kills it, and
the task's premise it appears to concede ("smaller per-step jump") is arithmetically **backwards**.

**F5 — localization is HONEST. [CLEAN — no finding]** The Λ₀-slice poly transfer is real (drives the
`[THM]` low-degree/scalar/near-codeword sectors); the note (§0 caveat, §7) explicitly does **not**
weaken those, localizes failure to N̄/gas, consistent with `FLAGSHIP` T4 (low-degree `[THM]`,
high-degree `[GATED:C1]`) and T4's `[THM]`-status. No overclaim that the negative *strengthens* the
positive — §7 is careful ("Not an attack — a proof-strategy negative"). This is the strongest part
of the note.

**F6 — the transfer-blowup arm (§3) imports `Λ_max`'s law onto `|Γ|=N̄`, a related-but-distinct
object; mild tension with `jo_degree_count_route`. [MODERATE]** `fold_descent_contraction.md` proves
`Σ_u log₂ C_u ≈ n/p^γ` for the **collision/condensate count `Λ_max` on `μ_n`** (the moment-side
object). The note's §3 asserts this is "the per-fold transfer for the full `|Γ|=N̄`" (the
bad-parameter / moving-cluster count). These are linked through the coset-dictionary reduction but
are **not the same object**, and `jo_degree_count_route.md` §0/§4 — same date, explicitly about
`|Γ|`'s `h`-scaling — calls that question **UNRESOLVED**, with T1 provably reaching only the `Λ₀`
slice. So §3's confident "`|Γ|`-transfer loses `log n`" is best read as: *the fold-as-recursion
(descent) transfer is `[THM/MEASURED]`-blown-up (solid), and this is imported onto `N̄` by a
`[DERIV]` synthesis that the parallel note leaves open.* The arm is not wrong, but its certainty is
inherited from a different object; it should be tagged `[DERIV, synthesis]` and reconciled with the
"inconclusive" verdict, not presented as a co-equal `[THM]`-grade corner.

---

## 3. The escape hatch (non-2-power / ECFFT / higher-radix), adjudicated

The note (§5, §7) waves away "a non-2-power decimation growing error by `< γ_J`/step" in one line.
Verdict: **DEAD END for the stated goal — and more foreclosed than the note shows.**

- **Any algebraic decimation is `≥ 2`-to-1.** The generic error growth of a `d`-to-1 map is
  `δ_d' = 1 − (1−δ)^d`, which at Johnson is `1 − ρ^{d/2}`. Verified: `d=2` → exactly capacity;
  `d=3,4,8` → `0.875, 0.9375, 0.9961` at `ρ=1/4` — **strictly further past capacity.** So the task's
  hypothesis "higher-radix fold could have a smaller per-step jump" is **arithmetically backwards**:
  higher radix jumps **more**. The minimal-growth decimation is exactly the 2-to-1 fold, and it
  already overshoots to capacity. There is no algebraic map with a *sub-2-to-1* jump.
- **The only way to get `δ' = δ` (no growth) is fibre-paired error** = antipodal support = the
  already-discharged near-codeword carve-out — not the open family.
- **ECFFT/isogeny decimation forfeits the whole reason the fold beat shortening.** The fold was
  preferred over Jo's shortening *because it preserves `μ_n` and is what norm-rigidity T1 controls*.
  An ECFFT isogeny lands on **curve points, not `μ_n`** — norm-rigidity (a `μ_n`-cyclotomic /
  Res(Φ_n, ·) tool) no longer applies, so one is back to needing an entirely new rigidity tool on a
  non-subgroup domain: **the same smoothness-loss that sinks shortening.** So ECFFT is not a rescue
  of *this* strategy; it is a wholly different, unexplored program with no supporting evidence.

**So:** the escape hatch is a **dead end** for reviving the fold route; the note's conclusion is
correct. Its dismissal is fair in *outcome* but thin in *justification* — it should state the
2-to-1 minimality + the "ECFFT = smoothness-loss = shortening's failure" reason, which makes the
foreclosure much stronger than "not a subgroup-preserving 2-power fold" alone conveys.

---

## 4. Direction-by-direction summary (both ways, per charge)

| claim under test | airtight? | note's handling |
|---|---|---|
| fold sends parent at δ_J → child at capacity in one step | **YES** — exact identity `2δ_J−δ_J²=1−ρ`, all ρ, all scale | correct outcome; justification via `δ_J>γ_J` is a non-operative inequality (F3) |
| fold ~doubles relative error (generic, not worst-case) | **YES** for the open family; the `δ'=δ` exception = discharged antipodal carve-out | correct; could name the exception explicitly |
| `δ_J > γ_J` at every rate | **YES** (`(1−√ρ)²>0`) | true but not the reason "no room" |
| fold-then-correct / partial / tower dismissed | **fair** for 2-power fold (child past capacity ⇒ vacuous recursion) | correct; but relies on the mis-stated inequality |
| transfer for full `\|Γ\|=N̄` loses `log n` | **solid as a DESCENT statement**; as a `\|Γ\|` statement it is `[DERIV, synthesis]`, tension with `jo_degree_count`'s "inconclusive" | overstated to co-equal `[THM]` certainty (F6) |
| "four INDEPENDENT angles" | **NO** — 2 faces of one wall + 1 exponential external barrier + 1 inconclusive route | oversells (F2) |
| "MAXIMALLY CORNERED" C1 | **NO** — closes the structure-move-reduction subspace only; SDP-3/monodromy live & untouched; corpus says STILL OPEN | oversells (F1) |
| non-2-power / ECFFT escape hatch | **dead end**, more foreclosed than shown (2-to-1 minimal; higher radix worse; ECFFT = smoothness-loss) | correct outcome, under-argued (F4) |
| Λ₀ unconditional; failure only on N̄/gas; no "negative strengthens positive" | **HONEST** | clean (F5) |

---

## 5. Recommended edits (if the note is revised)

1. Lead the wrong-direction argument with the **exact identity `2δ_J − δ_J² = 1−ρ`** (+ monotonicity
   for `δ*>δ_J`); demote `δ_J > γ_J` to a footnote. (F3)
2. Replace "maximally cornered from four independent angles" with a scoped claim: **the
   structure-preserving-reduction route (shortening ∪ fold) to constant-width past-Johnson on smooth
   `μ_n` is now closed**; C1 the inequality remains OPEN, its live attacks being direct positivity
   (SDP-3) and monodromy, which this negative does not bear on. (F1, F2)
3. Tag §3's `|Γ|=N̄` transfer as `[DERIV, synthesis]` importing `fold_descent_contraction`'s `Λ_max`
   law, and **reconcile** with `jo_degree_count_route`'s "inconclusive" on the same object. (F6)
4. Strengthen the escape-hatch dismissal with the two-line reason (2-to-1 minimality; ECFFT forfeits
   `μ_n` norm-rigidity = shortening's failure), instead of the current single clause. (F4)
5. Name the `δ'=δ` non-growth exception as the already-discharged antipodal/near-codeword carve-out.

**Bottom line:** the mathematics of the fold's disqualification is **correct and, on the
wrong-direction arm, cleaner than the note claims**; the note's **rhetoric** ("maximally cornered,"
"four independent angles") is where it overreaches, and one arm (the `|Γ|` transfer) leans on a
cross-object synthesis the parallel note leaves open. Downgrade the framing, keep the OBSTRUCTION.
```
