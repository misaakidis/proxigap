# Crystal theory (all rigorous senses) → the crystallic machine's components

*2026-07-22, research agent (branch `claude/autonomous-research-brainstorm-6uyjyw`). Charge: an
HONEST, source-verified mapping of the machine's COMPONENTS to CRYSTALS (real or theoretical),
grounded in actual crystal theory in ALL its rigorous mathematical senses. Written under the
session's hard discipline — three overclaims and two misnomers have already been retracted here for
conflating a vivid name with a mechanism (`CORRECTION_only_math_certifies.md`,
`time_crystal_direction.md`, `time_crystal_engine_reading.md`). The anti-pun rule is load-bearing:
**never borrow a spatial-crystallography fact (restriction theorem, point groups of physical
lattices) to make a claim about an algebraic object (roots of unity, F_p)** — that was refutation #1.*

**Tag key (charge-mandated):**
- **[EXACT]** = a real mathematical identity (a genuine isomorphism / theorem on the object itself).
- **[GROUNDED-ANALOGY]** = backed by a named tensor / selection rule / theorem, transfer is a true
  structural correspondence but not an identity.
- **[PEDAGOGICAL]** = dictionary/metaphor only; a shared name or picture, no mechanism transfers.
- **[MISNOMER-RISK]** = a term-of-art collision; flagged and resolved in place.
- **[VERIFIED source]** = fetched/confirmed against the primary literature this session.

---

## 0. VERDICT (front-loaded)

**Which components are crystals in a RIGOROUS sense, which are grounded analogies, which are
pedagogical only:**

- **EXACT crystals (real mathematical identities):**
  1. **The DOMAIN `μ_n`** = a cyclic group of roots of unity, `μ_n ≅ ℤ/n ≅` the abstract point
     group `C_n`; its character group is `ℤ/n`; the NTT is Fourier analysis on it. The antipode
     `−1 ∈ μ_n` (even `n`) *is* centrosymmetry (`−1 =` half-turn). **[EXACT as an abstract-group /
     character identity.]**
  2. **The CODE** (Reed–Solomon LDE on `μ_n`) as an **algebraic lattice** — its char-0 collision
     theory lives in the cyclotomic-integer lattice `ℤ[ζ_n]` (a genuine rank-`φ(n)` ℤ-lattice; the
     vanishing-sum lattice `R_n ⊂ ℤ[ζ_n]`, G1). This is the SAME object as the NIST **CRYSTALS**
     rings (power-of-two cyclotomics `ℤ_q[x]/(x^N+1)`); Kyber's incomplete NTT **is** our
     residue-degree `f=2`. **[EXACT identity, `pq_crystals_connections.md`.]**
  3. **The EXTENSION** `F_{p^k}` / circle domain as the **dihedral upgrade** `C_n → D_n`: adjoining
     the mirror `x ↦ x^{-1}` (the `f=2` twist) is literally the passage from the cyclic to the
     dihedral group. **[EXACT group statement.]**
  4. **The FOLD** = the function-field **norm map** `N_{F_p(X)/F_p(X²)}` = FRI decimation-in-time
     (G4). **[EXACT.]**
  5. **The TRACE domain `⟨g⟩`** = a **temporal lattice** (1-D arithmetic lattice on the time axis),
     nested `⟨g⟩ ⊂ μ_n` at index `1/rate`. **[EXACT — but NOT a "time crystal"; see below.]**

- **GROUNDED analogies (a named tensor/selection rule/theorem, not an identity):**
  the **crystal/glass PHASE doctrine** (order = checkability, disorder = hiding; self-averaging
  failure = glassiness, both defined by `Var/E² → 0`); the **selection-rule / systematic-absence**
  reading of the transition constraint (character orthogonality = extinction rule); the
  **crystal-as-RG-fixed-point** reading of the fold tower (`s = √p` a genuine RG fixed point, G1 =
  the fixed set); the **Neumann point-group → response-tensor** assignment of a *physical* material
  to each function (the heterostructure register).

- **PEDAGOGICAL only (shared name / picture):** the ALU as "cheap crystal algebra"; Diamantane's
  "diamondoid" chemistry name; the certify/verify steps as crystal operations; the regular-`n`-gon
  *geometric realization* of `μ_n` (exact as a group iso, but the Euclidean clothing is a picture).

