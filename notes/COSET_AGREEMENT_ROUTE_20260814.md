# THE COSET AGREEMENT ROUTE — the most promising direction, opened with two clean measurements
**2026-08-14.** After reading `LITREVIEW_20260814_papers_read.md`, the most promising direction
for a fundamental, elementary, elegant proof is now unambiguous, because the literature and the
program's measurements **ask and answer the same question**. Jo (ePrint 2026/1432) §5.4,
verbatim: *"Progress therefore requires new structural information about agreement sets on
smooth domains."* The program has that information, measured at perfect contrast today
(`experiments/agreement_coset_20260814.py`, `notes/data_agreement_coset.txt`):

> **CAT (Coset Agreement Theorem, measured form).** On `μ_n`, the witness agreement sets of
> beyond-Johnson incidences are **one `μ_g`-fibre plus `O(1)` points** — measured **116/116**
> across three skeleton pencils (one mod-4 class + exactly one point each) and 18/18 at the
> inside-member line (mod-2 classes) — while gas and planted-noise agreement sets have **zero**
> coset structure (**0/81**). And the structure *quantizes richness*: raising the agreement
> threshold from `L = 5 = 4+1` to `L = 6` collapses every fibre-4 pencil (17→1, 17→1, 16→0)
> while the fibre-8 line is untouched (97→97). **Richness on a smooth domain lives at
> thresholds `L = g+1`, `g | n` — a band structure of agreement.**

HANDOFF untouched.

---

## 1. Why this is the direction: the two published polarities leave exactly this door

The full reads sharpened the map. **KKH** (Thm 1 / Prop 4) breaks PG at `η = Θ(1/log n)` on
smooth domains — and, per the adjudication's constants computation, walks up to `δ_comb` and
stops 350–2600 grid steps short at ρ = 1/2, 1/4, 1/8 (crossing it only at ρ = 1/16). **Jo**
proves MCA `O(K⁶)` at `O(1/n)` past Johnson for *arbitrary* domains — his engine is
agreement-set shortening reduced to below-Johnson BCHKS, and his diagnosis of why it stalls is
exact: shortening `Θ(n)` arbitrary coordinates costs an exponential transfer factor, because
for arbitrary domains agreement sets are unstructured. The open window is constant-width
beyond-Johnson on a *prescribed smooth subgroup* — Jo's own named open problem — and its
missing ingredient is, in his words, structure of agreement sets on smooth domains. That is
the γ-coset law (cross-field, `24a6287`) plus today's CAT measurement.

## 2. The architecture (five theorems, three of them substantially banked)

**T1 — CAT.** *Statement:* on `μ_n`, any agreement set of size `≥ g+1` between a low-degree
codeword and a `t`-sparse word (exponent set `E`) is a union of fibres of `μ_n → μ_{n/g}`,
`g = gcd(E − E, n)`-structured, plus `≤ t−1` exceptional points; and beyond-Johnson richness
forces the sparse case. *Status:* the `k = 2` skeleton case is elementary — agreement is the
root set of a 4-nomial with exponents `{a, b, 1, 0}`; gcd-reduction makes it fibre-constant
plus a residual root, which is exactly the measured "one fibre + one point." The general-word
case is the basin question in its sharpest form yet, and the quantization measurement (`L=g+1`
thresholds) is its fingerprint. *This is the one genuinely new theorem the route needs.*

**T2 — coset shortening.** Shorten Jo-style along whole fibre-classes instead of arbitrary
points. The shortened domain is a union of cosets — it keeps the group action, and iterated
coset-shortening **is the fold**. The transfer factor, generically exponential per Jo, becomes
a fold-level configuration count — comb + gas, computable by the two-population law. *Status:*
definition + toy computation is the next concrete task (registered below).

**T3 — descent = C3.** Iterating T2 reproduces the program's level bookkeeping — the
`(j,h,level)` transfer stops being an assumption and becomes the consequence of T1+T2.

**T4 — averaging.** At the bottom, incidence data is coset/cyclotomic (the `μ16`-coset γ law,
field-independent) ⟹ parity + norms + Markov ⟹ almost-all-fields `δ_comb` at ρ = 1/2, 1/4,
1/8. *Banked.*

**T5 — audits.** Small-`M` cells closed for all fields (`M = 16, 32` done); mid-`M` by mass.
*Banked, with the measured `P_max ≈ 2^{0.97M}` growth defining the audit's reach.*

**Honest gaps, named:** (i) T1 for arbitrary received words — the surviving hard lemma (the
sparse-root-on-subgroup bound is the one non-elementary ingredient at large `k`); (ii) the
harvest halo is field-dependent (γ-matching) and must be absorbed by T2's transfer factor or
priced separately; (iii) ρ = 1/16 is KKH-limited regardless — this route targets the three
rates where `δ_comb` survived.

## 3. What today's measurements pin down

- **The exception count is exactly `t−3` = 1 at `k=2`** (4-nomial, one residual root): the
  measured "+1" is the theory's prediction, not noise.
- **The band structure**: thresholds at `L = g+1`. At the cell's `L = 5`, fibre-4 mechanisms
  are *exactly critical* — which retroactively explains why this cell was the productive one
  all week: it sits on a CAT threshold.
- **The separation is binary**, not statistical: 116/116 vs 0/81. Whatever proves T1 does not
  need to fight noise; the structured and unstructured populations do not overlap at all.

## 4. Next steps, ordered

1. **Prove T1 at `k = 2`** (the 4-nomial CAT): gcd-reduction + the trinomial residual —
   elementary, self-contained, and immediately gives the quantized thresholds `L = g+1` as a
   theorem. The first referee-ready piece of the route.
2. **Define and compute the coset-shortening transfer factor** at `(97, 16, 2)`: shorten by one
   mod-4 class, count the bad-parameter transfer exactly, compare with Jo's generic bound and
   with the fold-level comb+gas prediction. (Laptop-scale; decisive for T2.)
3. **Fetch Jo's PDF into `refs/`** and map the exact interfaces of his Thm 2.3 (below-Johnson
   input) and Thm 4.2 (circuit incidences) to T2's output.
4. **T1 for general words at `k = 2`**: the sparse-root bound on `μ_n` — the one hard lemma;
   attack via the same gcd/fibre decomposition plus a Descartes-on-cosets argument.

**Fences.** CAT is measured at one cell (`n = 16, k = 2`, three pencils + one inside-member
line + 81 baseline sets) and stated as a theorem-shape, proved nowhere yet beyond the mechanism
sketch; the quantization check is four pencils at two thresholds. T2–T3 are architecture, not
results. Jo's §5.4 is quoted from the program's own digest (PDF on the other machine — step 3).
Nothing here proves the prize; it selects and opens the route whose missing ingredient the
newest literature explicitly names and today's data supplies at perfect contrast. HANDOFF
untouched per instruction.
