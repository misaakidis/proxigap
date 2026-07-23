# Machine-algebra thread: session synthesis (Sense C digest)

*2026-07-23. Consolidates the machine-algebra thread of 2026-07-22/23 — the "Sense C"
companion to the orchestrator's Sense A/B consolidations (symmetry_tensor_map.md,
crystal_groups_and_information.md). Every claim below is tagged in its home note; this
digest is a map, not a source. All notes and experiments are on main.*

## 1. What the thread established (with home notes)

**The algebra of the machine** (von_neumann_algebra_map.md + experiments/
von_neumann_monoid.py): four verified formalisms compose to algebraize the von Neumann
machine (Krohn–Rhodes cascade; Gurevich ASMs; Turing categories/PCAs; Elgot iteration);
the load-bearing dichotomy — a finite monoid is a group iff its only idempotent is
trivial; writes are idempotents; MEASURED on a toy machine (1116 elements, 4 units, 125
idempotents, U₃ realized; per-generator Landauer accounting: units 0.000 bits, writes
1.000 bit). The screw law on our domain: g^f = translation by (p^f−1)/(p−1) mod n
[EXACT+MEASURED]. NO-BRIDGE: code=data has no crystal-symmetry carrier.

**The dichotomy at three levels** (hologram_memory_or_processor.md): classical
(Thierrin/DeDeo/Ouldridge–Wolpert), crystal (perfect crystals cannot store), quantum
(Eastin–Knill finite transversal group; holographic transversal ⊆ Clifford, Cree 2021;
universality only via non-group operations — Steinberg 2025 confirms by construction).
Landauer×KR verdict: PARTIAL (cite DeDeo + Ouldridge–Wolpert; don't claim;
layer-count bound KILLED). Address-translation analogy KILLED classically.

**The parent and its shadows** (physical_crystal_of_the_domain.md + addendum;
names_and_the_quasicrystal_sibling.md; experiments/cyclotomic_two_shadows.py): ℤ[ζ_n]
casts the quasicrystal (archimedean shadow; Ammann–Beenker at n=8, the φ(n)=4 trio) and
μ_n (the prime shadow; full at f=1) — same C_n action, rotation vs dilation [MEASURED
on (8,17): Φ_8(2)=17 ring hom; 185-point ζ-invariant model set]. Crystallographic
restriction ψ(2^k)=2^{k−1}: no periodic host beyond n=4; hosts = octagonal alloys,
optical quasicrystals, the ring, the butterfly on silicon. Superspace groups carry the
extension structure upstairs; inflation-vs-fold is an ASYMMETRY (inflation invertible
on the hull — correction issued to the carrier list): the fold's forgetting is the
arithmetic place's own. The shadow simulator: programmable geometric shadow;
localization + 2D Bose glass; quantum capabilities = the parent's topology (4D QH via
phason pumping — hardware-ready on 8-fold lattices, physics-undone). Glass contrast:
the geometric shadow glasses; C1 conjectures the arithmetic shadow does not.

**Gravity, black holes, observers** (information_gravity_in_crystals.md,
black_holes_in_our_research.md, behavior_under_observation.md): stored information
literally sources geometry in real crystals (defects = curvature/torsion,
Kondo→Katanaev–Volovich) [the one literal sense]; in code-crystals geometry =
entanglement min-cut and a black hole = a high-rate region — our codes are the flat
vacuum blocks and a proximity gap is a certified no-black-hole guarantee; the quench is
the machine's engineered scrambler (theorem-grade scrambling↔crypto bridge: Brakerski
CRYPTO 2023, cited not claimed). With an observer: classical observation is free
(non-demolition by default — load-bearing for the certify half), quantum observation is
a phase axis (Zeno; MIPT with the dynamically-generated-QEC reading), the machine alone
is built FOR its observer (Fiat–Shamir internalizes; defender-wins inspection).

**Naming and storyline** (zkvm_holographic_turing_name.md, storyline_three_movements.md,
diamantane_and_the_hologram.md, names_and_the_quasicrystal_sibling.md Part A,
is_hydrogen_a_crystal.md): "holographic" has founding pedigree (BFLS transparent
('holographic') proofs) AND term-of-art status (Marlin AHPs, Fractal holographic IOPs)
AND the stored-program twist (zkVM verifiers read code only through commitments);
"Turing-universal" fair with three asymmetries; title evidence delivered, USER DECIDES.
Artifact names KEEP: Diamantane = the rigid fragment (the filed diffractogram — gloss
amendment proposed), Crystalline = the inscriber; the pair = one syndrome read twice.
Three-movement storyline written (Crystals → Machine → Crystalware).

