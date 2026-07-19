# Properties of (V): what the smooth-domain list research reveals about the residual

*2026-07-19. A synthesis note. (V) is the single open statement the whole
investigation converges on (`kernel_synthesis.md`, `higher_energy.md`,
`monodromy_w2_execution.md`). This note does not prove it; it characterizes the
object — what kind of statement (V) is, and the structural, quantitative, and meta
properties the research has surfaced — tagging each by epistemic status
([PROVED] / [MEASURED] / [ARGUED]).*

## The statement

> **(V).** On the moment curve `{(a, a², …, a^w) : a ∈ μ_s}` over `𝔽_p`, the joint
> `2k`-fold additive energies obey `R_k ≤ poly(s)·(D_k + N_k)` for all `k`, where
> `D_k ∼ k!\,s^k` is the multiset diagonal and `N_k = s^{2k}/p^w` the annealed main
> term. Equivalently: the Kummer-twisted exponential-sum family
> `P(ξ) = Σ_{a∈μ_s} ψ(ξ·(a,…,a^w))` has large geometric monodromy — its high
> moments concentrate at the annealed value.

## The window: one object, four lenses, converging

The research's organizing contribution is that (V) is the **same** statement reached
independently from four formalisms, with the classifications matching term for term:

| lens | (V) reads as | the split |
|---|---|---|
| additive energy | `R_k` = diagonal + annealed, no excess | diagonal `D_k` / gas `N_k` |
| algebraic geometry | large monodromy of `{P(ξ)}` | resonant `ξ` / generic `ξ` |
| coding theory | RS coset weights stay near-MDS | condensate / MDS backbone |
| anti-concentration | tilted-Halász reaches all moments | low-height dual / annealed |

`resonant character = coset condensate = diagonal energy = paired twist tuple = MDS
failure` is one object under four names. [ARGUED — the equivalences are exact where
checked (`k≤w`), conjectural as a full identity.] The convergence is itself evidence
that (V) is the right object, not a method artifact.

## Structural properties [PROVED]

1. **Localized to `k = w+1`.** Below `k = w+1`, (V) is elementary: pure twist
   orthogonality, *no geometry*. `R_k` is diagonal-exact for `k ≤ w` — `w` power
   sums pin `w` points. Machine-checked at `k=2` (`Proxigap/DiagonalEnergy.lean`,
   `R₂ = 2s²−s`); general `w` via Newton/Vieta (`Proxigap/PowerSumRigidity.lean`).
   So the entire difficulty is one stratum deep — the induction seed is `k=w+1`.

2. **Twist interference, not one sheaf.** The trivial-twist trace
   `T_0(ξ) = χ_2(ξ_2)g_ψψ(−ξ_1²/4ξ_2) − 1` is **rank 1 / abelian**
   (`monodromy_w2_execution.md §1`). The Gaussian law of `P` therefore cannot come
   from any single `T_j`; it is **interference** across the trace-function family
   `{T_j}` (FKM joint independence). The monodromy is *distributed* over the twist
   family — a subtler structure than one large-monodromy sheaf.

3. **The `√q` wall is the RH exponent.** Term-by-term Weil (`|P(ξ)| ≤ w√p`)
   overshoots the truth by exactly `p^{w/2}` (`lens_ag_combinatorial.md §1.2`). So
   (V) is intrinsically about **cancellation across ξ**, never the size of a single
   sum — which is *why* it is a monodromy statement and not an estimate, and why no
   single-sum bound of any flavor (power-sum, energy, Weil–Deligne) can reach it.

4. **Torus selection rule; the diagonal is twist-pairing resonance.** Simultaneous
   scaling acts on the matching variety, so the joint twist correlations vanish
   unless `Σj ≡ Σj′ (mod d)` — an exact symmetry cutting the tuple space by `d`.
   Within it, the diagonal `D_k` is *exactly* the pairing resonances: at `k ≤ w`
   the fourth-order formula (pairings − sum-resonance) assembles `R₂ = 2s²−s` on
   the nose (`monodromy_w2_execution.md §2–3`, verified to 1e−12). The condensate
   has an exact representation in the twist calculus, not just an asymptotic one.

