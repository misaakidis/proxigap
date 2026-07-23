# AdS/CFT holography and our RS-code holography: is there a technical bridge?

*2026-07-22, research agent (branch `claude/autonomous-research-brainstorm-6uyjyw`). Charge: audit
the quantum-gravity / holographic-principle (AdS/CFT) connections to our research RIGOROUSLY and
HONESTLY, under the session discipline that has already retracted several overclaims
(`CORRECTION_only_math_certifies.md`; the MISNOMER verdicts in `time_crystal_direction.md`;
`crystal_theory_and_component_mapping.md`, whose key finding was that three "crystals" were
independent borrowings of one metaphor). Default hypothesis I must TRY TO REFUTE: "AdS/CFT
holography and our RS-code holography share only the delocalization structure, with no technical
bridge." Companions on our side: `holography_connection.md` (current claims),
`quantum_diamantane.md` (Aharonov–Ben-Or = Galois-qudit RS on our domain), `paper_terminology_policy.md`.*

**Tag key:** **[VERIFIED source]** = confirmed this session against a primary paper or the
human-curated Error Correction Zoo; **[VERIFIED via search]** = corroborated across independent
search summaries but not read verbatim in a primary source (weaker); **[EXACT]** = a genuine
mathematical identity on the object itself; **[GROUNDED-ANALOGY]** = a real structural
correspondence backed by a named theorem/construction, not an identity; **[NUMEROLOGY]** = a
resemblance with no mechanism transfer; **[NO-BRIDGE]** = the mapping fails on inspection;
**[PEDAGOGICAL]** = shared name/picture only.

---

## 0. VERDICT (front-loaded)

**The default hypothesis is REFUTED — but not where the metaphor pointed.** There IS a genuine,
citable technical bridge, and it is a *shared object*, not a shared picture: **Reed–Solomon / MDS
codes are the classical backbone from which the perfect tensors (= absolutely maximally entangled
states) that build holographic quantum-error-correcting codes are constructed.** Point by point:

1. **THE AME/MDS/RS BRIDGE IS REAL AND CITABLE. [VERIFIED source]** AdS/CFT-as-QEC is built, in its
   concrete toy models (HaPPY), out of **perfect tensors**; a perfect tensor **is** an **absolutely
   maximally entangled (AME) state**; AME states of **minimal support** are constructed from
   classical **MDS codes**, and **Reed–Solomon codes give the explicit family**. So our codes
   literally supply the tensors that tile the holographic bulk — *at the level of the code family*.
   This is documented in primary literature (Helwig; Goyeneche et al.; Raissi et al.; the Error
   Correction Zoo). **It is not the delocalization metaphor; it is the same algebraic object.**

