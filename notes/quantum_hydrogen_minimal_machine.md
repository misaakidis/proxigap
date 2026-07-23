# Quantum hydrogen as (not) a minimal Turing universal machine — the missing rung

*2026-07-23, machine-algebra thread, answering the user: "what happened to the quantum
hydrogen story, as a minimal turing universal machine?" What happened: the story ran
Shannon frontier → built minimal machine (n=8, p=17, "the hydrogen atom of holographic
machines") → crystal audit (is_hydrogen_a_crystal.md), and stopped behind that note's
§4 fence. This note is the fourth rung, built by a 6-agent workflow (wf_276f8bb4-d0c:
4 Opus research clusters + fact judge + design judge, BOTH APPROVED; all corrections
applied, marked ⊳). Companion notes: smallest_machines.md,
smallest_holographic_machine.md, hologram_memory_or_processor.md,
quantum_capabilities_shadow_simulator.md.*

## 0. The rung in one paragraph

The free hydrogen atom is not a machine and cannot be made one by adding levels; real
hydrogen enters actual minimal quantum machines only as ORGANS (reset, memory, clock,
record — never processor); the quantum analog of Shannon's free state↔symbol exchange
is an exponentially asymmetric subsystems↔levels cliff, and a single atom sits at its
non-scalable corner — the literature's own worked example; and H₂ is the CONTENT the
minimal machines keep computing first, from Heitler–London's pencil (1927) to phase
estimation and VQE (2010–2017). The corpus thesis extends to a fourth instance —
hydrogen remembers by symmetry and computes only by breaking it — at [FRAMING] grade
with theorem-grade anchors, and ⊳ it is the ONLY row of the dichotomy ledger whose
no-computation side has no theorem (see §6 strength column).

## 1. The symmetry obstruction [FRAMING with theorem-grade anchors — not a theorem]

**The hidden symmetry [VERIFIED lit].** Pauli solved hydrogen algebraically from matrix
mechanics via the conserved Runge–Lenz vector (Z. Phys. 36, 336 (1926) — before the
Schrödinger equation's full deployment); Fock exhibited SO(4) by stereographic
projection of momentum space onto S³ (Z. Phys. 98, 145 (1935)); Bargmann unified them
(Z. Phys. 99, 576 (1936)). Two commuting su(2)'s from L ± A give E_n = −1/(2n²) and
the n²-fold degeneracy as SO(4) representation content [MEASURED, n = 1..7]. Kepler/
Coulomb is maximally superintegrable (5 constants; spectrum-generating so(4,2)).

**The broken syllogism [NO-BRIDGE].** "Exactly solvable ⇒ classically simulable ⇒ not
universal" fails at the middle link: integrable ≠ simulable (Bethe-ansatz eigenstates
can be highly entangled; Yang–Baxter gates can be universal). The rigorous anchors are
narrower and sharper [THM]: the classically-simulable classes are SPECIFIC
symmetry-closed algebras — Clifford (Gottesman–Knill), matchgates/free fermions
(Valiant 2002; Terhal–DiVincenzo 2002; Jozsa–Miyake 2008) — and each turns universal
under a MINIMAL symmetry-breaking addition (Clifford+T; matchgates+SWAP, Brod–Galvão).
The free atom belongs to this family morally (closed so(4)/so(4,2)) — [ANALOGY], not
proven identical to a Gaussian circuit.

**Honest negatives.** No "chaos ⇒ universal" theorem exists; and simplicity does not
preclude universality — a single-particle continuous-time quantum walk on a sparse
graph is BQP-universal (Childs, PRL 102, 180501 (2009)), so one may NEVER read
"not universal" off "looks simple/symmetric". The universal-Hamiltonian results run
one way only: Cubitt–Perez-Garcia–Wolf (Nature 528, 207 (2015), spectral-gap
undecidability) and Cubitt–Montanaro–Piddock (PNAS 115, 9497 (2018)) CONSTRUCT
non-integrable universal models; nobody proves the converse.

**The airtight core — and ⊳ the causal split (design judge).** What actually blocks
the free atom is not its symmetry but its AUTONOMY: a fixed Hamiltonian, no control
knob, no program port, no way to compose operations in time — a closed autonomous
system is a clock/oscillator, not a programmable machine [FRAMING, OPEN for
formalization]. The symmetry supplies the other two thirds: the MEMORY half (the rigid
SO(4) spectrum-ledger you can read but not write) and the BREAKING-NECESSITY half
(supplying control is exactly what breaks SO(4)). The slogan "maximal symmetry is
maximal memory and zero computation" is licensed only with this gloss attached.

## 2. Driven hydrogen: breaking buys complexity, not universality

Microwave ionization of Rydberg hydrogen (n = 63–69, ~70+ photons): Bayfield–Koch,
PRL 33, 258 (1974) — the founding experiment of the quantum-chaos regime.
Casati–Chirikov–Shepelyansky, PRL 53, 2525 (1984): classical chaotic diffusion above
the resonance-overlap border, capped by quantum dynamical localization. ⊳ The
Kepler-map formulation belongs to the review era (Phys. Rep. 154, 77 (1987)), not the
1984 letter. Honest negative: driven hydrogen is the paradigm of quantum chaos, NOT a
demonstrated computer — universality has only ever been put INTO driven/kicked systems
by design, never shown to emerge from chaos.

## 3. Hydrogen as the organ, never the machine [all VERIFIED lit]

| organ | instance | one verified number | source |
|---|---|---|---|
| RESET / purity | parahydrogen singlet → 2-proton register; ran Deutsch + Grover | initial-state purity 0.916 (≡ cooling to 6.4 mK or 0.45 MT at room T) | Anwar et al., PRL 93, 040501 (2004); Deutsch: PRA 70, 032324 (2004); Grover: Chem. Phys. Lett. 400, 94 (2004), ⊳ pure-state fraction 1.06 ± 0.04 (consistent with unity — not "purity", which is bounded by 1) |
| MEMORY | Rb electron spin hosted in SOLID parahydrogen | T₂ ≈ 0.1 s | Upadhyay–Weinstein, PRL 125, 043601 (2020) |
| CLOCK | hydrogen maser | ⊳ realization: GKR 1960; stability ~10⁻¹⁵ at 10³–10⁴ s per the VLBI-oscillator literature | Goldenberg–Kleppner–Ramsey, PRL 5, 361 (1960); e.g. arXiv:1104.4146 |
| RECORD | 1S–2S two-photon spectroscopy | 2 466 061 413 187 035(10) Hz — 4.2×10⁻¹⁵ | Parthey et al., PRL 107, 203001 (2011) |
| (antimatter record) | antihydrogen 1S–2S | 2×10⁻¹² CPT agreement | ALPHA, Nature 557, 71 (2018) |
| PROCESSOR | NONE — no gate-model processor uses H | Lyman-α 121.6 nm (VUV: no mature CW laser, lossy optics) is why platforms use Rb/Cs; H reached BEC 1998 (cryogenic/evaporative, not laser) as spectroscopy, not a register | Fried et al., PRL 81, 3811 (1998) |

The parahydrogen story makes the thesis literal at spin level, ⊳ with the mechanism
stated precisely: the singlet is the maximally symmetric two-spin state (I = 0,
rotation-invariant) — purity BY symmetry; chemical addition + magnetic inequivalence
of the product protons break the singlet's permutation/rotation symmetry into a
computational basis, and RF gates then compute. [ANALOGY/FRAMING — an instance, not a
theorem; do NOT fuse with the Eastin–Knill quantum-code dichotomy.]
⊳ Pun-guard carried forward: "quantum crystal" in this section is literal
condensed-matter usage (solid p-H₂; Silvera RMP 52; Van Kranendonk); the soundness =
zero-point-motion analogy remains [ANALOGY], ledger-only, per is_hydrogen_a_crystal.md
§4. [NO-BRIDGE] "single-molecule qubits in p-H₂ matrices": not established — the
matrix is a proposed sensing scaffold, not a demonstrated molecular qubit.

Reading: every organ hydrogen fills is a remember/read organ; the one organ it cannot
fill is the processor. "The hydrogen atom of machines" was apt for minimality — and
real hydrogen turns out to be the machine's reset, memory, clock, and record.

## 4. The quantum Shannon frontier [FRAMING, literature-grounded]

**The missing frontier [open problem].** There is NO published quantum analog of the
classical smallest-UTM state×symbol frontier (15,2)…(2,18). The QTM literature
(Deutsch, Proc. R. Soc. A 400, 97 (1985); Bernstein–Vazirani, SIAM J. Comput. 26,
1411 (1997) — efficient universal QTM, O(log T) amplitude precision) studies
existence, efficiency, precision, halting — never minimal (states × symbols). Two
principled reasons: the QTM halting problem makes "when a small QTM outputs"
ill-defined (Myers/Ozawa/Linden–Popescu), and the field re-based minimality onto the
circuit model — where it IS Shannon-shaped: almost any single two-qubit gate is
universal (Deutsch–Barenco–Ekert 1995; Lloyd, PRL 75, 346 (1995)), and Toffoli +
Hadamard crosses from classical- to quantum-universal by adding ONE non-classical
generator (Shi 2003; Aharonov 2003) — the exact analog of Shannon's "add one symbol".
Stating the smallest-UQTM question precisely is a contribution the note banks.

**The exchange and the cliff.** Classical states↔symbols trade freely; the quantum
axes are subsystems ↔ levels, and the trade is free as Hilbert-space bookkeeping but
exponentially asymmetric physically. Anchor, full text read by the agent and numbers
reproduced: Blume-Kohout–Caves–Deutsch, Found. Phys. 32, 1641 (2002) — scalability
requires "the effective number of degrees of freedom … grow nearly linearly with the
number of qubits"; their worked example is LITERALLY the hydrogen atom: encoding 2^N
dimensions in Rydberg levels forces r ~ 2^(2N/3) a₀ — for N = 100, ~5 solar diameters
— with ~2^(2N) control parameters and error correction impossible; the single atom is
their "physically unary" computer. Same exponential, renamed: exponential speedup
needs unbounded multipartite entanglement (Jozsa–Linden, Proc. R. Soc. A 459, 2011
(2003)); "quantum computing without entanglement" is the SAME move of deleting the
tensor product and paying exponential precision (Meyer, PRL 85, 2014 (2000); Biham–
Brassard–Kenigsberg–Mor 2004; Braunstein et al., PRL 83, 1054 (1999); Linden–Popescu
2001; ⊳ no Lloyd attribution — unverified, dropped). The honest middle: qudits of
BOUNDED dimension (Ringbauer et al., Nat. Phys. 18, 1053 (2022), trapped-ion universal
qudit processor, d ≤ 7).

**DiVincenzo scorecard, single H atom** (Fortschr. Phys. 48, 771 (2000)): passes
initialize, decoherence (ground-hyperfine), measure — for ONE qubit; fails scalability
(physically unary) and the entangling half of universal gates (no second subsystem).
⊳ Seam fixed (design judge): this corner and scorecard describe the DRIVEN/controlled
atom, which has already paid §1's price — any control breaks SO(4). The FREE atom is
not even weak-universal: it is the ledger, full stop.

## 5. Hydrogen as content: the loop closes [VERIFIED lit; ⊳ five fences bound]

Schrödinger (1926) solved the hydrogen ATOM; Heitler–London (Z. Phys. 44, 455–472
(1927)) solved the hydrogen MOLECULE — the first molecule quantum mechanics ever
computed, by hand, one year after wave mechanics. The same object returns as the first
content of the newest machines: H₂'s minimal-basis Hamiltonian block-decomposes to a
2×2, so one qubit suffices in the configuration basis (Lanyon et al., Nature Chemistry
2, 106 (2010), 2-photon chip, 20-bit phase estimation; ⊳ advance online Jan 2010) —
contemporaneous with the NMR counterpart (Du et al., PRL 104, 030502 (2010), 45-bit;
⊳ no priority adjudicated). Then: O'Malley et al., PRX 6, 031007 (2016) — ⊳ 4→2
qubits (the 1-qubit reduction belongs to Lanyon and to Bravyi–Gambetta–Mezzacapo–Temme
tapering, arXiv:1701.08213: three Z₂ symmetries, 4−3=1), first SCALABLE VQE and first
VQE on H₂ (⊳ Peruzzo et al. 2014 = first VQE, on HeH⁺, not H₂); Kandala et al.,
Nature 549, 242 (2017) — H₂/LiH/BeH₂; ⊳ Google 2020 (Science 369, 1084) — H₁₂
chains at HARTREE–FOCK/mean-field content, a bigger hydrogen run, not a bigger
correlation run. ⊳ Aspuru-Guzik et al. 2005 = the proposal, demonstrated on H₂O/LiH
on a CLASSICAL simulator — never an H₂ or hardware result; the experiments' retreat
to the minimal molecule is the story.

**The two minimal machines [FRAMING with a hard fence].** Size-analogy REAL: VQE-on-H₂
lives on 1–2 qubits; our p = 17 STARK certifies a 2×2-block-scale relation (fold on
μ₈, FRI 8→4→2→1). [NO-BRIDGE on function]: VQE simulates physics APPROXIMATELY (a
variational upper bound with error bars, no certificate); the STARK certifies
arithmetic EXACTLY (an exact F₁₇ statement, probabilistically sound at ~1/2 per
query). Both are ~2-qubit-scale minima, but minimal instances of OPPOSITE primitives —
the size coincidence is real, the function coincidence is false. That asymmetry IS the
corpus's compute-vs-certify split.

## 6. The fourth rung, entered in the ledger ⊳ (with theorem-strength column)

| level | remembers by symmetry | computes by breaking it | strength |
|---|---|---|---|
| monoid | group of units, no proper idempotent | idempotent writes, Landauer cost | [THM, algebra] |
| crystal | a perfect crystal cannot store | defects/broken symmetry store | [EXACT reading of the monoid THM via the machine map] |
| quantum code | Eastin–Knill: transversal = finite group | non-transversal magic/switching | [THM] |
| hydrogen | SO(4) spectrum = a rigid read-only ledger | control breaks SO(4); driven atom → chaos; PHIP singlet → RF gates | ⊳ [FRAMING with anchors — the only row with NO theorem on the no-computation side] |

The four rows must never read as equally proven. The hydrogen row's three-part
anatomy: memory half = symmetry (theorem-grade representation theory);
breaking-necessity half = control generically breaks SO(4) (anchored); no-computation
half = autonomy/no-knob [FRAMING, OPEN].

## 7. Fences (complete)

- The symmetry obstruction is never a theorem; "solvable ⇒ simulable ⇒ not universal"
  is [NO-BRIDGE]; Childs 2009 forbids reading non-universality off simplicity.
- Five content fences of §5 (Aspuru-Guzik, O'Malley 4→2, 1-qubit attribution,
  Peruzzo/HeH⁺, Google/mean-field) bind on any retelling.
- PHIP instance: [ANALOGY/FRAMING], never fused with Eastin–Knill.
- "Quantum crystal" literal here; zero-point/soundness analogy stays ledger-only
  (is_hydrogen_a_crystal.md §4).
- Size-analogy of the two minimal machines is ledger-grade, not a paper claim.
- Kepler map: 1987 review, not the 1984 PRL. Maser: PRL 5, 361 (1960) (a reprint
  volume mislabels it vol. 8). Bravyi tapering: cite arXiv:1701.08213, no journal.

## 8. Judge ledger

Fact judge: APPROVED — every load-bearing citation verified against primary sources
(list in workflow output), 7 minor notes folded in above. Design judge: APPROVED as
[FRAMING]-with-anchors, corpus-discipline compliant; 9 corrections, all applied ⊳:
free-vs-driven seam bridged (§4); slogan causal split (§1); theorem-strength column
(§6); maser realization/stability split (§3); "pure-state fraction" not "purity 1.06"
(§3); Lloyd dropped (§4); quantum-crystal fence carried (§3); five content fences
verbatim (§5); PHIP mechanism precise (§3).

## References introduced (beyond corpus)

Pauli, Z. Phys. 36, 336 (1926) · Fock, Z. Phys. 98, 145 (1935) · Bargmann, Z. Phys.
99, 576 (1936) · Bayfield–Koch, PRL 33, 258 (1974) · Casati–Chirikov–Shepelyansky,
PRL 53, 2525 (1984); Phys. Rep. 154, 77 (1987) · Valiant, SIAM J. Comput. 31, 1229
(2002) · Terhal–DiVincenzo, PRA 65, 032325 (2002) · Jozsa–Miyake (2008) ·
Brod–Galvão · Childs, PRL 102, 180501 (2009) · Cubitt–Perez-Garcia–Wolf, Nature 528,
207 (2015) · Cubitt–Montanaro–Piddock, PNAS 115, 9497 (2018) · Bowers–Weitekamp, PRL
57, 2645 (1986) · Anwar et al., PRL 93, 040501 (2004); PRA 70, 032324 (2004); Chem.
Phys. Lett. 400, 94 (2004) · Upadhyay–Weinstein, PRL 125, 043601 (2020) ·
Goldenberg–Kleppner–Ramsey, PRL 5, 361 (1960) · Parthey et al., PRL 107, 203001
(2011) · ALPHA, Nature 557, 71 (2018) · Fried et al., PRL 81, 3811 (1998) · Deutsch,
Proc. R. Soc. A 400, 97 (1985) · Bernstein–Vazirani, SIAM J. Comput. 26, 1411 (1997)
· Deutsch–Barenco–Ekert, Proc. R. Soc. A 449, 669 (1995) · Lloyd, PRL 75, 346 (1995)
· Shi, QIC 3, 84 (2003) · Aharonov, quant-ph/0301040 · Blume-Kohout–Caves–Deutsch,
Found. Phys. 32, 1641 (2002) · Jozsa–Linden, Proc. R. Soc. A 459, 2011 (2003) ·
Meyer, PRL 85, 2014 (2000) · Biham et al., Theor. Comput. Sci. 320 (2004) ·
Braunstein et al., PRL 83, 1054 (1999) · Ringbauer et al., Nat. Phys. 18, 1053
(2022) · DiVincenzo, Fortschr. Phys. 48, 771 (2000) · Aspuru-Guzik et al., Science
309, 1704 (2005) · Lanyon et al., Nature Chemistry 2, 106 (2010) · Du et al., PRL
104, 030502 (2010) · Peruzzo et al., Nat. Commun. 5, 4213 (2014) · O'Malley et al.,
PRX 6, 031007 (2016) · Bravyi et al., arXiv:1701.08213 · Kandala et al., Nature 549,
242 (2017) · Arute et al., Science 369, 1084 (2020) · Heitler–London, Z. Phys. 44,
455 (1927) · Eastin–Knill, PRL 102, 110502 (2009) · corpus: is_hydrogen_a_crystal.md,
smallest_machines.md, smallest_holographic_machine.md, hologram_memory_or_processor.md.
