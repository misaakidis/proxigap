# Deep-hole counterexample attempt against C1: do deep holes glass μ_n? — a single-pole no-glass lemma

*2026-07-23, Track-A depth agent (ADVERSARIAL hat — trying to BREAK C1, not defend it). Charge:
construct a deep-hole glass instance — a `(p, high-degree fold line)` on smooth `μ_n` with
super-polynomial worst-case cluster count `N̄ = |Γ|`, outside the classified exceptional family
`{1217,1249,2113,2273,2657}` — that would REFUTE C1 (self-averaging). The named-but-never-attempted
route (`crites_stewart.md` §3): deep holes `1/(x−a)`, which Crites–Stewart used to break
up-to-capacity. I genuinely hunted; I set aside the "no glass" prior. Tools: `open_family_gamma.py`
core (machine-cross-validated), new `experiments/deep_hole_hunt.py` + an exact structural
verification (below). Per `RESEARCH_METHODOLOGY.md` §7. No file modified; no commit.*

---

## CORRECTION 2026-07-23 (post independent-judge review; `judge_deep_hole.md`)

*Per `RESEARCH_METHODOLOGY.md` §6 — recorded, not silently rewritten. The judge confirmed the
**single-pole collapse lemma is SOUND, exact, and scale-independent** (the `(x−a)`-twist is a Hamming
isometry, `a ∉ μ_n`; every bad-`z` witness has `(x−a)c ∈ RS_{<k+1}`, reproduced 100% independently).
Two overclaims are retracted:*

- **[MAJOR — retract the §3 sums-of-deep-holes collapse].** The `m=1` magic works **only** because
  `V′ = 1` is a *constant*, so `(x−a)RS_{<k} + ⟨1⟩ = RS_{<k+1}` is a **standard** RS code T1 covers.
  For `m ≥ 2`, `V′` has degree `m−1 ≥ 1` (non-constant), and `V·RS_{<k} + ⟨V′⟩` is a dimension-`(k+1)`
  **non-standard** code that un-scales (by nowhere-zero `V`) back to `RS_{<k} + ⟨f₂⟩` with
  `deg f₂ = n−1` — the **original high-degree `[GATED:C1]` object**. T4's low-degree theorem assumes a
  *standard* base code, so "few deep holes ⟹ low-degree ⟹ `[THM]`-poly" **mis-applies T4** and is
  withdrawn. Corrected status: **single-pole deep holes collapse (proven); tuned COMBINATIONS of deep
  holes are NOT shown to collapse — that escape is formally OPEN.** Numerically no escape found (sums
  track the single pole to ratio 1.0 at every tested radius), but `n≤16` gives a strip interior only
  0–1 integers wide, so it is **unrefuted-but-undecided, not blocked.**
- **[MINOR — the headline "verification" table is at the capacity edge].** `556≤560, 1797≤1820,
  4784≤4960` are measured at `a = k+1`, where `|Λ(RS_{<k+1})| = C(n,k+1)` is the **fully saturated,
  vacuous** list (`560=C(16,3)`, `1820=C(16,4)`, `4960=C(32,3)` exactly). These confirm the
  **`(x−a)`-twist ALGEBRA and the containment `|Γ| ≤ list`**, NOT poly-control in-strip. The in-strip
  poly-boundedness rests on the **T1 lemma (scale-independent)** — `|Γ| ≤ Λ_max(RS_{<k+1}, a)`, which
  is `Λ₀=poly` *above `RS_{<k+1}`'s melting/injectivity threshold* (holds at the deployed prize box;
  there is an `O(1/n)` sub-band near the strip's capacity edge where the augmented code is melted and
  the bound is the open `Λ_max`, not `Λ₀`) — not on these edge numerics.

*Retained as SOUND: the single-pole collapse lemma (§2), the capacity-regime/strip-disjointness for
single poles (§5), the BKR additive contrast (§6, tagged down to `[DERIV]` on the multiplicative-twist
half). The §0 verdict, §3, §7 are rescoped below.*

---

## 0. Verdict, front-loaded

