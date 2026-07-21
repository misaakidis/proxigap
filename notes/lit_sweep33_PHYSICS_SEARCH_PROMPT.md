# Lit sweep #33: PHYSICS_SEARCH_PROMPT — constrained lattice counting

*2026-07-21. Executed [`PHYSICS_SEARCH_PROMPT.md`](PHYSICS_SEARCH_PROMPT.md). Same discipline: citations; answered / partial / **[NOT FOUND]**; paper-states vs inferred. Devil’s-staircase / partial commensurability already measured negative — not re-opened. Hamiltonian/dynamics/T vocabulary excluded except where needed to identify a counting technique.*

---

## Executive summary

| Item | Exact ask? | Headline |
|---|---|---|
| **1** Exact GS counting techniques | **Partial** | Ice / dimers / vertex: exact counts **FOUND**, all need **local** constraints; global Fourier-type constraints **[NOT FOUND]** |
| **2** Forced + accidental, quantitative | **Partial** (vocabulary FOUND; programme split **[NOT FOUND]**) | Maxwell counting / CLS packing / ObD — different “accidental”; no bound on non-symmetry GS under global pins |
| **3** Sub-extensive residual entropy at fixed `m` | **Partial** | Examples **FOUND** (`∝ N^{2/3}`, `∝ L²` in volume `L³`); all from **local** packing geometry; global-constraint poly(`n`) **[NOT FOUND]** |
| **4** QMC / ultracold vs random-model excess | **[NOT FOUND]** | Literature reports phases / stiffness / structure factors, not `#configs` vs random |

**For the programme:** physics supplies exact *local*-constraint technology and a few sub-extensive entropy examples, but nothing that handles genuinely global (non-localising) Fourier pins — consistent with the prompt’s structural exclusion of transfer matrices / Bethe ansatz. No phenomenology found that would predict accidental fibres larger than the random model by more than a bounded factor.

---

## Item 1 — Exact ground-state counting for constrained lattice models

### Classical exact counts — **FOUND** (local only)

| Cite | What is counted | Technique | Local? |
|---|---|---|---|
| Pauling (1935) | Ice residual entropy estimate | Local ice-rule counting | Yes |
| Lieb, PRL **18** (1967); Phys. Rev. **162** (1967) | Square ice: `W = (4/3)^{3/2}` | Transfer matrix + Bethe ansatz | **Yes** (vertex ice rule) |
| Baxter, *Exactly Solved Models…* (1982) | Six- / eight-vertex | TM / Yang–Baxter | Yes |
| Kasteleyn (1961/63); Temperley–Fisher | Dimer coverings on planar graphs | Pfaffian / Kasteleyn orientation | **Yes** (edge occupancy; planarity) |
| Spin ice / pyrochlore (survey literature) | Ice-rule configurations on corner-sharing tetrahedra | Local 2-in-2-out; sometimes loop algorithms | Yes |

**Paper states (standard):** these methods factor the constraint into local (vertex / face / edge) conditions so that the partition function becomes an eigenvalue, determinant, or Pfaffian.

### Global / non-local constraints — **[NOT FOUND]**

**Paper states** (e.g. Crutchfield et al., Entropy **24** (2022), on transfer matrices): TM succeeds only when the configuration measure factors over contiguous blocks of finite size (finite-memory Markov). It **fails** for long-range interactions / disorder that destroy that factorisation.

**Inference (flagged), matching the prompt:** the programme’s pinned Fourier modes are linear forms supported on almost the whole cyclic lattice; every nonzero combination is non-local. That is exactly outside the TM / Bethe / Kasteleyn hypothesis class.

| Technique that might seem to help | Verdict for global Fourier pins |
|---|---|
| Tensor-network contraction of vertex models (e.g. Phys. Rev. E **97**, 033303 (2018)) | Still encodes **local** vertex truth tables; ICD compresses local constraints — does not paper-state global Fourier pins |
| Garlaschelli et al., arXiv:1710.11422 (microcanonical ↔ canonical beyond ensemble equivalence) | Exact relations for enumerating configs under **hard constraints** via canonical covariances — constraints are typically extensive local / graph-degree type, not Fourier modes on `μ_n`. Transfer to our pins: **[NOT FOUND]** as stated |
| Character-sum / Fourier analysis of lattice gases | Exists in ANT/coding; not a statistical-mechanics exact-count engine for residual entropy |