**Minimality** (smallest_machines.md, smallest_holographic_machine.md + experiments/
smallest_holographic_machine.py): the smallest-atoms table across levels (U₃, SUBLEQ,
Rule 110, TinyRAM/Cairo, Freivalds, ⟦5,1,3⟧ — the last doubly extremal); THE MINIMAL
HOLOGRAPHIC MACHINE BUILT on (n=8, p=17): complete anatomy, 23 field elements + 5
roots, exhaustive+sampled verification, tamper caught, honest hydrogen-atom line —
and hydrogen is itself the archetypal quantum crystal (Lindemann ≈ 0.2), which makes
the metaphor exact-adjacent (is_hydrogen_a_crystal.md).

**Compute–certify step 1** (compute_certify_step1.md + experiments/
verified_quantized_matmul.py): the quantization-certificate lemma stated and proved
[EXACT, elementary], built and measured (n=384: 300/300 planted errors caught,
soundness ≤ 4.7e-10 per pass, verify/recompute = 0.055; ε dominated by s — the
certificate's precision budget sets the tolerance floor). Advances ranked idea #3 from
paragraph to artifact.

## 2. Corrections issued by this thread (all as dated blocks in home notes)

1. von_neumann_algebra_map.md §3 carrier item 4: quasicrystal inflation is INVERTIBLE
   on the hull (recognizability) — non-invertibility rescoped to the torus
   parametrization's singular strata.
2. BFLS terminology: "transparent proofs" primary, "holographic" their in-paper
   synonym; no individual coiner (refines HANDOFF §6's line).
3. Shortened-not-punctured RM(1,4) = [15,4,8] simplex (QRM ingredient).
4. Krishna–Tillich title/arXiv-id conflation fixed (two companion papers).
5. Tang PRL 64, 2390 mis-citation fenced (3D icosahedral, not octagonal flips —
   Destainville PRL 88, 030601 is the flip citation).
6. Three von Neumann pun guards on file: operator algebras / regular rings;
   the measurement chain and the (Heisenberg/von Neumann) cut; plus
   holograph-the-document ≠ hologram. Shared honest atom each time: e² = e.

## 3. Pending user ratifications (none enacted)

- Candidate Amendment 7: ban "norm residue" (norm_residue_naming_guard.md).
- Diamantane gloss: "the rigid fragment," retiring "compressor"
  (names_and_the_quasicrystal_sibling.md Part A).
- Dictionary entry: inscription = commit/quench [FRAMING]
  (diamantane_and_the_hologram.md §2).
- Part II title: evidence package delivered (hologram_memory_or_processor.md §4 +
  zkvm_holographic_turing_name.md §4); decision open.
- Appendix-B panel candidates: the three-level dichotomy; the smallest-atoms table;
  the observer panel; the gravity panel; the two-shadows figure.

## 4. Open items, ranked as this thread leaves them

1. **f vs transversal-T/CSS-T divisibility on μ_n** (ledger #9) — plus a new EXACT
   crumb: the DESIGN FREEDOM of cyclic codes on μ_n is 2^{#⟨p⟩-orbits on ℤ_n}; f = 1
   ⟺ all n orbits are singletons ⟺ 2^n codes (maximal); example n = 16: f = 1 gives
   2^16 codes, p ≡ 7 (mod 16) (f = 2; orbits: {0},{8} fixed + 7 doubles = 9) gives
   2^9. The spine quantity already gates how many codes EXIST before any divisibility
   question is asked. [EXACT, elementary; next: compute triorthogonality feasibility
   across f.]
2. **Compute–certify steps 2–3**: real analog front-end + batching; the certificate as
   an AIR inside Crystalline ("one construction read a third time").
3. SgpDec/holonomy of a Crystalline round (DeDeo 2011 as method precedent).
4. Landauer×KR one-page expository synthesis (optional; cite-don't-claim).
5. The hardware-ready-physics-undone experiment (phason pumping the parent's second
   Chern number on an eightfold lattice) — literature watch, not ours.

## 5. One line

Symmetry protects, idempotents write; the parent casts two shadows and the machine is
what its symmetry does when freed from space; observation is free classically, a phase
quantum-mechanically, and the product for the machine — whose smallest complete body
is 23 field elements on the domain whose other shadow is a quasicrystal.
