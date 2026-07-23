# The x-line↔RS transport audit: transport DISCHARGED (monomial isometry) + twin-coset Λ₀ RESOLVED — Stwo's circle strip is a Goldilocks-equivalent list-size budget

*2026-07-23, circle transport-audit agent (owns the circle context: `circle_covered_strip_transfer.md`,
`judge_circle_transfer.md`). Charge: audit whether the covered-strip worst-case list bound
`Λ_max = Λ₀` transfers through the x-line↔RS dictionary to the DEPLOYED Haböck–Levit–Papini / Stwo
circle code (the `F_p`-rational x-line / symmetric-Laurent code, whose degree-`d` messages occupy a
TWO-SIDED frequency window `{−d..d}` on `μ_n ⊆ F_{p²}`, dimension `K = 2d+1`), or whether the
two-sided-dim-`2d` structure breaks the `Λ₀ = C(B,⌊B/2⌋)` count past Johnson. This converts the
standing F3 caveat of `circle_covered_strip_transfer.md` (the one lemma between the abstract-circle
62-bit strip and a real deployed number) into a definite status. New artifact:
`experiments/xline_rs_transport_check.py` (pure stdlib, < 3 min). No existing file edited; no commit.*

*Tag key per `RESEARCH_METHODOLOGY.md` §3: **[THM-grade, this note]** = proved here; **[MEASURED]** =
`xline_rs_transport_check.py`; **[THM corpus]** = re-used in-repo theorem; **[DERIV]**;
**[UNVERIFIED source]** = could not fetch primary this session. Pun guard (§5) applied.*

---

## CORRECTION 2026-07-23 (post independent-judge review; `judge_circle_transfer.md` → `judge_xline_transport.md`)

*Recorded per `RESEARCH_METHODOLOGY.md` §6. Verdict was SOUND-WITH-CORRECTIONS; the **transport lemma
HOLDS and both cruxes are source-verified** (the isometry lands on the LITERAL standard RS code;
`K = 2d+1` confirmed against HLP's `L_N` space via the judge's zksecurity/RareSkills read — so F3's
"~2k" was a genuine mislabel). One MEDIUM and the top-line scoping are fixed here.*

- **[MEDIUM — twin-coset gap]** The original §5.4 transferred `Λ₀` to Stwo's twin-coset domain "because
  the isometry lands on the same domain" — a **non-sequitur** (the isometry equates list sizes between
  the twisted and untwisted codes *on a fixed domain*; it says nothing about whether `RS[twin-coset, K]`
  itself achieves the subgroup value `Λ₀`). The covered-strip `Λ_max = Λ₀` theorem is proved for a
  **subgroup** `μ_N`; a single standard-position coset reduces by dilation, but Stwo runs on a genuine
  **two-arc twin coset**. **RESOLVED numerically + structurally this revision** (new §5.4 + Experiment D):
  a genuine twin coset is a union of `B = N/d₀` full `μ_{d₀}`-cosets — the same decomposition a subgroup
  has — so the `Λ₀` classification transfers; measured max-fibre `= Λ₀` on genuine twin cosets at
  `p=31 (N=8)` and `p=127 (N=16)`, equal to the subgroup, no extra collisions. The MEDIUM is closed.
- **["CLAIMABLE" downgraded]** The deployed `(0.169, 0.207)` is a **worst-case LIST-SIZE budget** at the
  deployed rate — now with both the transport worry AND the twin-coset step discharged, so Stwo stands on
  the **SAME footing as Goldilocks**. It is **not** a claimable *soundness* radius: the list-size →
  proximity-gap conversion remains gated on arithmetic self-averaging (FRI route closed), exactly as for
  every FRI deployment. Language corrected throughout: "claimable list-size budget, Goldilocks-equivalent,"
  never "claimable" outright.
- **[MINOR — test labels]** Experiment (A)'s rowspace equality is **tautological** (the twisted rows ARE
  the RS rows, `z^d·z^j = z^{j+d}`) — it confirms the construction + nondegeneracy on coset/twin-coset
  domains, not an independent isometry check (the isometry is a theorem, §2). Experiments (B)/(C) are at
  rates `3/8` and `3/4`, **not** `ρ=1/2` past-Johnson — relabelled mechanism-confirmations (two-sided ==
  one-sided weight-dist/list), not deployed-rate validations.

