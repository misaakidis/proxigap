/-
# Proxigap.Domain — the smooth-domain list-decoding formalization

Aggregator.  The dependency order is the mathematical order.

**Analysis quarantine (invariant, lint-checked).**  Six modules under `Domain/`
mention `ℂ`: `Crystal` (`complexSmooth`, for char-`0` arguments), `Moment` and
`Weyl` (Plancherel / large deviations over `AddChar _ ℂ`), `NormBound` (the
archimedean norm bound), `Uncertainty` (the Donoho–Stark transform), and
`PAdicChar` (the additive character of `ℚ_p`, valued in `Circle ⊂ ℂ`).
`NormBound` satisfies the strong form the others do not — every theorem on its
`INTERFACE:` line has a `ℂ`-free *statement*, so `PhasePlane` consumes the bound
while staying `ℕ`-only.  `SelfDual` deliberately does **not** join the list: it
proves the self-duality condition over an arbitrary field, and only the unitary
normalization (dividing by `√n`) would need `ℂ`.  Adding a module to the list is
a deliberate edit to the allowlist in `corpus/lint_analysis_quarantine.py`; run
it with `python3 corpus/lint_analysis_quarantine.py`.


```text
    Basic        the domain definition — μ_n, E_w, Λ_max, blocks, PTE pairs
      │
      ├── Vanishing   p_r(g^j μ_d) = 0 for d ∤ r; full blocks are invisible
      │     ├── Duality      Λ_max(m,w) = Λ_max(n−m,w)                [MILE.DUALITY]
      │     ├── Crystal      PTE ⟹ coset union: the CONVERSE of Ew_union_blocks (char 0)  [ROUTES C1]
      │     │     └── ForcedSupport  R282: ord | 2^k ⟺ p ≡ ±1 mod 2^{v−k}, and the norm floor p^f ≤ B  [R282-LEAN]
      │     ├── PTE          collisions ⟺ PTE pairs; the floor; BCH   [MILE.PTE]
      │     │     └── Defect  defect rigidity: |M △ M'| ≥ 2q+2 — and it HOLDS AT char p  [UMIN.NOGO.COSET.CLASS]
      │     │           └── ClassCeiling  the 𝔊_E ceiling: fibre ∩ class ≤ C(u−1, m/E), at char p  [UMIN.NOGO.COSET.CLASS]
      │     └── Condensate   C(B,t) ≤ Λ_max; exponential near capacity [CAP.FALSE]
      │           └── Elimination   E_w injective on small sets        [IT.INJECTIVITY]
      │                 ├── Averaging  t-block elimination, all t        [G-AVERAGING]
      │                 └── Targets  the open problems as Props
      │                       └── Sandwich  Λ_max ≤ 2^B·Ψ — the seed sandwich   [G-SANDWICH]
      ├── Capacity    ¬ListBoundHolds above 1−ρ — the NEGATIVE half   [the prize]
      │     └── Threshold  the PRIZE target repaired: it exists, is unique, is bracketed
      │     └── MCA   the OTHER challenge: counting cap + spike attack  [G-MCA]
      │           └── MCAGrid  the grid repair on the MCA side    [G-TRANSCRIPTION]
      ├── Tower       KKH C.6/C.7 in general; a ceiling INSIDE the window  [G-WORSTCASE]
      │     └── Descent  the DIVISOR LATTICE: lists monotone along x ↦ x^d  [DESCENT.DIVISOR.MONOTONE]
      │           ├── RungTwo  the rung-2 certificate checker: a syzygy IS a violation  [ROUTES R2.9]
      │           │     └── RungTwoComplete  R2.10's complete space: violation ⟹ share witness; μ₁₆ positive theorem  [ROUTES R2.10]
      │           │           └── RungTwoRefute  the s≥1 backward is SOUND: the 540 are real; the prize-scale syzygy  [RUNG2.FALSE.PRIZE.SCALE]
      │           └── Fold  the PROJECTION face of the same map: even/odd, and the factor 2  [MCA.LINEKERNEL.ONLY.ROUTE]
      │                 ├── FoldGammaInjective  R266: for every γ ≠ 0 the fold is INJECTIVE on configurations; the census is a point mass at γ = 0  [R266-LEAN]
      │                 └── FoldCoupling  R1's keystone as a Prop; the induction CLOSES given it; coupling = crystallinity  [R1]
      ├── BlockPacking  packing on any sub-arena, and why blocks lose      [G-CAPREACH]
      ├── Terwilliger  the BASE-POINTED frame: sphere profile, two facets  [G-TERWILLIGER]
      │     └── Coupling  the facet that COUPLES spheres, and its no-go   [G-TERWILLIGER]
      │           └── Cocycle  transitivity: real for Z, VACUOUS for the bound  [G-TERWILLIGER]
      │                 ├── QuantizedMoment  the second moment cannot see block quantization: deficit 32 − 1/512  [NOGLASS.DEFICIT.THIRTYTWO]
      │                 └── Extremal  the SIMPLEX: a saturating list covers evenly  [G-TERWILLIGER]
      │                       └── Embedding  Hamming IS Euclidean; the whole PSD family  [G-TERWILLIGER]
      │                             └── Occupancy  PAST JOHNSON on lines: a LINEAR hypothesis  [G-TERWILLIGER]
      │                                   └── Concentration  and h is NOT boundable: the ghost 1−X^j  [G-TERWILLIGER]
      │                                         └── Thin  BEATING IT: one factor per dimension  [G-TERWILLIGER]
      │                                               └── Depth  d + z ≤ k, sharp — and it gives back packing  [G-TERWILLIGER]
      │                                                     └── Triple  the THIRD moment: where the manifold splits  [G-TERWILLIGER]
      │                                                           └── Variance  the TWO contractions of one tensor  [G-TERWILLIGER]
      ├── FirstMoment  the w=0 Fourier term: a refutation with no construction [G-FOURIER]
      │     └── Delsarte  the LP test function, character-free — and its floor  [G-FOURIER]
      │
      ├── Rescale     every theorem transfers from μ_n to any COSET a·μ_n   [G-SMOOTH]
      └── DeltaStar   THE COMPOSITION: every constraint on δ*_C in one bracket
            ├── Lower  Johnson as the real lower end, and why the budget cannot move it
            └── Ladder  the ST20 rungs, and why L=2 is FALSE at small q   [G-LADDER]
                  └── GDCeiling  gd ≤ 127: the ST20 ladder fails at rung 128 (and 127)  [R2.MDS128.ONE.RUNG]
      ├── Interleave  the `m` in the list challenge is FREE — Thm 4.7's analogue
      │     └── Coset  and so is the `∀ f`: only an information set's kernel matters
      │           └── Isodual  RS^⊥ = x·RS[n−k] and RS^{⊥'} = x^{n/2}·RS: both isodualities, the m = n/4 squeeze, DFT⁴ = n², and the 4.83-bit sliver in [4,5]  [DEEP Law 3]
      │                 └── FoldRecursion  the transfer machine; the occupancy-1 window; no crystal at the prize radius  [R10.SPARSE.REGIME.EIGHTH]
      │                       └── HistogramStability  superintegrability: the fibre histogram is char-0-determined for all large p  [PAIRSEP.CERTIFICATE.THM]
      │                       └── Stationary  the crystal IS the fixed locus of the rotation on syndrome space
      │                       └── Anchored  R12's move classification: rigidity ⟹ Λ_max ≤ C(127,64) < the budget
      │                       └── Locality  R14.1: Σ_x D(M,x) = 2t·Λ(M) — the degeneracy that retires concentration
      │                       └── Weil  completing the square on ℤ/N + the 2-power Gauss sum in closed form
      │                       ├── RigidityBridge  p ∤ pairSep on a row ⟹ rigidity ⟹ below the budget  [R15]
      │                       ├── Rigidity15  Galois equivariance: the band's orbit IS the block complement  [R15/R16]
      │                       ├── Multiplicity15  p^m | N(x_1) via ℤ/p^m: R15.3's Galois multiplicity, proved
      │                       ├── StoneVonNeumann  clock-shift pairs: dim = n and uniqueness, from the relations
      │                       │     └── DoubleCommutant  Weyl words AⁱBʲ basis End; ⟨A,B⟩ = End (Born chain)
      │                       │     └── Stabilizer  the crystal comb IS a stabilizer state; abelianness = D·B = n
      │                       ├── Metaplectic  the S/T convention pinned: c·I and c·J are incompatible
      │                       ├── Commutant  harith's sufficient condition as a Prop + implication skeleton
      │                       ├── PhasePlane  R22's beyond-Johnson point: parameters clean, TWO links missing
      │                       └── NormBound  |sepRes| = prod of |f(u)| over C -- BREAK 1's algebraic half [only C import]
      │           └── ClusterBound  R3's cluster half: 0 or ≥|F|/n, never poly(n)  [MCA.LINEKERNEL.ONLY.ROUTE]
      │                 └── Shortened  R3's u-ladder: the route survives only at u = 0, where it is free  [MCA.REDUCES.TO.SHORTENED.LIST]
      │                       └── SubJohnson  Johnson supplies L̄ on Z(f₂): an UNCONDITIONAL mcaBadFrac bound  [MCA.REDUCES.TO.SHORTENED.LIST]
      ├── Energy      the census identity and the ℓ² / ℓ^∞ gap         [GAP.SA.TO.C1]
      │     └── SABarrier  Λ_max(m,m−1) ≤ n free, so the ℓ² route is redundant
      ├── Locator     a fibre is a coset of RS_k in locator space       [THE_MECHANISM]
      ├── Weyl        the census IS the Fourier object; Plancherel      [G-WEYL]
      │     └── Moment  the exact second moment; large values           [G-BOUNDS]
      └── Dictionary  the fibre IS an RS list -- one direction only      [G-DICT]
            └── WorstCase   the packing bound on the ACTUAL list size    [G-WORSTCASE]
```

