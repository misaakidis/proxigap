# Lean status ledger — what is machine-checked, what is on paper, what is open

*2026-07-19. One honest map of the Lean formalization against the problem's
own structure (`notes/core_object.md` rungs; `notes/boneh_transcript.md` frame).
Anti-slop discipline: a claim is **[LEAN]** only if a `Proxigap/*.lean` theorem
carries it on the standard three axioms (`propext, Classical.choice, Quot.sound`),
`0 sorry`; **[PAPER]** = a genuine but not-formalized analytic argument;
**[OPEN]** = no proof anywhere. Numeric `verify_*.py` runs are corroboration,
never a proof — they do not upgrade a tag.*

## Legend and scope

- **[LEAN]** machine-checked, builds. The **abstract** reduction/list/fixed-`w`
  theorems carry only the standard three axioms (`propext, Classical.choice,
  Quot.sound`) — `#print axioms`-verified this session for every module in the
  fixed-`w`/rigidity block, and spot-checked on the spine (`depth_collapse`,
  `sum_listCount`, `EnergyDomain.ne_zero`). **Exception (honest):** the *concrete
  per-field certificates* (`Cartography.rung4/8/16`, `Instances.F97`,
  `Instances.KoalaBear`) discharge finite checks by `native_decide`, which adds
  compiler-trust axioms (`…_native.native_decide.ax_*`, i.e. `Lean.ofReduceBool`-
  style) beyond the three. The abstract theorems do **not** depend on these — see
  the integrity audit below.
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
| **1.** lists = fibers of `E_w` | `Locator.locator_agreement_card` + `agreement_card_le` (`X_z = \|L(f_z,δ)\|` both ways); `Moments.listCount`; `Rigidity.Ew`, `Rigidity.fiber` | **[LEAN]** — the fiber↔list bijection is now machine-checked (`Proxigap/Locator.lean`), not just the objects |
| **1′.** collision separation (L1 foundation): distinct colliding `m`-sets differ in `> w` positions (`\|M∖M'\| ≥ w+1`) | `FiberInjective.collision_separation` | [LEAN] — why the interior second-moment route dodges `√q`: collisions are root-counting constraints, not character sums |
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
| `m ≤ w ⟹ Λ_max = 1` (MDS/injective corner) | `FiberInjective.card_fiber_le_one` (via `Ew_eq_imp_eq`) | [LEAN] root-wired |
| **base-case `R_w` control**: fiber second moment `Σ_z X_z² = R_w` (collision count); base value `R_w = C(·,m)` (pure diagonal) for `m ≤ w` | `FiberInjective.fiber_sq_sum_eq_collisions`, `collisions_eq_diagonal` | [LEAN] root-wired — the exact value the geometric `R_w` asymptotics must reduce to |
| **Newton–Girard control**: power-sum feature ⟹ elementary-symmetric feature (char `> w`); so `E_w` and the `Esym` map have **coinciding fibers** (same `Λ_max`) | `FiberInjective.Esym_eq_of_Ew_eq`, `PowerSumRigidity.esymm_eq_of_psum_eq_le` | [LEAN] root-wired — char-dependent half; converse (`Esym ⟹ E_w`) is unconditional standard Newton. Validates `core_object.md`'s use of power sums |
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
- **Current attack** (`SESSION_2026-07-19_FINDINGS.md`, superseding the earlier
  geometric framing): the monodromy Layer 1 is now **closed by citation** (Katz
  *ESDE*, Prop 1.8.2 / Cor 8.5.3.1) `[CITED]`; `R_3(ℂ)` is in exact closed form,
  reducing (V) to an **excess** term that is a correlation between two consecutive
  FRI-tower levels. The operative proof shape is **tower induction on `v` (`s=2^v`)**.
  The multiplicative step `E(v+1) ≤ C·E v` is **[REFUTED]** (12/24 primes — an
  inhomogeneous char-0 lifting channel); the honest **affine** form and its
  logarithmic corollary are `[THM, Lean]` (`TowerInduction.tower_excess_affine`,
  `tower_excess_affine_log`). **Sole open input:** `TowerStepInterface.LiftingStep`
  — the per-level lifting is affine with absolute rate `C ≤ 1`, **uniform in the
  prime** (a *relative-quadratic* splitting/inertia bound in `ℚ(ζ_s)/ℚ(ζ_{s/2})`,
  local not global). **[OPEN]**, empirically favourable but thinly sampled with one
  missing channel (`tower_induction_lemma.md §9`).
  - **Conditional interface `[LEAN]`:** `TowerStepInterface.excess_le_{,log_,poly_}of_liftingStep`
    — `LiftingStep ⟹ E v ≤ B + A·log₂ s ≤ B + A·s`, i.e. the step lemma alone puts
    the excess inside the conjecture's `poly(s)` slack. Everything downstream is
    machine-checked; only `LiftingStep` is open. (Governing discipline, `FINDINGS
    §14.1`: **identities survive, mechanisms die** — build from the surviving exact
    structure, of which this Lean layer is the record.)
