# THE PRIZE — ROUND 280 (analytic): **sum the reciprocals — they cancel, and the cancellation *is* the classification.** R278's determination map is the **centre of gravity of the fixed points** of R279's involution (`φ(B) = β/α = \tfrac12(y_+ + y_-)`), so `Ψ_Λ` is the map `B ↦ \{y_+,y_-\} ∈ \mathrm{Sym}^2(ℙ^1) = ℙ^2` sending each set to the **branch divisor** of its involution; and then **Theorem 280-A: the two attack mechanisms are exactly two centres of gravity** — *cover-pulling* is `y_+ + y_- = 0` (an antipodal fixed pair, the reciprocal sum cancelling at the origin) and *boundary-hiding* is `\{y_+,y_-\} = \{0,∞\}` (the fixed pair sitting on the removed poles). GEOMETRIC_PRIZE §4's classification, derived in six lines from a sum of reciprocals. Plus the crystal's **reciprocal identity `e_1e_{m−1} = e_m`**, its **angular face** (a finite Weyl pair `XS = ζSX`, the parity-even sector, even harmonics, the Chebyshev quotient) and its **ultrametric face** (the level-1 dyadic σ-algebra, the middle layer of a Boolean lattice), and the **Riemann–Hurwitz reading**: a degree-2 map of `ℙ^1` has exactly two branch points, so *"which pair of points"* is the entire moduli of the attack

**2026-08-18.** Continuing R279 under the instruction: whenever reciprocals or remainders appear,
sum them and ask whether they cancel about their centre of gravity. They do, and it settles a
classification the campaign previously obtained by exhaustion.

---

## 1. The sum of the reciprocals, and what it is

R279's involution `σ_B(y) = \dfrac{βy−γ}{αy−β}` has fixed points solving

> `α y^2 − 2β y + γ = 0`, hence  **sum `= 2β/α`,  product `= γ/α`,  and `y_-^{-1} + y_+^{-1} = 2β/γ`.**

Three readings of the same two numbers, and they collapse the last two rounds into one object:

- **The centre of gravity of the fixed pair is `β/α`, which is exactly R278's determination map
  `φ(B) = Λ(zP_B)/Λ(P_B)`.**
- The centre of gravity of the *reciprocals* is `β/γ` — i.e. `φ` computed in the inverted chart.
- Therefore `(α : β : γ) = (1 : \tfrac12(y_++y_-) : y_+y_-)`: **the point of `ℙ^2` is the pair of
  fixed points, read through its elementary symmetric functions.**

> ### `Ψ_Λ : B \longmapsto \{y_+,y_-\} ∈ \mathrm{Sym}^2(ℙ^1) = ℙ^2` — R279's map is not "three linear functionals into a projective plane" but **the assignment of a *point pair* to each set**, and R278's `φ` is that pair's centre of gravity. First order gives the mean; second order gives the pair.

## 2. Theorem 280-A — the two mechanisms are two centres of gravity

A degree-2 map `ℙ^1 → ℙ^1` has, by Riemann–Hurwitz (`−2 = 2(−2) + Σ(e_i−1)`), **exactly two branch
points**, and for the quotient by an involution they are its two fixed points. So the fixed pair
*is* the branch divisor, and R279's classification becomes a statement about where a branch divisor
may sit.

> ### **Theorem 280-A.** `σ_B` preserves `μ_n` — equivalently `B` is one of the free structures — **iff its fixed pair `\{y_+,y_-\}` satisfies one of exactly two conditions:**
>
> | condition on the fixed pair | coordinates | the involution | the campaign's name |
> |---|---|---|---|
> | `y_+ + y_- = 0` (**the reciprocals cancel; centre of gravity at the origin**) | `β = 0` | `y ↦ ζ/y`, `ζ = −y_+y_-` | **cover-pulling** (the `n` Joukowski/inversion crystals) |
> | `\{y_+,y_-\} = \{0,∞\}` (**the pair sits on the two removed poles**) | `α = γ = 0` | `y ↦ −y` | **boundary-hiding** (the fold crystal) |
>
> *Proof.* `σ_B ∈ \mathrm{Stab}_{PGL_2}(μ_n)`, dihedral of order `2n` (R174/R177-B); its involutions
> are the `n` reflections `y↦ζ/y`, with fixed pair `\{±\sqrt ζ\}` — antipodal, so summing to zero —
> and the half-turn `y↦−y`, with fixed pair `\{0,∞\}`. Reading off `(α:β:γ) = (1:\tfrac12\text{sum}:\text{product})`
> gives the middle column. ∎

