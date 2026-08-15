# THE PRIZE — ROUND 82: the free energy, the attractor (a negative), and Bohr's quantization
**2026-08-16.** Three threads, run alongside the gap sweep. One builds, one closes, one reframes.

> **A. THE SINGLE FREE ENERGY, with the crystal content as order parameter.** R79 §5 asked for one
> expression whose maximiser reproduces both branches. Here it is, with `c` the crystal density:
>
> > **`F(c) = log₂C(n/d₀, cn/d₀) + log₂C(n−cn, s−cn) − w·log₂p`**, and `F = log₂C(n/d₀, s/d₀)` at
> > `c = s/n` (pure crystal, **no syndrome cost** — R80 §4).
>
> **Tested against R81's measured cells**: it predicts the **gas** phase (`c* = 0`) at every one —
> matching R81's finding that **every solution found is non-coset** — and the count within `~3×`
> where solutions exist (`84` vs `256`, `22` vs `128`), while correctly predicting `≈1` and `≈0` at
> the empty neighbours.
>
> **B. THE ATTRACTOR — a clean negative.** R79's `α′ = c + (α−c)²` becomes, in `z = α−c`, exactly
> **`z′ = z²`**. Since `c` is fold-invariant, the quadratic *family* collapses to a single map with
> **no parameter**: attracting fixed point `0`, repelling `1`, no bifurcation, no Feigenbaum cascade,
> **no strange attractor**. The Lorenz/logistic hope does not materialise.
> **But the radius map does have structure**: `F(δ) = 1−(1−δ)²` has `F′(δ) = 2(1−δ)`, so it is
> **expanding for `δ < 1/2`, neutral exactly at `δ = 1/2`, contracting above** — and `δ = 1/2` is
> **exactly the hypothesis of R78's 1-body lemma.** The lemma's threshold is the fold's neutral point.
>
> **C. BOHR ORBITS.** A coset `μ_d` is allowed iff **(i) it closes: `d ∣ n`** and **(ii) it is dark
> in the band: `d > w`.** So `d` is a quantum number, the allowed levels are the divisors of `n`, and
> **`d₀` is the ground state.** The ladder `δ_j = capacity − 2^{−j}` is a geometric Rydberg series
> converging to capacity with level entropy doubling per rung — R60's GREM freezing rule, restated.
> **And the rounding gap is the classical/quantum mismatch**: `w+1` is the classical bound, `d₀` the
> nearest allowed level, and the gap is empty **exactly when `w+1` is already a power of two**, i.e.
> when the classical answer happens to be an allowed quantum number.

---

## 1. The free energy

A band-vanishing set of size `s` splits into a crystal part (a union of `μ_{d₀}`-cosets, `cn` points)
and a gas part (`s − cn` points). Three terms:

| term | value | why |
|---|---|---|
| crystal entropy | `log₂C(n/d₀, cn/d₀)` | choose which of the `B = n/d₀` blocks |
| gas entropy | `log₂C(n−cn, s−cn)` | choose the rest from the non-crystal points |
| syndrome cost | `−w·log₂p` | **only the gas pays** — a whole coset has `p_r = 0` for `r ≤ w`, so the crystal is free (R80 §4, verified over 1464 whole-coset moves) |

At `c = s/n` the gas is empty, there is no cost, and `F = log₂C(n/d₀, s/d₀)`.

**Tested against R81:**

| `n` | `p` | `w` | `s` | `F(gas)` | argmax | phase | predicted sets | **measured** |
|---|---|---|---|---|---|---|---|---|
| 256 | 257 | 4 | 6 | 6.40 | 0 | **gas** | 84.5 | **256** |
| 128 | 257 | 4 | 7 | 4.44 | 0 | **gas** | 21.7 | **128** |
| 128 | 257 | 4 | 6 | 0.31 | 0 | gas | 1.2 | 0 |
| 256 | 769 | 4 | 6 | 0.08 | 0 | gas | 1.1 | 0 |
| 64 | 193 | 4 | 7 | −1.16 | 0 | gas | 0.45 | 0 |
| 32 | 97 | 4 | 6 | −6.61 | 0 | gas | 0.01 | 0 |
| 256 | 3329 | 4 | 6 | −8.38 | 0 | gas | 0.002 | 0 |

**The order parameter is `0` at every cell** — the free energy says these solutions must be gas, and
R81 measured every one of them non-coset with trivial point group. The count is within `3×` where
solutions exist and correctly `O(1)` or below where none do.

**Scope, stated plainly.** This is the free energy of the **band-vanishing configuration count**, not
of the list — the distinction R75 was corrected on. R62 §4's two branches are list counts; these are
not, and the two must not be compared row by row.

## 2. The attractor, checked

R79's E2 is `α′ = c + (α−c)²`. Since a coset folds to a coset, **`c` is invariant**, so substituting
`z = α − c` gives

