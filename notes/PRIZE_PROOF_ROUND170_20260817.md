# THE PRIZE — ROUND 170: Newton & Julia — the fold is a power map **and** a Newton map; the domain is the equilibrium sample of its Julia set; and the certificate's entire looseness is the `e^γ` Mahler gap (measured, decomposed, route priced and closed)

**2026-08-17.** R169 put the safety half inside the *IFS* family of self-similar objects. Newton
fractals and Julia sets are the *dynamical* family — and they turn out to describe the **fold**,
exactly, not by analogy.

## 1. The fold's dynamics: exceptional, non-fractal, and that is why the recursion is exact

Let `f(z) = z²`.

- `J(f)` = the **unit circle**; `Fatou(f)` = the two basins of `0` and `∞`.
- **The FRI domain is `f^{−k}(1)`** — the level-`k` backward orbit of the fixed point. Its union
  over `k` is dense in `J(f)` and **equidistributes to the Brolin–Lyubich measure of maximal
  entropy, which for a power map is Haar on the circle.** So the domain is not "a smooth set": it
  is *the canonical equidistributed sample of the fold's Julia set*.
- Equivalently, potential-theoretically: `μ_n` are the **Fekete points** of the circle —
  `disc(xⁿ−1) = ±nⁿ`, the maximum. The domain maximises every pairwise-separation functional.
- `f` is a **power map** — one of the three exceptional families (power / Chebyshev / Lattès)
  whose Julia sets are *smooth*, not fractal. **This is the dynamical reason the fold recursion is
  exact and lossless** (measured R139/R140, never explained): a power map has no chaotic set to
  lose information into. Every other rational map of degree 2 would give a fractal `J`.
- **Good reduction at every prime**, including 2 (`Res(X²,Y²) = ±1`), so `f` is equicontinuous on
  `ℙ¹(ℂ_p)` and its `p`-adic Julia set is empty for all `p`. *(In-round correction: the fold does
  **not** have bad reduction at 2. What is special at 2 is that `f` becomes **inseparable** — the
  Frobenius — so the involution fibre `{x,−x}` collapses. The distinguished role of 2 is fibre
  collapse and ramification on the **domain**, not chaos in the **map**.)*

## 2. The fold *is* a Newton map, and the two Fatou basins are the campaign's `{0,∞}`

Newton's method for `P(z) = z²−1` is `N(z) = (z + z^{−1})/2`. Under the **Cayley transform**
`φ(z) = (z−1)/(z+1)`:

> `φ(N(z)) = ((z−1)/(z+1))² = φ(z)²` — **`N` is conjugate to the fold**, and `φ` carries the two
> roots `{1,−1}` to `{0,∞}`.

