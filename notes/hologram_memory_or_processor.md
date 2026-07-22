# Can a hologram compute, or only remember? (the dichotomy at three levels)

*2026-07-22, machine-algebra thread (Sense C). Round question: does the group-vs-idempotent
dichotomy of von_neumann_algebra_map.md have a quantum-code instance, and what does that do
to (a) the "holographic computer" ambition and (b) the Part II title decision (HANDOFF §6,
USER DECIDES)? Two Opus research agents, citations verified online. Tags as usual:
[VERIFIED lit] / [EXACT] / [MEASURED] / [FRAMING] / [PRIOR-ART] / [KILLED].*

*Scope stamp: sequel/Appendix-B grade framing + one title-decision evidence package.
Nothing here is a contribution of the paper.*

---

## 0. Verdict in one paragraph

The dichotomy — symmetry-respecting operations form a group and therefore cannot compute
universally or store irreversibly; computation enters only through non-group structure
(idempotents, measurement, magic) — holds at three independent levels, each with verified
literature, one with our own measurement. At the quantum-code level it is a theorem
(Eastin–Knill), sharpened for holographic codes specifically (transversal ⊆ Clifford,
2021), and REFUTED at the naive organ level by a 2025 construction of holographic codes
with universal fault-tolerant logic — which achieves universality precisely by injecting
non-transversal, non-Clifford structure, i.e. the dichotomy operating one level down. The
defensible sentence: **the holographic isometry is a protection organ; it becomes a
processor only by adding non-group machinery; the protected substrate never computes
universally by its own symmetry-respecting operations.**

## 1. Sense C (position relative to crystal_groups_and_information.md)

The orchestrator's note splits "crystal group" into Sense A (physical point group →
response tensors, Nye, analogy) and Sense B (algebraic symmetry of μ_n → coding/soundness,
the contribution). This thread is a third object — **Sense C: the symmetry of the MACHINE
DYNAMICS** — the transformation monoid of the state set, whose group of units is the
reversible part and whose idempotents are the writes (von_neumann_algebra_map.md §2,
MEASURED). Three senses, three different groups, one pun guard.

Sense C also gives a dynamics-level companion to symmetry_tensor_map.md's honest deflation
("COMPUTE/CERTIFY/general-STORE are not tensor-mediated"): response tensors are
G-invariant — symmetry-respecting — objects, and symmetry-respecting structure is exactly
what cannot write or universally compute. The deflation is not an accident of tensor rank;
it is the dichotomy. [FRAMING]

## 2. The dichotomy at three levels

**Level 1 — classical machines (semigroup).** [VERIFIED lit + MEASURED]
- Algebra half: permutation automata ⇔ transition monoid is a group ⇔ group languages
  (Thierrin, Math. Systems Theory 2, 1968; Eilenberg vol. B; Pin). DeDeo (Chaos 21,
  037106, 2011, arXiv:1106.5778) runs the actual Krohn–Rhodes/holonomy decomposition and
  labels the layers reversible (groups) vs irreversible (flip-flop resets) — but with NO
  thermodynamics (his "dissipation" is explicitly non-thermal, footnote 17 there).
- Thermodynamic half: Ouldridge & Wolpert (New J. Phys. 25, 123013, 2023,
  arXiv:2208.06895) prove: DFA update invertible ⇔ zero entropy production; non-invertible
  ⇔ positive EP with per-step cost ⟨ln L_c⟩ (L_c = pre-image "island" size = generalized
  Landauer collapse, ln 2 for one flip-flop reset) — with NO semigroup/KR language.
- Our toy instance [MEASURED, experiments/von_neumann_monoid.py Part 3]: units erase
  exactly 0 bits; each LOAD/STORE erases exactly 1.000 bit — the collapse cost sits
  entirely on the idempotent generators. (This is an O–W-type accounting on a toy machine,
  not a new result.)

**Level 2 — physical crystals.** [FRAMING over VERIFIED lit] A pure symmetry group has no
proper idempotents: a perfect crystal cannot store. Storage is broken symmetry — domains,
winding numbers, physical defects; the label is group-valued (π_n), the WRITE is
dissipative (von_neumann_algebra_map.md §3; Mermin RMP 51, 1979; RSFQ flux quanta).

**Level 3 — quantum codes.** [VERIFIED lit]
- **Eastin–Knill** (PRL 102, 110502, 2009, arXiv:0811.4262): on any code detecting an
  arbitrary single-subsystem error, the transversal logical gates form a FINITE group
  (zero-dimensional Lie group), hence cannot approximate a continuous universal set.
  Protected ops = a group; universality requires leaving it.
- Every standard escape leaves the group via measurement or magic: magic-state
  distillation (Bravyi–Kitaev, PRA 71, 022316, 2005), code switching
  (Paetznick–Reichardt, PRL 111, 090505, 2013), gauge fixing (Bombín, NJP 17, 083002,
  2015), pieceable FT (Yoder–Takagi–Chuang, PRX 6, 031039, 2016). Measurement plays both
  roles: protective (syndrome extraction) and computational (T-teleportation) — the same
  non-unitary, idempotent-like primitive on both sides of the memory/processor line.
