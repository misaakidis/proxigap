# Compute–certify hybrid, step 1: the quantization certificate [EXACT + MEASURED]

*2026-07-23, machine-algebra thread, self-directed round (user: "proceed"). Advances
rethink_and_ideas.md #3 — "verified APPROXIMATE computation... the one genuine open
synthesis that is ours" — by its first concrete step: state the elementary lemma, build
it, measure it, and fence it. experiments/verified_quantized_matmul.py, all assertions
pass. Prior-art strings per the verification agent.*

## 0. The split, stated once and exactly

- ANALOG HALF: a device outputs C̃ ≈ A·B fast — approximate, uncertified, physical.
- DISCRETE CLAIM: fix s-bit quantization q(x) = round(2^s x); set Â = q(A), B̂ = q(B)
  (integer matrices). The prover claims Ĉ = Â·B̂ EXACTLY over ℤ.
- CERTIFICATE: Freivalds over F_p.
- TOLERANCE CLAUSE: |C̃ − Ĉ/2^{2s}|_max ≤ ε is a MEASUREMENT, not a proof.

Acceptance = certificate ∧ measurement. The certificate is unconditional mathematics;
the measurement is empirical physics; and the boundary between them sits exactly at
quantization — the machine's own "cut" (behavior_under_observation.md §4, the honest
echo of the movable observer boundary).

## 1. The lemma [EXACT, elementary — three-line proof]

**Lemma.** Let Â, B̂, Ĉ ∈ ℤ^{n×n} with every entry of D = Ĉ − Â·B̂ bounded by
|D_ij| < p. Draw r uniform in F_p^n and accept iff Ĉr ≡ Â(B̂r) (mod p). Then an honest
claim always passes, and if Ĉ ≠ Â·B̂ over ℤ the check accepts with probability ≤ 1/p.
Verifier cost: three matrix–vector products, O(n²). k independent passes: p^{−k}.

*Proof.* If D ≠ 0 over ℤ, the entry bound gives D ≠ 0 mod p; a nonzero row d of D mod p
accepts only if r lies in the hyperplane d·r = 0, which has probability exactly p^{−1};
union over the event "all rows vanish on r" is dominated by any single nonzero row. ∎

Entry-bound discipline in deployment: |D_ij| ≤ 2n·2^{2s}·(input scale)², so choose
p > that — with p = 2^31 − 1, n = 384, s = 8, the margin is ~40×. (All intermediate
dot products are kept inside int64 by a 16-bit limb split — the implementation note.)

## 2. Measured [experiments/verified_quantized_matmul.py]

n = 384, s = 8, p = 2^31 − 1, simulated analog noise σ = 10⁻³:
- honest claim ACCEPTED in one pass;
- 300/300 planted single-entry errors caught (per-pass soundness error ≤ 4.7·10⁻¹⁰);
- verifier time / recompute time = **0.055** (3.7 ms vs 68.5 ms) — and the gap widens
  as n grows (O(n²) vs matmul);
- tolerance clause measured: ε = 8.5·10⁻² — and the honest finding: at s = 8 the
  QUANTIZATION error dominates the simulated analog noise. **s is the ε-knob**: the
  certificate's precision budget, not the device's, sets the tolerance floor. Any
  deployment must quote (s, ε, p) together.

## 3. Prior-art fence [strings per the verification pass]

Every ingredient is classical; the fence says exactly which:
- The check: Freivalds, Proc. IFIP Congress 1977, 839–842 — O(n²), one-sided error
  ≤ 1/2 with {0,1} probes; the 1/|F| random-field-vector bound is the one-variable
  Schwartz–Zippel case (Motwani–Raghavan §7.1 "Fingerprinting and Freivalds'
  Technique").
- Untrusted-prover matmul: Thaler, CRYPTO 2013, LNCS 8043, 71–89 (arXiv:1304.3812) —
  Theorem 3 §8.2: sum-check matmul IP, prover T(n) + O(n²), verifier O(n²) — the route
  for when the PROVER must also be efficient-and-adversarial.
- Cryptographic delegation: Fiore–Gennaro, ACM CCS 2012, 501–512 (ePrint 2012/281).
- Fault-detection ancestor: Huang & Abraham, "Algorithm-Based Fault Tolerance for
  Matrix Operations," IEEE Trans. Computers C-33(6), 518–528 (1984) — checksum matmul;
  extended to RRAM crossbars (X-ABFT, ACM TODAES 2020) with FLOAT-THRESHOLD checks:
  fault tolerance, not adversarial soundness.
- Nearest analog+verifiable hits, each NOT this: digitally-verifiable photonics
  ("LightHash," Pai et al., Optica 10, 552 (2023)) engineers error-tolerant hashing
  for device consensus — no residue certification; RNS/CRT analog computing uses
  residues to COMPUTE precision, not to certify; AIMC adversarial-robustness work
  concerns inference robustness, not output certificates.
- **Scan verdict [adversarial pass, 2026-07-23]: the specific assembly — analog
  device computes, F_p exactly certifies the quantized claim, certified/measured
  split stated as such — appears UNPUBLISHED**; the literature itself notes residue/
  checksum integrity is weak against sophisticated adversaries, i.e. the crypto-grade
  gap is open. Claimable as ASSEMBLY + FRAMING only — the lemma is textbook material
  arranged, not discovered. This upgrades rethink #3's status from "plausibly ours"
  to "assembly-unpublished per adversarial scan."

## 4. What this does and does not advance

- DOES: gives rethink #3 its step-1 artifact — the statement, the working code, the
  measured numbers, and the fence. The open synthesis is no longer only a paragraph.
- DOES NOT: certify the analog process (nothing can, cryptographically — sensors are
  trusted hardware); close step 2 (end-to-end with a real analog front-end and
  batching over many products); or step 3 (fold the certificate into Crystalline — the
  natural home, since the machine already owns F_p arithmetic; "one construction read
  a third time": the matmul certificate as an AIR).

## References for this note

Freivalds, Proc. IFIP Congress 1977, 839–842 · Thaler, CRYPTO 2013, LNCS 8043, 71–89,
arXiv:1304.3812, ePrint 2013/351 · Fiore–Gennaro, ACM CCS 2012, 501–512, ePrint
2012/281 · Huang–Abraham, IEEE Trans. Computers C-33(6), 518–528 (1984) · X-ABFT for
RRAM (ACM TODAES 2020) · Pai et al., Optica 10, 552 (2023) [LightHash] ·
Motwani–Raghavan §7.1; Schwartz–Zippel [1/|F| bound] · corpus: rethink_and_ideas.md
#3, 598507a (certify stays digital), behavior_under_observation.md §4 ·
experiments/verified_quantized_matmul.py [MEASURED]. All strings agent-verified.
