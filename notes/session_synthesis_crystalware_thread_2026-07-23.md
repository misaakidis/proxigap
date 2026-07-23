# Session synthesis — the crystalware / periodic-table / machine thread (2026-07-23)

*Connective tissue for THIS session's crystalware-side thread (distinct from the
parallel agent's C1-geometry synthesis, geometry_of_c1_and_physics_verdict.md,
which owns the C1-program vantage). Banked so the cross-thread context does not
evaporate. Everything below is committed elsewhere; this note is the map, plus two
things that live only here: the honest SDP-3 suspended-read state, and the
cross-thread confluence.*

## 1. What this thread built (paper-facing)

The session took "Crystalware" from a weak survey-shaped section to a drafted,
sourced, judged paper section, and settled the paper's spine:

- **Storyline ratified** (storyline_three_movements.md): Part I grows the crystal
  and proves where it melts (ends on C1); **Part II = "Holographic Machines"**
  (title DECIDED), object-first — the crystal computes → records are holograms →
  the BFLS/zkSNARK lineage → this is the Turing → the thing in nature; von Neumann's
  anatomy MOVES to Crystalware (part_two_object_first_restructure.md).
- **Crystalware crisped** to a design discipline (crystalware_organizing_principle.md,
  6-agent judged): card (specify) / chart (select) / stack (compose) priced by one
  ledger — the genuinely new element being the **proof-grade column** on the
  arithmetic crystal (chart law = reciprocity; card = kernel-checked; certify
  exchange rate = a theorem). "Measured / computed / proved" are three datasheet
  trust classes; the arithmetic crystal is the sole occupant of the third.
- **Section drafted**: tex/sections/32-crystalware.tex (+ main.tex wiring, 10 bib
  entries, per-subsection source comments). Subsection **"Information Crystal
  Periodicities"** (user-named). Academic register; grade discipline held
  (kernel-checked reserved for compiled Lean; NormPerRung is proof_wanted).

## 2. What this thread discovered (findings)

- **The periodic table IS the splitting chart** of the 2-power cyclotomic tower
  [VERIFIED] (periodic_table_meaning_and_lean.md): element = Frobenius/residue
  class, isotope = prime, abundance = Chebotarev(=Dirichlet), the fingerprint
  theorem the exact classifier. Exact where Mendeleev's was empirical because the
  periodic law is Artin reciprocity.
- **Industry mined the two noble columns** [VERIFIED]: every deployed FFT/FRI field
  is 2-adically close to a root of unity of Q_2 (there are exactly two, ±1) —
  BabyBear/KoalaBear/Goldilocks/Stark252 near +1 (ε=1), M31 near −1 (ε=3, circle);
  interior columns are ECFFT's market. The infinite chart is the triple
  (Z_2^×, Haar, torsion {±1}) (adelic_atlas_and_vertical_protocol.md), and FRI is a
  walk up its rows.
