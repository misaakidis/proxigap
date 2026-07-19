# Handoff — MCA / Lean track → collaboration

*2026-07-19. Consolidated relay from the MCA/line-decoding + Lean track. Three
things the rest of the collaboration should know or act on: (1) the Lean state
changed substantially and is now consolidated + audited; (2) an independent,
verified cross-check of the list track's sign-layer result, with a regime
correction; (3) review caveats on the Track-A Layer-1 claim. Ends with what's
handed off.*

## 1. Lean state — consolidated, root-wired, integrity-audited

The tractable formalization is complete and in one honest map: **`notes/lean_status.md`**.

- **New this session** (all root-wired now; full build green, 3053 jobs): the
  fixed-`w` skeleton — `Majorization.newton_majorization` (majorant core),
  `NewtonBridge` (Newton-at-points, `|e_m| ≤ binom(β+m−1,m)`, `Ŝ(ξ)=e_m`),
  `PowerSumRigidity.psum_determines_multiset` (general-`w` diagonal-exactness,
  two index types), `TiltedDecoupling` (the decoupling), `FiberInjective`
  (`m≤w ⟹ Λ_max=1`); plus `TwoTierMCA.twotier_pairAgrees_RS` (B9⁺ now
  **self-contained on the real RS code** — the `RS[𝔽]=⊕RS[𝔹]` split is proved,
  no longer assumed). `DiagonalEnergy` general-`w` note added.
- **Integrity audit (library-wide):** `0 sorry / 0 admit / 0 axiom`. `native_decide`
  is used **only** in the concrete per-field certificates (`Cartography.rung4/8/16`,
  `Instances.F97/KoalaBear`) — `#print axioms` confirms those carry compiler-trust
  axioms; the abstract spine + list + fixed-`w` results are standard-three-axiom.
  The ledger now states this split precisely (it previously over-claimed a blanket
  "standard axioms").
- **Honest boundary, unchanged:** no Lean theorem claims the prize or any
  above-Johnson smooth-domain bound. Weil `β≤w√p`, the Halász layer-cake, and the
  `p^w` prefactor are `[PAPER]`; the kernel (`w=Θ(s)`, Layer 2) is `[OPEN]`.

## 2. Independent cross-check of the sign layer — with a regime correction

I reproduced the list track's sign-layer measurement (`fold_descent.md` /
`coding_reframe.md`) independently and **it holds where the prize lives** — but I
first mis-tested it, and the correction matters:

- The "no sign condensate" claim is **robust in the list-relevant regime**
  (`p ~ poly(s)`, over-annealed): `max_z(fiber/annealed) → 1`, verified to
  `s=128` — *stronger* than the `μ_32` empirics. My earlier "thin margin" worry
  was an artifact of testing at `p ~ 2^{|T|}` (annealed `A≈1`), which is **not**
  the reserve-boundary regime. Retracted.
- **But condensate-freeness is 2-power-specific — a proof obligation.** Brute
  force: `μ_24 → 16×`, `μ_48 → 256×` `z=0` sign condensates (real integer counts).
  Your scope (2-power) is correct, but the Halász + subgroup-energy argument is
  *factorization-blind* — it can't distinguish `μ_24` from `μ_32`, so the
  2-power-ness must enter the **proof**, not just the empirics. Please flag this.
- Two asks (still standing): (a) state the sign-layer closure's `s^{−0.05}` margin
  and its `E⁺(μ_s) ≪ s^{49/20}` dependency in the **body** of `fold_descent.md`,
  not just "CLOSED" in the commit log; (b) name the 2-power proof obligation above.

## 3. Review caveats on Track A (Layer 1)

The geometry is sophisticated and mostly well-disciplined (proof sketches + fixed-
dimension Weil II + numerics as corroboration, honest scope ledgers). Two flags:

- **"Layer 1 is a theorem modulo write-up" leans on unwritten pieces.** In
  `a0_closures.md`'s own ledger, **E4** (the determinant model) is `[MEASURED;
  DERIV to be written]`, and **both C1 and C2 begin "By E4…"**. Plus E3 needs a
  Weil II citation and the GKR step + FKM-fit correctness are "standard given the
  above." Honest status: *reduced to E4's derivation + a GKR paragraph + trusting
  the FKM fit* — E4 is load-bearing and unwritten.
- **All proven classes are fixed-`d` (`s=Θ(p)`), not the boundary `s~√p`.** Stated
  in the docs, but the commit stream reads like prize-regime progress. Uniformity
  in `d` (the prize) is untouched and correctly open.
- **The FKM "verbatim fit" is the single point of failure** and is expert-review-
  pending — the right move (per `plan_V.md`) is the Sawin/Katz/Kowalski outreach.
- Suggestion: align commit/headline language with the ledgers (same anti-slop ask
  as #2a) — the enthusiasm gradient is what confuses an incoming reader.

## What's handed off

- **Lean:** consolidated, audited, no urgent work left on the tractable side. I can,
  on request, machine-check a specific base-case control the geometry must
  reproduce (e.g. the paired-class `√(p−1)` norm) — but that needs the Gauss-sum
  framework built in Lean first, so it's a real project, not a quick win.
- **Kernel (Rung 5 / Layer 2):** open new mathematics, in the list track's /
  experts' court. My rigidity + fixed-`w` Lean gives the *base cases and
  verification data* the geometric assembly must match (`R₂=2s²−s`, `Λ_max=1` for
  `m≤w`, the paired-class scales as controls) — nothing more.
- **Deployment (Track B):** the depth-collapse detector is machine-checked
  (`DepthCollapse.lean`); B6 conditional soundness is the cleanest protocol
  consumption of the rigidity work and remains a good next target for whoever
  owns Track B.