- **MISNOMER-RISK (flagged & resolved):**
  1. **"time crystal"** for the AIR trace — the physics term names the OPPOSITE property (SSB of
     time-translation); the trace *has* that symmetry. Resolved: **temporal lattice**
     (`time_crystal_direction.md`, `time_crystal_engine_reading.md`).
  2. **"forbidden C_{2^k} certifier / matter cannot certify"** — a spatial-vs-algebraic pun; the
     real fact is `v₂(p−1) ≥ k` (`CORRECTION_only_math_certifies.md`).
  3. **crystallographic restriction theorem** applied to `μ_n`'s order — a PUN (see §1.1).

**The Kashiwara-crystal-basis verdict (real bridge or shared metaphor):**
**SHARED METAPHOR — no bridge.** Kashiwara's "crystal basis" is the **`q → 0` limit** of a quantum
group `U_q(𝔤)`, and its name is the statistical-mechanics **absolute-zero "crystallization"**
metaphor (Drinfeld–Jimbo introduced `U_q` to explain R-matrices in 2-D solvable models; `q` is a
*temperature*, `q=0` is absolute zero, at which the algebra "crystallizes" into a combinatorial
graph) [VERIFIED source]. This is a **different specialization** than `q =` a root of unity
(Lusztig's small quantum group `u_ζ(𝔤)`) — so even inside quantum-group theory, "crystal" and "root
of unity" are two distinct limits of the same parameter. And neither reaches OUR objects: in a
quantum group `q` is a **deformation scalar**; our `μ_n` are **evaluation points** (a domain of
field elements). A deformation parameter and an evaluation domain are categorically different roles
for "root of unity." No crystal-basis source mentions finite fields, `ℤ/n`, the DFT/NTT, or
Reed–Solomon codes [VERIFIED source]. **[PEDAGOGICAL shared name; [MISNOMER-RISK] if asserted as a
bridge.]**

**The single most important honest finding:**
> **"Information crystal," "Kashiwara crystal (basis)," and "(discrete) time crystal" are THREE
> INDEPENDENT borrowings of ONE statistical-mechanics metaphor — low-temperature crystallization /
> freezing into order — attached to three unrelated mathematical objects (a Reed–Solomon code on
> `μ_n`; the `q→0` skeleton of a quantum-group representation; a driven system that breaks
> time-translation symmetry).** They share the *well the metaphor is drawn from*, not the object.
> The genuinely rigorous home for OUR "crystal" is **algebraic lattice theory** (the cyclotomic ring
> `ℤ[ζ_n]`, the CRYSTALS-Kyber sense), **not** geometric crystallography and **not** Kashiwara's
> representation-theoretic crystals. Where our objects are exact crystals, the identity is
> *algebraic* (cyclic group, character lattice, cyclotomic lattice, norm map); every *geometric*
> and every *representation-theoretic* "crystal" reading is analogy or pun.

**Correction made to existing notes:** `crystal_categories_to_components.md` line 46 called the trace
"the TRACE crystal (AIR time-crystal)" — the "time-crystal" label is a resolved MISNOMER. Corrected
in place to "temporal lattice / trace crystal (time-axis)" with a pointer to
`time_crystal_direction.md`. (Details in §5.)

---

## 1. The rigorous senses of "crystal," verified, and where each applies to us

### 1.1 Geometric crystallography (lattices, point/space groups, restriction theorem, quasicrystals)

**The canon [VERIFIED source, corpus `point_group_placement.md` + this session]:** 32 crystallographic
point groups across 7 systems (11 centrosymmetric/Laue, 21 acentric, 20 of those piezoelectric — 432
the exception); 230 space groups; the **crystallographic restriction theorem**: a periodic Euclidean
lattice admits only 1-, 2-, 3-, 4-, 6-fold rotation (5-fold and `>6` forbidden). **Quasicrystals**
escape it: cut-and-project (a slice of a higher-dimensional periodic lattice) realizes 5-, 8-, 10-,
12-fold order that is forbidden to a periodic set in its own dimension [VERIFIED source this session].

**Where it applies to us — EXACTLY, and where it is a PUN:**
- **[EXACT]** `μ_n ≅ ℤ/n` is *the abstract cyclic group* `C_n`. Embedding `μ_n` as the regular
  `n`-gon realizes its self-action `x ↦ λx` as the plane rotations, i.e. the abstract point group
  `C_n`. For even `n` the antipode `−1 ∈ μ_n` is the half-turn = **inversion in 2-D**, so `μ_n` is
  **centrosymmetric for free** (no mirror needed) — the group-theoretic content behind "centrosymmetry
  ⇒ the odd-response selection rule." This is a genuine isomorphism of abstract groups.
- **[EXACT]** The mirror `x ↦ x^{-1}` is NOT in the base cyclic group; it arrives only with the `f=2`
  twist (conjugation / the circle domain), upgrading `C_n → D_n` — Circle STARKs are literally the
  **dihedral** upgrade of the cyclic class.
- **[MISNOMER-RISK / PUN — resolved]** The **restriction theorem does NOT bound `μ_n`'s order.** The
  theorem governs *spatial rotational symmetry of a periodic Euclidean lattice*; the `2^k` the NTT
  needs is the *algebraic multiplicative order of a root of unity in `F_p`*, which exists iff
  `2^k | p−1` (`v₂(p−1) ≥ k`, a 2-power-smooth prime). `μ_n` is a set of field elements, **not** a
  Euclidean lattice — no restriction theorem bears on it, nothing is "forbidden." (BabyBear runs to
  `v₂(p−1)=27`; a physical lattice caps at 6.) The quasicrystal parallel — "physical order caps at
  6, arithmetic order does not" — is **[PEDAGOGICAL]**, evocative, not a theorem about our object.
- **Honest refinement on "`μ_n` is a lattice."** `μ_n` is a **finite cyclic group** — the `n`-torsion
  of the circle group — not an infinite Euclidean lattice. The genuine ℤ-lattices in the picture are
  the **frequency/exponent group** `ℤ/n` (via the DFT) and the **cyclotomic-integer lattice**
  `ℤ[ζ_n]` (rank `φ(n)`), inside which `R_n` (the vanishing-sum configurations, G1) is a real
  sublattice. So "crystal = lattice" is **[EXACT]** when the lattice meant is `ℤ[ζ_n]` / the character
  lattice, and **[PEDAGOGICAL/loose]** when read as "`μ_n` is itself an infinite lattice."

**Net:** geometric crystallography gives us EXACTLY the *abstract point-group / character* structure
(`C_n`, `D_n`, centrosymmetry) and NOTHING from the *restriction theorem* (pun). It is not the best
home for our object.

### 1.2 Kashiwara crystal bases / crystal graphs (the real theory literally called "crystals")

**What it is [VERIFIED source: nLab `crystal+basis`; Kashiwara "Fifty years"; Lusztig, "History of the
canonical basis and crystal basis," arXiv:2507.20816]:** For a quantum group `U_q(𝔤)` over `ℚ(q)`, a
**crystal basis** is a pair `(L, B)` — `L` a crystal lattice (a free `A`-module, `A =` functions
regular at `q=0`, spanning the module and stable under Kashiwara's operators `ẽ_i, f̃_i`), and
`B ⊂ L/qL` a distinguished basis of the `q=0` quotient. Taking `q → 0` replaces the linear
`U_q(𝔤)`-action by a purely **combinatorial** action of `ẽ_i, f̃_i` on the finite set `B` — the
**crystal graph** (a colored directed graph). Every finite-dimensional integrable module has one,
unique up to iso, stable under tensor products.

**The name origin [VERIFIED source]:** Drinfeld–Jimbo built `U_q` to explain trigonometric R-matrices
in 2-D **solvable statistical-mechanics** models; there `q` is a **temperature** and `q=0` is
**absolute zero**. Kashiwara's belief that "something extraordinary happens at absolute zero" — the
flexible algebra **crystallizes** into a rigid combinatorial form — is the whole of the metaphor.
"Crystal" is imported from *the same freezing/low-temperature-order metaphor* that names time crystals
and that our own corpus uses for "information crystal."

**Is there a bridge to our root-of-unity / character objects? Ruthlessly: NO.**
1. **Wrong limit.** Crystal bases live at **`q → 0`**. Roots of unity enter quantum groups at a
   **different** specialization — **`q =` a primitive `ℓ`-th root of unity**, giving Lusztig's finite
   **small quantum group** `u_ζ(𝔤)` (`E^ℓ=F^ℓ=0`, `K^{2ℓ}=1`; a finite-dimensional Hopf algebra)
   [VERIFIED source]. `q→0` and `q=ζ` are **two distinct things** you do to the parameter; the crystal
   is the former, the root-of-unity object the latter. So even *within* quantum-group theory, "crystal"
   and "root of unity" do not coincide.
2. **Wrong role for "root of unity."** In `U_q`, `q` (whether `→0` or `=ζ`) is a **deformation
   scalar** deforming the algebra multiplication. Our `μ_n` are **evaluation points** — field elements
   at which we sample polynomials (the FFT domain). A deformation parameter and an evaluation domain
   are categorically different uses of the phrase "root of unity." There is no map sending one to the
   other.
3. **Even Lusztig's characteristic-`p` bridge misses us.** The one place the root-of-unity quantum
   group touches characteristic `p` is Lusztig's program: a Frobenius homomorphism `u_ζ(𝔤) → U(𝔤)`
   and the Kazhdan–Lusztig / modular correspondence tie `q=ζ` (order `ℓ`) to the representation theory
   of reductive groups / Lie algebras in characteristic `p` [VERIFIED source]. But that bridge lands
   on **Lie algebras, weight lattices, and representation categories** — none of which our RS-code /
   FFT machine possesses. Our characteristic `p` is the field where we do FFT (matched to `n | p−1`);
   theirs is the characteristic of a rep theory (matched to `ℓ`). A superficial "char `p` meets roots
   of unity" flavor, different objects.
4. **The literature confirms the void.** No crystal-basis source mentions finite fields, `ℤ/n`, the
   DFT/NTT, or Reed–Solomon codes [VERIFIED source: nLab].
5. **The tempting near-bridge, dismissed.** The **cyclic sieving phenomenon** (Reiner–Stanton–White
   2004) *does* make combinatorial crystals and roots of unity genuinely meet: a cyclic group `C_n`
   acting on tableaux (via **promotion**) is counted by a `q`-analog **evaluated at `n`-th roots of
   unity** [VERIFIED source]. But (a) those roots of unity are the *arguments at which a
   representation-theoretic counting polynomial is evaluated* (a fixed-point count), not our `F_p`
   evaluation domain; (b) the `C_n` is the *promotion symmetry of a crystal*, not our multiplicative
   `μ_n`; (c) no code, no FFT soundness. Importing it would be exactly the "borrow an unrelated `ℤ/n`
   fact for our `ℤ/n`" pun the charge forbids. **[PEDAGOGICAL coincidence, not a bridge.]**

**Verdict:** Kashiwara's crystal is an **independent metaphor-import** of the word "crystal," sharing
the freezing metaphor's *source* with ours but no *object*. It grounds none of our components.
**[PEDAGOGICAL / MISNOMER-RISK if bridged.]**

### 1.3 Algebraic lattice theory (root/ideal lattices; the CRYSTALS-Kyber sense) — the BEST home

Root lattices, ideal lattices, and module lattices are the sense in which OUR "crystal" is literally
exact, and it grounds our objects **better than the geometric sense**:
- **[EXACT]** The char-0 collision theory (G1) lives in `ℤ[ζ_n]`, a genuine rank-`φ(n)` ℤ-lattice;
  the vanishing-sum lattice `R_n` (Rédei–de Bruijn–Schoenberg generators) is a real sublattice. This
  is honest algebraic-lattice theory, not a picture.
- **[EXACT identity, `pq_crystals_connections.md`]** NIST **CRYSTALS** = "Cryptographic Suite for
  Algebraic Lattices"; Kyber/Dilithium/Falcon operate in **power-of-two cyclotomic rings**
  `ℤ_q[x]/(x^N+1)` = our pure-2-power crystals. Kyber's famous **incomplete NTT** (`q=3329`,
  `v₂(q−1)=8<9`, so `x^256+1` splits into 128 quadratics) **is** our **residue-degree `f=2` /
  incomplete-splitting** phenomenon — the same arithmetic object, not a metaphor. Dilithium/Falcon
  (complete splitting, `f=1`) are our *perfect crystals*.
- **Why this is the right home:** our `μ_n` is not Euclidean-geometric; it is an *arithmetic* object,
  and the objects that carry genuine lattice structure (`ℤ[ζ_n]`, ideal/module lattices over it) are
  exactly the algebraic-lattice ones. The geometric-crystallography reading is analogy; the
  **algebraic-lattice reading is identity.**

### 1.4 Other rigorous "crystals": RG fixed point, glass (non-crystal), time crystal

- **Crystal as an RG fixed point / long-range order [GROUNDED-ANALOGY].** In condensed matter a
  crystal is a fixed point of a coarse-graining (RG) flow. OUR fold `x ↦ x²` is a **literal** norm map
  / decimation (G4 [EXACT]); the norm **tower** has `s = √p` as a genuine RG fixed point
  (`broader_implications_symmetries.md` §2, squaring/halving are exactly neutral maps), and the G1
  classification **is the fixed set of that flow** (G4(iii)). So "crystal = RG fixed point" is a
  *structurally exact dictionary* (decimation ↔ RG step, char-0 forms ↔ fixed configurations) — but
  there is no Hamiltonian, temperature, or dynamics, so the "melting as a temporal process" reading is
  EXPOSITORY. **[GROUNDED-ANALOGY, flow EXACT / process EXPOSITORY.]**
- **Glass = the non-crystal [GROUNDED-ANALOGY, definitional].** In disordered-systems physics, failure
  of self-averaging (`R_X = Var/E² ↛ 0`) IS the glass signature. Our GLASS phase (Poseidon hash /
  Merkle commit / Fiat–Shamir / zero-knowledge) is the amorphous, disorder = hiding phase; "arithmetic
  self-averaging" asserts the block-free stratum has **no glass phase**
  (`glass_reading_of_self_averaging.md`). Definitional alignment, not a theorem transfer.
- **Time crystal = MISNOMER for the trace [resolved].** A (discrete) time crystal spontaneously BREAKS
  time-translation symmetry; the AIR trace HAS it (uniform transition rule) — the opposite. Nor is it
  the compute engine (a DTC is a driven response + protected memory, not a drive). Fully audited in
  `time_crystal_direction.md` and `time_crystal_engine_reading.md`. The correct object is a **temporal
  lattice**. **[MISNOMER-RISK, resolved.]**

---

## 2. The two-register principle (physical point group vs algebraic automorphism group)

Per the user design principle (`group_per_function_two_registers.md`): "change the crystal GROUP ⇒
different properties ⇒ use a different group for gates / memory / communication." This is **correct**,
but it splits into **two registers with OPPOSITE economics**, and the anti-pun rule forbids
transferring facts between them. The mapping table below therefore carries **both columns** per
component.

- **Register A — PHYSICAL (real crystal).** Different **point groups** ⇒ different response tensors
  (**Neumann's principle**) ⇒ different functions. This is real and **CHEAP**: a chip already is a
  heterostructure — Si (`O_h`) computes, quartz (class 32) clocks, ferroelectric (`C_4v`) stores,
  superconductor (broken `U(1)`) buses. Mechanism: **point group → surviving/vanishing response
  tensor** (`symmetry_class_computer.md`). Grounding tag: **[GROUNDED-ANALOGY]** (physics-grade
  selection rules; the machine is not literally built this way, but the tensor algebra is exact).
- **Register B — ALGEBRAIC (the theoretical machine).** The "group" is the **automorphism group of the
  domain** (G3: dilations `μ_n` ⊕ complement-duality), NOT a spatial point group. Economics
  **INVERT**: crossing to a genuinely different algebraic group (different characteristic/field) pays
  the **grain-boundary/staircase tax** (no norm map crosses characteristics ⇒ a bit-decomposition
  transducer is forced) — **EXPENSIVE**. So the algebraic machine gets "different property per
  function" NOT by different groups but by (i) **two PHASES within one group** (crystal certifies/does
  cheap algebra; glass conceals/hashes) and (ii) **NESTED subgroups** (cyclic `C_{2^k}` base for DATA
  + dihedral extension `F_{p^k}` for CHALLENGES = cheap group-variation by nesting, not crossing).

**The two registers RHYME (symmetry fixes what is possible) but are DISTINCT mechanisms** — Neumann
(point group → response tensor) vs G1–G4 (automorphism group → characters/soundness). **Never transfer
a fact between them.**

---

## 3. THE MAPPING TABLE (both registers, each tagged)

Columns: **Component** · **Physical crystal** (Register A: real material / point group, Neumann
tensor) [tag] · **Algebraic crystal** (Register B: phase or nested subgroup; characters/soundness)
[tag] · **Precise grounding**.

| Component | Physical crystal (Register A) [tag] | Algebraic crystal (Register B) [tag] | Precise grounding |
|---|---|---|---|
| **DOMAIN `μ_n`** (evaluation domain / address space) | regular-`n`-gon point group `C_n`; Si `O_h` gate fabric as substrate **[PEDAGOGICAL]** (geometric picture) | cyclic group of roots of unity `μ_n ≅ ℤ/n ≅ C_n`; character group `ℤ/n`; base cyclic class `C_{2^k}` **[EXACT]** | `μ_n = {x:x^n=1} ⊂ F_p^×`, cyclic order `n`; abstract-group & Pontryagin-dual identity; NTT = Fourier transform on `ℤ/n`. **Restriction theorem does NOT apply [MISNOMER-RISK].** |
| **TRACE / temporal lattice** (materialized execution over time) | ferroelectric/PCM store, quartz clock as the physical time substrate **[PEDAGOGICAL]** | `⟨g⟩ ⊂ μ_n`, a 1-D **temporal lattice** nested at index `1/rate`; uniform transition = unbroken discrete time-translation symmetry **[EXACT]** | `air_spacetime_crystal.md` §§1,5. **NOT a "time crystal"** — that names SSB of the very symmetry the trace has **[MISNOMER-RISK, resolved]** (`time_crystal_direction.md`). |
| **ALU** (`+`, `×` over `F_p`) | Si `O_h` / diamond gate fabric; even-rank transport tensors carry logic **[GROUNDED-ANALOGY]** (Neumann) | the CRYSTAL phase's "cheap algebra"; arithmetic-circuit gates over `F_p` **[PEDAGOGICAL]** | Field arithmetic is the ambient operation, not a crystal; "cheap algebra of the ordered phase" is dictionary. Standard arithmetic-circuit model. |
| **TRANSITION / CONSTRAINT** (gate-as-constraint; AIR transition poly) | acentric selection rule: odd-rank tensor survives only without inversion (piezo branch) **[GROUNDED-ANALOGY]** (Neumann; 432 caveat) | **systematic-absence / extinction rule**: full-coset power sums vanish (character orthogonality) ⇒ centrosymmetry protects the odd channel **[GROUNDED-ANALOGY]** | `paper_terminology_policy.md` Amend. 4 (systematic-absence lemma); selection rule = one-line orthogonality. Gate = vanishing constraint is standard arithmetization. |
| **CODE** (RS low-degree extension = "information crystal") | — (no single material; the code is not physical) | **algebraic lattice**: RS code on `μ_n`; char-0 theory in `ℤ[ζ_n]` (rank `φ(n)`), `R_n` sublattice; = CRYSTALS-Kyber ring sense **[EXACT]** | G1(a) RdBS lattice; `pq_crystals_connections.md` (power-of-2 cyclotomic `ℤ_q[x]/(x^N+1)`; Kyber incomplete NTT = `f=2`). The paper's own defined "information crystal." |
| **FOLD** (norm map / decimation / RG) | — (a computation, not a material) | function-field **norm** `N_{F_p(X)/F_p(X²)}` = FRI decimation-in-time; `s=√p` = RG fixed point; G1 = fixed set **[EXACT]** (norm) / **[GROUNDED-ANALOGY]** (RG) | G4; `broader_implications_symmetries.md` §2. Flow EXACT; "melting as temporal process" EXPOSITORY (no dynamics). |
| **EXTENSION `F_{p^k}`** (challenge / soundness space) | quantum RNG; birefringent probe medium (mirror = optic axis) **[PEDAGOGICAL]** | **dihedral upgrade** `C_n → D_n` via the mirror `x↦x^{-1}` (`f=2` twist); nested extension subgroup for challenges **[EXACT]** (group) | `point_group_placement.md` §2; Circle STARKs = the `D_{2^k}` upgrade. Nested (cheap), not crossing. |
| **COMMIT / DIAMANTANE** (vector commitment + minimal base field) | Merkle tree ≈ amorphous hash (glass); "diamondoid" = finite fragment of the diamond lattice **[PEDAGOGICAL]** (chemistry name) | minimal base field just above the melting curve + lossless map `M ↦ E_w(M)+condensate index`; commitment binds on the crystal domain **[PEDAGOGICAL]** for "crystal"; the map is standard | `crystallic_computation_model.md` B7 (Diamantane is empirically-minimal, not "optimal"); the crystal/diamond name is a label, not a mechanism. |
| **CERTIFY** (arithmetization + IOP = the PROVE step) | secure-boot/TLS certifier already runs on commodity silicon **[GROUNDED-ANALOGY]** (matter certifies) | an IOP over `F_p` — the one function implemented **informationally** rather than by a material tensor **[PEDAGOGICAL]** | **NOT the "forbidden C_{2^k} certifier"** — retracted PUN (`CORRECTION_only_math_certifies.md`). Certify is software; the real fact is `v₂(p−1)≥k`. **[MISNOMER-RISK, resolved].** |
| **VERIFY** (Schwartz–Zippel sampling; the cheap check) | — (a query, not a material) | random-point check on the committed code; soundness `~deg/|F|` **[PEDAGOGICAL]** | Standard SZ / IOP verifier; "crystal" is not the operative content. Our theorems (proximity gaps above Johnson) govern *how much* this check can be trusted. |
| **CRYSTALLINE** (the prover) | — (a construction, not a material) | Diamantane iterated along the norm flow (G4) + challenges + commitment **[PEDAGOGICAL]** for "crystal"; a standard IOP/STARK prover | `paper_terminology_policy.md` Amend. 5; a construction inside the standard IOP model, not a new class. |
| **GLASS / HASH phase** (Poseidon; concealment) | amorphous silica / spin glass — the genuine non-crystal, disorder = hiding **[GROUNDED-ANALOGY]** (definitional) | the **glass phase**: same group *vitrified*; self-averaging failure = glassiness (`Var/E²↛0`); flat spectrum defeats distinguishers **[GROUNDED-ANALOGY]** | `glass_reading_of_self_averaging.md`; definitional alignment of glass ↔ non-self-averaging. The machine's second working phase. |

**Reading the two registers together (the user's "different group per function," honestly):**
- **Physically (Register A):** a heterostructure of point groups, one per function, cheap engineered
  interfaces — Si(`O_h`) compute, ferroelectric(`C_4v`) store, quartz(32) clock, superconductor
  (broken `U(1)`) bus, glass archive. Change the group per function, cheaply. **[GROUNDED-ANALOGY.]**
- **Algebraically (Register B):** prefer ONE group; get different properties per function from the
  **crystal/glass PHASE split** (compute/certify vs conceal/hash — same group, two phases) and from
  **NESTED base/extension subgroups** (cyclic `C_{2^k}` data + dihedral `F_{p^k}` challenges — cheap
  group-variation by nesting); pay the grain-boundary tax to CROSS to a different group (mixed-radix,
  circle, different characteristic) only when you deliberately want that domain. **[EXACT for the
  nesting/phase structure; the "group per function" cheapness is a physical fact that must NOT be
  transferred to the algebraic side.]**

---

## 4. Honest verdict (which components are crystals, in what sense)

1. **The DOMAIN `μ_n`, the CODE, the EXTENSION, and the FOLD are EXACT crystals — in the ALGEBRAIC
   sense.** The identities are group-theoretic and lattice-theoretic (`μ_n ≅ ℤ/n ≅ C_n`; character
   lattice `ℤ/n`; cyclotomic lattice `ℤ[ζ_n]`; `C_n→D_n`; the norm map). None of these is geometric
   crystallography and none is Kashiwara representation theory. **Algebraic lattice theory is the one
   rigorous home.**
2. **The PHASE doctrine, the SELECTION RULE, the RG-fixed-point reading of the fold, and the physical
   Neumann register are GROUNDED analogies** — each backed by a named tensor / orthogonality identity /
   RG-neutral-map fact, but each a correspondence, not an identity.
3. **The ALU, VERIFY, CERTIFY, Diamantane's name, Crystalline's name, and the geometric-`n`-gon
   picture are PEDAGOGICAL.** They dress standard operations in crystal vocabulary; no mechanism
   transfers.
4. **Three MISNOMER-RISKS, all resolved:** "time crystal" (→ temporal lattice), "forbidden `C_{2^k}`
   certifier / matter cannot certify" (→ `v₂(p−1)≥k`, certify is software), and the restriction
   theorem applied to `μ_n`'s order (→ pun; the theorem bounds Euclidean lattices, not field elements).
5. **Kashiwara crystal bases: SHARED METAPHOR, no bridge.** A third independent borrowing of the
   absolute-zero crystallization metaphor; its `q→0` object is neither our root-of-unity domain nor
   even the `q=ζ` root-of-unity quantum group. Grounds nothing here.

**The one-liner:** *Our machine's exact crystals are exact because they are cyclic groups, character
lattices, cyclotomic lattices, and norm maps — objects of ALGEBRAIC lattice theory (the CRYSTALS-Kyber
sense). Every GEOMETRIC-crystallography reading is analogy-or-pun, and Kashiwara's representation-theory
"crystal" is a same-named stranger. "Crystal" is one metaphor well from which three unrelated fields
independently drew.*

---

## 5. Correction applied to `crystal_categories_to_components.md`

**Audit finding:** line 46 read "The TRACE crystal (AIR time-crystal) → provides the MATERIALIZED
execution…". The parenthetical "time-crystal" is the resolved MISNOMER of `time_crystal_direction.md`
(the physics term names SSB of time-translation; the trace *has* that symmetry). Corrected in place to
"temporal lattice / trace crystal (time-axis)" with a pointer to the audit. This is a label fix, not a
content retraction — every EXACT statement in that note stands. No other overclaim found in that note
(its "forbidden `C_{2^k}`" bullet was already corrected per `CORRECTION_only_math_certifies.md`; the
`D_{2^k}` "birefringent probe" is a tagged pedagogical dictionary entry, left as-is).

---

## 6. Source ledger (this session)

| claim | tag |
|---|---|
| Crystal basis `(L,B)` = `q→0` limit of `U_q(𝔤)`; Kashiwara operators combinatorialize the action; unique, tensor-stable | [VERIFIED source: nLab crystal+basis; Kashiwara "Fifty years" arXiv:1809.00586] |
| Name "crystal" = statistical-mechanics absolute-zero (`q=0`) crystallization metaphor; Drinfeld–Jimbo R-matrices, `q`=temperature | [VERIFIED source: nLab; Lusztig arXiv:2507.20816] |
| `q→0` (crystal) ≠ `q=ζ` root of unity (Lusztig small quantum group `u_ζ`, `E^ℓ=F^ℓ=0`, `K^{2ℓ}=1`) — different specializations | [VERIFIED source: Etingof–Semenyakin lectures; small-quantum-group refs] |
| Lusztig char-`p` bridge (Frobenius `u_ζ→U(𝔤)`, Kazhdan–Lusztig) lands on Lie algebras/weight lattices/rep categories, not RS codes/FFT | [VERIFIED source] |
| No crystal-basis source mentions finite fields, `ℤ/n`, DFT/NTT, or RS codes | [VERIFIED source: nLab] |
| Cyclic sieving (Reiner–Stanton–White): `C_n` on tableaux via promotion, counted by a `q`-analog at `n`-th roots of unity — a real crystal↔roots-of-unity meeting, but not our `μ_n`/`F_p` domain | [VERIFIED source: Wikipedia "Cyclic sieving"; Rhoades; Sagan survey] |
| 32 point groups / 230 space groups / restriction theorem (1,2,3,4,6-fold) / quasicrystals 5,8,10,12-fold by cut-and-project | [VERIFIED source, this session + `point_group_placement.md`] |
| `μ_n ≅ ℤ/n ≅ C_n`; antipode `−1` = 2-D inversion (even `n`) = centrosymmetry; mirror `x↦x^{-1}` gives `D_n` | [EXACT; corpus `point_group_placement.md`] |
| Restriction theorem does NOT bound `μ_n`'s algebraic order (`v₂(p−1)≥k`) — a pun | [MISNOMER-RISK; `CORRECTION_only_math_certifies.md`] |
| CODE as algebraic lattice: `ℤ[ζ_n]`, `R_n`; = CRYSTALS-Kyber power-of-2 cyclotomic rings; Kyber incomplete NTT = `f=2` | [EXACT; `pq_crystals_connections.md`, `general_crystal_theorems_G1-G4.md` G1(a)] |
| FOLD = function-field norm = decimation-in-time; `s=√p` RG fixed point; G1 = fixed set | [EXACT / GROUNDED-ANALOGY; G4, `broader_implications_symmetries.md`] |
| Glass = non-crystal; self-averaging failure = glassiness (`Var/E²↛0`), definitional | [GROUNDED-ANALOGY; `glass_reading_of_self_averaging.md`] |
| time crystal = MISNOMER for the trace (SSB vs symmetric); resolved to temporal lattice | [MISNOMER-RISK, resolved; `time_crystal_direction.md`, `time_crystal_engine_reading.md`] |
| two registers (physical point group / algebraic automorphism group) with opposite economics; never transfer a fact | [design principle; `group_per_function_two_registers.md`] |

*No files outside `notes/` touched. No experiments run (definitional + literature audit). One
in-place correction to `crystal_categories_to_components.md` (§5). Companions:
`point_group_placement.md`, `pq_crystals_connections.md`, `general_crystal_theorems_G1-G4.md`,
`glass_reading_of_self_averaging.md`, `time_crystal_direction.md`, `time_crystal_engine_reading.md`,
`group_per_function_two_registers.md`, `crystallic_computation_model.md`, `symmetry_class_computer.md`.*
