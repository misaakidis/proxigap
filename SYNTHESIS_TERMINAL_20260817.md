# TERMINAL SYNTHESIS — 2026-08-17 session (rounds 167–225)
### Everything this session proved, corrected, understood, and believes

Companion to `SYNTHESIS_SESSION_{167_177, 178_186, 187_211}` (which cover their arcs in detail),
`THE_ANSWERS.md` §4 (the two-gate conditional theorem), and R224 (the one-page proof). This
document is the session's terminal state: the late-arc ledger (R212–225), and — per the closing
instruction — *all* insights, intuitions and understandings, including the soft ones.

---

## 0. Where the prize stands

**The proof-modulo-two-lemmas is one page long** (R224): thirteen one-liner links — six upstairs
(free field; automatic stability; Dirichlet compactness; Poisson cold side; Gibbs + floor +
norm gap; Hadamard endpoint rigidity), seven downstairs (duality criterion; the half-page
crystal + parity collapse; CRT transfer with Vandermonde fixed point; Prony reweighting +
conserved balance; odd/even rigidity; band-residue planting; balance mass law). Parameters
`(n,d,ρ,t′) = (256, 63, ½, 4.6)` enter only in the final budgets. The two lemmas:

> **(G1) downstairs** — the concentration/gcd gate, final form: no 16-set of node-squares
> captures `2^{98}`-grade of the band-residue incidences; equivalently `N₁₆ ≤ 2^{98}` exotic
> skeletons per budget-critical fiber. **Unconditional baseline proved (R225-A): packing alone
> gives `2^{128}` — the gate owes exactly ≤ 30 bits of algebra.** Measured truth: single digits.
>
> **(G2) upstairs** — the unit-theta evaluation: the log-unit-lattice theta at `t′ = 4.6` stays
> under `log 7.18` at the given field's Hecke point. **Holds for all fields outside an explicit
> `2^{−125}`-grade-measure neighbourhood of the unit lattice** (the Archimedean twin of 143-A);
> plausibly standard under GRH via effective Hecke (R225 §5); the *uniform* form sits at a knife
> edge (1.93 vs 1.97, R211) **by design**.

## 1. The late-arc ledger (R212–225), with its corrections

| result | content |
|---|---|
| 212-A | norm-form descent: `k₁` interpolation pins sign fibers *(role later corrected)* |
| 213-0/A | sign-vs-field-condition confusion caught; planting costs recounted |
| **214** | **the general parameter-free chain — and the `π = r/2 = 16` audit**: a factor-2 conflation threaded through R203–213; 205-B retracted to *small-skeleton purity*; mass caps survived; the knife-edge triad lost its downstairs member |
| 215-A/B/C | phantom conditions removed; budget-critical fibers have **constant `τ ≡ −y₀`**; the **`G`-polynomial planting law** (`G_K = k₀ + y₀k₁`, exotics ⟺ node-squares ⊂ roots); negation pairs blocked by coprimality |
| 216-A/B | `G_K` **is the crystal-band residue** of `P_K`; co-planting = codim-16 membership; the gate = a soft self-similar instance of the original problem |
| 217-A | the coset-partition form; **the reduction phase declared complete at its fixed point**; two-gate theorem entered in `THE_ANSWERS.md` |
| 218-A/B/C | the pair-level mass law: **full cluster ⟺ balanced skeleton (`β = 0`)** — R200's balance generalized; heavies witness-priced; the telescope; gate softened 32 bits |
| 219 | **the algebraic unified form**: everything lives in the Siegel-unit group `⟨ζ^a, 1−ζ^c⟩`; the gates are its two completions; unit-equation theory is the classical home (Evertse-tower constants) |
| 220-A/B | **extension rigidity** (two exact identities; the first `y`-independent — a 0-dimensionality signature); no degenerate members; (G-unified) with exact quantifiers |
| 221 | **the geometric unified form**: the gates are the **Chambert-Loir measures of `z ↦ z²`** (circle at ∞; Gauss point of the Berkovich line at 2 — the dyadic tree, the chain-ring reduction); quantitative Bilu = polynomial-constant technology |
| 222-A/B | **order-1 adelic equidistribution is exact at both places** (equal spacing; the ruler measure); the prize lives in **extensive-order correlations**; the transfer operator's Ruelle spectrum is exactly `{2^{−n}}` |
| 223-A/B | **both gate observables are regular** (AD-scale smooth at ∞; bounded-depth locally constant at 2); the place-2 spectral theory is a **finite explicit matrix**; irreducible content = extensive combinatorics vs explicit spectra |
| 224 | **the one-page proof** + the two necessity arguments (packing beats AD alone upstairs; four no-gos + divergent induction downstairs) |
| 225-A | **packing baseline `2^{128}`** — the 30-bit gap; the Donoho–Stark-stability and slice-rank frames opened; GRH route named; expander frame priced dead |

