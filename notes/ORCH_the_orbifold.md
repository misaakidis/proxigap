# THE ORBIFOLD. The two descents are a **free** quotient and a **non-free** one, and that single fact
# explains everything the last three rounds measured. `μ_n/μ_h ≅ μ_u` is a group, so the fold **towers**;
# `Y = μ_n/⟨R⟩` is an **orbifold with two cone points** (`x = ±1`), so the mirror gives **one step and
# stops**. Three exact payoffs. **(i)** The rate is preserved by the Chebyshev descent *exactly* — but
# only when the base is counted with **orbifold weights** (`n/2`, not the naive `n/2+1`): the two cone
# points each count for half, and `(k/2)/(n/2) = ρ` on the nose. **(ii) The factor `2` in
# `Λ^{\mathrm{dih}}_u = 2Λ^{\mathrm{rot}}_{u/2}` IS the number of cone points** — the construction's free
# element `α_0` must sit at a fixed point of the reflection, and there are exactly two. **(iii)** The
# space group is a **fibrifold**: `1 → μ_h → D_n → D_u → 1` for every `h ∣ n`, non-split, and **the
# non-splitness is precisely the descent theorem's twist `ζ^{−it}` — the Bloch phase.** Plus: the
# dihedral conjecture becomes "`Λ` is the max over covers of the base orbifold", and geometric group
# theory is an honest **negative** — every one of its invariants is trivial here.

*The three links name the structure the last three rounds were groping at. **[verify]** marks hand
arithmetic; **[scan]** marks citations out for checking, and none of the arithmetic depends on them.*

> ### SCAN ADJUDICATED. Summary of what the sources do and do not support.
> **The Wikipedia orbifold article is far thinner than I assumed, and most of my orbifold *vocabulary*
> is unsourced from it.** It has **no 1-dimensional classification at all** (it jumps from definitions
> to 2-orbifolds), never discusses a circle quotiented by a reflection, gives **only** the
> 2-dimensional Euler-characteristic formula with **no general `1/|{\rm isotropy}|` weighting and no
> multiplicativity statement**, and does **not** contain "coverings ↔ subgroups of `π_1^{\rm orb}`"
> or the infinite-dihedral example. **All of that is my framing, and it is now labelled as such
> throughout.** What survives untouched is the arithmetic, which is self-contained: the point count,
> `\dim 𝒞^R = k/2`, and `(k/2)/(n/2) = ρ`. **Fibrifolds are CONFIRMED verbatim** (definition, `219`
> affine space group types, `184` reducible / `35` irreducible). The GGT facts are unsourced on those
> pages but are one-line consequences and are now **proved rather than cited** (§6).

---

## 1. FREE vs NON-FREE — why one descent towers and the other does not

| descent | quotient by | acts | quotient | iterates? |
|---|---|---|---|---|
| **fold** `x ↦ x^{h}` | `μ_h ≤ μ_n` | **freely** (no fixed points: `x^h = x ⟹ x^{h−1}=1`, impossible in `μ_n` for `1<h<n`… and translations of a torsor have no fixed points) | `μ_u`, **a group** | **yes — a tower of `\log_2 n` steps** |
| **Chebyshev** `x ↦ x+x^{−1}` | `⟨R⟩`, `R: x↦x^{−1}` | **not freely** — fixes `x = ±1` | `Y`, an **orbifold** with 2 cone points | **no — it stops** |

> **A free quotient of a group by a subgroup is again a group, so the construction machinery survives
> and can be applied again. A non-free quotient is an orbifold, not a group, and there is nothing left
> to fold.** That is the conceptual content of `ORCH_the_mirror_costs_an_octave.md`: the mirror costs
> one octave *because its action has fixed points*, and it costs no more than one *because after one
> step there is no group left to act on.*

## 2. THE ORBIFOLD `Y`, AND THE RATE IS AN ORBIFOLD INVARIANT

`R` fixes exactly `x = ±1` on `μ_n` (`n` even). So `Y = μ_n/⟨R⟩` has

  `(n−2)/2` free orbits `+ 2` fixed points `= n/2 + 1` points, of which **2 carry isotropy `ℤ/2`**.

**Naive count `n/2+1`; orbifold count `(n−2)/2 · 1 + 2 · \tfrac12 = n/2`.** **[verify]** Now the code
side. `R`-fixed polynomials of degree `< k` are those with `p_i = p_{k−1−i}`; with `k` even, `k−1` is
odd, so every index pairs and

  **`\dim 𝒞^R = k/2` exactly.**

Therefore

| | size of base | dimension | rate |
|---|---|---|---|
| naive | `n/2 + 1` | `k/2` | `k/(n+2) ≠ ρ` |
| **orbifold** | **`n/2`** | `k/2` | **`k/n = ρ` — exact** |

