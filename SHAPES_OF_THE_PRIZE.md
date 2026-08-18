# THE PRIZE IN SHAPES
### A coding theorist's picture: the Proximity Prize as one sphere packing, drawn

**2026-08-18.** Companion to `LANDING.md` (the problem statement, community-owned),
`GEOMETRIC_PRIZE.md` (the geometric frame) and `SYNTHESIS_TERMINAL_226_272_20260818.md` (the
current state). This document does one thing: it re-tells the prize **entirely in objects a
coding theorist already owns** — balls, spheres, packings, coverings, constant-weight codes, the
Johnson bound, deep holes, association schemes, kissing configurations — and fixes the numbers so
each shape is *drawable*. No figures are drawn here; every section ends with the drawing it wants.
Parameters throughout: `𝒞 = RS[𝔽_p, μ_256, 128]`, `n = 256`, `k = 128`, `ρ = 1/2`,
`p ≡ 1 (mod 256)`, `p ≈ 2^255`, `ε* = 2^{−128}`, so the **allowance is `ε*·|𝔽| = 2^127`**.

---

## 0. The dictionary

| the prize says | a coding theorist sees |
|---|---|
| `𝒞 = RS[𝔽_p, μ_256, 128]` | an MDS code, `[256, 128, 129]_p`, evaluation points = a cyclic group |
| a word `w` at distance `δ` | a centre of a Hamming ball of radius `δn` |
| the list `Λ(𝒞, δ, w)` | the **covering multiplicity** of the code's ball packing at the point `w` |
| `δ*` | the last radius at which the **maximum** multiplicity stays `≤ 2^127` |
| `ε*·\|𝔽\| = 2^127` | ≈ `√\|𝔽\|` — the allowance is the square root of the alphabet |
| a list element | an **agreement set**: a `(128+a)`-subset of `μ_256` on which `w` interpolates |
| "distinct codewords agree in `< k` places" | agreement sets pairwise meet in `≤ 127` points |
| the list, as a family | a **binary constant-weight code** `A(256, 2a+2, 128+a)` — a packing design |
| the MCA challenge | a **line vs. the tube** around the packing |
| the crystal (the known extremal) | the **middle layer** of a 128-dimensional cube of antipodal pairs |
| the residual `3.32` bits | the **Gaussian prefactor** of that middle layer — a kissing-number-style LP gap |

Two structural facts govern everything below and should be stated before any picture:

- **MDS is the packing hypothesis.** Two distinct codewords agree on at most `k−1 = 127`
  positions. That single sentence is what turns the list into a packing.
- **The domain is a group.** `μ_256 ⊂ 𝔽_p^×` is closed under multiplication and under `x ↦ −x`.
  That single sentence is what gives the adversary its two free conditions (§7, §8) — and the
  campaign's finding is that it gives **exactly two**.

---

## 1. Shape one — the ruler, and where the prize sits on it

All radii in units of `1/n = 1/256`, i.e. in *positions out of 256*:

```
0 ────────── 64 ──────── 75 ─────────────────────────── 125 126 127 128 129
   trivially     unique    Johnson                        ↑   ↑   ↑   ↑   ↑
   safe          decoding  1−√ρ = 74.98                   │   │   │   │   δ_min
                                                          │   │   │   1−ρ (capacity)
                                                          │   │   Elias radius = 126.996
                                                          │   δ*_list = 126
                                                          δ*_mca = 125
```

Three things a drawing must show:

1. **Everything proved lives in the first 29% of the ruler.** The best published safety theorem
   ([Hab25], [BCHKS25] Thm 4.6) stops at `74.98`; the prize's answers are at `125` and `126`.
2. **The Elias radius is `126.996`** — for this code it is, to three decimals, the integer `127`.
   It is the exact radius at which the code's balls stop being a packing (§2).
3. **The two answers are one and two positions below that transition.** The prize is not a
   question about the middle of the ruler; it is a question about *the last two teeth before the
   cliff*.

> **Draw:** a single horizontal ruler, ticks at 64/75/125/126/127/128/129, the proved region
> shaded to 75, the open window 75→127 left white, and the two answers marked as a pair of
> adjacent teeth at the far right.

---

## 2. Shape two — the teeth are 255 bits wide

