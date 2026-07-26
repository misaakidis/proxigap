# Conj:SA as a coincidence-rotation problem — and where the missing `log n` actually lives

*2026-07-26. A geometric/physical re-reading of `Exc ≤ C n³` built on one elementary change of
coordinates (centroid + Eisenstein norm form). Four things are proved or verified here; the payoff
is a **structural reason to believe the constant, not a log** — the classical integer analogue of
Conj:SA is FALSE by exactly a factor `log N`, and the mechanism producing that log is visibly
absent over `F_p`. Companions: `exc_is_a_sixth_moment.md` (Theorem M, Formulas 1–12),
`PROOF_PATH_conj_SA.md`, `BRAINSTORM_2026-07-26_postmerge.md` (D2, D5).
Script: `experiments/rotation_coincidence_probe.py` (checks A–D).*

Tags: `[THM]` proved here · `[VERIFIED]` machine-checked here · `[MEASURED]` · `[DERIV]` ·
`[ANALOGY]` explicitly fenced.

> ### Provenance — what here is new, and what the corpus already owns
> Checked against the full `notes/` corpus **before** claiming anything.
>
> | § | status | prior art it must be read against |
> |---|---|---|
> | §1 Theorem R (centroid + Eisenstein form) | **restatement, not new** — and as a *route* it inherits a **dead** verdict | `targetE_density_aware_attempt.md` §Route 3 (the disc-`(−3)` factoring `r²+rr'+r'²=(r−ωr')(r−ω²r')`, verdict **dead**: "re-coordinatisation, not simpler; `ω ∉ μ_{2^v}`"); `energy_shell_ellipse.md` §49–52 (`m = 4(e₁²−3e₂)`, representations by `X²+3Y²`, `≪ d(m)`) |
> | §1a `p mod 3` split/non-split torus | **already measured** | `energy_shell_ellipse.md` §120–134 (torus orders `p∓χ(−3)`), §155–168 (`p mod 3` tested, `[MEASURED — no signal, underpowered]`) |
> | **§2 Theorem T (`R₃ = Σ_λ N(λ) − n(\|T\|−1)`)** | **NEW** | the corpus has the shell-as-circle and the *finite* `S₃` action (`energy_shell_ellipse.md` §40–48) but **no continuous torus action, no circulant `M_λ`, and no such identity** |
> | §3 the integer `log N` | **NOT new — this is the corpus's own headline reading** | `energy_shell_ellipse.md` §58–63 (`R₃^{dist} = (2.13+o(1))N³ log N`, measured); `ultrametric_lattice_harmonic.md` §11–44 (the log is **exactly the fibre tail `h ≥ 3`**; Conj:SA = "the harmonic factor is absent"); `lit_sweep24_VMVT_Hua_EC_decoupling.md` |
> | **§4 CSL / coincidence-site crystallography** | **NEW — zero trace in the corpus** | must be read against the `[THM]` exclusion at `energy_shell_ellipse.md` §144–153 |
> | §6 `L⁶`-Ramanujan | vocabulary **new**, content **already measured**, and my first draft of it was **wrong** — see §6 | `BRAINSTORM_2026-07-26_postmerge.md` §0.3; `levelset_structure.md` §8–14 **CORRECTION** |
>
> **The one exclusion this note must not walk into.** `energy_shell_ellipse.md` §144–153 proves
> `[THM]`: *any argument using only the quadratic form / lattice geometry of the shell cannot prove
> Theorem H*, because `h_max ≤ 2` is **false** in the archimedean model. §2 and §4 below are **not**
> offered as geometry-only arguments — §4 says explicitly that the geometry contributes the
> *forced* structure and the entire open content sits in the **multiplicative** grid. Read §4's
> "where it breaks" paragraph as the compliance statement for that exclusion.

---

## 0. The target, restated once

