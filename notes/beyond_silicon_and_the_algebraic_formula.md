# Beyond Silicon, Neumann's algebraic formula, and where our symmetry->computing composition honestly sits

*2026-07-22, research agent (branch claude/autonomous-research-brainstorm-6uyjyw). Task: read
"Beyond Silicon" at source, extract its classification axes and check for any symmetry/point-group
axis; state the exact algebraic formula behind Nye's symmetry->property tables and verify it with a
worked example; assess the novelty of composing symmetry-class -> computing-function. Discipline
carried from `CORRECTION_only_math_certifies.md` and `what_do_we_contribute.md`: our contribution is
the soundness math (RS list-decoding / proximity gaps), NOT the crystal-property tensor; the
"Neumann-table-for-computing" is at most a plausibly-novel FRAMING composing two established maps,
Appendix/sequel grade. Tags: [VERIFIED source] / [EXACT] / [GROUNDED] / [OPEN] / [REFUTED].*

---

## VERDICT (front-loaded)

1. **What "Beyond Silicon" classifies by [VERIFIED source, arXiv:2604.09833].** Three primary axes
   that "mirror core abstractions in computer science": **(i) Signal Encoding = the Data Type**
   (analog-continuous / bistable-digital / event-driven-spiking); **(ii) Plasticity = the Memory
   Architecture** (read-only / externally-programmable / state-dependent-adaptive); **(iii) Temporal
   Dynamics = the Execution Model** (equilibrium-relaxation / dynamic-trajectory-dependent). One
   secondary axis: **dominant coupling carrier** (charge-and-electronics / waves-and-fields /
   mass-and-matter-transport). Substrates are surveyed (memristive, photonic, mechanical-metamaterial,
   microfluidic/iontronic, chemical/reaction-diffusion, DNA/molecular, biological, spintronic/
   superconducting). **It does NOT use crystallographic symmetry, point groups, space groups, crystal
   classes, Neumann's principle, or symmetry-constrained property tensors anywhere as an organizing
   axis** [VERIFIED source: full-text search for "symmetry / point group / tensor / crystal / Neumann"
   returns nothing organizing]. So a **symmetry / point-group axis is genuinely a different organizing
   principle** from Beyond Silicon's function/mechanism/data-type taxonomy — not subsumed by it.

2. **The algebraic formula behind Nye's symmetry->property tables (one line) [EXACT, VERIFIED].**
   The number of independent components of a rank-*r* property tensor allowed in point group *G*
   equals the **dimension of the *G*-invariant subspace** = the **multiplicity of the trivial
   representation** in the tensor representation *W*, given by the **character/projection formula**
   > **n = dim W^G = ⟨χ_triv, χ_W⟩ = (1/|G|) Σ_{R∈G} χ_W(R)**,
   where χ_W is the character of *R* acting on the tensor space. For a **general (unsymmetrized)
   polar** rank-*r* tensor W = V^⊗r and χ_W(R) = [χ_V(R)]^r, giving **n = (1/|G|) Σ_R [χ_V(R)]^r**;
   for tensors with intrinsic index symmetry (piezo, elastic) use the symmetrized-power character,
   and for **axial/pseudo**tensors multiply χ_V by det(R) per axial grade. **Worked example
   (verified by hand below): piezoelectric rank-3 in point group C3v (3m, LiNbO3) gives n = 4**,
   matching Nye's textbook count exactly.

3. **The composition to computing — honest novelty verdict: (b) novel-but-modest FRAMING, and
   well-posed ONLY on the tensor-mediated subset of functions.** The criterion "*G* enables function
   *F* iff the response tensor T_F that *F* requires has a nonzero *G*-invariant component
   (invariant-subspace dim > 0)" **is a real, well-posed criterion — but it is literally Neumann's
   principle / Nye applied to whatever tensor T_F is** [EXACT]. It is well-posed and non-trivial only
   for the **tensor-mediated computing functions** (transduce, clock, EO-modulate, acousto-optic
   route, pyro-sense, polarization-route) whose enabling response IS a single response tensor. It is
   **ill-posed / merely analogical for the non-tensor functions** (logic/COMPUTE, general STORE,
   CERTIFY): silicon computes by band structure and doping, not by a nonzero tensor; certification is
   an algorithm, not a response tensor [GROUNDED; this is the honest boundary]. The two ingredient
   maps are established — **Nye 1957** (symmetry->physical-property) and **Beyond Silicon 2026**
   (substrate->computing-role) — and a **systematic symmetry-class -> computing-function table was not
   found in the literature** [OPEN: absence-of-evidence from targeted searches, not a proof of
   novelty]. So the composition is a modest Appendix/sequel-grade bridge on the tensor-mediated
   functions, **not** a discovery of physics and **not** algebraic content we own.

