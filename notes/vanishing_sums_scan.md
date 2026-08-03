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

## Flags

- Strongest: the 9605216 identification with primary cache
  verification and the W_p(m)-larger divergence sentence; the Mann
  disambiguation.
- The two facts to keep distinct downstream: Wikipedia-absent
  (total) vs literature-genuinely-subtle (the mod-p case is a real
  structural divergence, not an unstudied gap).
- Pending: the cache-read addendum with Theorems 1.1/1.3 verbatim,
  the 2-power case, and any lifting criterion.