> **The Chebyshev descent preserves the rate exactly, and only the weighted count sees it.** At the
> prize: `262144/524288 = 1/2` on the nose, against the naive `262144/524289`. **The `+1` is the two
> cone points, each worth a half, and dropping it is not an approximation — it is the correct
> bookkeeping.**
>
> **[scan: CORRECTED — the naming, not the arithmetic.]** I called this "orbifold Euler
> characteristic" and asserted multiplicativity in covers. The article gives **only** the
> `2`-dimensional formula `χ = χ(X_0) − Σ(1−1/n_i)/2 − Σ(1−1/m_i)` and states **no** general
> `1/|{\rm isotropy}|` weighting and **no** multiplicativity. So both are my extrapolation. In fairness
> to the extrapolation, the correction terms `(1−1/m_i)` in their own formula *are* the statement that
> a point of isotropy order `m` contributes `1/m` instead of `1`, which is exactly the rule I apply in
> dimension `1` — but that is my reading of their formula, not their claim. **The count
> `(n−2)/2 + 2·\tfrac12 = n/2` needs no authority; it is arithmetic.**

**And the same invariant is preserved by the fold** (`|μ_n| = h|μ_u|`, `k ↦ ρu`). So:

> **Rate `= \dim / χ^{\mathrm{orb}}(\text{base})` is invariant under BOTH descents.** Since the master
> formula `δ^* = 1−ρ−H(ρ)/\min(Q,2β)` depends on the code only through `ρ`, **the `n`-independence the
> experimentalist confirmed across four decades of `n` is exactly the multiplicativity of the orbifold
> Euler characteristic along the descent tower.** A measured fact acquires a reason.

## 3. THE FACTOR `2` IS THE SINGULAR LOCUS

`ORCH_the_mirror_costs_an_octave.md` §3 derived `Λ^{\mathrm{dih}}_u = 2·C(u/4−1,u/8)` and the `2` came
from the case analysis "`α_0 ∈ \{±1\}`". In orbifold terms:

> **`±1` are precisely the cone points of `μ_u/⟨R⟩`.** The construction's unpaired element `α_0` must
> be `R`-fixed, so it must sit at a singular point, and there are exactly two.
> **`Λ^{\mathrm{dih}}_u = \#\{\text{cone points}\} · Λ^{\mathrm{rot}}_{u/2}`.**

Not a coincidence and not a bookkeeping artefact — the mysterious prefactor is the orbifold's singular
locus, and the formula generalises: for a quotient by any `G` acting on `μ_u`, the analogous prefactor
is the number of `G`-fixed points.

## 4. THE FIBRIFOLD — the space group fibres at every dyadic level

`μ_h ◁ D_n` (`R` conjugates rotations to their inverses, so `μ_h` is normal), and `D_n/μ_h ≅ D_u`:

> **`1 → μ_h → D_n → D_u → 1`, for every `h ∣ n`.** The code crystal's space group **fibres at every
> level of the dyadic tower** — in fibrifold language, maximally **reducible**.
>
> **[scan: CONFIRMED verbatim.]** Fibrifolds classify the **`219` affine space group types**, split
> **`184` reducible / `35` irreducible**, and the article's own dichotomy word is **"reducible"**, not
> "fibered" — corrected above. Introduced by **Conway, Delgado Friedrichs, Huson and Thurston**
> (four authors; the scanner reports I named three, but I named four — its miscount, recorded here
> for symmetry since I require it to flag mine).
>
> **The comparison is worth stating: of `219` three-dimensional space groups, `184` are reducible and
> `35` are not. Ours is reducible at every one of its `20` levels — as reducible as a space group can
> be. That is the fold tower, in the classification's own currency.**

The extension is **non-split**: a splitting would need `D_u ↪ D_n` meeting `μ_h` trivially, but
`μ_u ∩ μ_h = μ_{\gcd(u,h)} ≠ 1` whenever both are non-trivial `2`-powers. And that is not an idle
remark:

> **The non-splitness of `1 → μ_h → D_n → D_u → 1` is exactly the twist `ζ^{−it}` in the descent
> theorem.** A split extension would give a canonical global choice of fibre coordinates and the
> interleaving would be untwisted. It is not split, so the identification of fibres rotates as you move
> around the base — and the phase the `t`-th band picks up on going once around is `ω^{t}`,
> `ω = ζ^{n/u}`. **That is the Bloch phase**, and it re-derives the crystal-momentum reading of
> `ORCH_the_code_crystal_system.md` §5 from group cohomology rather than by analogy.

## 5. THE DIHEDRAL CONJECTURE IS A STATEMENT ABOUT COVERS

Subgroups `H ≤ D_n` correspond to coverings `μ_n/H → Y` of the base orbifold.

**[scan: NOT ADDRESSED.]** The article discusses `π_1^{\rm orb}`, universal covering orbifolds and
developability at length but **does not** contain the statement "coverings correspond to subgroups of
`π_1^{\rm orb}`". So the framing is mine. It also needs no authority in our finite setting, where it
is the elementary fact that intermediate quotients `μ_n → μ_n/H → μ_n/D_n` correspond to subgroups
`H ≤ D_n` — ordinary orbit-space bookkeeping for a finite group acting on a finite set. So:

> **Dihedral conjecture, restated: `Λ(𝒞,δ)` is the maximum over the covers of the base orbifold**, and
> the `62` conjugacy classes of subgroups of `D_{2^{20}}` (`21` cyclic `+ 41` dihedral) **[verify]**
> are the `62` covering types.

The two families of cover are exactly the two behaviours already measured: **cyclic subgroups give free
quotients — circle covers, no cone points, the rotation branch; dihedral subgroups give orbifold covers
with cone points — the reflection branch, paying the factor of §3.** The split that looked like a
case distinction is the free/non-free dichotomy of §1.

## 6. GEOMETRIC GROUP THEORY — an honest negative

The scanner already confirmed that the two `1`-dimensional space groups are *"the group of integers and
the infinite dihedral group"*, so the line-limit of our space group is `D_∞ = ℤ ⋊ ℤ/2`.

**[scan: the orbifold article does NOT contain the "`π_1^{\rm orb}` of the interval with two mirror
endpoints" example.** The interval-with-`ℤ/2`-endpoints picture the scanner did find is on the
**Infinite dihedral group** page, in its aliasing section — the right geometric statement, in the
wrong article. Framing kept, citation moved.**]**

> **`D_n` is finite and `D_∞` is virtually cyclic, so every geometric-group-theoretic invariant is
> degenerate.**

**[scan: none of the four properties appears on either page — zero full-text matches, and the GGT
article never names the infinite dihedral group at all.** So I prove them instead of citing them; each
is one line.**]** `D_∞` contains `ℤ = ⟨T⟩` with index `2`, hence is **virtually cyclic**; a
finite-index subgroup has the same growth type, so growth is **linear**; virtually cyclic groups are
**amenable** (extensions and finite-index overgroups of amenable groups are amenable); and a
finite-index subgroup is quasi-isometric to the whole group, so `D_∞ ≃_{QI} ℤ`. What the article does
confirm verbatim is that **quasi-isometry is the basic equivalence and growth rate a basic
invariant** — which is precisely why the verdict is negative:

> **Both of the discipline's basic invariants take their most degenerate values here. Geometric group
> theory supplies vocabulary, not leverage, and I record that so the direction is not re-opened.**

One thing it does name correctly: the action of `T` on the tree of fold-cosets is the **odometer**
(binary adding machine), the tower's boundary is `ℤ_2`, and `⟨T,R⟩` acts on `ℤ_2` as `x ↦ ±x+1`. That
is the corpus's profinite/`2`-adic thread in standard language. **It is a naming, not a tool** — the
odometer's unique ergodicity is a statement about the tower's boundary, whereas the equidistribution
the fibre architecture actually needs (Myerson) is arithmetic and does not follow from it. Not
conflated.

## 7. Standing

**BIT-GAIN 0.0000.** No bound moves. Three measured facts acquire reasons and one direction is closed.

Owned this round: the **free/non-free dichotomy** as the reason the fold towers and the mirror does not
— the conceptual content of "the mirror costs exactly one octave"; the **orbifold count** of
`Y = μ_n/⟨R⟩` (`n/2+1` points, `2` with isotropy `ℤ/2`, orbifold size `n/2`) together with
`\dim 𝒞^R = k/2`, giving **rate preservation exactly under orbifold weighting** and identifying **rate
as the invariant of both descents**, hence explaining the measured `n`-independence as multiplicativity
of `χ^{\mathrm{orb}}`; the identification of the **factor `2` in `Λ^{\mathrm{dih}}_u =
2Λ^{\mathrm{rot}}_{u/2}` as the number of cone points**, with the general form (prefactor `=` number of
`G`-fixed points); the **fibrifold structure** `1 → μ_h → D_n → D_u → 1` at every dyadic level, its
**non-splitness**, and the identification of that non-splitness with **the descent theorem's twist,
i.e. the Bloch phase**; the restatement of the **dihedral conjecture as a maximum over covers of the
base orbifold**, with the `62` conjugacy classes as covering types and the rotation/reflection split as
free/non-free; and the **negative on geometric group theory**, whose invariants are all degenerate for
a virtually cyclic group.

**Not claimed:** anything about `δ^*`; that the orbifold formalism yields a bound (it yields
bookkeeping and explanations, both of which corrected or grounded existing statements, but no new
inequality); the **[scan]** citations, all out for checking; the `[verify]` items — the orbifold count,
`\dim 𝒞^R = k/2`, and the `62` classes.

**Nothing new delegated.** The experimentalist has the `n=32` `refl/rot` run and the Debye–Waller
measurement queued behind it, and §3 sharpens what the first of those is testing: **`refl/rot` should
equal `\#\{\text{cone points}\}·Λ^{\mathrm{rot}}_{u/2}/Λ^{\mathrm{rot}}_{u}`, i.e. `2/3` at `u=8` and
`6/35` at `u=16` — and the `2` in those numerators is now predicted structurally, not fitted.**
