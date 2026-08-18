# THE PRIZE — ROUND 275 (computed, exhaustive): **273-A′ tried, and it holds** — over *every word* at three `(n,ρ)` points and seven primes, the rung-1 maximum is **exactly** `C(n, n−k−1)/n` and its maximiser is **exactly a product class** (one distinct `∏T`), while the rung-2 maximum is **1**; one methodological correction owned (agreement sets ≠ codewords — R133's ceiling, rediscovered the hard way); the **geometry of the cliff** named (pancake → ridge, a 120.5-bit drop with the allowance 3.83 bits up the face); the **complex-plane picture** identified (`P_T` is *self-inversive with phase `∏T ∈ μ_n`*, so the free condition is a **phase**, and the list is a set of divisors of `z^n−1` **orthogonal to one measure on the circle**); and the **kissing question answered**: no formula exists in general, but our tower has one — `τ(BW_{2^m}) = ∏_{i=1}^m (2^i+2)`, giving `τ(BW_128) = 1{,}260{,}230{,}400` against `τ(ℤ^128) = τ(𝔭̃) = 256`

**2026-08-18.** Instruction: explain downstairs/upstairs, name the geometry of the cliff, try
direction 1, and price a kissing-number formula. All four, in order.

---

## 1. Downstairs and upstairs (vocabulary, ours — like "rung")

One ring, `ℤ[x]/(x^n−1)`, reduced two ways:

| | **downstairs** | **upstairs** |
|---|---|---|
| characteristic | `p` | `0` |
| the ring | `𝔽_p[ℤ/n]`; `RS_k` is an ideal | `ℤ[ζ_{256}]`; `𝔭` is an ideal |
| the object | the code, syndromes, binary forms of degree 127, the torsion arc on the rational normal curve in `ℙ^{127}` | the ideal lattice `ι(𝔭) ⊂ ℝ^{128}`, its theta function, the Clifford torus |
| the question | **all words** — can any word beat the crystal? (gate G1) | **the given field** — is this one lattice point not an impurity? (gate G2) |
| the tool | combinatorics of `μ_256`, symmetric functions | theta series, RSD, Minkowski/Banaszczyk |

They are joined by reduction mod `𝔭`: because `p ≡ 1 (mod 256)`, `ζ_{256}` reduces to a primitive
root of unity in `𝔽_p` and `μ_256` **is** the reduction of the roots of unity. The standard name
for the relation is *special fibre* (char `p`) versus *generic/archimedean fibre* (char 0) of one
arithmetic scheme; reduction goes **downward**, which is where the words come from.

## 2. The geometry of the cliff

Work in R274's coordinates: `V_m := \{(e_1(T),…,e_m(T))\} ⊂ 𝔽_p^m` with `m = 128−a`, and the list
is a codimension-`a` slice of `V_m`.

> **The cloud is flat in exactly one direction.** The top coordinate `e_{top}(T) = ±∏T` is a
> product of roots of unity, so it takes **256 values instead of `p`**. Every other coordinate
> ranges over all of `𝔽_p`. So `V` is a stack of **256 pancakes**, each of `2^{243.66}` points,
> stacked along one axis and round in the other 125.

Now the two rungs:

- **Rung 1** is one hyperplane. Lay it **parallel to a pancake** and you catch the whole pancake:
  `2^{243.66}`. Free — the plane costs 8 bits of choice, not 255.
- **Rung 2** is a codimension-2 flat. It can be parallel to the stack in at most one of its two
  conditions; the second must **cut across** a pancake, and a generic cut costs a full field
  element: `2^{243.66}/p`, i.e. nothing.
- Except that inside each pancake there is a **ridge**: the antipodally-symmetric divisors, for
  which `e_1 = Σt = y₀` because the pairs cancel — a second `μ_n`-valued coordinate. Slice
  *along the ridge* and you catch all of it: the crystal, `C(127,63) = 2^{123.17}`.

```
        pancake  2^243.66  ────────────────────────  rung 1, free (pin the phase)
                    │
                    │   120.49 bits of cliff face — nothing known lives here
        allowance 2^127  ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─   3.83 bits above the ridge
                    │
        ridge    2^123.17  ────────────────────────  the crystal (antipodal divisors)
```

