# The symmetry / tensor map (consolidated)

*2026-07-22, orchestrator. Consolidates symmetry_class_computer.md (the Neumann table),
beyond_silicon_and_the_algebraic_formula.md (the character formula), and tensor_framing.md
into ONE map: point group -> which response tensors survive -> which (device) functions that
licenses. HONEST SCOPE: this is NYE'S machinery (1957) + a function reading; it is well-posed
ONLY for TENSOR-MEDIATED (transducer) functions; COMPUTE/CERTIFY/general-STORE are NOT single
tensors and fall outside it. Appendix/sequel grade. Credit Nye 1957 + Beyond Silicon 2026.
Pun guard: this PHYSICAL response-tensor map is SEPARATE from our code/transform algebra
(NTT=Kronecker, MDS=perfect-tensor, proximity gaps) — the algebra we actually own.*

## The engine (one formula) [EXACT, Nye / representation theory]
For a response tensor whose components transform in the representation W of the point group
G, the number of INDEPENDENT components allowed by G is
        n_G(W) = (1/|G|) * sum_{R in G} chi_W(R)
= the dimension of the G-invariant subspace = the multiplicity of the trivial irrep in W.
G LICENSES the property  <=>  n_G(W) > 0.
Worked (hand-verified): piezoelectric rank-3, W = V (x) Sym^2 V, in C3v (3m, LiNbO3):
n = (1/6)[18 + 2*0 + 3*2] = 4 independent constants (matches Nye). Centrosymmetric => the
odd-rank polar characters cancel => n=0 (piezo forbidden).

## The tensor -> function dictionary (transducer functions only)
| Property (tensor)                | Rank/parity      | Licenses (device function)          |
|----------------------------------|------------------|-------------------------------------|
| polarization / pyroelectric p_i  | rank-1 polar     | SENSE change (pyro IR, edge-trigger)|
| piezoelectric d_ijk              | rank-3 polar     | TRANSDUCE, CLOCK (resonator), SAW   |
| electro-optic Pockels r_ijk      | rank-3 polar     | MODULATE / GATE (EO), light control |
| chi^(2) (SHG)                    | rank-3 polar     | frequency-double / nonlinear optics |
| photoelastic p_ijkl              | rank-4 polar     | ACOUSTO-OPTIC route (AO deflector)  |
| elastic c_ijkl / permittivity    | rank-4 / rank-2  | MOVE (acoustic / transport bus)     |
| gyration g_ij (optical activity) | rank-2 AXIAL     | ROUTE polarization (chiral rotator) |

## The map (function -> required tensor -> which classes license it) [Nye tables]
- SENSE (pyro): rank-1 polar survives only in the 10 POLAR classes (1,2,m,mm2,4,4mm,3,3m,6,6mm).
- TRANSDUCE/CLOCK (piezo), MODULATE (Pockels), SHG: rank-3 polar survives in 20 of the 21
  ACENTRIC classes (all non-centrosymmetric EXCEPT 432 — the audit checkpoint: n_{432}=0 by
  rep mismatch despite no inversion).
- ROUTE (gyration): rank-2 axial survives in the 15 gyrotropic classes; VANISHES in all 11
  centrosymmetric (Laue) classes.
- MOVE (elastic/transport, rank-4/rank-2 polar): survive in ALL 32 classes (even-rank polar).
So: centrosymmetric (Laue) classes are the ODD-DEAD hosts (transport yes, transduce/route
no); acentric classes light up transduction/modulation; polar classes add pyro/memory;
chiral classes add gyrotropic routing. This IS the crystallographic content of the machine
dictionary (crystal_categories_to_components.md), now with the exact licensing formula.

## What is OUTSIDE the map (honest) [the deflation]
- COMPUTE (logic/arithmetic) = BAND STRUCTURE + gate physics, NOT a single response tensor.
- CERTIFY = an ALGORITHM (arithmetization+IOP), not a tensor at all (and it is SOFTWARE on
  ordinary matter — the retracted "forbidden-class certifier" overclaim; see
  CORRECTION_only_math_certifies.md).
- general STORE = defect/domain configuration, band offsets — not a single tensor.
So the symmetry->function criterion (n_G(W)>0) is real ONLY for the transducer band of the
machine. The interesting computing functions are NOT tensor-mediated. The map is therefore a
consolidation of Nye for the I/O/transduce/route/clock organs, not a theory of computing.

## Status
- Novelty: the FORMULA and the symmetry->property tables are Nye 1957 (textbook, not ours).
  The only candidate-novel piece is the function-reading tabulation for TRANSDUCER functions,
  which for those functions is standard device engineering; no published
  "computing-function-by-point-group" table was found [OPEN: directed-search absence].
- Placement: Appendix B analogy ledger of the SEQUEL (the crystallic machine), credited.
  NOT the paper's contribution. The two mutual-exclusion remarks it supports
  (light-writable acentric vs certification-grade centric) are Neumann re-readings, not
  theorems.
