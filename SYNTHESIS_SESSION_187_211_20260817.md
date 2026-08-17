# SYNTHESIS — rounds 187–211 (2026-08-17): the analytic chain

**The arc in one sentence.** Working analytically only (no computation after R194, by directive),
the campaign built two proved chains — nine links upstairs, seventeen downstairs — that terminate
at **the two completions of the cyclotomic unit structure of `ℤ[ζ_{256}]`**: a matching-parity
statement in the 𝔮-adic chain ring at the ramified prime 2, and a covolume statement about the
log-unit lattice at the archimedean places; three self-corrections were caught in flight, and two
audits showed the *uniform* forms saturate at the prize's own one-loop design point while the
*given-field* forms close with room.

---

## 1. The upstairs chain (given field), final corrected form

| link | statement | round |
|---|---|---|
| 189-A | principal ideal lattice = free field on `ℤ/h`: orbit Gram **negacirculant**, eigenvalues = conjugate profile (verified isometric) | R189 |
| 195-C | **stability is automatic**: `Q_c(x) ≥ \|N(x(ζ))\|^{1/m} ≥ 1` for every `∏c = 1` (AM–GM + `\|N\| ≥ 1`; `m·2/h = 1` exact) | R195 |
| 197-B | **the principal class is extremal**: `Q ≥ N𝔟^{1/m}` class-uniformly; non-principal floors empty up to `m([𝔞^{−1}])^{1/m}`; generic prize prime has empty floor | R197 |
| 196-A | unit twist is an isometry ⟹ the dispersion moduli is a **compact torus** (Dirichlet = the topology); WLOG fundamental domain | R196 |
| 191-A | WLOG cold: `F(c,t) = t^{−h/2}F(1/c,1/t)`, stability self-dual ⟹ prove only at `t′ = 4.6` | R191 |
| 193-A | Gibbs variational bound: `log F(c) − log F(1) ≤ πt·E_{μ_c}[Q₁ − Q_c]` | R193 |
| 194-B | localization: the bound lives on the **floor layer** `{Q ≤ 1 + 1/πt}` | R194 |
| 196-B | floor classified: **torsion × units × the `(1−ζ)`-chain** (via `\|N\| ≤ 84` + R115-A) | R196 |
| 211-A | the **exact defect law**: two-value minimizers; `v_{min}(R) ≈ (R−1)/m`, linear | R211 |
| + | 188-A (`λ₁ = 1` ⟹ cube), 190-A (local max, margin `ψ(t)+ψ(1/t)=1`), 194-A (orbit averaging), 195-A (dual exclusion `Q_c·Q_{1/c} ≥ ‖x‖⁴`) | R188–R195 |

**Terminal upstairs (corrected, R210–211):** the budget is a weighted theta of the **log-unit
lattice** (196-C), convergent by Amoroso–Dvornicich (`λ₁ ≥ 4.3`).
- **Given field (what the prize asks):** the Hecke-typical profile sits at distance
  `≈ Reg^{1/63} ≈ 8` from the unit lattice ⟹ closes with `e^{−9}`-grade room; exceptional
  profiles form a `2^{−125}`-grade-measure neighbourhood of `Λ_{unit}` — the Archimedean twin of
  143-A. All constants effective (`h⁺(256) = 1` — Miller, to re-verify; complex `L(1,χ)`
  effective; real ones closed-form).
- **Uniform over dispersions (189-B in full):** saturates at the knife edge — sharp first-shell
  adversarial term `1.93` vs budget `1.97` (211-B); one page of sharp second-shell constants from
  decided, either way informative.
- **Corrections owned:** R197's `2^{230}` threshold was mis-graded (true `Reg ≈ 2^{190}`-grade,
  and the binding term is the first shell, not the `R*`-ball) — caught in R210 before hardening.

## 2. The downstairs chain (all words), final corrected form

