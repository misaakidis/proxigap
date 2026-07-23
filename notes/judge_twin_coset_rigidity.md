# JUDGE VERDICT — is the twin-coset block-free rigidity "PROVED-GRADE"? (Λ_max(twin) ≤ Λ₀ in the strip)

*2026-07-23, adversarial judge agent (NOT the author of `twin_coset_rigidity.md`). Charge: adjudicate
whether the "proved-grade" label on the twin-coset block-free rigidity upgrade is honest or one notch
too strong — the recurring failure mode this circle saga keeps hitting (prior judges caught "claimable"
and the twin-coset non-sequitur; this note is the next skeptic in that line). Method per
`RESEARCH_METHODOLOGY.md` §2–§6 (adversarial refutation, pun guard §5, retraction discipline §6).
Re-ran Experiment E + the fold check verbatim; ran three independent probes (extra in-strip cells the
note did not test; a fold-descent stress test with a negative control; a direct test of the
coupling-elimination sketch on real block-free collisions). Write-only, no commit, no edit.*

---

## VERDICT: **"PROVED-GRADE" is ONE NOTCH TOO STRONG. Downgrade to STRONGLY-EVIDENCED-WITH-A-NAMED-GAP.**

> **The Stwo upper bound `Λ_max(twin) ≤ Λ₀` in the covered strip is STRONGLY EVIDENCED, not proved-grade.**
> What is solid: (leg 1) the fold/RG descent is genuinely **[THM-grade + verified]** — I stress-tested it
> to 200 random δ across four primes with a negative control and it is exact; (leg 2) the in-strip
> injectivity is **[MEASURED, exhaustive at N=16]** and *more robust than the note showed* — I found
> zero block-free collisions and `Λ_max = Λ₀` on the twin coset not only at `w=3` but also at `w=4, w=5`
> and `m=4,6` in-strip, all primes incl. `p=127`, with no in-strip exception anywhere. But (leg 3) the
> **coupling-elimination sketch does NOT hold as a proof route.** Its core algebra is exact, but its
> stated residual (i) — "`R_P − R_Q ≠ 0` for a block-free δ" — is **FALSE**: I exhibited block-free
> collisions with `R_P ≡ R_Q` identically (48/48 at `p=127, w=2`; a large fraction at every cell). The
> reduction discards exactly the information (`b`, the phase) that distinguishes a block-free collision
> from a coset exchange, so the `R_P−R_Q` norm argument is **blind to a whole stratum** of block-free
> collisions. This is not "finish the height bookkeeping"; it is a refuted premise.

**Two one-line answers the mission asked for:**
- **Honest label for the Stwo upper bound:** *strongly evidenced* — THM-grade fold-descent recursion +
  exhaustive-at-`N=16` in-strip numerics (robust across several `(m,w)`, no `p=127` exception) — **with a
  named, still-open per-rung injectivity step whose currently-sketched route is incomplete (and whose
  stated residual (i) is false as written).** NOT proved-grade; NOT merely "measured at 4 points" either
  — the upgrade over the prior status is real, just overstated by one notch.
- **Does the coupling-elimination sketch hold?** Its *algebra* holds exactly (`b` cancels;
  `|P(ω^j)|² = |Q(ω^j)|²` at every window `j`, 100% of tested collisions). Its *use as a route to
  injectivity* does **not**: the modulus condition is necessary-not-sufficient, and for a whole class of
  genuinely block-free collisions `R_P − R_Q ≡ 0`, so the norm bound it invokes has nothing to bite on.

Nothing here refutes the *in-strip numeric result* — `Λ_max(twin) ≤ Λ₀` in-strip may well be true, and
the evidence for it is good. What is refuted is the claim that a *proof* is essentially in hand modulo
bookkeeping. The word to strike is "**proved-grade**."

---

## Route-by-route disposition

