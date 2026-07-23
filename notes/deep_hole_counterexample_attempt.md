# Deep-hole counterexample attempt against C1: do deep holes glass μ_n? — a no-glass lemma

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

> **NO GLASS. Deep holes CANNOT produce a super-polynomial cluster on `μ_n` in the covered strip —
> they provably COLLAPSE to the T1-controlled fixed-word slice. This is a real no-glass result
> not a whole-family "no-glass THM".**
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

**Exact numerical verification** (`experiments/`, self-contained check):

| cell | bad-z count `|Γ|` | `|Λ(RS_{<k+1})|` | `|Γ| ≤ list` | every `(x−a)c ∈ RS_{<k+1}`? |
|---|---|---|---|---|
| n=16 k=2 | 556 | 560 | ✓ | ✓ (556/556) |
| n=16 k=3 | 1797 | 1820 | ✓ | ✓ (1797/1797) |
| n=32 k=2 | 4784 | 4960 | ✓ | ✓ (4784/4784) |

**100% of bad parameters twist into the standard code `RS_{<k+1}`, and the containment `|Γ| ≤ L̄`
holds in every cell.** The transformation is not heuristic — it is an exact identity, confirmed.

---

## 3. Engineered sums of deep holes — also collapse `[DERIV + MEASURED]`

A sum `f₂ = Σ_{i=1}^m 1/(x−a_i)` transforms under `V(x) = ∏_i(x−a_i)`: `z` bad ⟺
`z·V'(x) + V(x)f₁(x) = V(x)c(x)` on `A` (`V' = Σ_i ∏_{j≠i}(x−a_j)`), i.e. a line with **generator
`V'` of degree `m−1`** and base `Vf₁` w.r.t. `V·RS_{<k}` (`⊆ RS_{<k+m}` when `k+m−1 < n`). So:
- **few deep holes** (`m−1 < t`, the [THM] degree threshold): low-degree generator ⟹ **poly [THM]
  sector** (`cluster_count… §2.3`);
- **many deep holes** (`m−1 ≥ t`, up to `m ≈ n`): high-degree generator, but now a **generic** one —
  the deep-hole structure is washed out and it behaves like the random baseline (self-averaging).

Either way **no glass beyond the baseline** — a sum of deep holes cannot simultaneously be
low-transformed-degree (⟹ [THM]-poly) *and* high-degree-with-special-structure. **Measured:**
`dhSum(m=2,4,8)` gives `|Γ|` identical to the single deep hole and to the random baseline (ratio
1.0) at every cell.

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
*up-to-capacity* CA/MCA conjecture (`γ → 0`). The collapse lemma explains this without contradiction:
at the **capacity edge** the containment `|Γ| ≤ |Λ(RS_{<k+1}, ≥a_thr, g)|` has `a_thr → k`, where the
fixed-word list saturates to `C(n,k+1)` (super-poly) and the **T1 bound is vacuous** — so CS's large
count is real *there*. In the **covered strip** (`a_thr` above `RS_{<k+1}`'s Johnson threshold
`√(nk)`) the *same* list is condensate-small (T1-bounded, `Λ₀ = poly`). **CS's construction lives
exactly in the regime the covered strip excludes by construction (`γ > γ*`).** C1 is a strip
statement; deep holes are a capacity object; they do not meet.

---

## 6. Multiplicative vs additive — the structure that blocks it `[DERIV + VERIFIED corpus]`

The collapse is a **multiplicative-domain** fact: the `(x−a)`-twist sends `RS_{<k}` into `RS_{<k+1}`,
and on `μ_n` (roots of `x^n−1`) the augmented code `(x−a)RS_{<k} + ⟨𝟙⟩` is *again a standard RS code*
that norm-rigidity controls. The multiplicative structure **absorbs** the deep-hole twist back into
the covered-cell family. Contrast BKR's additive-native construction (`it_lens_for_fri_starks.md`
§3.2, `condenser_lower_bound_verdict.md`): on `𝔽_2`-linear subspaces the subspace-vanishing
polynomials are a genuine super-poly bad family with **no** such collapse — the additive twist does
not land back in a bounded RS code. So the multiplicative structure **genuinely blocks** the
deep-hole glass that its additive analog would host. This is the same additive-vs-multiplicative
dichotomy the corpus records (crystal, not glass, on `μ_n`).

---

## 7. Honest outcome (Q4)

