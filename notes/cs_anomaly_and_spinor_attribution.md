# Sourced fetches: the CS framing-anomaly conversion + the "symplectic spinor" attribution

Scanner report (task #116, 2026-07-30), transcribed by the orchestrator.
Primary sources fetched and pdftotext'd: Witten CMP 121 (1989) via
Project Euclid; Kitaev cond-mat/0506438 App. D; Wang–Wang
arXiv:2004.12048 §3.3. Kostant 1974 itself unreachable (secondary via
nLab + citing papers) — flagged.

## (1) The framing-anomaly conversion: our σ = 1 legitimately gives c ≡ 1 mod 8 — and the class is THE SEMION

Two distinct statements, correctly disentangled:

- **Gauss–Milgram / Kitaev–Wang–Wang (mod 8):** for an abelian anyon
  model, (Σ_a θ_a)/√|A| = e^{2πic/8} — mathematically THE SAME Gauss
  sum as Milgram's σ mod 8. So the banked σ = 1 (R55/R58.3, measured
  n = 4..1024) converts BY THE THEOREM ITSELF — not by analogy — to
  **c ≡ 1 mod 8**.
- **Witten (mod 24):** the framing phase is exp(2πi·c/24); T-matrix
  eigenvalues e^{2πi(h_a − c/24)}. Requires full RCFT/MTC data (all
  conformal weights), i.e. strictly finer than mod 8. The corpus's
  standing refusal to claim c mod 24 is CONFIRMED CORRECT by the
  primary sources.

**The concrete identification (from Wang–Wang's own table):** the
rank-1, p = 2 case with σ = 1 is the **semion** model — A = ℤ/2,
q(1) = 1/4, θ = i, (1 + i)/√2 = e^{2πi/8}, realized by SU(2)₁ (and
its conjugate by (E7)₁, c ≡ 7). **The crystal's anomaly class, as an
abelian anyon theory, is the semion — c ≡ 1 mod 8, the SU(2)₁ WZW
class.** This gives the ζ₈ item a citable CFT address at exactly the
granularity the mathematics supports, and no finer.

## (2) "Symplectic spinor": real term, OUR extension to finite

- The term is Kostant's: "Symplectic Spinors," Symposia Mathematica
  XIV, 139–152, Academic Press, 1974 (MR0400304). Standard usage
  (nLab): the Segal–Shale–Weil metaplectic representation of
  Mp(2n, ℝ) — an exclusively REAL/archimedean construction.
- The FINITE Weil representation literature (Bolt–Room–Wall 1961;
  Gurevich–Howe; char-2 Weil arXiv:0808.1664; finite-abelian Weil
  arXiv:1010.3528) NEVER uses the phrase. Applying "symplectic
  spinor" to the finite Weil representation is this program's
  coinage-by-analogy, not attested usage.
- R62's citation duty: cite Kostant 1974 for the name and the real
  content; flag the finite application as our extension. Matches and
  sharpens the corpus's prior "UNSOURCED, terminology pending"
  status — now confirmed empty by a targeted finite-field search.

## Standing corrections this enables

- The ζ₈/anomaly item can now be stated as: "the crystal's Milgram
  class is the semion (c ≡ 1 mod 8, SU(2)₁), by Gauss–Milgram; mod 24
  deliberately unclaimed" — one sentence, fully sourced.
- Note the pleasing consistency with the reasoner's order-8 hygiene
  rule: the semion is the ORDER-8 primitive case (θ = i, ζ₈ phase),
  not a two-valued object.

## Refinement (2026-09-25) — the realisation behind the semion

The domain's `S, T` (lit_sweep35 §3) are the complex conjugate of the modular data of the rank-one
lattice theory `V_{√nℤ}`: its `n` characters `θ_j/η`, `h_j = j²/2n`, satisfy `χ(−1/τ) = Sχ(τ)`,
`χ(τ+1) = e^{2πi(h_j−1/24)}χ(τ)`, and `(ST̃)³ = S²` exactly while `(ST)³ = ζ₈S²` without the `c/24`
phase (`experiments/string_dictionary_narain.py` (A), `n = 8, 16, 32`). At `n = 2` this is `SU(2)₁`,
the semion above. So "mod 24 deliberately unclaimed" sharpens to **`c = 1` in the minimal
realisation (one compact boson)** — with the fence that modular data alone fix only `c mod 8`. See
`notes/STRING_DICTIONARY_NARAIN_20260925.md` §2.