| leg | claim | verdict |
|---|---|---|
| **1. fold/RG descent** | `aμ_g∪a⁻¹μ_g → a²μ_{g/2}∪a⁻²μ_{g/2}`, arcs non-mixing, `S_{2j'}(δ)\|_D = S_{j'}(δ')\|_{D'}` exact | **SOUND — [THM-grade + verified]** (F6). Exact over 200 δ × 4 primes; negative control has teeth. Transfers the *recursion*, not the per-rung rigidity input. |
| **2. in-strip numerics** | zero block-free collisions, `Λ_max=Λ₀`, at same `γ*`, every prime incl. `p=127` | **SOUND & ROBUST — [MEASURED]** (F5). Reproduced; *strengthened* by extra in-strip cells the note omitted. Limited to `N=16`. |
| **3. coupling-elimination sketch** | pairing `j,−j` (free `S_{−j}=0`) eliminates `b`, reducing to x-line rigidity of `R_P−R_Q` at the same `γ*` | **ALGEBRA SOUND, ROUTE BROKEN** (F2, F3, F4). Residual (i) is FALSE; the reduction is lossy; "same `γ*`" is unsupported by the sketch. |
| **4. sub-γ* caveat** | extra block-free collisions confined to `γ<γ*`, vanish in-strip, don't move `γ*` | **SOUND — [MEASURED]** (F7). Confirmed; no in-strip exception at `p=127`. |
| **— "proved-grade" label** | Stwo `Λ_max ≤ Λ₀` in-strip is proved-grade modulo x-line bookkeeping | **OVERSTATED BY ONE NOTCH** (F1). The residual is more than bookkeeping. |

---

## Findings

### F1 — "PROVED-GRADE" is one notch too strong. **HIGH (the adjudication)**
The label rests on leg 3, a `[DERIV-sketch]`. A rigidity **upper** bound `Λ_max ≤ Λ₀` is a *for-all*
statement (no block-free config, at any scale in-strip, collides). Three things are needed to call it
proved-grade, and only two are present:
1. **Fold descent [THM-grade]** — present and verified (F6). But by itself it supplies the *tower
   recursion* (`level r ↔ level r+1`), **not** the per-rung injective base case. The note says this
   plainly ("fold-descent alone gives the tower engine but not the per-step injectivity"), which is
   exactly why leg 3 is load-bearing.
2. **In-strip numerics [MEASURED]** — present, exhaustive at `N=16` (F5). But `N=16` cannot establish a
   for-all past a scale; the note's own §5.4/fence concedes "asymptotic content rests on the fold-descent
   [THM] + the reduction sketch."
3. **The per-rung rigidity input (the norm/height argument) on the twin coset** — this is precisely what
   the subgroup proof (`audit_norm_per_rung_PROMOTED.md`) uses at each rung, and it is *not* transferred
   verbatim (the `a`-coupling obstructs the Galois-stable resultant). Leg 3 is the proposed replacement,
   and leg 3 does not close (F2). So the proof is **not assembled** — the recursion has no working base
   case on the twin coset.

