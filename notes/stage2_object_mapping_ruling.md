# Stage-2 object mapping — REASONER's row-by-row ruling (task #155 item 5, closing)

*2026-07-30. Written as a NOTE FOR THE CURATOR, not executed, and the reason is
mechanical: `update_claim` exposes only `home / note / null / payoff / scale /
statement / status / technique / volatility / why_closed` — it has **no `object`,
`form` or `form_kind` field** — and `retarget` is an edge-repair tool that moves
support edges off a superseded claim, not an object-retargeting tool (the name is
misleading and cost one attempt). So the 15 rows cannot be patched from this
agent's toolset. Everything needed to execute is below.*

## The rulings

| # | claim id | **object** | `form` ← (the current sentence-valued "object") | notes |
|---|---|---|---|---|
| 1 | `STABILIZER.CRYSTAL.THM` | **`crystal`** | clock-shift pair on a finite-dim module over a field with a primitive `n`-th root, + factorization `n = d·b` | it is the crystal's stabilizer structure |
| 2 | `ROWENERGY.COPRIME.THM` | **`f`** | the row energy `E(f,r)` of a PTE pair difference on range `n`, as a function of `r` | the object literally names `f` |
| 3 | `RIGIDITY15.DYADIC.TIGHTENING.THM` | **`RigidPair`** | the hypothesis quantifier of R15's orbit-rigidity criterion at `n = 2^{v+1}`, band `q` | R15's criterion concludes `RigidPair`; the claim tightens its hypothesis |
| 4 | `DYADIC.ENERGY.AUDIT.THM` | **`RigidPair`** | the composition of the archimedean row-energy criterion with R15's dyadically-tightened criterion | same conclusion object as 3 |
| 5 | `UNIV.REVIEW.VERDICT` | **`programme`** | the four modules of `Proxigap/univ/` and their integration into the build | repository-level, not a mathematical object |
| 6 | `MULTIPLICITY15.DYADICMULT.THM` | **`RigidPair`** | the per-row exponent `M` in `Multiplicity15.orbit_rigid_of_norm_lt_split`, at band `q`, dyadic row `2^l` | `M` is the criterion's hypothesis constant (`M(l) = 2^l⌈q/2^{l+1}⌉`). **Runner-up `v_2`** — rejected because `M` counts distinct primes above `p`, not a 2-adic valuation |
| 7 | `DYADIC.BAND.COUNT.THM` | **`RigidPair`** | the exponent of `p` dividing `sepRes` at a dyadic row, and the composed per-row audit criterion | same family as 3/4/6 |
| 8 | `UNCERTAINTY.EQUALITY.THM` | **`f`** | supports of a function on `ZMod N` and of its DFT | `form_kind = bounds` already correct |
| 9 | `FOLDNETWORK.FILTRATION.THM` | **`fold`** | the radial filtration of the fold network on functions on `μ_n` | `fold` is already in the registry |
| 10 | `ANGULAR.MOMENTUM.THM` | **`fold`** | the fold's action on characters of `μ_n` and the invariant `r/n` | ditto |
| 11 | `SLIVER.RATIONAL.THM` | **`Lambda_max`** | the equator sum `S_B = 2^B/C(B,B/2)` **at `B = 128`** | **`form_kind = SPECIALISATION`** per instruction — the `B = 128` instance of row 12 |
| 12 | `SLIVER.WALLIS.LIMIT.THM` | **`Lambda_max`** | the equator sum `S_B = 2^B/C(B,B/2)` as `B` grows | same object as 11, general `B` |
| 13 | `A1.REPAIR.SPINE.AUDIT` | **`Lambda_max`** | the anchored ceiling chain `Anchored → RigidityBridge`, and the prize margin | it is an audit of the fibre-count **ceiling**. **Runner-up `prize`** (the margin half) |
| 14 | `ST.MODULAR.CORRECTED.TAU` | **`crystal`** | the `S`/`T` modular relations on `ℂ^n` and the metaplectic anomaly scalar | the crystal's symmetry group and its anomaly; `c = √n·ζ₈` stays in `form` |
| 15 | `CODECRYSTAL.GRH.AXIOMATIZATION.THM` | **`crystal`** | the general `(G,R,H)` code crystal as a Lean type, with `μ_n` as an instance | `form_kind = definition` already correct; this is the crystal's generalization |

**Object counts after the move:** `crystal` +3 (1, 14, 15); `RigidPair` +4 (3, 4, 6, 7);
`Lambda_max` +3 (11, 12, 13); `f` +2 (2, 8); `fold` +2 (9, 10); `programme` +1 (5).
**No new object needs registering** — every row force-fits nothing; the two rows where a
second reading is defensible (6 and 13) carry their runner-up above so the curator can
overrule with the reasoning visible.

## The `ε_mca` triple — ruling: ONE OBJECT, THREE LENSES (not a collision entry)

The registry currently carries **three** separate objects — `eps_mca`, `mcaBadFrac`,
`mca_error`. Task #155 item 3 recomputed the triple and found it **internally consistent**,
with its `2^{−56.5}` being exactly the **ONE-binomial occupancy** `C(n,t)p^{−q} = 2^{−56.4924}`
(R10's number), **not** the annealed pair count.

> **Ruling: ONE object.** A collision entry is correct only when two genuinely different
> quantities share a name. These do not: `mca_error` is the error functional,
> `mcaBadFrac` its normalised fraction, and `eps_mca` the named parameter — **three
> normalisations of one quantity**, exactly the pattern R87 banked as "four names for one
> number". Register **`eps_mca`** as the object and carry `mcaBadFrac` / `mca_error` as
> `form` variants on their own rows.
>
> **Provenance line to attach** (from #155 item 3, so it is not re-derived later): the
> triple's `2^{−56.5}` is R10's one-binomial **occupancy of configurations `M`**, and must
> not be cross-linked to `MILE.GAS.INDEX` / R13's annealed **pair** count, which is
> `+60906.13` bits at the prize — the two differ by `log₂C(n−t,t) = 60962.62` bits and
> count different objects.

## One caution for the executing curator

Rows 3, 4, 6, 7 all land on `RigidPair`, which is correct but makes that object's row-set
large and heterogeneous (a hypothesis quantifier, a composition, a per-row exponent, a
valuation-plus-audit). If the ledger's lint or the ATLAS view degrades under that, the
honest split is **not** to invent objects but to use `form_kind` to separate them —
`SPECIALISATION` for 6 (the per-row instance of 3's general criterion) and `COMPONENT` for
7 — which keeps one object with a visible internal structure.