- **Track B** (certify FRI without the kernel): depth-collapse detector `[LEAN]`
  + conditional soundness `[PAPER/planned]` — sidesteps (V) for deployment.

## E. The condensate — the `z = 0` fiber, exact and machine-checked (2026-07-20)

The structural half of the two-fluid split. On `μ_s` the fiber of `E_w` over
`z = 0` is the set of `μ_{d₀}`-invariant subsets, `d₀` = least divisor of
`gcd(j,s)` exceeding `w`, of size `C(s/d₀, j/d₀)`.

> **Read the characteristic carefully.** The converse is a **characteristic-zero**
> theorem (`[CharZero K]`). It pins the fiber of the char-0 vanishing condition —
> i.e. the *condensate* — exactly. The **𝔽_p** fiber count `X(0)` is
> condensate + gas-at-zero, so (a)+(b) give only `X(0) ≥ C(s/d₀, j/d₀)` over 𝔽_p.
> Equality needs "no accidental subset lands at `z = 0`", which is **not proved**
> and is **false in general**: at `(s,j,w) = (32,6,2)` the condensate is `0` while
> `X(0)` is `64` at `p=193` and `32` at `p=449` — p-dependent, pure gas.
> `condensate_measurement.md` §1's `X(0) = C(s/d₀,j/d₀)` remains a **measured**
> small-λ statement, not a theorem. Equivalently (locator form) the condensate is
`{f | f(X) = h(X^d)}` — the **pullbacks along the `t`-fold FRI fold**.

| Object | Lean (`Proxigap/…`) | Status |
|---|---|---|
| (a) `μ_d`-invariant, `d > w` ⟹ `E_w = 0` | `Condensate.Ew_eq_zero_of_lt_orderOf` | [LEAN] isolated |
| (b) count: exactly `C(#G/d, j/d)` such `j`-subsets | `CondCount.card_invariant_subsets` | [LEAN] isolated |
| (b) general form: fibers of size `d` ⟹ saturated `j`-sets ↔ `(j/d)`-sets of base | `CondCount.card_saturated` | [LEAN] isolated |
| base lemma: Lam–Leung at the prime 2 | `Converse.vanishing_iff`, `…neg_mem_of_sum_eq_zero` | [LEAN] `ConverseBase.lean` |
| converse: `p_1..p_w = 0` ⟹ `μ_{2^T}`-invariant (`s = 2^v`) | `Converse.converse` | [LEAN] isolated |
| **char-0 fiber over `0` is exactly `C(s/d₀, j/d₀)`, on 2-power domains** | (a)+(b)+converse | **[LEAN]** |
| 𝔽_p fiber: `X(0) ≥ C(s/d₀, j/d₀)` | (a)+(b), any characteristic | **[LEAN]** |
| 𝔽_p fiber: `X(0) = C(s/d₀, j/d₀)` | needs "no gas at `z=0`" | **[OPEN]**, and *false* in general |

