# Dedekind zeta function + user-supplied PDF — scan

Scanner report (feeds R97, task #157, 2026-07-30), transcribed by the
orchestrator. Sources: Wikipedia "Dedekind zeta function" (live HTML)
+ a user-supplied opaque redirect, resolved and pdftotext'd. Not
banked — for R97 to adjudicate.

## 1. Dedekind zeta function

- (a) Definition (both exact): ζ_K(s) = Σ_{I⊆O_K} 1/N(I)^s;
  Euler product ∏_p 1/(1−N(p)^{−s}), Re(s)>1.
- (b) ANALYTIC CLASS NUMBER FORMULA (exact, the R96-parked object):
  "lim_{s→1}(s−1)ζ_K(s) = 2^{r₁}(2π)^{r₂}h(K)R(K)/(w(K)√|Δ_K|)" —
  the h·R product in the residue at 1, sourced directly.
- (c) Factorization: GENERAL abelian form sourced ("ζ_L(s) =
  ∏_{χ prim} L(s,χ), … primitive Hecke characters"); QUADRATIC special
  case sourced (ζ_K = ζ·L(s,χ)); the specific cyclotomic
  ζ_K = ζ·∏_{χ≠1}L(s,χ) over characters mod n is a straightforward
  specialization, NOT quoted verbatim on the page — derive, don't cite.
- (d) Ineffectivity / Siegel zeros / Brauer–Siegel: ABSENT — now a
  cluster-wide settled negative across two full rounds; treat as "not
  sourceable from this corner of Wikipedia," stop re-checking.
- (e) Functional equation (exact): Λ_K(s) = |Δ_K|^{s/2} Γ_R(s)^{r₁}
  Γ_C(s)^{r₂} ζ_K(s), Λ_K(s) = Λ_K(1−s) — the general-number-field
  gamma completion (r₁ real + r₂ complex place factors), extending the
  single-field case from the zeta-band scan; feeds the R44.3/R88
  local-factor triage.

## 2. The user-supplied PDF — resolved

- Redirect (302) → https://www.math.uchicago.edu/~may/VIGRE/VIGRE2009/
  REUPapers/Binder.pdf: **John Binder, "Tate's Thesis on Zeta
  Functions on Number Fields," UChicago VIGRE REU, Sept 2, 2009.**
  Benign expository paper: Tate's adelic/idelic Fourier-analytic
  derivation of the functional equation (local completions, idele/adele
  groups, local zeta integrals → global functional equation). §6
  derives the classical Dedekind zeta from Tate's local-factor
  construction — directly the R44.3/R88 local-factor-triage genre;
  already-banked-territory (R44/Tate) rather than new-topic.
- PROMPT-INJECTION CHECK: clean — zero instruction-like content.
- TOOL-CONFABULATION CATCH (process flag, load-bearing): the first
  WebFetch pass claimed the paper contains substantial cyclotomic-unit
  / h⁺ / log-unit-lattice / L(1,χ)-to-class-number content. DIRECT
  pdftotext verification: ZERO matches for all of these ("class
  number" twice, in passing). The WebFetch summarizer produced content
  matching the PROMPT, not the DOCUMENT — same failure mode as flagged
  earlier in the session; caught by re-verification before reporting.
  RS codes / proximity gaps: genuinely absent.

## Scanner's flags (unadjudicated)

- Strong CONTENT: the class number formula (1b), exactly as needed for
  R97 item 1; the general functional-equation completion (1e).
- Care: the cyclotomic full factorization is derivable-not-quotable
  from this page.
- Settled negative: Brauer–Siegel unsourceable from this Wikipedia
  cluster — R97 item 2 must use its own knowledge with attribution
  flags or a dedicated non-Wikipedia source.
- The PDF adds no new mathematics beyond banked R44/Tate material;
  R97 item 4 should check whether the WORKED local-zeta-integral
  details (self-dual measure, local functional equations) add anything
  operational beyond R44.3, and otherwise close it as
  exposition-of-banked-material.
