# PRIZE ROUND 447 — all rungs are equally rigid: the equator is the longest path, not a weak rung (R446 §1 corrected)

**2026-08-20. Analytical; a correction and its replacement** (user question: why would rigidity
have a maximum — in Merkle trees all rungs are equally rigid). Answer: they are equally rigid
here too; R446's pencil-wise profile narrative was partly wrong and is corrected against our own
data.

---

## 1. The falsifier `[M, already in hand]`

If pencil ambiguity were governed by two-sided window rigidity `min(j−1, m−j−1)`, conjugate
pairs would have comparable censuses. Measured images at `n = 32`: `(5,9)`: `8016/8496` ✓;
`(3,11)`: `5208/1832` — strained; `(1,13)`: `3280/16` — **205×**. The two-sided-window profile
of R446 §1 is falsified as stated. (The *formula* `ρ(j)` survives as a stream-coordinate shadow
of path length; its window-rigidity explanation does not.)

## 2. The correct principle `[P for the invariants; M for the profile]`

**Per-rung rigidity is uniform** — as in a Merkle tree, and for the same reason: the per-level
structure is the same object at every level (self-similarity: one fold, scale-invariant readout
laws B5/B49/B52). What varies with the pencil is **how many rungs its path engages**:

- **family depth** = trailing-ones of `j` (C18's "the index is a program");
  reciprocity-invariant on the menu (`1↔13, 3↔11, 5↔9`), matching the equal families;
- **certificate depth and orientation** = the fold structure of `j+1` and which anchor it reads:
  `j = 1`: cert `= e₂`, origin-side, one fold down — values are level-down subset sums = the
  ladder (`3280` ✓); `j = 13`: cert `= e_m·unit`, horizon-side — values in the **torsion**, at
  most `n`, measured `16` = one grain coset ✓. **The 205× pair asymmetry is entirely the
  certificate's position.**

The equator maximizes both invariants (`j* = 0b1…1`: the longest program, certificate folding to
the bottom):

> **The pencil ladder is a Merkle tree with certificates exposed at every internal level.**
> Internal certificates walk short paths — few ambiguity units, quantized images; the middle
> pencil is the **root certificate**, the full-depth path, accumulating the entire product.
> "Maximal ambiguity at the equator" = path length; every rung equally rigid along the way.

## 2b. One is the building, the other is the verifying (user, mid-round)

The stream runs **leaf-to-root**: `e_1` (the sum — shallowest mix) up to `e_m` (the product —
the hash of all leaves): **the horizon is the Merkle root; the origin is the leaf side.** Hence:

- **Building = origin → horizon** — the prover's direction: free, enumerative. The attack lives
  here natively (C6's product word is built *at* the horizon; the ladder = the builder's
  reachable-root count). **Families are the builder's count.**
- **Verifying = horizon → origin** — the verifier's direction: rigid, quantized,
  deterministic up to listed units (Hensel/decoding). **Images are the verifier's resolution.**

The pair asymmetries of §1 are the two ends' native behavior, not anomalies: `j = 13`'s cert
(`e_m·unit`, root-side) is verifier-rigid — torsion-valued, one coset, `16`; `j = 1`'s cert
(`e₂`, leaf-side) shows builder freedom — the ladder, `3280`. The zipper's jaws were never
mirror images: **one is the prover, one is the verifier**, and the census is *the builder's
reachable set counted at the verifier's resolution*. (The 𝔮-digit "root" of B55 and the stream
"root" here are the two coordinates of one verification: which node, and its digits.)

> **The prize, in one line: the attack half lower-bounds what the builder can reach; the safety
> half upper-bounds it by the verifier's rigidity; M4 is the BINDING property of the fold used
> as a commitment — FRI is sound at capacity iff its own fold is binding up to its symmetries.**

## 3. Structural consequences

- Self-similarity upgrades B58's architecture: the per-level transfer matrices are **one
  matrix** (shrinking with level); the census is a telescoping power of a single self-similar
  object; **M4 = block-diagonality of one matrix**, not a family of them.
- The precise difference from a cryptographic Merkle tree: crypto verification always walks full
  depth; here the pencil index *chooses* the exposure depth, and the census sums over depths —
  which is why the prize's hard case is exactly the root certificate.
- The two depth invariants give the corrected pencil profile: census(j) governed by
  (family-depth, cert-depth, cert-orientation) — all seven measured images accounted
  qualitatively, including both asymmetric pairs (horizon-side certs quantize more, consistent
  with R436).

## 4. Owed

(i) Amend B58 in place (done this round); (ii) the exact reciprocal-pair asymmetry (`5208` vs
`1832`) from the inverse-family value analysis — a small closed computation; (iii) the single
self-similar transfer matrix written once (subsumes R446's per-level version); (iv) standing
machine queue.

## Fences

§1 is a correction measured against our own data. §2's invariants are proved notions; the claim
"census governed by the invariants" is qualitative until the transfer matrix is written — that
is O1. **The prize is not proved.**
