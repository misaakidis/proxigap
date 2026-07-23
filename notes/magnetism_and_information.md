# Magnetism and information: the Sourlas bridge, and C1 as the worst-case Nishimori-line principle

*2026-07-23, physics-and-coding-literate research agent. Charge: capture the EXACT bridge between
magnetism and information as it bears on DECODING (Sourlas: decoding IS the statistical mechanics of
a magnet), state the honest C1 <-> Nishimori-line framing, and fence the analogy so a magnetic
parameter can never masquerade as a coding one. C1 (HANDOFF §2): over the prime disorder `p`, the
worst-case list size `Λ_max` equals the annealed/typical value up to a sparse, classified, bounded
exceptional family of primes ("no glass phase"), holding PAST the Johnson radius (internal name: the
"melting curve").*

*Companions and axis-distinction: `natural_crystal_self_averaging_conjecture.md` (the PHYSICAL
companion conjecture — AT line <-> Johnson, self-averaging, frustration; this note matches its fence
discipline and shares the "undersells the difficulty" honesty pattern), `glass_reading_of_self_averaging.md`
(C1 = "arithmetic is a fluid, not a glass"), `glass_self_averaging.md` §2.1 (the input-axis vs
parameter/prime-axis authority — this note is on the PRIME axis), `incomplete_splitting_delineation.md`
(the Frobenius engine `f = ord_n(p)`, rank collapse `φ(n) → 1`), `audit_norm_per_rung_PROMOTED.md` §1
(`Λ_max` / condensate), `lit_crypto_physics_transfer.md` (the Sourlas–Merhav–Mézard–Montanari lineage
as an organizing principle, NOT a proof), `beyond_silicon_and_the_algebraic_formula.md` /
`symmetry_class_computer.md` (the analog-optimizer / compute≠certify fence reused in §3.4).*

**Tagging legend (every line carries one).**
`[BRIDGE, cited]` = an EXACT, established equivalence verified at source this session (a theorem/framework
of the field, not our invention). `[PHYSICS, cited: author year]` / `[CS, cited: author year]` = a
physics / coding fact verified at source. `[ANALOGY]` = a transfer of shape onto our domain (not itself
a theorem about `μ_n`); `[ANALOGY, sharp]` = a tight, load-bearing correspondence. `[SEQUEL]` = machine /
materials-frame material, not the paper. `[CONJECTURE]` = C1 itself. `[UNVERIFIED]` = stated, not
confirmed; asserted nowhere as fact.

---

## 0. The bridge, one line

> **[BRIDGE, cited: Sourlas 1989]** Decoding an error-correcting code IS the statistical mechanics of a
> magnet: the code's parity checks are multi-spin couplings of a (spin-glass) Hamiltonian, the received
> word is a quenched random field, and decoding is a ground-state (`T=0`) or thermal-average
> (finite-`T`) computation on that Hamiltonian. The code's error threshold is a phase transition.

What this note claims is a **framework** bridge and a **sharp analogy**, in that order:

- **A [BRIDGE, cited].** The Sourlas dictionary — *decoding-as-statistical-mechanics* — is exact and
  established. It transfers to us as a **framework** (a licence to read `Λ_max`, the melting curve, and
  the prime disorder in magnetic language), and **no more**: Sourlas/Nishimori is **average-case** over
  **random / LDPC / random-linear** code ensembles, whereas our contribution is **worst-case** over
  **algebraic Reed–Solomon** on `μ_n`. **No formula transfers to `Λ_max`.** (Fence §4.1.)
- **B [ANALOGY, sharp].** C1 is the **worst-case, algebraic analog of the Nishimori-line no-RSB
  principle** — both say that at a matched/special locus the disordered *worst* behaves like the
  *typical*; but Nishimori says it for the *typical* realization (Bayes-optimal, average-case) and C1
  says it for the *worst* realization over the prime disorder. The worst-case regime is exactly where
  the Nishimori principle FAILS, so it does **not** give C1 and is **not** evidence for C1. (§2, Fence §4.2.)