4. **The algebraic content that IS ours is a different object entirely [EXACT] (the pun guard).**
   Our real formula-content is the **code/transform algebra**: the NTT as a Kronecker/tensor
   factorization of the cyclic group algebra; **MDS = perfect-tensor** (our RS codes build the perfect
   tensors of holographic codes); and the **proximity-gap / worst-case list-decoding bounds** past
   Johnson. Nye's physical-response tensor (stress->charge) and our algebraic code tensors share only
   the *word* "tensor"; fusing them is the same pun class as the retracted spatial/algebraic "2^k"
   confusion. **Keep Nye's physical formula and our soundness algebra strictly separated.**

---

## 1. Beyond Silicon at source (Direction 1) [VERIFIED source: arXiv:2604.09833]

**Paper.** Fischer, Ay, Landsiedel, Mohammadi, Otte, Renner, Rußwinkel, *"Beyond Silicon: Materials,
Mechanisms, and Methods for Physical Neural Computing"* (arXiv:2604.09833, April 2026; also IEEE
Xplore doc 11513224). A survey of **physical neural computation** — realizing neural inference and
adaptation directly in matter.

**Exact classification axes.** The paper's stated goal is to give "principled ways to compare
platforms" via axes that "mirror core abstractions in computer science." Verbatim structure:

| Axis | Name given | Categories |
|---|---|---|
| Primary 1 | **Signal Encoding — "the Data Type"** | analog continuous variables (concentration, pressure, strain) · bistable digital · event-driven / spiking |
| Primary 2 | **Plasticity — "the Memory Architecture"** | read-only · programmable-external · state-dependent adaptive |
| Primary 3 | **Temporal Dynamics — "the Execution Model"** | equilibrium-relaxation · dynamic trajectory-dependent |
| Secondary | **Dominant coupling carrier** | charge & electronics · waves & fields · mass & matter transport |
| Constraints | engineering constraints | scalability · precision · programmability · I/O-interfacing overhead |
| Evaluation | first-order benchmarking scheme | standardized static/dynamic tasks · "physically interpretable performance dimensions" |

Substrate families reviewed: memristive/resistive & ferroelectric in-memory electronics; photonic;
mechanical metamaterials; microfluidic / iontronic (nanofluidic); chemical / reaction-diffusion; DNA
strand-displacement / molecular; synthetic biological; spintronic / superconducting. Headline finding:
"no single substrate dominates … physical neural systems occupy complementary operating regimes."

**Symmetry axis? NO [VERIFIED source].** Full-text search of the HTML (arxiv.org/html/2604.09833v1)
for "symmetry", "point group", "space group", "crystal", "tensor", "Neumann" returns **no organizing
use**. The taxonomy is functional (data-type / memory / execution) and mechanism-based (coupling
carrier), never crystallographic. Beyond Silicon's carrier axis (charge / waves / mass) is the closest
thing to a physical-mechanism axis, and it is orthogonal to point-group symmetry: e.g. both a
piezoelectric (acentric) and a paraelectric (centric) crystal are "charge/waves" substrates, so the
carrier axis does not resolve the symmetry class.

**Consequence for us.** A symmetry / point-group organizing axis is **not subsumed** by Beyond
Silicon — it is a *different* organizing principle. That keeps our "organize computing substrates by
symmetry class" framing genuinely distinct from the established substrate taxonomy (consistent with
`what_do_we_contribute.md` §Prior-art item 2). It does **not** make it a *result* — it makes the
composition a candidate framing (Direction 3).

---

## 2. The algebraic formula behind symmetry -> property (Direction 2) [EXACT, VERIFIED]

### 2.1 Statement (Neumann's principle formalized)

Neumann's principle: a physical property must be **invariant under every symmetry operation of the
material's point group** [VERIFIED source: standard; Neumann.jl / Fiveable / device-physics refs].
Formally, a property is a tensor **T** of rank *r* living in a representation space *W* of *G*; the
principle demands

