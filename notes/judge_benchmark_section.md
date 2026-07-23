# JUDGE — benchmark_section_draft.md (adversarial, both directions)

*2026-07-23, independent adversarial judge (did NOT author the target). Charge: attack the
benchmark section's cost accounting in BOTH directions — overstated AND understated costs are equal
honesty failures. Reran `ethstark_calibration.py`, `fri_pricing_table.py`, and an independent
4-rate recomputation of B.2. Cross-checked against `fri_deployment_benchmark.md`,
`ethstark_absolute_bits.md`, `fri_das_repricing.md`, `methods_comparison_table.md`,
`descent_e2_dial_attempt.md`.*

---

## VERDICT: **SOUND-WITH-CORRECTIONS**

The B.2 regression numbers HOLD. Every load-bearing figure reproduces: −38% bits/query, ~1.6–1.7×
queries, +60–70% proof/verify at ρ=1/4 are arithmetically correct, and stating the capacity
comparison as a *regression* is right — δ* sits strictly inside capacity on every performance axis,
with only an epistemic upside. B.1's 28/29/31% and +26/+37/+52 reproduce with **zero drift** from
`ethstark_absolute_bits.md`. No FATAL error; the spine is honest.

The corrections are all about **which end of a range is quoted** and **two omitted costs**, and they
cut in BOTH directions:
- B.2's headline −38% is the **mildest** regression in the whole plausible parameter box (best rate
  ρ=1/4, smallest n); the regression is 40–52% everywhere else — so the honest-cost column quotes
  the number most favorable to δ* (**cost understated**).
- B.1/B.6's "~30% vs Johnson" is measured against ethSTARK's `(1+1/2m)`-slackened Johnson, not the
  **clean** Johnson that B.0 tabulates; against B.0's own baseline the gain is ~16–24% (**gain
  overstated relative to the section's own baseline row**).