**Placement [SEQUEL / Appendix-B].** Body-adjacent yield: one Appendix-B remark stating the Sourlas
framework and the C1 <-> Nishimori correspondence, transporting no technique to the `μ_n` paper. The
machine reading (Ising machines / p-bits as analog optimizers, §3.4) is sequel material.

---

## 1. The physics and coding, verified at source (this session)

### 1.1 The Sourlas map — decoding IS a spin(-glass) Hamiltonian [BRIDGE, cited: Sourlas 1989]

Sourlas showed error-correcting codes map **exactly** onto spin Hamiltonians. The dictionary, term by
term [BRIDGE, cited: Sourlas, *Spin-glass models as error-correcting codes*, Nature **339**, 693–695
(1989)]:

| coding object | magnetic object |
|---|---|
| information / code bits | Ising spins `S_i = ±1` |
| parity-check constraint (a product of `p` code bits) | a **`p`-spin coupling** `J_{i_1…i_p} S_{i_1}⋯S_{i_p}` |
| transmitted codeword | a reference (gauge) spin configuration |
| received/corrupted word | **quenched random field / random couplings** (the disorder) |
| MAP decoding (minimize word-error) | **ground state**, `T = 0`, of the Hamiltonian |
| MPM decoding (minimize bit-error) | **thermal average** (posterior marginals) at finite `T` |
| code rate / noise threshold | a **phase transition** (ordered ↔ disordered) |
| Shannon bound | saturated as `p → ∞` in Sourlas' construction |

**Scope, stated flatly (this is the load-bearing scope for the fence).** Sourlas' own construction is the
**fully-connected `p`-spin** code (a mean-field spin glass), on the **binary symmetric channel (BSC)** and
the **Gaussian (AWGN)** channel; it is an **average-case** statement (typical performance over a random
code/coupling ensemble, approaching the Shannon bound). The framework was extended — but stays average-
case and random/sparse — to **Gallager LDPC codes** [CS/PHYSICS, cited: Kabashima–Saad, *Statistical
mechanics of low-density parity-check codes*, J. Phys. A **37**, R1 (2004)], **turbo codes**
[cited: Montanari–Sourlas, *Statistical mechanics of turbo codes*, Eur. Phys. J. B **18**, 121 (2000)],
and finite-temperature/convolutional decoding [cited: Ruján, *Finite temperature error-correcting
codes*, Phys. Rev. Lett. **70**, 2968 (1993)]. Canonical framework references:
[PHYSICS, cited: Nishimori, *Statistical Physics of Spin Glasses and Information Processing*, Oxford
Univ. Press (2001)] and [cited: Mézard–Montanari, *Information, Physics, and Computation*, Oxford Univ.
Press (2009)]. **None of these treats worst-case algebraic RS on a multiplicative subgroup** — the gap
`lit_crypto_physics_transfer.md` already recorded (Cluster A method × Cluster B object, unoccupied).

### 1.2 The ferromagnet is the repetition code [PHYSICS/CS, cited]

The simplest Sourlas instance is the **Ising ferromagnet ↔ repetition code** [PHYSICS/CS, cited: Sourlas
1989; textbook, Nishimori 2001 ch. 5]:

- the ferromagnet's **doubly-degenerate ground state** (all `+1` / all `−1`) encodes **one logical bit**;
- the **ordered (ferromagnetic) phase** is the codeword being retained against noise;
- in `d > 1` a stored bit is protected by a **free-energy barrier ∝ system size**: domain walls carry a
  finite surface tension, so flipping the stored bit costs an energy that grows with `N` — this is the
  thermodynamic mechanism of **magnetic memory** and equals the **code distance** protecting the
  repetition codeword. [PHYSICS, cited: standard Ising domain-wall / Peierls argument; Nishimori 2001.]

Get the direction right: the *ordered* (low-`T`) phase is the *readable* codeword; the disordering
transition is the *decoding failure* threshold.

### 1.3 The Nishimori line — the Bayes-optimal / channel-matched locus [PHYSICS, cited: Nishimori 1981; Iba 1999]

