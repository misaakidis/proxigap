# The symmetry-class computer — the Neumann table and the whole-computer architecture

## A periodic table of computing functions by crystal symmetry class, the complete block computer it assembles into, and the one block we implement informationally (a tagged analogy, not an impossibility)

*2026-07-22 · orchestrator workflow (writer stage). Naming: Schoenflies · Hermann–Mauguin throughout (physics wins). Grounding: `notes/point_group_placement.md`, `notes/machine_design.md`. Canon vocabulary: `notes/CANON.md`. This note has been through a physics judge; every raised issue is annotated or downgraded in §7 (none dropped).*

---

> **[CORRECTED per CORRECTION_only_math_certifies.md]** — read this before the Neumann table
> below. This note's organizing thesis, "certification is the one block matter cannot supply /
> only mathematics certifies / the certifier must be the forbidden class C_{2^k}," is a
> **tagged ANALOGY, not an impossibility theorem.** Two things are true and replace the
> overclaim wherever it appears in §§1–5:
> 1. **Certification is a mathematical operation** — arithmetization + IOP (+ Schwartz–Zippel /
>    Fiat–Shamir / Merkle) — that runs on ordinary matter exactly like any other computation.
>    TLS, secure boot, code signing, and STARKs themselves all certify on commodity silicon.
>    The Block-II / §5 line is a dictionary entry, not a physical constraint: certification is
>    the one function we choose to implement **informationally** (an IOP over F_p) rather than
>    with a material response tensor — an analogy, not a "matter cannot" theorem. (See the
>    "Secure boot / TLS / signature check → software on the silicon" row in §6: matter already
>    certifies, every day.)
> 2. **The "forbidden 2^k-fold symmetry" step is a pun.** The crystallographic restriction
>    theorem forbids >6-fold ROTATIONAL symmetry of a physical SPATIAL lattice. The 2^k the
>    NTT needs is the ALGEBRAIC order of a root of unity in F_p — it exists iff 2^k | p−1, i.e.
>    **v₂(p−1) ≥ k** (a 2-power-smooth / FFT-friendly prime). Spatial rotational symmetry and
>    the multiplicative order of a field element are unrelated objects; the honest fact is
>    v₂(p−1) ≥ k, never the spatial-restriction pun.
>
> The table and its architecture keep their pedagogical value as a dictionary; only the
> theorem-shaped overclaim is retracted. The "certify" cells below should be read with this
> banner in force.

---

## 1. The thesis: Neumann's principle is an instruction set

Neumann's principle is read here as an **instruction-selection rule for computer architecture**: a physical property is a tensor, that tensor must be invariant under every operation of the material's point group, and therefore *which computing function a material can perform is fixed by its symmetry class alone.* The class is the opcode; the surviving tensors are the microarchitecture.

Under the inversion center **i**, a rank-*r* **polar** tensor maps to (−1)^r times itself, so:

- **odd-rank polar properties (rank 1 = polarization / pyroelectricity, rank 3 = piezo / Pockels / χ⁽²⁾) vanish in all 11 centrosymmetric (Laue) classes** — these are the *odd-dead* / *protecting* / *store-and-host* classes;
- **even-rank _polar_ properties (rank 2 polar = conductivity / permittivity, rank 4 = elastic / photoelastic / χ⁽³⁾) survive everywhere** — they carry transport, timing, and interaction;
- **even-rank _axial_ (pseudo)tensors are the exception to "survive everywhere":** the gyration tensor g_ij (optical activity) and the linear magnetoelectric tensor α_ij pick up an extra det(R) factor, so under **i** they map to *minus* themselves and **vanish in all 11 Laue classes**, reviving only where the center is absent (α additionally requires the full magnetic group — see §7). Gyration therefore lives with the acentric routing classes, not with σ and ε;
- the **odd-rank polar channels revive only when the center is removed** (20 of the 21 acentric classes) — these are the *transduce / sense / switch / clock* classes;
- **432 is the standing exception** (acentric yet non-piezoelectric by representation mismatch) — the audit checkpoint proving "no center ⇒ odd response" is *necessary, not sufficient.*

Layered on top of the 32 crystallographic classes are three non-point-group symmetry axes that license the remaining blocks: **broken U(1) gauge** (superconducting gap → lossless bus / switch / readout / reference), **broken time-reversal** (magneto-optic → the one-way diode), and **broken / absent order** (glasses and equilibrium fluctuation → archival store, approximate recall, entropy). And one axis is invoked *above the whole table* **as an analogy**: the **crystallographic restriction theorem** caps a physical lattice at 6-fold rotation, and the note draws a parallel to the FFT/NTT domain **C_{2^k}**. **[CORRECTED per CORRECTION_only_math_certifies.md]** This is a pun and not a constraint: the 2^k the NTT needs is the *algebraic* order of a root of unity in F_p (exists iff 2^k | p−1, i.e. v₂(p−1) ≥ k — FFT-friendliness), unrelated to the *spatial* rotational symmetry the restriction theorem governs. The NTT has a perfectly good "material home": it is computed mod p on ordinary silicon.

The claim of this document, **read as a dictionary and not a theorem**: every block of a computer occupies a symmetry class whose surviving-or-vanishing tensors *analogize* its job, and the assembly is functionally complete once we add one block — certification — that we implement informationally (an IOP over F_p) rather than with a material response tensor. **[CORRECTED]** This is a design choice and an analogy, not a "no crystal class can supply it" impossibility: certification is software and runs on the same matter as the compute.

---

## 2. The Neumann table

Rows are symmetry classes / phases, descending from maximal symmetry through the Laue spine, then across the acentric branch, then the non-point-group families. Each cell carries its tensor argument in one clause. This is the periodic table: position (odd-dead vs odd-alive vs gapped vs disordered) predicts function.

### Block I — the centrosymmetric spine (11 Laue classes): odd-dead ⇒ PROTECT / STORE / HOST / CERTIFY-SUBSTRATE

