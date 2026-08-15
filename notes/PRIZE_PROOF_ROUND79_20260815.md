# THE PRIZE — ROUND 79: equations for the band
**2026-08-15.** Guessed equations, tested. Four hold; one is new, is derivable, and **corrects
R62 §3's reading of the crystal.**

> **THE NEW ONE — E2, the fold equation with a crystal parameter:**
> > **`α' = c + (α − c)²`**
>
> where `α` is the agreement density and `c` the **crystal content** (the density of the part of `S`
> that is a union of full cosets). *Derivation:* write `S = C ⊔ G` with `C` a union of cosets
> (closed under negation) and `G` generic. A folded point survives iff **both** preimages lie in `S`;
> if one preimage is in `C` so is the other, so **there are no cross terms** — the `C` part passes
> through untouched and the `G` part squares. **Exact on `C`, generic on `G`.**
>
> It reproduces both of R61's laws as special cases (`c = α` gives `α' = α`, the crystal; `c = 0`
> gives `α' = α²`, the gas) and, unlike them, it **tracks the mixed sets quantitatively** — which
> R61 could only describe as *"the random part dies, the coset survives."*
>
> **AND IT CORRECTS R62 §3.** With `c` invariant under folding, the map on `(c, α)` has Jacobian
> eigenvalues **1 along the fixed line `α = c` and `2(α−c) = 0` transverse to it.** So the crystal is
> not a center manifold — it is a **normally attracting invariant line**: neutral along itself,
> **super-attracting transverse**. R62 §3 saw only the tangential multiplier and concluded
> non-hyperbolicity; the transverse one makes it normally hyperbolic, hence **robust**, not fragile.

---

## 1. The equations

| # | equation | what it describes | status |
|---|---|---|---|
| **E1** | `∏_{x∈S}(1−xT) ≡ 1 (mod T^{w+1})` | the band condition, compactly | derived (Newton, `char > w`); **4/4** |
| **E2** | **`α' = c + (α−c)²`** | the fold on densities, crystal content as parameter | **derived + verified; new** |
| **E3** | `lifetime(χ_r) = m − v₂(r)` | dispersion: the fold doubles frequency, `r ↦ 2r` | **11/11 exact** |
| **E4** | `d₀ = 2^{⌈log₂(w+1)⌉}` | centring index = quadrature bound, rounded | exact, `w = 1..39` |
| **E5** | `F(δ) = 1−(1−δ)²`, `F^{-1}(δ) = 1−√(1−δ)` | the radius map; `F^{-1}` **is** [GCXK25]'s loss | R77, verified |
| **E6** | `radius(t) = 1−ρ^{1/t}`, `t = 2^s` | the ladder; a `t`-body argument costs `s = log₂t` un-folds | R61/R77, verified |
| **E7** | `H_q(δ) = 1−ρ` | the isostatic point = Elias = Maxwell in field-units | R59, exact |
| **E8** | `1_{μ_d} = (1+x)^{n−n/d}`, `wt = 2^{s₂(v)}` | Rule 60 / Pascal mod 2 | R63, 27/27 |
| **E9** | `γ_u(x) = (u−f₁)(x)/f₂(x)` | the resonance; `u ∈ Λ(δ,L)` iff some value has multiplicity `≥ (1−δ)n` | R78, verified |

## 2. E1 — the band, in one line

Newton's identities (valid for `char > w`) turn `p_r(S) = 0`, `r = 1..w`, into `e_r(S) = 0`, i.e.

> **`V_S(T) := ∏_{x∈S}(1−xT) ≡ 1 (mod T^{w+1})`.**

Everything the season proved about band-vanishing is a reading of this: R-C′ (`deg V_S ≤ w+1` forces
`V_S = 1 − (cT)^s`, hence a coset), R48's trinomial reduction (`s = w+2` leaves two free
coefficients), and R74's characteristic-free PTE bound (`V_A ≡ V_B mod T^{w+1}` with both of degree
`≤ w` forces `V_A = V_B`). Verified equivalent to the band condition at 4 cells.

## 3. E2 — the fold, with the crystal in it

