# Round 4: positivity is the class the trichotomy cannot touch (and the experiment that decides it), the m-resolved phase lens, and deployable leverage

*2026-07-21, synthesis session, fourth note (after `norm_per_rung_and_orbit_slices.md`,
`collar_bound_and_collective_routes.md`, `floor_irreducibility_and_LO_dictionary.md`).
[DERIV — UNVERIFIED] unless marked.*

---

## 1. Positivity survives the trichotomy — by type, not by luck

Round 3's trichotomy (linear / multiplicative / determinantal) capped every *certificate*
construction: objects that carry the collision's divisibility pattern pay the BCH-floor mass.
**A Positivstellensatz/SOS bound is not a certificate — it is a dual object**: a polynomial
identity majorizing the fibre indicator, whose existence is not obstructed by any statement
about small vanishing vectors. The wall argument does not apply to it *by type*. Combined
with `nonlocalisation_theorem.md` §3 (localisation becomes possible exactly at degree
`2(B−1) ≈ 1/γ`; not equidistribution-routed; degree only `log n` at the endpoint), positivity
at the enabling degree is now **the unique known mechanism class that no recorded
impossibility, pincer filter, or the new wall reaches.** It has never been instantiated.

### 1.1 The encoding problem — why this is subtle, and the honest formulation

ℝ-valued SOS cannot see `𝔽_p` congruences directly. The two standard encodings both have
known failure modes:

- **Character encoding** (constraints via `e_p(⟨ξ, E(x)⟩)`, trig-SOS on the torus): the
  moment data are exponential sums of degree-`≤w` phases — pincer-adjacent; the *LP*
  projection of this is the Delsarte row (already vacuous). An SDP is strictly stronger than
  its LP projection, so this is *risk*, not death — but any analysis of it must be checked
  against filter 2.
- **Integrality encoding** (`Σx_i a_i^j = z_j + p·y_j`, `y` relaxed to ℝ): vacuous — real
  `y` absorbs everything. Dead on arrival.

The clean finite formulation avoiding both:

> `Λ_max = max clique of the same-syndrome relation` on the weight-`m` slice of `{0,1}^n`
> (vertices = `m`-subsets, `x ~ y` iff `E_w(x) = E_w(y)`; fibres are exactly the cliques —
> in fact the relation is an equivalence, so the "graph" is a disjoint union of cliques and
> **Lovász `ϑ` computes `Λ_max` exactly on it** — useless as stated). The content enters by
> *relaxing the relation*: SOS/Lasserre at degree `d` over the slice, with the syndrome
> conditions imposed through their **low-degree consequences only** (products of `≤ d/w`
> constraint polynomials). Non-localisation says degree `< 2(B−1)` sees nothing; the open
> question is what degree `2(B−1)` sees.

### 1.2 The decisive minimal experiment (measurement agent; needs `pip install cvxpy` — only scipy present)

Cell: `n=16, w=3` (`B=4`, enabling degree `2(B−1) = 6`), `m = 6`, `p ∈ {17, 97}` — the cell
where the gas is measured **alive at 17, dead at 97**, and where the death is *not*
capacity-forced (the counting bound alone does not give 0 at 97). Task:

1. Build the degree-6 Lasserre relaxation of "max #points in one fibre" over the slice
   ideal (`x_i² = x_i`, `Σx_i = m`) with the syndrome ideal encoded via characters
   restricted to degree ≤ 6 monomials in the `x`'s (equivalently: the moment matrix over
   multilinear monomials of degree ≤ 3, size `Σ_{i≤3} C(16,i) = 697`, with fibre-membership
   entering through the measured/exact correlation constraints of the cell).
2. Symmetry-reduce by the dilation × rotation group (order ~`n·φ(n)/…` — blocks of size
   tens), then solve.
3. **Read-out:** does the SOS-6 value at `p=97` drop toward `Λ₀`-scale while at `p=17` it
   stays at gas-scale? A drop = *the first sighting of a sixth source* (positivity at the
   enabling degree sees arithmetic death). No drop = the non-localisation lead closes and
   the last unexcluded class dies — either way the answer is permanent.

Caveats to carry: the corpus's certified-dual finding (usable LP degree grows with `n` for
`r ≥ 3`, `2e836e7`) may reappear as SOS-degree growth — the experiment tests exactly this at
the smallest honest cell; and `w=3` at `n=16` is small-`n`, so a positive sighting must be
re-run at `n=32` before anyone leans on it.

