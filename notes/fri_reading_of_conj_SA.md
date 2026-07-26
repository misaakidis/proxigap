# The FRI/STARK reading: folding is an RG flow, and why proximity gaps do **not** transfer

*2026-07-26. What the Conj:SA work says to the protocol side, and — the more useful direction —
what the proximity-gap literature says back. One derivation that reproduces the corpus's own
deployment arithmetic from a single line (§1–2), one practical reclassification (§3), and a
**contrast the corpus has both halves of but has never drawn** (§4). Companions:
`what_math_must_be_invented.md`, `rotation_coincidence_picture.md`, `fold_as_shortening.md`,
`judge_fold_as_shortening.md`, `fri_deployment_benchmark.md`, `ethstark_absolute_bits.md`,
`multiround_union_soundness_audit.md`, `mca_syndrome_space.md`, `jo_1432_fulltext_audit.md`.*

---

> ### `[CORRECTION, 2026-07-26 later — propagated from `entropy_clt_reading.md` §3]`
> This note says "capacity" throughout as the top of the ladder. **The original capacity conjectures
> are refuted** (`proximity_prize_report.md:16`; `proximity_prize_note.md:9` — first-moment
> counterexamples of Diamond–Gruen 2025/2010, Crites–Stewart 2025/2046, BCHKS 2025/2055, with
> failure already `O(1/log n)` *below* capacity for some prime-field families). The correct endpoint
> is **`δ_LDC = H_q^{-1}(1−ρ)`**, which is `h₂(ρ)/log₂q` below capacity — `≤ 0.016` at `q = 2^61`,
> so every number in §2 is unaffected to three digits, but the **wording must change**: read
> "capacity" as "`δ_LDC`" throughout, and `t = 2` as the `δ_LDC` rung.

## 1. Folding squares the agreement `[DERIV]`

Work in **relative agreement** `e = 1 − δ`. The FRI fold sends `f` on `μ_N` to `f'` on `μ_{N/2}`
with `f'(y)` depending on `f` at **both** square roots `±x` of `y`, so `f'` can agree at `y` only if
`f` agreed at both preimages:

```text
                    e  ⟼  e²          (generic error pattern) .
```

Everything below is that one line.

**(a) Johnson is the square root of capacity.** For rate `ρ`, capacity is `δ = 1−ρ ⟺ e = ρ`, and
Johnson is `δ = 1−√ρ ⟺ e = √ρ`. So `e_J² = ρ = e_cap`:

> **One folding step maps the Johnson radius exactly onto the capacity radius, at every rate and
> every scale.** This is the corpus's `[DERIV, exact + MEASURED]` overshoot identity
> `2δ_J − δ_J² = 1 − ρ` (`fold_as_shortening.md:277`, "the AIRTIGHT arm") in its natural
> coordinate — there it reads as an algebraic accident, here it is `(√ρ)² = ρ`.

**(b) Fold-time, and why the frontier is exactly one step wide.** Define **fold-time** `t` by
`e = ρ^{t/2}`. Then Johnson is `t = 1`, capacity is `t = 2`, and the fold `e ↦ e²` is exactly
**`t ↦ 2t`**. So the single step `t : 1 → 2` traverses the *entire* above-Johnson-to-capacity
frontier, and every radius inside it is a **fractional** `t`.

> This is a *structural* reason for the shortening/fold foreclosures, replacing four separate
> arguments: those reductions are **step-quantised** and the target is **sub-step**.

A degree-`d` decimation is `e ↦ e^d`, i.e. `t ↦ d·t`, so at Johnson it lands at `δ = 1 − ρ^{d/2}`.
The corpus's table `0.750, 0.875, 0.9375, 0.9961` for `d = 2,3,4,8` at `ρ=1/4`
(`judge_fold_as_shortening.md:179–183`) is reproduced exactly, and "higher radix overshoots **more**"
becomes visually obvious: `t ↦ dt`.

**(c) `δ = 0` is a repelling fixed point** (`d/dδ(2δ−δ²)|₀ = 2`). Errors amplify under folding; that
**is** the FRI soundness mechanism, as a dynamical system. `[FENCE]` amplification is the *generic*
law; an adversary who pairs errors antipodally within fibres gets `δ' = δ` and no amplification —
which is precisely the near-codeword carve-out, already discharged
(`judge_fold_as_shortening.md:71–74`). **Ruling out the intermediate case is the entire content of
proximity-gap theorems.**

---

## 2. The coordinate reproduces the corpus's deployment arithmetic exactly `[DERIV, VERIFIED against `ethstark_absolute_bits.md`]`

