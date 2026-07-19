# Lean status ledger — what is machine-checked, what is on paper, what is open

*2026-07-19. One honest map of the Lean formalization against the problem's
own structure (`notes/core_object.md` rungs; `notes/boneh_transcript.md` frame).
Anti-slop discipline: a claim is **[LEAN]** only if a `Proxigap/*.lean` theorem
carries it on the standard three axioms (`propext, Classical.choice, Quot.sound`),
`0 sorry`; **[PAPER]** = a genuine but not-formalized analytic argument;
**[OPEN]** = no proof anywhere. Numeric `verify_*.py` runs are corroboration,
never a proof — they do not upgrade a tag.*

## Legend and scope

- **[LEAN]** machine-checked, standard axioms, builds. Axiom profile spot-checked
  this session via `#print axioms` for every module in the "fixed-`w` / rigidity"
  block below.
- **[PAPER]** proved on paper (in the notes), not in Lean — usually because it is
  real analysis (cos/exp/Markov, character sums) or a cited external theorem
  (Weil, Deligne) out of scope for the current mathlib surface.
- **[OPEN]** genuinely unproved (the kernel and its `w=Θ(s)` uniformity).
- Root-wired = imported by `Proxigap.lean` (in the full build). Isolated = builds
  standalone, not yet root-wired (kept out to respect the targeted-import / OOM
  discipline); isolation is a build-hygiene choice, **not** a weaker guarantee.

## A. The MCA reduction spine (Boneh's relation theorem + regimes)

The line-decoding ⟹ MCA reduction and its four generator regimes. This is the
"reduction is complete and machine-checked" claim, and it holds as a **conditional
on the kernel** (`MCAErrorLE ← LineKernel`), not an unconditional MCA bound.

| Object | Lean (`Proxigap/…`) | Status |
|---|---|---|
| MCA / CA error, shared-`S`, `∃S` per `γ` (Def 4.3) | `Agreement.mcaBadFrac`, `MCAErrorLE` | [LEAN] def faithful to `2026-680.pdf` (`lean_definitions_audit.md`) |
| Relation theorem: `LineKernel ⟹ MCAErrorLE` (all `δ`) | `LineDecoding.mcaErrorLE_of_lineKernel_sharp` | [LEAN] root-wired |
| B2 scalar regime | `LineDecoding.mcaBadFrac_le_of_scalar` | [LEAN] |
| B2⁺ near-codeword, two-radius `mcaBadFracProx = 0` | `LineDecoding.mcaBadFracProx_eq_zero_of_near_codeword` | [LEAN] (compile bug fixed `47752e0`) |
| B9⁺ value-structured, **self-contained on the real RS code** | `TwoTierMCA.twotier_pairAgrees_RS` (+ `twotier_components`, `poly_basis_decomp`) | [LEAN] root-wired; `RS[𝔽]=⊕RS[𝔹]` split now proved, not assumed |
| FRI fold depth-collapse detector | `DepthCollapse.depth_collapse` | [LEAN] root-wired |
| — instantiate `LineKernel` for smooth-domain RS | — | **[OPEN]** (this is the kernel, §D) |

**Honest reading.** The reduction is proved; **FRI safety additionally needs the
kernel to hold for the smooth domain.** `MCAErrorLE ← LineKernel` is machine-checked;
`LineKernel` for a smooth-domain RS code is not.

## B. The list face = max-fiber of `E_w` (core_object rungs)

| core_object rung | Lean | Status |
|---|---|---|
| **1.** lists = fibers of `E_w` | `Moments.listCount`; `Rigidity.Ew`, `Rigidity.fiber` | [LEAN] objects present; the Prony/interpolation bijection itself is [PAPER] |
| **2.** energy-layer two-fluid identity | `EnergyIdentity.*` | [LEAN] root-wired |
| **3.** gas *average* theorems (annealed) | `Moments.sum_listCount`, `paley_zygmund`; `DiagonalEnergy` | [LEAN] — but **average ≠ quenched** (hedge explicit) |
| **4.** dyadic self-similarity / rung identity | `DepthCollapse`, `TwoTierCollapse`, `Rigidity.fiber_card_twist` | [LEAN] |
| **5.** the kernel — quenched max-fiber beyond condensate | — | **[OPEN]** (§D) |

## C. The fixed-`w` list bound (this session's main block)