**This is GEOMETRIC_PRIZE §4's two-mechanism classification, obtained in six lines from a sum of
reciprocals** — where the campaign previously reached it by rounds of construction and exhaustion
(R144–R147, R174–R177). And it says the two mechanisms are not two different ideas: they are the
**two ways a pair of points can have a degenerate centre of gravity** — vanishing, or escaping to
the boundary. `β_B = 0` is *one linear condition*; that is the free condition, and it is the whole
of cover-pulling.

## 3. The crystal's reciprocal identity

Let `T ⊂ μ_n` be antipodal-closed of odd size, `T = \{y_0\} ⊔ \{\text{pairs } ±t\}`. Sum the
elements and sum their reciprocals:

> `\displaystyle\sum_{t∈T} t = y_0` (the pairs cancel) and `\displaystyle\sum_{t∈T}t^{-1} = y_0^{-1}` (the reciprocals of an antipodal set are antipodal, so they cancel too).

Since `Σ t = e_1` and `Σ t^{-1} = e_{m−1}/e_m`, multiplying gives

> ### `e_1\,e_{m−1} = e_m` — **the crystal's reciprocal identity.** Both the first moment and the first *inverse* moment are `μ_n`-valued rather than `𝔽_p`-valued, and they are reciprocal to one another. Two free conditions, locked together by one relation.

Two consequences, both matching things the campaign had only piecemeal:

- **Why the crystal is worth one rung and not two.** `e_1` and `e_{m−1}` are each free (`8` bits
  rather than `\log_2 p`), but the identity `e_1e_{m−1} = e_m` makes the second a *consequence* of
  the first and the phase. One independent free condition, hence one rung.
- **Why even size kills it.** If `|T|` is even the pairing is complete, so `e_1 = 0` **and**
  `e_{m−1} = 0` outright. Both moments vanish identically, the two rung-2 conditions are satisfied
  by the *whole* antipodal family regardless of the word, and the word is forced to have
  `\deg W ≤ k+1` — the attack collapses **into the code**. This is R172's "rung 2 dies by parity",
  now with its mechanism visible: *the cancellation is too complete, and a condition satisfied by
  everything certifies nothing.*

## 4. Joukowski, Chebyshev, and the sum of a reciprocal pair

The map that sums a reciprocal pair is `J_ζ(y) := y + ζ/y` — the **Joukowski map**, and the quotient
of `ℙ^1` by `y ↦ ζ/y`. Its critical points are `J_ζ'(y) = 1 − ζ/y^2 = 0`, i.e. `y = ±\sqrt ζ` — **the
fixed points of the involution, again**. So:

> ### Summing `y` with its reciprocal *is* the quotient map of the involution; the branch points are where the sum is stationary; and on the circle `J_ζ` folds `μ_n` two-to-one onto a **Chebyshev–Lobatto** node set (R170).

So the three objects the campaign kept meeting — the `g`-invariant `P(ρ)/P(−ρ)` (R202/R226-A), the
Joukowski crystals (R174), and the Chebyshev quotient (R170) — are the involution, its fixed pair,
and its quotient map. One object, three names.

## 5. The crystal's two faces

**(a) Angular — a finite Weyl system, and the crystal is its parity sector.** On `ℂ[μ_n]` let
`X|x⟩ = x|x⟩` (position, diagonal in the computational basis) and `S|x⟩ = |ζ x⟩` (shift, diagonal in
Fourier). Then

> `X S = ζ\, S X` — the **finite Heisenberg/Weyl pair**, i.e. the noncommutative torus at an `n`-th
> root of unity.

The antipodal involution `x ↦ −x` is `S^{n/2}`, an involution commuting with `X^2`. Its `+1`
eigenspace is the **parity-even sector**, and a divisor lies in the crystal exactly when `P_T`
factors through `z ↦ z^2` — i.e. carries **only even harmonics**. Hamiltonian reading: the fold is
the transfer operator of the parity-even sector, its spectrum is the even part of the character
table, and the crystal is the ground-state manifold. (R276's Clifford picture is the same statement:
`X` and `S` generate the Pauli group, and the crystal is a stabilizer state of `S^{n/2}`.)

**(b) Ultrametric — a Boolean lattice on the dyadic tree.** With `n = 2^v`, the chain
`μ_2 ⊂ μ_4 ⊂ \cdots ⊂ μ_n` makes the domain a complete binary tree of depth `v`, with
`v_𝔮(ζ^a−ζ^b) = 2^{v_2(a−b)}` (R208-A) — an **ultrametric**. Antipodal pairs are the leaves' parents,
so an antipodal `T` is a choice of a subset of the `n/2` level-1 nodes: a point of the **Boolean
lattice `2^{[n/2]}`**, and the extremal one is its **middle layer** (Sperner). The counting is
Pascal because the geometry is a tree; the physics is angular because the geometry is a circle.