For the `±J` Ising model with bond-flip (error) probability `p`, the **Nishimori line** is the special
temperature where the Boltzmann weight is **matched to the channel** that generated the disorder:

```
    e^{-2 β J} = p / (1 − p)      ⇔      tanh(β J) = 1 − 2p .
```

On this line [PHYSICS, cited: Nishimori, *Internal Energy, Specific Heat and Correlation Function of the
Bond-Random Ising Model*, Prog. Theor. Phys. **66**, 1169 (1981)]:

- a **local gauge symmetry** (the Nishimori gauge) makes the disorder-averaged theory exactly invariant,
  yielding the **exact internal energy** and a family of **Nishimori identities / correlation equalities**;
- decoding at this temperature is **Bayes-optimal**: the statistical weight equals the true posterior, so
  MPM (finite-`T`) decoding **minimizes the bit-error probability** — this is precisely the "matched-
  temperature beats `T=0` Viterbi" of [cited: Ruján 1993], and the explicit identification "Nishimori line
  = Bayes-optimal inference" is [cited: Iba, *The Nishimori line and Bayesian statistics*, J. Phys. A **32**,
  3875 (1999)];
- classically, along the line the system is **replica-symmetric / no static RSB** for the standard i.i.d.
  disorder — the folklore basis of "Bayes-optimal ⇒ no glass" [PHYSICS, cited: Nishimori 2001].

**Direction and scope — stated flatly.** This is an **average-case / typical** statement: the disorder is
drawn from the channel, and the claim is about the *typical* realization and the *disorder average*. It is
**not** a worst-case bound over the disorder.

### 1.4 "Bayes-optimal ⇒ no static RSB", the rigorous part — and the honest caveat [PHYSICS, cited] + [UNVERIFIED]

- **Rigorous, cited.** In Bayes-optimal high-dimensional inference (the Nishimori setting), the replica-
  symmetric formula for the mutual information is a **theorem**, and the overlaps **concentrate** (no
  static RSB): [PHYSICS/CS, cited: Barbier–Dia–Macris–Krzakala–Lesieur–Zdeborová, *Mutual information for
  symmetric rank-one matrix estimation: a proof of the replica formula*, NeurIPS 2016, arXiv:1606.04142;
  Lelarge–Miolane, *Fundamental limits of symmetric low-rank matrix estimation*, Probab. Theory Relat.
  Fields **173**, 859–929 (2019), arXiv:1611.03888; overlap concentration / strong replica symmetry in
  Barbier, arXiv:1904.02808 and Barbier–Panchenko, *Strong replica symmetry in high-dimensional optimal
  Bayesian inference*, Commun. Math. Phys. (2022)]. These make "Bayes-optimal = replica-symmetric =
  self-averaging" a proved statement **for those average-case models**.
- **Honest caveat, tagged.** The blanket claim "no RSB **anywhere** on the Nishimori line" is **not**
  unconditional: under **correlated disorder** RSB can appear on the line [PHYSICS, cited: evidence in
  Malatesta et al., *Evidence of Replica Symmetry Breaking under the Nishimori conditions in epidemic
  inference on graphs*, arXiv:2502.13249 (2025); and the reentrance ⇒ temperature-chaos proof, Phys. Rev.
  E (2025)]. Whether the pure `±J` line is RSB-free in full generality is **[UNVERIFIED]** here. This
  caveat is *useful to the fence*: even the average-case magnetic principle has a "worst-/correlated-
  disorder" hole — a fortiori it says nothing about a worst-case bound.

### 1.5 The worst-vs-typical vocabulary map [CS, cited] + [ANALOGY]

The only honest placement of our thresholds against the magnetic/Shannon ones:

