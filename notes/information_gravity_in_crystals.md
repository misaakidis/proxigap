# What is (information) gravity in crystals?

*2026-07-23, machine-algebra thread. Answers the user's question. Citation pass by a
verification agent: every reference below returned CONFIRMED against journal/arXiv/
InspireHEP records (one naming finding, §4). Tags as usual. Scope: sequel/Appendix-B
analogy-ledger material; nothing here touches the paper's soundness math.*

## 0. One-paragraph answer

"Gravity in crystals" has one LITERAL, seventy-year-old sense and one code-theoretic
sense, plus hard fences for our own classical crystals. Literal sense [VERIFIED lit]: a
crystal with defects IS a curved space — the geometric theory of defects identifies a
continuous distribution of dislocations and disclinations with a Riemann–Cartan geometry
(dislocations = torsion, disclinations = curvature), formally equivalent to
three-dimensional gravity with torsion. Since our machine dictionary reads stored
information as physical defects (a write is defect creation), stored information in a
real crystal literally sources geometry: memory curves the medium, and the elastic
Peach–Koehler force between defects is the "gravitational" interaction between stored
bits. Code-theoretic sense [VERIFIED lit]: in holographic codes geometry IS entanglement
(Ryu–Takayanagi as exact min-cut), Einstein's equations follow from the first law of
entanglement, and a BLACK HOLE is literally a high-rate region — the HaPPY construction
removes central tensors so the freed legs become horizon microstates; information
density is the mass. For OUR classical μ_n crystals: almost everything gravitational is
NO-BRIDGE (the melting curve is thermodynamics, not gravity; the wedge/ghost retraction
stands); the one honest crumb is that MDS = min-cut saturation, which is exactly why our
codes are the perfect tensors.

## 1. G-I, the literal sense: defects source geometry [VERIFIED lit]

- Founding: Kondo, Proc. 2nd Japan Nat. Congress Appl. Mech. (1952) 41–47;
  Bilby–Bullough–Smith, Proc. R. Soc. Lond. A 231 (1955) 263–273 (non-Riemannian
  geometry of continuous dislocation distributions).
- The dictionary: **dislocation density = TORSION** (the Burgers vector is the
  translational holonomy — the closure failure of a circuit — equal to the surface
  integral of torsion; and it is valued in the translation lattice T, the same group our
  memory-addressing row maps to); **disclination density = CURVATURE** (rotational
  holonomy, valued in the point-group directions). Kleinert, *Gauge Fields in Condensed
  Matter*, Vol. II (World Scientific, 1989).
- The gravity identification: Katanaev & Volovich, "Theory of defects in solids and
  three-dimensional gravity," Ann. Phys. 216 (1992) 1–28 — elasticity with defects ≅ 3D
  Riemann–Cartan gravity (curvature + torsion action).
- The force: Peach & Koehler, Phys. Rev. 80 (1950) 436–439 — the elastic force a stress
  field exerts on a dislocation; defect–defect interactions are the crystal's
  "gravitational" two-body law.

Composition with our dictionary [FRAMING, tagged]: hologram_memory_or_processor.md §2
level 2 reads stored information as physical defects (the write is the dissipative
defect-creation step). Composing with G-I: **in a real crystal, stored information
gravitates** — each written bit carries an elastic field, bits attract/repel via
Peach–Koehler, and dense storage warps the lattice geometry (curvature + torsion sourced
by the defect/information density). This is the one sense in which "information gravity
in crystals" is literally true physics rather than metaphor. It is Appendix/sequel
material for the machine frame, credited to Kondo→Katanaev–Volovich, never claimed as
ours.

## 2. G-II, the code-theoretic sense: geometry from entanglement; black hole = high rate
[VERIFIED lit]

- Statics: Ryu & Takayanagi, PRL 96, 181602 (2006): S(A) = Area(γ_A)/4G. In tensor
  networks this becomes exact combinatorics: discrete RT = min-cut through the tiling in
  HaPPY (JHEP 06 (2015) 149); min-cut exactly at large bond dimension in random tensor
  networks (Hayden–Nezami–Qi–Thomas–Walter–Yang, JHEP 11 (2016) 009). Also Swingle,
  PRD 86, 065007 (2012): MERA ≅ discrete AdS. Geometry = entanglement pattern; distance
  is made of cut bonds.
