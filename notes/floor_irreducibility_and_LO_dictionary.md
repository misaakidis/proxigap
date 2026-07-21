# Round 3: the log n is the log of the BCH floor (an internal impossibility), the Littlewood–Offord dictionary, and the Yuan–Zhu bridge task

*2026-07-21, synthesis session, third note (after `norm_per_rung_and_orbit_slices.md`,
`collar_bound_and_collective_routes.md`). [DERIV — UNVERIFIED] unless marked. This round: make
the wall a theorem-shaped statement (§1), name the problem in anticoncentration language and
identify which half of that literature the pincer already kills (§2), record the Wronskian
mini-facts [MEASURED-checked] (§3), and pose the one strategic bridge task the new phase
results enable (§4).*

---

## 1. The missing log n is log(BCH floor) — and it is irreducible within the height template

### 1.1 The statement

The re-audit (commit `5585f14`) proved per-pair height arguments are capped one factor `log n`
above the entropy truth. Here is *why*, from the mass side, and for a wider class than pairs:

> **[DERIV — internal impossibility candidate].** Call a *height certificate* any nonzero
> `θ ∈ ℤ^{ℤ/n}` with entries of absolute value `< p` whose window syndromes vanish mod `𝔭`,
> paired against archimedean size through a Galois-stable product (norm/resultant of
> `f_θ(ζ^c)` over a stable frequency set `T`), with the archimedean side bounded through the
> ℓ²-mass (Parseval + AM–GM). Then:
>
> 1. **BCH floor for arbitrary integer coefficients** [THM-grade, same Vandermonde argument]:
>    `supp(θ) ≤ w ⟹ θ = 0`. So any certificate has mass `‖θ‖² ≥ supp ≥ w+1`.
> 2. Hence the per-harvested-valuation cost is `≥ (1/(2γ))·log₂(2(w+1))` bits
>    (slice-invariance, `norm_per_rung` §1, with `mass ≥ w+1`), against the conjectured truth
>    `≈ H/γ` bits. **The gap factor `log₂(2w)/2H ≈ log n` is exactly the log of the minimal
>    certificate support.** No choice of certificate, slicing, or rung schedule removes it.

This reproduces the audit's per-pair cap and extends it: the cap is not about *pairs*, it is
about *single certificates* — anything whose divisibility pattern is carried by one
bounded-integer vector pays the floor's mass.

### 1.2 The operation-class trichotomy: why no known collective construction evades it

A collective evasion needs an object built from several members whose divisibility pattern
survives while the mass collapses below the floor. Checked class by class:

| operation class | why it fails |
|---|---|
| **linear** (ℤ-combinations of member differences) | the combination is itself a certificate; if its support drops to `≤ w` the BCH floor forces it to be **zero** — divisibility survives but the object dies. (Equivalently: the difference lattice avoids all support-`≤w` vectors — which is just MDS-ness of the RS kernel, and the "flat full of low-support vectors" extremisers of the 0/1-points-in-a-flat problem are exactly what our flat cannot be.) |
| **multiplicative** (products of member norms, fibre-wide products, pairwise resultants) | valuations and log-norms are both additive: harvest and cost scale together, linearly in the member count. Checked for products, the fibre product `∏f_i(ζ)`, and pairwise `Res(f_i, f_j)` (which harvests the full window `w` but pays double degree — per-unit `2×` worse than the norm). |
| **determinantal** (interpolation matrices, `𝔭`-adic confluence) | the determinant's `𝔭`-valuation and archimedean size are both `≈ Σ(monomial degrees)`; the balance is `log p` vs `log(house) = log m` per degree unit, **independent of `w`** — collapses to the one-constraint threshold. (`collar` note §3.2.) |

Scope caveat, stated honestly: "irreducible" is relative to the mass-based (ℓ²) archimedean
bound. An argument controlling *individual conjugate sizes* (most conjugates forced tiny)
could in principle beat mass — but the measurement (`norm_per_rung` §2.3: real gas pairs at
82–94% of the AM–GM budget) says actual accidents have near-flat spectra, so there is no
slack of that kind where the gas lives. The honest net: **within everything the fifth source
currently is, the log n is a wall, not slack.** The collective spec (`collar` §4) therefore
cannot be met by algebra of the certificates; it needs an input of a different type — which
is what §2 and §4 look for.

## 2. The Littlewood–Offord dictionary — and a named exclusion falling out for free

(R★) is verbatim an **anticoncentration** problem:

> `Λ_max = max_z #{x ∈ {0,1}^n : Σ_a x_a·c_a = z}`, steps `c_a = (a, a², …, a^w) ∈ 𝔽_p^w` —
> **the moment curve on `μ_n`** — plus the weight-`m` slice. The challenge: concentration
> `≤ poly(n)/C(n,m)`-scale, i.e. essentially perfect anticoncentration at capacity.

Dictionary rows, each matching an existing corpus object:

| LO notion | corpus object |
|---|---|
| dissociated step set (all subset sums distinct) | **within-block injectivity** [THM] — each block's steps are dissociated |
| concentration of the full walk | `Λ_max` itself; "iterating determinism = the residue" (`injectivity_inequality` §3) = "does the union of dissociated blocks stay capacity-dissociated" |
| additive energy of the steps | the `R_k` / censusA quantities — the corpus's original excess question |
| Halász/Esseen analytic bound | **the global Fourier pincer half, verbatim**: the Esseen kernel is `Σ_a log\|cos(π f_ξ(a)/p)\|` with `f_ξ` of degree `≤ w` — *identical* to `global_fourier_pincer.md`'s mechanism `∫log\|2cos\| = 0`. |