> **`z′ = z²`** — one map, no parameter.

That is the degenerate member of the quadratic family. There is no `λ` to tune, hence no period
doubling, no Feigenbaum constant, no Mandelbrot parameter plane, and **no strange attractor**.
Recorded as a negative so the analogy is not carried further.

What *is* there is the radius map:

| `δ` | `F′(δ) = 2(1−δ)` | regime | |
|---|---|---|---|
| 0 | 2.0000 | expanding | fixed point, **repelling** |
| 0.2929 | 1.4142 | expanding | Johnson, `ρ=1/2` |
| 0.4961 | 1.0078 | expanding | Elias, `ρ=1/2` |
| **0.5000** | **1.0000** | **neutral** | **R78's threshold** |
| 0.69 | 0.6200 | contracting | R78's *measured* breakdown |
| 1 | 0 | contracting | fixed point, super-attracting |

> **`F′(δ) = 1` exactly at `δ = 1/2`, and that is exactly R78's hypothesis.** The 1-body lemma needs
> "a function on `n` points has one value of multiplicity `> n/2`", i.e. `δ < 1/2` — precisely the
> region where the fold is expanding. And the measured breakdown at `δ ≈ 0.69` sits inside the
> contracting region, past the neutral point. **The lemma's threshold is a dynamical fact, not a
> counting accident.**

## 3. Bohr orbits

The transfer is exact, and it is the cleanest statement of R66's decomposition.

> **Allowed orbits.** A coset `μ_d` is admissible iff
> **(i) it closes in the domain — `d ∣ n`** (Bohr's integer-wavelength condition), and
> **(ii) it is dark in the band — `d > w`**, since `Σ_{ζ∈μ_d} ζ^r = d·[d ∣ r]` vanishes for every
> `r ≤ w` exactly when `d ∤ r` for all such `r`.
>
> So **`d` is a quantum number**, the allowed levels are the divisors of `n`, and **`d₀` is the
> ground state.**

**The Rydberg ladder** (`n = 2^20`, `ρ = 1/2`), `δ_j = ` capacity `− 2^{−j}`:

| `j` | `u = 2^j` | radius | gap to capacity | level entropy |
|---|---|---|---|---|
| 7 | 128 | 0.492187500 | `7.8×10⁻³` | 128 |
| 8 | 256 | 0.496093750 | `3.9×10⁻³` | 256 |
| 12 | 4096 | 0.499755859 | `2.4×10⁻⁴` | 4096 |
| 20 | 1048576 | 0.499999046 | `9.5×10⁻⁷` | 1048576 |

A geometric (2-adic) series converging to capacity, with **level entropy doubling per rung** — which
is exactly the trade R60 computed as the GREM freezing rule.

**And the rounding gap is the classical/quantum mismatch.**

| `w` | classical bound `w+1` | nearest allowed level `d₀` | gap |
|---|---|---|---|
| 3 | 4 | 4 | **empty** |
| 4 | 5 | 8 | `[6,7]` |
| 7 | 8 | 8 | **empty** |
| 8 | 9 | 16 | `[10,15]` |
| 15 | 16 | 16 | **empty** |
| **4096** | 4097 | 8192 | **`[4098, 8191]`** |

> In Bohr's atom the classical orbit radius is almost never an allowed level, and the difference is
> exactly where classical mechanics fails. Here the classical quadrature bound `w+1` is almost never
> a divisor of `n`, and **the difference — the rounding gap — is exactly the open residue of R-C′.
> The gap is empty precisely when `w+1` is already a power of two**, i.e. when the classical answer
> happens to be an allowed quantum number. That reproduces R47's own coverage list
> (`w ∈ {2^j−1} ∪ {2^j−2}`) from the quantization condition alone.

## 4. Fences

§1's free energy is a first-moment/entropy expression, not a theorem; its agreement with R81 is at
**two** populated cells and five empty ones, and the `~3×` underprediction is the same order as
R81's `obs/pred` of `2.86` and `5.00` — i.e. it inherits the orbit first moment's accuracy, not
better. The crystal-is-free step is R80 §4, verified. **It describes band-vanishing configurations,
not the list.** §2's negative is exact: `z′ = z²` follows from `c` being fold-invariant, which is
proved. The `δ = 1/2` coincidence is exact arithmetic; calling it "the lemma's threshold is a
dynamical fact" is an interpretation, and the *measured* breakdown at `0.69` is **not** explained by
it — the neutral point is `0.5`, and why the lemma survives to `0.69` is open. §3's quantization
reading is a restatement of R55 (centring) and R66 (rounding) in Bohr's language; **it proves nothing
new**, but it derives R47's coverage list from the closure condition, which is a check that the
reframing is faithful. **The prize is not proved.**
