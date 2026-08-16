# THE PRIZE — ROUND 97: the transfer — angular is Galois, radial is the fold, and the geometry of numbers reaches the binding row
**2026-08-16.** Asked whether the problem transfers to another domain, given the corpus's
radial/angular frame. It does, twice: the existing frame turns out to be R96's statement in the
corpus's own coordinates, and a second transfer — to the geometry of numbers — reaches the one row
no method so far has touched.

> **A. THE RADIAL/ANGULAR FRAME *IS* R96's SPLIT.** The corpus banks
> (`ANGULAR_RADIAL_HALO_20260813.md`): the moment index factorises `r = 2^a·u`, with **radial**
> `a = v₂(r)` (`FOLDNETWORK.FILTRATION.THM`: *"the radial filtration IS the 2-adic valuation"*) and
> **angular** `u` the odd part, and *"the fold is purely radial: squaring sends `k ↦ 2k`, i.e.
> `a ↦ a+1` with `u` fixed."* R96 showed the **odd** band conditions are exactly the Galois
> conjugates `σ_r(β_d) ≡ 0 (mod 𝔭)`. Therefore:
>
> > **angular = Galois, radial = fold.**
>
> Dvornicich–Zannier's rigidity needs **all `φ(n)` angular modes**; the fold moves purely radially
> and supplies **no new angular information**; band width `q` buys `⌈q/2⌉` angular modes. **R96's
> trade curve is the angular coordinate, and the reason the fold alone can never reach rigidity is
> that it is radial.** That is the corpus's frame paying off, not a re-labelling.
>
> **B. THE SECOND TRANSFER: THE CRITERION IS A LOW-DENSITY MODULAR SUBSET-SUM.**
> `Σ d_i α^i ≡ 0 (mod p)` with `d ∈ {−1,0,1}^{128}` is a ternary modular knapsack of density
>
> > **`log₂(3^{128})/log₂ p = 202.9/255 = 0.7956`**, and density `= 1` at **`s = 321.77`** —
> > **exactly R85's ternary threshold.**
>
> So R85's threshold has a name and a literature (Lagarias–Odlyzko; Coster–Joux–LaMacchia–
> Odlyzko–Schnorr), and the prize sits in the **low-density** regime where lattice reduction is the
> standard tool.
>
> **C. THE NAIVE LATTICE READING FAILS — and the crossover is exact.** `L_p` has rank 128 and
> determinant `p`, so the Gaussian heuristic gives `λ₁ ≈ 10.89`, while a ternary vector of weight
> `b` has `‖d‖₂ = √b`. A **full-weight** ternary vector (`b=128`, `‖d‖ = 11.31`) is **longer than
> generic** — invisible to any `ℓ₂` method. The crossover is **`b = 118.6`**.
>
> **D. AND THE PAYOFF: the rows that matter are exactly the visible ones.**
>
> | `b` | `‖d‖₂` | uSVP gap `λ₁/‖d‖` | visible? | margin vs `E[T_b]` |
> |---|---|---|---|---|
> | 32 | 5.66 | 1.93 | yes | `2^{157.4}` |
> | **64** ← R92's binding row | **8.00** | **1.36** | **yes** | **`2^{133.2}`** ← tightest |
> | 100 | 10.00 | 1.09 | marginal | `2^{163.4}` |
> | 120 | 10.95 | 0.99 | **no** | `2^{215.8}` |
> | 126 | 11.22 | 0.97 | **no** | `2^{243.0}` |
>
> **Lattice reduction sees precisely the rows that matter and is blind only where the margin is
> largest.** R92 reached `b ≤ 6` by enumeration; this reaches `b ≲ 118`.

---

## 1. Why the radial/angular frame is the right one

R96 left a trade curve — *width `q` places `β_d` in `⌈q/2⌉` of the `φ(n)` primes above `p`, and
Dvornicich–Zannier's rigidity begins only at `q ≥ n−1`* — and no explanation of why the fold, which
is the programme's one lossless tool, cannot help.

The corpus's own decomposition answers it. Writing `r = 2^a·u`:

| | corpus name | what it indexes | what moves it |
|---|---|---|---|
| `a = v₂(r)` | **radial** | the fold tower level (`FOLDNETWORK.FILTRATION.THM`) | the fold: `a ↦ a+1`, `u` fixed |
| `u` odd | **angular** | **the Galois conjugate `σ_u`** (R96) | band width only |

> **The fold is a radial motion and rigidity is an angular property.** No amount of folding adds a
> conjugate. That is the structural reason R83's filtration — exact and lossless as it is — cannot
> approach Dvornicich–Zannier, and it is why the only lever on rigidity is the band width `q`,
> which R87 showed costs family size.

`ANGULAR_RADIAL_HALO` also notes the prize's setting is *"maximal angular degeneracy … and `n = 2^b`
(maximal radial tower)"* — i.e. the deployed instance is simultaneously the **worst case for
angular rigidity and the best case for radial structure**. Both of R96's obstructions, in one line
of the corpus's own frame.

## 2. The geometry-of-numbers transfer

`L_p := {d ∈ ℤ^{128} : Σ d_i α^i ≡ 0 mod p}`, rank 128, determinant `p ≈ 2^{255}`.

- **Density.** `3^{128}` candidates against modulus `2^{255}`: density `0.7956`. It crosses `1` at
  `s = 2·255/log₂3 = 321.77`, **which is exactly the threshold R85 derived from the first moment.**
  The two are the same statement; the subset-sum literature supplies the name and the tooling.
- **The `ℓ₂/ℓ∞` mismatch, quantified.** Gaussian `λ₁ = √(128/2πe)·p^{1/128} = 10.89`. A ternary
  vector of weight `b` has norm `√b`. So the planted vector is shorter than generic **iff
  `b < 118.6`** — for `b` near full weight it is *longer*, and no `ℓ₂` method can see it. This is
  the marginality flagged in `BRAINSTORM_PACKING_SPHERES_HOLES`, now with the crossover computed.
- **The unique-SVP gap where it matters.** At R92's binding row `b = 64`, the gap is
  `10.89/8 = 1.36`. In dimension 128 that is within reach of BKZ at moderate blocksize.

> **This is the first method in the programme that touches `b ≈ 64`.** R92's exhaustive enumeration
> stopped at weight 6; the character route (R90–91) evaluates to the same count; the moment method
> is closed both ways. Lattice reduction changes the question from *count the vectors* to *find one
> short vector*, and the second is feasible in dimension 128.

## 3. The executable proposal

For the prize's specific `p`: build `L_p` (a 128-dimensional lattice with an explicit basis from
`α`), run BKZ with increasing blocksize, and check every short vector found for ternary entries.

- **A hit** would be a nonzero ternary vector — it would show `p` is exceptional and, if its weight
  and multiplicity were large enough, would improve the attack from `0.4921875` toward `0.484375`.
- **No hit** at a blocksize sufficient for gap `1.36` in dimension 128 is **strong evidence** that
  the binding row is empty — the first evidence of any kind at `b ≈ 64`.

Neither outcome is a proof; the value is that it is the only probe that reaches the row where the
margin is smallest.

## 4. Fences

§1's identification (angular ↔ Galois, radial ↔ fold) is exact: the odd part of `r` is the Galois
index by R96, and the 2-adic valuation is the fold level by the corpus's machine-checked claim. The
reading that this *explains* the fold's inability to reach rigidity is an interpretation, though a
tight one. §2's density is arithmetic; the **CJLOS threshold `0.9408` is stated for `{0,1}`
coefficients** and I have **not** checked the ternary analogue's constant — `0.7956 < 1` is what I
rely on, not `< 0.9408`. §2's Gaussian heuristic is a heuristic, and `λ₁` for this specific lattice
could differ. §3 is a **proposal, not a result**: BKZ is heuristic, a negative outcome is evidence
rather than proof, and gap `1.36` in dimension 128 is modest enough that failure to find a vector
could also mean the blocksize was insufficient. **Everything here concerns the attack side (the
ternary criterion); the safety side is untouched. The prize is not proved.**