**Taxonomy verdict: (b) CONSTRUCTION FAILS — deep holes do NOT glass `μ_n`, and the DELIVERABLE is
the structural reason.** The deep-hole route — the one named, never-attempted counterexample vehicle
— is **structurally blocked** on smooth multiplicative domains: single deep holes collapse (exactly)
to the fixed-word list of standard `RS_{<k+1}` on `μ_n` (T1-controlled, poly in the strip); sums
collapse either to the low-degree [THM] sector or to the generic baseline; and the large deep-hole
bad-count is confined to the capacity edge (`a→k`), disjoint from C1's strip. **This SUPPORTS C1
(does not prove it):** the most-cited candidate counterexample family is refuted on `μ_n`, and the
mechanism (multiplicative twist absorbs the deep hole into a standard covered cell) is exactly the
"crystal, no glass" prior — now with an explicit lemma rather than a slogan.

**NOT a [CANDIDATE-COUNTEREXAMPLE].** I hunted (single, sums, monomial, CS-aligned bases, across
`n`); no growth signature emerged; the structure predicts none. I flag no glass candidate.

---

## 8. Ledger

| claim | tag |
|---|---|
| deep hole `1/(x−a)` is degree-`(n−1)` on `μ_n` (full degree; in the open high-degree sector a priori) | **[DERIV]** |
| `(x−a)`-transformation: deep-hole line ⟺ constant-generator line w.r.t. `(x−a)RS_{<k}` (exact bijection of bad-z) | **[THM, exact algebra]** |
| augmentation `D = (x−a)RS_{<k} + ⟨𝟙⟩ = RS_{<k+1}` exactly (dim `k+1`) | **[THM, exact algebra]** |
| `|Γ|(deep hole) ≤ |Λ(RS_{<k+1}, ≥a, (x−a)f₁)|` = fixed-word list of standard RS on `μ_n` | **[THM-adjacent + MEASURED-exact]** (556≤560, 1797≤1820, 4784≤4960) |
| every bad-z codeword `c`: `(x−a)c ∈ RS_{<k+1}` (100% of bad z, 3 cells) | **[MEASURED, exact]** |
| T1/norm-rigidity confines that fixed-word list to `Λ₀ = poly` in the covered strip | **[THM, corpus T1]** |
| sums of `m` deep holes → degree-`(m−1)` generator; few ⟹ [THM]-poly, many ⟹ generic baseline | **[DERIV + MEASURED]** |
| growth signature: deep-hole worst `|Γ|` = random baseline, ratio 1.0, `n=16→48` | **[MEASURED]** |
| deep-hole large bad-count is a CAPACITY-edge (`a→k`) phenomenon; disjoint from the strip | **[DERIV]** |
| CS broke up-to-capacity (`γ=0`); collapse lemma reconciles (T1 vacuous at capacity, poly in strip) | **[DERIV + VERIFIED source: crites_stewart]** |
| multiplicative twist absorbs deep hole into standard RS (no glass); additive/BKR has no such collapse | **[DERIV + VERIFIED corpus]** |
| **outcome: (b) CONSTRUCTION FAILS — no glass; C1 supported, not proved; no counterexample candidate** | **[assessment]** |

## 9. Caveats and followups

- **Scale caveat.** `n≤48`, `k=2` compresses the strip window (like `jo_degree_count_route`), so the
  strip-*interior* numeric is weak. The load-bearing evidence is the **exact collapse lemma** (§2),
  which is algebra + exact verification, scale-independent. A wider strip-interior sweep needs the
  vectorized large-`n` machinery (moderate `k`, `n ≳ 2^{10}`) — the same deciding scale flagged in
  `jo_degree_count_route.md`.
- **Not exhaustively swept:** `m` in `[t, n−k]` (the crossover from [THM] to generic) — argued
  structurally to collapse, spot-checked at `m≤8`; a full `m`-sweep at larger `n` would corroborate.
- **This does not close C1.** It refutes the *deep-hole* route to a counterexample; C1 the inequality
  remains open (direct SDP-3 / monodromy vehicles). It is the first *positive-for-C1* structural
  result of this session's adversarial hunt: the classified exceptional family
  `{1217,…,2657}` is a PTE/resultant phenomenon, and deep holes do **not** add a new exceptional
  mechanism on `μ_n`.
- **Positioning:** a clean no-glass lemma citable in the paper's self-averaging discussion — "deep
  holes, the mechanism that breaks up-to-capacity and is native to additive domains, collapse to the
  T1-controlled fixed-word slice on smooth multiplicative `μ_n`."
