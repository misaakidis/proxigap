# Zeta / band literature scan: critical strip, Euler product, xi completion, Voronin universality

Scanner report (task #144 feed, 2026-07-30), transcribed by the orchestrator.
Sources fetched (live HTML, two passes each): Wikipedia "Riemann zeta
function" and "Zeta function universality". Not banked — a note for R88 to
adjudicate. VOCAB/CONTENT flags are the scanner's, unadjudicated.

## 1. Critical strip

- Definition: critical line = {Re(s) = 1/2}; "any non-trivial zero lies in
  the open strip {0 < Re(s) < 1}, which is called the critical strip."
- Boundary non-vanishing (Re = 1): sourced on this page only in
  PNT-equivalence form — "The prime number theorem is equivalent to the
  fact that there are no zeros of the zeta function on the line
  Re(s) = 1." SOURCING GAP, flagged: the page's "Zero-free region" section
  has no explicit Hadamard / de la Vallée Poussin attribution sentence
  (jumps to Korobov, Vinogradov, Platt–Trudgian refinements); the
  classical attribution would need a different page (PNT / dlVP).
- Interior open: RH "asserts that all non-trivial zeros are on the
  critical line"; partial results (Conrey: > 40% of zeros on the line);
  "The strongest result of this kind one can hope for is the truth of the
  Riemann hypothesis."
- Shape match flagged for R88: proven exactly at the edge, fully open in
  the interior, partial quantitative encroachment between — the *logical
  shape* is structurally identical to proven-capacity-up-to-the-band vs
  band-interior, which is more than pure vocabulary even before
  content-level adjudication (R88's call).

## 2. Euler product

- Exact statement (section "Euler product formula"):
  Σ 1/n^s = Π_p 1/(1 − p^{−s}); "In 1737, the connection between the zeta
  function and prime numbers was discovered by Euler."
- Validity: "Both sides of the Euler product formula converge for
  Re(s) > 1."
- SOURCING GAP, flagged: the page does NOT explicitly state divergence in
  the strip — that is a correct inference from the stated convergence
  region, not a quotable sentence. R88 must treat "the product diverges in
  the strip" as inference, not quote.
- Adelic / product-over-places framing is NOT in the Euler-product
  section; on this page it is carried entirely by the archimedean-factor
  sentence in the functional-equation section (item 3). Location-mismatch
  flagged.

## 3. Xi function — the strongest hit

- Section "Riemann's functional equation":
  ξ(s) = [s(s−1)/2] π^{−s/2} Γ(s/2) ζ(s); introduced as the "symmetric
  version" of the functional equation, ξ(s) = ξ(1−s). "The xi function is
  an entire function whose zeros are exactly the non-trivial zeros of the
  Riemann zeta function."
- Chapter-and-verse, verbatim from the same section: "In the adelic
  formulation developed in Tate's thesis, the so-called Gamma factor
  π^(−s/2)Γ(s/2) is interpreted as the local zeta factor at the
  Archimedean place."
- I.e. the page states in as many words: the functional-equation symmetry
  requires completing ζ with the local factor at the archimedean place —
  exactly the structural claim in the R88 brief (R44/Tate two-places
  diagnosis in canonical classical form). Scanner's strongest, most
  literal match this round.

## 4. Voronin universality

- Strip confirmed: {1/2 < Re(s) < 1} (section "Formal statement").
- Full hypothesis set: U compact ⊂ strip with connected complement; f
  continuous on U, holomorphic on the interior, and NON-VANISHING on U
  ("The function f is not allowed to have any zeros on U").
- Effectiveness: Voronin 1975 is ineffective; effective versions have
  astronomical bounds (Garunkštis 2003: t ≤ exp(exp(10/ε^13)) under
  specific conditions) — section "Effective universality".
- Necessity of non-vanishing (section "Discussion"), quoted: "This is an
  important restriction; if we start with a holomorphic function with an
  isolated zero, then any 'nearby' holomorphic function will also have a
  zero." And the RH tie: "According to the Riemann hypothesis, the Riemann
  zeta function does not have any zeros in the considered strip, and so it
  could not possibly approximate such a function." The restriction is
  forced by (conjectural) non-vanishing of ζ itself, not a technicality.
- Self-similarity corollary present ("versions of itself are encoded
  within it at different scales, the hallmark of a fractal") — softer
  citation, section header not isolated.
- Hypertranscendence / Ostrowski: CLEAN NEGATIVE on this page — neither
  term appears. What is present (under "Proof sketch"): ζ cannot satisfy
  any differential-difference equation Φ{ζ(s+h₁), ζ'(s+h₁), ...} = 0
  unless Φ ≡ 0 — the same underlying fact, WITHOUT the
  Ostrowski/hypertranscendence attribution. Sourcing gap flagged; do not
  silently substitute.

## Scanner's VOCAB/CONTENT flags (unadjudicated)

1. Critical strip boundary/interior: more than vocab — logical shape
   identical, pending R88's precise statement of the band-boundary cut.
2. Euler product "fails exactly where the interesting behavior lives":
   inference, not quote — downgrade accordingly.
3. Xi / archimedean factor / Tate: strongest literal match — the page
   itself asserts the completion-at-∞-for-functional-equation structure.
4. Voronin: strip + non-vanishing hypothesis match closely and
   specifically; Ostrowski angle unsourced on this page.