Notes that matter for reading these:

- **The converse is a 2-power statement and cannot be generalized.** It holds iff
  `s` is a prime power or squarefree with two primes, and is **false** otherwise —
  counterexample at `s = 30`, where `M = {ζ⁰,ζ¹,ζ¹⁰,ζ¹⁶,ζ²⁰}` is a `μ₃`-coset
  together with a *disjoint* `μ₂`-coset: `p₁ = 0` but `M` is invariant under no
  subgroup. Predicted from the mechanism (`μ_p`- and `μ_q`-cosets can be disjoint
  exactly when `μ_p·μ_q ≠ μ_s`), then verified on 15 values of `s` (all
  `s ≤ 30`; `s = 105` inconclusive) with no
  mispredictions. So `s = 2^v` being a prime power is not a convenience — it is
  what makes the statement true.
- Mathlib has **no** Lam–Leung and no theory of vanishing sums of roots of unity
  (confirmed by search), so `ConverseBase` is built from
  `cyclotomic_eq_minpoly_rat` / `degree_cyclotomic` / `minpoly.dvd`.
- Non-vacuity of `converse` checked by instantiation at `s = 4`, `M = {1,−1}`,
  `ζ = i` (`experiments/converse_lean_nonvacuity.lean`) — the hypotheses are
  satisfiable and the conclusion is not trivially true.

## E′. Char-0 excess vacuity on the 2-power (prize) domain (2026-07-21)

The `κ = 3` counterpart of the condensate, one level up: not the fiber over `0`,
but the **whole off-diagonal excess** of the fixed 4-fold
`V = {∑a_i = ∑b_i, ∑a_i² = ∑b_i²} ⊂ 𝔾_m^6`. `notes/thmL_N0_computation.md`
established computationally that V has **no isolated torsion points** and that its
only non-diagonal torsion locus is the ζ₃-triple coset (needs `3 ∣ n`); hence on
`n = 2^v` the char-0 excess is **exactly 0**. That 2-power vacuity is now
machine-checked.

| Object | Lean (`Proxigap/…`) | Status |
|---|---|---|
| **char-0 excess of V vanishes on 2-power domains** (two size-3 root-of-unity multisets with equal `∑ζ^{a_i}` and `∑ζ^{2a_i}` are equal) | `CharZeroVacuity.char0_excess_vanishes` | **[LEAN]** isolated, `0 sorry`, standard 3 axioms |

**Statement (as formalized).** For `ζ` a primitive `2^(v+2)`-th root of unity in a
`CharZero` field and multiplicity vectors `cA, cB : ℕ → ℤ` that are nonnegative,
supported on `range (2^(v+2))`, of total mass `3`, and satisfy
`∑ₖ cA_k ζ^k = ∑ₖ cB_k ζ^k` **and** `∑ₖ cA_k ζ^{2k} = ∑ₖ cB_k ζ^{2k}`, one has
`∀ k, cA k = cB k`. I.e. the only way two triples of `2`-power roots of unity share
their first two power sums is to be the same multiset — the excess is empty.

- **Proof (no Conway–Jones, as the note predicted).** The multiplicity difference
  `d = cA − cB` gives two vanishing sums; `ConverseBase.vanishing_iff` applied to the
  linear sum forces period `2^{v+1}`, and applied to the squared sum (frequencies in
  `μ_{2^{v+1}}` via `ζ ↦ ζ²`, primitive `2^{v+1}`-th root) forces period `2^v`. So `d`
  is constant on the 4-orbits `{r, r+2^v, r+2·2^v, r+3·2^v}`, and per orbit
  `4·d_r = (∑cA over orbit) − (∑cB over orbit) ∈ [−3, 3]` ⇒ `d_r = 0`. Reuses only the
  banked 2-power lemma `Converse.vanishing_iff`; the `ζ²`-primitivity is `IsPrimitiveRoot.pow`.
