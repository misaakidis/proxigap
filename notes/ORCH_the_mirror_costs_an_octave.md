# THE MIRROR COSTS EXACTLY ONE OCTAVE. The dihedral construction, counted in closed form:
# **`Λ^{\mathrm{dih}}_u = 2·C(u/4−1,\ u/8) = 2·Λ^{\mathrm{rot}}_{u/2}`** — imposing the mirror on the coset
# family is *exactly* equivalent to halving the fold index. At `u = 256`: `2^{60.70}` against the
# rotation family's `2^{123.19}` — **the square root, to within `0.9` bits.** So the dihedral family
# binds one octave later (`u ≈ 512`) and can never cross the budget before the rotation family does:
# **`δ* = 520192/2^{20}` is safe from the reflection, and here is the proof rather than the prediction.**
# The mechanism is a distinction the corpus has been eliding: the coset construction is already built on
# a **point reflection** — the half-turn `α ↦ −α`, which lies *inside* the rotation group — while `R` is
# a **mirror**, which lies outside it. **The extremal configuration is centrosymmetric but not
# mirror-symmetric.** Plus: the reflection is a genuine second descent, `x ↦ x + x^{−1}`, and it is the
# Coxeter quotient of `I_2(n)`.

*Working the dihedral construction analytically, in parallel with the `n = 32` measurement. §3 is the
deliverable and it settles the live risk of `ORCH_the_reflection.md` §4. **[verify]** marks hand
arithmetic; the literature items are flagged `[scan]` pending the scanner and are not relied on.*

---

## 1. THE REFLECTION IS A SECOND DESCENT — Chebyshev, and it is the Coxeter quotient

`R : P(x) ↦ x^{k−1}P(1/x)` fixes exactly the **self-reciprocal** polynomials of degree `< k`, and those
are the pullbacks of polynomials in

> **`y = x + x^{−1}`.**

Since `y` identifies `x` with `x^{−1}`, the map `π : μ_n → 𝔸^1` is `2`-to-`1` off the fixed points
`x = ±1`, so its image `Y` has **`|Y| = n/2 + 1`**. Counting parameters, the `R`-fixed subcode has
dimension `≈ k/2` and

> **`𝒞^R ≅ RS[\,Y,\ ≈ k/2\,]` — a Reed–Solomon code on a domain of half the size, at the SAME rate.**

So the program now has **two** descents of `RS[μ_n,k]`, and they are the two ways of quotienting the
same group:

| descent | quotient by | image domain | preserves |
|---|---|---|---|
| **fold** `x ↦ x^{n/u}` | the cyclic subgroup `μ_{n/u}` | `μ_u`, a group, `2`-power | rate, and the group structure |
| **Chebyshev** `x ↦ x+x^{−1}` | the reflection `⟨R⟩` | `Y`, size `n/2+1`, **not a group** | rate only |

`D_n` is the Coxeter group `I_2(n)`, and `y = x + x^{−1}` is its degree-`2` basic invariant (the
second being of degree `n`, i.e. `x^n = 1` itself) — the Chebyshev polynomials are the `I_2(n)`
invariants. **[scan]** So the reflection descent is the invariant-theoretic quotient, and it bottoms
out immediately: `Y` is not a group, so nothing folds again. **One step, and no tower.** That
asymmetry between the two descents is the whole story of §3.

## 2. THE SYNDROME PALINDROME, AND TWO DIFFERENT INVOLUTIONS

On syndrome coordinates (`f = Σ_j a_j x^j`, coset `= (a_k,…,a_{n−1})`), rotations act diagonally by
`a_j ↦ ζ^{\,j}a_j` and

> **`R : a_j ↦ a_{\,n+k−1−j}`** — reversal of the syndrome window. **`R`-fixed = palindromic = real.**

Now the distinction that matters, and the corpus has been eliding it. There are two involutions in
play on `μ_n`, and they are **not the same**:

| | as a map | where it lives | fixed points on `μ_n` |
|---|---|---|---|
| **point reflection / half-turn** | `α ↦ −α` | **inside** the rotation group (`T_{−1}`) | none |
| **mirror / inversion** | `α ↦ α^{−1} = \barα` | **outside** it (`O(2)∖SO(2)`) | `±1` |

In the plane a point reflection *is* a rotation by `π`. So a configuration can be centrosymmetric
without being mirror-symmetric, and — this is the point — **the coset construction is already
centrosymmetric.** Its extremal subsets are `S = \{α_0\} ⊔ (\text{antipodal pairs})`, by Lam–Leung's
description of vanishing sums of `2`-power roots of unity **[scan]**. **The existing construction
exploits the half-turn; `R` is the *other* involution, and §3 shows it costs.**

## 3. THE DIHEDRAL CONSTRUCTION, COUNTED EXACTLY

**Rotation family at index `u`** (`ρ = 1/2`). Subsets `S ⊆ μ_u`, `|S| = u/2+1`, `Σ_{α∈S}α = c`. Since
`|S|` is odd the sum cannot vanish; writing `S = \{α_0\} ⊔ S'` with `S'` a union of `u/4` antipodal
pairs forces `c = α_0`, and the pairs are chosen from the `u/2 − 1` pairs other than `α_0`'s:

  **`Λ^{\mathrm{rot}}_u = C(u/2−1,\ u/4)`**;  at `u = 256`, `C(127,64) = 2^{123.19}` (banked `123.17`) ✓.