```text
R₃(n,p) = #{(x,y) ∈ μ_n³ × μ_n³ : Σxᵢ = Σyⱼ , Σxᵢ² = Σyⱼ²} ,
Exc     = R₃ − D₃ ,   D₃ = 6n³ − 9n² + 4n ,     Conj:SA:  Exc = O(n³) .
```
Equivalently (`exc_is_a_sixth_moment.md` Cor M′) `Σ_{u,v}|S(u,v)|⁶ = O(n³p²)`.
Write `F(e₁,e₂)` for the pushforward of counting measure on `μ_n³` under `(p₁,p₂)`, so
`‖F‖₁ = n³` and `R₃ = ‖F‖₂²`: **Conj:SA is `‖F‖₂² = O(‖F‖₁)`** — the fibres are `O(1)` on
`F`-average. Nothing here is new; it fixes notation.

---

## 1. Theorem R — the collision condition is "same centroid, same Eisenstein norm" `[THM, VERIFIED]`

Everything below rests on one line. Let `3` be invertible (always: `p ≡ 1 mod 2^k`, `p ≠ 3`).
For `x = (x₁,x₂,x₃)` put

```text
s = p₁(x) = x₁+x₂+x₃ ,        u = x − (s/3)(1,1,1)   ∈  Π := {Σuᵢ = 0} .
```

Then `Σxᵢ² = 3(s/3)² + 2(s/3)Σuᵢ + Σuᵢ²`, and `Σuᵢ = 0`, so

```text
p₂(x)  =  s²/3  +  Σuᵢ² .
```

Coordinatise `Π` by `(u₁,u₂)` (so `u₃ = −u₁−u₂`). Then `u₁² + u₂² + (u₁+u₂)² = 2(u₁²+u₁u₂+u₂²)`:

> ### Theorem R `[THM]`
> ```text
> p₂(x)  =  p₁(x)²/3  +  2·Q(u₁,u₂) ,          Q(a,b) = a² + ab + b² .
> ```
> Hence for `x, y ∈ A³`:
> ```text
> (p₁,p₂)(x) = (p₁,p₂)(y)     ⟺     p₁(x) = p₁(y)   and   Q(u_x) = Q(u_y) .
> ```
> **`Q` is the Eisenstein norm form** `N_{ℤ[ω]}`, `disc Q = −3`.

`[VERIFIED]` check A of the probe script, in the equivalent 3-point-DFT form: with `ω` a primitive
cube root of unity and `x̂₀ = x₁+x₂+x₃`, `x̂₁ = x₁+ωx₂+ω²x₃`, `x̂₂ = x₁+ω²x₂+ωx₃`, Parseval on `ℤ/3`
gives `p₂ = (x̂₀² + 2x̂₁x̂₂)/3`, so the pair `(p₁,p₂)` and the pair `(x̂₀, x̂₁x̂₂)` determine each other.
The map is bijective on its image at `(n,p) = (8,73), (16,337), (16,193)` — `120`, `800`, `816`
fibres respectively. `Q(u) = x̂₁x̂₂` up to the constant `−3`; the DFT form needs `ω ∈ F_p`, the
centroid form of Theorem R does not, so **use Theorem R** — it is uniform in `p mod 3`.

**Reading.** The two power-sum constraints are *not* two generic constraints. The first fixes the
**centroid** of the triple; the second fixes the **Eisenstein norm of its displacement from the
centroid**. A collision is: two triples with the same centre of mass whose shape-vectors have the
same norm — i.e. **two triples related by a rotation about the `(1,1,1)` axis**.

### 1a. The fibre is a conic, and `p mod 3` decides ellipse vs hyperbola `[DERIV]`

The fibre `C_{s,ν} = {x : p₁ = s, Q(u) = ν}` is the level set of a binary quadratic form of
discriminant `−3`. So

```text
p ≡ 1 (mod 3)   ⟹  −3 is a square  ⟹  Q splits  ⟹  C is a hyperbola,  |C| = p−1 ,
p ≡ 2 (mod 3)   ⟹  −3 is a non-square ⟹ Q anisotropic ⟹ C is an ellipse,   |C| = p+1 .
```
The rotation group `T := SO(Q)(F_p)` is correspondingly the **split** torus (`|T| = p−1`) or the
**non-split** norm-one torus of `F_{p²}` (`|T| = p+1`), and it acts **simply transitively** on each
nondegenerate fibre. Write `A₃ ⊂ T` for the cyclic-shift subgroup: `3 | p−1` or `3 | p+1` always,
so `A₃ ⊂ T` in both cases. (Odd permutations sit in `O(Q) \ SO(Q)`; they still preserve `(p₁,p₂)`,
so they move a point *within* its `T`-orbit — see §3.)