5. **The resonant family is depth-collapse-degenerate.** Every word in a deg-≤m
   polynomial coset — by the locator correspondence, every extremal fiber word of
   every sector — has depth-`⌈log₂(w+1)⌉` fold variance **exactly zero**: after
   that many folds the surviving cross-terms drop below the level code degree and
   are absorbed (`direction_condensate_certified_fri.md`, iteration 4; verified
   exact for even/quarter/mixed words at two primes, generic words strictly
   positive). The carriers of (V)'s resonant part are *exactly* fold-tower-visible
   — the dual, detection-side face of the fold-invariance of the condensate.

6. **The ℓ∞ face transfers to RS lists losslessly.** The locator correspondence
   `f_z = −T_z` maps each fiber member `M` to the codeword `R_M = σ_M − T_z`
   agreeing with `f_z` on exactly `M`, and every codeword at agreement `≥ m`
   arises this way at agreement exactly `m`: `X_z = |L(f_z, δ)|` **with equality
   in both directions**. Theorem and proof (a short interpolation/degree argument;
   fixing `E_w(M)=z` fixes the top `w` coefficients of the locator, leaving exactly
   `k = m−w` free — a degree-`<k` message): [`locator_correspondence.md`].
   Corroborated on the nose (6=6, 15=15, 22=22 at `s/√p = 1.00`,
   `fiber_word_visibility.py`). So (V)'s ℓ∞ consequences hit the list grand
   challenge with no slack in either direction. *(Was tagged [PROVED] on the three
   measurements alone with the correspondence unstated; the theorem now backs it.)*

## Quantitative properties [MEASURED]

*(All corroborated independently in `experiments/verify_monodromy_w2_crosscheck.py`
and `monodromy_exponent_*.py`; `experiments/subgroup_vinogradov.py`,
`gaussian_law.py`.)*

7. **Tight, with the right constant.** `R_k = D_k + N_k` to ~1% across `k`; `P/√s`
   is a standard complex Gaussian (excess kurtosis ≈ 0, `R_k/s^k → k!`). (V) holds
   *tightly* — the "structured code = random code" (Katz) signature. It is not a
   slack inequality with room to spare; the poly is `O(1)`.

8. **One √ below Weil at the first stratum.** The generic (`d ≥ 3`) `k = w+1 = 3`
   cohomological weight sits at `~p^{5/2}` — strictly between naive `p²` and
   pointwise-Weil `p³`. One genuine square root of cancellation, real and
   measurable. (Log-log regression: `d=3` rms slope `2.34 → 2.52` toward `5/2` as
   `p` grows; paired class `4.05 ≈ 4`, validating the method.)

9. **Twist-order-sensitive; the quadratic twist is degenerate.** `d = 2` (Legendre
   → **Salié** sums) has *smaller* monodromy and *extra* cancellation
   (`~p^{1.7}`, erratic), not the generic `p^{5/2}`. So (V)'s generic law needs
   `d ≥ 3`; the quadratic case must be excluded from any generic fit. (V) is **not
   uniform in the twist order.**

10. **Dense-supported.** At the prize shape `s ≈ √p`, ~93–97% of `R_k − N_k` lives
    on the dense stratum (all `ξ_j ≠ 0`), flat in `k ≤ 6`; sparse/fold strata are
    cheaply priceable (OSV). So (V) cannot be reduced to the fold/sparse structure —
    the hard part is the generic dense sum.

11. **The deviation from joint independence is a perturbation, not a bulk effect.**
    The non-paired sum-resonant twist tuples — the first objects orthogonality
    cannot compute — contribute only 2–5% of `R₃` at toys. (V) is quantitatively
    the statement that this perturbation never grows.

12. **Sector anatomy of the diagonal's ℓ∞ shadow.** The argmax fiber is NOT
    always `X_{(0,0)}`: at `v₂(p−1)`-rich primes the quarter (`{a, ia}`, killing
    `p₂` pairwise) and mixed sectors out-count the even sector (22 vs `X₀ = 15`
    at n=24, in both the `A>1` and `A<1` regimes; `tower_detector.py`). "Argmax =
    largest structured sector," `v₂`-gated — the condensate that (V) must
    subtract has anatomy beyond the even/Lam–Leung part, but ALL sectors share
    the deg-≤m coset form (hence property 5 catches them uniformly).

13. **Regime dichotomy for the ℓ∞ consequence.** Fibers threaten lists only in
    the condensate regime `A ≲ 1`. At `A > 1` the gas dominates: adversarial
    search reaches within 2× of the extremal fiber word with fully generic fold
    statistics, and annealed pricing covers everything
    (`fiber_word_visibility.py`, n=24/𝔽₅₇₇). (V)'s ℓ∞ bite — and the need for
    any detector — is exactly the `A ≲ 1` side, which is where the deployed
    AMBER band sits.