- Dynamics: Jacobson, PRL 75 (1995) 1260 (Einstein equation as an equation of state from
  δQ = T dS on local horizons); Van Raamsdonk, GRG 42 (2010) 2323 (spacetime
  connectivity from entanglement); Faulkner–Guica–Hartman–Myers–Van Raamsdonk, JHEP 03
  (2014) 051 (linearized Einstein equations FROM the first law of entanglement).
  Verlinde's entropic gravity (JHEP 04 (2011) 029) belongs to this cluster but is
  CONTESTED (Kobakhidze PRD 83, 021502 (2011) neutron-bound-state critique; rebuttals
  exist; open) — cite only with the caveat.
- **Black holes in codes** — the part that answers "what is mass": HaPPY §6 models a
  black hole by REMOVING the central tensor(s); the freed legs become horizon
  microstate degrees of freedom (≈ 4.9 bits for one removed pentagon), and removing more
  layers grows the entropy in proportion to the horizon area (Bekenstein–Hawking
  scaling in the toy model). Steinberg et al. (arXiv:2504.10386) use the SAME move as
  their finite-rate "black hole" deformation — removing bulk tensors to pack more
  logical qubits. So in the holographic-code literature, **a black hole is a
  maximal-information-density (high-rate) region, and "mass" is bulk logical content**;
  its presence deforms the min-cut geometry around it. The area law is the statement
  rate ≤ boundary cut; a black hole saturates what protection allows. One line worth
  keeping [ANALOGY]: a black hole is what you get when you trade protection for
  capacity.

## 3. G-III, our classical μ_n crystals: the fences [mostly NO-BRIDGE]

- The melting curve is THERMODYNAMICS (condensate/gas two-fluid, temperature, entropy),
  not gravity. Do not rebrand the phase boundary gravitationally.
- The wedge/ghost retraction STANDS (ads_cft_connection.md; c311c92): the entanglement
  wedge is an ERASURE notion; mapping list decoding past Johnson to "inside the
  horizon/beyond the wedge" is the retracted category slip. No resurrection via gravity
  vocabulary.
- RT ↔ Λ_max remains [NUMEROLOGY] (min-cut entropy vs Hamming-ball list size — different
  quantities).
- The one honest crumb [EXACT, already ratified in the bridge addendum]: MDS = min-cut
  saturation — our codes saturate the cut bound, which is exactly the perfect-tensor
  property; in G-II language our crystals are the maximally taut, FLAT patches from
  which holographic geometry is tiled. Flat is the honest gravitational statement about
  our codes: they are the vacuum blocks, not the black holes. (The black-hole/high-rate
  move — trading protection for capacity — is the OPPOSITE of what a proximity gap
  wants.)
- If the sequel wants a gravity panel: route it through G-I (physical, literal,
  credited) and G-II (code-side, credited), composed with our dictionary under FRAMING
  tags. Never through the soundness math.

## 4. Naming [agent-verified scan]

- "Information gravity" is UNCLAIMED as a technical physics term — no established theory
  carries the exact phrase. Nearby brands to fence against: **entropic gravity**
  (Verlinde), **data gravity** (McCrory, IT-industry metaphor, datagravitas.com 2010 —
  data "attracts" compute; no physics), **Fisher-information/EPI gravity** (Frieden,
  *Physics from Fisher Information*, CUP 1998; contested), **entropic dynamics**
  (Caticha, e.g. arXiv:1512.09076).
- Recommendation: do NOT coin "information gravity". The terminology policy allows
  exactly one coinage (arithmetic self-averaging) and this would be a second. Use the
  established names: "geometric theory of defects" for G-I, "emergent gravity from
  entanglement / RT min-cut" for G-II. If the sequel ever needs a section title, a
  descriptive one ("stored information sources geometry") beats a coinage.

## 5. For the paper: nothing

No sentence of the paper changes. This note is sequel/Appendix-B ledger material and an
answer of record to the user's question.