The volume of a Hamming ball of radius `r` in `𝔽_p^256` is `Σ_{i≤r} C(256,i)(p−1)^i`, dominated by
its last term. Moving one tooth multiplies it by `≈ p·(n−r)/(r+1) ≈ 2^255`. Against the
`p^{128}` codewords in a space of `p^{256}` points, the **mean covering multiplicity**
`p^{128}·Vol(r)/p^{256}` is:

| `r` | 125 | 126 | **127** | 128 |
|---|---|---|---|---|
| mean multiplicity | `2^{−513.4}` | `2^{−258.4}` | **`2^{−3.3}`** | `2^{251.7}` |

> ### The RS ball packing at radius 127/256 occupies about a tenth of Hamming space; at 128/256 it over-covers it `2^{251.7}`-fold. **The packing-to-covering transition is one lattice spacing wide, and it is 255 bits tall.**

This is the shape that makes the prize *well-posed*: the answer is an integer over 256 and there
is no ambiguity about which integer, because the steps are a whole field element each. It is also
the shape that makes it *hard*: the quantity being bounded is not the mean but the **maximum**,
and the maximum sits `2^{757}` above the mean at `r = 125` (§13).

> **Draw:** the same ruler, with a log-scale bar chart of mean multiplicity behind it — five bars
> at `−513, −258, −3, +252`, and a horizontal line at `0` (density one) cutting the bars exactly
> between 127 and 128.

---

## 3. Shape three — change coordinates: from distance to rung

Distance is the wrong coordinate. Use **agreement** `= n − δn`, and subtract the dimension:

> **the rung** `a := agreement − k = 128 − δn`.

- `a = 0` is the interpolation threshold: *every* 128-subset of `μ_256` carries a unique
  polynomial of degree `< 128`. There are `C(256,128) = 2^{251.67}` of them.
- Each rung up imposes **one more linear condition** on the word: agreement `k+a` means the `a`
  extra points must be consistent with the interpolant of the first `k`.

The dictionary of the whole prize in this coordinate:

| `a` | `δn` | `δ` | agreement `w = 128+a` | what lives here |
|---|---|---|---|---|
| 0 | 128 | `1/2` | 128 | the trivial explosion, `2^{251.67}` |
| **1** | 127 | `127/256` | 129 | the **list attack**: `2^{243.66}` (proved) |
| **2** | 126 | `126/256` | 130 | `δ*_list` — safety must hold here |
| **3** | 125 | `125/256` | 131 | `δ*_mca` — safety must hold here |
| 4 | 124 | `124/256` | 132 | the campaign's conditionally-closed rung (`2^{65.5}` under RSD) |

**The entire Grand Prize is four rungs deep.** Not a limit, not an asymptotic regime: the first
four linear conditions above the dimension of a single 256-point Reed–Solomon code.

> **Draw:** a four-step staircase, each step labelled with its agreement `128+a` and its
> occupant; the allowance `2^127` drawn as a horizontal line the steps must stay under.

---

## 4. Shape four — the list *is* a packing design

Fix `w`. Every list element `u ∈ Λ(𝒞, δ, w)` gives its agreement set `S_u = {x : u(x) = w(x)}`,
`|S_u| ≥ 128+a`. Two facts:

- `u ↦ S_u` is **injective** (two codewords sharing a `≥129`-set are equal — MDS).
- Any two agreement sets **meet in `≤ 127` points** (same reason).

So, verbatim:

> ### The list at rung `a` is a binary **constant-weight code**: length 256, weight `128+a`, minimum distance `2(a+1)` — equivalently a family of `(128+a)`-subsets pairwise intersecting in at most `127 = k−1` points.

The classical packing bound applies immediately. Call a 128-subset a **core**. Each list element
contains `C(128+a,128)` cores, and no core is shared by two list elements (a shared core forces
two codewords to agree on 128 points). Hence

> `|Λ| ≤ C(256,128) / C(128+a,128)` — the **Johnson / shadow-packing bound**.

| rung `a` | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| packing bound | `2^{244.66}` | `2^{238.64}` | `2^{233.19}` | `2^{228.15}` |
| the prize needs | — | `2^{127}` | `2^{127}` | — |

This is *the* sphere packing of the title, and it is completely concrete: **the points of the
packing are the 128-subsets of `μ_256` (the Johnson scheme `J(256,128)`), the spheres are the
shadows of the agreement sets, and a list is a set of disjoint shadows.** At rung 1 the shadow of
a 129-set is a 129-clique of the Johnson graph; at rung 2 it is the `C(130,128) = 8385`-point
shadow of a 130-set; and so on.