Start at `Proxigap/Domain/Basic.lean`; `Proxigap/Domain/Targets.lean` is where
the open problems live.  See `Proxigap/Domain/README.md` for the claim-by-claim
map onto `corpus/ledger.json`.

## Axiom scope

Every theorem in **this directory** is on the standard axioms
`[propext, Classical.choice, Quot.sound]` — no `native_decide`, hence no
dependence on `Lean.ofReduceBool`.  The per-module docstrings say so, and they
mean this directory only.  **Elsewhere in the repository** `native_decide` is
used in proofs, in exactly three modules — `Proxigap/Cartography.lean`,
`Proxigap/Instances/F97.lean`, `Proxigap/Instances/KoalaBear.lean` — and the last
two are reachable from the root `Proxigap` import, so theorems there do depend on
`ofReduceBool`.  A repository-wide "no `native_decide`" claim would be false;
scope it to `Proxigap/Domain/`.

## Non-vacuity scope

`Domain/Instances.lean` witnesses the `Λ_max` track concretely (`F17`, `F97`).
It does **not** witness the `δ*` track and cannot: those results need
`ε*·|F| ≥ 1`, i.e. `|F| ≥ 2^128`, while both instances have `ε*·|F| < 1`.  What is
certified instead is `Instances.prize_capacity_arith` (the prize parameters
satisfy the capacity hypothesis arithmetically) and
`Instances.isDeltaStarGrid_prize_params` (any smooth domain of size `128` over a
field of `≥ 2^256` elements resolves the grand challenge).  Constructing such a
field in Lean is the outstanding half.
-/
import Proxigap.Hamming
import Proxigap.Domain.Basic
import Proxigap.Domain.Vanishing
import Proxigap.Domain.Crystal
import Proxigap.Domain.ForcedSupport
import Proxigap.Domain.Locator
import Proxigap.Domain.Dictionary
import Proxigap.Domain.WorstCase
import Proxigap.Domain.Duality
import Proxigap.Domain.PTE
import Proxigap.Domain.Defect
import Proxigap.Domain.ClassCeiling
import Proxigap.Domain.Condensate
import Proxigap.Domain.ConeMeasure
import Proxigap.Domain.Elimination
import Proxigap.Domain.Averaging
import Proxigap.Domain.Energy
import Proxigap.Domain.SABarrier
import Proxigap.Domain.Weyl
import Proxigap.Domain.Moment
import Proxigap.Domain.Targets
import Proxigap.Domain.Sandwich
import Proxigap.Domain.DualSweep
import Proxigap.Domain.PerCode
import Proxigap.Domain.Tower
import Proxigap.Domain.Descent
import Proxigap.Domain.RungTwo
import Proxigap.Domain.RungTwoComplete
import Proxigap.Domain.RungTwoRefute
import Proxigap.Domain.Fold
import Proxigap.Domain.FoldGammaInjective
import Proxigap.Domain.FoldCoupling
import Proxigap.Domain.Bridge
import Proxigap.Domain.Capacity
import Proxigap.Domain.Threshold
import Proxigap.Domain.MCA
import Proxigap.Domain.MCAGrid
import Proxigap.Domain.Interleave
import Proxigap.Domain.Coset
import Proxigap.Domain.Isodual
import Proxigap.Domain.FoldRecursion
import Proxigap.Domain.HistogramStability
import Proxigap.Domain.Stationary
import Proxigap.Domain.Anchored
import Proxigap.Domain.Locality
import Proxigap.Domain.Weil
import Proxigap.Domain.RigidityBridge
import Proxigap.Domain.Rigidity15
import Proxigap.Domain.Multiplicity15
import Proxigap.Domain.StoneVonNeumann
import Proxigap.Domain.DoubleCommutant
import Proxigap.Domain.Stabilizer
import Proxigap.Domain.Metaplectic
import Proxigap.Domain.Commutant
import Proxigap.Domain.PhasePlane
import Proxigap.Domain.NormBound
import Proxigap.Domain.ClusterBound
import Proxigap.Domain.Shortened
import Proxigap.Domain.SubJohnson
import Proxigap.Domain.BlockPacking
import Proxigap.Domain.Terwilliger
import Proxigap.Domain.Coupling
import Proxigap.Domain.Cocycle
import Proxigap.Domain.QuantizedMoment
import Proxigap.Domain.Extremal
import Proxigap.Domain.Embedding
import Proxigap.Domain.Occupancy
import Proxigap.Domain.Concentration
import Proxigap.Domain.Thin
import Proxigap.Domain.Depth
import Proxigap.Domain.Triple
import Proxigap.Domain.Variance
import Proxigap.Domain.FirstMoment
import Proxigap.Domain.Delsarte
import Proxigap.Domain.Rescale
import Proxigap.Domain.DeltaStar
import Proxigap.Domain.Lower
import Proxigap.Domain.Ladder
import Proxigap.Domain.GDCeiling
import Proxigap.Domain.Instances
import Proxigap.Domain.Uncertainty
import Proxigap.Domain.FoldNetwork
import Proxigap.Domain.AngularMomentum
import Proxigap.Domain.Sliver
import Proxigap.Domain.CodeCrystal
import Proxigap.Domain.Diffraction
-- §1.1–1.2 of Blanco Cabanillas, *p-adic groups in Quantum Mechanics* (TFG, UB 2022).
-- Genuine ℚ_[p] analysis, not the finite ℤ/n Weyl layer of `StoneVonNeumann`; the two are
-- not yet connected by any theorem (see each file's header).
import Proxigap.Domain.SelfDual
import Proxigap.Domain.UniqueTrace
import Proxigap.Domain.PAdicChar
import Proxigap.Domain.Symplectic

-- Curve (powers-of-one-challenge) batching, landed on the `Smooth` domains.
import Proxigap.Domain.CurveCard