> **NO GLASS FOUND. A SINGLE deep hole provably COLLAPSES to the T1-controlled fixed-word slice on
> `μ_n` (exact lemma); engineered COMBINATIONS of deep holes are NOT shown to collapse (open, but no
> enhancement found). This is a single-pole no-glass lemma, not a whole-family "no-glass THM".**
>
> **SINGLE-POLE: structurally blocked (exact lemma). ENGINEERED COMBINATIONS: undecided (no
> counterexample found, but not closed).**
>
> **THE SINGLE-POLE COLLAPSE LEMMA `[THM: exact algebra + MEASURED-exact verification of the twist]`.**
> On `μ_n`, a single-deep-hole fold line `{f₁ + z·(1/(x−a))}` (`a ∉ μ_n`, so `x−a` is nowhere zero —
> a Hamming isometry) has bad-parameter count
> ```
>     |Γ|  =  #{z : ∃ c ∈ RS_{<k}, agr(c, f₁ + z/(x−a)) ≥ a_thr}
>          ≤  |Λ( RS_{<k+1}, agreement ≥ a_thr, g )|,   g := (x−a)·f₁,
> ```
> the **fixed-word list of the STANDARD code `RS_{<k+1}` on `μ_n`** around the fixed word `g`. Reason:
> `z` is bad iff `z = (x−a)(c − f₁)` is *constant* on the agreement set, i.e. `Q := (x−a)c` (in
> `(x−a)RS_{<k}`) agrees with `g + z·𝟙` there — a **constant-generator** line; and the augmented code
> `D = (x−a)RS_{<k} + ⟨𝟙⟩ = RS_{<k+1}` **exactly** (dim `k+1`; the `𝟙` is *constant* — this is what
> makes `D` STANDARD, and it is special to `m=1`). So a single deep hole is monomially equivalent to a
> **constant-generator (degree-0)** line over standard `RS_{<k+1}`, reducing deep-hole-C1 to the
> ordinary fixed-word `Λ_max(RS_{<k+1})` question — which **T1 closes above `RS_{<k+1}`'s
> injectivity/melting threshold** (incl. the deployed prize box). **Single deep holes add NO new
> counterexample mechanism.**
>
> **ENGINEERED COMBINATIONS — OPEN (retracted overclaim).** For a sum `Σ_{i=1}^m 1/(x−a_i)`, the
> twisted generator `V′` has degree `m−1 ≥ 1` (NON-constant for `m ≥ 2`), so the augmented code is a
> **non-standard** dim-`(k+1)` code that un-scales back to the *original* high-degree `[GATED:C1]`
> object — T1's low-degree theorem does **not** apply. So **tuned combinations of deep holes are NOT
> shown to collapse.** Numerically they show no enhancement (sums track the single pole to `ratio 1.0`
> at every tested radius, `n≤48`), but the strip interior is 0–1 integers wide at that scale, so this
> is **unrefuted-but-undecided**, not blocked.
>
> **Twist verified exactly** (`n=8,16,32`, `k=2,3`): for **every** bad `z`, `(x−a)c ∈ RS_{<k+1}` —
> `100%`; and the containment `|Γ| ≤ |Λ(RS_{<k+1})|` holds (`556 ≤ 560`, `1797 ≤ 1820`, `4784 ≤ 4960`).
> **⚠ Caveat:** these counts are at `a_thr = k+1` = the **capacity edge** of `RS_{<k+1}`, where the
> RHS `= C(n,k+1)` is the **saturated, vacuous** list — so they confirm the **twist algebra and the
> containment**, NOT poly-control. In-strip poly-boundedness rests on the T1 lemma (scale-independent),
> not on these edge numbers.
>
> **The regime answer (Q1, for single poles).** A single deep hole gives a *large* bad-count only at
> the **capacity edge** (`a_thr → k`, where `|Λ(RS_{<k+1})| → C(n,k+1)` and T1 is vacuous) — the
> regime where Crites–Stewart broke *up-to-capacity* (`γ = 0`). Above `RS_{<k+1}`'s melting threshold
> (which covers the deployed prize box, and all but an `O(1/n)` sub-band near the strip's capacity
> edge) the same list is condensate-small. **So single-pole deep-hole clusters are a capacity-regime
> phenomenon, disjoint from C1's deployed strip — the single-pole route is structurally blocked; the
> combination route is open. C1 is supported for the tested route, not proved.**

---

## 1. The regime question (Q1) — answered `[DERIV + MEASURED]`