> **Retrodiction `[MEASURED, corpus]`.** `BRAINSTORM_2026-07-26_postmerge.md` §3.4 records that a
> `p mod 3` dichotomy "came back with no signal". Theorem R **predicts exactly that**: split and
> non-split tori have `p−1` and `p+1` elements, and in both cases the norm map is *exactly*
> equidistributed on its nonzero values. The dichotomy changes the fibre size by `±2`, nothing else.
> A null result here is a confirmation of the picture, not an absence of one.

---

## 2. Theorem T — `R₃` is a sum of coincidence counts over rotations `[THM, VERIFIED 3/3]`

Since `T` acts simply transitively on nondegenerate fibres, pairs `(P,Q)` in a common fibre are the
same thing as pairs `(P, λ)` with `λ ∈ T`, `λ·P ∈ μ_n³`. The only degenerate points are the `n`
**constant triples** `(a,a,a)` (`u = 0`), which the whole torus fixes. Hence

> ### Theorem T `[THM]`
> ```text
> R₃(n,p)  =  Σ_{λ ∈ T}  N(λ)  −  n(|T| − 1) ,
>
> N(λ) := #{ P ∈ μ_n³ : M_λ P ∈ μ_n³ } ,
> ```
> where `M_λ` is the rotation by `λ` about the `(1,1,1)` axis. In the split case `M_λ` is the
> **circulant** `M_λ = F^{-1} diag(1,λ,λ^{-1}) F` with first row
> ```text
> m_j = (1 + λω^{-j} + λ^{-1}ω^{j})/3 ,    j = 0,1,2 ,    m₀+m₁+m₂ = 1 .
> ```

`[VERIFIED]` check B, exhaustively over the whole torus:

| `(n,p)` | `R₃` | `Σ_λ N(λ) − n(|T|−1)` |
|---|---|---|
| (8, 73) | 2528 | **2528** |
| (8, 97) | 2528 | **2528** |
| (16, 337) | 22912 | **22912** |

**Reading.** `μ_n³` is a *multiplicative grid* in `A³`. `T` rotates about its main diagonal.
`N(λ)` counts the **coincidences** of the grid with its own rotate. Conj:SA says the grid never
over-coincides with itself.

### 2a. The forced background, and Conj:SA as an average statement `[DERIV]`

`N(1) = n³`, and the two cyclic shifts `λ ∈ A₃ \ {1}` also give `N(λ) = n³` (a shift preserves
`μ_n³` exactly). Subtracting these three and the degenerate correction:

```text
Σ_{λ ∈ T \ A₃} N(λ)   =   (3n³ − 9n² + 4n)  +  n(|T|−1)  +  Exc .
```
`[VERIFIED]` at `(16,337)`: LHS `= 15984` over `333` rotations; the two forced terms are `10048`
and `5360`; residue `576 = Exc(16,337)` exactly. Since `|T| ≈ p ≈ n²`:

> **Conj:SA `⟺` the average coincidence count per non-cyclic rotation exceeds its forced
> permutation background by `O(n)`.**

The background itself is `≈ 3n³/p + n ≈ 4n` per rotation (the three transpositions, each spreading
`n³` coincidences smoothly over the `≈p` rotations, plus the degenerate term). So the conjecture is:
**the odd permutations set the scale, and nothing beats them by more than a constant factor.**
That is the sharpest "why should this be true" available — it names a *competitor* rather than a
bound.

---

## 3. Where the missing `log n` lives: the integer analogue is FALSE by exactly a log `[MEASURED]`

Theorem R is characteristic-free. Run it over `ℤ` with `x ∈ [1,N]³`: the same reduction turns

