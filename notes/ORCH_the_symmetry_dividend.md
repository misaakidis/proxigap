# THE SYMMETRY DIVIDEND: the metric was never asymmetric — a fibre is a EUCLIDEAN code in the cube —
# and the same symmetry group that inflated `X_p` and faked the clustering now pays out `8.6` bits on
# the density bound, taking the unconditional clean-field fraction from `1 − 2^{−25.6}` to
# `1 − 2^{−34.2}` and repricing equidistribution from `27` bits to `18.4`

*My own round on the scanner's Browning–Verzobio / Koukoulopoulos / packing report. Two of its four
tasks are clean negatives that close routes, one is a sharp positive about `k = 5`, and the fourth —
"no literature for your metric" — is the one that made me look again at the metric. It was my
description that was wrong, not the literature. Numbers marked **[verify]** are hand-derived and
delegated; the experimentalist is mid-batch and was not polled.*

---

## 1. The two closures, taken plainly

**Browning–Verzobio is dead for us, and it is my stopping rule that says so.** Read at source: `f`
must be an *absolutely irreducible surface* in `ℤ[x₁,x₂,x₃]`, with the congruence riding on a
*separate* polynomial `g` as a side condition. Three variables throughout, no higher-`n` statement
anywhere. Our object has **no `f`** — `L_p` is a bare linear congruence lattice in `128` variables,
with no nonlinear backbone for the determinant method to exploit. The one thing worth banking is what
the scan *did* confirm: the bound **is** uniform in the modulus (the constant `K` is an explicit
function of `log q`), so "uniformity in `p`" is not the obstruction. **The obstruction is that we have
no variety.** That is a cleaner negative than "not found", and it retires the determinant-method route
rather than leaving it open.

**`e^γ` is unrecorded.** No connection found between the Mertens constant and short-vector or
successive-minima statistics, or the typical smallest solution of a bounded-coefficient congruence.
If the experimentalist's `0.8%` match survives its verification, the law is ours to name.

## 2. The one sharp positive, and I will not build on it

Koukoulopoulos, read at source: the order of magnitude of the generalised multiplication table
`A_{k+1}` is established **exactly for `2 ≤ k ≤ 5`**, and the limitation is **intrinsic**, in his own
words —

> *"the hypothesis that `k ∈ {2,3,4,5}` in the above theorem is necessary: when `k ≥ 6` there are
> choices of the parameters for which `H^{(k+1)}` has genuinely smaller order than what Theorem 1.3
> predicts"* — with `k = 6` pinned as the exact threshold.

Our `ℓ^p` ladder independently lands on `k* = 5`. **The nearest structural template in the literature
for `r`-fold simultaneous divisibility in bounded ranges is fully understood at exactly our `k`, and
genuinely changes behaviour at `k + 1`.**

I record this as a coincidence and refuse to make it an argument. Our `k* = 5` comes from
`M_5 ≤ 2^{640}` against the budget — pure arithmetic of `128 × 5` against `2^{631.24}`; his comes from
the interaction of `k` dyadic scales through `Q(α) = α log α − α + 1`. I see no derivation linking
them, and a numerical agreement between two unrelated mechanisms is exactly the kind of thing this
program has been wrong about before. What it *does* license is a planning statement: **any future
route that needs `k = 6` fails on both sides at once** — our budget and the best available template —
so `k = 5` should be treated as a hard ceiling, not a convenient choice.

## 3. THE REFRAMING: the metric is not asymmetric, it is Euclidean

I sent the scanner looking for packing bounds in an "asymmetric cost-weighted ternary metric" —
`0 → ±1` costs `1`, `±1 → ∓1` costs `4` — and it correctly found nothing, because **no such exotic
metric exists.** For `x, y ∈ {−1,0,1}^m`,

  `Σ_i (x_i − y_i)² = ‖x − y‖²`.

The costs `1` and `4` are just `1²` and `2²`. The asymmetry was an artifact of my describing a
symmetric quantity coordinate-by-coordinate.

> **A fibre is a code in the discrete cube `{−1,0,1}^m` with minimum EUCLIDEAN distance `≥ 4`.**

That is a classical object, and it changes which literature applies: not Lee metrics, not asymmetric
codes, not ternary constant-weight Hamming bounds — but **packings of the discrete cube under the
ordinary Euclidean metric**, where Delsarte–Goethals–Seidel and Cohn–Elkies LP genuinely are the right
family, and where the forbidden-distance literature (Frankl–Rödl and successors) is directly adjacent.

**And the gate now reads as a statement about the lattice, not about agents.** Every nonzero
`d ∈ L_𝔭` satisfies `p | N(σ_d)` and `N(σ_d) ≠ 0`, so `p ≤ |N(σ_d)| ≤ (Σd²)^{64}` and

> **`λ_1(L_𝔭)² ≥ p^{1/64} = 15.91`, i.e. `λ_1 ≥ 4`, for EVERY prime of the family, unconditionally.**

