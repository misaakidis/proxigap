# Compute–certify, step 2/3: the certificate as an AIR inside Crystalline [BUILT]

*2026-07-23, machine-algebra thread (user: "proceed with step 2, the certificate as an
AIR inside Crystalline"). Real artifact work: rust/crystalline/src/air.rs (new module),
+ fold_pair exposed in fri.rs, + exports in lib.rs. cargo test --workspace green (16
crystalline lib tests, was 10; 12 diamantane; doctests), no warnings. This closes
rethink_and_ideas.md #3's steps 2–3 to reference grade.*

## 0. What was built

Crystalline had a proximity engine (fri.rs proves ONE codeword low-degree) but no
constraint layer — no way to certify a COMPUTATION. `air.rs` adds exactly that missing
organ: an AIR (trace + transition + boundary constraints) reduced to one low-degree
claim and discharged with the SAME fold tower, Merkle commitments, and Fiat–Shamir
transcript. The certifying organ is now code, not just a diagram.

The AIR is the multiply–accumulate / inner product — the arithmetic ATOM of the
compute–certify certificate: it proves `Σ_{t<L} a_t b_t = y`. Every entry of a Freivalds
matrix–vector product (Br, A(Br), Cr) is one such inner product, so tiling this AIR
certifies the whole quantized-matmul claim of step 1 (compute_certify_step1.md). The
`freivalds_tiling_certifies_matvec` test demonstrates the tiling: it certifies every row
of an 8×8 matrix–vector product.

## 1. The AIR (anatomy, canon-aligned)

Trace length L = 2^k on the temporal lattice H = μ_L = ⟨g⟩ (g = two-adic root; "time =
multiplication by g", canon). Three columns A, B, S:
- A(g^t) = a_t, B(g^t) = b_t (operands, the motif);
- S(g^0) = 0, S(g^{t+1}) = S(g^t) + A(g^t)B(g^t) (running accumulator = the record M);
- **transition** T(x) = S(gx) − S(x) − A(x)B(x) vanishes on H∖{g^{L−1}} (uniform — the
  discrete time-translation constraint);
- **boundary-init** S(x) vanishes at x = 1;
- **boundary-result** S(x) + A(x)B(x) − y vanishes at x = g^{L−1} (binds the claim y).

Composition P = α0·T/Z_T + α1·S/(x−1) + α2·(S+AB−y)/(x−g^{L−1}), built in coefficient
space (exact polynomial division — avoids the H⊂μ_n vanishing-point 0/0). Then the
certifier proves P (and the trace) low-degree. This is exactly the §3 "THE ANATOMY"
organ set of paper2_crystallic_machine_scoping.md, now executable: CA (F_p arithmetic in
the constraint), M (the accumulator column, a temporal lattice), CC (time = ×g), I/O
(boundary constraints), the vitreous organ (Merkle+FS quench), the certifying organ
(fold + query).

## 2. Why the batching is sound — the paper's own theorem at work [the satisfying part]

The prover commits A, B, S, P, draws a Fiat–Shamir ξ, and low-degree-tests the SINGLE
random combination G = A + ξB + ξ²S + ξ³P. That one FRI forces each column close to
low-degree BY CORRELATED AGREEMENT / THE PROXIMITY GAP — the exact phenomenon
*Information Crystals* studies (the melting curve is the sharpness of this gap). So the
certifier's batching soundness IS Part I's theorem, wearing work clothes: the machine
certifies computation because RS codewords on μ_n satisfy a proximity gap. Part I and
Part II meet in one line of rust. (This is [FRAMING] over a real construction — the
correlated-agreement bound is invoked qualitatively, not re-proved in code.)

## 3. Measured [cargo test --workspace]

- honest inner products at L = 4, 8, 32, 128 verify on BOTH Goldilocks and BabyBear;
- claimed y off by one → REJECTED (`wrong_claim_rejected`);
- a tampered opened column value → REJECTED (`tampered_column_value_rejected`);
- a tampered Merkle path → REJECTED (`tampered_merkle_path_rejected`);
- the Freivalds tiling certifies every row of an 8×8 matvec (`freivalds_tiling_certifies_
  matvec`).
Reuse is real: air.rs imports fri::fold_pair, merkle::{MerkleTree, verify_path},
sha256::Digest, transcript::Transcript, and diamantane's Field + NTT — same primitives,
same fold, same field, one crate.

## 4. Honest scope (the fence, in the module banner too)

- REFERENCE construction: LDE blowup 4, proven low-degree bound 2L, constraint checked
  at the FRI query points (an ALI protocol; no out-of-domain/DEEP point). Query
  soundness is reference-grade — enough to reject the tampered tests, NOT production
  parameters (which want a DEEP-ALI OOD point + more queries + a bigger field).
- What is FAITHFUL and load-bearing: the anatomy (trace, transition + boundary
  constraints, composition, fold tower) and total reuse of Crystalline's primitives.
  The certifying organ exists as running code now.
- Still open (step 2 fully / step 3 hardening): (a) a real analog front-end feeding
  quantized operands + batching many inner products into ONE trace with a periodic
  reset column (so a whole matvec is one AIR, not n proofs); (b) DEEP/OOD hardening for
  production soundness; (c) folding the matmul certificate into the deployed Crystalline
  prover's own transcript so it is literally "one construction read a third time"
  (static losslessness / interactive soundness / computation certificate).

## 5. Status updates to the ledger

- rethink_and_ideas.md #3 (compute–certify hybrid): steps 1 (quantization certificate,
  compute_certify_step1.md) AND 2–3 to reference grade (this note) are now BUILT and
  TESTED. The "one genuine open synthesis that is ours" has a working spine end to end:
  quantize → certify the discrete claim (F_p Freivalds) → express that claim as an AIR
  inside Crystalline. The remaining work is hardening and integration, not existence.
- diamantane_and_the_hologram.md: the "one syndrome read twice" pair gains a third
  reading — the same F_p/μ_n machinery now also carries a COMPUTATION certificate. The
  candidate slogan "one construction read a third time" (static / interactive /
  compute-certify) is now backed by code, not just prose. [FRAMING; promote only with
  the full-integration step done.]

## Files

rust/crystalline/src/air.rs [NEW; the AIR certifier] · rust/crystalline/src/fri.rs
[fold_pair → pub(crate)] · rust/crystalline/src/lib.rs [exports] · corpus:
compute_certify_step1.md, rethink_and_ideas.md #3, paper2_crystallic_machine_scoping.md
§3, diamantane_and_the_hologram.md.