The note's taxonomy calls the status "proved-grade modulo finishing the x-line height bookkeeping." That
phrase reads the residual as clerical. It is not (F2). Honest label: **strongly evidenced (THM descent +
comprehensive `N=16` in-strip numerics), one genuine proof step open and its currently-sketched route
incomplete.** This is the same "one notch" the prior judges struck ("claimable" → "claimable list-size
budget"; the §5.4 non-sequitur). The pattern recurs.

### F2 — the sketch's residual (i) is FALSE: block-free collisions with `R_P ≡ R_Q` exist. **HIGH (new, decisive for leg 3)**
The note lists as unfinished: "(i) `R_P − R_Q ≠ 0` for a block-free δ." I tested this directly on real
block-free twin-coset collisions (enumerated, then split into arc polynomials `P, Q`, then compared
`|P(ω^j)|² = R_P(x_j)` vs `|Q(ω^j)|² = R_Q(x_j)` at **all** `j`, which pins `R_P` vs `R_Q` as degree-`<g`
polynomials):

```
  p=127 N=16 w=2 : block-free pairs=48     | R_P≡R_Q (all j): 48/48   (ALL of them)
  p=127 N=16 w=1 : block-free pairs=11904  | R_P≡R_Q:        5760/11904
  p=191 N=16 w=1 : block-free pairs=16     | R_P≡R_Q:          16/16   (ALL of them)
  p=431 N=16 w=1 : block-free pairs=51616  | R_P≡R_Q:       20288/51616
  p=223 N=16 w=1 : block-free pairs=1616   | R_P≡R_Q:         976/1616
```

So residual (i) is **not merely unproven — it is refuted**: there exist genuinely block-free collisions
(verified NOT coset exchanges) for which `R_P − R_Q ≡ 0` identically. For those, the x-line object the
sketch feeds to the norm argument is the **zero polynomial**, which vanishes everywhere and carries **no**
"vanishes at few points ⟹ `p` small" leverage. The norm-of-`(R_P−R_Q)` engine is *structurally blind* to
this stratum. Because injectivity requires ruling out **every** block-free collision, and the sketch
cannot see the `R_P≡R_Q` ones, the route as written cannot prove `Λ_max ≤ Λ₀` — no amount of "height
bookkeeping" repairs a premise that is false. The note also invokes a "`P(ω^j)=0` branch handled
separately," but the `R_P≡R_Q` degeneracy is a *different* branch (nonzero `P`, equal autocorrelation)
that the note does not anticipate.

*Fairness/scope:* all these block-free collisions are **sub-γ*** (in-strip there are zero of them, F5), so
this does **not** break the in-strip numeric result. It breaks the *proof route*, i.e. leg 3, and with it
the "proved-grade" claim. The real reason block-free collisions vanish in-strip is therefore **not** the
mechanism the sketch identifies.

### F3 — the elimination is genuinely lossy: `|P|²=|Q|²` is NECESSARY, not equivalent. **MEDIUM (supports F2)**
The algebra is exact — verified: for 100% of block-free collisions across all tested cells,
`|P(ω^j)|² = |Q(ω^j)|²` holds at every window `j` (the identity `b^{2j} = −Q(ω^j)/P(ω^j) =
−P(ω^{−j})/Q(ω^{−j})` and its consequence are correct algebra + the `f=2` free conjugate). But the step
that cancels `b` **discards the phase**: the collision `b^j P(ω^j)+b^{−j}Q(ω^j)=0` requires a *single*
root-of-unity `b` to satisfy `b^{2j}=−Q(ω^j)/P(ω^j)` *simultaneously* for all `j=1..w`; the modulus
condition `R_P(x_j)=R_Q(x_j)` retains none of that cross-window phase consistency. `R_P, R_Q` are
**autocorrelations** of the arc coefficients — and equal autocorrelation is the textbook phase-retrieval
ambiguity: it does not pin the sequences, and (F2) is routinely satisfied with `R_P≡R_Q` by block-free δ.
So the reduction maps the collision condition to something *strictly weaker* than "δ is a coset exchange,"
losing exactly the information needed to certify injectivity. Attack point 2(a) resolves: **only
necessary, not equivalent — it cannot prove injectivity.**

### F4 — even for the `R_P≢R_Q` collisions, the height bookkeeping plausibly CHANGES `γ*`; "same γ*" rests only on numerics. **MEDIUM**
For the fraction of block-free collisions with `R_P≢R_Q`, `R_P−R_Q` is a nonzero integer polynomial
vanishing at the `w` window points, so a norm argument *could* in principle fire. But `R_P−R_Q` is an
**autocorrelation difference**: its integer coefficients are bounded by the arc weight (central
coefficient `= Σ dP_i²`, up to `~g`), **not** by `1` as in the subgroup norm object (`δ ∈ {−1,0,1}`,
height `≤ (2k)^{n/4}`). A larger archimedean height on one side of the inequality
`(forced-zeros)·log₂p ≤ (height)` yields a **larger** `γ*` (weaker rigidity), not the same one; the degree
of `R_P−R_Q` (up to `g`) also differs from the subgroup object. So the sketch, even with residual (i)
somehow patched, does **not** reproduce the subgroup `γ*` — it plausibly gives a different constant. The
note asserts "same `γ*`" and even writes "The comprehensive in-strip numerics are the evidence the constant
is unchanged; **this sketch is why**." That last clause is backwards: the sketch does *not* show the
constant is unchanged; the numerics (F5) are the *only* evidence for "same `γ*`," and the sketch, far from
being "why," points toward a *changed* constant. Attack point 2(b) resolves: **the unfinished bookkeeping
is not neutral — it can move the constant.**

### F5 — in-strip numerics: SOLID, and MORE robust than the note claimed. **credit / MEDIUM caveat on scale**
Experiment E reproduced verbatim: `w=3` (γ=0.1875, in-strip), bf-pairs `= 0` on subgroup AND twin at all
8 primes incl. `p=127`, `Λ_max = Λ₀ = 6`. I added the in-strip cells the note did **not** test:

```
  N=16 m=8 w=4 (γ=0.25) : twin bf-pairs=0, Λ_max=Λ₀=2, all primes  (genuine twin ✓)
  N=16 m=8 w=5 (γ=0.31) : twin bf-pairs=0, Λ_max=Λ₀=2, all primes
  N=16 m=6 w=3          : twin bf-pairs=0, Λ_max=subgroup, all primes
  N=16 m=4 w=3          : twin bf-pairs=0, Λ_max=Λ₀=4, all primes
```

No in-strip exception anywhere, and the twin coset is confirmed genuine (two arcs, `a²∉μ_g`, not a
subgroup coset) in every cell. This is real, exhaustive (not sampled) evidence and it is *broader* than the
note presented — I credit it fully. **Caveat:** every in-strip check is at `N=16` (the only enumerable
scale; `N=32` in-strip needs `C(32,16)≈6×10⁸` subsets, infeasible here). So the in-strip result is a
single-scale exhaustive fact, not a range of scales; the for-all-`N` content rests on legs 1+3, and leg 3
does not close (F2). This is why "strongly evidenced," not "proved."

### F6 — the fold descent is genuinely THM-grade; arcs do not mix. **credit / LOW**
Stress test (200 random δ, `j'` over the full half-window, primes `127, 191, 431`, arc sizes `g=8,16`):
`S_{2j'}(δ)|_D = S_{j'}(δ')|_{D'}` exact in **every** case; a negative control (arcs swapped in the target)
mismatches ~93% of the time, so the identity has teeth and is not a degenerate always-true. Structurally
sound: `a·ω^i ↦ a²·ω^{2i}∈a²μ_{g/2}` and `a⁻¹·ω^i ↦ a⁻²·ω^{2i}∈a⁻²μ_{g/2}`, antipodes fold within-arc
(2-to-1), no cross-arc term. Leg 1's `[THM-grade + verified]` label is honest. Its limitation is scope, not
correctness: it is the *recursion*, and the recursion's missing base case is leg 3.

### F7 — the sub-γ* caveat is honest and confirmed; the in-strip p=127 case is clean. **credit / LOW**
Reproduced: sub-γ* (`w=1,2`) the twin hosts extra block-free collisions at exceptional primes (`p=127`
ord `2⁷`; `p=431` ord `2⁴·27`, `Λ_max=86>70=Λ₀` at `p=431,w=1`), the subgroup mostly `0`. All of it is at
`γ<γ*`, and it vanishes at `w=3` in-strip. The note's framing ("marks γ*, doesn't move it") is supported.
The specific worry of attack point 4 — an in-strip exception at the M31-type `p=127` — does **not**
materialize: `w=3,4,5` at `p=127` are all clean (`Λ_max=Λ₀`, bf=0). So *if* the label were only about the
in-strip measurement, the caveat would be fine; the problem is the "proved-grade" word, not this caveat.

---

## Adjudication of the sketch (the mission's central sub-question)

**Is it sound as far as it goes, or does it hide a gap?** It hides a gap the note does not flag, and one it
does flag but misjudges the size of.

- **The exact algebra is real.** `b` cancels; `Q(ω^j)Q(ω^{−j}) = P(ω^j)P(ω^{−j})`, i.e.
  `|P(ω^j)|²=|Q(ω^j)|²`, at every window `j`. Verified 100%. This part of leg 3 is correct and is a genuine
  observation (the free `f=2` conjugate does remove the arc-shift `a` from the *modulus* equation).
- **But the reduction is lossy (F3) and its residual (i) is false (F2).** Cancelling `b` throws away the
  phase; the surviving condition `R_P≡R_Q` on the window is satisfied by block-free collisions *without*
  them being coset exchanges — verified, in some cells for 100% of them. So the map "block-free collision
  ⟹ `R_P−R_Q` vanishes at window points, and `R_P−R_Q≠0` forces `p` small" fails at its second clause: the
  hypothesis `R_P−R_Q≠0` is not implied and is often false. The x-line norm argument is blind to the
  `R_P≡R_Q` stratum, which is exactly the stratum that must be ruled out.
- **And the constant is not shown invariant (F4).** `R_P−R_Q` is an autocorrelation object with height
  `~g`, not `1`; its norm bound plausibly yields a *larger* `γ*`. "Same `γ*`" is a numerical finding, not a
  sketch consequence.

**Can it be completed or broken?** As written it is broken: residual (i) is refuted by computation, so the
route cannot be completed on its stated terms. A repaired route would need (a) a separate argument for the
`R_P≡R_Q` block-free stratum (which the modulus reduction cannot supply — it is where phase-retrieval
non-uniqueness lives), and (b) an honest height/degree accounting for the autocorrelation object that
actually reproduces `γ*` rather than assuming it. Neither is sketched. So the correct status of leg 3 is
**[DERIV-sketch, route incomplete — stated residual (i) refuted]**, not "[DERIV-sketch] modulo bookkeeping."

---

## Ledger

| claim under audit | judge status |
|---|---|
| fold descent `aμ_g∪a⁻¹μ_g → a²μ_{g/2}∪a⁻²μ_{g/2}`, arcs non-mixing, `S_{2j'}=S_{j'}∘fold` exact | **SOUND [THM-grade + verified]** (F6) — 200 δ × 4 primes, negative control |
| in-strip: twin block-free injective, `Λ_max=Λ₀`, bf=0, every prime incl. `p=127` | **SOUND [MEASURED, N=16]** (F5) — reproduced + broadened to `w=4,5`, `m=4,6`; single scale |
| elimination algebra: `b` cancels, `\|P(ω^j)\|²=\|Q(ω^j)\|²` at window `j` | **SOUND [verified 100%]** (F3) |
| residual (i): "`R_P−R_Q ≠ 0` for block-free δ" | **FALSE** (F2) — block-free collisions with `R_P≡R_Q` exist (48/48 at `p=127,w=2`) |
| leg 3 as a proof route to `Λ_max ≤ Λ₀` | **BROKEN** (F2, F3) — norm argument blind to the `R_P≡R_Q` stratum; reduction lossy |
| "same `γ*`" attributed to the sketch | **UNSUPPORTED by the sketch** (F4) — height of autocorrelation object plausibly moves `γ*`; numerics carry it |
| sub-γ* exceptional-prime excess confined to `γ<γ*`, no in-strip `p=127` exception | **SOUND [MEASURED]** (F7) |
| **"PROVED-GRADE" for the Stwo upper bound `Λ_max ≤ Λ₀` in-strip** | **ONE NOTCH TOO STRONG** (F1) → **STRONGLY-EVIDENCED-WITH-NAMED-GAP** |

**Bottom line.** The upgrade from "measured at 4 points" to "same `γ*`, comprehensively measured in-strip +
fold descent proven" is a genuine and largely honest advance — legs 1 and 2 are solid, and I strengthened
leg 2. But the title's "proved-grade" and the taxonomy's "proved-grade modulo finishing the x-line height
bookkeeping" overstate by one notch: the missing per-rung injectivity step is not clerical. Its sketched
route (leg 3) has exact algebra but is a *lossy* reduction whose stated residual (i) is **refuted by direct
computation** — block-free collisions with `R_P ≡ R_Q` are common, and the `R_P−R_Q` norm argument cannot
see them — and its "same `γ*`" is carried by the numerics, not the sketch (F4 suggests it could even
change). Recommended label: **"twin-coset block-free rigidity `Λ_max ≤ Λ₀` in-strip: STRONGLY EVIDENCED
(THM fold-descent recursion + exhaustive-`N=16` in-strip injectivity, no `p=127` exception); the per-rung
injective base case on the two-arc domain remains OPEN, and the coupling-elimination route to it is
incomplete (its modulus reduction is lossy; residual (i) false as stated)."** Strike "proved-grade."

*Probes (scratchpad, not committed): re-ran Experiment E + Fold verbatim; extra in-strip cells `w=4,5`
`m=4,6` (all bf=0, `Λ_max=Λ₀`); fold stress test 200 δ × {127,191,431} + negative control; direct test of
the elimination on all enumerated block-free collisions at `p∈{127,191,223,431}, N=16, w∈{1,2}` — algebra
100%, `R_P≡R_Q` for a large-to-total fraction of block-free δ. No existing file edited; no commit.*
