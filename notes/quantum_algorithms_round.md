# Quantum algorithms on the crystal — the QFT is native, Grover
# is the refutation lane, and the cusp survives

Orchestrator note (2026-08-04, user: quantum-algorithm page + "how
do they fit the crystal parts and model?"). Feeds R234 (after the
scan lands at notes/quantum_algorithms_scan.md, and after R233).
The organizing fact: the crystal's own transform IS the QFT over
ℤ/2^v, so the QFT-based algorithms run ON the crystal's native
operation — while the SEARCH algorithms land on the prize walls.
Consult duties: R185 (Shor's QFT = the crystal's transform; the
cusp survives, the interior dies — the load-bearing consult),
R35 (the banked Shor round), R124 (THE FPRAS INVERSION — the
refutation lane; the load-bearing fence for Grover), R181/R179
(computation on the configuration, angular; the two clocks),
R74/R92/R127 (complexity; decidable-but-TOWER), R137 (the tree —
quantum walk), R215 (commensurability; integer spectrum — phase
estimation), R119 (Q diagonal, integer eigenvalues), R144 (Petz),
R220/R233 (observer = decoder — in flight), R167 (parts map),
R21 (empty bulk). Not banked. [OK] = own-knowledge until the scan
lands.

## 1. THE PARTS ROUTING (where quantum algorithms live)

Quantum algorithms are COMPUTATIONS, and computation sits on the
CONFIGURATION along the ANGULAR axis (R181's machine clock; R179's
automata). So every quantum-algorithm placement routes to the
computation/observer parts, and the transform they use routes to
the DUAL/spectral face. The four flagship families split cleanly
by which crystal operation they invoke:

## 2. THE QFT FAMILY — NATIVE (Shor, phase estimation, HSP)

- THE QFT IS THE CRYSTAL'S OWN TRANSFORM: the quantum Fourier
  transform over ℤ/2^v is the Pontryagin/Fourier pairing that
  plays the metric's role (R43/R44/R193) — and R185 banked
  exactly this (Shor's QFT over ℤ/2^v IS the crystal's transform).
  So QFT-based algorithms are not analogies; they run on the
  crystal's native spectral map. Re-cite R185, do not re-derive.
- SHOR = PERIOD-FINDING = the crystal's own structure. Shor finds
  the hidden period of a function via the QFT; the crystal's
  hidden periods ARE its subgroup tower (μ_d ⊂ μ_n — the combs).
  Candidate: **the crystal's tower is the abelian
  hidden-subgroup-problem structure, and the fold is its sieve —
  each fold reveals one more level of the subgroup lattice.** The
  HSP over abelian groups is solved BY the QFT [scan-verify the
  HSP framing]; the crystal is the ℤ/2^v instance, its most
  native case. Type against R35's banked Shor round.
- PHASE ESTIMATION IS TRIVIAL/EXACT HERE — a clean new placement:
  phase estimation reads the eigenphases of a unitary, and its
  cost is the Diophantine approximation of an irrational phase.
  The crystal's Q is DIAGONAL with INTEGER eigenvalues (R119),
  so its phases are commensurable (R215) — **phase estimation on
  the crystal is exact and needs no error budget, because the
  spectrum is integer; the algorithm's hard step (approximating
  an irrational phase) is vacuous exactly as Poincaré recurrence
  was (R215).** A stitch to the commensurability round; bank if
  it types.

## 3. GROVER / AMPLITUDE AMPLIFICATION — THE REFUTATION LANE
##    (prize-adjacent, maximally fenced)

Grover searches an unstructured space for a marked state in √N
queries via amplitude amplification (rotation in a 2D subspace
[OK]). The crystal has a natural oracle: the BAND CHECK marks
colliding pairs. So "Grover over configurations with the band as
oracle" is a quantum SEARCH FOR SPORADIC COLLISIONS — and that is
the SAMPLING/search route, which R124 banked as THE REFUTATION
LANE: a fast sampler/finder for collisions would decide harith,
and PROVING it works would DISPROVE harith (rapid-mixing-plus-
concentration ⟹ not-harith). **Candidate, counting law
NON-NEGOTIABLE: quantum search for a sporadic is the FPRAS
inversion in quantum costume — a quantum algorithm that found
sporadics quadratically faster would bear on the prize in exactly
the direction R124 identified: its success is a refutation, not a
proof.** ZERO BITS; this is a re-description of the sampling wall
in Grover vocabulary, and it must cite R124's exact inversion.
The honest content: Grover gives √N over N, but the prize regime
has the count crashing to ZERO (R112) — Grover's speedup is over
the SIZE of the search space, not the SPARSITY of solutions, so
it does not even touch the condensation that IS the difficulty
(a √N speedup on a space whose solution count is 0 finds nothing
faster). Bank the placement AS the wall re-described; no route.

## 4. ABSENT-WITH-REASON AND THE DEPLOYED STAKE

- QUANTUM WALK: the fold is the crystal's natural walk on the
  tree (R137), BUT it is CO-ISOMETRIC and absorbing (R119/R229),
  not unitary — so it is NOT a unitary quantum walk.
  Absent-with-reason: the crystal's own dynamics is a classical
  irreversible walk, not a quantum one; a unitary quantum walk
  would be an ADDED structure (the layer), not the fold.
- HHL / linear systems, Simon, Deutsch–Jozsa [scan]: place by
  whether they invoke the QFT (native family) or an oracle
  (search family) or neither; Simon's is abelian-HSP (native);
  triage on the scan's actual list.
- THE DEPLOYED STAKE — the honest "quantum computer vs the
  crystal" answer, R185 re-cited: **Shor kills the INTERIOR
  (factoring, discrete log — the curve/RSA crypto that needs
  Frobenius freedom) but the CUSP survives (STARK/hash/FRI is
  transparent, nothing to factor) — because the crystal's own
  transform being the quantum weapon means the transparent object
  was never keeping the secret Shor breaks.** This is the
  misfit-registry's scalable-QC row seen from the algorithm side:
  the model soft-doubts scalable QC, but IF it scales, the cusp
  is exactly the part that doesn't care. Two-row; the registry
  cross-reference, not a new claim.

## For R234 (after the scan + R233)

(a) CONSULT the scan; resolve [OK]s (esp. the HSP framing and
whether the page states QFT-over-cyclic-groups). (b) BANK §2's
native family: the QFT = crystal transform (R185 re-cited); the
tower = abelian HSP with the fold as sieve (type vs R35); phase
estimation exact/vacuous via integer spectrum (stitch to R215 —
verify the eigenvalue integrality via R119). (c) ADJUDICATE §3
as the refutation-lane re-description: Grover-for-sporadics = the
FPRAS inversion in quantum costume (R124's exact inversion
cited); the sparsity-vs-size point (Grover speeds the space size,
not the solution sparsity — the count is 0, R112); ZERO BITS,
counting law loud, no route. (d) BANK §4: quantum walk
absent-with-reason (co-isometric fold); the deployed stake (Shor
kills the interior, the cusp survives — R185 re-cited, misfit-
registry cross-ref); triage HHL/Simon/DJ on the scan's list.
(e) Fences: counting law LOUD on §3; two-row on the deployed
stake; the type discipline; nothing feeds BIT-GAIN; append-only
§R234; corpus tools only, lint 0 count-gated; explicit
pathspecs; standard trailer.