> ### The crystal is one object with two metrics on it: **angular/archimedean** (parity sector, even harmonics, Chebyshev quotient) and **2-adic/ultrametric** (level-1 σ-algebra, Boolean middle layer). The product formula is where the two faces are glued, and the campaign's "two chiralities" is exactly that gluing.

## 6. The ledger of sums — what cancels, and what does not

Applying the instruction systematically to every reciprocal/remainder now in play:

| object | its sum | cancels? |
|---|---|---|
| fixed pair of `σ_B` | `2β/α` | **zero exactly on the `n` inversion crystals** (§2) |
| reciprocals of the fixed pair | `2β/γ` | same condition `β = 0` — **the two charts agree** |
| elements of an antipodal `T` | `y_0` (odd) / `0` (even) | **cancels to a phase, or to nothing at all** (§3) |
| reciprocals of an antipodal `T` | `y_0^{-1}` / `0` | ditto — and `e_1e_{m−1} = e_m` |
| the `n` involutions' fixed pairs, summed over `ζ` | `Σ_{ζ∈μ_n}0 = 0` | trivially — each already cancels |
| the *products* `y_+y_- = −ζ` over `ζ ∈ μ_n` | `−Σ_{ζ}ζ = 0` | **cancels: the `n` crystals have no net phase** |
| the tangent chain `ψ(c) = −i\tan(πc/256)` (R228) | `Σ_c ψ(c) = 0` by `ψ(−c) = −ψ(c)` | **cancels — which is why R229-A had to be a *rank* theorem, not a size theorem** |
| the two branch points, as a divisor | `y_+ + y_-` in `\mathrm{Div}(ℙ^1)` | never zero as a divisor — **this is the residue that does not cancel** |

> ### Everything cancels except the branch divisor itself. The two fixed points can have zero *centre of gravity*, but they cannot merge — `y_+ = y_-` would make `σ_B` the identity (`β^2 = αγ`, the Veronese conic). **The irreducible residue of the whole downstairs half is the pair-of-points, and its only moduli is "which pair".** That is why the campaign's last number is a *one-loop* constant: a pair of points on a line has one modulus.

## 7. Status

```
280-A       sigma_B preserves mu_n  iff  its fixed pair has centre of gravity 0 (cover-pulling,
            beta = 0) or sits at the poles {0,infinity} (boundary-hiding, alpha = gamma = 0).
            GEOMETRIC_PRIZE section 4's classification, in six lines, from a sum of reciprocals.
Psi_Lambda  is the BRANCH-DIVISOR map B -> {y_+, y_-} in Sym^2(P^1) = P^2; R278's phi is that
            pair's centre of gravity. Riemann-Hurwitz: degree 2 => exactly two branch points,
            so "which pair of points" is the whole moduli of an attack.
crystal     reciprocal identity e_1 e_{m-1} = e_m; two free conditions locked by one relation,
            hence ONE rung. Even size => both moments vanish identically => the attack collapses
            into the code (R172's parity death, mechanised).
Joukowski   y + zeta/y is the quotient map of the involution; its critical points are the fixed
            pair; on the circle it folds mu_n onto Chebyshev-Lobatto nodes. g-invariant,
            Joukowski crystal and Chebyshev quotient are one object under three names.
two faces   angular: Weyl pair XS = zeta SX, parity-even sector, even harmonics (a stabilizer
            state of S^{n/2});  ultrametric: dyadic tree, level-1 sigma-algebra, Boolean middle
            layer. Same object, two metrics, glued by the product formula.
ledger      every sum in play cancels EXCEPT the branch divisor -- the pair cannot merge without
            the involution degenerating. One pair of points on a line has one modulus: the
            campaign's one-loop residue.
```

## Fences

Everything here is displayed algebra: the fixed-point quadratic and its symmetric functions, the
dihedral involutions (input from R174/R177-B), the antipodal cancellations, and Riemann–Hurwitz for
a degree-2 map of `ℙ^1`. No computation was run. Theorem 280-A is a *reformulation with proof* of a
classification already established in the corpus — it is new as a derivation, not as a fact, and its
value is that it makes the two mechanisms one phenomenon. The reciprocal identity `e_1e_{m−1} = e_m`
is necessary for odd antipodal `T`, **not shown sufficient**. §5's Weyl/Heisenberg and ultrametric
readings are dictionaries, not theorems; the physics language carries no bound. §6's last line is an
interpretation of the one-loop constant, not a derivation of it. **Inequality 279-B remains the open
atom** and nothing in this round bounds it — what this round does is identify precisely which `B` can
violate it pointwise, and show that those are the `1+n` classical structures and nothing else.

**The prize is not proved.** But the downstairs half now reads: *a set is dangerous exactly when the
branch divisor of its involution is either antipodal or polar* — the reciprocals cancel, and the two
ways they can cancel are the two attacks.