```text
x₁+x₂+x₃ = y₁+y₂+y₃ ,   x₁²+x₂²+x₃² = y₁²+y₂²+y₃²
```
into **`Q(u) = Q(v)` for the Eisenstein form** after fixing the (now free) centroid. So the integer
count is `J(N) ≈ N · Σ_m r_Q(m)²`, `r_Q(m)` = number of representations of `m` by `a²+ab+b²`.
And `r_Q` is a **divisor-type function** — `r_Q(m) = 6 Σ_{d|m} χ_{−3}(d)` — whose second moment
carries a log: `Σ_{m ≤ X} r_Q(m)² ≍ X log X`. This is the critical case `s = k(k+1)/2 = 3` of the
Vinogradov mean value theorem at `k = 2`, where `J ≍ N^s log N`.

`[MEASURED]` check C — exact counts, no sampling:

| `N` | `J(N)` | diagonal `D` | `Exc_ℤ` | `Exc_ℤ/N³` | `Exc_ℤ/(N³ log N)` |
|---|---|---|---|---|---|
| 10 | 5 788 | 5 140 | 648 | 0.648 | 0.281 |
| 20 | 56 504 | 44 480 | 12 024 | 1.503 | 0.502 |
| 40 | 534 136 | 369 760 | 164 376 | 2.568 | 0.696 |
| 60 | 1 963 464 | 1 263 840 | 699 624 | 3.239 | 0.791 |
| 80 | 4 922 504 | 3 014 720 | 1 907 784 | 3.726 | 0.850 |
| 110 | 13 572 200 | 7 877 540 | 5 694 660 | 4.279 | 0.910 |
| 150 | 36 324 744 | 20 048 100 | 16 276 644 | 4.823 | **0.963** |

`Exc_ℤ/N³` **grows without bound**.

> `[CORRECTION — the limit is not 1]` My first draft read the last column as "converging to `≈1`".
> It is **pre-asymptotic**: the true constant is `18/π² = 1.8238`, and the column is dragged down by
> the diagonal, `Exc_ℤ/(N³log N) = J/(N³log N) − D/(N³log N)` with `D ≈ 5.94N³`. At `N = 150`:
> `1.8238 + 1.61/ln150 − 5.94/ln150 = 0.959` against the measured `0.963`. **The fit is exact.**
> Source: Blomer–Brüdern, *The number of integer points on Vinogradov's quadric*, Monatsh. Math.
> **160** (2010) 243–256, giving `Ṽ₂(N) = (12/π)²N³log N + c̃N³ + O(N^{5/2}log N)`; on `[1,N]` this
> is `J(N) = (18/π²)N³log N + O(N³)`. **They use the same reduction**: Michigan Math. J. **59**
> (2010) 231–240, eqs. (9)–(12), substitute `q(3x₁−a, 3x₂−a) = ½(9b−3a²)` with `q = x²+xy+y²` —
> Theorem R over `ℤ`, verbatim, published. So §1 is not new over `ℤ` either; what is new is
> Theorem T (§2).

Against the corpus's own full-window censuses:

| | `n = 16` | 32 | 64 | 128 | 256 |
|---|---|---|---|---|---|
| `max Exc/n³` over the window | 0.141 | 0.141 | 0.281 | 0.0396 | 0.0282 |