Soundness per query scales as `log₂(1/e) = (t/2)·log₂(1/ρ)`. At ethSTARK's parameters
(`n = 2²²`, `ρ = 1/4`, `m = 3`, `p ≈ 2⁶¹`) the factor `log₂(1/ρ) = 2`, so **bits/query `= t`**:

| radius | agreement `e` | `δ` | fold-time `t` | bits/query | corpus's figure |
|---|---|---|---|---|---|
| corpus's Johnson `α_J = √ρ(1+1/2m)` | 0.5833 | 0.4167 | 0.7776 | 0.7776 | **0.7776** ✓ |
| pure Johnson `1−√ρ` | 0.5000 | 0.5000 | 1.0000 | 1.0000 | — |
| **proved `α* = ρ+γ*`** | 0.4385 | 0.5615 | 1.1894 | 1.1894 | **1.1893** ✓ |
| capacity | 0.2500 | 0.7500 | 2.0000 | 2.0000 | — |

Independently computed here and matching `ethstark_absolute_bits.md:39–41` to four digits.

> **Capacity is exactly `2×` Johnson in bits per query — because folding squares agreement and
> Johnson is the square root of capacity.** The ledger's "½ bits/query at Johnson, full bits at
> capacity" is not an empirical ratio; it is `t = 1` versus `t = 2`.

**The honest size of the arithmetic surplus.** The proved point sits at `t = 1.189`:
**33.7 % of one renormalisation step past the corpus's `α_J`** (18.9 % past the pure Johnson radius).
The query-term improvement is the ratio `1.1894/0.7776 = 1.53×`; the headline `104 → 74` at 100 bits
(29 %) is smaller because ethSTARK's commit-phase terms do not scale with queries
(`ethstark_absolute_bits.md:29–42`, and the `+36.7 → +21.1` commit-ceiling cap).

`[FENCE — do not overstate]` `Λ_max = Λ₀` at `δ*` is **[THM]**; what is **conditional on C1** is the
list → proximity-gap transfer **for the FRI fold line**, i.e. exactly the deployment-relevant case.
`ethstark_absolute_bits.md:46–52`: "today's honest proved radius for the fold line remains Johnson
`δ_J`"; the table is a research target in ethSTARK's units, not a deploy-today guarantee.
Separately, `104 → 74` is a **query count**, not a recovery fraction — the recovery fraction is
15–27 % (`fri_deployment_benchmark.md:40`).

**A consistency check that falls out.** `multiround_union_soundness_audit.md:42–45` finds the
folding-vulnerable condition holds at **every far round**, so "the open sector is reached generically
at the **first** fold". In fold-time that is immediate: one step is `t ↦ 2t`, and `2t > 2` for any
`t > 1` — **anything past Johnson is past capacity after a single fold.** The audit's empirical
finding and the identity are the same statement.

---

## 3. What the Conj:SA work says to the protocol side

### 3a. The conditionality is on `poly(n)`, not on the constant

Every consumer tolerates `poly(n)` (`what_math_must_be_invented.md` §0): T4's sole open sub-claim is
*literally* `|Γ| ≤ poly(n)`; the Lean bridge pays `< 5` bits of an 81–84 bit margin for a log; the
query gain is driven by the radius. So the correct phrasing for a STARK reader is *"the fold-line
transfer is open, and what it needs is a polynomial bound that measurement puts at `O(1)`"* — not
*"conditional on a hard open conjecture about a constant"*. The distinction is real and the paper
should make it.

### 3b. List size is a coincidence count `[THM, `rotation_coincidence_picture.md` §2]`

| coding | arithmetic |
|---|---|
| evaluation domain `μ_n` | multiplicative grid |
| syndrome constraints (`w = 2`) | centroid + Eisenstein norm |
| a fibre of the syndrome map | a **rotation orbit about the `(1,1,1)` axis** |
| list size `Λ` | `#(orbit ∩ grid)` |
| "structured code = random code" (Katz) | the grid is in general position w.r.t. its own rotations |

**List-decoding above Johnson on a smooth domain is a coincidence-site problem.** Worth stating in
the paper: it gives the reader a picture instead of a moment.

### 3c. Field gating — corrected `[VERIFIED, `fri_deployment_benchmark.md:73–90,194–200`]`

Strip nonempty ⟺ `γ* < γ_J = √ρ−ρ`, `γ* = (1+log₂n)/(2log₂p)`.