| Class (Schoenflies · H–M) | Phase · material → device | Block / licensed function | One-clause tensor law |
|---|---|---|---|
| **O_h · m-3m**, Fd-3m | single-crystal Si (100) → every CPU/GPU/SoC | **COMPUTE** (gate fabric) | i kills rank-1/rank-3 (no P, no piezo, χ⁽²⁾=0) so no stray field becomes a logic error, and cubic O_h forces σ_ij, ε_ij isotropic ⇒ orientation-independent switching. |
| **O_h · m-3m**, Fd-3m | diamond → GaN-on-diamond heat spreader; optical certifier | **MOVE-heat** (thermal bus) + **certify-substrate** | χ⁽²⁾=0 makes centrosymmetry *measurable* (SHG-dark = go/no-go inertness), while rank-2 κ_ij is scalar and maximal (~2000 W/m·K). |
| host **O_h** / defect **C_3v · 3m** ⟨111⟩ | NV⁻ center in diamond → room-T spin qubit/memory | **STORE-NV** (qubit register) | the defect locally breaks i, reviving the rank-1 dipole + Stark coupling ⇒ addressable, while the O_h host stays odd-dead ⇒ long coherence. |
| **O_h · m-3m**, Fm-3m rocksalt | MgO(001) in CoFeB MTJ → HDD read head, STT-MRAM | **STORE-NV / read** (tunnel barrier) | odd-dead barrier whose work is band-symmetry, not a response tensor: only the slow-decaying Δ₁ Bloch channel tunnels ⇒ symmetry-selected spin filter (giant TMR). |
| **O_h · m-3m**, Pm-3m paraelectric | BaTiO₃ above T_c → FeRAM/DRAM-cap erase state | **STORE-reset** (erased "0") | in the centrosymmetric phase rank-1 P_i is *forbidden* — the memory DOF cannot exist; cooling to C_4v revives P and writes the bit. |
| **T_h · m-3**, Im-3 skutterudite | filled CoSb₃ → thermoelectric generator | **MOVE-heat** (Peltier/Seebeck) | i kills odd tensors; m-3 still forces σ_ij, S_ij, κ_ij isotropic ⇒ a polycrystalline leg performs identically at any grain angle. |
| **D_4h · 4/mmm**, P4₂/mnm rutile | TiO₂₋ₓ → memristor/RRAM synapse | **STORE-NV** (analog weight) | odd-dead ⇒ the state *cannot* be ferroelectric; it is uniaxial rank-2 σ along [001] set by O-vacancy filament drift on an inert lattice. |
| **C_4h · 4/m**, I4₁/a scheelite | PbMoO₄ → acousto-optic modulator/Q-switch | **MOVE** (optical bus switch) | rank-4 photoelastic p_ijkl (even) survives ⇒ sound modulates index, while rank-3 Pockels r_ijk (odd) is annihilated ⇒ AOM licensed, EO forbidden. |
| **D_3d · -3m**, R-3c corundum | sapphire Al₂O₃ → SOS RF, GaN/LED epi wafer | **HOST** (inert substrate) | i kills odd tensors ⇒ no parasitic coupling into the epilayer; survivor is a uniaxial rank-2 (one optic axis), wide-gap insulator. |
| **D_3d · -3m**, R-3m tetradymite | Bi₂Se₃/Bi₂Te₃ → topological-insulator interconnect | **MOVE** (protected surface bus) | i kills bulk odd tensors *and* makes parity eigenvalues definite, so the Z₂ invariant is the Fu–Kane parity product ⇒ a protected conducting boundary on an odd-dead bulk. |
| **S_6/C_3i · -3**, R-3 ilmenite | FeTiO₃ → centrosymmetric-lattice AFM host | **HOST** (polar-odd-dead floor) | the 3-fold + i annihilates every *polar* odd tensor (rank-1 P, rank-3 d), so the bare inversion center is the minimal polar-odd-dead certificate — **but** the magnetoelectric α_ij is time-*and*-parity-odd and is **not** killed by the crystallographic center alone (FeTiO₃'s AFM order can revive it; the corundum sibling Cr₂O₃ is the archetypal ME despite -3m). ME-deadness is certified from the Shubnikov magnetic group, not from -3 (§7). |
| **D_6h · 6/mmm** monolayer | graphene → THz plasmonic gate; saturable absorber | **INTERACT** (nonlinear gate) | i kills sheet χ⁽²⁾ (no SHG) but leaves giant rank-4 χ⁽³⁾ ⇒ the ingredient linear optics lacks — *odd-dead yet gapless, so it interacts but cannot certify.* |
| **C_6h · 6/m**, P6₃/m apatite | Ca₅(PO₄)₃(F,OH) → ionic host / lamp-phosphor | **HOST** (restriction ceiling) | 6-fold-with-inversion is the *highest* rotation any Euclidean lattice permits (n ∈ {1,2,3,4,6}); odd-dead uniaxial ionic host sitting at the wall, the classic luminescent (Sb³⁺,Mn²⁺) phosphor lattice — a *phosphor*, not a scintillator (§7). |
| **C_2h · 2/m**, P2₁/c baddeleyite | monoclinic HfO₂ → high-k gate/DRAM-cap dielectric | **STORE-volatile** (capacitor) + gate | i forbids strain/thermal leakage paths ⇒ purely capacitive; survivor is rank-2 high-k ε_ij. (Polar Pca2₁ phase leaves the center to *become* NV memory — see Block III.) |
| **C_2h · 2/m**, C2/m β-gallia | β-Ga₂O₃ → high-voltage Schottky/MOSFET | **MOVE-power** (rectifier/switch) | i forbids piezo ringing/pyro offset ⇒ a clean rank-2 transport element in a ~4.8 eV gap. |
| **D_2h · mmm**, Pmmm | YBa₂Cu₃O₇ → HTS SQUID, HTS interconnect, microwave film | **MOVE-lossless** (DC) + **CLOCK** (HTS Josephson) | i gives the Cooper pair definite (even, d_{x²−y²}) parity and DC supercurrent is lossless — **but** the d-wave gap has *line nodes*, so gapless nodal quasiparticles persist (T-linear specific heat, power-law penetration depth). The fully-gapped "no sub-2Δ excitation" protection is **s-wave** (Nb, Al; Block V), *not* the cuprate (§7). |
| **C_i · -1**, P-1 triclinic | pentacene → flexible-display OTFT backplane | **COMPUTE** (organic logic) | the *sole* symmetry element, i, already forces every odd tensor to zero (SHG-silent) ⇒ odd-deadness costs nothing but the center — **the direct physical foreshadow of C_{2^k}.** |

### Block II — the arithmetic crystal (the FFT-friendly domain; an analogy, not a forbidden material)

**[CORRECTED per CORRECTION_only_math_certifies.md]** The header's old "forbidden ... above the restriction ceiling" reading is a pun (see the banner): the domain is not a material forbidden by the crystallographic restriction; it is the algebraic object F_p equipped with a 2^k-th root of unity, which exists iff 2^k | p−1 (v₂(p−1) ≥ k). Read the "no material possible" cell below as "we compute this informationally, on ordinary silicon," not as an impossibility.

| Class | Realization | Block / licensed function | One-clause tensor law |
|---|---|---|---|
| **C_{2^k}** (cyclic Schoenflies; **no H–M symbol** for a *spatial lattice* — but the algebra is unrestricted over F_p) | the NTT datapath in Si/FPGA over BabyBear p = 2³¹−2²⁷+1 (note v₂(p−1) = 27, the FFT-friendliness that matters), extension x⁵−2 | **COMPUTE-exact** + **CERTIFY** (implemented informationally on ordinary matter — an analogy, not "the block matter cannot supply") | in 2D the half-turn *is* the inversion, **−1 = C_2 = C_n^{n/2}** — the order-2 element, i.e. the (n/2)-th power of the C_n generator (**not** an (n/2)-fold rotation; §7). This is 2D *proper-rotation* centrosymmetry (the half-turn has det = +1), reproducing odd-deadness for in-plane odd-rank tensors — like pentacene's -1 pushed toward infinite order, though not literally the improper 3D inversion. It is *also* gapped (norm rigidity: each decimation costs a full log p) ⇒ **both protecting and interacting** — the C_{2^k} representation *is* the discrete Fourier / number-theoretic transform. **[CORRECTED]** The old "forbidden symmetry order literally is the computational power" is an analogy: the computational content is that F_p carries a 2^k-th root of unity (v₂(p−1) ≥ k), the *algebraic* order of a field element — not a *spatial* rotational symmetry any restriction theorem forbids. |

### Block III — the acentric transduction branch (20 piezoelectric classes): odd revives ⇒ TRANSDUCE / CLOCK / STORE-NV / SENSE / MODULATE

*Master rank-3 instruction (all 20): d_ijk polar rank-3 survives iff the center is absent — except 432. Master rank-1 instruction (the 10 polar subset): P_s needs a symmetry-invariant polar axis; ferroelectric ⊂ pyroelectric ⊂ piezoelectric.*

| Class (Schoenflies · H–M) | Phase · material → device | Block / licensed function | One-clause tensor law |
|---|---|---|---|
| **D3 · 32** (chiral, non-polar) | α-quartz (AT-cut) → every RTC/MHz reference | **CLOCK** | rank-3 d (d11, d14) survives to drive/sense resonance, but the three ⊥ C₂ axes annihilate the polar vector ⇒ *piezoelectric but non-pyroelectric* ⇒ no built-in field to drift: an even-rank elastic timebase read through an odd-rank port. |
| **C3v · 3m** (polar) | LiNbO₃/LiTaO₃ (128°Y-X) → RF SAW filter, delay line | **MOVE** (RF bus/filter) | rank-3 d (4 constants) gives large k² for surface-wave launch; polar axis ⇒ pyro charge is a genuine DC side-channel. |
| **C6v · 6mm** (polar) | AlN/ScAlN → 4G/5G BAW filter; ScAlN NVM | **MOVE** (RF filter/BAW clock) + **STORE-NV** | axial d33 drives thickness resonance; Sc-alloying lowers the barrier until the polar vector *switches* ⇒ one class, two ISA instructions. |
| **C4v · 4mm** / **C3v · 3m** (both polar) | Pb(Zr,Ti)O₃ → FeRAM (1T-1C), MEMS/ultrasound | **STORE-NV** (ferroelectric memory) | switchable rank-1 P_s between symmetry-equivalent variants = 2 wells = 1 nonvolatile bit; the coercive double-well *is* the gap (protection by nonexistence of sub-barrier states). |
| **C2v · mm2**, Pca2₁ (polar, metastable) | doped HfO₂/HZO, SBT → CMOS-embedded FeFET/FRAM | **STORE-NV** (embedded) | two mirrors forbid in-plane P but leave one axial P_s along [001] = one bit; licensed only in the kinetically-stabilized non-ground-state polar phase. |
| **C3v · 3m** (polar) | LiTaO₃ → PIR motion, NDIR gas, flame sensors | **TRANSDUCE-in** (pyro IR sensing) | p_i = dP_s/dT rank-1 responds to *changing* T only ⇒ a change-detector by construction (cannot report a static level). |
| **C2 · 2**, P2₁ (polar) | (D)TGS → benchtop FTIR detector | **TRANSDUCE-in** (broadband IR) | the single 2-fold b-axis carries P_s; proximity to T_c makes dP_s/dT diverge ⇒ highest room-T pyro response, *bounded above by the ferroelectric transition.* |
| **C2v · mm2** (polar polymer) | poled β-PVDF/P(VDF-TrFE) → hydrophone, wearable haptics | **TRANSDUCE** (conformal skin) | same rank-3 + rank-1 survival, but low modulus ⇒ huge voltage coefficient g on soft curved surfaces. |
| **D2d · -42m** (acentric, non-polar) | KH₂PO₄ (KDP/ADP) → Pockels cell, laser Q-switch | **MODULATE / gate** (EO modulator) | the linear EO r_ijk has the *same* rank-3 odd symmetry as piezo d_ijk (survives with r41, r63), and D2d being non-polar ⇒ no bias to drift: the optical twin of the quartz clock. |
| **T · 23** / **Td · -43m** (acentric, non-polar, d14) | GaAs, ZnS (Td); Bi₁₂GeO₂₀ (T) → III-V/II-VI acoustoelectric | **TRANSDUCE** (cubic substrate) + **audit checkpoint** | one invariant d14 survives; **contrast O·432 where T1⊗(A1+E+T2) contains no A1 ⇒ zero piezo despite no center** — the mandatory full-decomposition audit rule. |
| **D4 · 422** (chiral, piezoelectric) | α-TeO₂ paratellurite → AO Bragg cell/deflector/AOTF | **MOVE** (AO bus switch) | inversionless *and* optically active, yet rep structure leaves d14 ⇒ piezoelectric (unlike 432) — the workhorse acousto-optic deflector. |

### Block IV — the gyrotropic / optical-routing classes: even-rank axial ⇒ MOVE (polarization bus / router / switch / diode)

*Master rank-2 axial instruction (15 gyrotropic classes): the gyration tensor g_ij picks up det(R)=−1 under i, so it vanishes in all 11 Laue classes and survives only where the center is absent — exactly the exception §1 flags to the "even survives everywhere" rule.*

| Class | Material → device | Block / function | One-clause tensor law |
|---|---|---|---|
| **D3 · 32** | α-quartz rotary plate (~21.7°/mm) | **MOVE** (passive rotator bus) | nonzero g_ij (g11, g33) fixes a rotation of the Jones vector = polarization routing; k-odd ⇒ *reciprocal* (a round trip cancels — cannot isolate). |
| **O · 432** (pure rotations, no improper op) | β-Mn → audit exemplar | **audit / security reading** | pseudoscalar gyration survives (optically active) while rank-3 piezo dies by rep mismatch ⇒ *handedness yes, squeeze no*: a channel closed by pure rotations alone, invisible to an inversion-only auditor. |
| **T · 23** | Bi₁₂SiO₂₀/BTO sillenite → photorefractive SLM | **MOVE** (reconfigurable router/switch) | both the gyration pseudoscalar *and* the rank-3 electro-optic r41 survive ⇒ a fixed rotator that is *also* voltage/light-addressable per pixel; still reciprocal. |
| **Magnetic, T-broken** (host m-3m, ferrimagnet) | Ce:Bi:YIG on-chip; TGG free-space → optical isolator | **MOVE** (nonreciprocal diode) | the antisymmetric ε_ij^A = i·e_ijk·g_k with g_k ∝ M is T-odd and k-*even*, so forward and return rotations *add* ⇒ one-way valve; **licensed by broken time-reversal, not chirality.** |

### Block V — the broken-U(1) (superconducting) family: gap-protection ⇒ MOVE-lossless / SWITCH / READOUT / REFERENCE

| Class | Material → device | Block / function | One-clause tensor law |
|---|---|---|---|
| **broken U(1), A1g s-wave**, Im-3m | Nb / NbTiN CPW → qubit wiring, RSFQ interconnect | **MOVE-lossless** (bus) | isotropic superfluid stiffness ρ_s·I + a *full* gap Δ empty the dissipative Re[σ₁] channel below 2Δ ⇒ zero-DC-resistance protection-by-nonexistence (the genuinely fully-gapped case, unlike nodal YBCO). |
| **broken U(1) at a weak link**, Fm-3m | Al/AlOx/Al junction → transmon inductor, RSFQ switch | **SWITCH** + **COMPUTE-quantum** | I = I_c sin φ and −E_J cos φ are non-analytic in field variables ⇒ the phase rigidity *is* the nonlinearity, its cosine curvature the qubit anharmonicity. |
| **broken U(1), flux quantization** (topological) | Nb-AlOx-Nb dc-SQUID → magnetometer, dispersive readout | **TRANSDUCE-out** (sense amp) | single-valuedness of e^{iφ} quantizes fluxoid in Φ₀=h/2e ⇒ a tiny signal is read as an interference fringe — resolution from a winding number, not a tensor. |
| **broken U(1), AC Josephson** (h/2e, driven) | Nb junction arrays → SI Josephson Voltage Standard | **REFERENCE** (frequency→voltage clock) | Shapiro steps V_n = n·(h/2e)·f fix the output by a frequency + two constants ⇒ exact to parts in 10¹⁰, no material tensor entering. |

### Block VI — the disordered / soft-matter families: absence-or-lowering of order ⇒ STORE / DISPLAY / REMEMBER-approx

| Class | Material → device | Block / function | One-clause tensor law |
|---|---|---|---|
| **amorphous ∞∞m ⇄ crystalline m-3m** (Fm-3m) | Ge₂Sb₂Te₅ → rewritable optical disc, ePCM, 3D XPoint | **STORE-NV** (phase-change) | the bit is *presence vs absence of long-range order*; the isotropic (A1g) scalar σ toggles ×10³ across the glass↔crystal melt-quench, the literal thermodynamic quench. |
| **glass ∞∞m → written voxel ∞/mm** | fused silica → 5D archival ("Project Silica") | **STORE-archival** | blank ε=ε·I (no birefringence); fs-writing imprints uniaxial form-birefringence whose slow-axis azimuth + retardance are 2 extra dims ⇒ ~10⁹-yr non-ergodic store. |
| **spin glass** (q_EA>0, no long-range order) | CuMn / Hopfield nets / transformer LLMs | **REMEMBER-approx** (associative) | the frozen disordered J_ij is non-self-averaging ⇒ exponentially many metastable basins = many stored patterns; recall = descent to the nearest — *glasses remember approximately.* |
| **nematic D_∞h · ∞/mm** (centrosymmetric) | 5CB → every TN/IPS/VA TFT-LCD | **DISPLAY** (transmissive SLM) | orientational order without rigidity gives uniaxial Δn; the center forbids a polar vector ⇒ switching is necessarily *quadratic* in E (robust ~ms retardance). |
| **smectic C\* · C2** (polar) | FLC → FLCoS microdisplay | **DISPLAY** (fast bistable) | chirality+tilt lowers D_∞h→C2, reviving a rank-1 P_s that couples *linearly* to E ⇒ µs bistable switching. |
| **cholesteric D_∞ · ∞2** (chiral, no mirror) | ChLCD → e-paper, reflective signage | **DISPLAY** (reflective bistable) | chirality removes all improper ops, licensing a pseudoscalar selective Bragg reflection ⇒ zero-power bistable hold. |

### Block VII — the entropy sources: absence of order as a positive resource ⇒ RANDOMIZE

| Class | Material → device | Block / function | One-clause tensor law |
|---|---|---|---|
| **thermal equilibrium ∞∞m** (T-symmetric) | any resistor at T → thermal/avalanche TRNG | **RANDOMIZE** (classical) | fluctuation-dissipation: S_V=4k_BTR is the fluctuation *partner* of the dissipative response, and equilibrium isotropy guarantees zero bias — *conditionally* unpredictable. |
| **vacuum/measurement** (unbroken U(1); Z₂ beamsplitter) | balanced homodyne / 50-50 BS → QRNG | **RANDOMIZE** (fundamental) | Born-rule indeterminacy supplies the entropy; the beamsplitter's Z₂ and the vacuum's U(1) phase-isotropy supply the *unbiasedness* ⇒ device-independently certifiable. |

### Block VIII — the forbidden-order demonstrator (the bench's shadow)

| Class | Material → device | Block / function | One-clause tensor law |
|---|---|---|---|
| **icosahedral I_h · m-3̄-5̄** / dodecagonal 12/mmm (non-crystallographic, forbidden 5/8/10/12-fold) | Al-Pd-Mn quasicrystal; 12-fold photonic QC | **DEMONSTRATE** (Fourier/diffraction shadow) | an n-fold axis over-averages any rank-<n tensor to full in-plane isotropy = the DFT projection; matter hosts forbidden order only as a cut-and-project *shadow* ⇒ **the bench can display only projections of C_{2^k}, the quasicrystal's trick run in reverse.** |

### The periodic law, compressed

The table has one great vertical divide and one horizontal ceiling:

```
                         odd-dead (center present)        odd-alive (center absent)
  PROTECT / STORE  ┃  O_h ─ T_h ─ D_4h ─ C_4h ─ D_3d      ┃  TRANSDUCE / CLOCK
  HOST / CERTIFY-  ┃  ─ S_6 ─ D_6h ─ C_6h ─ C_2h ─ D_2h   ┃  SENSE / MODULATE
  SUBSTRATE        ┃  ─ C_i                                ┃  32 ─ 3m ─ 6mm ─ 4mm ─ mm2
                   ┃   (rank-1,3 polar = 0;               ┃   ─ 2 ─ -42m ─ 23 ─ -43m ─ 422
                   ┃    rank-2,4 polar survive;           ┃
                   ┃    rank-2 AXIAL g_ij, α_ij also = 0) ┃   gyrotropic (rank-2 axial): 32,432,23,422
 ══════════════════╋══════════════════════════════════════╋═══ 432 = the audit exception ═══
  RESTRICTION      ┃   6/m (apatite) = highest lattice     ┃  broken-T diode: YIG
  CEILING (n≤6) ───┃───────────── order ──────────────────┃  broken-U(1): Nb, Al, SQUID, Josephson
 ══════════════════┃══════════════════════════════════════┃  glasses: GST, silica, spin glass, LC
  ABOVE THE        ┃   C_{2^k}  (algebraic order, k≤27)    ┃  entropy: resistor, vacuum
  ANALOGY ─────────┃───  computed over F_p (informational) ┃
```

*(**[CORRECTED per CORRECTION_only_math_certifies.md]** the bottom row is an analogy: "C_{2^k} above the ceiling / no material" reads the FFT domain as a spatially-forbidden crystal. It is not — it is the algebraic object F_p with a 2^k-th root of unity (v₂(p−1) ≥ k), computed on ordinary silicon. The "2^k-fold" label is a multiplicative order, not a spatial rotation.)*

Legend of licensing ranks: **rank 1** (P_s/pyro) → nonvolatile store + change-sensing; **rank 2 polar** (σ, ε) → transport/dielectric everywhere; **rank 2 axial** (g_ij; and α_ij, magnetic-group-gated) → polarization routing / one-way diode, vanishing under i; **rank 3** (d, r) → transduction/clock/EO-gate; **rank 4** (c, p, χ⁽³⁾) → timebase, AO bus, nonlinear gate; **gap** (U(1)/Δ, coercive well, band gap) → lossless bus + protection; **winding** (Φ₀=h/2e) → readout/reference; **disorder** (J_ij, form-birefringence) → recall/archive; **fluctuation** (FDT/Born) → entropy.

---

## 3. The whole computer — a complete block architecture

Reading the table as a bill of materials, every architectural block maps to a class and a deployed material. The functional-completeness check follows in §4. The figure `tex/figures/fig_neumann_computer.mmd` renders this table as a flowchart grouped by symmetry family, with the certifier block visually distinct.

| Architectural block | Symmetry class · phase | Material (deployed) | Why the class licenses it |
|---|---|---|---|
| **COMPUTE** — datapath / gate fabric | O_h (m-3m); C_i (-1) flexible; broken-U(1) quantum | single-crystal Si; pentacene; Al transmon | odd-dead + isotropic ⇒ response-dead uniform switching (Si); inversion-alone deadness (pentacene); phase-rigidity anharmonicity (transmon). |
| **STORE — volatile** (SRAM / DRAM) | O_h latch; C_2h (2/m) / O_h (Pm-3m) dielectric | Si; HfO₂, BaTiO₃(>T_c) | SRAM = pure gate fabric; DRAM cell = odd-dead capacitor whose paraelectric phase is precisely the "no stored charge/P" state. |
| **STORE — nonvolatile** (FeRAM/FeFET/RRAM/PCM/MRAM/qubit) | C4v/C3v, C2v (6mm ScAlN); D_4h; amorphous⇄m-3m; O_h; O_h/C_3v | PZT, HZO, ScAlN, TiO₂₋ₓ, GST, MgO, NV⁻ | switchable rank-1 P_s (2 wells=1 bit) with the coercive barrier as the gap; or defect-config / order-presence on an odd-dead host. |
| **STORE — archival** | glass ∞∞m → voxel ∞/mm; spin glass | fused silica (5D); (LLM as spin glass) | frozen non-ergodic disorder holds written form-birefringence for ~10⁹ yr; rugged basin landscape holds approximate content. |
| **MOVE — buses** (data / RF / optical / power / lossless) | -3m; 4/mmm→3m→6mm→422; 4/m; C_2h(C2/m); broken-U(1); broken-T | Bi₂Se₃; LiNbO₃/AlN/TeO₂; PbMoO₄; β-Ga₂O₃; Nb; YIG | protected surface state; rank-3 acoustic transduction; rank-4 photoelastic switch; wide-gap rank-2 power transport; gapped lossless line; T-odd nonreciprocal diode. |
| **CLOCK** | D3 (32); broken-U(1) AC/DC Josephson | α-quartz; Nb junction arrays / YBCO | even-rank elastic timebase read through an odd rank-3 port with no polar vector to drift; or exact Shapiro-step frequency lock. |
| **I/O — transduce / sense** | 3m, 2, mm2 (pyro); -42m (EO); Td/T (cubic); broken-U(1) (SQUID) | LiTaO₃, TGS, PVDF; KDP; GaAs; dc-SQUID | rank-1 pyro senses dT (change-detector); rank-3 EO/piezo bridges electrical↔optical/acoustic; winding-number sense amp. |
| **DISPLAY** | D_∞h nematic; C2 smectic C*; D_∞ cholesteric; C_i backplane | 5CB LCD; FLCoS; ChLCD; pentacene | order-without-rigidity uniaxial Δn (quadratic, robust); symmetry-lowered polar P_s (µs bistable); chirality-only Bragg reflection (zero-power). |
| **RANDOMIZE** | thermal ∞∞m; vacuum U(1)/Z₂ | resistor TRNG; QRNG | FDT fluctuation partner of dissipation; Born indeterminacy with symmetry-enforced unbiasedness. |
| **INTERACT / gate** (photon–photon nonlinearity) | D_6h (6/mmm), **gapless** Dirac | monolayer graphene | i kills χ⁽²⁾ leaving a giant χ⁽³⁾, and gaplessness makes it enormous ⇒ the √SWAP butterfly linear optics lacks. |
| **CERTIFY** (soundness — that the program *ran correctly*) | *implemented informationally (IOP over F_p)* — **[CORRECTED]** an analogy, not "no crystal class can supply it" | *software on the same silicon* (the Crystalline prover; cf. TLS/secure boot) | *see §5, corrected.* |

---

## 4. The functional-completeness verdict

Sweep the block list against the 32 classes plus the three non-point-group axes. Every block is licensed **except one.** The physical inventory splits cleanly into three mutually exclusive competences, exactly the three-phase doctrine (gapped-certify / gapless-interact / glass-remember):

- **gapped + odd-dead crystals PROTECT and STORE** (Block I) — but a gapped inert crystal can only certify *its own centrosymmetry* (SHG-dark), never that a computation was performed. This is the `machine_design` light-checking boundary in the physics sense: optics certifies the substrate, not the execution.
- **gapless crystals INTERACT** (graphene) — odd-dead yet unprotected, so it computes but *cannot* certify (gaplessness protects nothing).
- **glasses REMEMBER approximately** (Block VI) — frozen disorder, no gap, no certification.

No physical class *analogizes* all three of (i) odd-dead / protecting, (ii) gapped, **and** (iii) the 2^k-order NTT domain at once — which is the pretty pattern the table draws. **[CORRECTED per CORRECTION_only_math_certifies.md]** But (iii) is not a physical property a class can "carry": the 2^k the NTT needs is the *algebraic* order of a root of unity in F_p (v₂(p−1) ≥ k), not a *spatial* rotational symmetry, so "no material has the forbidden order" is a pun, not a gap in the periodic table.

**Verdict (corrected): the assembled machine's certification block is implemented *informationally* — as an IOP over F_p, running as software on the same silicon that computes.** This is a design choice and an analogy ("the one function we supply with mathematics rather than a material response tensor"), **not** an impossibility: matter certifies computations all the time (TLS, secure boot, code signing, STARKs on commodity chips). The "single hole no crystal class can fill" is the memorable picture, not a theorem; §5 restates it on the defensible side.

---

## 5. The punchline — the certifier as an arithmetic crystal (an analogy, corrected)

**[CORRECTED per CORRECTION_only_math_certifies.md]** The original heading and argument of this section — "the certifier *must* be the forbidden class C_{2^k}," "matter cannot certify," "only mathematics certifies" — are RETRACTED as a theorem and kept only as an analogy. The diffraction picture below is good pedagogy; the impossibility claim laminated onto it is a pun. What actually holds: certification is a mathematical operation (arithmetization + IOP) that runs on ordinary matter, and the "2^k" it needs is the algebraic fact v₂(p−1) ≥ k, not a spatially forbidden symmetry.

The diffraction analogy (kept): certification, in the exact / mathematical sense, reads like **light-checking as diffraction** — the verifier shines character-light at the committed crystal and samples its diffraction pattern, and soundness is the statement that a defect must scatter into some sampled angle (`machine_design`). Sampling a diffraction pattern is the discrete Fourier / number-theoretic transform — the character theory of Z/n — and the query positions live on μ_n, which one may picture as a regular n-gon with rotation group **C_{2^k}**. The certifying operation *is* the FFT, and the FFT *is* the C_{2^k} representation of the multiplicative group μ_n. That much is an exact and useful picture.

**[CORRECTED]** Where the old section overreached: it then invoked the crystallographic restriction theorem — which forbids >6-fold rotation of a physical Euclidean *lattice* — and concluded that C_{2^k} "has no material home." This is the pun. The restriction theorem governs *spatial* lattice symmetry; the 2^k the NTT needs is the *algebraic* order of a root of unity in F_p, which exists iff 2^k | p−1, i.e. **v₂(p−1) ≥ k** (a 2-power-smooth / FFT-friendly prime — BabyBear has v₂(p−1) = 27, which is *why* it was chosen; Mersenne31 lacks it in the multiplicative group, which is why Circle STARKs move to the p+1 side). μ_n over F_p is not a spatial lattice, so no restriction theorem bears on it, and the NTT is computed mod p on ordinary silicon. The "odd-dead + gapped + forbidden-order" bundle is a memorable parallel to soundness-by-selection-rule and norm rigidity, not a set of physical prerequisites a certifier must find in matter.

Hence the architecture is a **hybrid**, read as a dictionary and not an impossibility:

> **[CORRECTED per CORRECTION_only_math_certifies.md]** Matter computes, stores, moves, clocks, *and certifies* — certification is the one function we choose to implement **informationally** (an IOP over F_p) rather than with a material response tensor. **An analogy, not an impossibility.** The whole computer = a physical symmetry heterostructure + one piece of certification software running on the same silicon.

Silicon (O_h) computes; quartz (32) clocks; the piezoelectric branch transduces; graphene (gapless D_6h) interacts; glasses store and display; resistors and vacuum randomize; superconductors move signals losslessly. And the certificate runs as *software on that same silicon*: the NTT / Fiat–Shamir / Merkle one-crystalware stack over F_p, where soundness = no metastable states = RBR. This is `machine_design`'s "where physics stops being math," read correctly: SHG-silence *physically* certifies the diamond is centrosymmetric (a material certificate of a material property), whereas certifying that *a program ran* is done informationally by the FPGA-computed IOP — a different kind of certificate, not a thing forbidden to matter. Both run on matter; the distinction is what is being certified, not whether matter can certify.

---

## 6. The observation — real computers already ARE symmetry heterostructures

The deepest point is that this architecture was **already built, decades ago, without the organizing principle being named.** No datasheet says "select the class whose odd tensors vanish"; engineers chose each material for a local reason — silicon because it dopes cleanly, quartz because it doesn't drift, HfO₂ because it's high-k — and the industry converged, block by block, onto exactly the class whose surviving-or-vanishing tensors license each job. The convergence of the Plonky3-class stack (BabyBear + Poseidon2 everywhere) is the software half of the same phenomenon: `machine_design`'s "the crystal frame supplies the reason it *had* to converge there." A laptop is the unnamed symmetry heterostructure. Its actual class inventory:

| Laptop component | Class · phase | Material | Block |
|---|---|---|---|
| CPU / GPU / SoC, SRAM cache | **O_h (m-3m)**, Fd-3m | single-crystal Si | compute + volatile store |
| DRAM capacitor / high-k gate stack | **C_2h (2/m)** / O_h paraelectric | HfO₂, (Ba,Sr)TiO₃ | volatile store dielectric |
| NAND flash / SSD, secure-enclave NVM | O_h Si + amorphous SiO₂; **C2v mm2** emerging | floating-gate Si; ferroelectric HfO₂ | nonvolatile store |
| Crystal oscillator (RTC, clock-tree ref) | **D3 (32)** | α-quartz | clock |
| RF front-end (Wi-Fi/5G) filters | **C6v (6mm)** BAW; **C3v (3m)** SAW | AlN/ScAlN; LiNbO₃ | RF bus/filter |
| Display panel | **D_∞h nematic** (or C2 FLCoS) | liquid crystal (5CB-class) | display |
| Fiber / optical interconnect, light-guides | **amorphous ∞∞m** | fused-silica glass | optical bus / archival medium |
| HDD read head / MRAM | **O_h (m-3m)** Fm-3m | MgO(001) + CoFeB | nonvolatile store / read transducer |
| Speaker, mic, haptic actuator | **C2v mm2** / C4v 4mm | PVDF, PZT | transduce (electromechanical I/O) |
| On-die entropy source (TRNG) | **∞∞m** equilibrium | resistor / avalanche junction | randomize |
| Heat spreader / thermal bus | O_h (m-3m) high-end | diamond/graphite (or Cu) | move-heat |
| **Secure boot / TLS / signature check** | **C_{2^k} over F_p** | *software on the silicon* | **certify** |

The machine is silicon **m-3m** + quartz **32** + glass fiber + liquid-crystal display + ferroelectric/flash cells + wurtzite **6mm** filters + magnetic **m-3m** barriers — **a symmetry heterostructure spanning eight crystal classes and three broken-symmetry axes, assembled for engineering convenience, whose organizing law was there all along.** And the final row is the punchline made mundane — and, read honestly, it is the **empirical refutation** of the retracted overclaim. **[CORRECTED per CORRECTION_only_math_certifies.md]** Proving a computation ran correctly — in secure boot, TLS, and the zk-proof verifier — is *already done on ordinary matter*: it is the informational NTT / Fiat–Shamir / Merkle stack over F_p, running as code on the very silicon it certifies. Matter certifies every day. **The hybrid computer is not a proposal; every laptop already is one.** The physical heterostructure carries, stores, times, transduces, and displays; the certification is one more piece of software on the same silicon — *not* a block "forbidden to matter." The "certifies from above the ceiling" image is an analogy for "we supply this function informationally rather than with a material response tensor," nothing more. Naming the principle reveals a convenient dictionary, not a physical impossibility.

---

## 7. Honest limits — every judged correction, folded in

The synthesis went through a physics judge. Every raised issue is recorded here and reflected in the body above; none is dropped. Handling is marked **[fixed]** (claim corrected in place), **[reframed]** (licensing re-derived from the correct symmetry group), or **[downgraded]** (claim weakened / confidence lowered).

1. **Gyration is a rank-2 _axial_ tensor, not polar — it does NOT "survive everywhere"** (raised by *both* judges; the sharpest issue). Under **i**, an axial rank-2 tensor carries an extra det(R)=−1, so g_ij → −g_ij and optical activity **vanishes in all 11 centrosymmetric Laue classes** (textbook Landau–Lifshitz: centrosymmetric crystals are never optically active). The original §1 bundled gyration with σ and ε as "even, survives everywhere," which flatly contradicted Block IV's own correct master instruction. **[fixed]** §1 now lists only even-rank *polar* tensors (σ, ε, elastic, photoelastic, χ⁽³⁾) as surviving everywhere, and adds a dedicated bullet placing gyration g_ij and magnetoelectric α_ij with the center-absent axial classes (the 15 gyrotropic acentric classes), removing the internal §1↔Block IV contradiction.

2. **C_{2^k}'s 2D centrosymmetry element is C_2 = C_n^{n/2}, not "C_{n/2}."** The 2D half-turn (rotation by π) is an element of **order 2** — it equals the (n/2)-th *power* of the C_n generator, g^{n/2}. The subscript "C_{n/2}" would denote an (n/2)-fold rotation (order 2^{k−1}), the wrong element for every n=2^k except the degenerate n=4. The grounding note `point_group_placement.md` is correct ("−1 = rotation *by* n/2", i.e. the n/2-th step); the design mis-compressed the power into a subscript. Secondary: the 2D half-turn is a *proper* rotation (det=+1), categorically distinct from pentacene's *improper* 3D inversion (det=−1). **[fixed]** Block II now writes **−1 = C_2 = C_n^{n/2}** and carries a one-clause caveat that this is 2D proper-rotation centrosymmetry — reproducing odd-deadness for in-plane odd-rank tensors, not a literal 3D inversion equivalence to pentacene's C_i.

3. **YBCO is a nodal d-wave superconductor — it has no "clean gap," so "no sub-2Δ excitations" is wrong for it.** The d_{x²−y²} gap Δ(k)=Δ₀(cos k_x − cos k_y) has *line nodes* → gapless nodal quasiparticles down to zero energy (the origin of YBCO's T-linear specific heat and power-law penetration depth). The "full gap / dissipation exponentially suppressed below 2Δ" picture is the isotropic **s-wave** case, which the document correctly assigns to Nb in Block V. **[fixed / downgraded]** The YBCO row (Block I) now keeps only the valid part — the d-wave pair has definite (even) parity under **i**, and DC supercurrent is lossless — and explicitly states the nodal gapless quasiparticles, reassigning the fully-gapped "no sub-2Δ excitation" protection to the s-wave Nb/Al entries of Block V (which now names itself the "genuinely fully-gapped case, unlike nodal YBCO").

4. **RSFQ is a low-Tc niobium technology, misassigned to YBCO.** Rapid Single Flux Quantum logic is built from Nb/AlOx/Nb junctions; HTS RSFQ exists only as research demonstrations, never as the technology. YBCO's genuine superconducting-electronics roles are HTS SQUIDs, interconnects, and microwave films — and Block V already (correctly) assigns RSFQ interconnect/switch to Nb/Al, so the original YBCO attribution also double-counted. **[fixed]** RSFQ removed from the YBCO row; its device list is now "HTS SQUID, HTS interconnect, microwave film." RSFQ stays with Nb/Al in Block V.

5. **Magnetoelectric α_ij vanishing is fixed by the Shubnikov magnetic point group, not the crystallographic inversion center alone.** α_ij (P_i=α_ij H_j) is time-odd as well as parity-odd, so a crystallographic center does not by itself forbid ME. The archetypal counterexample is **Cr₂O₃** — the *same* corundum family invoked here for sapphire — crystallographically centrosymmetric (-3m) yet the archetypal magnetoelectric (Dzyaloshinskii/Astrov), because AFM order leaves inversion present only as 1̄′ (inversion × time-reversal), giving magnetic group -3′m′ that permits α. FeTiO₃'s interlayer-AFM order would most plausibly *permit* α, not forbid it. The original "the inversion center alone suffices for certification-grade odd-deadness" is exactly the necessary-not-sufficient trap the note's own audit rule warns against, here applied to a time-odd tensor. **[reframed]** The ilmenite row (Block I) now claims only *polar*-odd-deadness from the crystallographic center, annotates the Cr₂O₃ counterexample, and states that ME-deadness must be certified from the full Shubnikov magnetic group (guaranteed only by a gray group with 1′ present, or a magnetic group retaining pure spatial inversion) — not from -3 alone.

6. **Apatite is a phosphor / luminescent host, not a scintillator.** Its canonical optical role is the halophosphate lamp phosphor Ca₅(PO₄)₃(F,Cl):Sb³⁺,Mn²⁺ (plus fluorapatite laser hosts); it is not a recognized scintillator. By contrast PbMoO₄, cited elsewhere in the same table, genuinely *is* a scintillator (used in 0νββ searches), so the two should not be conflated. Lower confidence than the errors above, but the attribution was imprecise. **[downgraded]** The apatite row (Block I) now reads "ionic host / lamp-phosphor (luminescent host)"; "scintillator" is dropped and a clause notes it is a phosphor, not a scintillator.

**Standing audit rule (retained, not an error):** absence of the inversion center is *necessary but not sufficient* for an odd-rank channel — 432 (Schoenflies O, β-Mn) is acentric yet non-piezoelectric because T1⊗(A1+E+T2) contains no invariant A1. Every acentric assignment in Blocks III–IV is checked against this exception, and issue 5 above shows the same discipline extended to time-odd tensors (decompose under the *entire* symmetry group — Shubnikov, when time-reversal is in play — per Neumann proper).

---

*All mappings placed; functional completeness verified with a single named block — execution certification — supplied **informationally** (an IOP over F_p on ordinary silicon), read as a tagged analogy and **not** as "a gap no crystal class can fill." **[CORRECTED per CORRECTION_only_math_certifies.md]:** the "forbidden class C_{2^k}" framing is a pun (spatial rotational symmetry vs. the algebraic order v₂(p−1) ≥ k of a root of unity in F_p); certification runs on matter like any computation. The six judged issues are annotated or downgraded above; the two that were internal contradictions (gyration classification; the C_{2^k} element order) are corrected at the source so the body is now self-consistent.*