Deep holes are maximally-far words: a deep hole sits at `δ = covering radius = 1−ρ = capacity`
(`γ = 0`). The covered strip is `γ ∈ (γ*, γ_J)` — strictly **below** capacity (`γ > γ* > 0`), i.e.
`δ ∈ (δ_J, 1−ρ−γ*)`. So the deep-hole word *itself* lives above the strip. But C1 is not about the
deep-hole word; it is about the **bad-parameter count of the deep-hole LINE** `{f₁ + z·u_a}` at a
**strip** error budget `E` (agreement `a_thr = n−E`). The line passes through words at many
distances, and `|Γ|(a_thr)` counts the `z` whose line-point is `a_thr`-close.

The lemma (§2) resolves this cleanly: at a **strip** agreement `a_thr` (above the `RS_{<k+1}` Johnson
threshold `√(nk)`), `|Γ| ≤ |Λ(RS_{<k+1}, ≥a_thr, g)|` is a **past-Johnson fixed-word list of standard
RS**, bounded by T1's condensate `Λ₀ = poly`. As `a_thr → k` (capacity), that list saturates to
`C(n,k+1)` and the bound goes vacuous — but that is the capacity regime, not the strip. **So the
deep-hole cluster is capacity-regime; in the strip it is T1-confined.** This is the same boundary
that makes the *fold* overshoot to capacity (`fold_as_shortening.md`): deep holes and the fold both
live at the capacity edge, which is exactly where the covered-strip arithmetic does not reach and
does not need to.

---

## 2. The deep-hole collapse lemma — the structural core `[exact algebra + MEASURED-exact]`

**The `(x−a)`-transformation.** `z` is bad for `{f₁ + z u_a}` (`u_a = 1/(x−a)`) w.r.t. `RS_{<k}` iff
there is `c ∈ RS_{<k}` with `f₁(x) + z/(x−a) = c(x)` on an agreement set `A`, `|A| ≥ a_thr`. Clearing
`(x−a)`:
```
    z = (x−a)(c(x) − f₁(x))  on A     ⟺     Q(x) − g(x) = z  on A,
    Q := (x−a)c ∈ (x−a)RS_{<k},   g := (x−a)f₁  (fixed).
```
So `z` bad ⟺ `∃ Q ∈ (x−a)RS_{<k}` with `agr(Q, g + z·𝟙) ≥ a_thr` — the bad-parameter count of the
**constant-generator** line `{g + z·𝟙}` w.r.t. the code `C' = (x−a)RS_{<k}`. The map `c ↔ Q=(x−a)c`
is a bijection, so this is an **exact equality** of counts.

**The augmentation is standard RS.** `D := C' + ⟨𝟙⟩`. Now `C' = (x−a)RS_{<k} ⊆ RS_{<k+1}` (degrees
`≤ k`), `⟨𝟙⟩ ⊆ RS_{<k+1}`, `dim C' = k`, `𝟙 ∉ C'` (no nonzero constant is `(x−a)·poly`), so
`dim D = k+1 = dim RS_{<k+1}` and `D ⊆ RS_{<k+1}` ⟹ **`D = RS_{<k+1}` exactly.** By the cluster
reduction (`cluster_count… §2.1`), each bad `z` maps to a codeword of `D = RS_{<k+1}` near `g`, so
```
    |Γ|  ≤  |Λ( RS_{<k+1}, ≥ a_thr, g )|   —   a FIXED-WORD list of STANDARD RS on μ_n.
```
This is the persistent / `Λ₀` slice that **norm-rigidity T1 bounds** (`= O(n)` in a covered cell,
`audit_norm_per_rung_PROMOTED.md`; the exact object discharged as `L̄` in `cluster_count… §1`). The
deep hole's degree-`(n−1)` generator is "**secretly a constant**" after the `(x−a)`-twist, so it
lands in the **low-degree/fixed-word [THM] sector**, not the open high-degree/gas sector.

**Numerical verification — of the ALGEBRA, at the capacity edge** (`experiments/`, self-contained):

| cell | bad-z count `|Γ|` | `|Λ(RS_{<k+1})|` `= C(n,k+1)` | `|Γ| ≤ list` | every `(x−a)c ∈ RS_{<k+1}`? |
|---|---|---|---|---|
| n=16 k=2 | 556 | 560 `= C(16,3)` | ✓ | ✓ (556/556) |
| n=16 k=3 | 1797 | 1820 `= C(16,4)` | ✓ | ✓ (1797/1797) |
| n=32 k=2 | 4784 | 4960 `= C(32,3)` | ✓ | ✓ (4784/4784) |