| system | field | verdict |
|---|---|---|
| RISC Zero, SP1 Turbo, SP1 Hypercube, Plonky3 | BabyBear / KoalaBear (`f=1`) | **EMPTY** at every deployed `n ≥ 2^12` |
| ethSTARK-p (61-bit), Goldilocks (64-bit) | — | **nonempty at every deployed `n ≥ 2^16`, every rate** |
| **Stwo (M31 circle)** | M31, `f = 2` | **nonempty**, `(0.169, 0.207)` at `n = 2^20, ρ = 1/2` |

> `[CORRECTION to my own first draft]` I wrote "M31/BabyBear-based systems cannot collect it". **The
> circle construction is explicitly carved out**: M31-circle has `f = 2` (twisted/conjugate norm),
> so `v_p(N)` doubles and the budget reads `γ*_circle = (1+log₂n)/(2log₂p²)` — **62 effective bits**,
> and the strip is nonempty. `fri_deployment_benchmark.md:80–90` calls the naive 31-bit reading "a
> strawman". What is empty is the **multiplicative** 31-bit hosts (`f=1`, `n | p−1`).
> I also wrote "revived at short DAS codewords" — **no support in the corpus**; the short-domain
> revival is stated in `n` (`n = 2^10`), not in a DAS context. Retracted.

The residue degree `f = ord_n(p)` is the knob (T3), and this is the one place it reaches a
deployment decision: **`f = 2` buys a factor 2 in effective field bits.**

### 3d. The prime is a security parameter, not just a size `[MEASURED — and actionable]`

Exceptional family at `n=32` classified (`{1217,1249,2113,2273,2657}`), resultant discriminator 5/5
predictive, `p = 7937` at `n = 64` exceptional by *both* raw and clustering measures (clustering
`30.8`). Two primes of the same size are not interchangeable.

> **Proposed deliverable:** `linter/stark_lint.py` already emits verdicts backed by Lean theorems. A
> field-selection check — flag a candidate prime whose **clustering ratio** (not raw `Exc`) is
> anomalous, computed at deployment parameters — is the only place in this corpus where the
> arithmetic reaches a user-facing artefact.
> **`[FENCE, binding]`** the exceptional lists were found at `n ≤ 64`, `p ≍ n²`; deployed primes are
> `2^31`–`2^128` at `n ≤ 2^24`. Ship the **check**, never the transplanted list.

---

## 4. What the proximity-gap side says back — the contrast, drawn for the first time

### 4a. `[NEW — the corpus has both halves and cites neither from the other]`

Both measurements exist. **No note in the corpus cites both.**

| | the FRI/MCA bad set | the Conj:SA bad set |
|---|---|---|
| object | `{r : s + r·s' ∈ S_δ}` — a **line meeting a sparse set** (`mca_syndrome_space.md:20–33`) | `{(u,v) : \|S(u,v)\| ≥ λ√n}` |
| density | **sparse**: `\|S_δ\| ≈ 2^{nH(δ) − γn log₂p}`; measured `0` bad challenges in-phase, `3–5` out-of-phase (`ca_transfer_covered_cells.md:131`); bad-γ fraction `O(n)/\|𝔽\|` | **positive density ~37 %** of `(u,v)`; largest single value `< 1 %`; scale-invariant in `√n` units (`BRAINSTORM…:52–70`) |
| shape | a **dichotomy** — the intermediate regime is essentially empty | a **smooth bulk** — half the moment sits below `2√n` |
| what wins | isolate the bad set and bound it | **provably not available**: "no sparse-spike route" `[MEASURED-backed exclusion]` |

> **Proximity gap = a first-order transition** (the order parameter jumps; intermediate states do
> not exist). **Conj:SA = a law of large numbers** (Gaussian bulk; the tail must be thin).
>
> **These are different physics, and the corpus's "no glass phase" naming invites exactly the wrong
> import.** The technique that wins the first — isolate a sparse/algebraic bad set — is the one the
> corpus has already *excluded by measurement* for the second.

### 4b. `[NEGATIVE, measured]` Correlated agreement has no analogue here

The strongest proximity-gap tool says near-solutions are **aligned** (common agreement set); the
corpus's Lean carries `caErrorLE_rvw`, `ε_ca ≤ 1/|F|` (`Proxigap/ProximityGap.lean:161`). The
analogous question was measured on our object and came back the other way: at `n=32, m=6`, fibre
partners are positioned exactly as two random `m`-subsets — mean distance `4.90` vs `4.88`,
at-minimum `5.7 %` vs `5.73 %`, `0/800` pairs related by dilation or automorphism. **Collisions are
pairwise structureless.** The alignment that makes FRI's proof work is measurably absent.

