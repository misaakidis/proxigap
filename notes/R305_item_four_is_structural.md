# R305 — item (4)'s failure is STRUCTURAL, and item (7)'s falsifier is unreachable

Brief: `notes/BRIEF_R305_item_four.md`, committed at f7c347f **before** the round.
Experiment: `experiments/r305_item_four.py` (+ `_out.txt`).

## PART ONE — the row's grade (a) is false; the failure is structural

**The deficit is an identity, proved not tabulated.** φ(n) = n/2 for n = 2^v, so the knife edge
q·log₂|F| = n gives LHS = (q/2)log₂|F| = n/2 = φ(n) **exactly**, while RHS = φ(n)(1+½log₂t).
Hence **deficit = 1 + ½log₂t for every t, identically.** The coordinator's five values
(1.5000, 6.5004, 7.5000, 10.0000, 10.4943) re-derived and confirmed, all five.

**The deficit IS an attained bound, so it is not slack.** 1 + ½log₂t = log₂(2√t) — R281's
archimedean bound per conjugate, which **R301 measured attained exactly** at 2²⁴, 2⁴⁸, 2⁹⁶, 2¹⁹²
with R282e's independent {1,2,3,7} predicting it. A shortfall equal to an attained bound is not
quantitative slack.

**Item (4) IS route S** — `orbit_rigid_of_mult_of_norm_lt` with both hypotheses discharged
(hmult from item (3), hsize from the archimedean half). So item (4)'s "factor 10" and R302's
"factor 721 in GM" are **one quantity in two units**: 10.4943 bits per conjugate = 2^9.4943 = 721.2
in GM. **This corrects my own R304 register**, which called item (4) "the only genuine sufficient
condition in either route" — it is genuine, and it is *route S's*, already adjudicated dead at the
prize by R302. Not a third route.

**And the knife edge is not a coincidence — q is DEFINED as n/log₂|F|.** Three rows settle it:
`PROVENANCE.THE.KNIFE.EDGE.IS.A.PARAMETER.IDENTITY` (MEASURED) — *"an identity in the PARAMETERS"*;
`THREE.HALVES.ARE.D0.EQUALS.2Q` (THM) — *"q = n/log2 p = 2^12 is FORCED"*;
`UNIVERSALITY.NO.COMPLEXITY.FLOOR` (THM) — *"the prize's **defining** knife-edge relation"*.
So the criterion reduces to 1 ≥ 1+½log₂t **across the whole prize family, for every (n,|F|)** —
strictly stronger than the brief's pre-registered "the prize's own parameters sit exactly on the
knife edge". They do not merely sit there; **they are put there by the definition of q.**

### Three defects in the row, recorded as defects

1. **`WHY_CLOSED` misstates the failure mode.** It should read: *gate adjudicated UNGATED; failure
   is **STRUCTURAL** — at the defining knife edge q·log₂|F| = n the criterion reduces to
   1 ≥ 1 + ½log₂t, impossible for t ≥ 2, and the deficit equals an **attained** archimedean bound
   so no technique reduces it.* The sentence "the first route in the program whose failure is a
   QUANTITATIVE SHORTFALL rather than a structural impossibility" is **false**.
2. **"IMPOSSIBLE FOR ANY t ≥ 1" is false at t = 1**, where it holds with equality. Correct form:
   **t ≥ 2**. Not load-bearing (the prize has t = 520192) but it is inside a THM.
3. **The `form` field needs ceil(q/2).** Item (3) says q/2 "is exactly the number of odd rows", and
   #odd r ∈ [1,q] = ceil(q/2). The row's printed table reproduces **exactly** under ceil(q/2) and
   **under the literal q/2 three of its own five cells do not fire** — (32,8) q=5, (32,16) q=7,
   (64,8) q=11.

## PART TWO — item (7) run, and its falsifier shown unreachable

### The vacuity theorem (derived here)

If the criterion fires then q·log₂p ≥ n(1+½log₂t), while log₂M ≤ 2n·H(t/n). Hence

> **log₂E ≤ n[2H(t/n) − 1 − ½log₂t]**, negative for every t ≥ 4.

**My own error in this derivation, caught by my own numbers.** The step uses q/2 but firing is
under ceil(q/2), and all five cells have odd q — the exact slip I had just flagged in the row. I
noticed because log₂E at (32,8) came out **above** my own bound (−25.11 against −28.08), which is
impossible if the derivation is right. Repaired: for odd q add log₂p. Conclusion unchanged.