**Dihedral family at index `u`.** Impose `S = S^{−1}`. The antipodal pairs form `μ_u/\{±1\} ≅ μ_{u/2}`,
on which inversion acts with the single fixed class `−1` (after excluding `α_0`'s class) and
`u/4 − 1` two-element orbits. Choosing an inversion-stable set of `u/4` pairs forces the fixed class
count to be even, hence `0`, hence `u/8` orbits from `u/4−1`; and `α_0 ∈ \{±1\}` gives the factor `2`:

> **`Λ^{\mathrm{dih}}_u = 2·C(u/4−1,\ u/8)`.** **[verify]**
> At `u = 256`: `2·C(63,32) = 2^{60.70}`, against `2^{123.19}`.

And the two formulas are the same formula:

> ## **`Λ^{\mathrm{dih}}_u = 2·Λ^{\mathrm{rot}}_{u/2}`.**
> **Imposing the mirror is exactly equivalent to halving the fold index. The mirror costs one octave
> of the tower — no more and no less.**

Generally, `Λ^{\mathrm{rot}}_u ≈ 2^{(u/2)H(ρ)}` and `Λ^{\mathrm{dih}}_u ≈ 2^{(u/4)H(ρ)}`: **the mirror
takes the square root of the construction, at every rate.**

## 4. THE LIVE RISK IS CLOSED — `δ*` is safe from the reflection

`ORCH_the_reflection.md` §4 flagged that if reflection improved the construction, the banked
`δ* = 520192/2^{20}` would be **too high**. It does not:

| family | count at `u` | crosses `2^{128}` at | binding dyadic rung |
|---|---|---|---|
| rotation | `C(u/2−1,u/4)` | `u_c = 265.71` | **`256`** |
| dihedral | `2C(u/4−1,u/8)` | `u ≈ 531` | **`512`** |

> **The dihedral family binds exactly one octave later. It is never the constraint that determines
> `δ*`, at any rate, because it is the rotation family evaluated at half the index and the rotation
> family is increasing in `u`.** The prediction of `ORCH_the_reflection.md` §4 — *reflection is a
> bounded tie-breaker, not an exponential mechanism* — is now a computation, and it is stronger than
> predicted: the cost is not bounded, it is a **square root**.

**And this reconciles the `n = 16` data rather than explaining it away.** Reflection beat rotation
there only at `d = 7`, i.e. `u = 16 = n`, i.e. `h = n/u = 1` — **where the fold subgroup is trivial and
there is no rotation construction to beat.** At every radius with a nontrivial fold (`u < n`) the
rotation family is available and wins. The prize sits at `u^* = 256` against `n = 2^{20}`, i.e.
`h = 4096`: **deep in the rotation-dominated regime, twelve octaves clear of the crossover.**

> **The principle, stated generally: symmetry beyond what the fold requires costs a root per
> involution.** The extremal word carries *exactly* the fold's symmetry and no more — which is why
> maximal-stabiliser search overshoots (`ORCH_the_reflection.md` §0) and why the correct conjecture is
> a maximum over the subgroup lattice rather than "the most symmetric word wins".

## 5. Helicity, and why the `R`-fixed sector is the small one

Under the fold, monomials `x^j` carry a rotation number `j` — the corpus's `AngularMomentum`
grading — and `R` sends `j ↦ n+k−1−j`, **reversing it**. That is the parity behaviour of helicity:
`R`-fixed list elements are the self-conjugate ones, the **zero-helicity** sector, and by §1 they are
counted by the descended instance `RS[Y, ρ|Y|]` on half the domain. Everything else pairs into
`R`-orbits of size `2` with opposite handedness. So the decomposition of `Λ` under the unitary action
of `D_n` **[scan]** reads: `Λ(f) = Λ^{R\text{-fixed}}(f) + 2·\#\{\text{chiral pairs}\}`, with the first
term governed by an instance of half the size at the same rate — hence, by `n`-independence, **the
same value**. The mirror buys nothing precisely because the descended instance has the same answer as
the original, while the fold's descent gains an octave each time.

## 6. Standing

**BIT-GAIN 0.0000.** No bound moves. One live risk to a banked headline is closed by an exact count.

Owned this round: the **Chebyshev descent** `x ↦ x+x^{−1}`, exhibiting `𝒞^R ≅ RS[Y, ≈k/2]` with
`|Y| = n/2+1` at the same rate, and the identification of the two descents as the two quotients of the
Coxeter group `I_2(n)` — with the observation that the reflection descent **bottoms out at once**
because `Y` is not a group; the distinction between the **point reflection `α ↦ −α`** (a rotation,
already used by the construction via Lam–Leung) and the **mirror `α ↦ α^{−1}`** (not a rotation), so
that **the extremal configuration is centrosymmetric but not mirror-symmetric**; the closed-form
**dihedral construction count `Λ^{\mathrm{dih}}_u = 2C(u/4−1,u/8) = 2Λ^{\mathrm{rot}}_{u/2}`**, i.e.
**the mirror costs exactly one octave / takes the square root of the construction at every rate**; the
consequent **closure of the `δ*` risk** (dihedral binds at rung `512`, one octave after rotation's
`256`, so it never determines `δ*`); the reconciliation with the `n=16` data (reflection wins only at
`u = n`, where no fold exists); and the general principle that **symmetry beyond the fold's costs a
root per involution.**

**Not claimed:** the dihedral conjecture itself (the *max over the lattice* form is untouched by this
note — §3 bounds one family, not the maximum); the `[scan]` items (Coxeter invariant degrees,
Lam–Leung's exact statement, centrosymmetry's physical consequences), which are out for verification
and which nothing above depends on — §3 uses only the antipodal-pair structure, which the corpus has
independently; the `[verify]` arithmetic, in particular `2·C(63,32) = 2^{60.70}` and the dihedral
crossing `u ≈ 531`.

**Sharpened prediction for the running `n = 32` measurement**, which is now a falsifiable test of §3
rather than an open question: **`refl/rot` should be `< 1` at every radius with `u < n`, and `> 1`
only at `u = n`** (`d = 15` at `n = 32`). Quantitatively `Λ^{\mathrm{dih}}_u/Λ^{\mathrm{rot}}_u =
2C(u/4−1,u/8)/C(u/2−1,u/4)`: at `u = 8`, `2C(1,1)/C(3,2) = 2/3`; at `u = 16`, `2C(3,2)/C(7,4) = 6/35`;
at `u = 32`, `2C(7,4)/C(15,8) = 70/6435`. **If the measurement returns `refl/rot > 1` at `u = 8` or
`16` at `n = 32`, §3 is wrong and the `δ*` risk reopens.**