- **Scope / honesty.** This is the `κ=3` / triple case, and the **char-0** statement — it
  says every mod-`p` excess at `n=2^v` is a genuine `𝔭`-adic accident (both forms nonzero
  in `ℤ[ζ_n]`, both `≡0 mod 𝔭`), not a char-0 solution reduced. It does **not** bound the
  mod-`p` excess (the open `R_3 ≤ Cs³` face); it removes the char-0 contamination, matching
  `targetE_excess_classes.md`'s measured mod-`p` classes (verified accidents, e.g.
  `n=16,p=257`). General `κ` and general (non-2-power) `n` would need the full
  Conway–Jones `R₂,R₃` classification (`thmL_N0_computation.md` §4).
- **This does not touch (K).** It pins the *condensate*; at `w = Θ(s)` the
  condensate is `O(1)` and the open question is entirely the gas. See
  `condensate_findings.md` §4–5 for why that reduction is circular to test by
  measurement.

Also from this session, previously unlisted:

| Object | Lean (`Proxigap/…`) | Status |
|---|---|---|
| Interior bound via Fourier inversion (`Ŝ(ξ) = e_m`) | `interior_fiber_bound`, `…_choose` | [LEAN] isolated |

## E″. The Wick / fold-rung algebra layer (2026-07-21)

The deterministic complement of the `µ_excess=0` conjecture (`proof_completion_sweep.md`):
the exact ℤ-algebra of the fold rung and the rationality of the diagonal + condensate tower
measures. All `ring`/`norm_num`, no `decide` over `s`, no `sorry`.

| Object | Lean (`Proxigap/WickLayer.…`) | Status |
|---|---|---|
| fold-rung diagonal identity `64·D₃(s/2)−D₃(s)=42s³−135s²+124s` | `foldRung_diag` | **[LEAN]** `0 sorry` |
| rung-residual split `64·E(s/2)−E(s) = (signed moment)−(signed diagonal)` | `rung_residual_split` | **[LEAN]** `0 sorry` |
| `D₃(2^v)` order-3 recurrence (roots 8,4,2) = rationality, dominant pole `1/8` | `D3tower_rec` | **[LEAN]** `0 sorry` |
| `E_ℂ(2^v)` same recurrence = condensate-measure rationality | `Ectower_rec` | **[LEAN]** `0 sorry` |
| char poly `x³−14x²+56x−64=(x−8)(x−4)(x−2)` | `char_poly_factor` | **[LEAN]** `0 sorry` |

`lake build Proxigap.WickLayer` ✔ (801 jobs, 5.4 s, no warnings, standard 3 axioms). Targeted
imports `Mathlib.Tactic.{Ring,NormNum}` (repo OOMs on full Mathlib). The closed forms
`E_ℂ(s)=15s³−45s²+40s` (`E_closed`) and `D₃(s)=6s³−9s²+4s` (`D₃closed`) are pre-existing.
These three tower lemmas are steps 2,3,5 of the conditional-closure scaffold (§4 of that note);
only step 6 (`µ_excess=0`) remains open.

## E‴. The char-0 classification at **general `(m,w)`** (2026-07-21)

`notes/char0_general_mw.md` Theorem 1 — the general-parameter statement of which
§E′ (`m=3, w=2`) is the special case `m < d₀`. Now machine-checked.

| Object | Lean (`Proxigap/CharZeroGeneral.…`) | Status |
|---|---|---|
| **Theorem 1** (Fourier form): `d̂(j)=0` for `j=0..w` ⟺ `∑d=0` and `d` is `(n/d₀)`-periodic | `main` | **[LEAN]** `0 sorry`, standard 3 axioms |
| the induction (dyadic vanishing halves the period) | `tower` | **[LEAN]** |
| set form: `A,B` collide at level `w` ⟺ `𝟙_A−𝟙_B` is `μ_{d₀}`-invariant | `collide_iff_sets` | **[LEAN]** |
| Cor. 2, coset form: `A∖B` is a union of full `μ_{d₀}`-cosets | `coset_closed` | **[LEAN]** |
| Cor. 2, vacuity: `m < d₀` ⟹ **no collisions** (`A = B`) | `eq_of_collide_of_card_lt` | **[LEAN]** — contains `CharZeroVacuity`'s `(m,w)=(3,2)` case as `3 < 4 = d₀` |