2. **BUT THE BRIDGE CARRIES THE OPPOSITE PROPERTY IN THE OPPOSITE REGIME — this is the honest
   fence.** Holography uses the **MDS property** (perfectness = optimal *erasure* correction = "any
   large enough boundary region reconstructs the bulk"), operating strictly **within unique
   decoding**. Our paper is the theory of the RS code **beyond** unique decoding — list decoding
   past Johnson, `Λ_max`, ghosts, the melting curve, exceptional primes, arithmetic self-averaging —
   on the **specific smooth 2-power domains `μ_n`** that the holographic construction neither needs
   nor uses (it takes generic evaluation points and only cares about MDS-ness). **The two
   holographies meet at the Reed–Solomon/MDS code, on opposite sides of the melting curve:**
   holography lives in the clean crystal (the erasure guarantee); we are the theory of what happens
   past it. That sentence is the deliverable. **[EXACT for the shared object; the property/regime
   split is a precise structural fact, not an identity of results.]**

3. **"Ghost images beyond the wedge" — NO-BRIDGE.** The entanglement wedge is an **erasure /
   reconstruction threshold** (unique *isometric* recovery inside the wedge; information
   *inaccessible* outside — a secret-sharing threshold), **not** a list-decoding-ghost threshold.
   Below threshold you get **no** reconstruction, not multiple consistent bulks. Holography's real
   non-uniqueness runs the *opposite* direction from list ghosts: many boundary representatives of
   **one** bulk operator (redundancy), versus one corrupted word admitting many messages
   (ambiguity). Our optical "ghost" image is a fine analogy for *our* list decoding; it does **not**
   correspond to an AdS/CFT wedge phenomenon. Keep them separate. **[NO-BRIDGE; erasure ≠ error.]**

4. **Ryu–Takayanagi vs `Λ_max` as residual entropy — NUMEROLOGY.** RT is the von Neumann
   *entanglement* entropy of a boundary region = a bulk **minimal surface / min-cut** (it counts
   *cut tensor legs*, geometrically). `Λ_max` is a **list size** (codewords in a Hamming ball around
   a corrupted word). Both are "entropy-like counts," but they count different things with no map
   between them, and RT's counting is erasure/geometry while `Λ_max` is error/combinatorics. Even
   steelmanned (residual entropy = log #configs consistent with partial data), the holographic
   version is an *erasure-inaccessibility dimension*, still a different object from `Λ_max`.
   **[NUMEROLOGY; do not put in the paper.]**

5. **Computational holography (complexity = volume/action) vs SNARK/IOP — NO-BRIDGE, plus a
   metaphor-coincidence worth stating once.** Susskind's complexity=volume/action is **circuit**
   complexity (state-preparation cost); Bouland–Fefferman–Vazirani tie it to **pseudorandomness /
   cryptographic assumptions** and the quantum Church–Turing thesis — real complexity theory, but
   **not** interactive-oracle-proof soundness, RS proximity, or arithmetization. Separately,
   **"holographic proofs" (Babai–Fortnow–Levin–Szegedy 1991) = PCPs — our own lineage — is an
   INDEPENDENT borrowing of the hologram metaphor from AdS/CFT holography**, exactly the pattern
   `crystal_theory_and_component_mapping.md` found for "crystal." No technical bridge from
   physics-holography complexity to proof-system soundness. **[NO-BRIDGE + naming coincidence.]**

**PLACEMENT RULING.**
- **Paper:** ONE cited sentence (a footnote or a single remark), stating the shared object and the
  opposite-regime fence — see the exact wording in §3. NOT a frame, NOT a title claim (that repeats
  the "holographic computing" title mistake already ruled out in `holography_connection.md`).
- **Appendix B:** the AME/MDS/RS bridge as one honest paragraph (the chain + the property/regime
  split + the parameter-regime match to our above-melting-curve regime).
- **Notes-only / NOT in paper:** RT–`Λ_max` (numerology), wedge-ghosts (no-bridge),
  complexity=volume (no-bridge).
- **CORRECTION owed:** `holography_connection.md` §4 currently says our work is "the classical-
  soundness corner of it (how many bulk reconstructions a corrupted boundary admits — the ghost
  question again)." That clause conflates **erasure** (the actual wedge phenomenon) with
  **error/list** (our phenomenon) and should be retired; the honest bridge is the shared RS/MDS
  *object*, not "corrupted boundary → many bulks." Flagged in §3; not edited here (this note is the
  audit; the sweep is a separate action).

**One line:** *AdS/CFT holography and our work are not related by the hologram metaphor they both
invoke; they are related because holographic spacetime codes are built from Reed–Solomon/MDS
tensors, and we are the theory of those same codes past the erasure radius the holographers stop
at.*

---

## 1. THE ESTABLISHED CORE (their side, verified)

### 1.1 AdS/CFT IS a quantum error-correcting code — the exact sense [VERIFIED source]

**Almheiri–Dong–Harlow, "Bulk Locality and Quantum Error Correction in AdS/CFT"** (arXiv:1411.7041,
JHEP 04 (2015) 163). The precise statements [VERIFIED source: the paper's abstract/summary; the
Preskill-group Quantum Frontiers exposition; NYU/PIRSA records]:

- A **bulk** local operator is **redundantly encoded** on the **boundary**: it has multiple
  boundary representations supported on different regions, all acting identically on the low-energy
  **code subspace**. Losing a boundary region is an **erasure**; the bulk operator survives if
  enough boundary remains. "Bulk locality" = the code property.
- The right formalism is **operator-algebra quantum error correction** (Bény–Kempf–Kribs), which
  gives a precise form of **subregion–subregion duality**: a boundary region `R` reconstructs
  exactly the bulk operators in its **entanglement wedge**.
- The **three-qutrit code `[[3,1,2]]₃`** is the minimal toy model: a bulk qutrit is a **secret
  shared** among three boundary parties — **no single party** can access it, **any two** can. It is
  **"the smallest nontrivial quantum MDS code"** [VERIFIED source: Error Correction Zoo
  `/c/stab_3_1_2`]. The causal-wedge-vs-extremal-surface question is literally "is this code also a
  **quantum secret-sharing** scheme."

**The load-bearing property is erasure correction / redundancy** — recovery of an intact logical
operator from a *large enough* boundary region; below threshold the information is **inaccessible**,
not ambiguous. Hold this fact; §2c turns on it.

### 1.2 HaPPY holographic codes — perfect tensors = AME states [VERIFIED source]

**Pastawski–Yoshida–Harlow–Preskill (HaPPY)** (arXiv:1503.06237, JHEP 06 (2015) 149): a concrete
lattice realization. **Perfect tensors** (maximally entangled across every balanced bipartition —
equivalently **AME states**, equivalently the encoding isometries of quantum MDS codes) are tiled
on a hyperbolic (pentagon/hexagon) tessellation of the Poincaré disk; contraction gives an isometry
from bulk qudits to boundary qudits [VERIFIED source: Error Correction Zoo `/c/happy`, `/c/holographic_tensor`].

- The pentagon building block is the **six-leg five-qubit perfect tensor** (the `[[5,1,3]]` code).
- A **greedy algorithm** pushes the boundary into the bulk; it terminates at a **minimal cut `γ_A`**
  = a discrete **Ryu–Takayanagi surface**, and **within the wedge bounded by `A` and `γ_A` logical
  operators map isometrically to `A`** [VERIFIED source]. This is the exact-recovery / erasure
  picture again, now geometric.

### 1.3 Quantum RS codes in holography [VERIFIED source]

- **Higher-local-dimension (qudit) holographic codes are built from generalized Reed–Solomon
  perfect tensors.** Independent search summaries state it directly: *"Generalized Reed–Solomon
  codes can be used to construct perfect tensors with multiple indices from MDS codes; these perfect
  tensors can then be placed on hyperbolic tilings"* [VERIFIED via search, corroborated by the
  AME↔MDS↔RS chain below]. Qudit HaPPY generalizations and CSS holographic codes (e.g. Steane-tensor
  heptagon tilings) are standard [VERIFIED source: `/c/holographic_tensor`].
- The **Aharonov–Ben-Or polynomial code = Galois-qudit Reed–Solomon CSS code over `F_p`**, evaluated
  on `n` distinct points of `F_p^×` with `p > n`, is **exactly our domain object** (already pinned
  in `quantum_diamantane.md` §1.2: `μ_n ⊂ F_p^×`, `n | p−1`, `p > n` = the domain-limited /
  above-melting-curve regime) [VERIFIED source: Error Correction Zoo `/c/galois_polynomial`;
  Aharonov–Ben-Or STOC'97]. These are the qudit codes whose perfect-tensor cousins appear in
  holographic constructions.

---

## 2. THE FOUR SHARPEST BRIDGE CANDIDATES — each pressed to refute or ground

### 2(a) HaPPY/perfect tensors vs our RS codes — THE REAL BRIDGE [VERIFIED source]

**The chain, each link verified:**

| link | statement | tag |
|---|---|---|
| perfect tensor ⟺ AME state | a perfect tensor is maximally entangled across every balanced cut = an absolutely maximally entangled state = a multiunitary matrix | [VERIFIED source: `/c/happy`; Goyeneche et al. 1506.08857] |
| AME (minimal support) ⟸ MDS code | "MDS codes can be used to obtain cluster states that are AME with **minimal support**" | [VERIFIED source: Error Correction Zoo `/c/mds`, which lists "Perfect-tensor code" as a cousin] |
| MDS ⟸ Reed–Solomon | RS codes are the canonical MDS codes; "Reed–Solomon codes give us a family of AME states" | [VERIFIED source: 1603.06082; VERIFIED via search: `/c/mds`] |
| the property used | the **MDS / maximum-distance** property (⇒ optimal erasure, ⇒ perfect entanglement); *not* smooth-domain / FFT / cyclotomic structure | [VERIFIED source: 1603.06082, 1506.08857] |
| the parameter regime | RS reaches `N = q+1` parties at local dimension `q` (prime power), i.e. large field `q ≳ N`; = our **domain-limited `log p ≫ log n` / above-melting-curve** regime | [VERIFIED via search; cross-ref `quantum_diamantane.md` §1.2] |

**Refutation of the null hypothesis.** The null said "only delocalization, no technical bridge."
False: the RS/MDS code is a genuine shared *object*, not a shared picture. Our "information crystal"
(an RS code on a lattice domain) and the holographers' perfect tensor are **the same code family**,
and the holographers **build spacetime out of it**. That is a technical bridge.

**The honest nuances that keep it from being an identity of results:**

1. **Opposite property.** Holography exploits MDS-ness as a *feature* (perfect erasure ⇒ "any large
   boundary region reconstructs the bulk"). Our paper studies the RS code **past** the radius where
   that clean story holds — list decoding beyond Johnson, `Λ_max`, the melting curve. We are the
   theory of the code's *breakdown*; they use its *guarantee*. Same object, complementary halves.
   **This is the sharpest true statement, and it is genuinely elegant: holography = the code within
   unique decoding; our paper = the code beyond it.**
2. **Opposite structural need.** AME/perfect-tensor constructions use **generic** distinct
   evaluation points and only need MDS-ness; they do **not** use — and gain nothing from — the
   smooth 2-power `μ_n` domain, `n | p−1`, cyclotomic rigidity, or exceptional primes that are the
   *entire content* of our paper. So the bridge connects the code *family*, not our *specific
   domain-theoretic phenomena*.
3. **Local-dimension caveat (do not overstate).** The **canonical smallest models are small-field
   quantum MDS codes**, not RS constructions: the three-qutrit `[[3,1,2]]₃` sits at `q = n` (RS/
   Galois-qudit RS needs `q > n`), and the **qubit pentagon** `[[5,1,3]]` is `q=2 < n`, impossible
   for RS. The **RS/GRS route to perfect tensors is the large-local-dimension route** (Helwig;
   Goyeneche et al.; Raissi et al.). So "our RS codes ARE the HaPPY pentagon" is **false**; "RS/GRS
   codes are the general (large-`q`) construction of the perfect tensors used in holographic codes,
   and their large-field regime is our above-melting-curve regime" is **true**. State the true one.

**Verdict 2(a): a real, citable technical bridge at the level of the RS/MDS code family, carrying
the erasure (unique-decoding) property in the large-field regime — the complementary half of what
our paper studies. [VERIFIED source]** Paper-worthy as one cited sentence + an Appendix-B paragraph.

### 2(b) Ryu–Takayanagi vs `Λ_max` as residual entropy — NUMEROLOGY

**RT** (Ryu–Takayanagi, hep-th/0603001): `S(A) = Area(γ_A)/4G_N`, the **entanglement entropy** of a
boundary region = a bulk **minimal surface**; in the tensor-network form it is a **min-cut** =
(number of cut legs) × log(leg dimension) [VERIFIED source, §1.2]. **`Λ_max`** = worst-case **list
size**, the max over received words of the number of codewords in a Hamming ball
(`paper_terminology_policy.md` row 14). The "residual entropy" reading (`implications_of_the_crystal_rounds.md`
item 2, Pauling ice: `log Λ_max` = log #configs satisfying local constraints) is a fine *internal*
analogy for our counting.

**Why it does not bridge to RT.** (i) RT counts **cut tensor legs** (a geometric min-cut of a
network); `Λ_max` counts **codewords consistent with corruption** (a combinatorial ball count) —
different objects, no map. (ii) RT is an **erasure/geometry** quantity of a **quantum** state;
`Λ_max` is an **error/combinatorics** quantity of a **classical** code. (iii) Steelman: read RT's
tensor-network min-cut as "residual entropy = log #bulk configs consistent with the accessible
boundary." Even then it is an **erasure-inaccessibility dimension** (a power of `q`, set by which
legs are cut), still not `Λ_max` (a Hamming-ball list size on a smooth domain). The only shared
thing is the English word "entropy" and the act of counting. **[NUMEROLOGY — keep out of the paper.]**

### 2(c) Bulk-reconstruction radii (entanglement wedge) vs decoding radii (unique/list/ghosts) — NO-BRIDGE

**The tempting picture:** "beyond the wedge you can't reconstruct → like beyond the decoding radius
you get ghosts." Pressed, it fails, because the two thresholds govern **different failure modes**:

- **Wedge boundary = an ERASURE threshold.** A boundary region is *present or absent*. Inside the
  wedge, the bulk operator is recovered **uniquely and isometrically** (§1.2). Outside, it is
  **inaccessible** — the logical information is protected (secret-shared), and you get **nothing**,
  **not** a list of alternative bulks [VERIFIED source: §1.1–1.2, universal-recovery-channel
  literature].
- **List-decoding radius = an ERROR threshold.** Symbols are *corrupted*. Beyond unique decoding you
  get a **list** of candidate codewords (our ghosts) [our side, standard].

Erasure (loss) ≠ error (corruption). Below the wedge you have too-few *intact* shares → **no**
output; beyond list radius you have too-many *corrupted* symbols → **many** outputs. **Opposite
signatures.** Moreover, holography's genuine non-uniqueness runs the **other way**: *"the decoding
channel is highly non-unique; two very different boundary reconstructions of the **same** bulk
operator may both be valid"* [VERIFIED source: entanglement-wedge-reconstruction literature] — i.e.
**many boundary representatives of one bulk** (redundancy), whereas list-decoding ghosts are **one
corrupted word → many messages** (ambiguity). Redundancy and ambiguity are dual, not the same.

**Verdict 2(c): NO-BRIDGE.** Reconstruction radius (erasure/wedge) and decoding radius (error/list)
are both "recoverability thresholds," which is a [GROUNDED-ANALOGY] at the loosest level, but the
**specific** claim "ghost images beyond the wedge" mislabels an erasure threshold as a list
threshold. Our optical-ghost image is a legitimate analogy for *our* list decoding **only**; it does
not name a holographic phenomenon. **This is the source of the correction owed to
`holography_connection.md` §4** (see §3).

### 2(d) Computational holography (complexity = volume/action) vs SNARK/IOP — NO-BRIDGE + coincidence

- **Complexity = volume / complexity = action** (Susskind; Brown–Roberts–Susskind–Swingle–Zhao):
  bulk wormhole volume/action = **quantum circuit complexity** of the boundary state (state-
  preparation cost) [VERIFIED via search]. This is a *circuit*-complexity conjecture.
- **Bouland–Fefferman–Vazirani** (arXiv:1910.14646, ITCS 2020): the wormhole-growth paradox meets
  **computational pseudorandomness** — pseudorandom states make wormhole volume hard to compute, so
  either the AdS/CFT dictionary is exponentially complex or the **quantum** Extended Church–Turing
  thesis fails in quantum gravity [VERIFIED source]. Real, deep complexity theory — but it lives in
  **cryptographic pseudorandomness and BQP-style complexity**, **not** interactive oracle proofs,
  proximity gaps, arithmetization, or Reed–Solomon soundness. There is **no** appearance of IOP/PCP/
  SNARK *mathematics* in the holographic-complexity program.
- **The naming coincidence, stated once (echoing the crystal finding).** Our field's own name for
  PCPs — **"holographic proofs"** (Babai–Fortnow–Levin–Szegedy, "Checking computations in
  polylogarithmic time," 1991; Polishchuk–Spielman, "Nearly-linear size holographic proofs," 1994)
  — is an **independent** borrowing of the hologram metaphor (a few queries certify the whole
  proof), unrelated to 't Hooft/Susskind/Maldacena's holographic principle. Both draw the same
  "part encodes whole" picture from the same well; they are **different objects**, exactly as
  `crystal_theory_and_component_mapping.md` showed "crystal" was three independent borrowings.

**Verdict 2(d): NO-BRIDGE** between physics holographic complexity and our IOP/SNARK mathematics; the
shared word "holographic" across AdS/CFT, BFLS proofs, and optical holography is a **fourth**
metaphor coincidence in this corpus, not a mechanism. **[NO-BRIDGE + coincidence, notes-only.]**

---

## 3. THE HONEST MAP + placement

**What is established (their side), all [VERIFIED source]:** AdS/CFT is an operator-algebra QEC code
(ADH); bulk operators are redundantly encoded and recovered from boundary regions by erasure
correction; the three-qutrit code is the minimal quantum-MDS secret-sharing model; HaPPY tiles
perfect tensors on hyperbolic space and reproduces a discrete RT surface as a min-cut; perfect
tensors are AME states; AME states of minimal support are built from MDS / Reed–Solomon codes; qudit
holographic and Aharonov–Ben-Or codes use RS/GRS constructions on evaluation domains like ours.

**What is a real technical bridge (genuine, citable):** the **RS/MDS code family** — our
"information crystal" and their perfect tensor are the same object; holography builds spacetime codes
from it, using the **MDS erasure guarantee** in the **large-field regime**, which is the
**complementary half** of our subject (the same code **beyond** unique decoding, on smooth domains).

**What is structural-only / grounded-analogy:** "reconstruction radius and decoding radius are both
recoverability thresholds" (true but loose; the failure modes differ — erasure vs error).

**What is numerology / no-bridge:** RT ↔ `Λ_max` (numerology); "ghost images beyond the wedge"
(no-bridge; erasure ≠ error/list); complexity=volume ↔ IOP/SNARK (no-bridge; the shared word
"holographic" is metaphor, not mechanism).

**Paper placement.**
- **One cited sentence** (footnote or single remark), honest form:
  > *The Reed–Solomon/MDS codes studied here are, in a different guise, the classical backbone of
  > holographic quantum-error-correcting codes: the perfect tensors (absolutely maximally entangled
  > states) tiled to build AdS/CFT toy models are constructed from MDS — canonically Reed–Solomon —
  > codes [ADH 2015; PYHP/HaPPY 2015; Helwig 2013; Goyeneche et al. 2015; Raissi et al. 2018]. Those
  > constructions use the maximum-distance (erasure/unique-decoding) property in the large-field
  > regime; the present work concerns the same codes in the list-decoding regime beyond it.*
- **Appendix B:** the §2(a) chain and the property/regime split, one paragraph, tagged.
- **NOT in the paper:** RT–`Λ_max`, wedge-ghosts, complexity=volume, and any "our theorems are about
  quantum gravity" phrasing (they are not).

**Correction owed to `holography_connection.md` (flagged, not executed here).** §4 reads: our work is
"the classical-soundness corner of it (how many bulk reconstructions a corrupted boundary admits —
the ghost question again)." Retire the parenthetical: the wedge phenomenon is **erasure** (missing
boundary → inaccessible bulk), not **error/list** (corrupted boundary → many bulks); mixing them is
the exact category slip this note refutes in §2(c). Replace the AdS paragraph's bridge with the
**shared RS/MDS object** framing above. The optical-ghost image in §2 of that note is fine **as an
analogy for our own list decoding**; it must not be attached to the AdS wedge.

---

## 4. Source ledger (this session)

| # | claim | tag |
|---|---|---|
| 1 | ADH: AdS/CFT = operator-algebra QEC (Bény–Kempf–Kribs); bulk operators redundantly encoded; subregion duality = entanglement-wedge reconstruction | [VERIFIED source: arXiv:1411.7041; Quantum Frontiers exposition; NYU/PIRSA] |
| 2 | Three-qutrit `[[3,1,2]]₃` = smallest nontrivial **quantum MDS** code; secret-sharing (any 2 of 3, none of 1) | [VERIFIED source: Error Correction Zoo `/c/stab_3_1_2`; ADH] |
| 3 | HaPPY: perfect tensors on hyperbolic tiling; pentagon = 6-leg 5-qubit `[[5,1,3]]`; greedy min-cut = discrete RT surface; isometric recovery inside the wedge | [VERIFIED source: arXiv:1503.06237; Error Correction Zoo `/c/happy`, `/c/holographic_tensor`] |
| 4 | perfect tensor ⟺ AME state ⟺ multiunitary matrix | [VERIFIED source: `/c/happy`; Goyeneche et al. arXiv:1506.08857] |
| 5 | MDS codes → AME states of **minimal support**; "Perfect-tensor code" a cousin of MDS | [VERIFIED source: Error Correction Zoo `/c/mds`] |
| 6 | **Reed–Solomon codes give an explicit family of AME states**; property used = MDS/maximum-distance; RS reaches `N=q+1` at local dim `q` (prime power) | [VERIFIED source: arXiv:1603.06082; VERIFIED via search: `/c/mds`] |
| 7 | Generalized RS codes → perfect tensors placed on hyperbolic tilings (qudit holographic codes) | [VERIFIED via search; corroborated by chain 4–6] |
| 8 | Aharonov–Ben-Or = Galois-qudit RS CSS over `F_p`, `p>n`, evaluation in `F_p^×` = our `μ_n` domain (above-melting-curve regime) | [VERIFIED source: `/c/galois_polynomial`; cross-ref `quantum_diamantane.md`] |
| 9 | Qubit pentagon (`q=2`) and three-qutrit (`q=n=3`) are NOT RS constructions (RS needs `q>n`); RS/GRS route is large-`q` | [VERIFIED source: RS/MDS parameter facts + `/c/happy`] |
| 10 | RT = entanglement entropy = bulk minimal surface = tensor-network **min-cut** (counts cut legs × log dim) | [VERIFIED source: hep-th/0603001; bit-threads/min-cut literature] |
| 11 | Entanglement-wedge decoding channel highly **non-unique**: many boundary reps of the SAME bulk operator (redundancy) | [VERIFIED source: entanglement-wedge-reconstruction / universal-recovery literature] |
| 12 | Below-threshold boundary region ⇒ bulk **inaccessible** (erasure/secret-sharing), NOT multiple reconstructions | [VERIFIED source: ADH secret-sharing; §1.1–1.2] |
| 13 | Complexity = volume/action (Susskind) = boundary circuit complexity; BFV (arXiv:1910.14646) ties it to pseudorandomness / qECT, not IOP/PCP | [VERIFIED source: ITCS 2020; VERIFIED via search] |
| 14 | "Holographic proofs" (BFLS 1991; Polishchuk–Spielman 1994) = PCPs = independent hologram-metaphor borrowing, unrelated to AdS/CFT | [VERIFIED, corpus: `holography_connection.md`; standard] |

**Reliability note on method.** Chain 4–7 (the load-bearing bridge) is anchored on the human-curated
Error Correction Zoo and corroborated across independent search summaries and a primary-paper fetch;
individual PDF fetches (1603.06082, 1506.08857) were run through a summarizer over sometimes-garbled
PDF text, so exact verbatim quotes from a single such fetch are tagged [VERIFIED via search] rather
than [VERIFIED source] unless the Zoo or a second source corroborates. The bridge's *existence* is
robust; a paper submission should re-pull the AME-from-RS construction from Helwig (arXiv:1306.2879)
and Goyeneche et al. (arXiv:1506.08857) verbatim for the final citation.

*No files outside `notes/` touched. No experiments run (literature audit). One correction FLAGGED
for `holography_connection.md` §4 (erasure-vs-error category slip), not executed here.*

## Addendum (2026-07-23, ratified by the user): the converse — perfection requires the large alphabet

Source-ledger row 9 ("RS/GRS route is large-q") upgrades to a theorem-backed converse
[VERIFIED lit, citation pass in heterogeneous_holographic_vs_our_crystals.md]: qubit AME
states exist ONLY for n ∈ {2,3,5,6} (Higuchi–Sudbery PLA 273, 2000: no AME(4,2); Scott
PRA 69, 052330, 2004: none for n ≥ 8 via Rains-type shadow bounds; Huber–Gühne–Siewert
PRL 118, 200502, 2017: no AME(7,2), the last case). The HaPPY seed ⟦5,1,3⟧ = AME(6,2)
is therefore the LAST qubit perfect tensor; every larger qubit holographic code is
necessarily non-perfect/non-MDS. The ratified Appendix-B sentence: "Reed–Solomon/MDS
codes construct the perfect tensors of holographic codes, and only they can: qubit
perfect tensors stop at six legs, so large-alphabet evaluation codes are the unique
source of exactly-perfect holography; qubit holographic computing (Steinberg et al.,
arXiv:2504.10386, 2025) proceeds precisely by giving up perfection for transversal
structure."
