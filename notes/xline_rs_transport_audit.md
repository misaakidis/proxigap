# The x-line↔RS transport audit: the deployed Stwo circle strip is claimable (the two-sided window is a monomial isometry, not a list inflation)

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

## 0. VERDICT (read this first)

> **TRANSFERS [THM-grade + MEASURED]. The deployed Stwo circle strip `(0.169, 0.207)` at
> `n=2²⁰, ρ=1/2` is CLAIMABLE** (as a worst-case *list-size* budget at the deployed rate; the
> soundness conversion stays self-averaging-gated exactly as for every FRI deployment — unchanged
> by this audit). **The two-sided structure hosts NO extra collisions and inflates NO list.**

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

**Robustness.** The lemma needs only that (i) the domain is nowhere-zero (`μ_n ⊆ F_{p²}^×`, and every
circle point is a unit — true for subgroup, coset, and the Stwo **twin-coset**), and (ii) the code's
frequency support is a **contiguous window** of the character group (any interval, shiftable to start
at 0). It does **not** depend on the exact HLP dimension convention (`d+1` vs `2d+1` vs the FFT-space
count) — any contiguous-window evaluation code on a unit domain is monomially equivalent to a
one-sided RS of its own dimension. So even with the primary source unfetched (§1, Cloudflare-blocked),
the audit stands on a structural fact the corpus already pins. [DERIV]

### Outcome taxonomy (methodology §7)

| status | statement |
|---|---|
| **TRANSFERS [THM-grade + MEASURED]** | the covered-strip list bound transfers to the deployed circle code **exactly**, at the deployed dimension `K`/rate `ρ`. Full `F_{p²}` two-sided code: `Λ_max = Λ₀(K)` (monomial isometry to one-sided RS, §2; MEASURED — identical weight distributions and identical max-list profiles at every radius, §3). Deployed `F_p`-rational subcode: `Λ_max ≤ Λ₀(K)` (subcode; MEASURED sub-multiset). **The Stwo `(0.169, 0.207)` numbers become claimable** as a list-size budget. |
| **NO OBSTRUCTION** | the two-sided-dim-`2d` window is not a list inflation — it is the deployed dimension `K` itself, reached by a diagonal isometry. No extra collisions past Johnson (MEASURED, §3C). |
| **INHERITED GAP (unchanged)** | the soundness-bit conversion (list-size → proximity-gap radius) remains self-averaging-gated with the FRI-native route closed (`descent_e2_dial_attempt.md`), exactly as for Goldilocks/ethSTARK. This audit is about the **list-size** transport only; it does not touch the soundness gate. |
| **MINOR RESIDUAL** | primary HLP 2024/278 unfetched (Cloudflare); the code structure is reconstructed from the corpus and the lemma is convention-independent (§1, §5). |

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

**(A) Monomial equivalence — exact, general.** `rowspace(z^d ⊙ C₂) == rowspace(RS[F_{p²}, D, K])`
over `F_{p²}`, for `(p,n,d)` = `(7,8,1..3), (31,16,3), (31,32,5), (127,32,7)`, on **subgroup, coset,
AND twin-coset** domains — **18/18 True**, both ranks `= K`. The twin-coset (the Stwo standard-position
domain) passes identically. This is the lemma, verified directly.

**(B) Weight-distribution / list equality — full `F_{p²}` enumeration** (`p=7, n=8, F_49`):
```
  d=1, K=3:  |C2| = |RS[K]| = 117649 (=49^3)
    weight-dist(C2) == weight-dist(RS[K]) : True     wdist = {0:1, 6:1344, 7:16512, 8:99792}
    F_p-rational subcode |·| = 343 (=p^K),  wdist = {0:1, 6:168, 7:48, 8:126}  sub-multiset: True
```
Identical weight distributions ⟹ identical list-decoding (a stronger check than needed). The deployed
`F_p`-rational code is a genuine subcode (`p^K` vs `(p²)^K` codewords; MDS min-distance `n−K+1=6`).