- Continuous-symmetry sharpening: exactly covariant codes under a continuous group cannot
  correct exactly; infidelity lower bounds ~1/n (Faist–Nezami–Albert–Salton–Pastawski–
  Hayden–Preskill, PRX 10, 041018, 2020; Kubica–Demkowicz-Dobrzański, PRL 126, 150503,
  2021; Zhou–Liu–Jiang, Quantum 5, 521, 2021). The more symmetry you demand the code
  respect, the worse it protects — symmetry and protection themselves trade off.

The three levels are logically independent instances of one algebraic fact (groups have
no proper idempotents), not one theorem — keep them as parallel rows, never fuse into a
"grand dichotomy theorem" [pun-guard discipline].

## 3. Can a hologram compute? The literature answer

- Holographic codes enter the literature as MEMORIES: bulk/boundary erasure protection
  (Almheiri–Dong–Harlow, JHEP 04, 2015; HaPPY, JHEP 06, 2015), benchmarked as such.
- **2021, the restriction:** transversal logical operations on holographic stabilizer
  codes (localized logical subsystems) are contained in the CLIFFORD group — "severely
  restricted" (Cree–Dolev–Calvera–Williamson, PRX Quantum 2, 030337, 2021,
  arXiv:2103.13404). Resonant upstream fact: holographic QEC is incompatible with exact
  global symmetry (Harlow–Ooguri, PRL 122, 191601, 2019) — the symmetry that would give
  nice transversal gates is what holography forbids.
- **2025, the reversal-with-a-catch:** heterogeneous holographic codes achieve UNIVERSAL
  fault-tolerant logic on the boundary (Steinberg–Fan–Eisert–Feld–Jahn–Cao,
  arXiv:2504.10386, Apr 2025; preprint, journal venue unconfirmed). Refined mechanism
  (full text read): alternating hyperbolic tiling {q₁, p/2, q₂} (hyperbolic iff
  1/q₁+1/q₂+2/p < 1, e.g. {8,2,16}) with TWO seed codes whose finite transversal groups
  are COMPLEMENTARY — Steane ⟦7,1,3⟧ (transversal Cliffords) alternating with quantum
  Reed–Muller ⟦15,1,3⟧ (transversal T); both CSS so CX is transversal throughout; T̄ is
  (T†)^⊗15 on QRM tensors, pushed through Steane layers (non-transversal there) and
  re-converging to transversal form; branch-reconnection after two layers = built-in
  code switching. Eastin–Knill is intact per layer (each code's transversal group stays
  finite); universality is a property of the heterogeneous composite plus the switching
  maps, which belong to NEITHER code's protected group. Cree et al. is evaded by
  HYPOTHESIS VIOLATION, not contradiction: their no-go assumes subsystem complementary
  recovery; these codes satisfy only the weaker operator-algebra (sub-algebra)
  reconstruction, so transversal T on the QRM side is permitted. Numbers: holographic
  QRM alone has erasure threshold ≈19.2% (capacity bound 50%); the heterogeneous code
  saves 21.8% physical qubits vs standard two-layer concatenation; logical distance
  scaling beats √n; a "black hole" deformation (remove central tensors) gives
  finite-rate, multiply-addressable universal FT blocks. Stated limitations: ideal
  syndrome extraction assumed; mostly zero-rate asymptotics. "Never a processor" is
  refuted; "a processor only via non-group operations" is confirmed — with "non-group"
  now meaning precisely: operations outside any single code's finite protected group
  (the union of two symmetry groups plus switching generates what neither group can).

So the answer to the round's question: **a hologram remembers by symmetry and computes
only by breaking it.** The holographic part of any machine is its protection organ — in
our machine's anatomy, the vitreous + certifying organs, not CA.

## 4. Title-decision evidence (HANDOFF §6 — USER DECIDES, this is input only)

- FOR "Holographic Machines": the machine's actual novelty (organs v–vi: commit/quench +
  fold/query) IS the protection/verification side — exactly what holography names; BFLS
  pedigree stands; and hologram-in-crystal keeps the pairing coherent (6e991de). The
  2021/2025 QEC results make "holographic = memory/certifier, not processor" a literature-
  grounded reading rather than a metaphor.
- AGAINST: "holographic quantum computing" is now an ACTIVE QEC research phrase with a
  2025 flagship claiming universal holographic processors — a live collision our title
  would inherit (on top of the HoloLens/optics collisions already logged). "Crystallic
  Machines" collides with nothing.
- Net evidence (not a decision): if the title is meant to name the two new organs,
  "Holographic" is apt and now better-grounded than before; if it names the whole
  machine, it overclaims the processor and steps into an active subfield's namespace.

## 5. Landauer × Krohn–Rhodes: prior-art verdict [PARTIAL — cite, don't claim]

