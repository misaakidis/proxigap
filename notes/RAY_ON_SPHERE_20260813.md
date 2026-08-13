# IS IT A RAY-ON-SPHERE PROBLEM? — yes, exactly, for one half; and the measurement says which half
**2026-08-13.** The question was whether this is a ray-on-sphere problem. It is — and not as an
analogy: the dictionary is a chain of **exact identities**, verified to `10^{−13}` over the full
390,625-member catalogue. Parseval puts every configuration on a sphere whose radius carries no
arithmetic; the norm is maximized on exactly one ray (the flat/Littlewood direction); and the
accident condition is exactly a **cone** about that ray. That accounts precisely for the height
half of the problem — and the measurement shows how small that half is: at the census scale the
cone buys **0.17–5.95 bits** while **3.5–20.7 bits** remain purely arithmetic, and the density
inside the cone sits at the naive `8/p` to within a factor of 1.7. Code
`experiments/ray_on_sphere_20260813.py`, data `notes/data_ray_on_sphere.txt`. HANDOFF untouched.

---

## 1. The dictionary, as exact identities

For `α = Σ_j w_j ζ_16^j`, `w ∈ {−2..2}^8`, over the `m = φ(16) = 8` embeddings:

| object | statement | status |
|---|---|---|
| **sphere** | `Σ_t |σ_t(α)|² = m·‖w‖²` | Parseval — the Ramanujan sum `c_16(j−k)` vanishes for `0 < |j−k| ≤ 7`. Verified: max error `2.8·10^{−13}` |
| **ray** | at fixed radius, `|N(α)| = Π_t|σ_t|` is maximized **iff** all `|σ_t|` are equal | AM-GM. The **flat (Littlewood) direction** |
| **angular coordinate** | `u_t := |σ_t|²/‖w‖²` (mean 1), deficit `D := −Σ_t log₂u_t ≥ 0`, zero iff on the ray | Jensen |
| **the identity** | `log₂|N(α)| = (m/2)·log₂(‖w‖²) − D/2` | **exact**; verified to `4.1·10^{−13}` |
| **cone** | `|N| ≥ p ⟺ D ≤ D_max := m·log₂(‖w‖²) − 2log₂p` | rearrangement |

So the radius is pure combinatorics (the weight), and **all the arithmetic content of the height
bound is an angular condition**: how close the spectrum's direction is to the flat ray. The
program's Parseval + AM-GM ceiling (`P1`, the freeze flank) is precisely *"the cone is empty"*,
and the strip's floor — measured last round as where the *typical* configuration stops having
enough norm — is precisely *"the cone swallows the typical direction."* Both flanks are the two
degenerations of one cone.

**Measured angular geometry of the catalogue.** Mean deficit `D = 5.597` (0.700 bits per
embedding) against the Rayleigh/random-spectrum prediction `γ/ln2 = 0.833` — the ternary
catalogue is *flatter than random* by 16%, exactly the mild non-randomness one expects from
bounded coefficients. Perfectly flat members (`D = 0`, exactly on the ray): **480 of 390,625**
(0.12%).

## 2. What the cone does not do

The cone is a **theorem**, hence necessary: measured violations (carriers outside the cone) =
**0** at every prime tested. The question is sufficiency:

| `p` | #cone(p) | #carry(p) | density | naive `8/p` | ratio |
|---|---|---|---|---|---|
| 97 | 380,032 | 30,784 | 8.10·10⁻² | 8.25·10⁻² | **0.98** |
| 641 | 345,584 | 4,864 | 1.41·10⁻² | 1.25·10⁻² | **1.13** |
| 3,329 | 275,728 | 1,152 | 4.18·10⁻³ | 2.40·10⁻³ | 1.74 |
| 12,289 | 179,840 | 128 | 7.12·10⁻⁴ | 6.51·10⁻⁴ | **1.09** |
| 40,961 | 80,512 | 0 | 0 | 1.95·10⁻⁴ | 0 |
| 65,537 | 46,336 | 0 | 0 | 1.22·10⁻⁴ | 0 |

**Inside the cone, the carrying density is the naive `8/p`** (eight degree-one primes above `p`)
to within a factor of 1.7. The cone therefore captures the geometry and **none** of the
divisibility — the two are, to measurement precision, independent.

The bit-split makes the size of each half explicit:

| `p` | geometric bits (the cone) | arithmetic bits (divisibility) |
|---|---|---|
| 97 | 0.17 | 3.48 |
| 641 | 0.57 | 5.87 |
| 3,329 | 1.36 | 7.95 |
| 12,289 | 2.60 | 10.76 |
| 65,537 | 5.95 | 19.41 |

The sphere buys between 5% and 25% of the constraint; the rest is arithmetic.

## 3. The answer, and where it points

**Yes — the height half of the problem is exactly a ray-on-sphere problem, and it is the half
that is already spent.** At the prize point the same accounting reads 5.24M bits of norm
available against 2.74M required (ratio 1.9, `CONCENTRATION_139` §C): **the cone is not empty by
a factor of two**, so the sphere argument is exhausted at the strip's floor and every remaining
bit of the strip is divisibility. That is the same conclusion three independent routes reached
this window — moments floor at `2^{s/2}`, heights die at the floor (sharp to one bit by P4),
pointwise rigidity is provably false mid-strip — now with the geometric reason: *the strip lives
where the cone is wide open.*

Three named problem-classes the dictionary connects to, all on the geometric side:

- **Littlewood flatness** — the ray *is* the flat direction, and "how close can a ternary
  polynomial come to flat" is the famous open problem. The 480 exactly-flat members at `N = 16`
  are the small-scale shadow of it.
- **Lattice points on spheres / Linnik–Duke equidistribution** — the counting question is how the
  catalogue's directions distribute on the sphere; the measured deficit `0.700` vs Rayleigh
  `0.833` is that distribution's first moment.
- **Linear forms in logarithms** — `D` is literally a linear form in `log|σ_t(α)|`, so Baker-type
  lower bounds are the natural tool for *keeping the cone empty*. That is the one direction in
  which the sphere picture might still pay: it would sharpen the freeze flank, not the strip.

**The honest limit of the metaphor**: a ray-on-sphere problem is about *directions*; our
remaining difficulty is about *which prime ideal divides*, which the direction does not see. The
sphere tells you a configuration **could** be an accident; only the arithmetic says whether it
**is** one.

**Fences.** Sections 1–2 are exact identities plus a full-catalogue measurement at `N = 16`
(390,625 members, six primes); the cone's necessity is a theorem and the zero-violation column is
a check, not evidence. The independence of cone-membership and divisibility is measured at six
primes at one scale, not proved. §3's prize-scale numbers are carried from
`CONCENTRATION_139`. The three literature connections are namings, not imports. Nothing here
advances the prize; the strip remains open. HANDOFF untouched per instruction.