| cell | log₂ M | q·log₂p | log₂ E | bound | valid |
|---|---|---|---|---|---|
| (32,4) q=5 | 29.46 | 67.93 | **−38.47** | −15.62 | ✓ |
| (32,8) q=5 | 42.81 | 67.93 | **−25.11** | −14.49 | ✓ |
| (32,16) q=7 | 29.16 | 95.10 | **−65.93** | −18.41 | ✓ |
| (64,8) q=11 | 62.45 | 149.44 | **−86.99** | −76.83 | ✓ |
| (64,16) q=15 | 89.83 | 203.78 | **−113.94** | −74.57 | ✓ |

**The criterion fires only where the first moment already gives zero.** So item (7)'s *"a nonzero
sporadic count refutes the criterion outright"* is **structurally unreachable** — not by an
accident of these five cells but by a theorem following from the criterion's own inequality.

*Analogy named and fenced, not composed:* same **shape** as the relaxation barrier at
R300-addendum/R303 ("non-vacuous exactly when the first moment already suffices"), but a
**different mechanism** — that row is containment certificates and lattice point counts, this is an
archimedean height against a multiplicity. Two routes failing the same way is worth recording; the
composition is **not** made.

### The runs — three of five exhaustive, with a positive control

**Positive control first** (same code, cells where E ≫ 1): (32,4) q=2 p=97 → **39,228 colliding
disjoint pairs, 39,152 non-block**; (32,4) q=1 p=97 → 200,001+. **The machinery finds collisions
when they exist.**

| cell | method | subsets / patterns | band-colliding pairs | **non-block** |
|---|---|---|---|---|
| (32,4) q=5 | exhaustive syndrome table | 35,960 = C(32,4) | 0 | **0** |
| (32,8) q=5 | exhaustive, numpy | 10,518,300 = C(32,8) | **3** | **0** |
| (32,16) q=7 | exhaustive meet-in-the-middle | 2×65,536 half-patterns | **6** | **0** |
| (64,8) q=11 | **not searchable** — 2^44.4 half-patterns | — | — | — |
| (64,16) q=15 | **not searchable** — 2^50.7 half-patterns | — | — | — |

**ZERO NON-BLOCK COLLISIONS. The criterion holds where it fires.** And the check is **not vacuous
at two of the three cells**: band collisions **do** exist there (3 and 6), and **every one is a
block** — exactly what the criterion predicts. That is a real, discriminating confirmation on a
non-empty population, which is more than the brief hoped for and more than section 5 alone would
license.

At (32,16), t = 16 and 2t = n, so every coordinate is nonzero and c ∈ {±1}³² with 16 of each — the
pair condition factorises exactly over two halves of 16, making the cell **exhaustively** searchable
at 2×65,536 rather than C(32,16) = 601M.

Cells 4 and 5 are not merely infeasible but **pointless** to sample: log₂E = −87.0 and −113.9, so a
random search needs 2^87 and 2^114 samples to expect one hit. Reporting a sampled zero there would
be exactly the vacuous pass the brief warned against.

## The three smaller items

1. **"Third appearance" — CONSISTENT, UNVERIFIED, not a defect.** 31 ledger rows mention the knife
   edge; I did not date them all. But `UNIVERSALITY.NO.COMPLEXITY.FLOOR` independently writes *"its
   **fifth** appearance"*, so the corpus maintains a running count and "third" is consistent with it.
   **The sweep's real payoff was item 1 of Part One** — it is what established that q is *defined* as
   n/log₂|F|.
2. **Item (6)'s falsifier is NOT a vacuous pass.** It tests item (3)'s *multiplicity* claim
   (v_ℓ(N) ≥ #odd rows), not item (4)'s criterion, on **105 testable instances with N ≠ 0** and zero
   violations. Non-empty population, non-trivial prediction. "Survives without firing" is the row
   correctly noting that a *different* statement is unsatisfied there. **The contrast with item (7)
   is instructive: item (6) tests the ingredient where collisions exist; item (7) tests the
   conclusion where they cannot.**
3. **The NULL field is CONFIRMED and now explained.** "Explains none of the 89 witnesses" is a
   **corollary of the vacuity theorem**: witnesses are collisions that exist, so they live where the
   expectation is not below 1, so the criterion cannot fire there. It would remain true at every cell
   anyone ever sweeps — not an accident of which cells were swept.

## Registers

- **What survives:** item (4) is a real theorem and it holds where it fires, now on a non-empty
  tested population. Nothing here retracts R301's, R302's or R304's results.
- **What is closed:** item (4) as a prize route. It is route S, structurally dead at the defining
  knife edge, for the whole family. **All three routes the program has had are now closed at the
  prize** — S (R302), D (R304), and item (4) = S again (here).
- **What I did not do:** search cells 4 and 5, for the reason given. And I did not mint a rule for
  "a forward prediction whose falsifier is unreachable"; it is one instance and R293's screening rule
  already covers the neighbouring ground.
