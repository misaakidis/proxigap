# Strominger–Vafa 1996 — deep-read note (user-supplied PDF)

A. Strominger & C. Vafa, "Microscopic Origin of the Bekenstein-Hawking
Entropy", hep-th/9601029v2 (15 Feb 1996), HUTP-96/A002, RU-96-01.
Read in full by the ORCHESTRATOR (12 pp). Context: R117 retired the
fetch request ("the kill is on our side; no detail of theirs repairs a
tautology on ours"); the user supplied the primary anyway. This note
records what the paper actually does, confirms R117's verdict with the
mechanism now named from the primary, and extracts one phenomenon-level
residue. Not banked.

## What the paper does (exact)

- ABSTRACT: "The Bekenstein-Hawking area-entropy relation S_BH = A/4 is
  derived for a class of five-dimensional extremal black holes in
  string theory by counting the degeneracy of BPS soliton bound
  states."
- THE MOTIVE (exact): "The laws of black hole dynamics could then be
  identified with — and not just be analogous to — the laws of
  thermodynamics."
- THE TWO SIDES, computed INDEPENDENTLY:
  (i) GEOMETRIC: the d=5 extremal Reissner–Nordström solution (their
  2.8–2.9), horizon area `Area = 8π√(Q_H Q_F²/2)` (2.10), hence
  `S_BH = 2π√(Q_H Q_F²/2)` (2.11 / 1.2).
  (ii) STATISTICAL: D-branes (p = 1,3,5) wrapped on S¹ × C for
  holomorphic cycles C of K3; the effective worldvolume theory is a
  sigma model on the symmetric product
  `M = (K3)^⊗(½Q_F²+1) / S_(½Q_F²+1)` (3.1); count via the ELLIPTIC
  GENUS with Cardy growth `d(n,c) ~ exp(2π√(nc/6))` (3.2) at
  `c = 6(½Q_F²+1)`, `n = Q_H` (3.3), giving
  `S_stat = 2π√(Q_H(½Q_F²+1))` (3.4 / 1.1).
- AGREEMENT: leading order for large charges (`Q_F² ≫ 1`), where the
  geometric side is reliable. Both `Q_H` and `½Q_F²` integers (their
  convention, footnote 4).
- THE LOAD-BEARING MECHANISM (exact): "The actual number of BPS states
  may depend on the moduli of K3, but the elliptic genus, which is the
  appropriate weighted sum (with ±1), is MODULI INDEPENDENT." Plus the
  interpolation: a state "at very weak coupling is described by
  p-branes wrapping supersymmetric K3 cycles, but at strong coupling
  transforms into a hole in spacetime!" — the count is done at weak
  coupling and survives to strong coupling because it is topological.
- Also present: the attractor behaviour before its name — the
  near-horizon Robinson–Bertotti geometry is "unaltered" as asymptotic
  moduli change, so (2.11) is dilaton-independent; N=4
  nonrenormalization protects the action's lowest terms; integrality
  of contributing L₀ eigenvalues forced by S¹ momentum quantization.

## What this changes about R117's verdict: NOTHING — and it names why

R117 declined the extremal parallel as a one-sided coincidence
(theorem there, tautology here) and retired this fetch. The primary
CONFIRMS that verdict and supplies the mechanism-level statement of
the asymmetry:

- SV is a theorem because there are TWO INDEPENDENTLY DEFINED
  quantities — a geometric entropy (area of a horizon in a metric
  theory) and a statistical count — connected by a PROTECTED
  interpolation (BPS/topological invariance across the coupling).
- The crystal has ONE side only: the statistical count. There is no
  metric, no horizon, no area functional — no second, independently
  defined quantity for the count to agree with. "S = A/4 for the
  crystal" is not false but EMPTY: nothing plays A.
- So the SV shape is exactly the shape the crystal CANNOT instantiate
  as a theorem-about-itself — consistent with R117, now
  primary-sourced.

## The phenomenon-level residue (the one keeper, NOT banked)

The paper's real engine is: **a deformation-invariant weighted count
(the elliptic genus) bridges two regimes that individually distort the
naive count.** Phenomenon: protected/index-like quantities survive
where raw counts do not. The crystal-native candidates for that role
already exist:

- the POWDER-AVERAGED diffraction quantities — Galois-invariant and
  RATIONAL (machine-checked rationality, Diffraction.lean #158):
  Galois invariance is our moduli-independence;
- the ORBIT/shell counts and the triple invariant — AGL-invariant
  bookkeeping (R106 Mackey);
- the weighted-sum-with-signs structure (elliptic genus's ±1) rhymes
  with the σ-parity/spinor-sector decomposition (R104; FERMIONS
  DISASSEMBLED).

Candidate question for a future round (flag only): is there a banked
quantity that is (a) invariant under every deformation the theory
admits (Galois + AGL + the ε-family where defined), and (b) still
sensitive to the sporadic sector? If yes it would be the crystal's
"index", and the SPECTRAL/CONIC wall predicts the interesting answer
is likely NO for spectral ones (the factor-49 blindness) — which would
itself be a sharp statement: THE CRYSTAL HAS NO PROTECTED INDEX THAT
SEES HARITH, i.e. no BPS shortcut to the prize. Either outcome is
content. Cross-reference: R111 (no compression shortcut), R94
(integrality floor), the R123 boson–fermion thread (determinantal
structure is where an index would live).

## Fences

- The R54/R117 fences hold: no export of SV's physics to our type; the
  parallel is phenomenon-level (protected counts), not mechanism.
- The paper's own validity fence: agreement is asymptotic (large
  charges); footnote 8 flags unknown large-c corrections — even the
  original is a leading-order statement.
