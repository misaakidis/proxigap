# THE GEOMETRY OF RS, THE DOMAIN, AND THE PRIZE — and the four decisive laptop experiments
**2026-08-14.** Requested: brainstorm the geometry of RS/domain/prize including `ε, δ` and the
other prize parameters; devise decisive experiments that confirm the understanding and pick the
best direction for a *fundamental, elegant, elementary geometrical proof*. Delivered: the
parameter dictionary (§1), the budget identity that is the elementary skeleton of every banked
radius (§2), four candidate proof shapes (§3), and four self-contained scripts in
`experiments/laptop/` — each pre-registered and decisive for exactly one shape (§4). Smoke-scale
previews are noted where they already bite; **your full runs decide**. HANDOFF untouched.

---

## 1. Every prize parameter, geometrically

The definitions force one object (`FROM_SCRATCH_GEOMETRY`, verified exactly): the δ-neighbourhood
of `𝒞 = RS[𝔽,ℒ,k]` is the arrangement `𝒜_δ = {V_T = 𝒞 + Coord_T}`; in syndrome coordinates its
members are the **t-secant flats of `n` marked points on the rational normal curve**
`ℙ^{n−k−1}`, the marks being a **2-power torsion packet** of the curve's `𝔾_m`.

| parameter | value | geometric meaning |
|---|---|---|
| `ℒ`, `n = 2^20` | the marks | a 2-power **torsion packet** on the curve — "smooth domain" ⟺ "the marks are 2-power torsion" ([ABF26] Def 2.12, projectivized) |
| `k = ρn` | codim of syndrome projection | the curve lives in `ℙ^{n−k−1}`; ρ sets how much osculating room the packet has |
| `δ`, `t = ⌊δn⌋` | secant order | which secant variety `σ_t` of the packet we test membership of |
| `q`, `b = log₂q ≈ 255` | bits per check | the pencil `ℙ¹`'s size; each field equation is worth `b` bits |
| `ε_mca` | incidence density | max over pencils of the fraction of `γ` at a transversal secant incidence (with the S-ambiguity refinement) |
| `ε* = 2^{−128}` | the budget | per-pencil incidence allowance `ε*q = 2^{127}` |
| **`s := n−k−t = n(1−ρ−δ)`** | **the surplus** | codimension of each secant flat = the net linear **cost of one incidence** (each closeness event must pass `s` extra checks) |
| `2n/s = 2/(1−ρ−δ)` | DOF/cost | a pencil has `2n` degrees of freedom and each incidence burns `s` — this is the **M/D ratio** that has appeared in every round (levels, generic-line cap, comb crossover) |
| `n = q^{0.078}` | the wall | the packet is far below `√q`, so Weil-type tools never engage |

## 2. The budget identity — the elementary skeleton of everything

Supply vs cost, in bits: an incidence costs `s·b` (surplus checks × field size); the error
support supplies `n·H₂(δ)` bits of entropy; the pencil supplies `b` bits of `γ`. Annealed
per-pencil count `= 2^{b + nH₂(δ) − s·b}`, so the annealed prize condition is one line:

> **`s·b ≥ n·H₂(δ) + 128`** — arithmetic bits ≥ entropy bits + the budget.

Equality is exactly the banked entropy radius (`δ_E(128) = 0.49608` at `ρ = 1/2`). The full
ladder: unique decoding = the Boolean-lattice transition of the arrangement (`2t > n−k`); Johnson
= the *metric* (pairwise) accounting; entropy radius = the *budget* accounting; capacity =
`s = 0`. **The open window is precisely "metric flank vs entropy flank — which accounting wins in
between," and the open content is: does the torsion packet manufacture incidences below cost,
beyond the enumerable structure terms?** Known manufacture: the comb (char-0, exactly `2^{M/2}`),
the `p`-accidents, the harvest halo (×1.65 at `n = 16`).

## 3. Four candidate shapes for an elementary geometric proof