> **T = ρ_W(R) · T for every R ∈ G**, i.e. T ∈ W^G (the *G*-invariant subspace).

The **number of independent components** of the allowed tensor is therefore

> **n = dim W^G.**

By the standard representation-theory identity (Fulton–Harris; averaging/projection operator
P = (1/|G|) Σ_R ρ_W(R) projects onto W^G, and dim W^G = tr P):

> **n = dim W^G = ⟨χ_triv, χ_W⟩ = (1/|G|) Σ_{R∈G} χ_W(R)**  … (the character/projection formula) [EXACT]

because the multiplicity of the trivial irrep in *W* equals the character inner product with χ_triv≡1.
This is the exact algebraic engine of "which properties a symmetry class allows": a property is
**allowed iff n > 0**, and n is its count of free constants.

### 2.2 The tensor character to plug in

- **General (unsymmetrized) polar rank-*r* tensor:** W = V^⊗r where V is the 3D polar-vector rep, so
  χ_W(R) = [χ_V(R)]^r and **n = (1/|G|) Σ_R [χ_V(R)]^r** (the form named in the task).
- **Vector-rep characters [EXACT]:** proper rotation by θ: χ_V = 1 + 2cosθ; inversion i: χ_V = −3;
  mirror σ: χ_V = +1; improper rotation S_θ: χ_V = −1 + 2cosθ.
- **Intrinsic index symmetry** (piezoelectric d_ijk symmetric in the last two indices; elastic
  c_ijkl): replace V^⊗r by the appropriately symmetrized power and use its character (e.g. piezo lives
  in V ⊗ Sym²V, with χ_{Sym²V}(R) = ½([χ_V(R)]² + χ_V(R²))). This is why the bare [χ_V]^r form is a
  *special case*, not the whole story.
- **Axial / pseudotensors** (gyration g_ij, magnetoelectric α_ij): multiply χ_V by det(R) for each
  axial grade — this is exactly why they carry an extra det(R)=−1 under inversion and vanish in all 11
  centrosymmetric Laue classes (the correction already logged in `symmetry_class_computer.md` §7 #1).

### 2.3 Worked example — piezoelectric rank-3 in C3v (3m), the LiNbO3 class [VERIFIED by hand]

Piezoelectric tensor: W = V ⊗ Sym²V (rank 3, symmetric in the strain indices), dim = 3·6 = 18.
Group C3v (3m) = {E, 2C3, 3σv}, |G| = 6. Compute the three needed characters class by class:

| R | χ_V(R) | χ_V(R²) | χ_{Sym²V}=½(χ_V²+χ_V(R²)) | χ_W = χ_V·χ_{Sym²V} |
|---|---|---|---|---|
| E | 3 | 3 | ½(9+3)=6 | 3·6 = 18 |
| C3 (120°) | 0 | 0 | ½(0+0)=0 | 0·0 = 0 |
| σv | 1 | 3 | ½(1+3)=2 | 1·2 = 2 |

Sum over **all** group elements (E once, C3 twice, σv three times):

> **n = (1/6)[ 18 + 2·0 + 3·2 ] = 24/6 = 4.** [EXACT]

So C3v allows **4 independent piezoelectric constants** — Nye's textbook value for 3m (d15, d22, d31,
d33; LiNbO3/LiTaO3). Sanity checks with the same formula, both matching Nye [VERIFIED by hand]:
- **C1 (triclinic, |G|=1):** n = χ_W(E) = 18 (all 18 constants free).
- **Ci (−1, centrosymmetric, |G|=2):** χ_V(i)=−3 ⇒ χ_W(i) = (−3)·6 = −18 ⇒ n = ½(18−18) = **0**
  (centrosymmetric ⇒ no piezoelectricity — the odd-rank-polar selection rule, derived from the
  formula rather than asserted).

This is the whole "symmetry -> which properties" map in one equation: run n = (1/|G|)Σχ_W over each
of the 32 point groups for each response tensor, and you regenerate Nye's tables and the International
Tables ch. 10 property-tensor forms. Computational implementations exist (e.g. **Neumann.jl**, a
"stabilizer-subgroup computation over the 32 crystallographic point groups" giving the allowed
components for any tensor order) [VERIFIED source]. **We contribute nothing here — this is 65-year-old
textbook material (Nye 1957) with textbook representation theory underneath.**

---

## 3. The composition to computing — honest novelty assessment (Direction 3)

### 3.1 Is the criterion well-posed?