## Meta properties [ARGUED]

14. **Factorization-blind energy, factorization-sensitive condensate.** The energies
   and the Halász assembler depend only on `|μ_s|` (blind to how `s` factors), but
   the diagonal/condensate `D_k` it must subtract is factorization-dependent
   (odd-prime `μ_q` cosets give cheap joint vanishing). Consequence: factorization-
   blind tools alone cannot be the whole proof — the 2-power / Lam–Leung–Sivek
   structure must enter through `D_k`, not through the analytic assembler.

15. **Universal wall.** (V) is not only the prize (`w = Θ(s)`) residual — it is
    also the floor on sharpening the fixed-`w` bound. The `~s²` gap between the
    proved fixed-`w` bound and the annealed truth (`fixed_w_constants.md`) is the
    *same* object: the near-maximal-`ξ` count = low-height dual codewords =
    `μ_d`-coset condensate = higher `R_k` (`k > w`). So (V) obstructs *every*
    improvement at *every* `w` — one wall, not a family of separate hard cases.

16. **Falsifiable and located — and the Layer-1 criterion is now DISCHARGED.**
    (V) stopped being "[NOT FOUND] accidental count" when it became a specific
    finite observable: the `k = w+1` twist-isotypic `H_c` weights, with the sharp
    criterion *"if any component sits at `p³` rather than `p^{5/2}`, (V) fails and
    there is an accidental family."* **That test has now been passed, not left
    open:** property 19 bounds every non-paired class by `C·p^{5/2}` with `C`
    absolute, so no component can sit at `p³` — modulo the residual write-up /
    citation tasks recorded there, of which E4's derivation has since been sourced
    to Laumon 2.3.3.1(iii) (`c64c04a`) and the determinant square-root twist was
    retracted as unnecessary (`88eb08b`). So "located" now buys a *discharged*
    Layer-1 obligation plus a sharply posed Layer-2 one (properties 20–21), **not**
    a pending numerical test. Because monodromy is a property of the family (not of
    one `p`), the same package still doubles as a **field-uniform security audit**.

17. **The protocol face is strictly weaker than (V).** Per-round FRI consumes
    the *average-over-challenge* face — proven (B8 + rung identity) — plus the
    condensate, which is enumerable (Sivek tower) AND depth-collapse-visible
    (property 5, at zero query cost since the verifier can fold opened antipodal
    pairs at self-chosen challenges). (V) proper — the worst-case ℓ∞ face — is
    needed for the list grand challenge; deployed soundness can be *engineered
    around it* (`notes/direction_condensate_certified_fri.md`). The residual for
    the protocol route is the moderate-persistence middle band, sandwiched
    between two proven wings.

18. **Larsen leverage: jointness is the only gap.** The moment inputs a
    big-monodromy classification needs are already in hand — `M₄ → 2` measured
    tightly, `R₂` machine-checked. If `P` were the trace of a single local
    system, Larsen's alternative would convert that one moment into big
    monodromy, hence ALL moments, closing (V) without per-`k` work. The entire
    remaining difficulty is that the monodromy is *distributed* across the twist
    family `{T_j}` (property 2): what is missing is a **joint Larsen
    alternative** for an interference family — one theorem-shape, not a ladder
    of estimates. The `d = 2`/Salié degeneracy (property 9) matching the known
    sheaf classification is end-to-end evidence that this dictionary is correct.

## Addendum (same day, post-A0): three properties that finished Layer 1

19. **[PROVED] Per-class near-orthogonality is a THEOREM, uniform in `d`.**
    Every non-paired class obeys `|F(J;J')| ≤ C·p^{5/2}` with `C` absolute:
    FKM Prop 1.1 (constants depend only on conductors, never on character
    order — verified verbatim from source) + the monodromy package for the
    twist family: each `𝓕_j` geometrically irreducible (exact 2nd-moment
    identity), `G_geom ⊇ SL₂` (M₄ = 2 by Larsen; dihedral excluded;
    finite branch killed by the order-`p` wild inertia element), pairwise
    twist-distinct (exact cross-moment + the sharp `2√p` Jacobi bound —
    constant saturated at exactly 2.000), `det 𝓕_j = Kummer(j) ⊗
    L_{ψ(−1/4t)}` with the wild factor j-independent — whence the torus
    selection rule (P4) is *derived sheaf-side*. (`notes/a0_monodromy_family.md`,
    `notes/a0_closures.md`; `p ≥ 7` hypothesis vacuous in practice.)