> **Draw:** the Johnson scheme as a large field of dots; one list element = one small blob of
> `C(128+a,128)` dots; the packing = blobs that never overlap; the bound = "how many blobs fit".

---

## 5. Shape five — rung 0 is a perfect packing, rung 1 is exactly half of one

**Rung 0.** Every core is its own list element: `C(256,128) = 2^{251.67}` blobs of one dot each.
A *perfect* packing, trivially. This is why `δ = 128/256` is hopeless and the prize starts below.

**Rung 1.** Here is the adversary's construction, in packing language. Partition all 129-subsets
of `μ_256` by their **product** `∏_{x∈S} x`. Because `μ_256` is a group, that product always lies
in `μ_256`: only **256 classes**, and (multiplying `S` by a root of unity, `gcd(129,256)=1`) they
are all the same size,

> `C(256,129)/256 = 2^{243.662}`.

Each class is *automatically* a packing: if two 129-sets share 128 points, `S = A∪{x}`,
`S' = A∪{y}`, then equal products force `x = y`. And the size against the bound:

> ### `C(256,129)/256` is **exactly one half** of `C(256,128)/129`. The rung-1 attack is a packing design achieving precisely 50% of the Johnson packing bound — and it is realised by one explicit word (`w = x^{255} + x^{128}`, R125), with `2^{243.66} ≫ 2^{127}`.

This is the proved attack side of the list challenge, and it says something a coding theorist
should find striking: **at rung 1 the Reed–Solomon interpolation-set family is a near-optimal
packing design of the Johnson scheme.** Nothing arithmetic is being wasted; the adversary is
within one bit of the pure combinatorial ceiling.

> **Draw:** the 256 roots of unity on a circle; one agreement set of 129 marked points; beside it,
> the 256 product-classes as 256 bins with equal heights; the Johnson bound drawn as a bar exactly
> twice as tall as the bin.

---

## 6. Shape six — **the cliff** (the central picture)

Now step from rung 1 to rung 2 and watch the two curves separate.

```
             rung 1              rung 2              rung 3
packing      2^244.66            2^238.64            2^233.19      (falls  6.0, 5.4 bits)
truth        2^243.66      ──►   ≤ 2^127       ──►   ≤ 2^127       (must fall ≥ 116.7 bits)
allowance    ————— 2^127 ————————————————————————————————————
```

> ### **Every combinatorial bound loses about six bits per rung. The truth has to lose one hundred and seventeen. That gap — a single cliff between rung 1 and rung 2 — is the Proximity Prize.**

Everything else in this document is either an explanation of why the cliff should be there (§7–§9)
or a measurement of how much of it any known method can certify (§11, §14).

Two corollaries worth drawing on the same axes:

- The product-pinned family of §5 does not survive the step: at rung 2 it still has
  `C(256,130)/256 = 2^{243.63}` members, but the packing bound is `2^{238.64}`. The family
  **violates the packing bound by 5 bits**, which is the combinatorial proof that most of its
  members pairwise meet in 128 or 129 points — they are not distinct list elements. The second
  condition is *forced*, not chosen.
- Consequently the cliff's *first* 5 bits are free (pure Johnson). The remaining `≈ 111` are not,
  and no distance-distribution method has ever produced them (§14).
- **The combinatorial floor [R274].** The packing problem itself has a known answer: labelling `ℒ`
  by `𝔽_{257}` and pinning the first `a` power sums (Graham–Sloane) gives a legal packing of size
  `C(256,128+a)/257^a`, i.e. `2^{243.66} / 2^{235.62} / 2^{227.56} / 2^{219.47}` at rungs 1–4 —
  within `1.0 / 3.0 / 5.6 / 8.7` bits of the packing bound. **So at rung 2 the true combinatorial
  maximum is at least `2^{235.62}`, which is `108.62` bits above the allowance.** No certificate of
  any combinatorial kind can ever go below it. Of the cliff's `116.66` bits, **`≥ 108.62` are
  invisible to the whole category, and `≤ 8.04` is all that packing arguments could ever own.**
  The 108 bits are the price of one word: Graham–Sloane's family is a legal packing but is not the
  interpolation family of *anything*.