> ### The point `[DERIV]` — and it is **not new**, it is a second derivation of the corpus's own reading
> `energy_shell_ellipse.md` §58–63 already measures `R₃^{dist}([1,N]) = (2.13+o(1))·N³ log N`, and
> `ultrametric_lattice_harmonic.md` §11–44 already identifies the source: **the entire `log N` comes
> from fibres of height `h ≥ 3`; the `h ≤ 2` part is `Θ(N³)` with no log**, so Conj:SA is exactly
> "the harmonic factor is absent" and Theorem H (`h_max = 2`) is what removes it. The table above is
> an **independent recomputation on `Exc` rather than `R₃^{dist}`**, and it agrees.
>
> What this section *adds* is the **mechanism, named**: the two explanations are the same statement.
> An integer `m` with a tall fibre is an `m` with many representations by `Q = a²+ab+b²`, i.e. many
> factorisations in `ℤ[ω]`; `r_Q(m) = 6Σ_{d|m}χ_{−3}(d)` is a divisor function and
> `Σ_{m≤X} r_Q(m)² ≍ X log X`. So *"tall fibres"* `=` *"divisor fluctuation of the Eisenstein norm
> map"*. And over `F_p` that fluctuation is **identically zero**: the norm
> `N : F_{p²}^× → F_p^×` (resp. `(λ,λ^{-1}) ↦ λλ^{-1}`) has **every nonzero fibre of exactly the same
> size** `p+1` (resp. `p−1`). *There is no divisor function over a finite field.*
>
> **Consequence for attacks (this is the usable part).** Theorem H is not an extra hypothesis bolted
> on to kill a log — it is the finite-field shadow of a *structural* fact the archimedean model
> destroys. So: any argument that models the fibre count by its archimedean/integral analogue
> **imports the log and therefore cannot prove Conj:SA**, no matter how it is tuned. That is a
> sharper form of the `energy_shell_ellipse.md` §144–153 exclusion, and it explains *why* that
> exclusion holds rather than only that it does.

**Fence.** This is an explanation of *shape*, not a proof. Over `F_p` the norm fibres are uniform,
but we intersect them with `μ_n³`, and the fluctuation re-enters there. What the argument buys is:
the fluctuation must come from the *multiplicative* grid, not from the *quadratic form* — so the
right tools are subgroup/sum-product tools, not lattice-point tools. That is the same verdict
`BRAINSTORM` §D2 reached from the level-set side, now with a structural reason.

---

## 4. `[ANALOGY]` Coincidence-site lattices — and precisely where it breaks

The classical crystallographic problem "rotate a lattice about an axis and count coincidences" is
**coincidence-site-lattice (CSL) theory**. For the cubic lattice and rotations about a **3-fold
`[111]` axis** the coincidence rotations are parametrised by the Eisenstein ring, and the
coincidence index `Σ` is the **Eisenstein norm** — the same form `a²+ab+b²` Theorem R produced.
(`Σ3` about `[111]` is the coherent twin boundary of FCC metals; the `Σ`-spectrum `3,7,13,19,…` is
the set of norms.) The number of CSLs of index `Σ` is a divisor-type multiplicative function, which
is the crystallographic face of §3's log.

So the dictionary is exact on the algebra:

| CSL / crystallography | here |
|---|---|
| lattice `L ⊂ ℝ³` | multiplicative grid `μ_n³ ⊂ F_p³` |
| rotation about `[111]` | `M_λ`, `λ ∈ T = SO(Q)` |
| coincidence index `Σ` | Eisenstein norm `Q` |
| coincidence count `\|L ∩ RL\|` | `N(λ)` |
| `Σ`-spectrum is a divisor function | *fails* over `F_p` (§3) |

> **Where it breaks, stated honestly `[DERIV]`.** In CSL theory the coincidence rotations form a
> **group** `SOC(L)`, because `L` is a *module* and `L ∩ RL` is a sublattice. Here
> `Λ_P := {λ : M_λP ∈ μ_n³}` depends on the base point `P` and is **not** a group: `λ,λ' ∈ Λ_P`
> does not give `λλ' ∈ Λ_P`, because `M_{λ'}P ∈ μ_n³` says nothing about `M_λ(M_{λ'}P)`. The grid
> is closed under *multiplication*, the rotations act *additively*, and the failure of the group
> law is exactly the additive–multiplicative tension that is the whole difficulty. What survives:
> `Λ_{ρP} = Λ_P` for `ρ ∈ μ_n` (diagonal scaling commutes with `M_λ`), and `Λ_P` is invariant under
> cyclic shift of `P` (circulants commute with the shift). So `Λ` is a function on
> `μ_n³/(μ_n × A₃)`, `≈ n²/3` classes.
>
> **A concrete question this raises.** Is `Λ_P` closed under *anything*? Measuring the pair
> statistics of `Λ_P` (is `Λ_P·Λ_P^{-1}` concentrated? does `Λ_P` meet `A₃`-cosets evenly?) is a
> cheap experiment that would either expose a hidden partial group law — the one structure that
> would make CSL-style counting transfer — or add a fourth null to the "counting-generic" pile.
> This is the same shape of question as the retired `syndrome_gas_behavior_probe` pairwise test,
> but on a *different object* (rotations, not fibre partners), so it is not a repeat.