**(C) Worst-case list profile at every radius — full enumeration** (`p=3, n=4, F_9`):
```
  radius r        :  0    1    2    3    4
  maxlist C2      :  1    1   49  273  729
  maxlist RS[K]   :  1    1   49  273  729      C2 == RS at every radius : True
  maxlist F_p-rat :  1    1   13   21   27      F_p-rat <= C2 at every r : True
```
The two-sided code and the one-sided RS have **identical** max-list profiles at every radius (the
isometry, directly observed); the deployed `F_p`-rational list is strictly bounded by it. **The
two-sided structure hosts no extra collisions.**

*(A) is the rigorous, parameter-general evidence; (B)/(C) corroborate at the scales where full
`F_{p²}` enumeration is feasible.*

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

The only reason "budget" and not the full soundness radius: the **list-size → proximity-gap
soundness** conversion is still gated on arithmetic self-averaging (FRI-native route closed,
`descent_e2_dial_attempt.md`) — identical to Goldilocks/ethSTARK, and **outside this audit's scope**.
This audit closes the *transport* gap (list-size on the deployed code), not the *soundness* gate.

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
4. **Twin-coset domain:** verified (§3A) that the monomial isometry holds on the twin-coset (two
   inversion-closed cosets); the covered-strip `Λ₀` count, established for a single coset, transfers to
   the twin-coset because the isometry lands it on the one-sided RS on the *same* domain. [MEASURED +
   DERIV]
5. **The `A=A^{−1}` stratum and `d₀|m` caveats** of `circle_covered_strip_transfer.md` §6 are
   orthogonal to transport and carry over unchanged.

Pun guard (§5): "x-line," "fold," "circle code" are used as the literal HLP objects (evaluation code,
squaring map, AG code), and the transport is a literal diagonal isometry, not a shared word. ✓

---

## 6. Ledger

| claim | status |
|---|---|
| deployed circle code = two-sided Laurent window `{−d..d}`, dim `K=2d+1`, `F_p`-rational subcode | **[UNVERIFIED source, corpus-reconstructed]** §1 |
| `z^{−a}` (unit) is a diagonal Hamming isometry; maps contiguous-window code onto one-sided `RS[K]` | **[THM-grade]** §2 |
| ⟹ `Λ_max(two-sided F_{p²} code) = Λ₀(K)` exactly; `Λ_max(deployed F_p-rational) ≤ Λ₀(K)` | **[THM-grade]** §2 + **[MEASURED]** §3 |
| monomial equivalence holds on subgroup/coset/twin-coset, 18/18, ranks `=K` | **[MEASURED]** §3A |
| two-sided C2 and one-sided RS[K] identical weight distributions (`49^3` full enum) | **[MEASURED]** §3B |
| C2 and RS[K] identical max-list profiles at every radius; F_p-rational `≤`; no extra collisions | **[MEASURED]** §3C |
| the "~2k" is the deployed dimension `K` (= rate `ρ=K/n`), not a list inflation | **[DERIV]** §0, §5.3 |
| **deployed Stwo strip `(0.169,0.207)` becomes claimable** (list-size, at deployed rate) | **[THM-grade + MEASURED]** §4 |
| soundness conversion still self-averaging-gated (FRI route closed) — outside this audit | **[inherited, unchanged]** §4, §5.1 |
| lemma convention-independent (contiguous window); twin-coset verified | **[DERIV + MEASURED]** §5 |

**Bottom line:** the standing F3 transport caveat is discharged. The two-sided-dim-`2d` structure is a
diagonal isometry to a one-sided RS of the deployed dimension, so the covered-strip list bound applies
to the deployed Stwo code verbatim at the deployed rate — `Λ_max ≤ Λ₀(K)`, budget-strip `(0.169, 0.207)`.
The remaining conditionality on the deployed number is **only** the soundness gate shared by every FRI
deployment, which this audit does not touch.

*Artifact: `experiments/xline_rs_transport_check.py` — monomial-equivalence rank check over `F_{p²}`
(subgroup/coset/twin-coset), full-enumeration weight distributions (`p=7`), max-list profiles (`p=3`).
Pure stdlib, `< 3` min. No existing files edited; no commit (orchestrator commits).*