**Honest answer to the critical question:** *Does anything in this literature handle genuinely global constraints?* **[NOT FOUND]** among ice / dimer / vertex / standard TM methods. Closest “hard constraint” combinatorics (Garlaschelli) still does not paper-state global Fourier pinning on a cyclic group.

---

## Item 2 — Forced + accidental decomposition made quantitative

### Physics “accidental” ≠ programme “accidental”

| Physics usage | Programme usage |
|---|---|
| Accidental degeneracy = energy coincidence **not** protected by an *apparent* symmetry of the Hamiltonian (often later revealed as hidden symmetry, or lifted by ObD) | Accidental = constraint-satisfying configs with **no** coset / symmetry reason |
| Forced (in frustration) ≈ obeying local ice / Maxwell constraints | Forced = full `μ_{d₀}`-coset condensate (symmetry-invisible to pinned modes) |

### What is quantitative — **FOUND**, wrong shape

| Cite | Paper states | Match to forced/accidental gas bound? |
|---|---|---|
| Maxwell constraint counting (frustrated magnets; e.g. “spin origami” arXiv:1705.00015) | `#` DOF − `#` local constraints → residual entropy estimate | Local underconstraint counting — not a bound on non-symmetry configs under global pins |
| Flat-band hard-core bosons (Mielke; Huber–Mielke line graphs; Derzhko–etc.; PRB **109**, 245137 (2024)) | Exact GS = pack non-overlapping compact localised states (CLS); degeneracy = combinatorial choices of CLS positions | Degeneracy is **forced by local avoidance** of CLS supports — closer to condensate packing than to structureless gas |
| Order-by-disorder (Villain; modern ObD reviews) | Fluctuations **lift** accidental classical degeneracy, selecting a subset | Opposite direction: reduces GS manifold; does not bound a leftover “gas” under fixed global constraints |

**Quantitative bound on the number of non-symmetry-related ground states under global constraints, analogous to poly(`n`) gas:** **[NOT FOUND].**

No paper found that splits a ground-state manifold into “symmetry-forced ∪ structureless accidental” and then proves the accidental piece is at most polynomial in system size for Fourier-type pins.

---

## Item 3 — Frustration / residual entropy at fixed particle number; sub-extensive targets

### Extensive residual entropy at fixed filling — **FOUND** (usual)

- Triangular Ising AF / hard-core bosons at `n=1/2`: macroscopic classical degeneracy (Wannier).
- Flat-band HCB below critical filling: extensive residual entropy from CLS placements (binomial / hard-hexagon lower bounds — Mielke / arXiv:1112.0131).
- Kagome / RK dimer liquids: extensive or topological residual entropy (`γ = log 2`, not poly).

These are **extensive** (`S/N → const > 0`) — the opposite of the programme target.

### Sub-extensive residual entropy — **FOUND** (rare; local geometry)

| Cite | Scaling | Mechanism |
|---|---|---|
| Haag-Fank–Mielke, arXiv:2604.19703 (flat-band bosonic Hubbard on line graph of 3D cubic) | At critical `N_c`: entropy `∝ N_c^{2/3}` (paper states: proved); below `N_c`: extensive | Packing localised flat-band states; related to 4-cycle decompositions |
| Field-tuned frustrated Ising (e.g. arXiv:1606.02972) | Residual entropy `∝ L²` in volume `L³` (sub-extensive) | Decoupled chains after field ordering — count of independent 1D choices |
| Spin origami / kagome distortions (arXiv:1705.00015) | Subextensive zero modes / Dirac line nodes | Mechanical / Maxwell counting after partial lifting |