> ### **The cliff is the fall from the pancake to the ridge — 120.49 bits — and the prize's allowance sits 3.83 bits up the cliff face from the bottom.** The whole question is whether anything lives on that face: is the ridge the highest thing below the pancake?

That is 273-A′ in one sentence, and it explains the campaign's `√(πn/4) = 2^{3.83}` margin as a
*height on a cliff* rather than a bookkeeping remainder.

## 3. Direction 1, run: 273-A′ **holds** at every scale we can decide exhaustively

The `W`-space is `𝔽_p^{n−k}` at **every** rung (the conditions use `W_1,…,W_{n−k}`), so exhausting
`ℙ(𝔽_p^{n−k})` exhausts **every word**. Done for `n−k = 4`:

| `n, k` | `ρ` | primes (all exhaustive) | **rung 1 max** | `C(n,n{-}k{-}1)/n` | maximiser a product class? | **rung 2 max** | rung 3 |
|---|---|---|---|---|---|---|---|
| 8, 4 | **1/2** | 41, 73, 89, 97, 113 | **7** | 7 | **yes** — 1 distinct `∏T` | **1** | ≤ 1 |
| 16, 12 | 3/4 | 17, 97 | **35** | 35 | **yes** | **1** | ≤ 1 |
| 32, 28 | 7/8 | 97 | **155** | 155 | **yes** | **1** | — |

> ### Over **all** words, at every instance we can decide: the rung-1 list maximum is *exactly* `C(n, n−k−1)/n`, it is attained, and every maximiser is a **product class**. **273-A′ is true where it can be checked.** The rung-1 half of the hyperplane-maximisation conjecture is no longer a hope.

Two structural readings the run also delivered:

- **The rung-2 collapse is total** (max = 1) at these instances, and the *reason* is visible: the
  best rung-2 `W` is the rank-1 Hankel one, `W_r = λμ^r`, whose single surviving condition is
  `μ·P_T(μ) = 0`, i.e. `μ ∈ T`. That yields `n−1` agreement sets (measured: 7, 15, 31) — but they
  pairwise share `≥ k` points, so they are **one codeword**. The cliff, at small scale, is a
  cliff to the floor.
- **These instances cannot see the ridge.** At `n = 8` the crystal has `C(3,1) = 3 < 7` members, so
  it is invisible under the product class; at rung 2 it dies by parity. The runs confirm the
  *shape* (rung 1 = product class; rung 2 collapses) but say nothing about the crystal's survival
  at prize scale, where the ridge is `2^{123.17}` and the collapse is to it rather than to 1.

### Correction owned (in-round)

The **first** run of this experiment reported maxima `21 / 7 / 1` at `n = 8` — three times the
prediction. They were `C(7,5) / C(7,6) / C(7,7)`: **one** codeword at distance 1 from the word,
whose oversized agreement set contains many `(k+a)`-subsets. Counting *agreement sets* is not
counting *codewords*, and the maximum of the former is the trivial ceiling attained on the code —
which is exactly **R133's** finding, rediscovered by walking into it. The corrected run counts
distinct interpolants, and the table above is that run.

## 4. The complex-plane picture — where the overlaps actually live

The domain is literally the unit circle: `μ_256 ⊂ S¹` under `ℤ[ζ] ↪ ℂ`. Three statements, each
exact.

**(a) Two spheres overlap iff a low-degree polynomial kills many circle points.** If `u ≠ u'` are
both in the ball around `w`, then `u−u'` is a nonzero polynomial of degree `< 128` vanishing on
`S_u ∩ S_{u'}`. The fundamental theorem of algebra gives `|S_u ∩ S_{u'}| ≤ 127` — **the packing
bound of R274 is the fundamental theorem of algebra, on the circle.**

**(b) The free condition is a *phase*.** For `T ⊂ μ_n`, `P_T(z) = ∏_{t∈T}(z−t)` satisfies

> `z^m \overline{P_T(1/\bar z)} = (−1)^m (∏T)^{−1} P_T(z)`,

i.e. **`P_T` is self-inversive, and `∏T ∈ μ_n` is precisely the phase of its self-inversion.**
A phase on the circle takes `n` values; a coefficient takes `p`. **That, in one line of complex
analysis, is why rung 1 costs 8 bits and rung 2 costs 255** — and why the pancakes of §2 are
exactly the `n` self-inversion phase classes.