Proposed criterion: *"Symmetry class G enables computing function F iff the response tensor T_F that F
requires has a nonzero G-invariant component, i.e. dim W_F^G > 0."*

**Well-posed? Yes — conditionally, and then it is just Nye.** The moment you commit to a dictionary
**F ↦ T_F** (function → the response tensor that mechanizes it), the criterion "dim W_F^G > 0" is
*exactly* the n>0 test of §2 applied to W_F. So the criterion is real and well-posed **for every F
that is genuinely mechanized by a single response tensor** [EXACT]:

| Computing function F | Required response tensor T_F | Enabled iff (Nye criterion) |
|---|---|---|
| Piezo transducer / MHz clock | rank-3 d_ijk (V⊗Sym²V) | acentric with d in W^G (20 of 21 acentric classes; **not** 432) |
| EO / Pockels gate (modulate) | rank-3 r_ijk | same odd-rank-polar selection rule as d |
| Pyroelectric sense (change-detector) | rank-1 p_i (polar vector) | the 10 polar classes only |
| Acousto-optic route | rank-4 photoelastic p_ijkl | survives broadly (even-rank polar) |
| Optical-activity / polarization route | rank-2 **axial** g_ij | 15 gyrotropic acentric classes (det(R) factor) |

For this **tensor-mediated subset**, the composition is a correct, algebraic, and (as a *systematic
table*) apparently unpublished framing. That is the defensible candidate.

**Ill-posed / merely analogical for the rest [GROUNDED — the honest limit].** Several headline
computing functions are **not** characterized by a single required response tensor:
- **COMPUTE / logic** (silicon O_h): switching comes from band gap, doping, and device geometry, not
  from "tensor X is nonzero." The centrosymmetry of Si is *incidental* (it happens to kill stray
  odd-rank responses) rather than *the mechanism of computing*. So "G enables COMPUTE iff …" has no
  well-defined T_F.
- **CERTIFY** (soundness): an *algorithm* (arithmetization + IOP), not a material response tensor —
  runs on ordinary silicon (`CORRECTION_only_math_certifies.md`). No T_F exists; the "certify block"
  is explicitly a tagged analogy, not a symmetry criterion.
- **STORE (general):** phase-change, floating-gate, and tunnel-barrier memories are not single-tensor-
  gated (GST is order-presence; MgO is band-symmetry selection, not a property tensor).

So the criterion is **well-posed on the transduction / optics / electromechanics blocks and ill-posed
on the compute / certify / general-store blocks.** The Neumann-table draft (`symmetry_class_computer.md`)
is therefore *algebraically exact where it rides on a response tensor* and *analogy-only elsewhere* —
which is precisely how that note is already tagged after its correction pass. Stating this split is the
main honest contribution of this assessment.

### 3.2 Has anyone published the symmetry -> computing-capability algebraic map? [OPEN]

Targeted searches (2026-07-22) found: the symmetry->property half everywhere (Nye; International
Tables; Neumann.jl; "Canonical Reduction of Tensors and the Physical Properties of Condensed Matter",
arXiv:1901.02339); symmetry used to *design* NLO / ferroelectric / multiferroic devices (arXiv:2105.12890
multipole classification in magnetic point groups); and the substrate->computing-role taxonomies
(Beyond Silicon; reservoir-computing-in-materio; Stepney–Horsman "when does a substrate compute?").
**No systematic "computing-function-by-point-group" table, and no explicit "symmetry class ->
computing-capability" algebraic criterion, surfaced** [OPEN — absence of evidence from directed
search, not a proof of novelty; a proper prior-art pass is still owed before any claim].

### 3.3 Verdict: (a) already done / (b) novel-but-modest / (c) ill-posed?

**(b), scoped.** Not (a): the *systematic* composition was not found published. Not globally (c): on
the tensor-mediated functions it is perfectly well-posed. But it is **modest and bounded**:
- The **algebraic engine is entirely Nye's** (§2) — we own none of it.
- The only candidate-novel piece is the **dictionary F ↦ T_F plus the tabulation**, and for the
  transduction/optics functions that dictionary is **textbook device engineering** (piezo clocks,
  pyro sensors, EO modulators, AO cells) — the pairing is decades old even if the *symmetry-class-
  indexed table* of it was not previously written down.
- It is **ill-posed exactly where it would be most striking** (compute, certify), so it cannot be
  advertised as a complete "periodic table of computing."