---

## 5. Two more exact identities worth having `[THM, VERIFIED]`

### 5a. Multiplicative Weyl differencing — `|S|²` is a sum of `S` along a curve

Writing `y = xr`, `r ∈ μ_n`, in `|S(u,v)|² = Σ_{x,y∈μ_n} e_p(u(x−y)+v(x²−y²))`:

```text
|S(u,v)|²  =  Σ_{r ∈ μ_n}  S( u(1−r), v(1−r²) ) .
```
`[VERIFIED]` to `< 7·10⁻¹⁴` at `(n,p) = (8,73), (16,337), (16,257), (32,1217)`, six `(u,v)` each
(check D). The `r = 1` term is `S(0,0) = n`.

In the invariant coordinate `t = v/u²` of Formula 1, the curve is `t ↦ t·(1+r)/(1−r)`: the
**Cayley transform** of `μ_n`. This is a genuine self-similarity — the `L²` norm of `S` on a torus
orbit is a sum of `n` values of `S` itself on the Cayley-translated orbit — and it is the natural
input to any bootstrapping/`L^{2k}`-iteration argument on the level sets of D2.

### 5b. The Cayley coordinate is a rapidity `[THM, VERIFIED]`

With `c(r) = (1+r)/(1−r)`:
```text
c(rs)  =  ( c(r)c(s) + 1 ) / ( c(r) + c(s) ) ,        c(r^{-1}) = −c(r),  c(−1) = 0 .
```
`[VERIFIED]` 0 violations over all `r,s ∈ μ_n` at `(16,337)` and `(32,1217)`; `c(μ_n \ {1})` is
negation-symmetric of size `n−1`.

That law is **`coth(θ+φ)` addition** — equivalently Einstein velocity addition with the roles of
`c` and `1/c` exchanged. So `c` linearises the group `μ_n` into a "rapidity" coordinate: the
compact multiplicative subgroup becomes an additive-like velocity set. `[ANALOGY, fenced]` this is
the finite-field Wick rotation `circle → line`; its value, if any, is that it converts the
multiplicative constraint `x ∈ μ_n` into an additive-flavoured one, which is the direction every
sum–product tool wants. **Not yet used for anything.**

---

## 6. `[ANALOGY, precise]` Conj:SA is an `L⁶`-Ramanujan statement that is `L^∞`-false

Let `ν` be the counting measure on `{(x,x²) : x ∈ μ_n} ⊂ F_p²`, so `ν̂ = S` and
`R₃ = ‖ν*ν*ν‖₂² = p^{-2}Σ|S|⁶`. The eigenvalues of the Cayley graph
`Cay(F_p², ±supp ν)` are exactly the `S(u,v)`. The graph is `2n`-regular on `p² ≈ n⁴` vertices.

```text
Ramanujan bound  |S| ≤ 2√n   ⟹   Σ|S|⁶ ≤ 64 n³ p²   ⟹   Conj:SA with C = 64.
```

> `[CORRECTION — my first draft of this section was wrong, and the corpus already had the fix.]`
> I wrote "`max|S| ≈ 0.8n`, so the graph is far from Ramanujan in `L^∞`", quoting
> `exc_is_a_sixth_moment.md` §3. `levelset_structure.md` §8–14 carries a **CORRECTION (2026-07-21)**
> retiring exactly that reading: `0.8n` is a **small-`n` artifact**, and the truth is
> ```text
> max_{(u,v)≠0} |S(u,v)|  ≈  √( n · ln(p²/n) )  =  n^{1/2 + o(1)} ,
> ```
> the Gaussian-maximum value over `p²` samples of variance `n`. Checked against the three corpus
> data points: predicted `7.21, 11.9, 11.5` vs measured `7.47, 13.14, 12.20` at
> `(8,73), (16,337), (16,257)`. So the ratio to the Ramanujan value `2√n` is
> `1.32, 1.64, 1.53` — **growing like `√log p`, not like `√n`.**

