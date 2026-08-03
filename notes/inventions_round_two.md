# Invention round two — nine more techniques, and the one-time pad

Orchestrator note (2026-08-03, user: "what about hash-based
signatures, proof of storage, accumulators, homomorphic
encryption, code-based cryptography, petersen [Pedersen]
commitments, minisketch and rateless set reconciliation,
chaos/randomness. what is the one time pad on the code crystal?").
Extends notes/pairing_computation_inventions.md §3. Feeds R183
(after R182). [OK] = own-knowledge until scanned. Not banked.

## 1. Hash-based signatures (Lamport/Winternitz/SPHINCS-shaped)

The transparent signature family — secrets are hash preimages, no
algebraic structure. Fit: this is the CUSP-COMPATIBLE signature
family (STARK ecosystems pair with hash-based primitives for
exactly this reason [OK]). Crystal-side caution: the fold itself
is NOT one-way (2 preimages, both computable — sqrt mod p is easy
[OK]), so Winternitz-style chains cannot use the fold as the
chain map. The crystal's contribution is the AGGREGATION half
(Merkle/FRI trees — its day job), not the one-way half. Verdict
to earn: route, with the one-wayness honestly located outside
the crystal's own maps.

## 2. Proof of storage / retrievability / data availability

The strongest fit in this batch, and it is DEPLOYED: data
availability sampling (DAS) [OK — Ethereum's danksharding design]
stores erasure-coded data and proves availability by random row
probes, with soundness resting on exactly a proximity gap — a
word far from the code fails a random probe with quantified
probability. **Proof of storage is the prize object's own
application: the proximity-gap constant IS the protocol's
soundness constant.** The tomographer's queued syndrome-probe
audit is this protocol's honest-verifier half already specced.
Verdict to earn: crystal-native and deployed; the conjecture's
practical stake gets its cleanest single sentence here.

## 3. Accumulators (set commitments with membership proofs)

The crystal's set commitment is the LINEAR SKETCH — the syndrome
vector of the indicator (see §7, the same object). Linear ⟹
homomorphic set subtraction for free; membership PROOFS need the
tree (Merkle/Utreexo-shaped [OK]) — again the cusp supplies
transparency and aggregation, the algebraic accumulators
(RSA/bilinear) live in the interior with their hardness
assumptions. Verdict: split placement, cusp half + interior half.

## 4. Homomorphic encryption — RLWE lives on OUR ring

The R182 law says encryption is absent on the crystal
(2-smoothness). But deployed lattice HE (RLWE: Kyber-class KEMs,
BGV/CKKS-class HE [OK]) works over ℤ[x]/(x^n + 1) with n a
2-power — THE 2-POWER CYCLOTOMIC RING: literally the crystal's own
algebra (x^n + 1 is the odd-part/negacyclic factor — the odd
sector's ring; the NTT these schemes use is the crystal's FFT).
Where do the secrets come from, if not structure? FROM NOISE: an
error distribution added to exact algebra. **HE = the crystal
warmed up: keep the cusp's linear algebra, inject a melt.** The
dictionary writes itself and must be adjudicated as costume vs
content: noise budget = a temperature budget consumed by
operations; bootstrapping = re-cooling; modulus switching =
rescaling toward the fold. Candidate law amendment worth the
round: **secrets need Frobenius freedom (interior) OR noise
(melt) — structure alone, never.** Fence: no security claims;
the correspondence is algebra-level, the hardness is RLWE's own.

## 5. Code-based cryptography — the crystal cannot be hidden

McEliece-style secrecy hides a structured code behind scrambling.
The crystal-relevant fact is a THEOREM-GRADE transparency: the
RS/crystal variant of McEliece was BROKEN classically
(Sidelnikov–Shestakov-shaped attack recovers the hidden RS
structure [OK — scan before banking the attribution]) — the
crystal is too self-revealing for its coordinates to be a secret;
surviving code-based crypto uses LESS symmetric codes (Goppa).
**The cusp-transparency law gets a converse: not only does the
crystal keep no secrets, it cannot BE one.** Verdict to earn:
absent-with-reason, with the broken-variant history as the
evidence.

## 6. Pedersen commitments

g^m h^r needs hard DLOG — interior-only (prime-order curve
groups; the layerless-crystal placement from elliptic_curves.md
§5). The cusp's analogue exists and is deployed with a DIFFERENT
mechanism: zk-STARK blinding — randomized low-degree masking —
gives INFORMATION-THEORETIC hiding with binding from proximity
[OK]. Same interface (hiding + binding + homomorphic), two
mechanisms split exactly along the cusp/interior law. See §9 —
the cusp's hiding half is the one-time pad in disguise.

## 7. Minisketch and rateless set reconciliation — THE DIRECT TWIN

Minisketch/PinSketch-style set sketches [OK — deployed in
Bitcoin's Erlay relay] sketch a set by its POWER SUMS: the sketch
of M is the vector of Σ_{a∈M} α^{ra} over r = 1..c — **which is
the band syndrome vector, verbatim.** Reconciliation subtracts
sketches (sketch(A) − sketch(B) = sketch(A△B)) and decodes the
difference. Consequences to adjudicate:
- **A colliding pair is EXACTLY a sketch collision**: two sets the
  sketch cannot distinguish. The pair space = the failure set of
  set reconciliation; the vacuum/block family = the known,
  classified collisions; THE SPORADIC SECTOR = THE EXOTIC
  COLLISION SET of a deployed sketching primitive. harith, in
  this costume: at knife-edge parameters the q-row sketch has NO
  collisions beyond the classified family — a sharp
  reconciliation-soundness statement.
- Rateless reconciliation (grow the sketch until decoding
  succeeds) = growing q — the band's q as the sketch's rate knob.
- FENCE, mandatory: minisketch runs over GF(2^m) with BCH
  decoding; ours is μ_n ⊂ 𝔽_p. The correspondence is the
  power-sum structure (exact), not the field (different). Name
  the twin, price the difference; counting law — this is family
  B in an engineering costume, zero bits, but it is the most
  direct deployed twin of the prize object found so far and
  belongs beside DAS in the practical-stakes row.

## 8. Chaos / randomness

R174's adjudication governs: the finite crystal's map is
ABSORBING (fixed point in exactly v steps) — as an entropy source
or PRNG the fold is worthless-by-theorem (terminating, linear,
predictable; the rendered chaos is budget-relative, an observer
fact, not a hardness fact). The film's whiteness is an IDENTITY
(R175b: flat spectrum), and white ≠ pseudorandom for a linear
object. Verdict to earn: randomness GENERATION absent-with-reason
(twice: absorbing + linear); randomness is an INPUT the crystal
consumes (the melt, the blinding of §6/§9), never an output it
manufactures.

## 9. THE ONE-TIME PAD ON THE CODE CRYSTAL — the exact answer

Shannon's OTP is the one cipher needing no hardness — perfect
secrecy from a uniform single-use key, key at least as long as
the message. The crystal has a native, deployed instance:
- THE CONSTRUCTION: to hide a configuration's content from the
  band observer while PRESERVING its band validity, add a fresh
  uniform element of the family the checks cannot see — vacuum-
  shaped blinding (zk-STARK randomization is exactly this: a
  random check-invisible summand, used once [OK]). **The OTP on
  the crystal is blinding by the vacuum: mask with a one-use
  uniform sample of what the verifier is blind to.** Perfect
  secrecy against the band observer at zero soundness cost —
  hiding and validity coexist because the mask lives in the
  checks' kernel.
- THE PRICE IS THE CAPACITY LEDGER: Shannon's bound (key ≥
  message) is here the capacity count — to hide k levels of
  content costs exactly the ledger of those levels
  (ACCESSIBLE + LEDGER, R157; the surface-is-half count R142d
  prices hiding the odd sector at the window's full budget).
  Adjudicate the exact form: Shannon's theorem as the
  no-free-lunch the capacity conservation already states.
- THE LAW IT COMPLETES: the cusp cannot do COMPUTATIONAL secrecy
  (R182's absence) but does INFORMATION-THEORETIC secrecy
  natively — randomness instead of structure, the melt as the
  keyspace. **On the crystal the only secrets are
  information-theoretic ones: OTP or nothing.** With §4's
  amendment the secrecy law reads: structure keeps no secrets;
  secrets come from Frobenius freedom (interior), or noise
  (melt), and at the cusp only the noise route exists — and it
  is the one Shannon proved unconditionally.

## For R183 (after R182)

For EACH of §1–§8: a verdict line (invent / route /
absent-with-reason) with the honest mechanism named; the §7
minisketch twin adjudicated with its mandatory field fence and
placed beside DAS in the practical-stakes row (both are
deployed-twin statements — the counting law explicit, zero bits,
family B in engineering costume); §4's RLWE-on-our-ring dictionary
adjudicated as costume vs content with the secrets-law amendment
(Frobenius freedom OR noise) as a banking candidate; §5's
cannot-BE-hidden converse banked if the [OK] attack attribution
scans (scan round REQUESTED for Sidelnikov–Shestakov and the
minisketch/Erlay and DAS citations — one batch). Then §9 as the
round's centerpiece: BANK the crystal's OTP (vacuum blinding =
check-kernel masking, one use, uniform; perfect secrecy at zero
soundness cost; Shannon's bound = the capacity ledger's
no-free-lunch; the completed secrecy law "OTP or nothing at the
cusp"). Fences: R174/R175 citations verbatim where quoted; no
security claims beyond information-theoretic statements and
scanned attributions; deployed-system facts stay [OK]-fenced
until scanned; counting law on every prize-adjacent phrasing; no
BIT-GAIN without the gate; append-only §R183; corpus tools only,
lint 0; explicit pathspecs; standard trailer.
