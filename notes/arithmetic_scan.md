# Scan: Chebotarev / Siegel zero / Dirichlet character /
# Quadratic reciprocity

Scanner batch (2026-08-04), transcribed verbatim by the
orchestrator from the read-only scanner's report. Feeds R212
with notes/arithmetic_round.md. Encyclopedia-absent vs
literature-absent vs GAP-PENDING-REFETCH kept distinct.

## 1. Chebotarev density theorem

- STATEMENT, found: "The set of primes v of K that are
  unramified in L and whose associated Frobenius conjugacy class
  F_v is contained in X has density #X/#G." (L/K finite Galois,
  group G, X ⊆ G conjugation-stable.)
- CYCLOTOMIC SPECIAL CASE, found: Dirichlet's AP theorem
  presented explicitly as the special case — "the proportion of
  the primes p congruent to a mod n is asymptotic to 1/ϕ(n)" —
  "a special case of the Chebotarev density theorem for the n-th
  cyclotomic field K," primes "asymptotically uniformly
  distributed among different residue classes coprime to n."
- EFFECTIVITY, found: "The generalized Riemann hypothesis
  implies an effective version of the Chebotarev density
  theorem" with error O(√x(n log x + log|Δ|)); no unconditional
  effective bound stated.
- FROBENIUS, found: "the Frobenius element of a prime (ideal),
  which is in fact an associated conjugacy class C of elements
  of the Galois group G."

## 2. Siegel zero

- DEFINITION, found: "a Landau–Siegel zero or simply Siegel
  zero, also known as an exceptional zero...is a type of
  potential counterexample to the generalized Riemann
  hypothesis." For real character χ: "at most one zero in this
  region, which must necessarily be real and simple. This
  possible zero is the so-called Siegel zero."
- LANDAU/SIEGEL + INEFFECTIVITY, found, exact: Landau 1936
  "β < 1 − C(ε)|D|^(−3/8−ε)"; Siegel 1936 "β < 1 − C(ε)|D|^(−ε)";
  "Both Landau's and Siegel's proofs provide no explicit way to
  calculate C(ε)∈ℝ₊, thus being instances of an ineffective
  result."
- CLASS NUMBER, found: Dirichlet's formula
  "L(1,χ_D) = (2π)/(w_D√|D|) · h(D)" (D<0); Hecke 1918: "'no
  Siegel zeros' for D<0 implies that h(D) ≫ √|D|(log|D|)^(−1)."
- DEURING–HEILBRONN, found: "This 'repelling effect' (see
  Deuring–Heilbronn phenomenon)...led Landau to his 1936
  theorem."
- NO-SIEGEL-ZEROS CONJECTURE + CONSEQUENCE, found: the bound
  "1−β_D ≫ 1/log|D|" as the conjectural nonexistence statement;
  Heath-Brown: "At least one of the following is true: (1) There
  are no Siegel zeros. (2) There are infinitely many twin
  primes."
- REAL/QUADRATIC REQUIREMENT, confirmed explicit: Siegel zeros
  defined only for real (quadratic) characters; Stark's theorem
  frames them as "quadratic phenomena": "if there is a real
  β...with ζ_K(β)=0, then there is a quadratic subfield F⊆K such
  that ζ_F(β)=0."

## 3. Dirichlet character

- DEFINITION, found: χ:ℤ→ℂ completely multiplicative,
  "χ(a) = 0 ⟺ gcd(a,m) > 1," periodic "χ(a + m) = χ(a)"; the
  extension of a group character ρ:(ℤ/mℤ)×→ℂ×.
- ORTHOGONALITY, found, both relations exact (sum over a and
  sum over χ, with φ(m)/0 dichotomies).
- GAPS — PENDING-REFETCH, not confirmed absent (TOC shows the
  sections; body text not captured in this pass):
  conductor/primitivity (§6.1); real-character classification /
  Kronecker–Jacobi (§6.4); L-functions role (§7.1).

## 4. Quadratic reciprocity

- MAIN LAW, found, exact: "(p/q)(q/p) =
  (−1)^{[(p−1)/2]·[(q−1)/2]}" for distinct odd primes.
- FIRST SUPPLEMENT, found: "x² ≡ −1 (mod p) is solvable if and
  only if p is congruent to 1 modulo 4."
- SECOND SUPPLEMENT, found, exact: "The congruence x² ≡ 2
  (mod p) is solvable if and only if p is congruent to ±1
  modulo 8."
- GAUSS-SUM PROOF, found: "Gauss used Gauss sums to show that
  quadratic fields are subfields of cyclotomic fields"; later
  proofs "based on Gauss sums." THE SIGN SUBTLETY CONFIRMED
  ABSENT from the page — LITERATURE-PRESENT/ENCYCLOPEDIA-ABSENT
  (a real content gap; the sign determination is standard in
  the analytic literature but not covered here).