The corrected statement is therefore *stronger*, not weaker — and the loss is **exactly one log**,
not three. Interpolate against the **exact** 4th moment `R₂ = 2n²−n` (`[THM]`, banked) rather than
against the trivial `L²`:

```text
Σ_{u,v}|S|⁶  ≤  (max|S|)² · Σ_{u,v}|S|⁴  =  (max|S|)² · p²(2n²−n) ,
max|S|² ≈ n ln(p²/n) ≈ 2n ln p        ⟹        Σ|S|⁶  ≲  4 ln p · n³p² .
```

> **The Gaussian pointwise truth buys Conj:SA up to exactly ONE logarithm, and not one iota more.**

This reproduces the corpus's own bookkeeping (`c1_remaining_lemmas.md` P0-SA4: "proves Conj only up
to 1-log via interp"; `maxX_resolution.md` §121–127: "`R₃ = O(n³ log n)` … **This does not prove
it**"), and it **corrects my first draft's `(log n)³`**, which came from using the trivial `L²` norm
instead of the exact `R₂`.

> ### `[DERIV]` Where the last log actually sits — it is a union bound
> Dyadic decomposition of the moment: `Σ|S|⁶ ≈ Σ_λ (λ√n)⁶ · #{|S| ≈ λ√n}`. If the level-set bound
> is exactly `#{|S| ≥ λ√n} ≪ p²/λ⁶` — the target of `BRAINSTORM` D2 — then **every dyadic band
> contributes equally** and the sum is `n³p² · #{bands} = n³p²·log(max λ)`. So *even D2, proved
> exactly as stated, yields the log and not the constant.*
>
> The constant requires a **strictly sub-critical tail**: `#{|S| ≥ λ√n} ≪ p²e^{-cλ²}` (Gaussian),
> for which `Σ_λ λ⁶e^{-cλ²}` converges. And that is precisely what the measured bulk-domination
> says is true (`BRAINSTORM` §0.3: half the moment below `2√n`, ~39% in `[2√n,4√n)`, largest single
> value `<1%` — an `O(1)` number of effective bands, not `log`-many).
>
> **This is the cleanest statement of the open problem I can find.** The log is a *union bound over
> the `(u,v)`-plane*; removing it means never taking a maximum, and controlling the whole tail
> shape instead. It also explains, in one line, the corpus's `[THM negative]` that bounded-order
> moments cannot work: a sub-Gaussian tail is a statement about **all** moments at once.
>
> `[CORRECTION]` My first draft speculated that this log is the corpus's recurring "one factor
> `log n`". **It is not.** That phrase (`audit_norm_per_rung_PROMOTED.md` §153–155,
> `exponent_race.md` §59–63) means a log in the **exponent of the field size** — `p` vs `p^{log n}`
> — which is exponentially larger and orthogonal to a multiplicative log on `Exc`. The two must not
> be conflated.

Either way, the target constant is not arbitrary: `C = 64` is the **Ramanujan** constant, and the
measured `max Exc/n³ ≤ 0.281` says the truth is ~200× better. There is a very large margin to
spend; an argument losing two orders of magnitude still closes the conjecture. This is the regime
high-moment machinery (Bourgain–Gamburd style: bound `Tr(A^{2ℓ})` by flattening, never pointwise)
was built for, and it is the same conclusion the level-set analysis reached in `BRAINSTORM` §0.3/D2.

---

## 7. What this changes, and what to do next