> **Draw:** two lines on a log-count axis versus rung — a shallow one (packing) and one that falls
> off a cliff (truth) — with the allowance `2^127` as a horizontal rule that the shallow line never
> reaches and the steep line crosses exactly between rung 1 and rung 2.

---

## 7. Shape seven — why the cliff exists: one free condition, and it is one-shot

Complement coordinates make the mechanism visible. Let `T = μ_256 ∖ S`, `|T| = 128 − a`, and let

> `P_T(X) = ∏_{t∈T}(X − t)` — a **monic divisor of `X^{256} − 1` of degree `128 − a`**.

Because `p ≡ 1 (mod 256)`, `X^{256}−1` splits completely, so its monic degree-`m` divisors are
*exactly* the `m`-subsets of `μ_256`. The interpolation criterion (R172) is then as clean as it
can be:

> `w` agrees with a codeword on `S` **iff** `a` prescribed **linear conditions** hold on the
> coefficient vector of `P_T` — i.e. on `(e_1(T), e_2(T), …, e_{128−a}(T))`.

So the prize, stated once and for all in one algebraic sentence:

> ### Regard the `C(256, 128−a) ≈ 2^{251.6}` divisors of `X^{256}−1` of degree `128−a` as a point cloud in the coefficient space `𝔽_p^{128−a}`. **How many of those points can a single affine subspace of codimension `a` contain?** The prize needs `≤ 2^{127}` at `a = 2` and `a = 3`; at `a = 1` the answer is `2^{243.7}`.

And now the cliff is obvious. The point cloud is **degenerate in exactly one direction**:

- the **top** coordinate `e_{128−a}(T) = ±∏T` is the product of a subset of a group, so it takes
  only **256 values instead of `p`**. A hyperplane transverse to that direction catches
  `2^{251.6}/2^8`, not `2^{251.6}/2^{255}`. That is the whole rung-1 attack: **the free condition
  costs 8 bits where a generic condition costs 255.**
- every other coordinate `e_j(T)` ranges over all of `𝔽_p`. There is no second group.

`8` versus `255`: the free condition is **one-shot**, and one free condition buys exactly one
rung. That, and nothing else, is why `δ*_list = 126/256` and `δ*_mca = 125/256` are **one apart**.

> **Draw:** the point cloud schematically as a slab — wide and flat in `p−1` directions, but
> collapsed onto 256 parallel sheets in the "product" direction; a generic hyperplane slicing it
> thinly; the special hyperplane parallel to a sheet catching a whole sheet.

---

## 8. Shape eight — the floor of the cliff: the middle layer of a cube

If the second condition were truly generic, the count at rung 2 would be
`2^{243.6}/p < 1` and the prize would be trivial. It is not, because the adversary has one more
symmetry to spend — and this is where the packing becomes a *classical extremal* object.

`μ_256` is closed under `x ↦ −x`: 128 **antipodal pairs**. If `T` is a union of antipodal pairs
(plus one marked point when `|T|` is odd), then

> `e_1(T) = Σ_{t∈T} t = y_0` — the pairs cancel, and the sum is *also* `μ_256`-valued.

So on the reflection-symmetric sub-family **both** pinned conditions become 8-bit conditions
instead of 255-bit ones. The price is the size of that sub-family: choosing which pairs to include
is choosing a subset of a 128-element set, and the pinned-size constraint puts you on **one layer
of a 128-dimensional Boolean cube** — for `|T| = 128−a` with `a` small, the **middle** layer:

> `C(128,64) = 2^{124.171}`, `C(128,65) = 2^{124.149}`, `C(127,63) = 2^{123.171}`
> (the campaign's exact bookkeeping at the MCA rung lands on `C(128,65)`).

This is **the crystal**, and in a coding theorist's vocabulary it has three names at once:

- **Sperner's middle layer** — the largest antichain of the Boolean lattice;
- the **Erdős–Littlewood–Offord extremal** — the largest fiber of a subset-sum map;
- a **constant-weight code in the folded coordinates** — the agreement set is a union of
  dominoes on the circle of 256 points, `ρ = 1/2` being exactly what centres the layer.

And the third framing tells you what the safety half really is:

> ### At rung `≥ 2` the list is **the largest fiber of the symmetric-function map restricted to a packing design** — a Littlewood–Offord problem on the Johnson scheme. The prize is the statement that its maximum fiber is the middle binomial and nothing larger.

> **Draw:** the circle of 256 points with 128 dominoes across the diameters; an agreement set drawn
> as a choice of dominoes; beside it the binomial profile `C(128, j)` with the chosen layer marked
> at the peak.

---

## 9. Shape nine — the margin is one Gaussian prefactor

The middle layer of a `d`-cube is `2^d/√(πd/2)`: full entropy **minus one half-log fluctuation
term**. That term is the entire margin of the prize:

| quantity | value |
|---|---|
| allowance `ε*·\|𝔽\|` | `2^{127}` |
| the crystal (middle binomial) | `2^{124.15}` (`= C(128,65)`) |
| **margin** | **`2.85` bits** |
| the same statement at the other normalisation | `2^{127}/C(127,63) = √(πn/4) = 2^{3.826}` |

> ### The prize's `ε*` was set exactly **one Gaussian prefactor above the extremal packing**. `2^{−128}` is not a round number chosen for comfort; it is the value that makes the answer `1−ρ−3/n` instead of `1−ρ−2/n` for `n = 256` — the last power of two where that is true.

For a coding theorist this is a familiar disease: the quantity separating truth from bound is not
an exponent, it is a *prefactor* — the same `√(πd/2)` that separates a binomial sum from its
largest term, the same one-loop constant that separates Delsarte's LP value from a lattice's real
kissing number. The campaign's Law 12 ("the vacuum no-go") is the precise statement that **no
bound whose extensive part is tight and whose construction is prefactor-blind can cross it**:
injections, volume packings and frequency chains all reproduce the entropy exactly and miss the
prefactor by construction.

> **Draw:** the binomial profile `C(128, j)` on a log axis; the peak at `2^{124.15}`; the allowance
> drawn as a line `2.85` bits above the peak; the shaded sliver between them labelled *the prize*.

---

## 10. Shape ten — the MCA challenge: a line and a tube, and why it is one rung harder

The list challenge is about one word. The MCA challenge is about a **line**
`L = {f_1 + γ f_2 : γ ∈ 𝔽_p}` — `p ≈ 2^{255}` words on an affine line through word-space. Around
the code sits the **`δ`-tube**: the union of all Hamming balls of radius `δn` about codewords.
`ε_mca` asks:

> how many of the `p` points of a line can lie in the tube *with mutually inconsistent agreement
> sets*, without the whole line being correlated?

and the prize demands the answer be `≤ ε*p = 2^{127} ≈ √p`. So, in one image:

> ### **A line either lies inside the packing's tube, or grazes it in at most the square root of the field's worth of points.** The prize's `ε*` is a Bézout-scale threshold: `√|𝔽|`.

The one-rung difference between the two challenges now has a purely packing-theoretic explanation,
and it is the cleanest structural fact in the whole picture:

| | its objects | is it a packing? | its ceiling |
|---|---|---|---|
| **list** | agreement sets of **one word** | **yes** — MDS forces pairwise intersection `≤ 127` | the Johnson bound applies for free |
| **MCA** | sets sharing a **syndrome class** | **no** — class members may overlap arbitrarily | no packing bound at all |

The campaign's MCA attack one rung below the answer produces a class of `≈ 2^{251.7}` sets — far
larger than any packing of that rung could be (`2^{238.6}`), and legally so, precisely because a
syndrome class is not a packing. **The list challenge is handed the packing bound; the MCA
challenge has to earn it. That is the extra rung.**

> **Draw:** word space as a plane, the code as a line of centres with fuzzy balls, the tube as a
> shaded band; one affine line passing through the band, dotted where it is inside; then two insets
> — "list: disjoint blobs" versus "MCA: overlapping blobs".

---

## 11. Shape eleven — the local picture: this is a kissing-number problem

The global packing bound is 116 bits too weak (§6). Zoom in: what does the *contact graph* of an
extremal list look like? Two list elements are "in contact" when their agreement sets meet in the
maximum allowed `127` points. The campaign built the model-scale version of exactly this graph
(`±`-free 5-subsets of `μ_16`, pairwise sharing `≤ 2` — the determinacy-shadow separation) and
measured every classical certificate on it:

| certificate | value |
|---|---|
| the packing (volume) bound | **44** |
| Hoffman / ratio bound on the conflict graph | 112 *(worse than packing)* |
| **full Delsarte LP** on the exact 18-class association scheme | **40.95** |
| Lovász `θ′` (level-1 SDP) | `= 40.95` — Schrijver's identity, no new information |
| exact set-packing MILP: certified interval | **`[28, 40]`** |
| the **measured truth** (planted, two independent experiments) | **12** |

This is, beat for beat, the phenomenology of a **kissing number in a dimension where the LP is not
tight**: the campaign's own identification is that the measured pair `{40, 44}` is exactly the open
interval of `τ_5`, and `12` is the kissing-catalogue value
(`N_max = (3^P + (−1)^P)/2 − 1`, shells `C(P,r)2^r` at even `r` — a `D`-series polytope ladder:
cuboctahedron `12 = τ(D_3)`, then the 24-cell, then `40 = τ(D_5) = 24 + 16`).

> ### The last three bits of the Proximity Prize are a **lattice-versus-LP kissing gap**. The linear program sees the entropy and one tenth of a bit of the loop; the rest belongs to the arithmetic of the configuration — exactly as in dimension 5, where Delsarte stops a few contacts above the lattice truth and only beyond-LP methods have ever closed it.

> **Draw:** the classic kissing picture (a central sphere, a shell of touching spheres) annotated
> with the four numbers `12 / 28 / 40.95 / 44` as concentric certificates: truth innermost, packing
> outermost, the LP and the MILP dual between them.

---

## 12. Shape twelve — the same packing, drawn upstairs in `ℝ^128`

The safety half has a second half, and it is the *continuous* case of the same linear program.
The prime `𝔭 ⊂ ℤ[ζ_256]` embeds as a lattice in `ℝ^{128}`; the certificate the campaign needs is a
**theta-function bound** on it (`ρ_σ(𝔭∖0) ≤ 6.2147`), which is exactly the statement that a
covolume-1 *stable* lattice cannot be hotter than `ℤ^n` — the Regev–Stephens-Davidowitz conjecture,
applicable here because cyclotomic ideal lattices are semistable (Theorem 132-A).

The two halves in one line:

> ### Both open halves of the prize are **sphere-packing linear programs**: the discrete one on the Johnson scheme (Delsarte/Eberlein, §11), the continuous one in `ℝ^{128}` (Cohn–Elkies/Gaussian, here). Both assert *the `n`-fold convolution of the one-dimensional case is the maximum* — Sperner's middle layer discretely, `θ_3^n` continuously. The hinge between them is Vandermonde (`ΣC² = C(2n,n)`), the bridge is Banaszczyk, and the joining limit is Krawtchouk → Hermite — which is Johnson's `√ρ`.

> **Draw:** a diptych. Left: dots of `J(256,128)` with disjoint blobs and a Krawtchouk profile.
> Right: a lattice in the plane (schematic for `ℝ^{128}`) with Gaussian bumps and a Hermite
> profile. One shared caption: *the same LP, two completions*.

---

## 13. Shape thirteen — the multiplicity landscape (mean versus maximum)

Put §2 and §5 on the same axes and the prize's real difficulty appears:

| at radius `125/256` | value |
|---|---|
| **mean** covering multiplicity | `2^{−513.4}` |
| **maximum** multiplicity, one rung lower (rung 1, proved) | `2^{243.66}` |
| what the prize allows at this rung | `2^{127}` |

The packing is astronomically thin — at `δ = 125/256` fewer than one word in `2^{513}` is covered
at all — and yet a *single* adversarial word is covered `2^{243}` times one rung below. **The prize
is a statement about the extreme upper tail of the multiplicity function of a nearly empty
packing**, and the hot spots are not random: they are the structured words (monomial-sparse,
torsion-coset), i.e. the **deep holes with symmetry**.

Every averaging method — first moment, second moment, annealed free energy, spectral bound,
equidistribution — computes something about the mean or its fluctuations, and the campaign's
repeated finding (R111 onwards, and the exact "frozen-REM" phase diagram: entropy edge `m* = 126`,
saddle `m_ann = 92`, `E[Z] = 2^{−114}`) is that **the annealed mass sits entirely in typically
empty shells**. No moment method crosses from density to pointwise.

> **Draw:** a landscape — a flat plain at height `2^{−513}` with two isolated spikes rising to
> `2^{243}`; the allowance drawn as a low ceiling that the plain never touches and the spikes
> pierce.

---

## 14. What is deliberately *not* in these pictures

Honesty about the frame, because a good picture can mislead:

1. **It is not that the packing bound is weak — it is that the packing *problem* is the wrong
   problem [corrected R274].** Hoffman on `J(256,129)`, the clique–coclique bound and the shadow
   count all coincide to within `0.02` bits, and an explicit construction sits `1–9` bits under
   them at every rung. The bound is nearly tight. What is `108.62` bits away is the combinatorial
   relaxation's own answer. Anything that only knows "pairwise intersections `≤ 127`" is out by a
   hundred bits **because a family that big genuinely exists** — just not as anyone's list.
2. **The distance distribution of the domain is not enough.** R135/R144: the full collision-moment
   hierarchy is void above Johnson, `r = 2` was always its best case, and the involution-refined LP
   adds *nothing* (identical optima at `n = 16`). The missing `≈ 100` domain bits are algebraic,
   not metric.
3. **The measured residual is `+3.32` bits at `ς = 41`** (exact ledger, R268), summed `5.64`, and
   it splits into a **design half `≤ 0.65` bits** (combinatorics; certified interval `[28,40]`,
   LP-invisible) and a **landing half `≥ 1.22` bits** (arithmetic, at `≈ 0.2–0.3` bits per forced
   root). The picture in §11 owns the first; only arithmetic owns the second.
4. **The one-rung difference (§10) is proved on the attack side and conjectural on the safety
   side.** The safety halves of both challenges are `[RSD]`-conditional for structured families and
   `[OPEN]` for the all-words quantifier.

---

## 15. The shot list

If these are drawn, this is the order that tells the story:

1. **The ruler** (§1) — where the prize sits: teeth 125/126 against a proved frontier at 75.
2. **The cliff** (§6) — packing falls 6 bits per rung, truth must fall 117. *The one figure.*
3. **The circle and the dominoes** (§5, §8) — `μ_256`, an agreement set, the antipodal pairing.
4. **The middle layer with the allowance line 2.85 bits above it** (§9) — the margin, to scale.
5. **The slab** (§7) — the divisor point cloud, flat in one direction only.
6. **Line and tube** (§10) — MCA, plus the packing/class inset that explains the extra rung.
7. **The kissing certificates** (§11) — `12 / 28 / 40.95 / 44` as nested shells.
8. **The diptych** (§12) — Johnson scheme and `ℝ^{128}`, one LP.
9. **The landscape** (§13) — mean `2^{−513}`, spikes at `2^{243}`.

---

## Fences

Numbers in §§1–9 are exact arithmetic on the prize parameters, recomputed for this document
(`log₂C(256,128) = 251.673`; packing bounds `244.66 / 238.64 / 233.19 / 228.15` at rungs 1–4;
`C(256,129)/256 = 2^{243.662}` and its exact factor-2 relation to `C(256,128)/129`; Elias radius
`126.996/256`; mean multiplicities `−513.4 / −258.4 / −3.3 / +251.7`). The crystal's exact size
depends on the marked-point convention: `C(128,65) = 2^{124.149}` in the campaign's MCA
bookkeeping, `C(127,63) = 2^{123.171}` in the R111/R172 convention — a one-bit difference that
moves the stated margin between `2.85` and `3.83` bits and is tracked in the round notes, not
re-derived here. §11's numbers are the campaign's own measurements (`prize_round271b_delsarte`,
`prize_round272*_exact/cuts`, `prize_round268_ledger`) at **model scale** (`μ_16`), and their
scaling to the prize is the standing model-to-prize caveat. §10's `2^{251.7}` class count is quoted
from `THE_ANSWERS.md` §1 in that document's own `t`-indexing. The identification of the residual
with a kissing-type LP gap is an identification, not a theorem.

**The prize is not proved.** What this document claims is narrower and, so far as the campaign can
tell, exactly true: the whole problem is one sphere packing on the Johnson scheme `J(256,128)`,
four rungs deep; the adversary's every known move is a symmetry of `μ_256` spent to make a
`255`-bit condition cost `8` bits; there are exactly two such symmetries — the group law and the
reflection — the second one costs a central binomial to use, and the prize's `ε*` was set one
Gaussian prefactor above the result.