Adversarial sweep (~20 query families, both closest papers read in full):
- The two halves are PUBLISHED separately: DeDeo 2011 (KR layering labeled
  reversible/irreversible, no kT·ln2) and Ouldridge–Wolpert 2023 (invertible ⇔ zero EP,
  per-step ⟨ln L_c⟩ cost, no KR/semigroup). Also Maroney (PRE 79, 031105, 2009) for
  generalized erasure costs; Thierrin 1968 for the group-automaton equivalence.
- The explicit fusion (wreath decomposition as a THERMODYNAMIC factorization: group
  layers dissipation-free, aperiodic/U₃ layers carrying the collapse cost) is apparently
  unclaimed [absence risk LOW–MEDIUM; residual blind spots: Rhodes' wild book full text,
  the 1988 "Automata, Brains, and Behavior" volume]. But it is THIN: a concatenation of
  two published halves — claimable only as a small expository synthesis note citing both,
  never as a result.
- **[KILLED as a claim]** the specific idea "number of flip-flop layers lower-bounds
  erasure cost per step": technically shaky (KR complexity counts GROUP layers; the true
  per-step bound is log pre-image collapse, not a layer count). Do not state it anywhere
  without a proof relating the two — none exists.
- Disposition: von_neumann_algebra_map.md §2's [GAP] tag is hereby RESOLVED to
  [PARTIAL/PRIOR-ART]; follow-up §7 item 2 there is closed (outcome: cite-and-scope).

## 6. Address-translation analogy: killed at the classical level

The parked [SUGGESTIVE] item "virtual→physical address translation ≅ bulk→boundary
encoding isometry" (von_neumann_algebra_map.md §5):
- **[PRIOR-ART, classical]** erasure-coded storage ALREADY presents a logical address
  space over physical shards with an explicit logical→physical translation map (RAID
  striping; Ceph/HDFS erasure coding; LBA-mapping patents). The mundane reading is
  established engineering. No novelty at this level — none will be claimed.
- The specifically quantum/holographic framing (page table ≅ bulk→boundary isometry of a
  quantum erasure code) was not found in the literature [absence confidence MEDIUM-HIGH],
  but it inherits the classical shadow above.
- Disposition: **demoted from [SUGGESTIVE] to at most one Appendix-B clause** ("erasure-
  coded storage virtualizes an address space; holographic codes do the same for bulk
  operators"), fully credited to the storage literature; recommend dropping it entirely.

## 7. What survives for the sequel (ranked)

1. The three-level dichotomy table (§2–§3) as an Appendix-B panel: fully cited, honest,
   and it EXPLAINS the machine anatomy split (protected organs vs the two non-invertible
   organs). [FRAMING, strong]
2. The title-evidence package (§4) — hand to the user with the decision.
3. Optional 1-page expository synthesis "the thermodynamic reading of Krohn–Rhodes",
   citing DeDeo + Ouldridge–Wolpert + Thierrin (§5). Low priority; write only if the
   sequel wants a physics-of-computation appendix.
4. SgpDec/holonomy decomposition of a Crystalline round (unchanged from
   von_neumann_algebra_map.md §7.1) — now with DeDeo 2011 as the methodological
   precedent to cite.

## References introduced by this note (agent-verified unless marked)

Eastin & Knill, PRL 102, 110502 (2009), arXiv:0811.4262 · Bravyi & Kitaev, PRA 71,
022316 (2005) · Paetznick & Reichardt, PRL 111, 090505 (2013) · Bombín, NJP 17, 083002
(2015) · Yoder–Takagi–Chuang, PRX 6, 031039 (2016) · Gottesman & Chuang, Nature 402, 390
(1999) [standard, unverified this round] · Faist et al., PRX 10, 041018 (2020),
arXiv:1902.07714 · Hayden–Nezami–Popescu–Salton, PRX Quantum 2, 010326 (2021) · Woods &
Alhambra, Quantum 4, 245 (2020) · Zhou–Liu–Jiang, Quantum 5, 521 (2021) ·
Kubica–Demkowicz-Dobrzański, PRL 126, 150503 (2021) · Cree–Dolev–Calvera–Williamson, PRX
Quantum 2, 030337 (2021), arXiv:2103.13404 · Harlow & Ooguri, PRL 122, 191601 (2019) ·
Steinberg–Fan–Eisert–Feld–Jahn–Cao, arXiv:2504.10386 (2025, preprint) · Preskill Ph219
Ch. 7–8 · Gottesman, quant-ph/9705052 · DeDeo, Chaos 21, 037106 (2011), arXiv:1106.5778
· Ouldridge & Wolpert, NJP 25, 123013 (2023), arXiv:2208.06895 · Boyd–Mandal–Crutchfield,
PRX 8, 031036 (2018) · Wolpert, J. Phys. A 52, 193001 (2019) · Maroney, PRE 79, 031105
(2009) · Thierrin, Math. Systems Theory 2, 83–90 (1968) · Eilenberg vol. B (1976) · Pin,
*Mathematical Foundations of Automata Theory*.
