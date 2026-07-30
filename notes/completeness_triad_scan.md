# Von Neumann universe / inaccessibles / Yoneda / separators — scan

Scanner report (feeds R109, task #170, 2026-07-30), transcribed by the
orchestrator. Four Wikipedia pages (Yoneda's follow-up = Generator page).
Not banked — for R109.

## 1. Von Neumann universe

- (a) Hierarchy exact: V_0 = ∅; V_{β+1} = P(V_β); V_λ = ⋃_{β<λ} V_β;
  V = ⋃_α V_α.
- (b) Rank exact: "smallest α such that S ⊆ V_α" = "smallest ordinal
  strictly greater than the rank of all its members."
- (c) V_ω = hereditarily finite sets = "a model of set theory without
  the axiom of infinity" (ZFC − Infinity). Exact.
- (d) Exhaustion: sourced only as the DEFINITIONAL identification "V is
  simply the universe, i.e., the class of all sets" (under Foundation),
  NOT as a named completeness theorem. CONTENT-adjacent, treat as
  such.

## 2. Inaccessible cardinal

- (a) Definition exact: uncountable, regular, strong limit.
- (b) THE GÖDEL-2 CONNECTION (exact, strong hit): "ZFC implies that the
  κth level of the Von Neumann universe V_κ is a model of ZFC whenever
  κ is strongly inaccessible"; and "if ZFC proved that its own
  consistency implies the consistency of ZFC + 'there is an
  inaccessible cardinal' then this latter theory would be able to
  prove its own consistency, which is impossible if it is consistent."
  — the full Gödel-2 argument for why ZFC can't prove inaccessibles
  exist. THE CONTRAST for R109: their tower needs a large cardinal (a
  stronger AXIOM) to close; ours closes at finite rank with no new
  axiom (R108: independence vacuous, Q suffices).
- (c) Large-cardinal ladder: present only via named variants
  (α-inaccessible, hyper-inaccessible), not an explicit
  hierarchy-of-systems statement. Gap.

## 3. Yoneda lemma

- (a) Lemma exact: Nat(h_A, F) ≅ F(A).
- (b) EMBEDDING (exact): "the functor h_∙ is fully faithful, and
  therefore gives an embedding of C^op in the category of functors to
  Set."
- (c) "object determined by its relations" gloss: NOT on the page in
  that phrasing (gap).
- (d) Separators: absent from the Yoneda page (triggered follow-up).

## 3b. Generator/Separator (category theory) — the key distinction

- Definition (exact): a generating (= separating) family G distinguishes
  morphisms — "for every pair f,g: A→B with f≠g there is G∈G and
  e: G→A with f∘e ≠ g∘e."
- THE SHARP DISTINCTION R109 NEEDS (exact): "this definition then
  reduces to saying that the functor Hom(G,−): C → Set is FAITHFUL."
  So: a separating family ⟹ FAITHFUL (weaker); the FULL Yoneda
  embedding ⟹ FULLY FAITHFUL (stronger). A separator is a PARTIAL,
  possibly much smaller Yoneda embedding — sufficient to distinguish
  morphisms, not to reconstruct the category. EXACTLY the quantitative
  frame for "harith = does the band separate": the band is a candidate
  separating family (faithful-enough), a small sub-probe of the full
  (fully faithful, always-works) evaluation.
- "separator" URL redirected to "Generator" — treat as one concept.

## Scanner's flags

- Strongest CONTENT: the inaccessible/Gödel-2 argument (the axiom-ladder
  contrast); the faithful-vs-fully-faithful separator/Yoneda distinction
  (the corrected-center machinery, sourced sharp).
- Gaps: the "exhaustion theorem" is definitional; the ladder is
  variant-only; the Yoneda philosophical gloss absent.
- Naming: separator = generator here.
