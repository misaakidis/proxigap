# Fold tower vs. Petz recovery: a pun-guarded probe

*2026-07-24. Charge: test whether one FRI/block-spin fold is technically a Petz
recovery of one holographic layer. Sources read: `machine_has_a_hamiltonian.md`
§2; `ads_cft_connection.md`; `holography_connection.md`;
`holographic_past_threshold.md`; `polarization_processing.md`. Literature pass:
Pastawski–Yoshida–Harlow–Preskill (HaPPY, arXiv:1503.06237); Cotler–Hayden–
Penington–Salton–Swingle–Walter (universal recovery, arXiv:1704.05839);
Chen–Penington–Salton (Petz, arXiv:1902.02844); Ben-Sasson–Bentov–Horesh–
Riabzev (FRI, ICALP 2018).*

**Tags:** `[EXACT]` same mathematical object · `[VERIFIED]` primary-source
claim · `[ANALOGY]` structural rhyme only · `[NO-BRIDGE]` proposed transfer
fails · `[OPEN]`.

---

## 0. Verdict first

> **The default hypothesis survives: “fold = Petz recovery of one holographic
> layer” is a metaphor, not a technical identification. `[NO-BRIDGE]`** A HaPPY
> radial layer is an isometric *encoder* (a contracted perfect-tensor network).
> The Petz/twirled-Petz map is a reference-state-dependent CPTP *recovery* for
> the **effective channel obtained after erasing part of the encoded boundary**.
> FRI's fold is instead a public-challenge-indexed deterministic algebraic
> quotient/projection on evaluations; its verifier checks forward consistency
> and low-degree proximity, rather than recovering a pre-fold word after noise.

The true common content is narrower: both organize information by a radial/RG
scale, and both may be described using maps between layers. That is enough for
the existing block-spin/RG reading, but not enough to import Petz guarantees,
complementary recovery, or entanglement-wedge language into FRI soundness.

---

## 1. What one holographic layer actually is

### 1.1 HaPPY: tensor/isometry first; recovery second `[VERIFIED]`

A perfect tensor, viewed across any balanced bipartition, is an isometry. On a
hyperbolic tiling, contracting these tensors gives a global encoding isometry

`V : H_bulk -> H_boundary`.

A radial shell is therefore a piece of this **forward encoding network**. In
the exact HaPPY toy code, a sufficiently large boundary region `A` can decode a
bulk operator in its greedy entanglement wedge: tensor perfectness lets one
move that operator through local tensors. The greedy algorithm is an explicit
exact tensor-network decoder, built from inverses/adjoints of isometric tensor
maps. It is not normally named a Petz map.

To pose recovery, first make an *erasure channel* from the encoding:

`N_A(rho) = Tr_{A^c}(V rho V†)`.

For a full-rank reference state `sigma`, the Petz recovery is

`R_{sigma,N_A}(X) = sigma^(1/2) N_A†(N_A(sigma)^(-1/2) X
                     N_A(sigma)^(-1/2)) sigma^(1/2)`.

It is a CPTP map on the appropriate supports. Exact recovery is tied to
equality of relative entropy under `N_A`; approximate recovery is controlled
by the relative-entropy loss. Cotler et al. use a universal/twirled Petz map
for approximate entanglement-wedge reconstruction; Chen–Penington–Salton show
ordinary Petz suffices for a fixed finite-dimensional code space, with
nonperturbatively small error in their setting. `[VERIFIED]`

**Therefore:** “one radial layer” and “one Petz map” are different categorical
objects. The former is a component of `V`; the latter is a decoder constructed
from the *whole chosen noisy channel* `N_A`, its adjoint, and `sigma`.

### 1.2 Complementary recovery `[VERIFIED]`

Operator-algebra QEC says: if logical algebra `M` is reconstructible on `A`,
then its commutant `M'` is reconstructible on `A^c` (up to a center in the
holographic setting). This is a statement about **two complementary physical
boundary subsystems**, erasures, and logical operator algebras. Multiple
boundary representatives act as the *same* bulk operator: redundancy, not a
list of competing bulk states.

This preserves the corpus fences: wedge threshold = loss/erasure; FRI/list
threshold = adversarial symbol error and proximity. Below a wedge threshold,
information is inaccessible; beyond unique decoding, one received word can
have many candidate codewords. `erasure != error`; `redundancy != ambiguity`.

---

## 2. What one FRI fold is `[EXACT, corpus]`

For the involution pair `{x,-x}`, write uniquely

`f(x) = f_even(x^2) + x f_odd(x^2)`.

With public round challenge `gamma`, the folded polynomial is

`f_gamma(y) = f_even(y) + gamma f_odd(y)`,  where `y = x^2`.

Equivalently, the layer maps paired evaluations on `mu_n` to a word on
`mu_(n/2)` by a challenge-indexed linear combination. It halves the honest
degree bound and is checked by local consistency queries. This is exactly the
even/odd splitting and challenge recombination called a polarizing beam
splitter in `polarization_processing.md`: split two coordinates, then project
onto a challenge-selected axis. `[EXACT]`

