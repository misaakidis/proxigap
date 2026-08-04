# Scan: Tate-curve component groups + function-field BSD

Scanner two-item follow-up (2026-08-04; delivered read-only,
transcribed by the orchestrator). Resolves R190's two [OK]
fences to the degree stated — the scanner's own flags preserved.

## 1. Tate-curve component groups — RESOLVED in substance, NOT
##    primary-verified verbatim

- Access: Silverman PDF fetch failed (connection error); all
  content secondary (Cremona's component-groups paper, Sage's
  Tate-parametrization docs, both citing Silverman as canonical).
- CONFIRMED (secondary): the component group E(K)/E₀(K) is
  finite, CYCLIC for multiplicative reduction (split and
  non-split), order ≤ 4 for additive. Split case via Tate's
  parametrization (quoted): "If an elliptic curve E has split
  multiplicative reduction at p, there is q ∈ ℚ_p^× with
  v(q) > 0 such that E(ℚ_p) ≅ ℚ_p^×/q^ℤ. The subgroup of points
  with nonsingular reduction is E(ℚ_p)⁰ ≅ ℤ_p^×…" — whence the
  component group is ℤ/v_p(q_E)ℤ, order v_p(q_E) = −v_p(j).
  FLAGGED: that last order sentence is the scanner's own
  synthesis of the quoted mechanism, an inference, not a
  retrieved verbatim quote.
- NOT CONFIRMED this round: the Tamagawa-number-equals-order
  sentence as a direct quote (standard — c_p is defined as the
  component-group order — but unquoted); the exact NON-SPLIT
  order formula (only "splits over a quadratic extension"
  confirmed). Genuine gaps, honestly reported.
- Bibliography: Silverman GTM 106 vs GTM 151 (Advanced Topics,
  ch. V Tate curves) — which volume carries the exact theorem
  UNCONFIRMED (neither fetched).

## 2. Function-field BSD — RESOLVED (secondary), with the
##    unconditional/conditional split exact

- Bibliography CONFIRMED by direct location: Tate, "On the
  conjectures of Birch and Swinnerton-Dyer and a geometric
  analog," Séminaire Bourbaki 9 (1964–66), Exp. 306, 415–440
  (numdam SB_1964-1966__9__415_0); Milne, "On a conjecture of
  Artin and Tate," Annals of Math. 1975 (jmilne.org PDF
  located). Neither read in full this round — statements below
  are careful-expository-secondary (Ji, Rosengarten notes).
- UNCONDITIONAL: rank E(K) ≤ ord_{s=1} L(E,s) over function
  fields.
- CONDITIONAL-AS-THEOREM (the iff itself is unconditional):
  equality holds IFF Ш is finite (equivalently: some ℓ-primary
  part finite).
- THE FOUR-WAY CIRCLE (quoted): "the following are equivalent:
  the Tate conjecture holds for divisors on the surface; the
  Brauer group is finite; the Tate-Shafarevich group of the
  Jacobian is finite; and the Birch-Swinnerton-Dyer conjecture
  holds for the Jacobian." All four equivalences proven; none
  of the four unconditionally known in general.
- Milne 1975 specifically: Tate conjecture ⟹ Brauer finiteness
  + the Artin–Tate order formula.

## Summary lines

1. Tate components: RESOLVED-in-substance, primary-verbatim
   PENDING (Silverman unfetchable this round; non-split order
   formula and the c_p quote are the named gaps).
2. Function-field BSD: RESOLVED (secondary; both primaries
   bibliographically located); rank inequality unconditional;
   equality iff Ш finite; the Artin–Tate four-way circle exact.