20. **[MEASURED] Layer 2 is genuine mixing.** The class phases
    equidistribute (all low circular harmonics at the `1/√N` level, `d` up
    to 62) and are NOT Gauss-monomial-shaped (registered two-sided test
    refuted the natural candidate law). No reduction to classical
    Gauss-angle equidistribution: the open statement is honest joint
    mixing over the coset.

21. **[ARGUED] The polarity flip.** In the two-layer form the geometry is
    `d`-free and `d` appears only as the size of the averaging set — the
    growing parameter of the original problem sits on the *favorable* side
    of a C&E-type asymptotic, unlike every earlier formulation (where it
    drove rank/Swan growth). (V)'s seed is now: per-class [PROVED] ×
    coset-mixing [OPEN].

## One-line characterization

(V) asserts the **structured** subgroup moment-curve exponential-sum family has as
much monodromy as a **random** one — equivalently, develops **no accidental
cancellation-deficit** beyond the diagonal at any order. The research shows it is
*elementary below `k=w+1`*, *tight and one-√-below-Weil at the first stratum*,
*interference-driven*, *dense-supported*, *degenerate for quadratic twists*, and the
**single wall** behind both the prize and every constant that cannot be sharpened.
Its resonant carriers are *exactly enumerable and exactly fold-tower-detectable*
(depth collapse), its ℓ∞ face transfers to RS lists *losslessly*, its bite is
confined to the *condensate regime `A ≲ 1`* — and the protocol face deployed FRI
consumes is *strictly weaker* and largely proven. With Layer 1's per-class bound
now a theorem (property 19), the `p³` falsification criterion is **discharged**;
what remains is **Layer 2: joint mixing of the class phases over the coset** —
sharpest form, a **joint Larsen alternative for the twist family**. Not an
amorphous conjecture, and no longer a pending numerical test. The package still
doubles as a field-uniform security audit. Operative plan:
[`plan_V.md`](plan_V.md).

## Status of the properties

| # | property | status |
|---|---|---|
| 1 | localized to `k=w+1` (diagonal-exact `k≤w`) | **[PROVED]**, Lean at `k=2` |
| 2 | twist interference, `T_0` rank 1 | **[PROVED]** (orthogonality) |
| 3 | `√q` wall = RH exponent | **[PROVED]** (dimension count) |
| 4 | torus selection rule; diagonal = pairing resonance | **[PROVED]**, verified 1e−12 |
| 5 | resonant family depth-collapse-degenerate | **[PROVED]** (elementary), verified exact |
| 6 | ℓ∞ ⇄ RS-list transfer lossless (`L = X_z`) | **[PROVED]** + [MEASURED] exact |
| 7 | tight, `O(1)` constant, Gaussian law | [MEASURED] |
| 8 | first stratum `~p^{5/2}` (generic) | [MEASURED], cross-checked |
| 9 | quadratic twist (`d=2`) degenerate | [MEASURED], cross-checked |
| 10 | dense-supported | [MEASURED] |
| 11 | joint-independence deviation ≤ 5% of `R₃` | [MEASURED] |
| 12 | sector anatomy: argmax = largest structured sector, `v₂`-gated | [MEASURED] |
| 13 | ℓ∞ bite confined to `A ≲ 1` (two-fluid scoping) | [MEASURED] |
| 14 | blind energy / sensitive condensate | [ARGUED] |
| 15 | universal wall (prize = fixed-`w` floor) | [ARGUED] |
| 16 | falsifiable & located; Layer-1 `p³` criterion **DISCHARGED** by 19; audit-dual | [ARGUED] / by construction |
| 17 | protocol face strictly weaker than (V) | [ARGUED], wings [PROVED] |
| 18 | Larsen leverage: jointness is the only gap | [ARGUED] |
| 19 | Layer 1: per-class bound, absolute constant, d-uniform | **[PROVED]** (FKM + A0 package) |
| 20 | Layer 2 = genuine mixing (not Gauss-shaped) | [MEASURED] |
| 21 | polarity flip: growing d helps in the two-layer form | [ARGUED] |