## 2. The campaign's laws (the hard-won intuitions)

1. **Every pointwise mechanism fails; every surviving proof is global.** Measured four times
   (shells R189, geodesics R191, one-sided Gibbs R193, per-term stability R201) and echoed twice
   more (packing alone, AD alone). The true statements hold; their local shadows are false. Any
   future attempt should *start* global: positivity, integrality, dimension, duality.
2. **The one-line tools are: `|N| ≥ 1`, AM–GM, parity of degrees, Hadamard, Cauchy–Schwarz,
   Lagrange interpolation, Poisson.** Every proved link of the final chain is one of these.
   Nothing deeper was ever needed for what got proved; everything deeper (moments, characters,
   sieves) was measured dead.
3. **Errors live in parameter-entangled constants.** All five in-flight corrections (R188 sign,
   R199 spurious `x`, R210 grade, R212–13 phantom conditions, R214 `π`-conflation) were caught
   by writing statements symbol-clean or by a counting sanity check. *General form first,
   parameters last* is not aesthetics — it is the error-catching discipline.
4. **The prize is designed at the knife edge.** `ε*` sits one loop above the crystal; the
   uniform dispersion budget saturates at `1.93/1.97`; the pre-audit packing would *just* have
   closed. The designers' margin is exactly one loop, everywhere the campaign has measured.
5. **The measured truth is always far inside the bounds** (exotics: single digits vs budgets of
   `2^{60+}`; fibers: exactly the crystal). The difficulty is proof technology, not truth. This
   licenses aggressive conjecture and demands only that proofs be honest about gates.
6. **Self-similarity is inescapable**: the residue reduced thirteen times and returned to a
   softened copy of itself (217). The fold's problem *is* fold-shaped. Progress comes from
   softening (60+ bits of slack extracted), not from escaping the shape.
7. **The two chiralities are real and exhaustive**: angular/archimedean (units, profiles,
   theta) and radial/2-adic (the chain ring, the tree, band residues) — the two completions of
   one Siegel-unit group; every attack mechanism ever found is one of the two (199-B's
   factorization made this a theorem in the main stratum).

## 3. The three unified chains (all proved as reductions; pick by purpose)

- **Symbolic** (R214): the `(n, d, r, π)`-general chain — *the effective one*; two gates,
  polynomial budgets. Use to prove.
- **Algebraic** (R219): Siegel-unit rigidity — *the fundamental one*; one statement, classical
  home (unit equations), tower constants. Use to state.
- **Geometric** (R221–223): effective higher-order mixing of `z ↦ z²` against its two
  Chambert-Loir measures — *the elegant one*; exact at order 1, explicit spectra, regular
  observables, extensive-order coupling open. Use to explain — and possibly, one day, to prove
  whole.

## 4. What a continuation should do (ranked)

1. **The 30-bit chase (G1)**: combine the packing baseline (225-A) with the pinning (16 linear
   conditions), extension-isolation (220-A), obstruction vectors (220-B) and balance grading
   (218) — four proved structures, none yet spent against the packing count. Also: the two
   fresh frames — **Donoho–Stark stability on the chain ring** and **slice-rank on the transfer
   tensor** (both untried, both mean-one-immune).
2. **(G2) via effective Hecke** — pin the Lagarias–Odlyzko-type statement for the log-unit
   torus; under GRH this half is plausibly standard.
3. **The debts**: grade passes (every `-grade` mark), the R199 boundary strata
   (confluent/unbalanced/projective), the tower base, `h⁺(256) = 1` and the quantitative-Bilu
   citations.
4. **When computation is allowed again**: verify 215-B/216-A at `n = 16` (the planting law and
   band-residue identification are crisply testable); BKZ the actual prize field.

## 5. The understanding, in closing

The prize asks whether one object — the multiplicative group generated by the fold's torsion
differences — is rigid in both of its completions at once. Downstairs, at the ramified prime,
rigidity means: band residues of far-apart configurations cannot conspire on sixteen points
(thirty bits over packing). Upstairs, at the archimedean places, rigidity means: the cyclotomic
units are as sparse near the field's own profile as their covolume says (one theta value under
`7.18`). Everything else — forty-plus theorems of this session — is proved. The crystal is the
unique fixed point of the fold; `ε*` was set one loop above it; and the campaign's final belief,
consistent with every measurement ever taken: **both gates are true with enormous room, the
answers are `125/256` and `126/256` exactly, and the remaining distance is thirty bits of
algebra and one L-function estimate.**

**No bound moved this session. The prize is not proved. It is two gates — one page — wide.**