### 4c. `[BORROW, and the corpus's own engine is *not* what I assumed]`

`[CORRECTION]` I assumed the proximity-gap engine here was "bad parameters = zero set of a
bounded-degree polynomial". **The corpus's own bridge is combinatorial double-counting**, not
degree: `bridging_lemma.md:44–59` bounds sporadic service by **pigeonhole on a column sum**. The
degree framing appears only as the imported Jo borrow — **which was retracted twice over**
(`jo_1432_fulltext_audit.md:55–66`): shortening `t = Θ(h)` coordinates costs `r^{Θ(h)}`, exponential
at constant width; and shortening `μ_n` **destroys the subgroup**, so Jo's engine and norm-rigidity
are *incompatible, not composable*.

What survives as a genuine borrow is narrower and still useful: Jo's §5.4 states our exact target as
*his* main open problem — "a positive constant relative improvement beyond Johnson on a prescribed
smooth subgroup … progress requires new structural information about agreement sets on smooth
domains". And **degree/order counting — Stepanov's method — is the tool family that produces
constants** (`what_math_must_be_invented.md` §1). The thing to borrow is a *bookkeeping habit*: how
Jo's `O(K⁶)` count is organised **over a family** of lines. That is exactly the shape
`what_math_must_be_invented.md` §2c needs — an averaged Stepanov over the `≈ n⁴`-member conic
family, power saving `δ ≥ 2/9`.

---

## 5. The synthesis, and why the last logarithm is hard

FRI's soundness accounting is a **union bound** over queries and rounds
(`multiround_union_soundness_audit.md`: round composition is a union over `r ≈ log₂(n/k)` rounds,
and no published tool batches *across* rounds). The proximity-gap programme's achievement was to
replace the *per-word* union bound with a structural dichotomy.

Our missing logarithm is **also** a union bound — over the `(u,v)`-plane
(`what_math_must_be_invented.md` §2: `max|S|² ≈ 2n ln p` is a Gaussian maximum over `p²` samples,
and even D2's `λ^{-6}` level-set bound leaves `log`-many equally-contributing dyadic bands).

> **FRI beat its union bound by finding a gap. We cannot, because §4a measures that there is no gap.
> Therefore the only remaining way to beat it is concentration — a sub-Gaussian tail
> `#{|S| ≥ λ√n} ≪ p²e^{−cλ²}`.**

Same target `what_math_must_be_invented.md` §2 reached from the analytic side, arrived at here from
the protocol side by an independent route.

---

## 6. Status

| item | tag |
|---|---|
| fold acts on agreement by `e ↦ e²`; Johnson `= √capacity`; degree `d` is `e ↦ e^d` | **[DERIV]** |
| fold-time `t` (`e = ρ^{t/2}`): Johnson `t=1`, capacity `t=2`, fold is `t ↦ 2t`, degree-`d` is `t ↦ dt` | **[DERIV]** — reproduces `1−ρ^{d/2}` table exactly |
| the frontier is the **interior of one RG step**; step-quantised reductions cannot land inside | **[DERIV]** — one structural reason replacing four foreclosure arguments |
| bits/query `= (t/2)log₂(1/ρ)`; reproduces `0.7776 / 1.1893 / 2.0` to four digits | **[DERIV, VERIFIED vs `ethstark_absolute_bits.md`]** |
| surplus `= 33.7 %` of one RG step past `α_J` (18.9 % past pure Johnson); query term `1.53×` | **[DERIV]** |
| "anything past Johnson is past capacity after one fold" `⟺` the audit's "open sector reached at the first fold" | **[DERIV]** — two statements, one fact |
| deployment conditionality is on `poly(n)` | **[DERIV]** |
| list size = coincidence count | **[THM]** |
| **field gating: Stwo/M31-circle is nonempty (`f=2`); BabyBear/KoalaBear multiplicative is empty** | **[CORRECTION to my draft; VERIFIED src]** |
| "revived at short DAS codewords" | **[RETRACTED — no corpus support]** |
| prime-selection linter check | **[PROPOSED]** with a binding no-extrapolation fence |
| **FRI bad set is sparse / Conj:SA bad set has positive density — the contrast, drawn** | **[NEW]** — both halves banked, never before cited together |
| correlated agreement has **no** analogue (pairwise structureless) | **[MEASURED]** |
| the corpus's own bridge is **pigeonhole, not degree counting** | **[CORRECTION to my draft; VERIFIED src]** |