| our object | threshold type | magnetic / Shannon counterpart | tag |
|---|---|---|---|
| **Johnson radius** (the "melting curve") | **worst-case / guaranteed**: below it, list size is `O(1)` for **every** received word (a combinatorial guarantee) | the AT line / ordering boundary a *generic* disordered magnet is feared to cross (`natural_crystal_…` §1.2) | [CS, cited: Guruswami–Sudan list decoding; Johnson bound] + [ANALOGY] |
| **Shannon capacity** | **average-case / typical**: achievable for typical codes & typical received words | Shannon bound, saturated by Sourlas `p→∞` | [CS, cited: Shannon 1948] |
| **Nishimori line** | **average-case / Bayes-optimal (typical)** | the matched-temperature locus (§1.3) | [PHYSICS, cited: Nishimori 1981; Iba 1999] |
| the **gap** Johnson → capacity | worst-case ↔ typical gap | the disorder region between "guaranteed" and "typical" thresholds | [ANALOGY] |

**Nishimori and Shannon sit on the AVERAGE-CASE (typical) side.** Johnson is the worst-case side. The
worst-vs-typical gap C1 addresses is exactly the gap between these two columns. **"Nishimori line" must
never be equated with "the melting curve / Johnson"** (Fence §4.4).

---

## 2. What transfers, and the C1 <-> Nishimori framing

### 2.1 A — the exact bridge: what transfers, what does not [BRIDGE, cited] + [ANALOGY]

- **Transfers (the FRAMEWORK).** Decoding-as-statistical-mechanics (§1.1): the licence to read `Λ_max`
  as an extensive magnetic response, the melting curve as an ordering boundary, and the prime `p` as a
  quenched disorder — the same licence `glass_reading_of_self_averaging.md` already uses. [BRIDGE, cited.]
- **Does NOT transfer (any FORMULA).** No Sourlas/Nishimori expression computes `Λ_max`. Their objects
  are **average-case** performance of **random / LDPC / random-linear / turbo** codes on BSC/AWGN; ours is
  the **worst-case** list size of **algebraic RS** on the deterministic cyclotomic disorder of `μ_n`. The
  disorder is not even the same kind (channel noise vs the arithmetic of a single prime). No number crosses.
  [Fence §4.1.]

### 2.2 B — C1 is the worst-case, algebraic Nishimori principle [ANALOGY, sharp]

> **C1 is the worst-case, algebraic analog of the Nishimori-line no-RSB principle.** Both assert that at a
> **matched / special locus** the disordered system's *worst-vs-typical* discrepancy vanishes — "no glass".
> The difference is the quantifier: Nishimori asserts it for the **typical** realization (Bayes-optimal,
> average over the channel); C1 asserts it for the **worst** realization over the prime disorder.

| Nishimori-line / average-case magnetic side | C1 / worst-case algebraic RS side | grade |
|---|---|---|
| disorder = channel noise / bond signs `J`, drawn from the channel | disorder = the prime `p` (its Frobenius data) | [ANALOGY] |
| matched locus: temperature tuned to channel, `e^{-2βJ}=p/(1-p)` | matched locus: **complete splitting** `f = ord_n(p) = 1`, i.e. `n | p−1` (FFT-friendly, THE ROOT) | [ANALOGY, sharp] |
| self-averaging **engine**: thermal **gauge symmetry** (Nishimori identities) | self-averaging **engine**: **Frobenius rank collapse** `φ(n) → 1` (`incomplete_splitting_delineation.md`) | **different engines — Fence §4.3** |
| conclusion: no static RSB, RS exact | conclusion: `Λ_max` = annealed/typical value (C1) | [ANALOGY, sharp] |
| **quantifier: TYPICAL / Bayes-optimal / average-case** | **quantifier: WORST-CASE over primes** | **the crux — they differ; Fence §4.2** |
| region: on the line; fails off it, caveat under correlated disorder (§1.4) | region: past Johnson, up to sparse classified bounded exceptional primes | [ANALOGY] |

The `f = ord_n(p) = 1` ↔ matched-temperature row is the sharp one: complete splitting is *our* "matched"
condition — the locus where the arithmetic offers no disorder to grip (THE ROOT), just as the Nishimori
temperature is where the Boltzmann weight offers the channel no mismatch to exploit. Same silhouette;
opposite quantifier; different engine.

---

## 3. Secondary connections (brief) — [ANALOGY] / [SEQUEL] grade

