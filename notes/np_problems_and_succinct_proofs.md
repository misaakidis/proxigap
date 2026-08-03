# NP problems touching the crystal — and the succinct-proofs/commitments triage

Orchestrator note (2026-08-03, user prompt: "what NP problems touch the
crystal and could be used for succinct proofs/commitments/computation?").
Every row cite-anchored to the corpus or own-knowledge-flagged. Feeds a
possible applications round. Not banked.

## 0. The three roles NP plays here (the map)

The crystal meets NP in three structurally different ways — keeping
them separate is most of the answer:

1. **The crystal AS an NP instance.** Membership is an NP relation in
   the textbook sense: the certificate is the configuration itself
   (n bits), verification is q power-sum evaluations mod p — cheap,
   local, exact. Finding a state is a structured search problem
   (§1 below). This is the CRYPTO direction: hard relation →
   commitments/identification.
2. **The crystal AS the soundness engine FOR all of NP.** The prize
   conjecture is the soundness statement of FRI, the workhorse of
   STARKs (#66, #125, M7/#134 banked). Any NP (indeed NEXP) statement
   proved succinctly by a STARK leans on RS proximity gaps. This is
   the ORIGINAL home of the problem — the program does not need to
   find an application; it IS the application.
3. **harith's negation AS the NP-shaped question.** The conjecture
   says no violating configuration exists; its negation has an
   n-bit witness. The program's honest statement of difficulty — the
   compression question over the 2^1048519.5-line proof-that-exists —
   is exactly "does this coNP-shaped statement have a succinct
   certificate?" (banked framing, R92/R109 lineage).

## 1. The instance inventory (NP problems the crystal literally is)

- **Syndrome decoding / minimum-weight codewords — the exact match.**
  A crystal state is a 0/1 vector of weight t with zero syndrome
  under the power-sum (Vandermonde-row) parity-check matrix. General
  syndrome decoding is NP-hard (Berlekamp–McEliece–van Tilborg;
  minimum distance NP-hard by Vardy — own-knowledge, scan before
  citing). The crystal is a STRUCTURED instance. Live because this
  exact relation shape (low-weight word, zero syndrome, over a small
  field) is what Stern-type ZK identification and the modern
  MPC-in-the-head signature families (syndrome-decoding-in-the-head)
  commit to — own-knowledge, scan for exact statements.
- **Binary SIS.** "Find short x with Ax = 0 mod p" with x ∈ {0,1}^n,
  A = the shell's Vandermonde rows: the crystal is a
  Vandermonde-structured short-integer-solution instance (Ajtai's
  worst-case/average-case lineage — own-knowledge flag). The open
  question that decides usefulness: does the structure WEAKEN it?
  Cautionary tale on file: knapsack crypto died of structure
  (Merkle–Hellman vs lattice attacks). In-model evidence pointing the
  other way: the symmetry budget is only ~39 bits (R111) — too small
  to attack through — and the two other no-shortcut walls (R124
  second moment, R126 no-index) are exactly "no cheap handle on the
  count." Structure exists, but the audited walls say it does not
  obviously leak.
- **Simultaneous subset-sums.** The q power-sum conditions are q
  coupled subset-sum constraints (the PTE shape itself). Subset-sum
  is the oldest NP-complete crypto substrate; the crystal is its
  moment-constrained refinement.
- **Independent set / colouring in the Kneser–Johnson home (R135).**
  NP-hard in general — but on OUR graphs symmetry answers the
  extremal questions exactly (χ = n−2t+2 theorem-backed; EKR stars =
  R138 item 4 in flight). This cuts AGAINST using these graphs for
  hardness and FOR using them for structure: they are the
  proof-friendly face, not the hard face.
- **Hamiltonicity — measured negative (R136).** The HC-polynomial
  encoding loses ~2^61 at N=100 vs generic AIR; verdict banked as "a
  proof system arithmetizes the VERIFIER, not the LANGUAGE." Any
  future "use NP problem X's characteristic polynomial directly"
  instinct should be priced against R136 first.
- **Zero-error capacity / Lovász ϑ (R138 item 6, in flight).**
  Independence number is NP-hard; ϑ is its poly-time SDP shadow.
  Expected outcome is placement (harith as a zero-error statement),
  not hardness.
- **Counting (#P, adjacent not NP).** The census counts fibres; exact
  counting is permanent-adjacent, and THE INVERSION (R124) is the
  sharp banked fact: an FPRAS for the band count would DISPROVE
  harith. Registered lens, one line: **if harith is true, sampling
  and approximate counting of crystal states are hard — the
  conjecture's truth and the instances' cryptographic hardness are
  the same coin.** (Lens, not claim: no-FPRAS is necessary-direction
  evidence, not a worst-case reduction.)

## 2. The commitments/computation triage (what would actually work)

A commitment/proof application needs (i) a hard relation with
efficient instance+witness sampling, and (ii) algebraic structure for
the proof system. The crystal's profile:

- **(ii) is abundant**: abelian Fourier, the fold semigroup, exact
  finite integrals — the machinery succinct proofs run on.
- **(i) has a knife-edge subtlety**: at prize parameters condensation
  is MEASURED (count 0 in-sample vs annealed thousands) — you cannot
  even sample honest witnesses there; that scarcity IS the
  conjecture. An application would sit OFF the knife-edge, in cells
  where states are abundant (the census's populated cells) but
  finding one from a random syndrome target is still
  subset-sum-shaped. So: **prize cell for soundness theory,
  off-knife-edge cells for instances.**
- **The B7 obstruction (this note's sharpest new item).** The obvious
  scheme — commit to a configuration, prove band membership by
  FOLDING (FRI-style descent down the droplet tree) — runs into the
  banked arrow-intertwining theorem: the fold's syndrome is exactly
  the EVEN sub-band (σ_{n/2}(fold c)_r = σ_n(c)_{2r}, measured over
  704,072 pairs) and DESTROYS the odd rows, where the binding
  constraint (R15.3) lives. A fold-only membership proof is blind to
  precisely the rows that bind. Candidate content line: **B7 is a
  soundness obstruction for fold-only succinct proofs of crystal
  membership — any sound scheme must carry odd-row information out of
  band, which is what full FRI's per-round randomness does.**
  Adjudicable in-model; composes B7 + R15.3 + M7/#134. This is the
  one item here that could become a round.

## 3. Ranked directions (if the user wants one pursued)

1. **B7-obstruction round** (in-model, cheap, composes banked facts):
   formalize what fold-only proofs can and cannot certify; the
   odd-row leak-requirement as a theorem. Best content-per-cost.
2. **Structured-SIS question** (scan-first): Stern/SDitH exact
   statements + whether Vandermonde structure has known attacks;
   outcome is a registered hardness question, not a scheme.
3. **Zero-error/ϑ and EKR** — already in flight (R138 items 4, 6).
4. **The negation-witness compression question** — already the
   program's spine; nothing new to dispatch.

## Fences

BMvT/Vardy/Ajtai/Stern/SDitH statements: own-knowledge until scanned.
Hardness of STRUCTURED instances NEVER follows from general
NP-hardness (the Merkle–Hellman lesson is the standing counterexample).
The FPRAS-inversion lens gives necessary-direction evidence only — no
worst-case reduction is claimed. The commitments track is an
APPLICATION track, fully separate from the prize track; nothing here
feeds BIT-GAIN. No route claims.