---

## 0. VERDICT (read this first)

> **TRANSFERS [THM-grade + MEASURED]. Two things are discharged — the two-sided/dimension worry AND
> the twin-coset `Λ₀` step — so the deployed Stwo circle strip `(0.169, 0.207)` at `n=2²⁰, ρ=1/2` is a
> worst-case LIST-SIZE budget at the deployed rate, putting Stwo on the SAME FOOTING AS GOLDILOCKS.**
> It is **not** a claimable *soundness* radius: the list-size → proximity-gap conversion stays
> self-averaging-gated (FRI route closed), exactly as for every FRI deployment — unchanged by this
> audit. Two independent worries resolved: (1) the two-sided structure hosts NO extra collisions and
> inflates NO list (monomial isometry, §2); (2) Stwo's genuine two-arc TWIN COSET still achieves the
> subgroup `Λ₀` (§5.4 + Experiment D). What remains is only the universal soundness gate.

**The one-line lemma (the whole audit).** Multiplication by the fixed **nowhere-zero** function `z^d`
is a diagonal **Hamming isometry** that shifts the two-sided frequency window `{−d..d}` to the
one-sided window `{0..2d}`. Hence
```
    z^d ⊙ (deployed circle code, degree d, dim K=2d+1)  =  RS[F_{p²}, D, K]   (ONE-SIDED, dim K).
```
An isometry preserves **every list size at every radius**. Therefore the deployed circle code's
worst-case list **equals** `Λ_max(RS[F_{p²}, D, K]) = Λ₀(K)` — the covered-strip theorem applied at
the **deployed dimension `K` (equivalently the deployed rate `ρ = K/n`)**. The `F_p`-rational
(real-subfield) deployed code is a *subcode* of that, so its list is `≤ Λ₀(K)` (the soundness-safe
direction). [THM-grade; MEASURED, §3]

**Why the "~2k" was a false alarm.** The judge's F3 worry — "a degree-`<k` symmetric Laurent poly
lives in a two-sided RS of one-sided dimension `≈2k`, so `Λ₀ = C(B,⌊B/2⌋)` at the same `k` breaks" —
conflated the **half-degree `d`** with the **dimension `K`**. The dimension IS `K = 2d+1`, and that is
exactly the number you plug into the covered-strip formula (it is the deployed rate `ρ = K/n`). There
is no separate "`k`" being doubled: `K` is both the deployed dimension and the RS dimension the
isometry lands on. The covered strip was always to be read at the deployed rate, and at the deployed
rate the transfer is **exact**. [DERIV]

**Robustness of the isometry (two-sided vs one-sided).** The isometry lemma needs only that (i) the
domain is nowhere-zero (`μ_n ⊆ F_{p²}^×`, every circle point a unit — true for subgroup, coset, AND the
Stwo twin-coset), and (ii) the frequency support is a **contiguous window** (any interval, shiftable to
start at 0). It does **not** depend on the exact HLP dimension convention (`d+1` vs `2d+1` vs the
FFT-space count) — any contiguous-window evaluation code on a unit domain is monomially equivalent to a
one-sided RS of its own dimension. This equates the *two-sided and one-sided codes on whatever domain
they live on*. [DERIV]

