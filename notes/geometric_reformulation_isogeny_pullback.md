# The geometric reformulation: `V = H ∩ [2]⁻¹H`, and what "primes fold" actually means

*2026-07-26. Answers two things: (a) Conj:SA is **not** being abandoned — a prior note showed only
that the *constant* has no engineering consumer and that the *worst-case-over-`p`* quantifier is
nearly free; and (b) the request for "a geometric proof of how primes fold" has a precise content,
one dead half and one live half. Companions: `what_math_must_be_invented.md`,
`pi_primes_circles_cones.md`, `rotation_coincidence_picture.md`, `energy_shell_ellipse.md`,
`incomplete_splitting_delineation.md`.*

`[STATUS: novelty check in flight on §1–§2. Do not quote as new until it lands.]`

---

## 0. What was and was not concluded about skipping SA

To kill an inference that would be wrong:

| what was shown | what it does **not** mean |
|---|---|
| the **constant** `C` has no downstream consumer; every engineering consumer tolerates `poly(n)` (`what_math_must_be_invented.md` §0) | not that SA is unnecessary — the **fold-line transfer** is still open, and it needs `poly(n)`, which is unproved |
| the **worst case over `p`** costs a factor `≈2.4`, not `n` (`pi_primes_circles_cones.md` §3a) | not that SA is easier — it *localises* the difficulty to a single prime's annealed value, which is a sharpening, not a discount |

**Net: SA stands. What moved is where inside it the difficulty lives.**

---

## 1. `V` is one hypersurface intersected with its own isogeny pullbacks

Let `H = {Σx_i = Σy_j} ⊂ 𝔾_m^6` — a single hypersurface — and `[j] : 𝔾_m^6 → 𝔾_m^6` the `j`-th power
isogeny. The degree-`j` constraint `Σx_i^j = Σy_i^j` is *exactly* `[j]⁻¹(H)`. Hence

> ```text
> V   =   H  ∩  [2]⁻¹H ,             and in general       V_w  =  ⋂_{j=1}^{w} [j]⁻¹H .
> ```

`R₃ = |V ∩ μ_n^6|`, and Conj:SA is a bound on that count.

**Why this is worth having.** It replaces "two power-sum constraints" with **one object and one
dynamical system**. The whole `w`-family is a single hypersurface pulled back along the power maps,
so the window `w` is a *depth of iteration*, not a number of independent conditions. And the fold
`x ↦ x²` on the domain is `[2]` itself — **the same isogeny that generates the constraints**. The
fold and the constraints are not two structures interacting; they are one structure at two depths.
That is, I think, the cleanest available statement of why the fold keeps reappearing
(`Formula 11`: the level-`n` quadratic constraint *is* the level-`n/2` linear one).

---

## 2. `D₃` is exactly the torsion-coset content — so Conj:SA is quantitative Manin–Mumford

The six diagonal subtori `T_σ = {x_i = y_{σ(i)}}`, `σ ∈ S₃`, are 3-dimensional subtori of `𝔾_m^6`,
all contained in `V`. Their union's `μ_n`-points:

`[VERIFIED exactly]` at `n = 2, 3, 4, 8, 16`:
```text
| ⋃_σ T_σ  ∩  μ_n^6 |  =  6n³ − 9n² + 4n  =  D₃ .
```
(`20, 93, 256, 2528, 22336` — match on the nose.)

> ### The reformulation
> ```text
> Conj:SA  ⟺  |V ∩ μ_n^6|  ≤  |torsion cosets ⊂ V|  +  O(n³) .
> ```
> This is **quantitative Manin–Mumford / unlikely intersections for `V ⊂ 𝔾_m^6`**: over `ℚ̄`,
> Laurent's theorem says the torsion of a subvariety is a finite union of torsion cosets; here the
> cosets are the six diagonals, they account for `D₃` **exactly**, and Conj:SA asks that the
> *unlikely* torsion — points on no torsion coset of `V` — be `O(n³)`.

Three things this buys, and one it does not:

- **It names the diagonal correctly.** `D₃` has been read as "the permutation diagonal" and (in
  `pi_primes_circles_cones.md` §0) as "the Wick/Gaussian moment". Both are true; the *geometric*
  reading is that it is the **torsion-coset content**, and that is the one that says why it is
  forced: torsion cosets are the unavoidable component, in any characteristic.
- **It sizes the difficulty honestly.** The expected number of unlikely points is `n⁶/p² ≈ n²`;
  Conj:SA allows `n³`. So we are asking for the sharp order **with a factor `n` of slack** — the same
  slack every other lens reports.
- **It names the right literature**: Laurent / Bombieri–Zannier / Beukers–Smyth for the effective
  `ℚ̄` case (these produce **absolute constants**, via classification — the family
  `what_math_must_be_invented.md` §1 says is the only one that can reach a constant), and
  Ghioca–Tucker–Zhang dynamical Manin–Mumford for the `⋂[j]⁻¹H` shape.
- **It does not transfer for free.** Over `F̄_p` *every* point is torsion, so Manin–Mumford is
  vacuous in characteristic `p`. That is precisely the corpus's standing situation: the char-0
  classification is complete (`CharZeroGeneral.lean`, 0 sorry), and the gas is the mod-`p` residue.
  **The reformulation converts "prove Conj:SA" into "prove a char-`p` quantitative Manin–Mumford",
  which is honest but not obviously easier.**

---