**Statement (as formalized).** With `n = 2^(T+u)`, `d₀ = 2^T`, `n/d₀ = 2^u`, `ζ` a
primitive `n`-th root in a `CharZero` field, `d : ℕ → ℤ` `n`-periodic (i.e. a
function on `ℤ/n`), and `2^T` the least power of two exceeding `w`
(`hw : w < 2^T`, `hmin : ∀ t < T, 2^t ≤ w`):

```
(∀ j ≤ w, ∑_{k<n} (d k : K) * ζ^(j*k) = 0)
  ↔ (∑_{k<n} d k = 0  ∧  ∀ k, d (k + 2^u) = d k)
```

- **Faithfulness.** `hw`/`hmin` say exactly "`2^T = d₀`" (from the familiar
  `2^T ≤ 2w`, `hmin` is immediate). The theorem is proved for **arbitrary integer**
  `d`, not only `{−1,0,1}`-valued `d` — a *strengthening*: neither the paper proof
  nor this one uses the bound. `collide_iff_sets` specializes back to honest
  indicator differences `𝟙_A − 𝟙_B` of two equal-size subsets of `ℤ/n`, with the
  collision condition in its power-sum form `p_j(A) = p_j(B)`, `j = 1..w` (which is
  equivalent to the `e_j` form by Newton–Girard in char 0 — already banked as
  `PowerSumRigidity.esymm_eq_of_psum_eq_le`, **not** re-proved here; the `j = 0`
  Fourier coefficient is supplied by the `|A| = |B|` hypothesis).
- **Proof.** Exactly the note's induction, in coefficient form, reusing only the
  banked `ConverseBase.vanishing_iff`. `tower`: at depth `t` the datum is period
  `n/2^t`; folding `d̂(2^t) = 0` over residues collapses it to
  `2^t·∑_{r<n/2^t} d_r (ζ^{2^t})^r = 0`, and `ζ^{2^t}` being a primitive
  `(n/2^t)`-th root, the lemma halves the period. Largest usable `t` is `T−1 =
  ⌊log₂ w⌋` — the machine-checked reason the answer depends on `w` only through
  `⌊log₂ w⌋`. The easy direction is a geometric-series cancellation
  (`twisted_fold` with `q = ζ^{j·n/d₀} ≠ 1`). Only `j = 0` and the dyadic
  `j = 2^t` are consumed; all other `j ≤ w` are redundant, as the note predicted.
- **Non-vacuity** checked by instantiation at `n = 4`, `d₀ = 2`, `w = 1`, `ζ = i`,
  `M = {ζ⁰,ζ²}`, `M' = {ζ¹,ζ³}` (`experiments/char0_general_nonvacuity.lean`):
  hypotheses satisfiable, conclusion not trivially true.
- **Not formalized** (arithmetic bookkeeping on top, not new mathematics):
  Corollary 3's list size `Λ = C(A+B, A)` and `Λ_max = C(n/d₀, m/d₀)`, hence the
  `2^{1/γ}` bound and the KKH-boundary reading of §3 of the note; and Theorem 4
  (complement duality). These remain **[THM, paper + verified]**, not [LEAN].
- **Scope.** Characteristic zero and `n = 2^v`, as the note's Theorem 1. Says
  nothing about the mod-`p` gas. Builds standalone
  (`lake build Proxigap.CharZeroGeneral` ✔, 2745 jobs, ~10 s); isolated, not
  root-wired, targeted imports (`Proxigap.ConverseBase`,
  `Mathlib.Algebra.Ring.GeomSum`).

## Ledger drift (2026-07-20)

