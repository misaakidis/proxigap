# Novelty check: implicit-list-decoding / anchored-orbit claims vs super-resolution & Prony literature

Scanner report (task #65, 2026-07-29), transcribed by the orchestrator (the
scanner holds a read-only role and does not commit). NOTE for the reasoner
to adjudicate — nothing banked.

**Sources fetched and read in full (pdftotext extractions):**
- Josz–Lasserre–Mourrain, "Sparse polynomial interpolation: sparse
  recovery, super-resolution, or Prony?", arXiv:1708.06187v2 (**JLM**)
- Arnold–Giesbrecht–Roche, "Sparse interpolation over finite fields via
  low-order roots of unity", arXiv:1401.4744v2, ISSAC'14 (**AGR**)
- Abo Khamis–Gilbert–Ngo–Rudra, "Sparse Approximation, List Decoding, and
  Uncertainty Principles", arXiv:1404.5190v2 (**AGNR**)
- Candès–Fernandez-Granda arXiv:1203.5871 (**CFG**): read only THROUGH
  JLM's faithful restatement (JLM line 184) + secondary confirmation of
  the 2/f_c constant — primary not fetched this round.
- NOT reached: Ben-Or–Tiwari (STOC'88), Javadi–Monagan (PASCO'10) —
  characterized only via AGR's citations; flagged, not silently covered.

## Q1 — Exact recovery / list size for sparse polynomials over finite
fields with 2-power multiplicative structure

**Verdict: PARTIAL.** AGR is the Prony-over-finite-fields descendant, and
its core mechanism is our collapse mechanism: reduce exponents mod a small
prime; colliding exponents merge terms ("the terms of the good image
f mod (z^p − 1) remain distinct provided the exponents e_i are distinct
modulo p", ~line 176). **But their response to collisions is evasive, not
classificatory**: probabilistically search for "good" primes and CRT-combine
(lines 189–315); a bad prime is discarded. **Nowhere is the ambiguity class
of a colliding prime described, parametrized, or bounded** — the exact
thing our anchored classification does. No 2-power specialization anywhere
(primes drawn from [λ, 2λ], characteristic-agnostic). Classical
Ben-Or–Tiwari is the avoid-collisions-entirely regime; AGR is
route-around-collisions; **classify-the-collision-class is not in this
literature.**

## Q2 — Is d0(q) = 2q anticipated by the CFG min-separation constant?

**Verdict: NOT FOUND as a match.** The literature already contains the
dichotomy: the convex/geometric route needs a hard minimum-separation
constant (CFG 2/f_c; JLM Thm 3.5's C·E(ϕ_Γ), line 1135), while **the
algebraic Prony route needs no separation at all** (JLM abstract + line
335: exact recovery "with no geometric spacing condition"). Our d0(q) = 2q
sits on the algebraic side — but as a **worst-case-exact linear threshold**
(below it, blocks provably cannot be separated no matter how much data),
which has no analogue in either route: Prony's condition is
generic-position (distinct support points suffice), not an exact
threshold linear in the degree budget. **The specific quantitative form of
d0(q) = 2q — an exact, non-asymptotic separation limit from Newton
identities / vanishing-sum rigidity — appears absent from this
literature.**

## Q3 — Decoding lists via group orbit + anchored combinatorial
classification

**Verdict: NOT FOUND.** AGNR is the closest anyone comes ("the first
combinatorial results on the output list size") — but their results are
counting bounds (Thms 2.6/2.8/3.3/3.5/3.7; simplex-packing "list size
L < n", line 1580) and finiteness conditions (Props 4.1–4.9), **never a
structural classification of the list as a symmetry-group orbit plus a
finite anchoring datum.** The crystal-orbit + two-branch anchored law
framing looks novel relative to everything read.

## Q4 — Sparse-FFT lower bounds resembling crystal-fraction /
never-integral statements

**Verdict: PARTIAL.** AGNR constructs a structured code family with
exponential list size — **Kerdock codes** (lines 189–192): genuine
adjacent prior art for the qualitative phenomenon (structure → list-size
blowup), worth citing. But it is a constructed worst-case example, not a
structural theorem; **nothing resembling "the crystal fraction is never an
integer" (a divisibility obstruction forcing the dichotomy) exists
there.** General sparse-FFT Ω(k log(n/k)) bounds are sample-complexity
for unique recovery, not list combinatorics (held at low confidence —
search-level only).

## Net for the program

The two claims checked — (a) implicit O(n)-size description of
exponentially large lists via a group orbit + anchored two-branch law,
and (b) the exact separation limit d0(q) = 2q — survive this scan as
novel in framing and in quantitative form. Adjacent prior art to cite if
written up: AGR (the collision mechanism, treated evasively), AGNR
(combinatorial list-size program; Kerdock exponential example), JLM (the
algebraic-vs-geometric dichotomy our threshold refines).

## Honest access gaps

CFG primary, Ben-Or–Tiwari primary, Javadi–Monagan: not fetched this
round. All verdicts above grounded in quoted text from JLM/AGR/AGNR
extractions only.