- LEGENDRE SYMBOL, found, exact three-case definition.
- LANGLANDS FRAMING, found: "Hilbert reciprocity is the more
  conceptual statement, and quadratic reciprocity is recovered
  from it as a special case...Hilbert reciprocity extends
  naturally to all global fields"; "these developments led to
  class field theory and the Langlands program as vast
  generalizations."

## Also-flag items

- Density of p ≡ 1 mod 2^k: NOT-FOUND-IN-THIS-PASS (the
  Chebotarev page's 1/φ(n) specializes to it but the 2^k case
  is not written out; weaker than verified absence).
- Linnik's theorem: NOT-FOUND-IN-THIS-PASS on all four pages
  (no dedicated re-search run).
- Gauss sums: present only on the QR page's cyclotomic section;
  the sign subtlety confirmed absent there.

## Scanner's three-line digest (verbatim)

1. Chebotarev and Siegel-zero pages both extracted cleanly and
completely against every requested sub-item, including the
effectivity/ineffectivity and class-number-connection material,
with no gaps.
2. Dirichlet character page returned only its definition and
orthogonality relations before truncating; three requested
sub-items are present in the page's structure per its TOC but
unverified in this pass — flagged GAP-PENDING-REFETCH, not
confirmed absent.
3. Quadratic reciprocity confirmed the main law and both
supplementary laws verbatim (including the exact "±1 mod 8" form
requested) and the Langlands/Hilbert-reciprocity framing, but
confirmed the Gauss-sum sign-determination subtlety is genuinely
absent from the page's proof discussion; neither "density of
p≡1 mod 2^k" nor Linnik's theorem turned up anywhere across the
four pages in this pass, reported as not-found-in-this-pass
rather than adjudicated as confirmed-absent.

## ADDENDUM (2026-08-04, refetch): the three GAP-PENDING sections
## closed — full page captured, no truncation

Transcribed from the scanner's targeted refetch (raw curl +
HTML-strip; 83,660 bytes of stripped text; all three sections
read in full).

### §Conductor; Primitive and induced characters — CLOSED
- Quasiperiod: "We say that a character χ of modulus q has a
  quasiperiod of d if χ(m)=χ(n) for all m,n coprime to q
  satisfying m≡n mod d."
- Conductor: "The smallest positive integer for which χ is
  quasiperiodic is the conductor of χ."
- Primitive/imprimitive: "If the modulus and conductor are equal
  the character is primitive, otherwise imprimitive. An
  imprimitive character is induced by the character for the
  smallest modulus: χ_{16,9} is induced from χ_{8,5} and
  χ_{16,15} and χ_{8,7} are induced from χ_{4,3}." (Worked
  conductors: χ_{16,3} → 16, χ_{16,9} → 8, χ_{16,15}/χ_{8,7} → 4.)

### §Real characters — CLOSED, with one CORRECTION
- Classification: "χ(a) is real or quadratic if all of its
  values are real (they must be 0, ±1); otherwise it is complex
  or imaginary."
- Criterion: "χ is real if and only if χ² = χ₀; χ_{m,k} is real
  if and only if k² ≡ 1 (mod m); in particular, χ_{m,−1} is real
  and non-principal."
- Symbol connection: "Real characters are Kronecker symbols; for
  example, the principal character can be written
  χ_{m,1} = (m²/•)."
- CORRECTION to the prior report: the connection is to the
  KRONECKER symbol; "Jacobi symbol" is CONFIRMED ABSENT from the
  page in this role ("Jacobi" appears only in the separate
  Jacobi-sum section, a different object).
- Fundamental-discriminant note: "If the modulus is the absolute
  value of a fundamental discriminant there is a real primitive
  character (there are two if the modulus is a multiple of 8);
  otherwise if there are any primitive characters they are
  imaginary."

### §L-functions — CLOSED
- Definition: "The Dirichlet L-series for a character χ is
  L(s,χ) = ∑_{n=1}^∞ χ(n)/n^s."
- Convergence/continuation verbatim captured (absolute for
  ℜ(s)>1; non-principal: conditional for ℜ(s)>0 and entire;
  principal: meromorphic with simple pole at s=1); attribution
  to Dirichlet 1837. The page states no further "role" beyond
  the analytic facts (density-theorem link left to the
  cross-referenced main article).

### BONUS — the page's own Gauss-sum section
"The Gauss sum of a Dirichlet character modulo N is
G(χ) = ∑_{a=1}^N χ(a)e^{2πia/N}. It appears in the functional
equation of the Dirichlet L-function." Supplements the earlier
batch: Gauss sums appear on this page in the FUNCTIONAL-EQUATION
context (not the QR sign context); the sign subtlety remains
unaddressed here too — the same encyclopedia gap as before.

Status: all three GAP-PENDING items CLOSED; one correction
(Kronecker, not Jacobi); one supplemental finding (functional-
equation Gauss sums).