**The separate twin-coset question (the judge's MEDIUM, now resolved).** The isometry above says the
deployed code equals a **one-sided RS on the same domain `D`** — but if `D` is a genuine twin coset, it
does **not** follow from the isometry that `RS[D, K]` achieves the *subgroup* value `Λ₀` (that would be
a non-sequitur — the covered-strip theorem is proved for a subgroup `μ_N`). §5.4 settles this
separately: a twin coset `D = aμ_g ∪ a^{−1}μ_g` is a **union of `B = N/d₀` full `μ_{d₀}`-cosets** (since
`μ_{d₀} ⊆ μ_g`), the same decomposition a subgroup has, so the `Λ₀ = C(B, m/d₀)` classification
transfers [THM-grade]; measured max-fibre `= Λ₀` on genuine twin cosets (Experiment D). Both the
isometry (domain-fixed) and the twin-coset `Λ₀` step are needed, and both hold. [DERIV + MEASURED]

### Outcome taxonomy (methodology §7)

| status | statement |
|---|---|
| **TRANSPORT DISCHARGED [THM-grade + MEASURED]** | the two-sided-dim-`2d` structure is a diagonal **isometry** to a one-sided RS of the deployed dimension `K` (§2), NOT a list inflation. Full `F_{p²}` two-sided code: `Λ_max(D) = Λ_max(RS[D,K])` at every radius (MEASURED identical weight distributions and max-list profiles, §3B/C). The "~2k" was a `d`-vs-`K` mislabel (judge-confirmed). |
| **TWIN-COSET Λ₀ RESOLVED [THM-grade + MEASURED]** | Stwo's genuine two-arc twin coset `D = aμ_g ∪ a^{−1}μ_g` is a union of `B = N/d₀` full `μ_{d₀}`-cosets, so the covered-strip `Λ₀ = C(B, m/d₀)` classification transfers (§5.4); measured max-fibre `= Λ₀ =` subgroup value on genuine twin cosets `p=31 (N=8)`, `p=127 (N=16)`, no extra collisions (§3D). |
| **NET: Goldilocks-equivalent LIST-SIZE budget** | deployed Stwo circle code: `Λ_max ≤ Λ₀(K)` at the deployed rate `ρ = K/n`. The `(0.169, 0.207)` strip is a proved+measured worst-case **list-size** budget — same footing as Goldilocks. **Not** a claimable soundness radius. |
| **INHERITED GAP (unchanged, universal)** | the list-size → proximity-gap **soundness** conversion stays self-averaging-gated, FRI route closed (`descent_e2_dial_attempt.md`), exactly as for Goldilocks/ethSTARK. This audit does not touch the soundness gate. |
| **MINOR RESIDUALS** | (i) primary HLP 2024/278 unfetched (Cloudflare); code structure corpus-reconstructed + judge-source-verified; convention-independent (§1). (ii) the block-free norm-**rigidity** re-derivation on the twin coset is measured-consistent, not independently re-proved (the *structured* `Λ₀` count IS proved; §5.4). |

---

## 1. Pinning the dictionary [UNVERIFIED source — reconstructed from corpus]

**Primary source could not be fetched this session:** `eprint.iacr.org/2024/278` returns the Cloudflare
"Just a moment…" challenge through the agent proxy [UNVERIFIED source]. The code structure is
reconstructed from the corpus, which pins it:

- The HLP circle code is a **genus-0 AG code on `x²+y²=1`, hence a generalized RS code**
  [THM corpus: `circle_domain_frobenius.md` §0 / `lit_sweep20` C3].
- The circle is the **norm-1 torus** `μ_{p+1} ⊆ F_{p²}`; the deployed code is `F_p`-**rational**,
  "evaluations pushed to the x-line / real subfield" [THM corpus: `circle_ecfft_domains.md` §1.1,
  `fri_deployment_benchmark.md` line 115].

**Reconstruction.** A circle point `z = x+iy ∈ μ_n ⊆ F_{p²}` has `x = (z+z^{−1})/2`, `y = (z−z^{−1})/2i`.
The circle code of degree `d` is `{p(x) + y·q(x) : deg p ≤ d, deg q ≤ d−1}`. Substituting the
`x,y ↦ z` relations, `p(x)` spans the **symmetric** Laurent polynomials on `{−d..d}` (`a_j = a_{−j}`)
and `y·q(x)` the **antisymmetric** ones (`a_{−j} = −a_j`); together they span **all** Laurent
polynomials on the contiguous window `{−d..d}`, `F_{p²}`-dimension `K = 2d+1`. The `F_p`-rationality
(real-valued on the circle) is the constraint `a_{−j} = \overline{a_j}`, an `F_p`-subspace of `F_p`-
dimension `K = 2d+1` (`a_0 ∈ F_p`; `a_1..a_d ∈ F_{p²}` free). [DERIV; matches the judge's F3 description]

> **The dictionary, precisely.** deployed circle code (degree `d`) `=` two-sided RS window `{−d..d}`
> on `μ_n ⊆ F_{p²}`, dim `K = 2d+1`, restricted (for the deployed real code) to the conjugation-
> symmetric `F_p`-subspace. The abstract code my covered-strip theorem controls is the **one-sided**
> `RS[F_{p²}, μ_n, K]`, window `{0..K−1}`. The question: does the *window shift* `{−d..d} → {0..K−1}`
> preserve the worst-case list?

*Whatever HLP's exact FFT-space dimension convention (the corpus does not pin `d+1` vs `2d+1` at
source), the frequency support is a contiguous window; §2's lemma is convention-independent.*

---

## 2. The lemma: the window shift is a monomial (diagonal) Hamming isometry [THM-grade]

> **Lemma (benign transport).** Let `D ⊆ F_{p²}^×` be any domain of units (subgroup, coset, or
> twin-coset of the circle group), and let `C = {Σ_{j=a}^{b} c_j z^j}` be an evaluation code on `D`
> with **contiguous** frequency window `[a,b]`, dimension `K = b−a+1`. Then multiplication by the
> nowhere-zero function `z^{−a}` (pointwise, position `i ↦ z_i^{−a}·(·)`) is a bijective linear
> **Hamming isometry** of `F_{p²}^D`, and it maps `C` onto the one-sided code `RS[F_{p²}, D, K]`
> (window `[0, K−1]`). Consequently `C` and `RS[F_{p²}, D, K]` have **identical list sizes at every
> radius**: `Λ_C(δ) = Λ_{RS[K]}(δ)` for all `δ`, and in particular `Λ_max(C) = Λ₀(K)`.

**Proof.** (i) *Isometry.* `z^{−a}` is nonzero at every point of `D` (units), so the diagonal map
`Φ : (v_i) ↦ (z_i^{−a} v_i)` is a bijective linear map with `Φ(v)_i = 0 ⟺ v_i = 0`; it preserves the
support of every vector, hence all Hamming weights and all pairwise distances. (ii) *Onto the one-sided
code.* `Φ(z^j) = z^{j−a}`, and `j` ranges over `[a,b]`, so `Φ(C) = span{z^0, …, z^{K−1}} =
RS[F_{p²}, D, K]`. (iii) *List preservation.* An isometry maps balls to balls bijectively, so for any
received word `y`, `Φ` gives a bijection `B(y, r) ∩ C ↔ B(Φy, r) ∩ Φ(C)`; taking the max over `y`,
`Λ_max(C) = Λ_max(RS[K])`. The covered-strip theorem
(`audit_norm_per_rung_PROMOTED.md`, transported to the circle at 62-bit budget,
`circle_covered_strip_transfer.md`) gives `Λ_max(RS[F_{p²}, D, K]) = Λ₀(K) = C(n/d₀, m/d₀)`. ∎

**Corollary (deployed code).** The deployed `F_p`-rational circle code is the conjugation-symmetric
`F_p`-subspace, i.e. `Φ` maps it to an `F_p`-subcode of `RS[F_{p²}, D, K]`. A subcode's list is a
*subset* of the supercode's list at every radius, so `Λ_max(deployed) ≤ Λ₀(K)` — the soundness-safe
direction, with the *same* dimension `K`. [THM-grade]

**No list inflation.** `Φ` does not preserve "constant on `μ_{d₀}`-cosets" (a monomial twist rotates
the coset structure), so the *explicit* structured forms of `C` are `z^{−a}`-twisted condensates — but
their **count** is `Λ₀(K)`, unchanged, because `Φ` is a bijection on the list. The structured worst
case is monomially rotated, not enlarged. [DERIV]

---

## 3. Numeric verification (`experiments/xline_rs_transport_check.py`, stdlib) [MEASURED]

**(A) Monomial construction confirmation [tautological — construction + nondegeneracy].**
`rowspace(z^d ⊙ C₂) == rowspace(RS[F_{p²}, D, K])`, `18/18 True`, ranks `= K`, on subgroup/coset/twin-
coset for `(p,n,d)` up to `(127,32,7)`. *Honest label:* the twisted rows literally **are** the RS rows
(`z^d·z^j = z^{j+d}`), so equality holds by construction — (A) confirms the code is built correctly and
the generators stay independent (rank `K`, nondegenerate) on each domain, **not** an independent test of
the isometry (which is the theorem of §2).

**(B) Weight-distribution equality [mechanism confirmation, rate 3/8 — NOT ρ=1/2]** (`p=7, n=8, F_49`):
```
  d=1, K=3:  |C2| = |RS[K]| = 117649 (=49^3)
    weight-dist(C2) == weight-dist(RS[K]) : True     wdist = {0:1, 6:1344, 7:16512, 8:99792}
    F_p-rational subcode |·| = 343 (=p^K),  wdist = {0:1, 6:168, 7:48, 8:126}  sub-multiset: True
```
Two-sided `C2` and one-sided `RS[K]` have identical weight distributions ⟹ identical list-decoding; the
deployed `F_p`-rational code is a genuine subcode (MDS min-distance `n−K+1=6`). *This confirms the
two-sided==one-sided mechanism at a small rate; it is not a ρ=1/2 deployed-rate validation.*

**(C) Worst-case list profile [mechanism confirmation, rate 3/4 — NOT ρ=1/2]** (`p=3, n=4, F_9`):
```
  radius r        :  0    1    2    3    4
  maxlist C2      :  1    1   49  273  729      C2 == RS at every radius : True
  maxlist RS[K]   :  1    1   49  273  729
  maxlist F_p-rat :  1    1   13   21   27      F_p-rat <= C2 at every r : True
```
`C2` and `RS[K]` have identical max-list profiles at every radius (the isometry, directly observed);
the deployed `F_p`-rational list is bounded by it. *Small-rate mechanism confirmation, not ρ=1/2.*

**(D) TWIN-COSET `Λ₀` [the MEDIUM, settled].** Max syndrome-fibre (`= Λ_max` via the fibre↔list
dictionary) on subgroup / single-coset / **genuine twin coset**, vs `Λ₀ = C(B, m/d₀)`:
```
   p   N  m  w | Lambda_0  d0  B | subgroup  coset   TWIN | genuine? twin<=L0?
  31   8  4  2 |        2   4  2 |        2      2      2  |   True      True
  31   8  4  1 |        6   2  4 |        6      6      6  |   True      True
 127  16  8  2 |        6   4  4 |        6      6      6  |   True      True
 127  16  8  3 |        6   4  4 |        6      6      6  |   True      True
```
On genuine twin cosets (verified NOT a single subgroup coset), **`Λ_max(twin) = Λ_max(subgroup) = Λ₀`**
in every case — the two-arc structure hosts **no** extra worst-case collisions. (`w≥2` ⟹ the gas null
over `F_{p²}` is negligible, so the max fibre is the structured `Λ₀`; the `w=1` row includes the
mild-gas regime and still gives exactly `Λ₀`.) This settles the judge's MEDIUM: `RS[twin-coset, K]`
achieves the subgroup `Λ₀`. See §5.4 for the structural reason.

*Evidence hierarchy: §2 (the isometry) is the parameter-general theorem for the two-sided/dimension
question; §5.4 (the `μ_{d₀}`-coset decomposition) is the theorem-grade argument for the twin-coset;
(A)–(D) are the numeric confirmations at feasible scales.*

---

## 4. What this converts, and the exact deployment reading

`circle_covered_strip_transfer.md`'s VERDICT carried the Stwo `(0.169, 0.207)` as
"budget-Goldilocks-class, **deployed-transfer-conditional**." This audit **discharges that condition**
for the list-size statement:

> **The deployed Stwo circle code (dimension `K`, rate `ρ = K/n`) has `Λ_max ≤ Λ₀(K)`**, so its
> covered strip is `(γ*, γ_J)` with `γ* = (1+log₂n)/(2 log₂ p²)` (62-bit budget) read **at the
> deployed rate `ρ`** — the same numbers, now on the deployed code, not merely the abstract one. At
> `n=2²⁰, ρ=1/2`: **budget-strip `(0.169, 0.207)`, `δ* = 0.331` vs `δ_J = 0.293`**, a proved
> worst-case list-size radius past Johnson for Stwo. [THM-grade + MEASURED]

Both list-size worries are now discharged — the two-sided/dimension transport (§2) **and** the
twin-coset `Λ₀` step (§5.4) — so this is a proved+measured worst-case **list-size** budget on the
deployed code, at the deployed rate. The only reason "budget" and not the full soundness radius: the
**list-size → proximity-gap soundness** conversion is still gated on arithmetic self-averaging
(FRI-native route closed, `descent_e2_dial_attempt.md`) — identical to Goldilocks/ethSTARK, and
**outside this audit's scope**. Stwo is now on exactly the **same footing as Goldilocks**: a
Goldilocks-equivalent list-size budget, soundness-gated identically. This audit closes the *transport*
and *twin-coset* gaps; it does not touch the universal *soundness* gate.

---

## 5. Fence and residuals

1. **This is a list-size result, at the deployed rate.** The soundness conversion is unchanged
   (self-averaging-gated, FRI route closed). No deployed system is called insecure.
2. **Primary HLP 2024/278 unfetched** (Cloudflare); the code structure is corpus-reconstructed and the
   lemma is **convention-independent** (any contiguous frequency window on a unit domain). If HLP's
   window were *non-contiguous* (a gappy support), the lemma would need re-checking — but a genus-0
   AG / generalized-RS circle code has a contiguous degree window, which the corpus pins. [UNVERIFIED
   source; DERIV robustness]
3. **Rate must be read as `ρ = K/n` (deployed dimension / domain), not `d/n`.** The `(0.169, 0.207)`
   numbers use the true code dimension `K`; a naive `d/n` would be the off-by-2× error the F3 caveat
   feared, and it is avoided by using `K`. Stwo's "rate/blowup" is `K/n` by definition, so consistent.
4. **Twin-coset `Λ₀` — RESOLVED (was the judge's MEDIUM; the original claim here was a non-sequitur).**
   The isometry (§2) equates the two-sided and one-sided codes *on a fixed domain* only; it does **not**
   by itself give that `RS[twin-coset, K]` achieves the *subgroup* value `Λ₀` (the covered-strip theorem
   is proved for a subgroup `μ_N`). A single standard-position coset reduces to the subgroup by a
   dilation (a monomial equivalence), but Stwo's genuine **two-arc** twin coset is not a coset of any
   subgroup. It is settled by a separate structural fact:
   > **Lemma (twin coset = union of `B` full `μ_{d₀}`-cosets).** With `d₀ =` least 2-power `> w` and
   > `d₀ ≤ g = N/2` (always in the strip, `γ < 1/2`), `μ_{d₀} ⊆ μ_g`, so each arc `aμ_g`, `a^{−1}μ_g` is
   > a union of `g/d₀` full `μ_{d₀}`-cosets, and `D = aμ_g ∪ a^{−1}μ_g` is a union of `B = N/d₀` full
   > `μ_{d₀}`-cosets — the **same** `μ_{d₀}`-coset decomposition a subgroup `μ_N` has. The covered-strip
   > structured classification (G1) — structured collision differences are exchanges of full
   > `μ_{d₀}`-cosets, count `Λ₀ = C(B, m/d₀)` — depends only on that decomposition, so it transfers to the
   > twin coset **verbatim**. [THM-grade]

   Measured (§3D): max-fibre `= Λ₀ =` subgroup value on genuine twin cosets `p=31 (N=8)`, `p=127 (N=16)`,
   `w=1,2,3` — no extra collisions, even though the twin coset is inversion-closed (`D = D^{−1}`, so the
   `A=A^{−1}` stratum is *native* there, and it still does not inflate the max fibre). **Minor residual:**
   this proves the *structured* `Λ₀` count and measures the full `Λ_max`; the block-free norm-**rigidity**
   (no block-free collision survives above `γ*`) is proved on the subgroup and here **measured-consistent**
   on the twin coset, not independently re-derived via a norm bound on the twisted two-arc syndrome.
   [THM-grade structured + MEASURED full `Λ_max`]
5. **The `A=A^{−1}` stratum and `d₀|m` caveats** of `circle_covered_strip_transfer.md` §6 carry over
   unchanged (the `A=A^{−1}` stratum is where the 62-bit budget locally weakens to 31; on the twin coset
   it is native but measured sub-dominant, §3D).

Pun guard (§5): "x-line," "fold," "circle code" are used as the literal HLP objects (evaluation code,
squaring map, AG code), and the transport is a literal diagonal isometry, not a shared word. ✓

---

## 6. Ledger

| claim | status |
|---|---|
| deployed circle code = two-sided Laurent window `{−d..d}`, dim `K=2d+1`, `F_p`-rational subcode | **[UNVERIFIED source, corpus-reconstructed + judge-source-verified]** §1 |
| `z^{−a}` (unit) is a diagonal Hamming isometry; maps contiguous-window code onto one-sided `RS[D,K]` | **[THM-grade]** §2 |
| ⟹ deployed code's `Λ_max` = one-sided `RS[D,K]`'s `Λ_max` at every radius (dim `K`, not `2K`) | **[THM-grade]** §2 + **[MEASURED]** §3B/C |
| "~2k" is the deployed dimension `K` (= rate `ρ=K/n`), a `d`-vs-`K` mislabel, not a list inflation | **[DERIV, judge-confirmed]** §0, §5.3 |
| **twin coset `D=aμ_g∪a^{−1}μ_g` = union of `B=N/d₀` full `μ_{d₀}`-cosets ⟹ structured `Λ₀` transfers** | **[THM-grade]** §5.4 |
| genuine-twin-coset max-fibre `= Λ₀ =` subgroup value (`p=31 N=8`, `p=127 N=16`, `w=1,2,3`); no extra collisions | **[MEASURED]** §3D |
| block-free norm-**rigidity** on the twin coset: measured-consistent, not independently re-proved | **[MEASURED, minor residual]** §5.4 |
| (A) rowspace equality is tautological (construction confirm); (B)/(C) are rate 3/8, 3/4 mechanism checks, not ρ=1/2 | **[MEASURED, relabelled]** §3 |
| deployed Stwo strip `(0.169,0.207)` = worst-case **list-size** budget, Goldilocks-equivalent (NOT claimable soundness) | **[THM-grade + MEASURED]** §4 |
| soundness conversion still self-averaging-gated (FRI route closed) — universal, outside this audit | **[inherited, unchanged]** §4, §5.1 |

**Bottom line:** BOTH standing worries are discharged — the transport (two-sided-dim structure is a
diagonal isometry to one-sided `RS[D,K]` of the deployed dimension) AND the twin-coset step (Stwo's
two-arc domain is a union of `B` full `μ_{d₀}`-cosets, so it achieves the subgroup `Λ₀`; measured). The
deployed Stwo circle code has `Λ_max ≤ Λ₀(K)` at the deployed rate, a Goldilocks-equivalent worst-case
**list-size** budget, strip `(0.169, 0.207)`. The **only** remaining conditionality on the deployed
number is the soundness gate shared by every FRI deployment (self-averaging, FRI route closed), which
this audit does not touch. Minor residual: the block-free rigidity on the twin coset is measured, not
independently re-proved via the twisted-syndrome norm bound.

*Artifact: `experiments/xline_rs_transport_check.py` — (A) monomial-construction rank check over `F_{p²}`
(subgroup/coset/twin-coset), (B) full-enumeration weight distributions (`p=7`), (C) max-list profiles
(`p=3`), (D) twin-coset max-fibre vs `Λ₀` on genuine two-arc domains (`p=31, p=127`).
Pure stdlib, `< 3` min. No existing files edited; no commit (orchestrator commits).*