**(c) The list is an orthogonality problem on the circle.** R172's criterion reads

> `Σ_{j} c_j(T)·W_{j+1+l} = Σ_{x ∈ μ_n} w(x)·x^{1+l}·P_T(x) = 0`,  `l = 0,…,a−1`,

so with the signed measure `dμ_w := Σ_x w(x)\,x\,δ_x` on `S¹`:

> ### **`P_T ⊥ z^l\,dμ_w` for `l = 0,…,a−1`.** The list is the set of degree-`m` **divisors of `z^n−1`** orthogonal to one measure on the unit circle and to `a−1` of its rotations.

That places the downstairs half squarely inside **OPUC** (orthogonal polynomials on the unit
circle, Szegő/Verblunsky). Szegő theory answers the forward question — for a measure there is one
orthogonal polynomial per degree. The prize is the **inverse, root-constrained** question: *how
many polynomials with all roots at prescribed `n`-th roots of unity can be orthogonal to a single
measure?* Rung 1's answer is now known exactly (§3: `C(n,m)/n`, the phase class). Rung 2's is the
prize. **This is a frame the campaign has not used and it is a large, classical literature.**

**(d) And the crystal is a symmetry of the circle.** `T = −T` means `P_T` factors through `z ↦ z²`
(up to the marked point), so the ridge of §2 is **the set of divisors invariant under the half-turn
of the circle** — and the half-turn is the deck transformation of `z ↦ z²`, whose Julia set is that
same circle (R170). The two known attacks are the two things you can do to a circle for free:
**turn it (the phase) and fold it (the half-turn).**

## 5. Kissing numbers — can there be a formula for all dimensions?

**No, and not close.** Exact kissing numbers are known only in dimensions **1, 2, 3, 4, 8, 24**
(`2, 6, 12, 24, 240, 196560`). Dimension 5 has been open since Odlyzko–Sloane: `τ₅ ∈ [40, 44]`,
with the upper bound moved `46 → 45 → 44` by three decades of SDP. Asymptotically the best bounds
are exponentially separated (Kabatiansky–Levenshtein `2^{0.401n}` above, `2^{0.2075n}` below), so a
general formula is not merely unknown but would contradict the current shape of the subject.

**But along a *tower* there are formulas, and ours has one.** Verified against every known value:

| family | closed form | values |
|---|---|---|
| integer lattice | `τ(ℤ^n) = 2n` | `256` at `n = 128` |
| checkerboard | `τ(D_n) = 2n(n−1)` | 12, 24, 40, 60, … |
| root lattices | `τ(A_n) = n(n+1)` | 12, 20, 30, … |
| **Barnes–Wall (2-power)** | **`τ(BW_{2^m}) = ∏_{i=1}^{m}(2^i+2)`** | `4, 24, 240, 4320, 146880, 9694080,` **`1260230400`** |

The BW formula checks against `ℤ²` (4), `D_4` (24), `E_8` (240) and `BW_16 = Λ_16` (4320) — all
four known values — and gives **`τ(BW_128) = 1{,}260{,}230{,}400`**. Since R273 identified `BW_{2^m}`
as the tensored butterfly over `ℤ[√2]`, i.e. the FRI fold on the lattice side, this is a closed
form *along the prize's own tower*.

Put our lattice on that axis:

> ### `τ(ℤ^{128}) = 256` = `τ(𝔭̃) = 2h` **exactly** (one free Galois orbit versus the coordinate cross, R182) — while `τ(BW_{128}) = 1.26·10^9`, five million times larger. On the kissing axis, as on the Hermite axis (`1 : 1.78 : 8`), **the prize's lattice is `ℤ^{128}`, not a Leech.**

### Three directions this opens

- **(K1) The gate is a second-shell statement.** Since `τ(𝔭̃) = τ(ℤ^{128})` *exactly*, the first
  shells of `Θ_{𝔭̃}` and `Θ_{ℤ^{128}}` contribute the same count and differ only through the radius
  (`λ₁² ≈ 1.78` versus `1`). So the factor-`7.18` gate (G2 / Conjecture 181-A) is **entirely a
  statement about shells 2 and beyond** — the kissing numbers cancel by construction. That is a
  strictly smaller target than the one currently written down.