It is also a real-space/block-spin coarse-graining in the limited, stated
sense of `machine_has_a_hamiltonian.md` §2. `[ANALOGY + corpus THM]`

---

## 3. Shape comparison: why the proposed identity fails

| test | holographic Petz / HaPPY | FRI fold | verdict |
|---|---|---|---|
| primitive map | isometry `V`, then CPTP `N_A` and recovery `R` | deterministic linear map indexed by `gamma` | distinct |
| direction | encode bulk outward; recover after **erasure** | coarse-grain word inward; verify a claimed next word | opposite task |
| extra datum | density-matrix prior `sigma`; adjoint; support inverses | public field challenge `gamma` | prior != challenge |
| success criterion | state/operator fidelity; relative entropy | distance to RS / IOPP acceptance | no common bound |
| non-injectivity | noise restricted to a code subspace | intentional degree-reducing projection | different kernel meaning |

One can always embed a finite classical function into a quantum channel after
choosing an encoding of symbols as basis states. That does **not** make the
FRI operation Petz: a Petz inverse would additionally require a probability
prior on input words and would return a posterior distribution/Bayesian
retrodiction, not FRI's challenge-folded word. A linear-map adjoint is also
not by itself a Petz map: the sandwich factors, normalization, quantum state
space, and relative-entropy statement are load-bearing.

Thus the even/odd split has a superficial “two legs -> one leg” tensor shape,
but FRI recombination is a randomized algebraic test, not loss reversal. The
nearest formal classical cousin of Petz is Bayes inversion of a stochastic
channel, not an FRI fold. `[NO-BRIDGE]`

---

## 4. Complementary recovery: any export to FRI soundness?

**No quantitative transfer. `[NO-BRIDGE]`**

- `f_even` and `f_odd` are not complementary *access regions*. They are two
  algebraic coordinates extracted from the same paired evaluations; FRI uses
  both to form one challenged combination.
- There is no encoded quantum logical algebra, commutant, no-cloning
  constraint, erasure model, or reconstruction-from-either-complement theorem
  in the FRI layer.
- FRI soundness bounds an adversary's probability of maintaining consistency
  while far from a Reed–Solomon code. Complementary recovery bounds which
  operators survive loss of boundary subsystems. Their relevant norms and
  error models differ.

The only safe reusable sentence is: *both constructions localize a
global condition through a hierarchy of maps.* This supplies no proximity-gap
lemma, no list-size bound, and no replacement for FRI's correlation/soundness
analysis. The existing RS/MDS-to-perfect-tensor bridge remains real, but it
concerns the code family and MDS **erasure** property, not the folding protocol.

---

## 5. Literature check: FRI fold -> holographic recovery?

Targeted searches for `"FRI" "Petz map"`, FRI with holographic tensor-network
recovery, and list-decoding/non-isometric holography found no cited paper
making this connection. The FRI primary paper describes folding as FFT-like
degree reduction for an IOPP; Petz papers describe reconstruction after
restriction/erasure of holographically encoded quantum states. “Folding” also
appears in unrelated tensor-network simulation algorithms, so that word is
not evidence of a bridge. `[NO-PRECEDENT FOUND; absence is not a theorem]`

---

## 6. Ledger and placement

| claim | status | use |
|---|---|---|
| HaPPY layer = perfect-tensor isometric encoding; greedy exact recovery | `[VERIFIED]` | accurate background |
| Petz = recovery for `N_A = Tr_Ac o V`, not radial encoder | `[VERIFIED]` | main corrective |
| Petz/FRI identity or Petz-derived soundness | `[NO-BRIDGE]` | do not claim |
| fold = exact even/odd split + gamma recombination | `[EXACT]` | retain polarization reading |
| fold tower = RG/radial structural rhyme | `[ANALOGY]` | retain, label |
| complementary recovery => FRI gap/list theorem | `[NO-BRIDGE]` | do not import |
| FRI–holographic-recovery literature bridge | `[NO-PRECEDENT FOUND]` | no citation claim |

**Paper rule:** do not call a fold a recovery map, Petz map, entanglement-wedge
decoder, or quantum channel. If desired in notes: “The fold tower has an
RG/radial organization analogous to tensor-network holography; unlike
holographic recovery, each fold is a classical challenge-indexed proximity-test
operation.” This is the strongest accurate formulation.

## Sources

- F. Pastawski, B. Yoshida, D. Harlow, J. Preskill, *Holographic quantum
  error-correcting codes*, JHEP 06 (2015) 149, arXiv:1503.06237.
- J. Cotler et al., *Entanglement Wedge Reconstruction via Universal Recovery
  Channels*, Phys. Rev. X 9 (2019) 031011, arXiv:1704.05839.
- C.-F. Chen, G. Penington, G. Salton, *Entanglement Wedge Reconstruction using
  the Petz Map*, JHEP 01 (2020) 168, arXiv:1902.02844.
- E. Ben-Sasson, I. Bentov, Y. Horesh, M. Riabzev, *Fast Reed-Solomon
  Interactive Oracle Proofs of Proximity*, ICALP 2018.