Net: an **Appendix/sequel-grade organizing synthesis** — "compose Nye's symmetry->property map with a
substrate->computing-role map, restricted to tensor-mediated functions" — credited fully to Nye 1957
and Beyond Silicon 2026, presented as framing, never as physics or as a theorem, and never as
algebraic content we own. This matches and does not upgrade `what_do_we_contribute.md`'s "PLAUSIBLE-
NOVEL as a synthesis, Appendix/sequel grade."

---

## 4. The pun guard — the algebra that IS ours vs Nye's (Direction 4) [EXACT]

Two tensor formulas must never be fused (same error class as the retracted spatial/algebraic "2^k"
pun, `CORRECTION_only_math_certifies.md`; and the tensor-level audit, `tensor_framing.md`):

| | Physical (Nye) — **NOT ours** | Algebraic (our soundness math) — **ours** |
|---|---|---|
| Object | response tensor T (stress→charge, etc.) | code/transform tensors over F_p |
| Formula | **n = (1/|G|) Σ_R χ_W(R)** (invariant-subspace count) | NTT = Kronecker/tensor factorization of the cyclic group algebra; **MDS = perfect tensor** (RS→AME→HaPPY); proximity-gap / worst-case list-decoding bounds past Johnson (Λ_max, the melting curve) |
| Constraint | point-group invariance (Neumann) | correlated-agreement / MCA soundness; cyclotomic vanishing-sum rigidity |
| Status | textbook (1957), analogy ledger | the paper's genuine theorem-content (`what_do_we_contribute.md`) |
| Shared | only the *word* "tensor" | only the *word* "tensor" |

The strongest *citable* tensor thread that is genuinely ours remains **MDS = perfect-tensor** (one
sentence + Appendix-B paragraph), which is an algebraic/code statement, not a crystal-property one.
Nye's n=(1/|G|)Σχ formula is the engine of the *analogy* (the Neumann table), never of the result.

---

## Source ledger

| Claim | Tag |
|---|---|
| Beyond Silicon = arXiv:2604.09833, Fischer et al.; axes: Data Type (signal encoding), Memory Architecture (plasticity), Execution Model (temporal dynamics); secondary axis dominant coupling carrier (charge/waves/mass) | [VERIFIED source: arxiv.org/abs/2604.09833, arxiv.org/html/2604.09833v1] |
| Beyond Silicon uses NO crystallographic symmetry / point group / space group / crystal / tensor / Neumann axis | [VERIFIED source: full-text search returns no organizing use] |
| Neumann's principle = property tensor invariant under all R∈G (T = ρ(R)T), property lives in W^G | [VERIFIED source: Neumann.jl; Fiveable math-crystallography; device-physics refs] |
| n = dim W^G = ⟨χ_triv,χ_W⟩ = (1/|G|) Σ_R χ_W(R); multiplicity of trivial irrep = character inner product; projection operator P=(1/|G|)Σρ(R) | [EXACT: standard rep theory, Fulton–Harris; corroborated by search hits (Meckes notes; Cambridge II rep-theory)] |
| χ_V: proper rot 1+2cosθ; inversion −3; mirror +1; improper −1+2cosθ | [EXACT, textbook] |
| Piezoelectric (V⊗Sym²V) count for C3v (3m) = 4; C1 = 18; Ci = 0 | [VERIFIED by hand this session; matches Nye's tables] |
| Nye (1957) "Physical Properties of Crystals" + International Tables ch. 10 = the canonical symmetry->property tabulation | [GROUNDED, corpus: what_do_we_contribute.md; standard] |
| Neumann.jl = computational Neumann-principle engine over the 32 point groups; arXiv:1901.02339 canonical tensor reduction | [VERIFIED source] |
| No published "computing-function-by-point-group" table / "symmetry->computing-capability" algebraic criterion found | [OPEN: directed-search absence of evidence, not proof] |
| Criterion "G enables F iff dim W_F^G > 0" well-posed only for tensor-mediated F; ill-posed for COMPUTE/CERTIFY/general-STORE | [GROUNDED: mechanism analysis; consistent with symmetry_class_computer.md §4 + CORRECTION note] |
| Our algebraic content = NTT Kronecker factorization / MDS=perfect-tensor / proximity-gap bounds, NOT the crystal-property tensor | [EXACT, corpus: tensor_framing.md, what_do_we_contribute.md] |
