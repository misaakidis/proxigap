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

## 3b. DEEP/OOD hardening [BUILT — 2026-07-23, same day]

The first cut checked the constraint at the FRI *query points* (in `mu_n`) — soundness
only "a fraction of the domain". Hardened to a **DEEP-ALI** protocol (Ben-Sasson–
Goldberg–Kopparty–Saraf 2019), the standard production shape:

- A single **out-of-domain point** `z` is drawn by Fiat–Shamir from `F_p \ mu_n`
  (deterministic redraw loop rejecting `z^n = 1`). The constraint
  `P(z) = alpha0 T(z)/Z_T(z) + alpha1 S(z)/(z-1) + alpha2 (S(z)+A(z)B(z)-y)/(z-g^{L-1})`
  is checked **once, off the domain** — a Schwartz–Zippel test over the *whole field*
  (cheat probability `~ deg/p ~ 2L/p`), not a domain fraction. `z ∉ mu_L` guarantees
  every denominator is nonzero.
- The prover sends out-of-domain evaluations `A(z), B(z), S(z), S(gz), P(z)` (Horner on
  the coefficient vectors), absorbed into the transcript before the batch challenge so
  they can't be chosen adaptively.
- Those OOD values are bound to the committed codewords by **DEEP quotients**
  `deep_U(x) = (U(x) - U(z))/(x - z)` (and `(S(x) - S(gz))/(x - g z)`), which are
  low-degree iff the claimed `U(z)` is the true value. The five DEEP quotients are
  batched `G = deep_A + xi deep_B + xi^2 deep_S + xi^3 deep_Sg + xi^4 deep_P` and
  low-degree-tested by the one FRI tower — batching soundness = the proximity gap.
- The transition's shifted read `S(gx)` is now handled entirely at the OOD point (one
  Horner eval `S(gz)`), so queries open `S` only at `j` — cleaner than the in-domain
  version's `S(g·x)` opening.

New tests (crystalline lib 16 → 18, still no warnings): `tampered_ood_evaluation_
rejected` (corrupt `S(z)` → breaks the DEEP-quotient binding) and `tampered_ood_result_
rejected` (corrupt `P(z)` → breaks the constraint-at-z check). All prior tests still
pass. The protocol structure is now the production one; only the parameters (blowup 4,
query count, field) remain reference-grade.

## 3c. A whole matrix–vector product in ONE trace [BUILT — 2026-07-23, same day]

The inner-product AIR proves one dot product per trace; a matvec is m of them. Batched
into a SINGLE trace of length L = m² via a **periodic accumulator reset** (`prove_matvec`
/ `verify_matvec`). Row t = i·m + k holds A(g^t)=M[i][k], B(g^t)=r[k], S = the per-row
running sum before the current term; the accumulator resets every m steps. The reset
geometry lands exactly on cyclotomic subgroups — the satisfying part:
- the **reset rows** t ≡ 0 (mod m) are EXACTLY the subgroup μ_m = ⟨g^m⟩ ⊂ μ_L, vanishing
  polynomial x^m − 1;
- the **per-row outputs** land on the coset g^{m−1}·μ_m, vanishing polynomial x^m − c,
  c = g^{m(m−1)};
- three constraint families: reset S(x) on μ_m, transition S(gx)−S(x)−A(x)B(x) on
  H∖coset (Z = (x^L−1)/(x^m−c)), result S(x)+A(x)B(x)−Y(x) on the coset, where Y
  interpolates the claimed output VECTOR on the coset (verifier recomputes Y(z) from the
  public y).
Everything downstream — composition, DEEP/OOD at z, batch, FRI, queries — is the exact
same machinery; only the constraint geometry is richer (three cyclotomic vanishing sets
instead of one point + two). This is the temporal lattice doing real work: the AIR's
periodic structure is the μ_m-subgroup structure of the domain.

Tests (crystalline lib 18 → 23): honest matvec at m = 2,4,8 on both fields (`proof.y`
matches the reference product); a wrong output entry rejected; a tampered accumulator
opening rejected; and `matvec_reset_isolates_rows` — perturbing row 0's matrix data
changes only y[0], confirming the reset genuinely isolates rows. So a whole m×m matvec
now certifies in one proof, which is the shape the Freivalds certificate wants (Br,
A(Br), Cr are three such matvecs).

## 3d. A whole matrix–matrix product in ONE trace [BUILT — 2026-07-23, same day]

The reset machinery generalizes past matvec: a full `C = A·B` batches all m² dot
products into ONE trace of length L = m³, no Freivalds reduction and no intermediate
binding across sub-proofs — a **direct, fully-sound matmul certificate**. The reset
geometry is the same, parameterized by the number of outputs nout = L/d (d = contraction
length): reset rows are the subgroup μ_nout ⊂ μ_L (Z = x^nout − 1), outputs land on the
coset g^{d−1}·μ_nout (Z = x^nout − c). For matvec: L = m², nout = m. For matmul: L = m³,
nout = m². The three constraint families and all downstream machinery (DEEP/OOD, batch,
FRI) are byte-identical; only the vanishing exponents change with nout.

Refactor (no behavior change to matvec): the shared core is `prove_reset(a_on_h, b_on_h,
d, nq)` + `verify_reset`; `prove_matvec` and `prove_matmul` just lay out the two operand
columns (matmul's block q = i·m+j fills A[i][k], B[k][j] over k) and call it. Both return
`ResetAirProof` (verified by `verify_reset`); the old `MatvecProof`/`verify_matvec` are
subsumed. Degree check: q_result dominates at deg < 2L − nout < 2L = proven bound, fits.

Tests (crystalline lib 23 → 27): honest matmul at m = 2,4 on both fields (`proof.outputs`
= the row-major product), a wrong product entry rejected, a tampered operand opening
rejected. So the artifact now certifies a whole matmul from one trace — the compute-
certify hybrid's compute half (Freivalds/quantization, step 1) and its certify half (a
STARK over the crystal) are both real code, and the certify half now covers matmul
directly rather than only through the Freivalds reduction. (This is the honest resolution
of the intermediate-binding gap flagged for the Freivalds route: certify the matmul
directly instead of stitching three matvecs.)

## 4. Honest scope (the fence, in the module banner too)

- REFERENCE DEEP-ALI: LDE blowup 4, proven low-degree bound 2L, one OOD point, one
  batch. The *protocol structure* is now production-shaped (a single-point DEEP-ALI
  STARK, §3b); the *parameters* (query count, field size) are reference-grade.
- What is FAITHFUL and load-bearing: the anatomy (trace, transition + boundary
  constraints, composition, DEEP/OOD binding, fold tower) and total reuse of
  Crystalline's primitives. The certifying organ exists as running code now.
- DONE since: batching a whole matvec into ONE trace via periodic reset (§3c).
- Still open (step 2 fully / step 3 integration): (a) a real analog front-end feeding
  quantized operands (the sensor side); (b) enforce B's cross-row periodicity as an
  explicit constraint (currently B = r-repeated by construction — the gadget certifies
  the batched accumulation to the claimed outputs; reading it AS a shared-r matvec
  assumes the operand layout, fine for Freivalds where r is the FS challenge placed into
  B); (c) production parameters (larger field / more queries / grinding); (d) folding
  the certificate into the deployed Crystalline prover's own transcript so it is
  literally "one construction read a third time" (static losslessness / interactive
  soundness / computation certificate).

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
