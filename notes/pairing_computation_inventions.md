# The Weil pairing on the sporadics, computation's seat, and the
# invention round

Orchestrator note (2026-08-03, user: "what does the weil pairing
reveal about the sporadic sector? where does computation fit in our
model? on the configuration? … what cryptographic techniques can we
invent, for hashing, commitments, encryption, proofs, compression,
error correction, machine learning"). Feeds R181 (§1–§2) and R182
(§3), after R180. [OK] = own-knowledge until scanned; PARAPHRASE =
verify against banked text. Not banked.

## 1. What the Weil pairing reveals about the sporadic sector

- THE RATIONALITY CONSTRAINT, first: the pairing is bilinear,
  alternating, non-degenerate, Galois-equivariant, valued in μ_m
  [OK]. Its classical corollary: full m-torsion rational forces
  μ_m ⊂ 𝔽_p, i.e. m | p−1 [OK]. **Admissibility p ≡ 1 (mod n) is
  exactly the pairing's necessary condition for full n-level
  structure to exist over 𝔽_p.** The crystal's defining congruence
  is the arithmetic receipt of the interior's level structure.
- AND THIS EXPLAINS THE CURVE FILM'S STEP (2477fcc): depth ≥ 2
  needs deeper rational 2-power torsion, which the pairing
  constraint permits only when μ_4 ⊂ 𝔽_p, i.e. p ≡ 1 mod 4 —
  the film's measured step at v₂ = 1 vs v₂ ≥ 2. And because the
  pairing gives a NECESSARY condition only, no gradient beyond
  the step is promised — matching the film's deconfounded null
  (depth tracks size as well as v₂ inside p ≡ 1 mod 4).
  **Adjudicate: the pairing is the mechanism of the film's step,
  and the absence of a gradient is its predicted shadow.**
- THE INHERITANCE CLAIM (the reveal about sporadics proper): a
  sporadic is a mod-p-only relation among the crystal's roots of
  unity. Via the pairing, every fully-leveled curve's torsion
  pairs INTO those same roots — so **a single sporadic coincidence
  in the crystal is inherited as a coincidence of pairing values
  on EVERY curve with full level structure: the sporadic sector is
  not the cusp's private pathology; the pairing broadcasts it to
  the entire interior.** Lens, counting law explicit — zero bits;
  but it re-types the sporadics from "defect of one object" to
  "field-level fact seen by all objects," which is a real
  re-typing to adjudicate.
- THE HONEST EXPECTATION, pre-registered: the pairing itself is an
  identity-type/bilinear object — by the banked totals/split
  diagnostic (R126, verbatim in the ledger: "AN INDEX IS A TOTAL")
  expect the pairing to be BLIND to the split (which pairs
  collide). The round should test the expectation and bank the
  verdict either way; if the pairing DID see the split it would be
  the first counterexample to the 5-for-5 diagnostic — report
  loudly if so.

## 2. Where computation sits: the ANGULAR clock

The model has two motions: rotation x ↦ gx around the circle (the
translation part of AGL) and the fold down the tower. STARK VMs
answer the user's question concretely: an execution trace lays
machine time along the DOMAIN — step i at domain point g^i;
transition constraints relate x and gx; boundary constraints pin
endpoints [OK, and this is deployed practice]. So:
- **Computation fits ON the configuration, laid along the ANGULAR
  direction: machine time is rotation. Verification is the RADIAL
  direction: proof time is the fold.** Two clocks, orthogonal —
  the VM ticks around the circle; the verifier ticks down the
  tower. A STARK is precisely the compilation of an angular
  process into a radial certificate.
- CONSULT-BACKWARDS DUTIES: R39 banked the AIR link (PARAPHRASE:
  "computation on the surface of the machine" — pull verbatim);
  R29 banked UTM/holographic machines + no-complexity-floor
  (PARAPHRASE); R147's split theorem placed the fold as time —
  the two-clocks claim must be phrased so radial time keeps the
  R147 identity and angular "machine time" is a DIFFERENT, named
  clock (do not overload "time"; the R174 angle-vs-label edge is
  the precedent for keeping the two motions apart).
- The R179 brief's safety-automaton reading composes: the machine
  runs angularly; the band checks its trace radially, level by
  level.

## 3. The invention round: seven techniques, each with a verdict
##    line to earn (invent / route / absent-with-reason)

1. HASHING — THE PROXIMITY HASH: h(M) = the band-window syndrome
   vector. Collisions = vanishing differences = THE PAIR SPACE;
   at knife-edge parameters a collision is a sporadic-or-block
   pair. **A hash family whose collision structure IS the prize
   object.** Adjudicate honestly: linearity makes unkeyed
   syndrome-hashing trivially collidable in general; the
   interesting statement is at the knife-edge (I(0) > 0, pairs
   exist but are they FINDABLE?) — relate to the walls, do not
   claim hardness; SIS-shaped comparison (the scanner's SIS note
   exists — consult) and the counting law throughout.
2. COMMITMENTS — PROGRESSIVE-PRECISION COMMITMENTS: commit once;
   open coarse-to-fine by revealing fold-layers; cross-level
   binding is the marker-row identity (R159's banked coordinate
   change); the ledger prices what each level withholds
   (ACCESSIBLE + LEDGER, R157). Gradual disclosure with exact
   per-level information accounting — the accounting theorems
   already exist and are the novelty.
3. ENCRYPTION — ABSENT-WITH-REASON, and the reason is a law worth
   banking: the crystal's groups are 2-SMOOTH, so its discrete
   logs are easy (Pohlig–Hellman-shaped [OK]) — the SAME
   smoothness that makes the tower computable makes it unable to
   keep secrets. **The cusp proves; the interior hides. STARKs are
   transparent and curve crypto is secret-bearing for one shared
   reason: secrets need Frobenius freedom (a_p), and the crystal
   traded its Frobenius freedom for exactness** (isogenies note
   §6). Division-of-labor law; adjudicate as the section's
   centerpiece.
4. PROOFS — two candidates: (i) PROOF-OF-ERASURE: the fold is a
   measured erasure channel with public accounting (Landauer rows,
   R142; the ledger) — a receipt that data was folded away k
   levels, with the erased content unrecoverable-by-theorem
   (R144's 2^{−B} fidelity), not by policy. Adjudicate what is
   actually provable vs what "deletion" over-promises. (ii) the
   two-clocks composition from §2 as the design pattern proofs
   already use (route, not invention).
5. COMPRESSION — RATE–DISTORTION WITH RECEIPTS: compress by k
   folds; the distortion is not estimated but CERTIFIED (fidelity
   exactly 2^{−B}; Petz = the optimal Bayesian decompressor,
   R144). Multi-resolution compression whose loss statement is a
   theorem. Adjudicate the honest scope (what class of data; the
   {0,1}-type caveat R159 recorded).
6. ERROR CORRECTION — GRADED-SIGNIFICANCE CODING: map significant
   content to deep shells (low v₂-frequency classes) so it
   survives k folds; the shell partition = a significance
   ordering; extinct-shell/dark-multipole phenomenology = the
   erasure pattern already measured (R158). Progressive/unequal
   protection native to the tower. Route + small invention;
   adjudicate against existing multi-resolution coding [OK names
   fenced].
7. MACHINE LEARNING — mostly a verdict: learning's flesh is
   NONLINEAR, and the layer is unopened — **deep learning joins
   THE LAYER'S DEBTS row** (R175's consolidation — everything
   nonlinear: oscillation baselines, −5/3, strong-force flesh, GW
   propagation, now activations). What IS native: the tower as a
   linear multiresolution feature hierarchy; ultrametric/tree
   methods as the natural learners on crystal-shaped data;
   verifiable inference (zkML) routes to the NP/succinct part.
   One register-only invention: the budget/rate meter as a
   generalization-accounting device — register, do not run.

## For R181 (after R180): §1 + §2

(a) BANK the rationality-constraint reading (admissibility = the
pairing's necessary condition for full level structure; [OK] facts
scanned or fenced). (b) ADJUDICATE the film's-step mechanism claim
(step at p mod 4 = μ_4-rationality via the pairing; no-gradient
beyond = necessary-not-sufficient — use the film's deconfounded
table, 2477fcc). (c) ADJUDICATE the inheritance re-typing
(sporadics broadcast to the interior; lens, zero bits, counting
law explicit). (d) TEST the pre-registered blindness expectation
(pairing = identity-type ⟹ blind to the split per R126's
diagnostic; report loudly if violated). (e) BANK the two-clocks
placement (§2) with R39/R29 consulted verbatim and R147's time
identity protected; angular machine-clock NAMED as new vocabulary;
R174's angle-vs-label edge cited as the separation precedent.
(f) Fences: verdict lines; counting law; no route claims; nothing
feeds BIT-GAIN; append-only §R181; lint 0; standard trailer.

## For R182 (after R181): §3, the invention adjudication

For EACH of the seven: a verdict line (invent — with the honest
security/scope statement / route — to the parts map under R167 /
absent-with-reason — with the reason banked), the relevant walls
cited where hardness is implied (the proximity hash must cite all
three walls and the FPRAS inversion's direction), and NO invention
may claim security from harith without stating that harith is
UNPROVEN and the claim is conditional. The encryption
division-of-labor law and the ML layer's-debts row are the two
banking candidates; the rest are designs to fence honestly.
Builder follow-ups (if any invention earns a prototype) are
REGISTERED, not commissioned — the syndrome-probe audit holds its
place in the build queue. Fences as R181 plus: no deployed-system
claims beyond the [OK]-marked facts.