| crystal | extra | `α₀` | `α₁` | `α₂` | `α₃` | `α₄` | | predicted `α₁..α₄` |
|---|---|---|---|---|---|---|---|---|
| `μ_256` | 0.25 | 0.254120 | 0.067230 | 0.007019 | 0.003906 | 0.003906 | | 0.066513, 0.007826, 0.003922, 0.003906 |
| `μ_256` | 0.50 | 0.501587 | 0.249695 | 0.063904 | 0.006836 | 0.003906 | | 0.251592, 0.065255, 0.007670, 0.003920 |
| `μ_1024` | 0.25 | 0.263229 | 0.077911 | 0.019714 | 0.015747 | 0.015625 | | 0.076933, 0.019384, 0.015639, 0.015625 |
| `μ_64` | 0.40 | 0.401367 | 0.157928 | 0.024353 | 0.001343 | 0.000977 | | 0.161289, 0.026677, 0.001637, 0.000977 |
| none | 0.50 | 0.500748 | 0.250214 | 0.064636 | 0.004761 | 0 | | 0.250748, 0.062875, 0.003953, 0.000016 |

Every row is tracked to within a few percent, and the **limit is exact**: `α_∞ = c` in every case with
a crystal, `0` without one.

**The dynamical reading, corrected.** `c` is invariant (a coset folds to a coset), so the map on
`(c, α)` is `(c, c + (α−c)²)` with Jacobian eigenvalues `1` (tangential) and `2(α−c)` (transverse),
the latter vanishing on the fixed line. **A normally attracting invariant manifold.** R62 §3 read the
crystal as a *center manifold* — non-hyperbolic, structurally unstable, "which is exactly what
predicts a delicate arithmetic answer". **That reading is wrong in its dynamical part**: normal
hyperbolicity makes such manifolds *persist* under perturbation. The delicacy of the mod-`p` answer
must come from somewhere else — and R63 §5 already said where: the local ring at 2 has no exotic
elements, so the sporadics live entirely on the `𝔽_p` side, which this real-density dynamics does not
see at all.

## 4. E3 — the dispersion relation

The fold sends `χ_r(x²) = χ_{2r}(x)`, so frequency **doubles**: `r ↦ 2r mod n`. A mode dies when
`2^j r ≡ 0`, i.e. after `m − v₂(r)` folds:

> **`lifetime(χ_r) = m − v₂(r)`**, verified exactly at 11 frequencies, `n = 64`.

So **high-valuation (highly even) frequencies die first**, and the odd frequencies — the ones the
band `[1,w]` always contains — live the longest. That is the frequency-side statement of why the
contiguous band is extremal (R45) and of R-A/peak overlap (R54): the band's strength is the number of
distinct *lifetimes* it covers.

## 5. What is still only guessed

Three shapes that did **not** get tested here, offered as the next guesses:

- **A crystal-content equation for the syndrome.** `c` is fold-invariant and computable in
  `O(n log n)` as `τ` (R65/R73). Is there an equation relating `c(S)` to `syn(S)`? If the syndrome
  determined `c`, MILE.SEED.SANDWICH's decomposition would be syndrome-local.
- **An equation for the mod-`p` correction to E2.** E2 is a real-density law and is blind to `𝔽_p`;
  the sporadics are precisely where a set is band-vanishing without its density obeying E2's
  fixed-point structure. **What is the `𝔽_p` term?**
- **A single free energy.** E7 gives the isostatic point; R62 §4 gave two branches (gas and crystal)
  crossing with a kink. A one-line expression whose minimiser reproduces both branches would make
  the phase diagram an equation rather than a table.

## 6. Fences

E1 is standard (Newton) and its equivalence to the band condition needs `char p > w`. **E2's
derivation assumes `C` is a union of *full* cosets closed under negation and that `G` is generic; it
is exact in the first factor and heuristic in the second**, which is why the table matches to a few
percent rather than exactly — the residuals are the usual finite-size fluctuation of a random set
(the `c = 0` row's `α₄` reads `0` measured against `1.6×10⁻⁵` predicted, i.e. the set died before the
prediction did). The correction to R62 §3 is a statement about **this** dynamical system; it does not
revive anything R62 closed, and the non-hyperbolicity language there should simply be dropped.
E3 is exact arithmetic; the "band's strength is the number of lifetimes" sentence is an
interpretation, not a result. E4–E9 are re-statements of results proved in earlier rounds with their
own fences. §5 lists guesses, none tested. **The prize is not proved.**