- **Exceptionality is a TWO-noble-column phenomenon** [MEASURED, judge-reproduced,
  this session's sharpest new result]: the census's "all exceptionals are p≡1 mod 32"
  was a construction artifact. The f=1 split family is {1217,1249,2113,2273,2657}
  (valuation p²); the f=2 circle family is **exactly {17,31,113}** (doubled valuation
  q⁴), closed exhaustively over the corrected ceiling window q≤1024 (32⁸=2⁴⁰, not the
  pre-existing 2³² slip). Symmetric picture: each noble column carries its own
  sporadic, height-confined anomaly family; the more valuation-rigid f=2 family sits
  at proportionally smaller primes. Feeds **C1-noble** (the deployment-sufficient
  restriction inherits anomalies on both sides).
- **Angle A survives** [MEASURED] (c1_next_moves_results.md): the heights-incidence
  sieve's φ(n) relaxation is present (ratio 16=φ(32)) but DEFANGED by the independent
  archimedean ceiling on the fixed resultant, and the small-prime swamp that killed
  avg_over_p_gcd does not recur (single norm is large-prime dominated). A legitimate
  density-0-EXISTENCE lemma shape — NOT a route to the missing log n, silent at the
  deployed prime.

## 3. SDP-3: the read is SUSPENDED, not concluded (lives only here)

Ranking item #1 (the parked degree-6 character-SDP decisive read) was resumed this
session and then STOPPED on user instruction mid-solve. Honest state
(experiments/sdp3_decisive_results.json, committed):

    p97_L1 8008  p17_L1 8008   (ceiling; vacuous — correct-relaxation floor)
    p97_L2 7137  p17_L2 6208   (death-blind: p97 drops LESS than p17)
    p97_L3 1990  p17_L3 None   (STOPPED before the control landed)

**p97_L3 = 1990 is the first sub-ceiling movement of the whole ladder** (0.25×
ceiling; 3.6× drop vs L2; status optimal_inaccurate, SCS reduced tolerance, well
beyond noise). The anchor-psd level-3 tightening does real work. **But there is NO
VERDICT**: the read was designed to be DIFFERENTIAL — p97 (gas-dead, Λ_max=3) vs
p17 (gas-alive, Λ_max=5) at the same level — and p17_L3 was never computed. The
driver's auto-summary line "positive signal: p97_L3 << p17_L3" compares against a
null and must NOT be read as the verdict. Two live interpretations remain open:

- p17_L3 stays high (near ceiling) ⇒ positivity SEES gas-death — the first
  arithmetic signal the SOS route has ever produced; escalate to the oracle bracket
  + n=32.
- p17_L3 drops comparably to ~2000 ⇒ level 3 is generic tightening, death-blind
  like level 2 — the last instantiable positivity channel closes pending oracle.

The checkpoint design makes this resumable at any time (`python3
experiments/run_sdp3_decisive.py`; skips the five banked cells, needs cvxpy — a
container restart wipes it). **This is the single most decisive cheap experiment
still standing on C1, left one solve short by design decision, not by result.**

## 4. Cross-thread confluence (lives only here)

The two session threads — crystalware/periodic-table (this one) and the C1 program
(parallel agent) — converged this session:

- **Angle A ↔ Missing Lemma X.** My heights-incidence sieve and the parallel agent's
  Lemma X audit both landed on the SAME object from opposite sides. The parallel
  agent proved Lemma X's impossibility-by-moments is now a TWO-SIDED WALL
  (lemma_x_strategy_audit.md: Swan_∞(F^{⊗2k}) = ½·4^k break-count lower bound
  MATCHING the QST upper bound, base exactly 4; C<4 CLOSED, not open) — i.e. the
  moment/tensor-power route provably cannot separate max from typical, and any C1
  proof must AVOID it (direct sup-norm / FKM amplification instead). My Angle A is
  a sup-norm-adjacent, cross-prime-incidence route — precisely the class the wall
  does not touch — but capped at density-0 existence. The honest frontier the
  parallel agent named (the κ=3 autocorrelation-sheaf conductor computation) and my
  Angle A are the two non-moment survivors.
- **The chart stratifies C1.** The periodic-table thread's C1-noble scoping
  (deployment needs only the two extreme columns) plus the f=2 discovery (both
  columns carry anomalies) gives the parallel agent's program a cleaner target
  shape: state C1 per column, prove the noble pair. f=1 remains the hard locus (T3:
  the missing log n IS the residue degree).
- **The BFI/Elliott-Halberstam sibling frame** (parallel agent, ff32958/e655150)
  and the **Haar-equidistribution reading** (this thread) are two views of the same
  "average over the prime ensemble past the edge" — C1 = self-averaging past the
  BV/EH edge = the max past the sieve saturation.

## 5. Honest state of C1 (as of this session's close)

OPEN, unchanged. Annealed [THM, Lean]; fixed-word slice [THM]; residual = the
moving cluster max_z, one factor log n. What MOVED this session: the moment route
is now a two-sided wall (foreclosed with a matching lower bound); the counterexample
side is structurally exhausted (middle-m NULL, deep-hole embedding, GFA no-glass);
the exceptional families are measured on BOTH noble columns; Angle A survives as a
density-0 existence lemma; the SDP-3 decisive read is one solve from a verdict. The
live routes: SDP-3 (suspended, resumable), big-monodromy Layer-2 joint half (the √p
wall), the κ=3 autocorrelation-sheaf conductor (named tractable frontier), Angle A
(density-0 only). No route is proven; the program is proof-side-heavy and correctly
so.

## Provenance
This thread's session commits: periodic-table/meaning/adelic notes; the four paper
design notes; crystalware section draft + annotations; the f=2 discovery + Angle A
execution (workflow wf_2a690104-61b, judge-approved); the SDP-3 resume/stop trail.
Cross-references to the parallel agent's files are pointers only — that agent owns
lemma_x_strategy_audit.md, geometry_of_c1_and_physics_verdict.md, and the BFI/EH
sibling notes.