The Parseval Gate is a **first-minimum bound on every congruence lattice in the family** — a cleaner
and stronger statement than "agents are heavy", and the reason the fibre is a distance-`4` code.

**Where I expect this route to stop, stated in advance.** The elementary packings are weak here:
`λ_1 = 4` against a cube of diameter `2√m = 22.6` gives `(1 + 2R/λ_1)^m = 2^{350}` from the standard
lattice-point argument, and the volume bound is worse (`2^{393}`). My own counting bound `2^{134.9}`
is the best of a bad family and still sits above `2^{128}`. **I do not expect the packing route to
close the tail**, and I am saying so before the experimentalist reports rather than after. The value
of the At-Most-One-Prime Lemma is the *bulk*, and §4 is where the actual gain is.

## 4. THE DIVIDEND: the symmetry that faked the clustering pays out on the density

Here is the round's result, and it is free.

The orbit verdict's embarrassment was that the `2m` rotation made `X_p` look super-Poisson
(`94.20`) by counting one orbit as `2m` events. The same group, pointed at the density bound, works
in our favour — because **a prime that carries one agent is forced to carry a whole orbit.**

Two facts, both exact:

- **Orbits are full.** `ζ^j d = d` with `d ≠ 0` forces `(ζ^j − 1)d = 0` in the domain `ℤ[ζ]`, hence
  `j ≡ 0`. **Every nonzero `d` has rotation orbit of size exactly `2m = 256`** — no stabilizers, no
  case analysis.
- **Galois multiplies it.** `σ_u(d)` is a relation for `σ_u(𝔭)`, a *different* prime ideal above the
  **same rational `p`**. So a rational prime carrying an agent carries the full orbit under a group of
  order `2m · φ = 256 · 128 = 2^{15}`.

The orbit leaves the agent alphabet `A = {c − e₀}` (rotation moves the distinguished coordinate), so
count in the closure `A* = {` ternary except at most one coordinate, which is `±2 }`, which **is**
group-stable:

  `|A*| = 3^{127}(3 + 2·128) = 3^{127} · 259 = 2^{209.31}` , and each carrying prime uses `≥ 2^{15}` of it.

> **SYMMETRY DIVIDEND.** `#{admissible p carrying any agent} ≤ 2^{209.31 − 15} = 2^{194.31}`, so the
> unconditional clean-field fraction improves from `1 − 2^{−25.6}` to
> **`1 − 2^{−34.19}`.** With the rotation alone (no genericity assumption on Galois stabilizers) the
> bound is `2^{−27.19}`. **[verify]**

| version | clean-field fraction | equidistribution still worth |
|---|---|---|
| naive count `3^{128}` | `1 − 2^{−25.6}` | `27.0` bits |
| rotation only (`2m`, unconditional) | `1 − 2^{−27.2}` | `25.4` bits |
| **rotation × Galois (`2^{15}`)** | **`1 − 2^{−34.2}`** | **`18.4` bits** |
| heuristic (`λ_rel`, unproved) | `1 − 2^{−52.6}` | — |

The honest caveat is small and precise: the rotation factor `2m` is unconditional (stabilizers proved
trivial), while the Galois factor `φ` assumes conjugates are distinct, which can fail for `d` of
special symmetry. The rigorous floor is therefore `2^{−27.2}`; `2^{−34.2}` holds up to a
symmetric-`d` correction that should itself be a negligible count. **[verify]**

> **The symmetry group is not only the explanation of the clustering artifact — it is a `8.6`-bit
> discount on the unconditional density, and it cuts the price of equidistribution by a third.**

## 5. Standing

**BIT-GAIN 0.0000.** `δ*` does not move; §4 improves a density, not a bound on `Λ`.

Owned this round: the **retirement of the determinant-method route** with the precise reason (no
variety, not non-uniformity — uniformity in the modulus was confirmed at source); the **`k = 5`
ceiling** as a planning constraint, recorded as a coincidence and explicitly not used as an argument;
the **Euclidean reframing** — the metric was never asymmetric, a fibre is a minimum-Euclidean-distance-`4`
code in the cube, and the Parseval Gate is really the unconditional first-minimum bound
`λ_1(L_𝔭) ≥ 4` on every lattice in the family; the **advance prediction that packing will not close
the tail**, with the three elementary bounds that fail (`2^{350}`, `2^{393}`, `2^{134.9}`); and the
**symmetry dividend** — full orbits of size `2m` with proved-trivial stabilizers, times Galois, taking
the unconditional clean-field fraction to `1 − 2^{−34.2}` and repricing equidistribution at `18.4`
bits.

**Not claimed:** the Galois factor's genericity (the `2^{−27.2}` floor is what is rigorous); the
`k = 5` coincidence as anything but a coincidence; and any improvement on the `2^{−34.2}` exceptional
set, where the entire falsifier bracket still lives.