**100% of bad parameters twist into the standard code `RS_{<k+1}`, and the containment `|Γ| ≤ L̄`
holds — the transformation is an exact identity, confirmed.** ⚠ **But these are at `a_thr = k+1` =
the capacity edge of `RS_{<k+1}`, where `|Λ(RS_{<k+1})| = C(n,k+1)` is the fully saturated, VACUOUS
list.** So this table confirms the **twist algebra + containment**, NOT poly-control: `|Γ| ≤ C(n,k+1)`
at capacity is information-free. **The in-strip poly bound comes from the T1 lemma (scale-independent,
above `RS_{<k+1}`'s melting threshold), not from these numbers.** (An independent probe at the first
in-strip radius `a=k+2` shows `|Γ|` collapsing to `~0`, consistent with the lemma but not a large-`n`
strip-interior test — see §9.)

---

## 3. Engineered sums of deep holes — OPEN (the `m=1` collapse does NOT extend) `[DERIV + MEASURED]`

⚠ **This section's original "sums also collapse" claim is RETRACTED** (see the CORRECTION block). A
sum `f₂ = Σ_{i=1}^m 1/(x−a_i)` transforms under `V(x) = ∏_i(x−a_i)`: `z` bad ⟺
`z·V'(x) + V(x)f₁(x) = V(x)c(x)` on `A` (`V' = Σ_i ∏_{j≠i}(x−a_j) = V′`), i.e. a line with **generator
`V'` of degree `m−1`** and base `Vf₁` w.r.t. `V·RS_{<k}`. **The `m=1` magic does NOT carry over:**

- `m=1`: `V′ = 1` is **constant**, so `(x−a)RS_{<k} + ⟨1⟩ = RS_{<k+1}` is a **standard** RS code, and
  T1's low-degree/fixed-word theorem applies. ✓ (§2, the real lemma.)
- `m ≥ 2`: `V′` has degree `m−1 ≥ 1` (**non-constant**). `V·RS_{<k} + ⟨V′⟩` is a dimension-`(k+1)`
  **NON-standard** code; un-scaling by the nowhere-zero `V` returns `RS_{<k} + ⟨f₂⟩` with
  `deg f₂ = n−1` — the **original high-degree `[GATED:C1]` object** (circular). **T1's low-degree
  theorem assumes a *standard* base code `RS_{<k}`, so it does NOT apply to the generator `V′` over the
  non-standard base `V·RS_{<k}`.** The earlier "few ⟹ low-degree [THM]-poly / many ⟹ generic" dichotomy
  **mis-applied T4 and is withdrawn.**

> **Status: tuned COMBINATIONS of deep holes are NOT shown to collapse — the engineered-combination
> escape is formally OPEN.** `[GATED:C1]`

**Measured (countervailing, but not a proof):** `dhSum(m=2,4,8)` gives `|Γ|` tracking the single deep
hole and the random baseline to `ratio 1.0` at every tested radius (`n≤48`). So **no glass from sums
was found** — but at `n≤16, k=2` the strip interior is 0–1 integers wide, so a middle-`m` in-strip
enhancement simply cannot appear at this scale. **Unrefuted-but-undecided, not blocked** (§9 for the
deciding experiment).

---

## 4. Numerics — no glass signature `[MEASURED, n≤48; growth signature only]`

`experiments/deep_hole_hunt.py`, low rate `k=2` (widest strip), deep-hole battery
(`1/(x−a)` × several `a`; sums `m=2,4,8`; monomial `x^{n−1}=1/x`; CS-style deep-hole-aligned base
points `u^{(0)}`) vs random high-degree baseline:

```
  worst-case |Γ|, DEEP vs BASE, DEEP/BASE ratio:   ~1.0 at EVERY radius, EVERY cell
  growth signature (a = a_J−1, one step past Johnson):
     n=16: DEEP 560  BASE 559  ratio 1.0     (this cell's a_J−1 = k+1 floor)
     n=32: DEEP 2    BASE 2    ratio 1.0
     n=48: DEEP 0    BASE 0    ratio 0.0
```

**No deep-hole enhancement anywhere**; the deep-hole worst-case tracks the annealed/typical family to
`ratio 1.0`. (Honest caveat: at `k=2, n≤48` the strip window `[k+1, a_J]` is only 1–3 integers wide,
so the strip *interior* is barely resolved — the large values are at the `a=k+1` combinatorial floor,
where deep and baseline are equal by pure combinatorics. The **decisive** evidence is the exact
collapse lemma §2, which is scale-independent; the numerics corroborate, they do not carry.)