## 2. The m-resolved phase lens [MEASURED = computed exactly]

The threshold's `k` is `|MΔM'| ≤ 2·min(m, n−m)` (complement duality gives the second bound).
So the (audit-pending) norm-per-rung phase boundary is **a function of the min-weight**:

```
    γ*(m)  =  (2 + log₂ min(m, n−m)) / (2 log₂ p)
```

| field | `n` | min-weight ≤ 2^6 | ≤ 2^10 | ≤ 2^14 | full (`m = n/2`) |
|---|---|---|---|---|---|
| Goldilocks | `2^20` | (0.062, 0.207) | (0.094, 0.207) | (0.125, 0.207) | (0.172, 0.207) |
| Goldilocks | `2^16` | (0.062, 0.207) | (0.094, 0.207) | (0.125, 0.207) | (0.141, 0.207) |
| BabyBear | `2^20` | (0.129, 0.207) | (0.194, 0.207) | empty | empty |

**The uncovered region is a lens around `m = n/2`**, not the whole plane: at Goldilocks the
phase theorem (if audited) covers the *entire* open window for `min(m, n−m) ≤ 4`, degrading
smoothly to `(0.17, 0.207)` at the entropy core. Even BabyBear — hopeless in the flat-`k`
picture — covers its low-weight sector across most of the window. This sharpens what remains:
**the open problem at deployed parameters is the entropy core of the lens — middle weights,
`γ` below `≈0.17`** — which is exactly where the wall (`log(BCH floor)`) lives. Consistency
note: `m`-small is also where the corpus's KSV `m=4` bound and `N_sp` phenomenology live; the
lens boundary quantifies where "small" ends.

## 3. Deployable leverage of the phase results (two bounded tasks)

1. **FRI ledger propagation.** In covered cells the list is pure condensate (`Λ = Λ₀`,
   coset-exchange classes), and the corpus holds the exact correspondence "μ_{d₀}-cosets ARE
   the folding fibres at depth log₂d₀; FRI's β mixes even/odd and destroys exactly the
   invisible entropy" (`e2d93e5`, `FRI_TRANSFER.md`). Task: propagate `Λ = Λ₀` through
   `security_bits_ledger.md` at the covered Goldilocks cells — worst-case list becomes
   folding-structured, and the folding rounds provably kill it; the security-bits gain is
   computable and would be the campaign's first *deployed-parameter* deliverable.
2. **GUV instantiation.** `(R★)`-type statements = "the RS condenser is lossless up to poly"
   (Correction 13). Task: instantiate GUV (TR06-134, in `refs/`) with `RS(μ_n)` at covered
   `(γ, p)` cells and read off whether any published lossy-condenser parameter is now
   beaten unconditionally. External-facing payoff independent of the prize.

## 4. The formula, v2 (post-phase form), and the shape of what is open

Conjecture worth recording in `THE_FORMULA.md` after the audits: **the formula is complete
with term 2 refined to the exact condensate**,

```
    log₂ Λ_max  =  max( nH(μ) − γn·log₂p ,  log₂ Λ₀ )  +  O(log n)     for ALL (γ, p),
```

with the proved wedges: Johnson (`γ > 0.207`), rigidity (`c > γ*(m)`-boundary, pending
audit), saturation-false (`term 1 > 0`), and the collar interpolating at the rigidity edge.
The open set is a bounded curvilinear lens in `(min-weight, γ, c)`-space with the entropy
core at its center. A phase-diagram figure (script + PNG) would make this the campaign's
single-page state; offer stands.

## 5. Minor entries

- **Turán power sums: transpose, dead.** "F̃(j) = f_D(ζ^j) vanishes mod 𝔭 on `w` consecutive
  `j`" is our problem transposed to exponential polynomials in `j`; Turán's second theorem
  lower-bounds window maxima with exponentially weak constants and does not compose with
  norms (window values are not conjugates across the window). One line, closed.
- **For the auditor:** check whether the re-audit's `4→3` constant improvement composes with
  the odd-class-norm replacement (potential further `3/4` on `(1/(2γ))(1+log₂k)`); they act
  on different parts (rung bookkeeping vs per-rung object), so likely yes, but the floor
  slack absorption must be re-done.
- The §1 experiment and the §3 tasks are the round's dispatchables; the §2 lens is the
  round's citable statement.