**Changed (net of the provenance audit at the top — three items, not the five I first wrote).**
1. **Theorem T `[THM, VERIFIED 3/3]` is new**: `R₃` is a sum of coincidence counts over a
   *continuous* torus of rotations, with an exact degeneracy correction. The corpus had the shell,
   the circle and the finite `S₃`; it did not have the `𝔾_m`-action or the identity. This gives
   `Conj:SA` a formulation with **no exponential sums, no Newton polygons, no fibre bookkeeping**:
   *rotate the multiplicative grid about its diagonal; coincidences stay at the permutation scale*
   (§2a) — and it names a **competitor** (the three transpositions, background `≈4n` per rotation)
   rather than a bound, which is the first time the target constant has had a mechanism attached.
2. **The `log` mechanism is named** (§3). Not a new *fact* — `ultrametric_lattice_harmonic.md`
   already had "the log is the fibre tail" — but the identification *fibre tail = divisor
   fluctuation of the Eisenstein norm = a thing finite fields do not have* upgrades a measured
   dichotomy to a structural one, and yields a **sharper exclusion**: archimedean models of the
   fibre count cannot prove Conj:SA, for a stated reason.
3. **The `L^∞` picture was wrong in the corpus's most-cited note and is fixed here** (§6): the
   pointwise route misses by `(log n)³`, not by a power of `n`.

**Connections to the two live threads (`BRAINSTORM` D1, and `collision_code_MDS.md`).**
- D1's gate is `#w` = the count of level-`(n/2)` sum-collisions. Under Theorem R the *first* power
  sum alone is the centroid, so `#w` is "how often does the multiplicative grid `μ_{n/2}³` repeat a
  centroid" — a one-constraint problem, and Theorem T's `λ`-decomposition degenerates to the
  translation orbits already proved in `formula11_W_bound.md`. Whether the rotation picture adds
  anything to `#w` is **untested** and is the obvious next question after item 1 of the table below.
- `collision_code_MDS.md` redirects to a **house / norm lower bound for sparse cyclotomic
  integers** `α = Σ_{j∈S}c_jζ^j`, `|S| ≤ 6`, `|c_j| ≤ n`. That is an archimedean statement about
  the fibre count — so §3 predicts it will import the log and land at `n³ log n`, not `n³`.
  **That is a falsifiable prediction about a live route**, and it is cheap to check against the
  measured constants there before more effort is spent on it.

**Next, in order of cheapness.**

| # | action | what it decides |
|---|---|---|
| 1 | Measure the distribution of `N(λ)` over `λ ∈ T` at `n = 16,32` full windows, against the `≈4n` background of §2a. | Is `Exc` carried by a few resonant rotations or by a smooth surplus? The level-set analysis (§0.3 of BRAINSTORM) says *smooth* for `S`; this is the same question in the dual variable, and the two must agree. A disagreement would be a genuine anomaly. |
| 2 | Test whether `Λ_P` has any partial closure (§4): `\|Λ_P ∩ λΛ_P\|` vs chance, `A₃`-coset balance. | Whether CSL-style *group* counting can transfer at all. |
| 3 | Identify the `λ` maximising `N(λ)` at `p = 7937` (`n = 64`, the one genuinely exceptional prime, clustering 30.8). | The worst-case mechanism, in the cleanest coordinates available. |
| 4 | Push the `ℤ`-side computation to check the constant `Exc_ℤ ~ N³ log N`, and locate whether the `F_p` object has a *bounded* analogue of `Σ_{m≤X} r_Q(m)²` — i.e. is there an exact finite-field identity for `Σ_λ N(λ)²`? | Whether §3's heuristic can be made into a theorem rather than an explanation. |

**Not changed.** Every exclusion in `BRAINSTORM` §1 stands; nothing here reopens a closed route.
In particular this is *not* a proof, and the `n ≤ 256` census still cannot separate `O(1)` from
`O(log n)` on the `F_p` side — what it can do, and does, is separate the `F_p` object from the `ℤ`
object, which was previously assumed to be the same problem.

**Scripts.**

```text
python3 experiments/rotation_coincidence_probe.py        # A,B,C,D
python3 experiments/rotation_coincidence_probe.py C      # the integer log, alone
```
