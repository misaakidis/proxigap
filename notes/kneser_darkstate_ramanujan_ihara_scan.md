# Kneser / dark state / Ramanujan / Ihara — scan

Scanner report (feeds R135 flag-upgrades + R137, 2026-08-03),
transcribed by the orchestrator. Four Wikipedia pages. Not banked.

## 1. Kneser graph

- (a) Definition exact (k-subsets, disjoint = adjacent).
- (b) LOVÁSZ exact: χ(K(n,k)) = n − 2k + 2 for n ≥ 2k; "proved this in
  1978 using topological methods, giving rise to the field of
  topological combinatorics." DATE FLAG: the page dates Kneser's
  conjecture to "1956" (my brief said 1955) — reported as-is,
  unresolved.
- (c) Proof machinery THIN: only "topological methods" + a note that
  Bárány later used Borsuk–Ulam + a lemma of Gale — no
  neighborhood-complex/Gale details on the page. Gap.
- (d) The elementary explicit colouring: CONFIRMED ABSENT (R135's
  colouring c(A) = min(min A, n−2k+2) stays own-derivation — it was
  verified directly in-round, so no dependency).
- (e) Johnson relation exact: J(n,k) adjacency = meet in (k−1)-set;
  "J(n,2) is the complement of K(n,2)"; both named for Selmer
  Johnson; jointly the Johnson scheme.

## 2. Dark state

- (a) Definition exact: "a state of an atom or molecule that cannot
  absorb (or emit) photons."
- (b) MECHANISM PRECISION (correction to my note's phrasing): the page
  does NOT say "destructive interference" — it says "quantum
  interference in a three-level system, when an atom is in a coherent
  superposition of two states." Same physics, different words — cite
  the page's phrasing.
- (c) Population-despite-dark exact: decay "will inevitably result in
  the system being 'trapped' coherently in that state … coherent
  population trapping."
- (d) Λ-system exact (|1⟩↔|3⟩, |2⟩↔|3⟩ dipole-allowed; the dark
  superposition immune to the fields).
- (e) EIT present as a see-also only; STIRAP CONFIRMED ABSENT.

## 3. Ramanujan graph

- (a) Definition exact: λ(G) ≤ 2√(d−1) for non-trivial eigenvalues.
- (b) ALON–BOPPANA exact (2√(d−1) asymptotically sharp).
- (c) LPS exact WITH a restriction my brief missed: p ≡ 1 (mod 4)
  required (Jacobi four-square generators; Cayley graphs of
  PGL₂/PSL₂(ℤ/q)); Margulis independent. BRUHAT–TITS TREE:
  CONFIRMED ABSENT from this page (standard in the literature, not
  sourceable here — own-knowledge flag stands for R137(b)).
- (d) IHARA/RH exact with attribution: "As observed by Toshikazu
  Sunada, a regular graph is Ramanujan if and only if its Ihara zeta
  function satisfies an analog of the Riemann hypothesis."
- (e) MSS bipartite existence (all d ≥ 3) and Friedman
  (random d-regular graphs weakly Ramanujan w.h.p.) both exact.

## 4. Ihara zeta function

- (a) Definition exact: Euler product over prime closed geodesics
  (backtrackless reduced closed walks), ζ_G(u) = Π_p (1−u^{L(p)})^{-1}.
- (b) IHARA'S FORMULA exact: ζ_G(u)^{-1} = (1−u²)^{r(G)−1}·
  det(I − Au + qu²I) for (q+1)-regular; Hashimoto edge-operator form
  ζ_G(u) = 1/det(I − Tu).
- (c) Graph-RH ⟺ Ramanujan exact — DOUBLY SOURCED (same statement +
  Sunada attribution on both pages independently).
- (d) History exact, full chain: Ihara 1960s, "discrete subgroups of
  the two-by-two p-adic special linear group"; Serre's Trees
  suggested the graph reinterpretation; Sunada 1985 executed it;
  Bass's determinant formula.
- (e) "Closely resembles the Selberg zeta function"; extended
  Riemann-zeta comparison absent beyond the RH-analogue itself.

## Scanner's flags

- Strongest: the doubly-sourced Ihara/Ramanujan equivalence; Ihara's
  formula + full attribution chain; the p-adic origin sentence (Ihara
  worked in OUR home — SL₂ over p-adic fields — sourced).
- Gaps carried: Bruhat–Tits absent from the Ramanujan page; STIRAP
  absent; Kneser proof machinery thin; elementary colouring absent
  (R135's own-derivation unaffected).
- Precisions: LPS needs p ≡ 1 mod 4; dark-state mechanism phrasing is
  "quantum interference … coherent superposition" (not verbatim
  "destructive"); Kneser conjecture dated 1956 by the page.