### 3.1 Hysteresis = memory [ANALOGY]

Hysteresis (history dependence of magnetization) is the physical form of stored memory; a reversible
**group** action carries no memory, an **idempotent / lossy** map does. The rhyme: the ferromagnetic
barrier (§1.2) makes a bit *remembered* by refusing to relax. Tag [ANALOGY]; no `μ_n` content. (Cross-ref
the group-vs-idempotent distinction in the machine/memory notes; do not promote past analogy.)

### 3.2 Topological carriers (skyrmions) [PHYSICS, cited] + [SEQUEL]

Magnetic **skyrmions** are topologically quantized spin textures used as information carriers (racetrack
memory) [PHYSICS, cited: Fert–Cros–Sampaio, *Skyrmions on the track*, Nat. Nanotechnol. **8**, 152
(2013)]. The rhyme to us: a **quantized** topological charge storing a **discrete symbol** mirrors our
`F_p`-symbol alphabet — a carrier whose value is protected by a topological invariant. [ANALOGY / SEQUEL];
not a claim about `μ_n`.

### 3.3 Landauer bound — kT ln 2 per domain flip [PHYSICS, cited]

Erasing one bit — e.g. flipping one magnetic memory domain — dissipates at least `k_B T ln 2`
[PHYSICS, cited: Landauer, *Irreversibility and heat generation in the computing process*, IBM J. Res.
Dev. **5**, 183 (1961)]. Relevant only to the *machine* cost accounting (a stored/flipped magnetic
symbol has a thermodynamic price); it is a substrate fact, not a decoding bound. [SEQUEL.]

### 3.4 Ising machines / coherent Ising machines / p-bits as ANALOG optimizers [SEQUEL] + [ANALOGY] — fenced

Ising machines (coherent Ising machines, quantum annealers, probabilistic-bit "p-bit" hardware) are analog
devices that **heuristically seek low-energy spin configurations** [PHYSICS, cited: Yamamoto et al.,
*Coherent Ising machines*, Nat. Photon. **8**, 937 (2014) / npj Quantum Inf. (2017); Camsari–Faria–
Sutton–Datta, *Stochastic p-bits for invertible logic*, Phys. Rev. X **7**, 031014 (2017)]. Via Sourlas
(§1.1) an Ising machine is, in principle, an analog **decoder** (it relaxes toward a codeword-ground-state).

**Fence (the same fence as optics — HANDOFF §4, `beyond_silicon_…`):** an Ising machine **computes, it does
not certify**; and **analog ≠ exact**. It is a heuristic energy-minimizer / sampler, **not an exact NTT**
and **not a soundness certifier**. It can *propose* a low-`Λ` configuration; it cannot *prove* the
worst-case `Λ_max` bound the paper needs. Any Ising-machine story is [SEQUEL], gated by the compute≠certify
and analog≠exact fence. [Fence §4.6.]

### 3.5 Frustration and the unfrustrated `2^k` ring — cross-ref, do not duplicate [ANALOGY]

The frustration / geometric-frustration story (spin ice; why our `2^k` ring is bipartite hence
unfrustrated) is developed in `natural_crystal_self_averaging_conjecture.md` §1.5. It belongs to the
**physical companion conjecture** (prime-axis, natural-crystal), not to this decoding note. Cross-referenced,
not restated. [ANALOGY.]

---

## 4. Fence (the pun guard) — mandatory. Each clause flat.

### 4.1 The bridge is a FRAMEWORK bridge, not a formula transfer

The Sourlas/Nishimori bridge is *decoding-as-statistical-mechanics* (§1.1) — a framework we may read `Λ_max`
and the melting curve through. It is **not** a formula transfer. Sourlas/Nishimori is **average-case** over
**random / LDPC / random-linear / turbo** codes; our contribution is **worst-case** over **algebraic RS** on
`μ_n`. **No expression of theirs computes `Λ_max`.** [Fence]

### 4.2 Nishimori no-RSB does NOT give C1 and is NOT evidence for C1

