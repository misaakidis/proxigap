# Vanishing sums of roots of unity / Mann / mod-p — scan

Scanner report (feeds R159, 2026-08-03), transcribed by the
orchestrator. Wikipedia + search + the scanner's prior-session
primary cache. Not banked. A cache-read follow-up for the key
paper's theorem statements is in flight; addendum will follow.

## 1. Wikipedia: TOTAL ABSENCE of the topic

- "Vanishing sum of roots of unity": no page (HTTP 404).
- "Root of unity" fallback: Lam–Leung ABSENT; 2-power/antipodal
  characterization ABSENT; Conway–Jones ABSENT; finite-field
  vanishing sums ABSENT (the page's nonzero-characteristic material
  does not reach vanishing sums); named references ABSENT.
- Verdict: Wikipedia does not carry this material anywhere reachable
  — the route's classical ingredients are literature-only.

## 2. Mann disambiguation — a mis-citation prevented

Wikipedia's "Mann's theorem" is the WRONG Mann: Schnirelmann-density
(1942, additive combinatorics), not H.B. Mann's 1965 "On linear
relations between roots of unity" (Mathematika 12). Year mismatch
corroborates. The 1965 theorem is Wikipedia-absent entirely. Cite
the Mathematika paper directly if the bound is ever used.

## 3. THE KEY FINDING: the mod-p Lam–Leung EXISTS — by Lam–Leung

- **arXiv:math/9605216, "On vanishing sums of m-th roots of unity in
  finite fields" — Lam and Leung themselves.** PRIMARY-verified in
  the scanner's prior-session cache (not a fresh fetch): the paper
  states a genuine mod-p analogue (Theorem 1.1, sharper Theorem 1.3)
  with the explicit structural divergence: "Contrary to the
  characteristic 0 case, the set W_p(m) may be larger" — the
  achievable vanishing-sum weights STRICTLY GROW in characteristic
  p; and the paper notes classifying minimal vanishing sums "is
  difficult (both in characteristic 0 and in characteristic p)."
- Reading for the route (orchestrator, pending the theorem-statement
  addendum): W_p(m) ⊋ W(m) is the classical name of the SPORADIC
  SECTOR'S EXISTENCE — the p-dependent vanishing sums that do not
  lift are exactly what harith says are absent/bounded at the
  knife-edge. The route's "mod-p Lam–Leung uniform over the tower"
  is not a coinage: the mod-p Lam–Leung is a real theorem pair, and
  the missing lemma sits in its refinement (WHICH weights, at WHICH
  p, on 2-power m, across 13 levels).
- Secondary (search-level) Lam–Leung char-0 statement transcribed:
  N = Πp_j^{α_j}; a vanishing sum of k N-th roots forces
  k = Σa_j·p_j, a_j ∈ ℕ; in particular k ≥ min p_j.

## 4. Other named references (IDs only, not fetched)

arXiv:2202.07555 (Favard length / self-similar products);
arXiv:1503.07281 (power sums of roots of unity); arXiv:math/9511209
(vanishing sums); arXiv:1407.6548 (adjacent, sequences/matrices).
Myerson and Konyagin–Lev did NOT surface by name this pass (their
absence from this search is noted, not evidence of nonexistence).

## ADDENDUM: 9605216's theorems verbatim (cache-read, primary)

- SETUP: weight = the number of summands; W(m) = char-0 weight set;
  W_p(m) = weights of vanishing sums of m-th roots in F̄_p; WLOG
  gcd(p,m) = 1 (x^m = 1 iff x^{m'} = 1 for the prime-to-p part).
- **Theorem 1.1 (char 0, from [LL])**: "For any natural number m with
  prime factorization p₁^a₁⋯p_r^a_r, the weight set W(m) is exactly
  given by ℕp₁+⋯+ℕp_r."
- **Theorem 1.3**: "Let K = F_{p^k} and d = (p^k−1)/m … assume m ≠ 1,
  (m,k) ≠ (2,1). Then, whenever n > d, the equation x₁^d+⋯+xₙ^d = 0
  has a 'good' solution in K. In other words, W_p(m) contains all
  integers ≥ d+1."
- EXCESS: p ∈ W_p(m) trivially (p·1 = 0); beyond that, the paper's
  own words: "we are left with no viable conjecture on the structure
  of the weight set W_p(m) in characteristic p." Example 2.1
  (p=11, m=5): weight 3 < min(5,11) appears — divergence in BOTH
  directions, not just extra weights.
- **Theorem 2.6** (the one clean case): m = ℓ^a, Φ_m IRREDUCIBLE mod
  p ⟹ W_p(m) = ℕp + ℕℓ. Irreducibility ⟺ p generates (ℤ/m)^× ⟺
  ord_m(p) = φ(m).
- 2-POWER CASE: no dedicated theorem; no "antipodal" language
  (CONFIRMED ABSENT); m = 2 handled by parity (±1 pairing — the
  antipodal mechanism in spirit, base case only); Example 2.2
  (p=5, m=4): W₅(2) = {0,2}∪[4,∞) but W₅(4) = {0}∪[2,∞) — 2-power
  weight sets genuinely change with the exponent.
- LIFTING CRITERION: CONFIRMED ABSENT as a general theorem (one
  narrow "reduction mod p" technical step only — flagged so it is
  not mistaken for a hit).
- METHOD: additive number theory / C1-field arguments (explicitly
  preferred over algebro-geometric and Gauss/Jacobi-sum methods,
  which "do not seem to give enough information if q is small in
  comparison to d"); Theorem 2.6 by field-degree/linear-independence.

## THE REGIME CALIBRATION (orchestrator, for R159 — the addendum's
## consequence)

The crystal sits at the OPPOSITE EXTREME from the paper's one clean
case, and BELOW its general theorem's reach:
- Admissibility gives m = 2^v | p−1, i.e. p ≡ 1 mod m: Φ_m SPLITS
  COMPLETELY mod p — ord_m(p) = 1, maximally far from Theorem 2.6's
  irreducible case (ord = φ(m)).
- Theorem 1.3's floor is d = (p−1)/m ~ 2^236 at the knife-edge;
  harith's weights (t ~ 2^12) are ASTRONOMICALLY sub-d — the theorem
  is vacuous in our regime.
So the missing lemma lives exactly where the classical literature
declared itself conjecture-less in 1996: sub-d weights at fully
split p, on 2-power m — with the crystal supplying precisely the
structure the general problem lacks (the q simultaneous rows, the
tower, the knife-edge tuning). Positioning sentence for R159: **the
13-row lemma is a structured special case of a problem Lam–Leung
left without a viable conjecture — the prize's difficulty has a
1996 pedigree, and its extra hypotheses are the only levers the
general problem does not have.**

## Flags

- Strongest: the 9605216 identification with primary cache
  verification and the W_p(m)-larger divergence sentence; the Mann
  disambiguation.
- The two facts to keep distinct downstream: Wikipedia-absent
  (total) vs literature-genuinely-subtle (the mod-p case is a real
  structural divergence, not an unstudied gap).
- Pending: the cache-read addendum with Theorems 1.1/1.3 verbatim,
  the 2-power case, and any lifting criterion.