---

## 5. Why Crites–Stewart broke capacity but NOT C1's strip `[DERIV]`

CS's deep-hole line has many bad parameters **at a radius near capacity** — that is what refutes the
*up-to-capacity* CA/MCA conjecture (`γ → 0`). The single-pole collapse lemma explains this without
contradiction: at the **capacity edge** the containment `|Γ| ≤ |Λ(RS_{<k+1}, ≥a_thr, g)|` has
`a_thr → k`, where the fixed-word list saturates to `C(n,k+1)` (super-poly) and the **T1 bound is
vacuous** — so CS's large count is real *there*. Above `RS_{<k+1}`'s **melting/injectivity threshold**
the *same* list is condensate-small (T1-bounded, `Λ₀ = poly`). **⚠ Scope (judge F4):** "above melting"
is not literally the *whole* covered strip — there is an `O(1/n)` sub-band near the strip's capacity
edge, between `RS_{<k}`'s and `RS_{<k+1}`'s melting curves, where the parent is frozen but the augmented
code is melted and the bound is the open `Λ_max`, not `Λ₀`. At the **deployed prize box**
(`p ≈ 2^{200}`, above both thresholds) this sub-band closes and single deep holes ARE blocked. So the
*deployment* statement is clean; the "single deep holes are T1-poly across the *entire* covered strip"
statement is over-strong by that `O(1/n)` sliver. C1 is a strip statement; single-pole deep holes are
a capacity object; at deployment they do not meet.

---

## 6. Multiplicative vs additive — the structure that blocks the SINGLE pole `[DERIV]`

