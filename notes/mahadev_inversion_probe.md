# Mahadev inversion probe: can a public μ_n crystal certify a quantum prover?

*2026-07-24. Research note for `machine_quantum_capabilities.md` §E. Required
companions read: `pq_crystals_connections.md`, `pq_security_lens.md`,
`quantum_shor_synthesis.md`, `can_we_do_shor.md`, `bell_soundness.md`.
Tags: **[VERIFIED source]** primary paper fetched/read; **[GROUNDED]** direct
consequence of the stated protocol or corpus theorem; **[ANALOGY]** useful
structural correspondence only; **[NO-BRIDGE]** a specifically identified
missing primitive/reduction. Scope: single-prover, all-classical communication
CVQC, not MIP*/trusted-centre verification.*
---
## 0. Verdict first
> **Mahadev's inversion is not “lattices verify quantum” in the loose sense:
> it is a computational binding mechanism for quantum measurements.** The
> verifier samples a *secret-trapdoor*, dual-mode, (noisy) claw-free family,
> makes the quantum prover commit to a claw superposition, then uses the
> trapdoor to decode/check a basis-dependent answer. The 2018 full
> instantiation is quantum-hard LWE with a superpolynomial noise ratio.
> [VERIFIED source: Mahadev 2018, Thms. 1.1–1.2]
> **Our RS/FRI crystal does not supply that mechanism.** Its μ_n, code,
> proximity, and list bounds are public information-theoretic facts against an
> unbounded prover; its STARK hash layer binds a *classical transcript*, but
> exposes no verifier-only inverse and no hidden claw. Thus it can verify a
> classical computation, including against a quantum prover at the IOP layer,
> but cannot by itself force a quantum prover to perform incompatible-basis
> measurements of one committed quantum state. [GROUNDED] [NO-BRIDGE]
> **LWE is not logically necessary to the abstract Mahadev template, but is
> presently the mature post-quantum instantiation for full CVQC.** There are
> non-lattice *candidate* TCFs from isogeny/group actions and generic
> “any-TCF” routes; neither is a hash-only, code-based, or public μ_n/FRI
> construction. A hash may compile/shorten a protocol in the QROM, not replace
> its trapdoor primitive. [VERIFIED source] [NO-BRIDGE]
---
## 1. What Mahadev 2018 actually assumes
### 1.1 The abstract theorem: more than ordinary collision resistance
Mahadev's abstract CVQC theorem assumes an **extended trapdoor claw-free
family** (eTCF), not merely “LWE” and not merely a collision-resistant hash.
For the measurement protocol this packages:
1. **Claw mode.** Two efficiently evaluable injective branches have matching
   (in the real construction, approximate/noisy) ranges. A public-key holder
   cannot find both preimages of an image, while the verifier's trapdoor
   recovers them. [VERIFIED source: Mahadev §2.1, §4]
2. **Injective mode.** A trapdoor-injective pair has disjoint images, so the
   verifier can decode the computational-basis bit. Its public key is
   computationally indistinguishable from a claw-mode key (**injective
   invariance / dual mode**). [VERIFIED source: Mahadev §2.1.2, §4]
3. **Adaptive hardcore-bit properties.** The efficient quantum prover cannot
   jointly furnish a valid preimage and the needed parity
   `d·(x_0 xor x_1)` of its partner, even though an honest coherent claw state
   yields the relevant Hadamard-basis relation. These are stronger than
   claw-freeness and are used to neutralize basis-adaptive deviations.
   [VERIFIED source: Mahadev §2.1.1, §§4–6]
4. **Efficient coherent evaluation and trapdoor inversion.** The prover can
   evaluate the public functions in superposition; the classical verifier can
   generate the key/trapdoor and invert/check classically. This asymmetry, not
   “a hard problem” alone, is the usable resource. [GROUNDED]