**Paper states:** these sub-extensive counts come from **geometric packing** or **dimensional reduction to lower-D free choices**, still rooted in local constraints / localised orbitals.

### Polynomial residual entropy under **global** Fourier constraints at fixed `m` — **[NOT FOUND]**

No hard-core boson / lattice-gas result found where:
- particle number `m` is fixed,
- constraints are global momentum / Fourier pins,
- and ground-state (or constraint-satisfying) degeneracy is proved `≤ n^{O(1)}`.

**Inference (flagged):** the programme’s target (sub-extensive = poly(`n`) gas) is unusual in physics precisely because exact methods produce either extensive ice-rule entropy or geometrically packed CLS entropy — not global-pin counting.

---

## Item 4 — QMC / ultracold evidence of anomalously large degeneracies vs random

### What is reported — **FOUND** (different observables)

Typical hard-core boson / optical-lattice literature (Paredes et al. Nature 2004 Tonks–Girardeau; Rigol–Muramatsu; QMC of Bose–Hubbard with superlattices; triangular-lattice supersolids Melko–Sandvik–etc.):

- Phase diagrams (SF / Mott / CDW / supersolid),
- Superfluid stiffness, structure factors, gaps,
- Sometimes classical macroscopic degeneracy **lifted** by quantum fluctuations (order-from-disorder).

**Paper states:** these measure dynamical / response / order-parameter quantities.

### Excess of constraint-satisfying configurations over a random-model prediction — **[NOT FOUND]**

No QMC or ultracold-atom paper found that:
1. enumerates (or estimates) the number of configurations satisfying a set of global Fourier / momentum constraints, and
2. compares that number to the random-subset expectation, and
3. reports a super-bounded excess.

**Inference (flagged):** that comparison is a combinatorial diagnostic native to the programme; it is not a standard ultracold observable. Absence is expected, not a near miss.

---

## Cross-check against prompt exclusions

| Excluded | Status |
|---|---|
| Devil’s staircase / partial `d∣n` cosets | Already **[MEASURED, negative]** in prompt §1 — not re-suggested |
| Roton / two-fluid / Landau as framing | Skipped |
| He-4 fluid experiments | Skipped |
| Hamiltonian dynamics / finite `T` as primary object | Used only to locate counting techniques |

---

## Programme implications

1. **Do not expect** ice / Kasteleyn / Bethe technology to count accidental fibres — locality is load-bearing and our constraints fail it.
2. **Sub-extensive entropy examples exist** in flat-band / field-decoupled magnets, but their mechanism (CLS packing, chain counting) is closer to the **condensate** side than to the structureless gas.
3. **No physics report** of accidental manifolds beating the random model by more than `O(1)` under global pins — consistent with the measured counting-generic diagnosis.
4. Remaining value of the physics correspondence: Matsubara–Matsuda partition-function identity (already banked) and vocabulary discipline — **not** a transferable exact-count engine for (R★).

---

## Bibliography (anchors)

1. Lieb, PRL 18 (1967); Phys. Rev. 162 (1967) — square ice.
2. Baxter, *Exactly Solved Models in Statistical Mechanics* (1982).
3. Kasteleyn; Temperley–Fisher — dimer Pfaffians.
4. Crutchfield et al., Entropy 24 (2022) — TM locality hypothesis.
5. Garlaschelli et al., arXiv:1710.11422 — microcanonical enumeration via canonical covariances.
6. Maxwell counting / spin origami, arXiv:1705.00015.
7. Flat-band HCB: Mielke; arXiv:1112.0131; PRB 109, 245137 (2024); Haag-Fank–Mielke arXiv:2604.19703 (`∝ N^{2/3}`).
8. ObD surveys / Villain; field-tuned subextensive entropy arXiv:1606.02972.
9. Ultracold HCB / QMC: Paredes Nature 2004; Melko–Sandvik supersolid; Rigol et al. — phases, not config-vs-random counts.
10. Matsubara–Matsuda, PTP 16 (1956) — already in corpus (`seed_formula_lattice_gas.md`).