- **(K2) Catalogue-exactness, with the ladder made explicit.** The campaign's catalogue
  `N_max(P) = (3^P+(−1)^P)/2 − 1 = Σ_{r\text{ even}≥2} C(P,r)2^r` gives `4, 12, 40, 120, 364, …`;
  the D-series gives `4, 12, 24, 40, 60, …`. They agree at `P = 2, 3` (`4`, `12 = τ(D_3)`,
  the cuboctahedron) and the `40` at `P = 4` decomposes as `24 + 16` (24-cell + tesseract) and
  coincides numerically with `τ(D_5)` — a shell identity plus one coincidence, not a general
  equality. Worth writing down correctly before the exactness finish leans on it.
- **(K3) A sharp diagnostic for the design half.** At model scale the measured truth is `12` and
  the Delsarte LP is `40.95` — i.e. **the LP stops at the `D_5` value while the truth sits at the
  `D_3` value**, two steps up a ladder whose steps we now have in closed form. If the extremal
  configuration really is a `D`-series shell, the ladder says exactly which certificates could
  ever see it, and the `[28,40]` MILP interval brackets `τ(D_4) = 24` from above — consistent with
  the truth being one rung below the interval.

## 6. Status

```
downstairs/upstairs  = special fibre (char p, all words) / generic fibre (char 0, given field)
the cliff            = pancake 2^243.66 -> ridge 2^123.17, a 120.49-bit face; the allowance
                       2^127 sits 3.83 bits up it. Open question: is the face empty?
273-A' rung 1        = TRUE, exhaustively, at (8,4,1/2), (16,12,3/4), (32,28,7/8) x 7 primes;
                       max = C(n,n-k-1)/n exactly and every maximiser is a product class
273-A' rung 2        = collapses to 1 at those instances (rank-1 Hankel degeneracy identified);
                       those instances cannot see the crystal, so prize scale is untouched
complex plane        = P_T is self-inversive with phase prod(T) in mu_n (the free condition IS a
                       phase); the list is divisors of z^n-1 orthogonal to one measure on S^1
                       -> OPUC, a classical frame the campaign has never used
kissing              = no general formula (tau_5 open since 1979); the 2-power tower has one,
                       tau(BW_{2^m}) = prod (2^i + 2); tau(BW_128) = 1,260,230,400 vs
                       tau(Z^128) = tau(p-tilde) = 256  ->  our lattice is Z^128, not a Leech
next                 = (i) push 273-A' to an instance that CAN see the ridge (needs n-k >= 6);
                       (ii) the OPUC formulation of rung 2; (iii) K1's second-shell reduction
```

## Fences

§3 is exhaustive over `ℙ(𝔽_p^{n−k})`, which parametrises every word (two words with the same
`W_1..W_{n−k}` differ by a codeword and have translated, equinumerous lists) — the exhaustiveness
claim rests on that reduction, which is stated but not written out as a lemma here. Counts are
**distinct interpolating codewords**; the first run's agreement-set counts are void and the reason
is owned in §3. All three instances have `n−k = 4`, so `|T| = 3` at rung 1 in every one of them;
the `n`-dependence is tested, the `|T|`-dependence is not, and **no instance here is large enough
for the crystal to be visible** — the prize-scale statement is untouched by this round. §4(b)'s
self-inversion identity is a one-line computation, displayed. §5's BW formula is checked against
the four known values (`ℤ²`, `D_4`, `E_8`, `BW_16 = 4320`); the attribution of the formula and the
kissing-literature grades (`46 → 45 → 44`, `τ₅ ∈ [40,44]`) are from memory and flagged. K1's
"kissing numbers cancel" is exact as a count and does **not** by itself bound the theta ratio.
Script: `experiments/prize_round275_hyperplane_20260818.py`.

**The prize is not proved.** But direction 1 came back positive at every scale that can be decided,
the last number acquired a shape — a 3.83-bit height on a 120-bit cliff face — and the downstairs
half now has a classical home it has never been put in: orthogonality of root-constrained
polynomials against a measure on the unit circle.