The protocol asks the prover to send an image `y`; in claw mode, an honest
prover thereby retains a state proportional to
`alpha_0|0,x_0> + alpha_1|1,x_1>`. After a randomly selected test or
measurement branch, the trapdoor lets the verifier check/decode either
standard- or Hadamard-basis evidence. The soundness conclusion is an
*extracted quantum state* whose requested measurement distribution explains
the accepted transcript (up to the protocol's allowed deviation), not a claim
that the verifier has classically simulated the computation. [VERIFIED source:
Mahadev §§1.2–1.3, §2; Bartusek et al. 2022 §2.2]
The final BQP verifier reduces the computation to local-Hamiltonian energy
estimation, which only needs the relevant standard/Hadamard measurements.
[VERIFIED source: Mahadev §1.2]
### 1.2 The concrete 2018 assumption
The paper proves:
`extended TCF  =>  BQP = QPIP_0`
and then constructs that eTCF assuming **LWE with superpolynomial noise ratio
is hard for efficient quantum machines**. This is the exact stated
instantiation; replacing it in prose by generic “standard LWE” silently
weakens/changes the cited theorem. [VERIFIED source: Mahadev Thms. 1.1, 1.2,
8.1]
The construction uses LWE trapdoors plus the LWE distributional/noise machinery
needed for its noisy functions, dual mode, and adaptive-hardcore proof. Hence
the lattice is not decorative: it supplies the secret/public asymmetry and the
particular measurement-binding proof. [VERIFIED source: Mahadev §§4, 8]
**Terminology fence.** The protocol is a *computational argument* against
efficient quantum cheating provers. It does not inherit the
information-theoretic/unbounded-prover status of an RS proximity test.
[GROUNDED]
---
## 2. Assumption landscape: what is and is not a closer alternative
### 2.1 Hashes: shell, not replacement

- Alagic–Childs–Grilo–Hung make a Mahadev-type protocol non-interactive with
  setup using parallel repetition and Fiat–Shamir **in the QROM**, but security
  remains under quantum-hard LWE (and their ZK variant additionally uses
  circuit-private FHE). [VERIFIED source: ePrint 2020/1422, abstract, Thm. 1.3]
- The linear-time CVQC protocol likewise assumes post-quantum NTCFs (notably
  LWE-instantiable); its random oracle/hash is an extra QROM tool.
  [VERIFIED source: Zhang 2022, Thm. 1.1]
- Kalai–Mansour–Chung–Vadhan–Yuen's *Simpler Proofs of Quantumness* uses a
  random oracle to relax adaptive-hardcore requirements **given a TCF**. It
  explicitly lists eliminating the trapdoor / obtaining public verification as
  open, and discusses proof-of-quantumness rather than a hash-only full CVQC.
  [VERIFIED source: arXiv:2005.04826 §§1, 3, “Open Problems”]

Therefore a Merkle/Fiat–Shamir “hash shell” is closer operationally to STARKs,
but it is not a Mahadev substitute: it has public evaluation and no
verifier-only claw inversion. No hash-based *standalone* CVQC construction was
located in the primary literature searched. [GROUNDED] [NO-BRIDGE]

### 2.2 Code-based: no located full-CVQC instantiation

No primary source located in the targeted searches gives a code-based
post-quantum NTCF/eTCF (with trapdoor, dual mode, and adaptive hardcore
property) instantiated from a standard code-based assumption, nor a
code-based full single-prover CVQC. This is a **literature-search negative**,
not an impossibility theorem. [NO-BRIDGE]

Our Reed–Solomon code is especially not such an assumption: its codewords,
evaluation domain, and local tests are deliberately public and efficiently
decodable/testable; the soundness theorem counts *all* witnesses rather than
hiding one from a bounded adversary. [GROUNDED; `pq_security_lens.md` §1]

### 2.3 Groups: distinguish generic TCFs, candidate PQ groups, and μ_n

- **Abstractly, LWE is not essential.** A recent compiled-nonlocal-games result
  states a route to CVQC from *any plain TCF*, conditional on its additional
  compiler ingredients. This broadens the primitive interface; it does not
  make a public group a TCF. [VERIFIED source at abstract level: ePrint
  2024/1829]
- **Non-lattice candidate:** Hhan–Kwon–Morimae–Yamakawa propose almost-2-to-1
  TCFs from conjectured isogeny-based group-action/LHS assumptions, with a
  weaker direct-product adaptive-hardcore result; they demonstrate a
  computational qubit test and leave the stronger XOR amplification
  conjectural. This is promising evidence against “only lattices can ever do
  it,” not a finished Mahadev-2018 replacement. [VERIFIED source: ePrint
  2022/1775 §§1–2]
- **Classical multiplicative groups are not PQ candidates.** Factoring/DDH/
  discrete-log trapdoors are defeated by Shor, so they cannot secure soundness
  against the quantum prover Mahadev must resist. A 2024 DDH + knowledge-
  assumption proof of quantumness is not a post-quantum alternative.
  [VERIFIED source: arXiv:2405.15736, abstract]
- **Our `μ_n subset F_p^×` is farther still.** Its order, roots, and
  factorization are public by setup; it is a smooth finite-field domain, not
  an unknown-order group nor a secret isogeny action. [GROUNDED;
  `quantum_shor_synthesis.md`, `can_we_do_shor.md`]

---

## 3. The structural obstruction for a Crystalline Mahadev inversion

| Mahadev needs | RS/FRI crystal provides | verdict |
|---|---|---|
| verifier-held secret trapdoor that inverts a public image | public evaluations/folds and public algebra | **absent** [NO-BRIDGE] |
| a hard-to-find claw / hidden relation for QPT | an explicit, public cyclic domain and classified code structure | **opposite epistemics** [GROUNDED] |
| dual-mode keys hiding which measurement regime is enforced | public verifier challenges; hash-derived challenges only | **absent** [NO-BRIDGE] |
| adaptive-hardcore relation binding incompatible measurements | unbounded-prover proximity/list soundness | **different security type** [NO-BRIDGE] |
| extraction of one underlying quantum state | acceptance of a classical low-degree/proximity transcript | **not implied** [NO-BRIDGE] |

FRI's random fold challenge does bind a *classically committed oracle* to
local algebra, and the Merkle layer prevents rewriting opened locations under
its hash assumption. But neither operation creates a claw state
`|x_0>+|x_1>` whose two descriptions are hidden from the prover and recoverable
only by the verifier. Making `x -> x^2` or an RS fold secret would not fix
this: the resulting map is not automatically dual-mode, trapdoor-invertible,
claw-free against QPT, or adaptive-hardcore. [GROUNDED] [NO-BRIDGE]

This is also why Shor-immunity is not a CVQC resource. We correctly advertise
no hidden period in `μ_n`; Mahadev requires a different hidden relation, held
by the verifier, precisely to constrain a quantum prover. “No secret for Shor”
and “a verifier secret secure from QPT” are opposite design choices.
[GROUNDED]

**Conditional research route, not protocol claim.** One could graft a
post-quantum eTCF/TCF commitment layer onto an RS/FRI verifier and use the
crystal for classical subclaims or transcript compression. That would be a
hybrid using an *external* computational primitive; it is not certification
from the crystal family itself. A publishable claim needs an explicit
post-quantum eTCF construction on a stated cyclotomic/multiplicative object
and proofs of trapdoor inversion, dual mode, and the required hardcore
properties. [NO-BRIDGE]

The entangled-prover caveat remains separate: a split-prover FRI/low-degree
deployment would need quantum-sound analysis; classical soundness does not
transfer automatically. It neither supplies nor removes Mahadev's single-
prover trapdoor requirement. [GROUNDED; `bell_soundness.md` §5]

---

## 4. Replace the slogan with a three-tag ledger

**[GROUNDED] Two distinct mechanisms presently certify different things.**
LWE-based eTCFs give a classical verifier computational leverage over an
efficient quantum prover's measurements; RS/FRI proximity gives an
information-theoretic verifier guarantee about a classical oracle/transcript,
with hash/QROM assumptions only in its compilation shell. Both can be
post-quantum in their applicable senses, but the guarantees differ.

**[ANALOGY] “Two crystal families divide the labor of certainty.”** Lattice
crypto and multiplicative/cyclotomic coding both organize algebraic structure,
and their deployed hash/field machinery may coexist. Calling their respective
roles a division of labor is a good mnemonic only if it means “different
certification mechanisms,” not a common theorem or interchangeable substrate.

**[NO-BRIDGE] No reduction turns our counting fact into Mahadev binding.**
There is no demonstrated map from `Λ_max`, RS folds, or cyclotomic splitting
to a quantum-hard trapdoor claw-free/dual-mode family, adaptive hardcore bit,
or extracted-state measurement theorem. Nor does a STARK hash shell furnish
one. Do not state or imply that LWE security follows from our crystals, that
our crystals yield CVQC, or that “crystal” identifies a shared security
assumption.

**Paper-safe replacement for §E.**
> *Classical verification of quantum computation currently uses a different
> resource from Crystalline: Mahadev's construction instantiates a
> trapdoor, dual-mode claw-free measurement commitment from quantum-hard LWE.
> Crystalline's RS/FRI core instead certifies classical oracle structure by
> information-theoretic counting on a public multiplicative domain. The common
> “crystal” language is an analogy of ordered algebraic substrates, not a
> reduction: no Mahadev-style trapdoor is presently supplied by the public
> `μ_n` crystal or its hash shell.*

---

## 5. Source ledger

1. U. Mahadev, *Classical Verification of Quantum Computations*, FOCS 2018,
   arXiv:1804.01082. §§1–2, 4, 7–8; Thms. 1.1, 1.2, 7.6, 8.1. [VERIFIED source]
2. G. Alagic, A. Childs, A. Grilo, S.-H. Hung, *Non-interactive classical
   verification of quantum computation*, TCC 2020, ePrint 2020/1422.
   [VERIFIED source]
3. H. Zhang, *Classical Verification of Quantum Computations in Linear Time*,
   FOCS 2022, arXiv:2202.13997. [VERIFIED source]
4. Y. T. Kalai et al., *Simpler Proofs of Quantumness*, TQC 2020,
   arXiv:2005.04826. [VERIFIED source]
5. J. Hhan et al., *Candidate Trapdoor Claw-Free Functions from Group Actions
   with Applications to Quantum Protocols*, ePrint 2022/1775. [VERIFIED source]
6. R. Coladangelo et al., *Compiled Nonlocal Games from any Trapdoor Claw-Free
   Function*, ePrint 2024/1829. [VERIFIED at abstract level]
7. A. Bartusek et al., *Succinct Classical Verification of Quantum
   Computation*, arXiv:2206.14929 §2.2–2.4 (clean measurement/extraction
   formulation). [VERIFIED source]

## 6. Claim ledger

| claim | tag |
|---|---|
| Mahadev abstractly needs eTCF; concrete 2018 route = quantum-hard superpoly-noise LWE | [VERIFIED source] |
| eTCF needs trapdoor inversion, claw/injective modes, key indistinguishability, and adaptive-hardcore structure | [VERIFIED source] |
| hash/QROM CVQC variants retain NTCF/LWE base; hash does not provide the trapdoor | [VERIFIED source] |
| no located hash-only/code-based/full-CVQC alternative | [NO-BRIDGE: search negative, not impossibility] |
| generic TCF routes and isogeny-action candidate prevent a “LWE logically essential” claim | [VERIFIED source] |
| public RS/FRI `μ_n` has no Mahadev primitive; a hybrid would import it | [GROUNDED] [NO-BRIDGE] |
| “two crystal families” is a mnemonic, not common security theorem | [ANALOGY] |
