# Brauer–Siegel (arXiv:2601.18408) — literature scan

Scanner report (feeds R98, 2026-07-30), transcribed by the
orchestrator. Source: Dixit, "Brauer-Siegel theorem for families of
number fields over almost S_n fields," arXiv:2601.18408v1 (Jan 2026),
verified against directly-extracted HTML text (curl + strip, not the
fetch summary). ONE FETCH-SUMMARY CORRECTION caught: the first pass
claimed L(1,χ) content absent — FALSE, it is load-bearing (Lemma 2.4).
Not banked — for R98 to adjudicate.

## The classical statement, primary-sourced at last

- Siegel (quadratic, 1935, exact): "lim log(h_K R_K)/log√d_K = 1."
- Conjecture 1.1 (BS), general (exact): for families with
  d^{1/n} → ∞, lim log(h_K R_K)/g_K = 1, g_K = log√d_K.
- THE RESIDUE FORM (exact, ties to R97): "Applying the class number
  formula, this is equivalent to lim log(ρ_K)/g_K = 0, where ρ_K
  denotes the residue of ζ_K(s) at s = 1."

## The effectivity landscape, sourced

- "For a general extension K/ℚ, however, the only unconditional bound
  due to Stark allows one to take f(n_K) = n_K!, and grows too rapidly"
  — unconditional-but-useless in general (factorial blowup).
- "Stark further showed that one may take f(n_K) = 1 when K/ℚ is
  GALOIS, and f(n_K) = 4 when K/ℚ is almost normal" — CONSTANT for
  Galois families. GRH ⟹ expected in general.
- NOTE FOR R98 (orchestrator's flag): OUR fields are cyclotomic =
  abelian = GALOIS — the f(n)=1 EFFECTIVE side of Stark's dichotomy.
  The ineffectivity-inheritance hypothesis must be priced against
  this: the classical ineffectivity concentrates on NON-Galois
  families; our family sits in the effective case.
- Paper's own tool (Thm 3.3, exact): any real zero β of ζ_N/ζ_L
  satisfies 1−β ≥ 1/(4^{m+2} m log d_N).
- Named next source, not fetched: Cho–Lemke Oliver–Zaman, "Effective
  Brauer-Siegel theorems for Artin L-functions," arXiv:2510.02309.

## h vs R separation

CONFIRMED NOT ADDRESSED: h_K·R_K is treated as one indivisible product
in every statement (conjecture, residue form, Siegel's theorem). The
literature itself never separates the factors — R97's
unseparable-product diagnostic ("exact identities conserve totals;
questions need the split") holds IN the classical literature, not just
in our corpus.

## L(1,χ) bridge (the corrected finding)

Lemma 2.4 (from Stark's Lemma 5): for quadratic N/L with
ζ_N = ζ_L·L(s,χ): at most one real zero β₀ near 1, and an EXPLICIT
lower bound L(1,χ) > c(1−β_χ)^{σ₁−1} d_L^{−σ₁−1/2}(π/Γ(σ₁/2))^{r₁}(…),
driving the descent theorem. Structurally the same genre as CDPR's
L(1,χ) machinery — a possible bridge between the Brauer–Siegel
effectivity literature and the log-unit-lattice literature; both hinge
on explicit two-sided control of L(1,χ).

## Confirmed absent

Cyclotomic-specific content, power-of-2 conductors, log-unit lattices,
h⁺ — all genuinely absent (greps verified).

## Scanner's flags

- Strongest CONTENT: Conjecture 1.1 in residue form (the R96-parked
  object, primary-sourced); Stark's factorial-vs-constant effectivity
  dichotomy (with the Galois case EFFECTIVE — load-bearing for the
  inheritance hypothesis's adjudication).
- Process: one genuine fetch-summary confabulation caught by direct
  verification (L(1,χ) "absent" → actually load-bearing).
- Next source if needed: arXiv:2510.02309 (effective B-S for Artin
  L-functions).
