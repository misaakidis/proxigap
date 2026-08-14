# ADJUDICATION, laptop run 2: FORK A dead, strong trichotomy dead as operationalized — and the residual is the Laurent layer
**2026-08-14.** The three committed experiments (`experiments/laptop/exp{5,6,7}_*.py`) ran on the
laptop; results adjudicated here, all forks closed. Two decisive negatives, four positives, one
architecture revision. The headline: **the accident spectrum is now triply refuted as a driver of
`k ≥ 2` structure; the trichotomy survives only after widening its periodic leg to the
Laurent/Mann shape ("coset + bounded exceptions") derived in `EXACT_SHAPE_20260814.md` — and the
experiment's "residual" column turns out to be, in large part, exactly that widened layer,
measured.** HANDOFF untouched.

---

## 1. FORK A (exp5): NEGATIVE, decisively — accident words carry no list excess at k = 2

At both accident fields (97: 480 accident words; 113: 352), the accident-word list profiles are
statistically indistinguishable from the random `±1` controls — indeed the controls occasionally
*beat* them (a control word reaches agreement 14 at q=97; no accident word does). The universal
"2 codewords at `a ≥ 8`" row is the trivial level-set effect (every `±1` word agrees with the two
constant codewords on its two level sets, size ~8) and carries no information. Verdict:

> **The D=1 accident spectrum is invisible to k=2 list geometry.** Combined with the richness
> refutation (`15de7d2`: pencil richness does not track accident status) and the two
> witness-construction obstructions (`OP911_WITNESS_CONSTRUCTION_ATTEMPT`), this is the third
> independent negative. The accident/gas sector and the CAT/coset sector are **independent
> structures**: the accident spectrum is the exact theory of the D=1 dual count, and its
> `k ≥ 2` shadow — if there is one — is not through list mass, pencil richness, or naive witness
> transplantation.

FORK B resolves with the same lesson: pole-converted accident seeds do produce aperiodic-witnessed
bad slopes (2 per line, matching `L = 2`), **but so does the `±1` control at the control field**
(`pm1#0` at q=257: 2 aperiodic bad). The aperiodic witnesses exist — the R class is genuinely
nonempty — but their source is the *generic* level-set mechanism (Cho26's deep-point conversion
applied to the constant-codeword lists every `±1` word owns), not accidents. Comb seeds, by
contrast, give purely periodic witnesses (scale 8) — the fold structure survives conversion.

## 2. exp6: strong trichotomy dead as operationalized — but the "R" column is the CAT layer, measured

The control field q=257 has robustly nonzero residual (random lines: 5–8 at `a=4`; skeletons: 16
at `a=5`; pole line: 2), so the *strong* form (residual ≡ 0 at control fields) is refuted. But the
decomposition of that residual is the round's most informative result:

- **The skeleton rows are field-independent and reproduce the banked band structure exactly.**
  At all three fields identically: 17 bad at `a=4,5`, collapsing to 1 at `a=6–8` — this is the
  season's measured `L=5→6` collapse (17→1, 16→0) re-derived by an independent engine. And the
  16 "R"-classified slopes at `a=5` are precisely the CAT witnesses: **one `μ₄`-fibre plus one
  point** — a 5-element set whose exact stabilizer is trivial, so the fibre-union classifier
  calls it aperiodic. The operational P-leg ("exact fibre union") was too rigid; the measured
  "R" at `a=5` is exactly `P⁺ ∖ P` where **P⁺ is the Laurent/Mann shape — coset + bounded
  exceptions — that `EXACT_SHAPE` derived as the true torsion-geometry class.** The experiment
  measured the derivation's necessity.
- **Genuine unstructured residual is small at and above Johnson** (exact Johnson agreement
  `√(nk) ≈ 5.66`): random lines carry 1 residual slope at `a=5` and none above; the bulk of
  their badness (12–17 slopes) lives at `a=4`, *below* Johnson, where large lists are generic
  and no structure is claimed by anyone.
- **Thm 10.1 verified exact: zero violations** in its proven regime (`a ≥ 9`), at all fields and
  lines — where, notably, no bad slopes exist at all at these cells. (At `a=4` the tangent count
  17 exceeds `⌊δn⌋ = 12`; no contradiction — `2r ≤ n−k` fails there, outside the theorem's
  hypothesis, and multiple explaining pairs contribute ratio sets.)
- **FORK-BAND resolves P**: the band's surviving slope at `a=6–8` is fibre-witnessed (scale ≥ 2)
  — the band edge is the coset layer, as the coset-layer hypothesis predicted.

## 3. exp7: telescope bijection holds — with honest low power

All 36 rows: Thm 9.4's bijection exact (fibre-witnessed top badness = bottom badness as slope
sets), zero top residual, including the one genuinely nontrivial row (q=97, 16→8, random line:
1 bad below ↔ 1 fibre-witnessed above). But most rows are 0↔0: the `k=1` bottom cells are too
rigid to carry badness, so the run confirms the bijection wherever testable while giving the
telescope's *induction step* only weak stress. The next real test is the rung
`(64, k=4) → (32, k=2)`, which needs a 4-point-interpolation list decoder instead of brute-force
codeword enumeration — registered as the follow-up builder task, not run here.

## 4. The revised architecture (superseding `MECHANISMS_NOT_PIGEONHOLE` §4)

> Every MCA-bad slope of every tested line, at every radius at or above exact Johnson, is:
> **(T)** tangent — proven and verified exact in its regime; or
> **(P⁺)** Laurent-shaped — witness = torsion coset + Mann-bounded exceptional points; the
> fold-descent applies to the coset part (Thm 9.4, bijection verified), and the exceptional
> part is bounded by the char-0 classification (`EXACT_SHAPE` §1); or
> **(R′)** deep-point/level-set generic — small (measured ≤ 1–2 per line at Johnson-and-above),
> field-robust, and *mechanistically explained* (Cho26's own conversion applied to universal
> small lists), hence countable by the same machinery that creates it.
>
> **The accident spectrum drops out of the slope classification entirely.** It remains the
> exact, closed, four-pillar theory of the D=1 dual count — and its role in the prize
> architecture is now confined to where it always was strongest: the almost-all-fields
> averaging (T2/T4) and the finite audits (T5), not the per-line geometry.

This is a cleaner and *more* provable architecture than the original trichotomy: T is a theorem
(Cho26 10.1), P⁺'s two halves are Thm 9.4 (proved) plus Mann/Laurent (classical, char-0, with the
mod-p transfer the one open leg), and R′ is generated by an identified mechanism rather than
being a mystery bucket. What was lost is any hope that the accident spectrum *directly* powers
the `k ≥ 2` count — three independent negatives now say it does not.

## 5. Fences

exp5's list-profile comparison is at one cell (n=16, k=2) with 40-word control samples; the
negative is decisive at this cell but the D=1→general-D bridge at *higher dimension* (`char0(M,D)`
extension) remains unexplored — the refutation is of the direct k=2 shadow, not of every
conceivable connection. exp6's P⁺ reading of the a=5 skeleton residual is an identification with
the previously measured CAT witnesses (116/116, same cell, same threshold), not a re-verification
of each witness's coset-plus-point form by this engine — a one-line classifier extension would
close that gap next run. exp7's support is genuine but thin. Nothing here proves the prize; the
revised architecture's open legs are the Mann/Laurent mod-p transfer and the telescope at a rich
rung. HANDOFF untouched per instruction.
