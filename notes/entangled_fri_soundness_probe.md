# Entangled-prover soundness of FRI folds: literature probe

*2026-07-24. Scope: a hypothetical **split-prover** Crystalline IOP, not ordinary
single-prover FRI/STARK post-quantum security. Required context:
`bell_soundness.md`, `machine_quantum_capabilities.md` §D, and
`polarization_processing.md`.*

## Verdict -- read first

> **Ledger verdict: [PROOF GAP ONLY] (an [OPEN HARD] theorem problem).** I found no
> published entangled-prover-sound formulation of **FRI, DEEP-FRI, STIR, WHIR, or a
> univariate Reed--Solomon-proximity IOP**. In particular, no source proves a
> bound on the entangled value of the Crystalline point-vs-angle / even--odd fold
> game. Nor did the targeted primary-paper search find a cheating entangled
> strategy or a separation for that game. Thus there is **not** an established
> attack, and there is **not** a repaired FRI construction: classical soundness
> simply does not establish the desired two-prover claim.

This must not be conflated with “post-quantum FRI.” The latter usually means a
*single computational quantum prover* plus quantum-safe commitments/hash
assumptions. It is different from two non-communicating devices with arbitrary
shared entanglement, whose acceptance probability is the nonlocal-game value
`omega*(G)`.

The closest positive literature is powerful but does not instantiate the fold:
two-prover low-**individual**-degree / tensor-code line-vs-point tests are
quantum-sound. They provide a possible *replacement target*, not a black-box
lifting theorem for univariate FRI folding.

## 1. What is actually known to be quantum-sound

1. **Three-prover multilinearity.** Ito--Vidick prove a multilinearity test
   sound against entangled provers (and use it for `NEXP subseteq MIP*`);
   this is a special, multi-prover property test, not FRI [IV12].
2. **Low individual degree (LID).** Ji--Natarajan--Vidick--Wright--Yuen
   (JNVWY) prove that two players passing the LID test are approximately
   governed by a measurement whose outcomes are low-*individual*-degree
   polynomials. This was enough to rederive the MIP* complexity consequences,
   including `MIP* = RE` [JNVWY20].
3. **Tensor codes.** JNVWY prove quantum soundness of the augmented
   axis-parallel line-vs-point test for every interpolable base code `C` and
   tensor power `C^tensor m`, also in the commuting-operator model
   [JNVWY22]. With RS as `C`, this covers a *tensor-product RS-code
   membership test*, hence LID; it is not an IOPP for a one-dimensional RS
   word and is not FRI's recursive quotient/fold transcript.
4. **Quantum-state tests / games PCP.** Natarajan--Vidick's quantum
   low-degree machinery builds entanglement tests and a games-QPCP result
   [NV18]. It is adjacent motivation, not a theorem about a conventional
   RS-proximity IOP.

The relevant guarantee is structural: a near-winning strategy must be close to
a common polynomial/codeword measurement. A classical estimate of agreement
after a random FRI fold does not prove that measurement-extraction statement.

## 2. What does *not* transfer

The historical warning is unusually direct. A mistake in Vidick's 2016
quantum-sound low-degree analysis propagated to subsequent uses, including the
first `MIP* = RE` posting. JNVWY state that it affects the claimed ordinary
low-degree result and give LID as the replacement [JNVWY20, §1.1]. The older
arXiv:1302.1242 point-vs-plane analysis is not, in any event, a theorem for a
generic point-vs-angle/FRI-fold game; its abstract cannot supply the required
quantum-soundness reduction.

Consequences for Crystalline:

- The classical FRI/RS facts -- per-round agreement, correlated agreement,
  proximity gaps, and round-by-round soundness -- quantify deterministic or
  classically randomized oracle answers. They do **not** bound `omega*(G)`.
- Calling point-vs-angle an “oracularized low-degree test” is only an analogy.
  A reduction to the *specific augmented tensor-code/LID test*, preserving
  completeness, soundness parameters, transcript timing, and commitments,
  would be needed before importing JNVWY22.
- FRI's special feature is an adaptive sequence of random folds and newly
  committed layers. The published LID/tensor tests query a different
  line/point geometry; no cited theorem bridges those models.

## 3. Status of named RS IOPPs