So the Newton basins of the two roots *are* the two Fatou components *are* the campaign's
**boundary strata `{0,∞}`** (R147/R161's "hide rank at the torus boundary"). Hence:

> ### The two attack mechanisms are **Fatou-escape** (boundary-hiding: push rank to `{0,∞}`, leave the Julia set) versus **Julia-covering** (the crystal: stay on `J` and pull back along the covers).

That is the first *dynamical* statement of the two-chirality split the geometric frame has been
carrying since R144. And Cayley's 1879 theorem says the quadratic Newton fractal is a straight
line while the cubic is genuinely fractal — **degree 2 is the unique degree at which a Newton map
is also a power map.** The fold sits at the one doubly-exceptional point of the family.

**Chebyshev, the third piece.** Quotienting by the forced involution `z ↦ z^{−1}` sends `f` to
`T₂(x) = 2x²−1` on `[−1,1]`, and sends `μ_{2n}` to the **Chebyshev–Lobatto nodes** `cos(πj/n)` —
the classical optimal interpolation nodes. Since RS decoding *is* interpolation, this is a second
optimality statement about the domain, complementing R167's "maximally dispersing for
Littlewood–Offord": **the domain is LO-optimal upstairs and Chebyshev-optimal on the involution
quotient.**

## 3. The measurement: the certificate's looseness, decomposed exactly

A relation `d ∈ 𝔭∖0` is a sparse integer polynomial `D(x) = Σdᵢxⁱ` of height ≤ 2 with
`p | Res(D, Φ_{2h}) = ∏_{j odd} D(ζ^j) = N_{ℚ(ζ)/ℚ}(D(ζ))`. Because the `2h`-th roots of unity
are the fold's equilibrium sample (§1), **`log|Res| = h·⟨log|D|⟩` is a discrete Mahler measure**,
and the campaign's certificate is precisely AM–GM applied to it:

`⟨|D|²⟩ = ‖d‖₂²` (Parseval) ⟹ `p² ≤ Res² = ∏|D|² ≤ (‖d‖₂²)^h` ⟹ `‖d‖₂² ≥ p^{2/h}`.

This yields an **exact** decomposition of the looseness, verified to machine precision:

> `log₂(‖d‖²/cert) = [ AM–GM (flatness) defect + 2·log₂(Res/p) ] / h`

Measured (`h = 16`, four primes, all minimal-norm relations,
`experiments/prize_round170_flatness_20260817.py`):

| `p` | cert | min `‖d‖²` | loose | **`Res/p`** | **AM–GM defect** | flat `max/min` | random median flat |
|---|---|---|---|---|---|---|---|
| `10⁶+33` | 5.62 | 9 | 1.60× | **1** | 10.86 bits | 5.75 | 4.81 |
| `10⁷+481` | 7.50 | 11 | 1.47× | **1** | 8.84 bits | 5.91 | 5.31 |
| `10⁸+193` | 10.00 | 19 | 1.90× | **1** | 14.82 bits | 7.68 | 5.85 |
| `10⁹+33` | 13.34 | 19 | 1.42× | **1** | 8.17 bits | 4.48 | 5.85 |

Two findings:

**(a) `Res/p = 1` in every case** — the shortest relation generates `𝔭` exactly, so the index
term is **zero** and **100 % of the certificate's looseness is the AM–GM (flatness) defect.**

**(b) The constant is `e^γ`.** For a typical `d`, `|D(ζ^j)|² ≈ ‖d‖²·Exp(1)`, and
`𝔼[log Exp(1)] = −γ`, so the defect is `≈ (γ/ln2)·h = 0.8327·h` bits and the typical shortest
relation sits at

> ### `‖d‖² ≈ e^γ · p^{2/h} = 1.781 · p^{2/h}` — Euler–Mascheroni,
the classical Mahler-measure-vs-`L²` gap of a random polynomial. Measured ratios
`1.60, 1.47, 1.90, 1.42` straddle `1.781` exactly as a minimum-over-many-candidates should.

**Consequence — the route is priced and closed.** The maximum available gain from sharpening the
AM–GM certificate is **exactly `e^γ`, i.e. 0.83 bits per coordinate**, and it is a *typical*
value, not a bound: the true minimum dips below it. Improving the ℓ² certificate beyond `e^γ` is
not merely hard, it is **false**. Any real gain must come from somewhere other than this
inequality — consistent with R169, which found that at prize scale the binding relations have
`‖d‖² ≈ 150 ≈ 10×` the certificate, so *supply*, not the minimum, is what binds.

**(c) A standing belief is not supported.** The campaign has carried "the short vectors of `𝔭`
are flat Littlewood polynomials pinned to the Clifford torus". Measured, they are
**flatness-typical**: `max|D|/min|D| = 4.5–7.7` for the actual shortest relations versus a random
median of `4.8–5.9` and a flattest-random of `1.39–1.57` — at `p = 10⁹` the shortest relation is
*flatter than typical*, at `p = 10⁸` *less* flat. Flatness and `p`-divisibility are independent
conditions, and the extremal is not selected for flatness. (Which is also *why* the `e^γ` gap
survives: a flat relation would be `e^γ` shorter, but flat vectors are too rare to be relations.)

## 4. The one gain that does survive: non-principality

For `d ∈ 𝔭∖0`, `(d) = 𝔭·𝔞`, so `N(d) = p·N(𝔞) ≥ p·m([𝔭]^{−1})` where `m(C)` is the least norm of
an integral ideal in class `C`; hence `‖d‖² ≥ (p·m)^{2/h}`. The measured `Res/p = 1` says `𝔭` is
principal with a short generator at all four small primes. At the prize, `ℚ(ζ_256)` has
`h⁻ = 2^{63.18}`, so `𝔭` is generically **non-principal** and the certificate strengthens by
`m^{2/128}` — heuristically ~1 bit. It can only help, never hurt; it is **ineffective** (needs
class-group data for `ℚ(ζ_256)`), and it is the same class-group input R132/RSD already touches.

## 5. Where the genuine fractal lives

Not in the fold — §1 says the protocol side is exceptional and chaos-free. The fractal is on the
**decoding** side: list decoding is root-finding (Guruswami–Sudan factors `Q(x,y)`; Prony recovers
nodes as roots of the locator), and Newton's method for a locator of degree ≥ 3 has genuinely
fractal basins — Cayley's problem. The front-line locator degree is `r = a+1` at rung `a`
(R159), so the rungs index Newton degrees. *This is an observation, not a mechanism: the
direction of the correspondence (larger rung = weaker claim, larger Newton degree = harder
Cayley problem) runs opposite, and nothing here derives one from the other.*

## Fences

§1 and §2 are standard complex/arithmetic dynamics plus a two-line conjugacy check (verified);
the identifications `domain = f^{−k}(1)`, `J = circle`, `Fekete/disc = nⁿ`, `Chebyshev–Lobatto
quotient` are exact. The good-reduction-everywhere claim corrects an in-round error and is
verified by `Res(X²,Y²) = ±1`. §3's decomposition identity is exact and checked to `10^{−16}`;
the table is four primes at `h = 16` with *all* minimal-norm relations enumerated (`Res` computed
as an exact integer negacyclic determinant, divisibility by `p` asserted). The `e^γ` law is a
**heuristic** (random-polynomial model) that the four measurements straddle — it is not proved,
and "the route is closed" means the achievable constant is `e^γ`, which is itself unattainable as
a worst-case bound. §3(c) refutes the flatness belief **at `h = 16` only**. §4 is a proved
inequality with an ineffective input. §5 is fenced in place. **No bound moved. The prize is not
proved — but the AM–GM certificate route is now priced at `e^γ` and closed, and the two attack
chiralities have a single dynamical name: Fatou-escape versus Julia-covering.**