| shape | statement | what makes it elegant | decided by |
|---|---|---|---|
| **S1 two-population exactness** | `W = comb + gas` (+lower order): all structure is characteristic-0, all noise is annealed; the answer is the crossover `δ_comb = 1−ρ−1/b` | lower bound = exhibit the comb; upper bound = kill accidents (Theorem B's S-B shape); both elementary | **EXP3** |
| **S2 points before lines** | bound #t-secant flats through one point of a torsion packet (classical secant geometry + torsion rigidity), transfer to pencils via DEEP/Lemma 3 at `O(1)` price | the point problem is classical projective geometry (Castelnuovo-flavoured); Prony/Hankel loci | **EXP4** |
| **S3 basin + harvest** | skeleton counts (the banked pin) × a harvest factor ≤ poly(n) | reduces the prize to the already-solved skeleton plus one new bound | **EXP1** |
| **S4 genericity default + subgroup ledger** | random-position marks are budget-capped (provable by union bound/second moment); *all* excess is enumerated over the subgroup lattice | the excess becomes a finite ledger indexed by divisors of `n`; matches the random-domain capacity theorems (AGL24, GG25) | **EXP2** |

These are not exclusive — the most likely elegant endgame composes S4 (generic cap) + S1 (the
ledger's leading term is the comb) + S3 (a halo factor), with S2 supplying the transfer.

## 4. The experiments (`experiments/laptop/`, python3 + numpy)

Run in this order — EXP3 and EXP2 are the most decisive per minute. Each script prints
`REPORT|…` lines; **paste those back**. Each has `--smoke` (~2–5 min sanity) and default
(~15–60 min); EXP1/EXP3 have `--big` (hours; EXP3 `--big` wants ~4 GB RAM).

| script | fork it decides | pre-registered prediction | smoke preview (this container) |
|---|---|---|---|
| `exp3_comb_transition.py` | **S1**: accident-suppression `supp = (W−comb)/gas` through the crossover `b* = M/2D`, grid `(M,D)` up to 56 | `supp ≈ 1` below `b*`, `→ 0` above, sharpening with `M`; `supp ≫ 1` anywhere = a third population owns the prize zone | anchors reproduce banked values exactly; `supp = 0` above `b*` at `M = 16` — **sharper than S1: accidents vanish entirely** |
| `exp2_domain_structure.py` | **S4**: swap only the domain at the fixed cell | packet ≫ clean-random; **decisive control is D8 (`q=107`, `q−1 = 2·53` — no subgroup leakage; the `q=97` "random" controls are contaminated by the smooth ambient `C_96`)** | D1 packet 17/26 vs D8 clean-random **3/7** — S4 strongly indicated; **D6 bicrystal (two `μ₈`-cosets) hits 48**, out-richening the subgroup itself |
| `exp1_harvest_scaling.py` | **S3**: harvest factor `H(n)` at `n = 8,16,32(,64)` | `H` flat ⟹ basin+O(1) harvest viable; `H` growing ⟹ the banked attack ceiling underestimates reach | `H(8) = 1.00`, `H(16) ≈ 1.5` (matches yesterday's 28/17) |
| `exp4_points_vs_lines.py` | **S2**: line-max / point-max ratio and rich-line composition | stable `O(1)` ratio + poor-point composition ⟹ prove points, transfer via aggregation; ratio drifting ⟹ lines are fundamental | at `k=2` lists cap at 2 while lines reach 26: **rich lines made of poor points** — the aggregation coupling is everything |

**What each outcome buys.** EXP3 clean ⟹ write the two-sided W-model theorem at `δ_comb` and
attack its transfer to `(j,h,level)` bookkeeping. EXP2 clean ⟹ the elegant proof starts "for
marks in multiplicatively general position, the budget identity is the truth," and the prize
reduces to the subgroup ledger. EXP1's `H(32)` (and `H(64)`) is the single number that decides
whether the banked pin `[0.40625, 0.49608]` survives as the attack-side anchor. EXP4's ratio
across `n` decides whether the fundamental object is the point (classical geometry) or the pencil
(the coupling is irreducible). **The bicrystal result already earns a follow-up regardless: the
prize domain is a single coset, but FRI's fold tower manufactures coset unions at every level —
if coset unions are systematically richer, the *protocol's own levels* are the softest face.**

**Fences.** §1–§2 are derivations already verified exactly in `FROM_SCRATCH_GEOMETRY`; §3 is a
design space, not results; §4's smoke previews are 2–5-minute runs at one scale and are labelled
as previews — the laptop runs are the evidence. All cells use `k = 2` (exhaustive distance
computation), so rate-dependence is untested; EXP3's model is the reduced `W(S,D)` primitive,
whose transfer to the prize bookkeeping remains the standing caveat. Nothing here advances the
prize; the strip remains open. HANDOFF untouched per instruction.