FRI is a single-prover Fast RS IOPP [BBHR18]; DEEP-FRI strengthens its
classical soundness analysis [BKS20]. STIR is an RS IOPP [ACFY24], and WHIR
is an IOPP for constrained RS codes [ACFY25]. Their stated theorems concern
ordinary IOPP soundness/query complexity, not entangled nonlocal-game
soundness. Targeted searches for `"FRI" entangled provers`, `"STIR" entangled
provers`, `"WHIR" entangled provers`, quantum-sound RS proximity, and quantum
IOPP entangled provers found no primary-paper theorem for the requested model.

There is a related but separate 2025 result: a public-coin IOP compiled by
interactive BCS with a **collapsing vector commitment** is sound against a
computational quantum adversary [LMS25]. This helps a conventional
single-prover, quantum-safe compilation. It neither turns two spatially split
devices into one prover nor bounds their information-theoretic `omega*(G)`.

## 4. Concrete fold-game hazard

For a fibre `{x,-x}` and `y=x^2`, let the point prover return `(a,b)` and the
angle prover return `c`. The verifier accepts when

```
c = (a+b)/2 + gamma*(a-b)/(2x).                 (fold consistency)
```

An entangled cheat would use a shared state and question-indexed POVMs:
`A_x` outputting `(a,b)` and `B_(gamma,y)` outputting `c`. It must make the
above affine relation hold with high average probability while avoiding any
single global low-degree word (and, across layers, avoiding one globally
consistent committed fold transcript). No-signaling forces `A_x`'s marginal to
ignore `gamma`, but does **not** make the different `B_(gamma,y)` measurements
jointly measurable or classical. Precisely that missing “gluing to one word”
step is where quantum low-degree analyses do substantial work.

No known attack was located. Do not infer safety from that absence: constructing
an explicit noncommuting strategy is not required to show the proof is missing.
Conversely, do not infer an attack from the Vidick error: it invalidates a
proof, not the test by exhibiting a counterstrategy.

**Protocol precondition.** A bare one-round affine equation is classically
unsound as a proximity test: after seeing `gamma`, an unconstrained angle
prover can return the exact fold of an arbitrary far word. The hypothetical
game must retain FRI's layer commitments, challenge-before-next-layer timing,
binding/opening checks, and terminal low-degree condition. The entangled gap
remains *after* those classical safeguards are specified.

## 5. What would constitute a repair

Do not label a construction “[REPAIRED]” unless it supplies one of:

1. a direct robust theorem `omega*(G_fold) <= 1-epsilon` for the complete
   committed multi-layer fold game; or
2. a parameter-preserving compiler/reduction from that game to the
   JNVWY22 augmented tensor-code test (or another explicitly quantum-sound
   test), including adaptive commitments; or
3. a redesigned split-prover protocol whose algebra is the published
   tensor-code/LID test rather than FRI's point-vs-angle fold.

Until then: retain `machine_quantum_capabilities.md` §D's “attack surface, not
feature” wording; cite this note rather than suggesting FRI inherits NV/JNVWY
soundness.

## Sources (primary unless marked)

- [IV12] Ito, Vidick, *A multi-prover interactive proof for NEXP sound
  against entangled provers*, arXiv:1207.0550 (FOCS 2012).
- [JNVWY20] Ji, Natarajan, Vidick, Wright, Yuen, *Quantum soundness of the
  classical low individual degree test*, arXiv:2009.12982 (2020).
- [JNVWY22] Ji, Natarajan, Vidick, Wright, Yuen, *Quantum soundness of
  testing tensor codes*, FOCS 2021 / Discrete Analysis 2022,
  arXiv:2111.08131.
- [NV18] Natarajan, Vidick, *Low-degree testing for quantum states, and a
  quantum entangled games PCP for QMA*, arXiv:1801.03821 (FOCS 2018).
- [BBHR18] Ben-Sasson, Bentov, Horesh, Riabzev, *Fast Reed--Solomon IOPPs*,
  ICALP 2018.
- [BKS20] Ben-Sasson, Kopparty, Saraf, *DEEP-FRI: Sampling Outside the Box
  Improves Soundness*, arXiv:1903.12243.
- [ACFY24] Arnon, Chiesa, Fenzi, Yogev, *STIR*, CRYPTO 2024,
  ePrint 2024/390.
- [ACFY25] Arnon, Chiesa, Fenzi, Yogev, *WHIR*, EUROCRYPT 2025,
  ePrint 2024/1586.
- [LMS25] Lombardi, Ma, Spooner, *Quantum Rewinding for IOP-Based Succinct
  Arguments*, arXiv:2411.05360 / ePrint 2025/947.
