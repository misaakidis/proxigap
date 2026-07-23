# Crystalware, strengthened: the materials science of information (v2)

*2026-07-23. v2 SUPERSEDES the same-day v1 (which had 11 rows and no history). This
version is the product of a 9-agent research round — 7 parallel Opus cluster-researchers
(history, phase-change, quantum platforms, clocks/RF, photonics, memory mechanisms,
prior-art fence) + 2 adversarial judges (facts: 11/12 spot-checks CONFIRMED at source;
honesty: PASS with required fixes — ALL fixes applied below and marked ⊳). Tags as
usual; the section is sequel/Appendix-B grade; its contribution is an ORGANIZATION plus
one built machine, never new physics.*

## 0. The reframing (unchanged from v1, restated)

Do not ask which symmetry class computes — ill-posed, the retracted 2^k pun. INVERT:
start from the crystals we already use to process information, read off the property
each provides, and organize by the **algebraic von Neumann organ** it serves. The
deliverable: a catalog — crystal → symmetry → property → organ → licensing → status →
ONE key number. Two spines organize it: the **group/idempotent dichotomy** (symmetry
provides the reversible organs; broken symmetry, defects, and barrier-held metastable
states provide the irreversible ones) and the **licensing discipline** (Nye-EXACT only
for response tensors; band structure / topology / defect / engineering elsewhere).