`halasz_w2_proof.md §6` / `kernel_synthesis.md "fixed w is now closed"`. The
*assembler-independent* skeleton is now machine-checked; only the analytic Halász
layer-cake and the `p^w` prefactor keep it from the prize.

| Ingredient | Lean | Status |
|---|---|---|
| Newton majorant core (`M m ≤ binom(β+m−1,m)`) | `Majorization.newton_majorization` | [LEAN] root-wired |
| Newton identity at points; `\|e_m\| ≤ binom(β+m−1,m)` | `NewtonBridge.esymm_norm_le_major`, `esymm_norm_le_major_family`, `powersetCard_prod_norm_le_major` | [LEAN] root-wired |
| `R₂ = 2s²−s` diagonal-exact (w=2 count) | `DiagonalEnergy.card_momentPairs`, `card_momentPairs_zmod` | [LEAN] root-wired |
| **general-`w` diagonal-exactness** (`w` power sums determine `w` points) | `PowerSumRigidity.psum_determines_multiset` (two index types) | [LEAN] root-wired |
| the decoupling `X_z·q^m(1−q)^{s−m} ≤ ρ_tilt` | `TiltedDecoupling.fiberCount_le_of_tiltFiber_le` | [LEAN] root-wired |
| `m ≤ w ⟹ Λ_max = 1` (MDS/injective corner) | `FiberInjective.card_fiber_le_one` | [LEAN] root-wired |
| Weil bound `β ≤ w√p` (element-level subgroup sums) | — | **[PAPER]** (mathlib has only `gaussSum`, `\|gaussSum\|=√p`; general Weil–Carlitz–Uchiyama absent) |
| Halász layer-cake `ρ_tilt ≤ 32/s²` (cos/exp/Markov) | — | **[PAPER]** |
| the `p^w` prefactor ⟹ **poly only for fixed `w`** | — | scope fact: closes `δ` within `O(1/s)` of capacity only |

## D. The kernel — Rung 5 / (V) — OPEN

Uniform quantitative max-fiber control beyond the condensate, in the hard regime
`m > w` (above Johnson toward capacity), i.e. the subgroup Vinogradov energy
`R_k` for `k > w` at the prize boundary `s ~ √p`, uniform in `d`.

- **Not single-sum** (plan P3): Weil/Stepanov/character single-sum routes closed.
  The elementary/Halász route (§C) is capped at fixed `w` by `p^w`. Neither is Lean's
  to close.
- **Current attack** (`plan_V.md`, Track A): reframe (V) as monodromy/equidistribution.
  Layer 1 reduced (via FKM Prop 1.1 fit) to one `H²_c`-vanishing statement —
  **[PAPER, and load-bearing E4 derivation still unwritten; FKM fit expert-review-
  pending]**. Fixed-`d` base classes proven at Deligne scale (`first_class_theorem.md`,
  `d=4`, `s=Θ(p)` — **not** the boundary) — [PAPER]. Layer 2 (the `~d^5` coset
  equidistribution) — **[OPEN]**, `[NOT FOUND]` across sweeps, the outreach centerpiece.
- **Track B** (certify FRI without the kernel): depth-collapse detector `[LEAN]`
  + conditional soundness `[PAPER/planned]` — sidesteps (V) for deployment.

## Bottom line

Everything on the *reduction* and the *fixed-`w` / base-case* side is machine-checked
on standard axioms. Everything genuinely hard — the smooth-domain `LineKernel`, the
quenched max-fiber (V) at `w=Θ(s)`, Layer 2 — is `[OPEN]`, and the analytic inputs
that bridge to it (Weil, the Halász layer-cake, the geometry's E4/FKM step) are
`[PAPER]`, not Lean. No Lean theorem in this repo claims the prize, or any bound
above Johnson on the smooth domain, is settled.

## Build hygiene notes

- `PowerSumRigidity`, `TiltedDecoupling`, `FiberInjective`, `TwoTierMCA` are now
  **root-wired** (`Proxigap.lean`): the full build completes at **3053 jobs**
  within the RAM budget (thread-limited), so every module in this ledger is in the
  checked import closure — no orphan files. (Newton + Vieta + ℂ are the marginal
  imports; they fit.)
- `lean_definitions_audit.md` records the def-level faithfulness check vs the PDF.