## 3. What "primes fold" means, precisely — and why the hard case is the unfolded one

The domain folds by `[2]`. The **prime** folds by **Frobenius**.

```text
p ≡ 1 (mod n)   ⟺   p splits completely in ℚ(ζ_n)   ⟺   v₂(p−1) ≥ k    (n = 2^k) .
```
Frobenius acts on `μ_n` by `x ↦ x^p`, hence on the constraint index set by `j ↦ pj mod n`. Its order
is `f = ord_n(p)` — **the fold depth of the prime**. T3 (`incomplete_splitting_delineation.md`) is
exactly the statement that the true defining set is the `p`-cyclotomic-coset closure
`Ū = ⋃_{j≤w}{p^i j mod n}`, with `|Ū| ≈ (2/3)wf` and the melting boundary scaling `∝ 1/(fγ)`.

> **So: `f = 1` means Frobenius does not fold at all — and `f = 1` is exactly our case, and exactly
> the hard case.** Everything gets *easier* as `f` grows and is trivial at `f = Θ(log n)`. The
> arithmetic difficulty is precisely the absence of prime-side folding.

This also explains the one place `f` reaches a deployment decision
(`fri_reading_of_conj_SA.md` §3c): Stwo/M31-**circle** has `f = 2`, which doubles the effective
field bits and makes the covered strip nonempty, while the multiplicative 31-bit hosts have `f = 1`
and the strip is empty. **`f` is the fold depth of the prime, and it is a design parameter.**

And the two folds sit in the same tower: `ℚ ⊂ ℚ(ζ_4) ⊂ ℚ(ζ_8) ⊂ … ⊂ ℚ(ζ_n)` is the `[2]`-division
tower of `𝔾_m` — the domain fold — and a prime's position in it is `v₂(p−1)`, its splitting depth.
Locally at 2 the tower is totally ramified with uniformizer `1−ζ`, which is where Theorem N/N′ lives
and where the `v₂` coordinate was **closed, five ways**. That is geometry of the fold *already
delivering half the problem*; the open half is the odd coordinate, which the `[2]`-tower does not
see.

---

## 4. Can geometry replace the analysis? — one dead half, one live half

**Dead: archimedean / lattice geometry.** `energy_shell_ellipse.md` §144–153 proves `[THM]` that any
argument using only the quadratic form / lattice geometry of the shell **cannot** prove Theorem H,
because `h_max ≤ 2` is *false* in the archimedean model. `rotation_coincidence_picture.md` §3 now
supplies the mechanism: the archimedean model's fibre counts fluctuate like the divisor function
`r_Q(m) = 6Σ_{d|m}χ_{−3}(d)`, whose second moment carries a `log`; the finite-field norm map has
exactly uniform fibres and carries none. **Any geometric argument that models the fibre count
archimedean-ly imports the log and lands at `n³ log n`.** That is not a gap to be closed by working
harder; it is the wrong characteristic.

**Live: arithmetic geometry over `F_p`.** The corpus's own standing `#1/#2` direct vehicles are the
degree-6 character SDP and **Layer-2 big monodromy** — the second is arithmetic geometry (étale
sheaves, Katz's "structured code = random code = maximal monodromy"). So the answer to "replace SA
with geometry" is: *the geometric attack already **is** one of the two leads*, and §1–§2 give it a
cleaner target to aim at than "bound a 6th moment":

> **Target, geometric form.** For `V = H ∩ [2]⁻¹H ⊂ 𝔾_m^6`, show that `V`'s `μ_n`-points exceed its
> torsion-coset content by `O(n³)` — a char-`p` quantitative Manin–Mumford with the sharp order.

**How this relates to the standing best lead.** `what_math_must_be_invented.md` §2c's averaged
Stepanov is not a rival to this; it is a *method* for it. Stepanov's method is char-`p` algebraic
geometry (auxiliary function vanishing to high order on a curve), and Corvaja–Zannier's `n^{2/3}`
conic bound — the input to §2c — is proved by exactly that. So the geometric reformulation and the
averaged-Stepanov target are the same programme stated at two altitudes.

---

## 5. Status

| item | tag |
|---|---|
| SA is **not** dropped; only the constant's *consumer* and the `p`-quantifier's *cost* were reassessed | **[clarification]** |
| `V = H ∩ [2]⁻¹H`, and `V_w = ⋂_{j≤w}[j]⁻¹H` | **[DERIV]** — novelty check in flight |
| `D₃ = \|⋃_σ T_σ ∩ μ_n^6\|`, the torsion-coset content | **[VERIFIED exactly, `n = 2,3,4,8,16`]** |
| Conj:SA = quantitative Manin–Mumford for `V`, sharp order, factor `n` slack | **[DERIV]** — honest, not obviously easier |
| Manin–Mumford is **vacuous in char `p`** — the reformulation does not transfer for free | **[DERIV]** — the binding caveat |
| "primes fold" = Frobenius `x ↦ x^p`, fold depth `f = ord_n(p)`; **`f = 1` = no folding = the hard case** | **[THM]** = T3, restated |
| `f` is a deployment parameter (M31-circle `f=2` nonempty vs multiplicative 31-bit `f=1` empty) | **[VERIFIED src]** |
| archimedean/lattice geometry **provably cannot** work, and now with a mechanism | **[THM excl. + DERIV]** |
| arithmetic geometry over `F_p` (Layer-2 monodromy) is live, and §1–2 give it a sharper target | **[open lead]** |