The Nishimori-line no-RSB result is **Bayes-optimal / typical** (average-case). The worst-case regime is
**exactly where it fails**: it controls the *typical* realization, never the *worst* one. C1 asserts
worst-case = typical, which the magnetic principle **does not cover**. So the principle neither implies C1
nor is evidence for it. **Neither implies the other.** (Same "undersells the difficulty" pattern as the 1-D
caveat in `natural_crystal_…` §3.3: the average-case magnetic result flatters the easy side.) Sharpened by
§1.4: even in the magnetic setting the no-RSB claim has a correlated-disorder hole — the worst-case direction
is genuinely the hard one. [Fence]

### 4.3 The mechanisms DIFFER — same shape, different engine

Nishimori self-averaging = a **thermal gauge symmetry** at a matched temperature (Nishimori identities).
C1 self-averaging = an **arithmetic Frobenius rank collapse** `φ(n) → 1` at complete splitting
(`incomplete_splitting_delineation.md`). These are different engines producing the same macroscopic shape.
**Rhymes, not shared physics.** Do not let "matched locus" or "no RSB" be read as a mechanism transfer.
[Fence]

### 4.4 Nishimori/Shannon map to the AVERAGE-CASE side only

The only honest placements are **Johnson ↔ worst-case threshold** and **Shannon / Nishimori ↔ typical
threshold** (§1.5). The **"Nishimori line" must NOT masquerade as "the melting curve / Johnson".** The
melting curve is our worst-case (Johnson-type) boundary; the Nishimori line is an average-case matched
locus. They live in different columns of the §1.5 table. [Fence]

### 4.5 The refusal pun: magnetism storing information does NOT make `μ_n` magnetic

That magnets can store and compute information (memory, Ising machines) does **not** make `μ_n` a magnet,
a temperature, or a Hamiltonian. Magnetism enters **only** as (a) the exact Sourlas framework (§1.1) and
(b) an analogy substrate for the machine sequel (§3). `p` is a prime, not a coupling; `Λ_max` is a list
size, not a free energy; there is no dynamics, bath, or `T`. [Fence]

### 4.6 Ising machines: compute ≠ certify, analog ≠ exact

An Ising machine / CIM / p-bit array is an **analog optimizer**: it heuristically minimizes an energy or
samples, it does **not** certify a bound and is **not** an exact NTT. It could propose a low-`Λ`
configuration; it cannot prove worst-case `Λ_max`. Same fence as the optical-FFT story (HANDOFF §4). [Fence]

---

## 5. Status ledger