**This ledger is incomplete.** 28 of the 49 modules in `Proxigap/` are not listed
anywhere in it, including work from parallel sessions (`Char0Assembly`,
`Char0Count`, `Char0Fibre`, `CharZeroTriples`, `CosetVanishing`, `CurveDecoding`,
`CurveDichotomy`, `D3Assembly`, `DiagonalCount`, `EnergySumset`, `FibreCount`,
`Interleaving`, `KKH`, `ListToMCA`, `ParameterCard`, `Protocol`, `ProximityGap`,
`SelfInversive`, `Attack`, `Basic`, `Bracket`, `Challenges`, `Code`, `Interface`).
No status is assigned to those here because it has not been verified in this
session, and the legend's discipline is that **[LEAN] means checked, not
assumed**. Treat their absence as "unaudited", not as "unproved".

## Bottom line

Everything on the *reduction* and the *fixed-`w` / base-case* side is machine-checked
on standard axioms, and as of 2026-07-20 so is the **condensate** — the `z = 0`
fiber is now exactly `C(s/d₀, j/d₀)` by theorem rather than by measurement (§E).
Everything genuinely hard — the smooth-domain `LineKernel`, the quenched max-fiber
(V) at `w=Θ(s)`, Layer 2 — is `[OPEN]`, and the analytic inputs that bridge to it
(Weil, the Halász layer-cake, the geometry's E4/FKM step) are `[PAPER]`, not Lean.
No Lean theorem in this repo claims the prize, or any bound above Johnson on the
smooth domain, is settled.

**§E does not narrow the open problem.** Pinning the condensate exactly is a
statement about the *structural* fluid; at `w = Θ(s)` the condensate is `O(1)` and
`Λ_max` is set entirely by the gas. The gain is that one of the two fluids is now
certified, not that the gap shrank.

## Build hygiene notes

- `PowerSumRigidity`, `TiltedDecoupling`, `FiberInjective`, `TwoTierMCA` are
  **root-wired** (`Proxigap.lean`): that part of the build completes at **3053
  jobs** within the RAM budget (thread-limited). (Newton + Vieta + ℂ are the
  marginal imports; they fit.)
- **Correction (2026-07-20):** the earlier claim that "every module in this ledger
  is in the checked import closure — no orphan files" no longer holds. The §E
  modules (`Condensate`, `CondensateCount`, `ConverseBase`, `Converse`,
  `InteriorBound`) are deliberately **isolated** — each builds and is
  `#print axioms`-verified standalone, but they are not root-wired, to respect the
  targeted-import / OOM discipline. Isolation is build hygiene, not a weaker
  guarantee (see the legend).
- `lean_definitions_audit.md` records the def-level faithfulness check vs the PDF.

## Integrity audit (2026-07-19, library-wide)

Grep over all `Proxigap/*.lean`:

- **`sorry` / `admit` / `axiom` declarations: none** (the one `sorry` hit is the
  string "zero `sorry`" in an `EnergyIdentity` docstring).
- **`native_decide`: used only in the concrete finite-field certificates** —
  `Cartography` (generator-tower `rung4/8/16`) and `Instances.F97 / KoalaBear`
  (`L_card`, `G_card`, `fiber_two_to_one`, …). `#print axioms Cartography.rung4`
  confirms it carries `native_decide.ax_*` (compiler trust); these are legitimate
  decidable finite checks, but they are **not** the standard three axioms and are
  the repo's only trust surface beyond the kernel.
- **The abstract results do not touch it.** The reduction spine (`depth_collapse`,
  `mcaErrorLE_of_lineKernel_sharp`, the B-regimes), the list identities
  (`sum_listCount`, `EnergyDomain.*`), and the entire fixed-`w`/rigidity block are
  standard-three-axiom (`#print axioms`-verified). So "machine-checked on the
  standard axioms" is true for every mathematical claim in §§A–C; only the
  per-field *instantiation* certificates add `native_decide`.