Two consequences:

1. **Named-toolkit exclusion (same status class as the Crutchfield TM exclusion):** the
   analytic half of anticoncentration theory (Esseen, Halász, and everything routed through
   characteristic functions) *is* the pincered equidistribution route — vacuous short of
   `√p`. The pincer note excluded a mechanism; the dictionary upgrades it to excluding a
   literature.
2. **The inverse/structural half (Tao–Vu, Nguyen–Vu inverse Littlewood–Offord) is NOT
   excluded** — it does not route through the kernel — but it is calibrated to *polynomial*
   savings (concentration `≥ n^{−A}` ⟹ GAP structure of steps), and a `C(n,m)/n^A` bound is
   weaker than determinism at `m = n/2` (`2γn > A log n`). So: not barred, not sufficient.
   The genuinely open LO-side question, likely unposed: **inverse anticoncentration at
   exponential scale for algebraic step sets** — "if the moment curve on a multiplicative
   subgroup has concentration `≥ 2^{−εn}`, what structure follows?" Worth one lit-sweep
   question (Nguyen–Vu optimal inverse LO; Green/counting-Freiman at exponential scale;
   anything on 'anticoncentration of polynomial walks over finite fields').

## 3. Wronskian mini-facts [MEASURED-checked, 400/400 pairs at n=32, w=3, p=97]

For a collision pair, `W = σ_M'σ_{M'} − σ_Mσ_{M'}'` satisfies `W/(σ_Mσ_{M'}) =
Σ_{j>w}(p_j(M)−p_j(M'))/X^{j+1}`, so **`deg W ≤ 2m − w − 2`** — the pair's Wronskian loses
exactly the window (verified tight: every checked pair sits at `2m−w−2` exactly). And
`W = h²·(u d' − u' d)` with `h = gcd`, `d = u − v` (`W(hu,hv) = h²W(u,v)`, `W(u,v) = W(u,d)`
via `v = u−d`), giving `deg(ud'−u'd) ≤ 2t−w−2` and hence only `t ≥ (w+2)/2` — **half the BCH
separation lemma**; the Wronskian sees the window once, the Vandermonde sees it per-support.
Recorded as: locator-side derivative structure exists, is exactly window-sized, and is
*weaker* than the syndrome-side floor — one more entry for the encoding-duality ledger
(`collar` §4): the degree-loss lives on the locator side, the small coefficients on the
exponent side, and neither side has both.

## 4. The Yuan–Zhu bridge task — what the phase results are potentially FOR

Correction 20/21 (HANDOFF §1): Yuan–Zhu (arXiv 2605.07595v2, **PDF in repo:
`refs/2605.07595v2.pdf`**) prove correlated agreement for *random* codes via syndrome space +
low-weight witness + rank reduction; Crites–Stewart make LIST and MCA essentially equivalent
at small error. Our new machinery lives entirely on the syndrome side, and in the covered
strips (`norm_per_rung` §2.4: deployed Goldilocks, `γ ∈ (γ*, 0.207)`, pending audit) it gives
exactly the kind of statement (no unexpected low-weight vectors in syndrome kernels;
`Λ = Λ₀`) that plays the role randomness plays in Yuan–Zhu.

> **Task (source-verifier agent, high value, bounded):** read Yuan–Zhu §(rank reduction) and
> extract the *exact* hypothesis their argument needs from the code (not "random": the
> pseudorandomness property actually consumed — presumably a bound on low-weight codewords
> in shifted/punctured syndrome kernels). Then check whether, for `RS(μ_n)` in the covered
> `(γ, p)` strips, that hypothesis follows from: BCH floor + rigidity phase (`Λ = Λ₀`) +
> collar bound. If yes even for one deployed cell, the LIST-phase theorems transfer to an
> **MCA statement at deployed parameters** — the challenge's other half — through published
> machinery. If their hypothesis needs strictly more (e.g. distance of folded/interleaved
> codes), name the gap precisely.

**Escalation, repeated with new urgency:** the ePrint 2026/680 `p`-quantifier
(`heights` §7(f), still unresolved) is now *blocking*: whether the challenge fixes deployed
fields or quantifies over all split `p` decides whether the covered strips are challenge
cells or merely adjacent theorems. Someone must read the 680 PDF's formal statement.

## 5. Net

1. **[DERIV] The log n gap = log(BCH floor).** Any single-certificate, mass-bounded height
   argument pays `(1/(2γ))log₂(2w+2)` bits vs truth `H/γ`; the trichotomy (linear /
   multiplicative / determinantal) shows no standard collective construction evades it.
   The wall is now a theorem-shaped target: to beat it, produce an operation on certificates
   that preserves `𝔭`-divisibility patterns while collapsing ℓ²-mass — or abandon the
   certificate template.
2. **[DERIV] LO dictionary:** analytic anticoncentration ≡ the pincered Fourier route (named
   exclusion, free); inverse LO unexcluded but poly-calibrated; one new external question
   (exponential-scale inverse LO for algebraic steps).
3. **[MEASURED] Wronskian:** `deg W = 2m−w−2` exactly on all checked collisions;
   locator-side derivative structure = window-sized but floor-weaker; encoding-duality
   ledger extended.
4. **Bridge task posed:** extract Yuan–Zhu's consumed hypothesis; test against the phase
   theorems in covered strips → potential deployed-parameter MCA. Plus the 680-quantifier
   escalation, now blocking.