- Two costs are **missing/understated**: the recursion/IVC interaction (the +60% verify becomes
  next-layer prover work — colliding with B.4's "prover unchanged"), and the fact that proof/verify
  ∝ queries holds only for the query-phase mass, not the fixed commit/DEEP terms.

None of these overturns the section's thesis; they tighten it. Fix the eight items below and it is
SOUND.

---

## FINDINGS

### F1 [MAJOR] — B.4 "prover time unchanged at fixed field" FAILS in recursive/IVC deployments, and the recursion cost is missing from B.3.
B.4 asserts prover time is "set by n and the fold tower, not by δ." True for a **single-shot**
prover. But the systems B.6 recommends *against* (RISC Zero, SP1, Plonky3-small) are
**recursion/IVC-heavy** — they arithmetize the FRI verifier and prove it. There, verifier work is
prover work: B.2's **+60% verify → +60% recursion-prover cost per layer**. So δ*'s +60% query cost
re-manifests as a prover regression in exactly the deployment mode of the small-field systems the
section discusses, directly contradicting B.4's "unchanged." This cost appears **nowhere** in B.3's
"universal costs" table.
**Fix:** (a) qualify B.4 row 1 to "single-shot prover at fixed field; in recursive/IVC settings the
+60% verifier work of B.2 becomes prover work in the enclosing layer." (b) Add a B.3 row: "recursion
/ IVC amplification — the +60% verifier cost is paid again as prover cost per recursion layer
[DERIV from B.2]." This is the load-bearing missing cost because IVC is the native mode of the
31-bit ecosystem.

### F2 [MAJOR→MINOR] — "~30% vs Johnson" (B.1, B.6, abstract) is measured against ethSTARK's slackened Johnson, not B.0's clean Johnson.
B.0 defines Johnson as `½·log₂(1/ρ)` = **1.000 b/q** at ρ=1/4. B.1's per-query line uses
`δ_J=0.417`, i.e. ethSTARK's `√ρ(1+1/2m)` = **0.778 b/q** (the m=3 slackened Johnson). The 28–31%
queries-saved and "~30% smaller proof" all rest on the 0.778 baseline. Against **B.0's own clean
Johnson** the gain is much smaller (recomputed, ρ=1/4):

| baseline | q-save vs Johnson (n=2²⁰) | q-save (n=2²²) | recovery-of-factor-2 in b/q |
|---|---|---|---|
| clean `½log₂(1/ρ)` (B.0's row) | **19.6%** | **15.9%** | **24.4% / 18.9%** |
| ethSTARK `√ρ(1+1/2m)`, m=3 (B.1's actual) | 37.5% | 34.6% | — |

The 30% is legitimate *in ethSTARK's own units* (its proven mode really does deploy m=3, and "off the
proved number" = off what ethSTARK actually proves). But the section tabulates the clean Johnson in
B.0 and then reports the slack-Johnson gain in B.1 without naming the switch, and the abstract
one-liner ("buys ~30% off the *proved* number") propagates the slack figure as THE headline.
**Fix:** in B.1 add "vs ethSTARK's `√ρ(1+1/2m)` Johnson (m=3, their proven mode); against the clean
`½log₂(1/ρ)` Johnson of B.0 the saving is ~16–20% / recovery ~24%." Keep both numbers visible so the
abstract's 30% is anchored to a named baseline.

### F3 [MINOR] — B.2's headline −38% / +60% is the *mildest* regression in the parameter box (best rate ρ=1/4, smallest n=2²⁰); the honest-cost column should show it is a floor, not a representative.
Independent 4-rate recomputation (61-bit, δ* vs capacity), regression = 1 − (δ* b/q)/(capacity b/q):

| n | ρ=1/2 | ρ=1/4 | ρ=1/8 | ρ=1/16 |
|---|---|---|---|---|
| 2²⁰ | −42.7% | **−37.8%** | −41.6% | −47.7% |
| 2²² (ethSTARK) | −46.2% | −40.5% | −44.2% | −50.1% (empty) |
| 2²⁴ | −49.6% | −43.2% | −46.7% | −52.4% (empty) |

ρ=1/4 is where `γ_J=√ρ−ρ` peaks, so the strip is widest and δ* closest to capacity — i.e. −38% is
the **best case for δ***. At the widely-deployed ρ=1/2 the regression is −43% to −50%; at ethSTARK's
actual n=2²² even at ρ=1/4 it is −40.5%. B.2 is explicitly "the column a wins-only benchmark hides,"
so quoting the single mildest cell (and using n=2²⁰ while B.1 uses ethSTARK's n=2²²) softens the very
cost the column exists to expose.
**Fix:** either label the −38% "(ρ=1/4, n=2²⁰ — the mildest cell; −43 to −50% at ρ=1/2)" or give the
range. Also reconcile n between B.1 (2²²) and B.2 (2²⁰): at ρ=1/4, n=2²² gives δ*=1.189 b/q → −40.5%,
not −38%.

### F4 [MINOR] — "proof size ∝ queries → +60% bigger / ~30% smaller" ignores the fixed commit-phase, DEEP, and final-poly mass that does NOT scale with s.
Both B.1 ("proof and verify scale with s") and B.2 (+60% proof/verify) treat proof size as exactly
∝ query count. For bare FRI the query-phase openings dominate, so this is a fair leading-order
statement — but a *real STARK* proof also carries the r fold-commit roots, the DEEP out-of-domain
evaluations, the trace/composition commitments, and the final FRI polynomial, none of which scale
with s. `ethstark_absolute_bits.md` itself demonstrates this: the +36.7 bit gain at 100b/e=3 is
**capped to +21.1** by ethSTARK's own commit ceiling `−log₂ε₀=122`. B.1 inherits that caveat (it
notes "realizes +21 at e=3"); **B.2 does not carry the commit-ceiling caveat at all**, so its clean
"+60%" is the query-phase figure presented as a whole-proof figure.
**Fix:** in both B.1 and B.2, say "**query-phase** proof/verify" and add "the fixed commit-phase /
DEEP / final-poly terms do not scale with s, so the whole-proof effect is smaller (and can saturate
against the commit ceiling, as at ethSTARK 100b/e=3)." This is the "DEEP/quotient a real STARK wraps
around FRI" cost — currently omitted from B.2.

### F5 [MINOR] — "may need larger extension e" (B.3) is a cost only in the fixed-s (bits-gained) view; in the fixed-λ (deploy) view — the section's own preferred framing — it is absent.
`ethstark_absolute_bits.md` §3B is explicit: the queries-saved view "is not commit-ceiling-distorted,
since each targets a λ below the ceiling." The "raise e / more hashing" cost bites only when you try
to cash the full query-radius gain at *fixed s* (the view the source itself calls "the less clean
one"). Listing it as a flat universal cost overstates it for a deployer who uses δ* to cut queries at
fixed target.
**Fix:** qualify the B.3 row: "in the *bits-at-fixed-s* view only; absent in the queries-saved-at-
fixed-λ deployment view."

### F6 [MINOR] — B.2's epistemic-win blurb "moves most of the bits onto a proved list bound" conflates list-SIZE-proved with soundness-proved.
What is [THM] is the list **size** `Λ_max=Λ₀`. Converting that to the soundness radius the b/q figure
needs is the list→proximity-gap transfer, which for the deployment-relevant **fold line** is not
merely open but has its FRI-native shortcut **resolved-NEGATIVE** (`descent_e2_dial_attempt.md`:
fold generator high in both degree and weight, escapes both [THM] escape sectors; gated on arithmetic
self-averaging). So for the fold line **all** of δ*'s soundness bits ride the self-averaging
conjecture, not "most on a proved bound." The genuine epistemic point is narrower and still valid:
δ* trades the *up-to-capacity* conjecture (disproved at boundary, must carry a Θ(1/log n) margin) for
a *proved list size* + the *self-averaging* conjecture (not disproved at boundary, empirically holds).
That is a real improvement in conjecture quality — but it is "a safer conjecture," not "mostly proved."
**Fix:** reword to "it replaces the up-to-capacity conjecture (disproved at its boundary) with a
proved list-size bound plus the narrower self-averaging conjecture (not disproved, empirically holds)
— a better epistemic footing, not a proved soundness radius." The top-rail already says this; make
B.2's inline blurb consistent with the rail.

### F7 [MINOR] — B.3 "loses the 31-bit prover ecosystem" is hedged against escape hatches that the note calls "narrow," but the circle hatch would recover a *flagship general-purpose* 31-bit prover (Stwo/M31).
The DAS short-codeword hatch genuinely does not touch general-purpose STARK proving (trace domains
n≥2¹⁶), so that half is fair. But the circle/M31 hatch is **not narrow**: Circle-STARK over M31 is a
general-purpose deployed prover (Stwo). Calling both hatches "narrow and not the general-purpose STARK
regime" understates the circle case. The honest gate is not narrowness but that the *deployed x-line*
circle-strip transfer is transport-conditional/unaudited (`circle_covered_strip_transfer.md`) — the
abstract-circle 62-bit budget is [THM-grade list size] but the deployed-code numbers are not yet
claimable.
**Fix:** change "Both are narrow and not the general-purpose STARK regime" → "the DAS hatch is narrow;
the circle hatch would recover a general-purpose 31-bit prover (Stwo/M31) but its deployed-code
transfer is transport-conditional (unaudited), so it cannot yet be claimed." This makes the cost
"loses the 31-bit ecosystem *unless the circle transport audit succeeds*" — the honest contingency.

### F8 [NIT] — internal-consistency wobbles.
- B.2 table lists queries "~1.6–1.7·s" but proof/verify "~1.6×"; if proof ∝ queries they should carry
  the same 1.6–1.7 range. (At ρ=1/4: 1.61 at n=2²⁰, 1.68 at n=2²², 1.76 at n=2²⁴ — so 1.6–1.7 covers
  n up to ~2²²; n=2²⁴ is 1.76, just above.) Make the two rows use the same range.
- B.5 Diamantane figures (4–16× over entropy; ~100–1900× decode; 3.2–24.7× / 6–18×) reproduce against
  `methods_comparison_table.md` T2–T4 to the extent the shown rows allow (T2: 4.31–15.96×; T4:
  1736–1887× at n=2²⁰; T3: 3.5–7.0× shown, 11.9–18.3× loss shown). Consistent; no action beyond noting
  the 24.7× / lower-bound endpoints come from rows not reproduced in the consolidated table.

---

## RECOMPUTATION LOG (independent, `python3`, all four rates)

Formulae: `γ* = (1+log₂n)/(2·log₂p)`; capacity b/q `= log₂(1/ρ)`; δ* b/q `= −log₂(ρ+γ*)`;
clean-Johnson b/q `= ½log₂(1/ρ)`; `γ_J = √ρ−ρ`; regression `= 1 − δ*ᵇ/cap`; query-multiplier
`= cap/δ*`.

**B.2 spine, ρ=1/4:** capacity `= log₂(1/0.25) = 2.000` ✓. At n=2²⁰, p=2⁶¹: `γ*=21/122=0.17213`,
`ρ+γ*=0.42213`, `δ*ᵇ=−log₂(0.42213)=1.244` ✓. Regression `1−1.244/2=−37.8% ≈ −38%` ✓. Query
multiplier `2.000/1.244=1.607 → +60.7%` ✓ ("~1.6·s, +60%"). At n=2²² (ethSTARK): `1.682 → +68%`; at
n=2²⁴: `1.760 → +76%`. So "1.6–1.7·s, +60–70%" is correct for ρ=1/4, n∈[2²⁰,2²²]; n=2²⁴ exceeds 1.7.

**Regression vs capacity, 61-bit, all rates (— = empty strip):**

| n | ρ=1/2 | ρ=1/4 | ρ=1/8 | ρ=1/16 |
|---|---|---|---|---|
| 2²⁰ | −42.7% | −37.8% | −41.6% | −47.7% |
| 2²² | −46.2% | −40.5% | −44.2% | −50.1% (γ*>γ_J) |
| 2²⁴ | −49.6% | −43.2% | −46.7% | −52.4% (γ*>γ_J) |

**Query multiplier (cap→δ*), 61-bit, all rates:**

| n | ρ=1/2 | ρ=1/4 | ρ=1/8 | ρ=1/16 |
|---|---|---|---|---|
| 2²⁰ | 1.745 | 1.607 | 1.713 | 1.912 |
| 2²² | 1.857 | 1.682 | 1.793 | 2.006 |
| 2²⁴ | 1.982 | 1.760 | 1.875 | 2.102 |

→ −38% and +60% are the **minimum** regression / multiplier over the box (ρ=1/4 peak strip, small n).

**B.1 gain vs Johnson (queries saved), ρ=1/4:**
- vs clean `½log₂(1/ρ)` (B.0's baseline): 19.6% (n=2²⁰), 15.9% (n=2²²).
- vs ethSTARK `√ρ(1+1/2m)`, m=3 (B.1's actual): 37.5% (n=2²⁰), 34.6% (n=2²²) → after list term/rounding
  the script yields **28/29/31%** at 80/100/128b — reproduced.
- recovery-of-factor-2 in b/q: 24.4% (n=2²⁰), 18.9% (n=2²²) at ρ=1/4 → matches `methods_comparison` T5
  "~24–27%".

**`ethstark_calibration.py` rerun:** Stage-1 gate PASSES (λ=80.43/99.87/127.87, <0.15 bit). Stage-2
queries-saved 79→57 (28%), 104→74 (29%), 140→97 (31%); bits-gained +26.4/+36.7/+51.5, realized
+26.4/+21.1(capped@122)/+51.5. **Exact match to B.1's −22/−30/−43 and +26/+37/+52. Zero drift.**

**`fri_pricing_table.py` rerun:** factor-2 `(b)/(a)=2.00` at every rate ✓; δ* @61b = 0.573/1.244/
1.751/2.092 and @Goldi = 0.591/1.272/1.791/2.142 at ρ=1/2,1/4,1/8,1/16 ✓; strip EMPTY at all 31-bit
fields, nonempty ethSTARK-p/Goldilocks ✓.

**Escape-hatch cross-checks:** DAS n=2⁹ column code, +15.5% radius on 31-bit (δ*=0.338 vs δ_J=0.293) ✓
matches `fri_das_repricing.md` §2.2. Circle 62-bit twisted budget, deployed x-line transport-conditional
✓ matches `circle_covered_strip_transfer.md`.

---

## What is SOLID (survived attack)
- The B.2 regression is real, correctly signed, and its stated numbers reproduce exactly at their
  stated cell (ρ=1/4).
- B.1 reproduces from source with no drift; the validation gate passes.
- The strip's 31-bit emptiness, the factor-2, and the field-gating are independently reproduced.
- The conditionality (list-size [THM]; soundness conversion gated on self-averaging; FRI-native
  shortcut resolved-NEGATIVE for the fold line) is disclosed in the top rail, B.1's tag, B.3, and B.6.
- B.4's transparency / per-query-logic / list-size-no-asterisk rows are honest (subject to F1's
  recursion qualification on the prover-time row).