⊳ LICENSING PRECISION (judge-required, replaces v1's loose phrasing): Neumann/Nye gives
a NECESSARY condition, not an iff — d_ijk vanishes identically in all 11 centrosymmetric
classes; of the 21 acentric classes all but 432 permit piezoelectricity (20 of 21; 432
is acentric yet tensor-dead by rep mismatch). And for STORAGE the theorem licenses only
WHICH classes may host spontaneous polarization (the 10 polar classes) — a
classes-that-CAN-host statement, never a store-license: the BIT is provided by the
broken symmetry itself.

## 1. A century of crystalware (the historical arc) [all dates verified at source]

Information technology began as literal crystal technology, and never stopped:

- **1901/1904 — Galena.** Bose patents the point-contact crystal detector (US 755,840,
  filed 1901); the 1906 trio (Dunwoody's carborundum, filed first; Pickard's silicon,
  granted first) makes it practical; cheap galena dominates. Radio receivers are
  "crystal sets" BECAUSE of the crystal. Licensing note: galena is centrosymmetric
  (m-3m) — rectification is the Schottky point contact (an engineered interface), not
  crystal symmetry. The first information crystal was already empirically licensed.
- **1921/1927 — Quartz.** Cady's oscillator (1921), then the Marrison–Horton quartz
  CLOCK at Bell Labs (1927; 50 kHz X-cut, ~0.2 s/day). The Nye-licensed era begins:
  class 32 is acentric, the piezo tensor survives.
- **1947/1954 — Germanium → Silicon.** Bardeen–Brattain point-contact transistor on
  single-crystal Ge (16 Dec 1947); Teal's grown-junction silicon transistor at TI
  (1954), the crystal grown by Czochralski PULLING — the compute era is a
  crystal-growth story.
- **1960 — Ruby.** Maiman's Cr³⁺:Al₂O₃ laser (694.3 nm, 16 May 1960): the first
  coherent light source is a DOPED crystal — defect-licensed gain (⊳ judge nit applied:
  the trigonal host field sets the Cr³⁺ levels, but no tensor property licenses the
  organ role; the gain is dopant-licensed).
- **1968 — Ovshinsky.** Reversible switching in disordered chalcogenides (PRL 21,
  1450): the crystal↔glass bit is born.
- **1969 — Seiko Astron, 8192 Hz = 2^13.** ⊳ The first quartz WATCH did not run at
  32768 Hz — it ran at 8192 Hz, ALSO a power of two; the industry later quadrupled to
  32768 = 2^15 (15 divide-by-2 stages → exactly 1 Hz). The wrist has carried a
  power-of-two crystal clock from day one — with the honest note that the divider
  arithmetic lives in CMOS counters, not in the crystal; quartz serves CC only.
- **1987→ — Engineered crystals.** Photonic crystals (Yablonovitch PRL 58, 2059; John
  PRL 58, 2486): the lattice itself becomes a design variable. 2008: memristor
  (Strukov, Nature 453, 80) and racetrack (Parkin, Science 320, 190). 2011: HfO₂
  ferroelectricity (Böscke, APL 99, 102903) — CMOS-compatible ferroic memory. 2010s–20s:
  ion Coulomb crystals become commercial quantum processors; lattice clocks reach
  8.1×10⁻¹⁹.

## 2. The catalog (rows; ⊳ = judge-corrected). Key: [G] group / [I] idempotent side

**Historical foundations**
- **Galena** PbS · m-3m centric · point-contact rectifier · transduce/sense · [I] ·
  interface (Schottky), NOT symmetry · historical · Eg ≈ 0.41 eV.
- **Germanium** · m-3m (Fd-3m) · first transistor gain · compute · [I] · band structure ·
  historical · first gain 16 Dec 1947, Eg 0.67 eV.
- **Ruby** Cr:Al₂O₃ · host −3m centric · first laser · light source · [I] · dopant/defect ·
  historical · 694.3 nm.

**Clocks & RF (Nye-exact transducer territory)**
- **α-Quartz XO** SiO₂ · 32 (D₃), acentric, non-polar (⊳ NOT pyroelectric) · piezo
  resonance · CC clock · [G] · Nye (necessary-condition form) · deployed · Q ~10⁴–10⁶;
  watch fork 32768 Hz = 2^15, ±20 ppm.
- **SAW/BAW filters** LiTaO₃/LiNbO₃ 3m, quartz 32, AlN 6mm (polar) · piezo IDT/FBAR ·
  I/O RF filtering · [G] · Nye · deployed · >50 acoustic filters per phone (>70 with 5G).
- **Optical-lattice clock** Sr-87 in a magic-wavelength standing wave · ⊳ tagged
  ANALOGY/engineered — "crystal of light" in the standard field sense, no space group ·
  Lamb-Dicke + AC-Stark cancellation (813.426 nm magic; 698 nm clock line) · CC · [G/eng]
  · engineering · lab · ⊳ systematic uncertainty 2.0×10⁻¹⁸ (Bothwell 2019) improved to
  **8.1×10⁻¹⁹** (Aeppli et al., PRL 133, 023401, 2024); "among the lowest" — single-ion
  Al⁺ reached 9.4×10⁻¹⁹ (Brewer, PRL 123, 033201, 2019); no superlative claimed.
- **CSAC contrast row** — ⊳ Cs-133 vapor (SA.45s; 4.596 GHz modulation bridging the
  9.192 GHz hyperfine), NOT a crystal: the deliberate non-crystal clock, ~10⁻¹¹ @1000 s,
  ~120 mW.

**Transport & photonics**
- **Silica fiber** a-SiO₂ · amorphous · ultralow-loss reciprocal transport · MOVE · [G] ·
  engineering + Rayleigh floor · deployed · record 0.1419 dB/km @1560 nm (Sumitomo, OFC
  2017; 0.1397 in 2024); deployed 0.16–0.20.
- **Faraday isolator** YIG/TGG garnets · Ia-3d, m-3m — CENTROSYMMETRIC · nonreciprocal
  rotation → optical diode · MOVE (directional) · [I] · **broken TIME-REVERSAL symmetry
  (magnetization), NOT broken inversion** — the exemplary licensing row · deployed ·
  TGG Verdet ≈ −38 rad·T⁻¹·m⁻¹ @1064 nm.
- **III-V laser** GaAs/InP · zincblende 4̄3m (T_d), acentric · direct-gap emission → the
  transmitter · I/O source · [I] · band structure (the acentricity separately licenses
  χ⁽²⁾ but does NOT cause emission — model row for licensing discipline) · deployed ·
  GaAs Eg 1.42 eV; telecom 1.31/1.55 μm.
- **χ⁽²⁾ SPDC crystal** β-BBO/PPLN · 3m (R3c), acentric · entangled-photon pairs ·
  quantum I/O · ⊳ [G] (acentricity is a symmetry FACT of the class, not a broken-symmetry
  order parameter; LiNbO₃'s ferroelectric poling for PPLN is a fabrication-time broken
  symmetry, noted separately) · Nye (χ⁽²⁾ odd-rank) · lab/deployed · PPLN d₃₃ ≈ 27 pm/V.
- **Photonic crystal** Si inverse opal etc. · ENGINEERED lattice · designed band gap ·
  MOVE/route · [G] · photonic band structure by design · lab · 3D gap ~1.46 μm (Blanco
  2000).

**The compute core**
- **Silicon** · m-3m (Fd-3m), centric · band gap; the transistor · CA+M+CC, the whole
  vN core · [both] · band structure · deployed · the substrate of ~everything.
- **NTT butterfly on FPGA/ASIC** · μ_n realized · F_p arithmetic as dataflow · **CA —
  ours** · [G] · algebraic (cyclic 2^k) · deployed · BabyBear/Goldilocks.
- **Photonic mesh** Si-photonics MZI · analog matmul in one pass · analog COMPUTE ·
  [G/analog] · EO + interference (Shen et al., Nat. Photonics 11, 441 (2017)) ·
  deployed/lab · one crystal of the two-crystal hybrid (§6).
- **RSFQ** Nb loops · broken U(1), π₁ = ℤ · bit = one Φ₀ = h/2e; Josephson switching ·
  reversible logic + flux M · [both] · topology (π₁ integer) · deployed niche ·
  Likharev–Semenov 1991.

**Memory — the broken-symmetry/defect/metastable zoo**
⊳ THE STORAGE THESIS, in its honest three-disjunct form (the judge-forced refinement):
**every nonvolatile bit is a broken symmetry, a lattice defect, or a barrier-held
metastable state.** Flash is the stress case that forces the third clause.
- **DRAM** · leaky charge on a capacitor lattice · M (volatile — no broken symmetry, no
  barrier that holds: hence the 64 ms JEDEC refresh; the exception that PROVES the
  thesis) · [I] · engineering (the permittivity it uses is the rank-2 tensor allowed in
  ALL 32 classes — the one Nye-universal property) · deployed.
- **Flash/floating gate** · trapped charge behind a ~3.1 eV SiO₂ barrier · M · [I] ·
  ⊳ metastable-state clause ONLY — neither broken symmetry nor lattice defect · deployed
  · ~10-year retention (JESD47).
- **FeRAM/FeFET** PZT; Si:HfO₂ · polar orthorhombic Pca2₁ (metastable) in HfO₂ ·
  switchable polarization domain · M · [I] · ⊳ broken inversion symmetry provides the
  bit; Nye supplies only the necessary condition (10 polar classes CAN host) · deployed
  · Pr > 10 μC/cm² (Böscke, APL 99, 102903, 2011).
- **STT-MRAM / racetrack** CoFeB/MgO · broken time-reversal (magnetization) · domain /
  domain-wall bit · M (+MOVE for racetrack) · [I] · broken symmetry + band structure
  (TMR read: record 604%, Ikeda 2008; production ~150–200%) · deployed (Everspin 64 Mb
  earlier; 1 Gb 28 nm ~2019) / racetrack lab (Parkin, Science 320, 190 (2008)).
- **RRAM/memristor** HfO₂/TaOx · bit = an OXYGEN-VACANCY CONDUCTIVE FILAMENT — literally
  a defect line · M (+analog compute-in-memory) · [I] · defect · deployed embedded ·
  >10¹² cycles, ~10 ns (Lee, Nat. Mater. 10, 625 (2011)); HP memristor Strukov, Nature
  453, 80 (2008).
- **Skyrmion** B20 MnSi/FeGe (P2₁3, class 23, chiral) + DMI multilayers · ⊳ topological
  charge protected against CONTINUOUS unwinding (finite-barrier metastability in a real
  lattice — not absolute) · M/MOVE · [I] · topology (a real integer invariant — the tag
  "topology" is RESERVED for rows like this, ⊳ not for NV/donors) · lab · ~1 nm
  (Fe/Ir(111), Heinze 2011); sub-100 nm at room T.

**Phase-change — the crown specimens (the corpus's own vocabulary, shipping)**
- **GST-225 PCM** Ge₂Sb₂Te₅ · bit = WHICH SIDE OF THE MELTING CURVE THE MATERIAL FROZE
  ON: crystalline (rocksalt-LIKE metastable Fm-3m with heavy vacancy disorder; stable
  P-3m1) vs melt-quenched amorphous glass · M; the write is executed by the QUENCH
  ORGAN (melt >616 °C + ~2 ns quench = RESET; anneal ~23 ns = SET; "melt-quenched
  amorphous phase" is the literature's literal term) · ⊳ [I] — judge-corrected from
  v1-style "both": REWRITABLE ≠ REVERSIBLE; both writes are irreversible entropy-paying
  commits · band structure/bonding (resistivity + reflectivity contrast) · deployed:
  CD-RW/DVD-RAM/BD-RE (AIST/GST layers); 3D XPoint/Optane (Mar–Apr 2017–2022;
  teardown-confirmed PCM+OTS while Intel "categorically denied" PCM — cite the teardown,
  hedge the vendor); ST automotive ePCM (Ge-rich GST, 28 nm FD-SOI, sampling 2018) ·
  founding: Ovshinsky, PRL 21, 1450 (1968).
- **5D silica storage** fs-written nanogratings in fused silica · a-SiO₂ + engineered
  birefringent voxels · WORM archival — the vitreous organ's literal medium · [I] ·
  engineering/defect · lab · ⊳ decay time 3×10^(20±1) yr at 303 K (error bar restored);
  13.8 Gyr at 462 K; ~360 TB/disc claimed; ⊳ "5D" is the field's branded count (3
  spatial + 2 genuinely novel optical: retardance + slow-axis orientation); organ named
  "archival permanence," not "protect."

**Quantum crystal platforms**
- **Ion Coulomb crystal** trapped ions · ⊳ crystallization spontaneous in the OCP
  thermodynamic limit (Γ ≳ 170–178 → bcc), explicitly templated by the trap in finite
  chains · THE literal crystal computer: the processor IS a crystal of its qubits ·
  CA quantum · [both] · engineering + Coulomb order · **deployed commercially** ·
  Quantinuum H1-1: 99.914(3)% two-qubit fidelity across all pairs (2024); ~10 μm
  spacing, ~1 mK.
- **Eu:YSO quantum memory** ¹⁵¹Eu³⁺:Y₂SiO₅ (host C2/c) · nuclear-spin coherence ·
  quantum M · [G] · defect (dopant) + ZEFOZ/DD engineering · lab · ⊳ SPIN coherence
  370±60 min ≈ six hours at 2 K (Zhong, Nature 517, 177 (2015) — the paper's own title
  says six hours; the load-bearing caveat is spin-vs-optical: optical STORAGE is ~1 h).
- **NV diamond** · point defect (O_h host → C₃v site) · room-T spin qubit ·
  sense + quantum M · [both] · ⊳ defect (NOT "topology" — no invariant) · deployed
  sensing/lab · electron T₂ = 1.8 ms room-T (0.3% ¹³C, Balasubramanian 2009); nuclear
  memory >1 s room-T (Maurer 2012), ⊳ 63(2) s ≈ one minute at 3.7 K (Bradley 2019 —
  v1-round's ">75 s" corrected).
- **²⁸Si:P donor** · substitutional dopant in isotopically purified Si · spin qubit ·
  quantum M/CA · [both] · ⊳ defect + isotopic engineering · lab · ⊳ single-donor
  ionized-nuclear DD T₂ = 35.6 s; electron DD 0.56 s (Muhonen 2014 — the 39-min figure
  belongs to the Saeedi 2013 ENSEMBLE experiment; conflation fixed).

## 3. The licensing split (v1 §3, with the judge's precision)

- TRANSDUCER organs: Nye-EXACT in the necessary-condition form (⊳ never "iff"; 432
  forever the counterexample). Quartz, SAW/BAW, LiNbO₃, SPDC.
- COMPUTE/STORE/CERTIFY: empirically licensed — band structure, defect, topology,
  barrier, engineering. Stated as engineering facts, never symmetry theorems.
- ⊳ NEW third column value, forced by YIG: **broken time-reversal** licenses
  magneto-optic nonreciprocity in a centrosymmetric crystal — symmetry-licensing is
  richer than inversion alone, and the catalog now says which symmetry.

## 4. The dichotomy spine (v1 §4 + the three-disjunct thesis)

Group organs (reversible, symmetry-provided): quartz oscillation, fiber transport,
photonic routing, the NTT butterfly, SPDC. Idempotent organs (irreversible): every
nonvolatile bit — by broken symmetry (ferroic domains, magnetization, trapped flux), by
lattice defect (RRAM's vacancy filament — the bit that is literally a defect line), or
by barrier-held metastable state (Flash; the melt-quenched glass of PCM). ⊳ GST sits
wholly on the idempotent side: rewritability does not make a write reversible. DRAM is
the exception that proves the thesis: no broken symmetry, no adequate barrier — so it
must refresh every 64 ms. A perfect crystal still cannot store; and now the catalog
shows what breaks, in every deployed memory, so that something can.

## 5. Prior-art fence (verified at source, scope-disclosed)

- NEAREST COUSIN: **IRDS Beyond CMOS chapter (2021), §1.3 "Nano-Information Processing
  Taxonomy"** — organizes emerging computing bottom-up by COMPUTATIONAL STATE VARIABLE
  (verbatim list includes spin, phase, multipole orientation, mechanical position,
  polarity, orbital symmetry, magnetic flux quanta, molecular configuration) —
  state-variable-indexed, NOT organ-indexed, no reversible/irreversible axis, no
  licensing column. Our "what holds the bit" column ≈ their state variable: cite, don't
  claim.
- Nikonov & Young: uniform beyond-CMOS device benchmarking grouped by state variable —
  device level, single figure-of-merit, no organ index.
- Nye (1957) and Newnham (*Properties of Materials*): symmetry → tensor → transducer
  function — the EXACT half of our licensing column, prior art in full, credited.
- Zhirnov–Cavin: physics-of-information energy limits — the per-row energetics lens.
- IYCr2014 outreach: crystals-in-technology communication, not a classification.
- ⊳ VERDICT, softened per judge: **no antecedent found in our search** for the compound
  organization (organ index × group/idempotent axis × licensing column); web + journal
  literature searched; patents and non-English literature NOT searched. The axes'
  ingredients are individually known; the ORGANIZATION is the claim, and only ever at
  catalog/framing grade.

## 6. The two-crystal machine (unchanged capstone)

The compute–certify hybrid is the catalog's worked instance: a photonic crystal-mesh
computes the analog matmul (compute organ, group side); Crystalline — the DEEP-ALI
direct matmul certifier built this session — certifies the quantized claim in F_p
(certify organ, idempotent side: the fold). One crystal at each pole of the dichotomy.
The hard organ is running code (rust/crystalline/src/air.rs, 27 tests green).

## 7. Outcome

The section now has: a century-long empirical arc (1901→2024, every date sourced); ~25
specimens with one verified number each; two organizing spines with judge-audited
precision (necessary-condition Nye; three-disjunct storage thesis; time-reversal
licensing); a scope-disclosed prior-art fence naming its nearest cousin (IRDS state
variables); and a built two-crystal machine as the payoff. Rendered artifact:
tex/crystalware_catalog.html (updated alongside this note).

## Provenance

9-agent workflow (7 research + 2 judges), ~550k tokens, 170 tool calls; full structured
output in the session task record; all judge corrections applied above (marked ⊳).
Key refs: Ovshinsky PRL 21, 1450 (1968) · Böscke APL 99, 102903 (2011) · Strukov Nature
453, 80 (2008) · Lee Nat. Mater. 10, 625 (2011) · Parkin Science 320, 190 (2008) ·
Zhong Nature 517, 177 (2015) · Balasubramanian Nat. Mater. 8, 383 (2009) / Maurer
Science 336, 1283 (2012) / Bradley PRX 9, 031045 (2019) · Muhonen Nat. Nanotech. 9,
986 (2014); Saeedi Science 342, 830 (2013) · Bothwell Metrologia 56, 065004 (2019);
Aeppli PRL 133, 023401 (2024); Brewer PRL 123, 033201 (2019) · Sumitomo OFC 2017
Th5D.1 · Shen Nat. Photonics 11, 441 (2017) · Ikeda APL 93, 082508 (2008) · Heinze
Nat. Phys. 7, 713 (2011) · Yablonovitch PRL 58, 2059 (1987); John PRL 58, 2486 (1987)
· IRDS 2021, Beyond CMOS chapter, §1.3 · Nikonov & Young (Proc. IEEE / JXCDC) · Nye
(1957); Newnham (2005) · Marrison/Cady/Bose/Dunwoody/Pickard per Computer History
Museum Silicon Engine records.