The single-pole collapse is a **multiplicative-domain** fact: the `(x−a)`-twist (a Hamming isometry,
`a∉μ_n`) sends `RS_{<k}` into `RS_{<k+1}`, and the augmented code `(x−a)RS_{<k} + ⟨𝟙⟩` is *again the
standard RS code* `RS_{<k+1}` that norm-rigidity controls — the multiplicative structure **absorbs**
the *single* deep-hole twist back into the covered-cell family. **(This clean absorption is special to
`m=1`; for combinations `m≥2` the augmented code is non-standard, §3 — so "the multiplicative
structure blocks the glass" is demonstrated for the single simple pole, not for deep holes in
general.)** The corpus's additive-vs-multiplicative dichotomy is the backdrop `[VERIFIED at source:
it_lens_for_fri_starks.md §3.2, condenser_lower_bound_verdict.md]`: BKR subspace-vanishing polynomials
are a genuine super-poly bad family native to `𝔽_2`-linear subspaces. That an additive analog of the
`(x−a)`-absorption *fails* (the additive twist not landing back in a bounded code) is the natural
`[DERIV]` reading of the dichotomy, asserted here, not exhibited.

---

## 7. Honest outcome (Q4)

**Taxonomy verdict: SPLIT — (b) CONSTRUCTION FAILS for single poles; (c) INCONCLUSIVE for engineered
combinations.**

- **Single simple poles: structurally BLOCKED (exact lemma).** A single deep hole collapses (exactly,
  via the `(x−a)`-isometry) to the fixed-word `Λ_max(RS_{<k+1})` question on `μ_n` — the
  already-classified standard question T1 closes above `RS_{<k+1}`'s melting threshold (deployment
  included). Single deep holes add **no new counterexample mechanism**; its large bad-count is confined
  to the capacity edge, disjoint from the deployed strip.
- **Engineered COMBINATIONS (`m≥2`): OPEN.** The collapse does **not** extend (§3, the `m=1` magic
  needs `V′` constant); combinations stay in the high-degree `[GATED:C1]` sector, un-reduced. **No glass
  found** (sums track the single pole to ratio 1.0, `n≤48`), but the strip interior is 0–1 integers
  wide at that scale, so this is **unrefuted-but-undecided, not blocked.**

**Net for C1:** this **SUPPORTS C1 on the tested front (single poles) and leaves the combination front
open — it does NOT prove C1.** The single-pole lemma is the session's first *positive-for-C1*
structural result: the most-cited counterexample vehicle, in its simplest form, reduces to the
already-classified standard fixed-word question rather than adding a new exceptional mechanism on
`μ_n`.

**NO [CANDIDATE-COUNTEREXAMPLE] flagged.** I hunted (single, sums `m≤8`, monomial, CS-aligned bases,
across `n≤48`); no growth signature emerged. But I do **not** claim a complete structural block — the
combination route (§3, §9) is a real, undecided open front, and future glass-hunting should target it.

---

## 8. Ledger

| claim | tag |
|---|---|
| deep hole `1/(x−a)` is degree-`(n−1)` on `μ_n` (full degree; in the open high-degree sector a priori) | **[DERIV]** |
| `(x−a)`-transformation: deep-hole line ⟺ constant-generator line w.r.t. `(x−a)RS_{<k}` (exact bijection of bad-z) | **[THM, exact algebra]** |
| augmentation `D = (x−a)RS_{<k} + ⟨𝟙⟩ = RS_{<k+1}` exactly (dim `k+1`) | **[THM, exact algebra]** |
| `|Γ|(single deep hole) ≤ |Λ(RS_{<k+1}, ≥a, (x−a)f₁)|` = fixed-word list of standard RS on `μ_n` | **[THM, exact containment]** |
| twist-algebra numbers (556≤560 etc.) are at `a=k+1` = capacity edge, RHS `=C(n,k+1)` VACUOUS — confirm ALGEBRA not poly-control | **[MEASURED, edge — corrected]** |
| every bad-z codeword `c`: `(x−a)c ∈ RS_{<k+1}` (100% of bad z, cells `n=8,16,32`) | **[MEASURED, exact]** |
| T1 confines the fixed-word list to `Λ₀=poly` **above `RS_{<k+1}`'s melting threshold** (deployment); `O(1/n)` sub-band near capacity edge is open `Λ_max` | **[THM, corpus T1 — scoped]** |
| ⚠ RETRACTED: "sums of deep holes also collapse (few⟹[THM], many⟹baseline)" — `V′` non-constant for `m≥2`, base code non-standard, T4 inapplicable; combinations OPEN | **[correction]** |
| combinations `m≥2` show no enhancement (ratio 1.0, `n≤48`) but strip interior 0–1 wide ⟹ undecided | **[MEASURED, INCONCLUSIVE]** |
| single-pole large bad-count is a CAPACITY-edge (`a→k`) phenomenon; disjoint from the deployed strip | **[DERIV]** |
| CS broke up-to-capacity (`γ=0`); single-pole lemma reconciles (T1 vacuous at capacity, poly above melting) | **[DERIV + VERIFIED source: crites_stewart]** |
| additive-vs-mult dichotomy (BKR native) `[VERIFIED src]`; that the additive `(x−a)`-absorption fails is `[DERIV]` (asserted) | **[VERIFIED src + DERIV]** |
| **outcome: single poles BLOCKED (exact lemma) — C1 supported on that front; combinations OPEN; no counterexample candidate found** | **[assessment]** |

## 9. Caveats and followups

- **What would settle the OPEN combination front (§3).** A correct treatment of the non-standard
  dim-`(k+1)` code `V·RS_{<k} + ⟨V′⟩` (`m≥2`): either prove its fixed-word list is poly (plausible, but
  **norm-rigidity T1 does NOT cover it** — it is not a cyclotomic RS code), or exhibit a middle-`m` sum
  with super-poly in-strip `|Γ|`. Needs the vectorized large-`n` machinery (`n ≳ 2^{10}`, moderate `k`)
  to get a strip interior wider than 1 integer — the same deciding scale flagged in
  `jo_degree_count_route.md`. **This is the live glass-hunting target.**
- **Verify the single-pole lemma in-strip.** Re-run the containment at a radius strictly inside the
  frozen strip (above the melting curve, not at `a=k+1`) to give the "T1-controlled" claim measured
  content beyond the algebra (the current numbers are at the vacuous capacity floor).
- **This does not close C1.** Single deep holes are blocked; combinations are open; C1 the inequality
  remains open (direct SDP-3 / monodromy vehicles). Still, the single-pole lemma is the first
  *positive-for-C1* structural result of this session's adversarial hunt: the classified exceptional
  family `{1217,…,2657}` is a PTE/resultant phenomenon, and *single* deep holes do **not** add a new
  exceptional mechanism on `μ_n`.
- **Positioning:** a clean single-pole lemma citable in the paper's self-averaging discussion — "a
  single deep hole, the mechanism that breaks up-to-capacity and is native to additive domains,
  reduces (exactly, via the `(x−a)`-isometry) to the classified standard fixed-word question on smooth
  multiplicative `μ_n`; engineered combinations remain open."