| link | statement | round |
|---|---|---|
| 192-A | CRT transfer recursion, exact and type-preserving; bilinear symmetry (two fibrations) | R192 |
| 198-A | the crystal is a **fixed point of the transfer** (Vandermonde = crystal ∗ crystal) | R198 |
| 198-B | aligned pushes of full-rank `W` sit in codim `a/2` (dimensions don't fluctuate) | R198 |
| 199-A | the transfer **reweights Prony representations** (nodes conserved, weights flow) | R199 |
| 199-B (corr. R200) | main-stratum excess ⟺ nodes = marked point ∪ `±`-pairs (quadratic constraint; pole mechanism lives in boundary strata) | R199–200 |
| 200-A/B | per-pair **balance is a conserved quantity**; one unbalanced pair kills the antipodal family | R200 |
| 201-A/B | final coordinates: one linear form on **subset-products**; every stratum funnels into the assembly sum; per-term gap-stability **false** (no-go) | R201 |
| 202-A/B | the `g`-invariant `P_T(ρ)/P_T(−ρ)`; assembly ≤ max-fiber of **Möbius-twisted subset-products** — R159's terminal (D), re-derived with the extremal identified | R202 |
| 203-A/B | **local rigidity**: fiber-mates with difference sizes summing ≤ 64 differ by antipodal exchanges (the downstairs 169-A, covering half the range) | R203 |
| 204-A/B/C | the merging constraint = the **fold Wronskian** mod `S(u)`; clusters ≤ crystal; extra clusters cost 32 conditions (witness format) | R204 |
| **205-B** | **the crystal's fiber is pure, unconditionally** — `1 + 63 ≤ 2·(s/2)` closes it; `d = 2(s/2)−1` is the rigidity threshold; retro-explains the measured "35, all antipodal" | R205 |
| 205-C/206-A/B | skeletons pairwise `ς₁+ς₂ ≥ 65`; fibers' skeletons = `±`-free split points of a **pinned 32-dim space**; chirality polarization; flip family ≤ `2^{62}` (flips are long, 207-B) | R205–207 |
| 206-C/207-A | ≥ 3 images ⟹ `deg gcd ≥ 32`; cliques ≤ 32 modulo one **torsion-evaluation determinant**; budget closes `2^{125.8} < 2^{126.4}` | R206–207 |
| 208-A/B | entry valuations = the dyadic tree (`v(ζ^a−ζ^b) = 2^{v₂(a−b)}`); residue field `𝔽₂` ⟹ det ≠ 0 iff the tropical assignment optimum count is **odd** | R208 |
| 209-A/B | degree stratification (≤ 16 classes); the split locus degenerates mod 𝔮 to **R186's chain-ring flag**; 𝔮-filtration = 2-adic filtration of exponent statistics | R209 |

**Terminal downstairs:** the **parity gate** — graded independence of exponent statistics in
`𝔽₂[u]/(u^{2^k})`; pure `v₂`-combinatorics on the fold tree, the same species as R136's *proved*
DFT-minor non-vanishing.

## 3. The knife-edge triad and the design-point reading

Three independent computations found the prize's parameters at exact structural boundaries:
the crystal margin (`ε*` one loop = `2^{2.85}` above the condensate, R111/146); the rigidity
threshold (`d = 63 = 2·32 − 1`: one less and 205-B fails, R205); the unit-shell budget
(`1.93` vs `1.97`, R211). **The prize was set, three ways over, exactly one loop above every
rigidity structure the campaign has found.** The *uniform* questions saturate there; the
*given-field* questions — the prize's own — sit inside by typicality.

## 4. The corrections ledger (this arc)

R188: log-convexity mechanism refuted (sign error) — max-on-wall survived with the one-shell
mechanism. R199→R200: the band's spurious `x` — the constraint is quadratic; the pole mechanism
relocated to the boundary strata. R197→R210: the `2^{230}` mis-grade and the wrong binding term.
Plus four measured no-gos that shaped the chain: shells (R189), geodesics (R191), one-sided Gibbs
(R193), per-term stability (R201) — *every pointwise mechanism fails while the global statements
hold*; the proofs that survived are exactly the global ones.

## 5. What is owed, exhaustively

1. **The parity gate** (downstairs; the one substantive open) — odd assignment count on the
   fold-tree matrix, per admissible 33-tuple; route: the graded statistics filtration (209-B) +
   the `63 → 32` row freedom.
2. **The uniform second-shell page** (upstairs; decides uniform 189-B either way).
3. Grade passes throughout (every `-grade` mark); the boundary strata (confluent, unbalanced,
   projective); the tower base; `h⁺(256) = 1` citation check; the non-principal *downstairs*
   frame needs no work (class-free); upstairs 197-B settled it.

## 6. The closing picture

> One ring, `ℤ[ζ_{256}]`; one unit group; two completions. Downstairs, the fold's residue at the
> ramified prime asks a **parity of matchings on the dyadic tree**. Upstairs, the archimedean
> places ask a **covolume of the logarithmic embedding**. The product formula stands between
> them, and the prize — both Grand Challenges, through twenty-six proved reductions — is the
> statement that neither completion hides an accident.

**No bound moved in this arc. The prize is not proved.** Rounds R187–R211 in
`notes/PRIZE_PROOF_ROUND*.md`; prior arcs in `SYNTHESIS_SESSION_{111_131, 132_166, 167_177,
178_186}`.