| # | claim | tag |
|---|---|---|
| 1 | Sourlas map: parity checks ↔ `p`-spin couplings; received word ↔ quenched field; MAP ↔ ground state, MPM ↔ thermal average; threshold ↔ phase transition | [BRIDGE, cited: Sourlas 1989] |
| 2 | Sourlas is AVERAGE-CASE over `p`-spin / LDPC / random-linear / turbo on BSC/AWGN; canon = Nishimori 2001, Mézard–Montanari 2009 | [PHYSICS/CS, cited] |
| 3 | Ising ferromagnet = repetition code; ordered phase = codeword; free-energy barrier ∝ `N` = code distance = magnetic memory | [PHYSICS/CS, cited: Sourlas 1989; Nishimori 2001] |
| 4 | Nishimori line `e^{-2βJ}=p/(1-p)`; gauge symmetry ⇒ exact internal energy + Nishimori identities; Bayes-optimal (MPM) | [PHYSICS, cited: Nishimori 1981; Iba 1999; Ruján 1993] |
| 5 | Bayes-optimal ⇒ RS exact / overlap concentration (no static RSB) — RIGOROUS for the inference models | [PHYSICS/CS, cited: Barbier et al. 2016; Lelarge–Miolane 2019; Barbier–Panchenko 2022] |
| 6 | caveat: RSB CAN appear on the Nishimori line under correlated disorder; pure `±J` generality open | [PHYSICS, cited: arXiv:2502.13249 (2025)] + [UNVERIFIED] |
| 7 | vocabulary map: Johnson ↔ worst-case threshold; Shannon / Nishimori ↔ typical threshold; the gap ↔ worst-vs-typical (C1) | [CS, cited] + [ANALOGY] |
| 8 | A — framework transfers (decoding-as-stat-mech); NO formula transfers to `Λ_max` | [BRIDGE, cited] + [Fence] |
| 9 | B — C1 = worst-case algebraic analog of the Nishimori no-RSB principle; correspondence table | [ANALOGY, sharp] |
| 10 | matched-locus row: `f = ord_n(p) = 1` (complete splitting, THE ROOT) ↔ Nishimori matched temperature | [ANALOGY, sharp] |
| 11 | hysteresis = memory (group vs idempotent) | [ANALOGY] |
| 12 | skyrmions = quantized topological carriers ↔ discrete `F_p` symbols | [PHYSICS, cited: Fert et al. 2013] + [SEQUEL] |
| 13 | Landauer `k_B T ln 2` per magnetic domain flip — machine cost, not a decoding bound | [PHYSICS, cited: Landauer 1961] + [SEQUEL] |
| 14 | Ising machines / CIM / p-bits = analog optimizers (Sourlas-decoders in principle) | [PHYSICS, cited: Yamamoto 2014; Camsari 2017] + [SEQUEL] |
| 15 | Fence: framework not formula; no-RSB is average-case, does NOT give/evidence C1; engines differ; Nishimori ≠ melting curve; refusal pun; compute≠certify / analog≠exact | [Fence] |

---

## Sources (verified this session)

- Sourlas, *Spin-glass models as error-correcting codes*, Nature **339**, 693–695 (1989).
- Nishimori, *Internal Energy, Specific Heat and Correlation Function of the Bond-Random Ising Model*,
  Prog. Theor. Phys. **66**, 1169–1181 (1981).
- Iba, *The Nishimori line and Bayesian statistics*, J. Phys. A: Math. Gen. **32**, 3875 (1999).
- Ruján, *Finite temperature error-correcting codes*, Phys. Rev. Lett. **70**, 2968 (1993).
- Nishimori, *Statistical Physics of Spin Glasses and Information Processing: An Introduction*, Oxford
  University Press (2001).
- Mézard, Montanari, *Information, Physics, and Computation*, Oxford University Press (2009).
- Kabashima, Saad, *Statistical mechanics of low-density parity-check codes*, J. Phys. A **37**, R1 (2004).
- Montanari, Sourlas, *The statistical mechanics of turbo codes*, Eur. Phys. J. B **18**, 121–136 (2000).
- Barbier, Dia, Macris, Krzakala, Lesieur, Zdeborová, *Mutual information for symmetric rank-one matrix
  estimation: a proof of the replica formula*, NeurIPS 2016, arXiv:1606.04142.
- Lelarge, Miolane, *Fundamental limits of symmetric low-rank matrix estimation*, Probab. Theory Relat.
  Fields **173**, 859–929 (2019), arXiv:1611.03888.
- Barbier, Panchenko, *Strong replica symmetry in high-dimensional optimal Bayesian inference*, Commun.
  Math. Phys. (2022); Barbier, *Overlap matrix concentration in optimal Bayesian inference*, arXiv:1904.02808.
- Malatesta et al., *Evidence of Replica Symmetry Breaking under the Nishimori conditions in epidemic
  inference on graphs*, arXiv:2502.13249 (2025).
- Fert, Cros, Sampaio, *Skyrmions on the track*, Nat. Nanotechnol. **8**, 152–156 (2013).
- Landauer, *Irreversibility and heat generation in the computing process*, IBM J. Res. Dev. **5**, 183 (1961).
- Yamamoto et al., *Coherent Ising machines — optical neural networks operating at the quantum limit*,
  Nat. Photon. **8**, 937 (2014) / npj Quantum Inf. **3**, 49 (2017); Camsari, Faria, Sutton, Datta,
  *Stochastic p-bits for invertible logic*, Phys. Rev. X **7**, 031014 (2017).
