# The orthocentre theorem — the triple points of the `2^m`-gon, for every `m`

*2026-09-18. Closes item 1 of `notes/HANDOFF_20260918.md` §4 (the chord bound `3`) for every `m`, with a classification and an exact
census. Harness `experiments/ns1006c_orthocentre.py` (`PASS O1–O7`, ~10 s). Status tags as in `AGENTS.md`. `corpus/` not touched.
**The prize is not proved; this is the base case (petals of size 2) of the pencil statement, and a tool.***

---

## 0. The statement `[P]`

`n = 2^m`, vertices `μ_n` on the unit circle. A *chord* is a pair of distinct vertices; chords through a point off the circle are
pairwise disjoint.

> **Theorem O.** Let `P` be a point of the plane that is not the centre and not a vertex, and let three chords of the `2^m`-gon pass
> through `P`. Then exactly one of the following holds.
> - **(altitudes)** there is a unique inscribed triangle `x_1x_2x_3` whose three altitudes are the three chords; `P = x_1 + x_2 + x_3` is its
>   orthocentre, and the chord from `x_i` ends at `x_i' = −x_jx_l/x_i`;
> - **(mirror)** one chord is a diameter and the other two are mirror images of each other across it.
>
> **No fourth chord passes through `P`.** The number of triple points is exactly **`n(n−4)(n−8)/6 + n(n−4)^2/8`** (`16, 544, 6 720, 64 640`).

So the "unexplained syzygies" of FRAME §5⁹⁹…(concurrent chords) are **orthocentres**: every inscribed triangle that is not right, not
isosceles and has no tangent altitude contributes one — `Θ(n^3)` of them, none symmetric, each a pencil with exactly three members.

## 1. The chart: chords are lattice points, points of the plane are waves `[P]`

Write a chord by its **midpoint direction** and its **half-width**: endpoints at angles `S ± D`, i.e. `x = ξ^{s+d}`, `x' = ξ^{s−d}`, `ξ = e^{iπ/n}`,
`S = πs/n`, `D = πd/n`, `s ≡ d (2)`. The chord is the line `\{z : \mathrm{Re}(z\,e^{−iS}) = \cos D\}`, so it passes through `P = (X, Y)` iff

> **`\cos D = X\cos S + Y\sin S`.**

In the `(S, D)` chart the chords of the polygon are the points of a lattice, and **the chords through `P` are the lattice points on one
sinusoid** — amplitude `|P|`, phase `\arg P`. The two degenerate waves are straight lines: `D = π/2` (the centre: all diameters — the
*period*) and `S = \text{const}` (a point at infinity: a parallel class — the *reflection*). Theorem O says: **a wave that is not a straight line
meets the lattice in at most three points.**

Three chords are concurrent iff the rows `(\cos D_i, \cos S_i, \sin S_i)` are dependent:

> `\cos D_1\sin(S_2−S_3) + \cos D_2\sin(S_3−S_1) + \cos D_3\sin(S_1−S_2) = 0`,

and product-to-sum turns this into **six sines**, `Σ_i [\sin(t_i + D_i) + \sin(t_i − D_i)] = 0`, `t_i = S_j − S_l` (cyclic), all at multiples of `π/n`.

## 2. The six-sine lemma: a cancellation is a coincidence or a right angle `[P]`

**Lemma (real Lam–Leung at `2^m`).** `\sin(πk/n)`, `1 ≤ k ≤ n/2`, are linearly independent over `ℚ` (they are `ξ^k + ξ^{n−k}` up to the factor `2i`, and `1, ξ, …, ξ^{n−1}`
is a basis of `ℚ(ξ)`). Hence a signed sum of sines at multiples of `π/n` vanishes iff its terms **cancel in pairs**, and two terms cancel
iff

> **(N)** `β ≡ −α`  or  **(Π)** `β ≡ α + π`  `(\mathrm{mod}\ 2π)`.

For the six sines of §1 the dictionary is:

| pair | (N) means | (Π) means |
|---|---|---|
| `(i+, i−)` | `2t_i ≡ 0`: chords `j, l` are **parallel** | `2D_i ≡ π`: chord `i` is a **diameter** |
| `(i+, j−)` | `S_i − D_i ≡ S_j − D_j`: chords `i, j` **share an endpoint** | `x_ix_j = −x_lx_l'`: side `x_ix_j` is **perpendicular** to chord `l` |

Every (N) is an *incidence* — something coincides — and every (Π) is a *half-turn* — something is perpendicular, because `−1` is the only
non-trivial thing a vanishing sum of `2`-power roots of unity knows about. At a point `P` off the centre, the circle and infinity all
incidences are excluded, so **only right angles are left.**

**Proof of the classification.** *No diameter.* No pair `(i+, i−)` can occur, so the matching is a hexagon `1±–2∓, 2±–3∓, 3±–1∓`; renaming
the endpoints of each chord (`d_i → −d_i`) brings all eight hexagons to `1+–2−, 2+–3−, 3+–1−`. Each pair is (N) or (Π); (N) is a shared endpoint;
so all three are (Π): `x_jx_l = −x_ix_i'` for `i = 1, 2, 3` — the chord from `x_i` is perpendicular to the side `x_jx_l`. These are the altitudes. *One
diameter,* say chord 3: `\cos D_3 = 0` and four sines remain; `(1+,1−)` would make chords `2, 3` parallel or chord 1 a diameter, so the matching
is `1+–2−, 1−–2+` (after renaming), both (Π): `D_1 + D_2 ≡ 0`, `S_1 + S_2 ≡ 2S_3 + π` (or the equivalent pair), which says the endpoints `S_2 ± D_2` are the
reflections `2S_3 + π − (S_1 ± D_1)` of those of chord 1 across the diameter. Two diameters meet at the centre. ∎

**Proof that there is no fourth chord.** A point other than the centre lies on at most one diameter. If chords `0, 1, 2, 3` pass through `P`
and chord `0` is a diameter, chords `2` and `3` are both the mirror image of chord `1`. If none is a diameter, triples `(1,2,3)` and `(1,2,4)` are both
altitude triples, with labellings `x` and `y`. Dividing two of the three relations,

> `x_2/x_1 = x_1x_1'/(x_2x_2') = y_2/y_1`,  `y_i ∈ \{x_i, x_i'\}`.

`(y_1,y_2) = (x_1,x_2)` gives `x_3x_3' = −x_1x_2 = x_4x_4'`: chords `3, 4` parallel. `(y_1,y_2) = (x_1,x_2')` gives `x_2' = x_2`. `(y_1,y_2) = (x_1',x_2')` gives `ρ := x_2/x_1 = x_2'/x_1'`, and then
`ρ = x_1x_1'/(x_2x_2') = ρ^{−2}`, so **`ρ^3 = 1`, hence `ρ = 1` — because a `2`-group has no element of order `3`.** ∎ The same argument gives uniqueness of the triangle.
At `n = 12` there are `24` points with four chords (O7); this is the only place the proof uses `2^m` beyond the lemma, and it is Poonen–
Rubinstein's phenomenon (multiplicity `> 3` needs `6 \mid n`; quoted from memory) seen from the inside, and extended to the exterior of the circle.

**The census `[P]`, `[T]` O5.** Altitude type: triangles `\binom n3`, minus right `n(n−2)/2` (orthocentre is a vertex), minus isosceles `n(n−2)/2` (an altitude is a
diameter; `+n` for right isosceles counted twice), minus those with an altitude *tangent* at `x_i`, `x_i^2 = −x_jx_l`: `n(n−4)/2`. Total `n(n−4)(n−8)/6`. Mirror type:
per vertex-axis, the chords that are not through a fixed vertex, not perpendicular or parallel to the axis and not diameters number
`(n−4)^2/2`, in mirror pairs; `n/2` axes; no two pairs meet the axis at the same point (that would be five chords). Total `n(n−4)^2/8`.

## 3. What is going on, geometrically

- **Three pencils, three pictures.** Through the centre: the diameters (`x' = −x`, the period). Through a point at infinity: a parallel class
  (`x' = c/x`, a mirror). Through any other point: the involution `x ↦ x'` has at most three polygon pairs, and when it has three that are not
  mirror-forced it is **`x_i ↦ −e_3/x_i^2`** on a triangle, `e_3 = x_1x_2x_3` — *square, invert, half-turn*: the fold `x ↦ x^2` composed with a
  reflection and the antipode. The point is `P = e_1`.
- **The orthocentre family is a torsion coset, not an accident.** `x_i' = −x_jx_l/x_i` is a monomial map `𝔾_m^3 → 𝔾_m^6`: altitude triples are *one
  three-dimensional torsion coset* of the concurrency hypersurface `\det(1,\ x_i+x_i',\ x_ix_i') = 0 ⊂ 𝔾_m^6`. With the lemma's dictionary, the
  `2`-power torsion of that hypersurface is **exactly** the union of five families of torsion cosets — *vertex* (shared endpoint), *direction* (three
  parallels), *centre* (three diameters), *mirror*, *altitude* — and **it has no isolated torsion point at all**. For this variety statement **(I)** of
  the handoff holds with the constant `0` (triples with two equal chords aside), and statement **(R)** reads: the only cosets that carry more than three members are the
  centre and the directions.
- **A third currency that buys nothing.** Period and reflection are the two currencies that carry bulk; the right angle is a third
  exact, non-symmetric mechanism — present in `Θ(n^3)` configurations — but each of its pencils is full at three. It is what a *bounded*
  (RESIDUE) term looks like: many configurations, none of which is a family.
- **A hidden symmetry.** Concurrency is algebraic, so `x ↦ x^g`, `g` odd, permutes the concurrent triples (O6) although it is not an isometry
  and does not preserve inside/outside (it maps altitude triples to altitude triples and mirror triples to mirror triples, the
  relations being monomial). The symmetry group of the configuration of triple points is the affine group `\{x ↦ c\,x^g\} = ℤ/n ⋊ (ℤ/n)^×`, of order
  `n^2/2`; the dihedral group is its subgroup `g = ±1`, of order `2n`.
- **Valuations see it too.** `|x − y| = 2\sin`, and `|1 − ζ^j|` for `v_2(j) = e` is the product of the `2^e` chords to the points of the fibre of `j` under
  `e` folds (`1 − x^{2^e} = ∏(1 − ωx)`), while the odd-level chords are multiplicatively independent (cyclotomic units at prime-power
  conductor). Ceva's form `∏\sin = ∏\sin` of concurrency therefore says: *the two triples of chords have the same leaves on the tree* — either
  the same nodes or one node split and one pair merged, `\sin 2x\,\sin y\,\cos y = \sin x\,\cos x\,\sin 2y`. (`[T]`: holds at all `7 280` triple points, `n ≤ 32`;
  scratch.) This is the multiplicative shadow of the lemma; the additive form above is the one that proves things.

## 3½. Mirrors, rotations and the half-turn: the same dictionary in the dihedral group `[P]`

On the circle a mirror is `M_c : z ↦ c/z` (axis through `±\sqrt c`) and a rotation is `R_ω : z ↦ ωz`. **Two mirrors make a rotation by twice the angle
between them:** `M_c∘M_{c'} = R_{c/c'}`. So two **perpendicular** mirrors (`c' = −c`; the `x`- and `y`-axes are `M_1`, `M_{−1}`) make the **half-turn** `R_{−1} : z ↦ −z`, the
antipodal map; with the identity they form the four-group `\{1, M_c, M_{−c}, R_{−1}\}` of a cross of perpendicular axes, and a generic orbit is a
rectangle `\{z, c/z, −z, −c/z\}`: two antipodal pairs, i.e. two diameters that are mirror images of each other in both axes. The line through an
antipodal pair `±x` is itself a mirror axis (`M_{x^2}`), and its image under `M_c` is the diameter through `±c/x`.

**A chord is a mirror.** The chord `\{x, x'\}` is swapped by exactly one mirror, `M_{xx'}`, whose axis is its perpendicular bisector. The product `xx'`
is the chord's *direction* (the coordinate `S` of §1, `xx' = ξ^{2s}`), and

| chords | mirrors | in the lemma |
|---|---|---|
| parallel, `xx' = yy'` | the same mirror | (N) on `(i+,i−)` |
| perpendicular, `xx' = −yy'` | perpendicular mirrors: their product is the half-turn | (Π) |
| diameter, `x' = −x` | the chord *lies on* an axis (`M_{x^2}`), and is swapped by the perpendicular one (`M_{−x^2}`) | (Π) on `(i+,i−)` |

So the two bulk pencils are the two ways a chord can be tied to the four-group of a cross: **all chords swapped by one mirror** (a parallel
class — point at infinity) and **all chords swapped by the half-turn** (the diameters — the centre). Theorem O says that a pencil through any
other point is held together only by right angles — by pairs (side, altitude) whose mirrors multiply to the half-turn — and such a
pencil closes up after three chords. This is the geometric content of the handoff's "*one mirror pairs the window, two mirrors make a
rotation*": the period `μ_2` is the product of two perpendicular mirrors, the period `μ_M` of two mirrors at angle `π/M`.

## 3¾. The horizon: lines extended to infinity, and the dual theorem `[P]`

Extend a chord `\{x, x'\}` to a full line: it meets the line at infinity in one point, its **direction `c = xx' ∈ μ_n`** — so the horizon carries a second
copy of the polygon (as mirrors `M_c`; as angles `S = \tfrac12\arg c` mod `π`, the double cover again). In the chart, `P → ∞` in direction `ψ` makes the wave
`\cos(S − ψ) = \cos D/|P|` steepen into the vertical lines `S = ψ ± π/2`; `P → 0` flattens it to `D = π/2`. At the horizon the concurrency relation loses its
additions: it becomes the monomial relation `x_1x_1' = x_2x_2' = x_3x_3'`, the same kind of relation the tree reads. Both axes of the chart carry the tree:
`v(2\sin(S_i − S_j)) = 2^{v_2(s_i−s_j)}` (how nearly parallel) and `v(2\cos D) = 2^{v_2(d − n/2)}` (how nearly a diameter).

**Pole and polar exchange the two bulk pencils.** The pole of the chord `(S, D)` is the meeting point of the tangents at its ends, `e^{iS}/\cos D`; chords through `P`
↔ poles on the polar line of `P`; centre ↔ line at infinity; a point at infinity ↔ the perpendicular axis; a vertex ↔ its tangent. Theorem O dualises to:
> *a line of the plane contains at most three of the `\binom n2` tangent-intersection points of the `2^m`-gon, unless it is the line at infinity (`n/2` poles, of
> the diameters), one of the `n` mirror axes (the poles of a parallel class), or one of the `n` tangents.*

## 3⅞. The radial coordinate: from the singularity to the horizon, and the shell where they meet `[P]` / `[T]` / `[C]`

Give a point `P` its **`2`-adic radius `v(P)`** (`v(1−ζ) = 1`). The singularity (the centre, where all vertices coincide mod `1−ζ`) is `v = +∞`; the horizon is `v = −∞`.

- `[P]` **Orthocentres lie on the unit shell `v(P) = 0`**: `P = x_1 + x_2 + x_3 ≡ 3 ≡ 1 \pmod{1−ζ}`.
- `[P]` A mirror point on the axis through `u = e^{iS_0}` is `P = ρu`, `ρ = \cos D/\cos(S − S_0)`, so **`v(P) = v(2\cos D) − v(2\cos(S−S_0))`**: (nearness of the chord to a diameter) minus
  (nearness of the chord to the perpendicular parallel class). It takes every sign.
- `[P]` **Axis duality.** `J_u : \{x, x'\} ↦ \{x, u^2/x'\}` (flip one endpoint across the axis; well defined on mirror pairs) exchanges `D` and `S − S_0` — the two coordinates of
  the chart, *sum and difference* — hence `ρ ↦ 1/ρ`, `v ↦ −v`: it is the inversion `P ↦ 1/\bar P`, it maps mirror points to mirror points, and it exchanges the pencil of
  diameters with the parallel class perpendicular to the axis. **Singularity and horizon are exchanged by an exact symmetry.** `[T]` (`experiments/ns1006f_radius.py`):
  mirror points by radius at `n = 32`: `128, 64, 256, 2240, 256, 64, 128` at `v = −6, −4, −2, 0, 2, 4, 6` — symmetric, likewise `n = 16, 64`.
- `[P]` Corollary of Theorem O: **off the unit shell every triple point is forced by a mirror.** The non-symmetric coincidences exist only at `v = 0`, where neither end is near.

`[C]`/plan — *induction from both ends.* The two exact inductions of the handoff are the two radial directions: the top-bit fold `x ↦ x^2` (Thm 6/10) walks from the
singularity outwards (it is exact on periodic sets, the `v = +∞` end), the low-bit restriction (Thm 12) walks from the horizon inwards (exact on localised /
mirror-type sets). Each is lossy exactly where the other is exact, and J exchanges them. The chord case says what the meeting point looks like: a shell on which
the only surviving mechanism is the right angle, full at three. The general statement to aim at is **(SHELL)**: *for a non-sparse line, certificates not carried
by a period or a mirror have unit radius (their defining ratios are `2`-adic units), and on the unit shell the number of members of a pencil is `O_r(1)`.* The first half
is a valuation statement of the type (TD)/(K1); the second is where smoothness of the domain (no odd torsion: `ρ^3 = 1 ⇒ ρ = 1`) and the split prime (`(K2)`) enter.
Next test: the `2`-adic radius of the isolated certificates measured in the handoff (`11, 26` at `(3,2)`; `32, 40` at `(4,2)`).

## 3¹⁵⁄₁₆. One theorem, two metrics: the ultrametric localises, the archimedean metric rigidifies `[P]` / `[T]`

Write a chord by its doubled midpoint `σ = x + x'` and its direction `c = xx'`. It passes through `P` iff **`σ = P + \bar P\,c`** — one linear equation, read twice.

**Ultrametric reading (the cross of axes; radius).** Complex conjugation fixes the one prime above `2`, so `v(\bar P) = v(P)`. Subtracting the equations of two chords through `P`,

> **(U1) `v(P) = v(σ_1 − σ_2) − v(c_1 − c_2)`** — the radius is (how far apart the midpoints are) minus (how far from parallel the directions are), both in the tree;
> **(U2)** `v(x + x') ≥ v(P)`: *through a point near the singularity every chord is nearly a diameter* (`x' ≡ −x \bmod π^{v(P)}`);
> **(U3)** `v(c_1 − c_2) ≥ 1 − v(P)`: *through a point near the horizon all chords are nearly parallel* (`c_1 ≡ c_2 \bmod π^{1−v(P)}`).

Proofs: (U1) is the subtraction; (U2) is the ultrametric inequality in `σ = P + \bar Pc` with `c` a unit; (U3) is (U1) with `v(σ_1−σ_2) ≥ 1`. `[T]` `experiments/ns1006g_two_metrics.py`, exact in `ℤ[ζ]`,
every pair of chords at `n = 8, 16, 32` (`104 160` points at `n = 32`, radii from `−14` to `7`). So the two bulk pencils are not isolated objects: they are the two ends of a
**filtration by radius** — depth `r` towards the singularity means "period to precision `π^r`", depth `r` towards the horizon means "mirror to precision `π^r`" — and the axis
duality `J` of §3⅞ exchanges the two filtrations. This is the geometry of the sketch with a cross of axes: the vertical chords (one mirror), the two diameters
(the half-turn), and a radius that says how far a point is from either.

**Archimedean reading (the polygon and its diagonals; angle).** The same equation with `P = (X, Y)` real is `\cos D = X\cos S + Y\sin S`; three chords give six sines at multiples
of `π/n`; independence of the sines forces pairwise cancellation; incidences are excluded; the right angles that remain are the altitudes of a triangle or a mirror
pair, and a fourth chord dies on `ρ^3 = 1` (§2).

**Division of labour.** The ultrametric cannot count: (U1)–(U3) hold for *every* pair of chords and put no bound on a pencil. The archimedean metric cannot
localise: the six-sine argument does not know where `P` is. Together: `[P]` the non-symmetric triple points sit exactly on the shell `v(P) = 0` (orthocentres are `≡ 1`),
and off the shell every triple point contains a diameter (`[T]` U4; a corollary of Theorem O — no purely ultrametric proof of it is known to me). This is the
shape the general proof should have: **valuations say where a certificate can live (K1/TD), sizes at infinity say how many can live there, and the split prime
prices the exceptions (K2).**

## 3³¹⁄₃₂. Each dimension folds the one below and opens a new circle on its horizon `[P]` / `[D]`

A `t`-set on the circle is its locator `L_T = Σ(−1)^je_jX^{t−j}`. Because every root has `\bar x = 1/x`, the coefficients satisfy the **mirror law `e_{t−j} = e_t\,\bar e_j`**: the list `(e_1, …, e_t)` is folded in
half about its middle, and the only free top coefficient is **`e_t = ∏x`, a point of a new circle** — the *horizon* of dimension `t`. So `\mathrm{Sym}^t(S^1)` fibres over the horizon circle `e_t`
with fibre the folded (palindromic, after the twist by `\sqrt{e_t}`) coefficients — a disc bundle, twisted for even `t` (Morton 1967, quoted from memory). `t = 1`: the circle. `t = 2`: `(σ, c)` with
`σ = c\barσ` — the chords form a **Möbius band**; its core circle `D = π/2` is the pencil of diameters (the singularity), its boundary `D = 0` is the circle itself (tangents, `x = x'`),
its base is the circle of directions `c` (the horizon), and the identification `(S, D) ∼ (S+π, π−D)` of §1 is the twist. `t = 3`: `e_1 = P` is the orthocentre, `e_2 = e_3\bar e_1`, and the horizon `e_3` is what the
altitude involution `x ↦ −e_3/x^2` is made of. Going up one dimension is `L ↦ (X − y)L`: `e_j ↦ e_j − y\,e_{j−1}`, new horizon `−y\,e_t`, every mirror pair `j ↔ t−j` re-paired as `j ↔ t+1−j` — the contraction `φ_y` of §5
read backwards. `[D]` For a monomial line the gap sits in `E_T` itself, so the mirror law sends a window `[j_0, j_0+a)` to `[t−j_0−a+1, t−j_0]`: *one mirror pairs the window* (handoff §1) is the fold of
dimension `t`, and the certificate is a ratio across the fold, measured against the horizon `e_t`.

## 4. What this gives the chain, and what it does not

1. **Item 1 of the handoff is done for every `m`**: a family of piercing sets that differ from one another by one chord, all of whose triples
   are dependent, has at most three members unless its chords are diameters or parallels. FRAME "(BITS × WINDOW) where it can be
   proved today", case (iii), is now `[P]` for all `m` rather than `[T]` for `n ≤ 64`.
2. **The method is the reusable part.** *Write the dependency in the `(S, D)` chart, go from products to sums, and read each cancelling pair
   as an incidence (N) or a half-turn (Π).* Incidences are excluded by far-ness (they are exactly the "close sets" of the separation
   lemma); what survives is a system of **monomial** equations `∏x^{±1} = −1` — a torsion coset — and the size of a family on it is decided
   by whether the coset's equations admit a one-parameter solution. For petals of size `r` the dependency `Σc_kL_{R_k} = 0` expands into
   `O(4^r)` sines, so the case analysis is finite for each `r`; the conjecture `[C]` is that the only cosets with unbounded families are
   again `x' = −x`-type (period `μ_M`, `M > r`) and `x' = c/x`-type (mirror), every other matching being full at `O_r(1)` members as `ρ^3 = 1` was here.
3. **What it does not give.** Nothing here bounds the number of *configurations*; `Θ(n^3)` altitude triples exist. The prize needs the
   number of certificates on one line, i.e. how many such bounded pencils one 2-plane of `\mathrm{Gr}(2,N)` can meet at once, and that is still (I).

## 5. On the Sauer–Shelah induction (deletion and contraction) `[P]` for the identity, `[D]` for the reading

Sauer–Shelah splits a family at an element `x` into the sets without `x` and the sets with it. For piercing sets both halves are again
piercing problems, for *any* domain `D` (no cyclotomy): with `φ_x : 𝔽^N → 𝔽^{N−1}`, `(φ_xs)_i = s_{i+1} − x\,s_i` (kernel `𝔽ε_x`, `φ_xε_τ = (τ−x)ε'_τ`),

> `\mathrm{Cert}_a(ℓ; D, N) = \mathrm{Cert}_a(ℓ; D∖x, N) ⊔ \mathrm{Cert}_a(φ_xℓ; D∖x, N−1)` on pairs `(T, γ)`  — *deletion* (puncture) and *contraction* (divide the locator by `X − x`);

the rung `a` is the same on both sides, `ℓ ⊄ W_T` transfers, and iterating over a coset `A = xμ_M` gives `φ_A s = (s_{i+M} − x^Ms_i)_i`, which is Theorem 12 at `M = n/2`.
Inclusion–exclusion over `A` expresses the census through the contraction counts `C ↦ |\mathrm{Cert}(φ_Cℓ)|`, `C ⊂ A`. With `Φ(k,t)` the maximum over lines and
domains (`n = k + t + a`), `Φ(k,t) ≤ Φ(k−1,t) + Φ(k,t−1)`, with `Φ(0,t) ≤ n/a` and `Φ(k,t) ≤ t+1` for `2t ≤ a` (separation lemma): a Pascal triangle cut at `t = a/2`,
i.e. `Φ ≲ n\binom{n − 3a/2}{k}` — true for every line and every domain, and far from the budget.

`[D]` Why it stalls, and what would un-stall it. In Sauer–Shelah the second family loses one unit of VC dimension; here both halves keep the
same rung `a`, because by far-ness no two piercing sets differ in fewer than `a` points, so the "both" family of a *single* point is empty and
the split is a disjoint union with nothing saved. The saving appears only when the split is made on a **block**: if `A` (`|A| ≥ a−1`) is
either contained in or disjoint from every member, the family halves and `n` drops by `a − 1` — that is (BITS × WINDOW), and cubes of cosets
are its equality case. So the Sauer–Shelah form of the open problem is: *every large piercing family on a non-sparse line has a block* —
a set of `≥ a − 1` points on which the traces of the family take two values — and Theorem O is its first instance: among chords, the only
blocks are the antipodal pair and the mirror pair, and everything else is full at three.

## 6. Two places of one field: the circle and the tree `[P]` / `[T]` / `[X]`

The circle is the place at infinity of `ℚ(ζ_n)` and the tree is its place at `2`; the hidden symmetry `x ↦ x^g` of §3 is the Galois group, and the
product formula ties the two metrics together exactly. `1 − ζ^j` is a unit at every odd prime and `N(1 − ζ^j) = 2^{2^{v_2(j)}}`, so

> **`d_{\text{tree}}(x, y) = 2^{v_2(i−j)} = Σ_{g\ \text{odd}} \log_2|x^g − y^g|`** — the tree distance is the chord length, in bits, summed over the Galois orbit,

and `Ω(T) = Σ_g\log_2|V(T^g)|` is the log-norm of the Vandermonde (`[T]` `experiments/ns1006d_two_places.py`, every set tested). For a *difference of two vertices* the two
places are all there is: the state is pure, and the tree is the circle averaged over the symmetry that the circle cannot see. For a *symmetric
function* a third party enters:

> `Σ_g\log_2|e_j(T^g)| = v_π(e_j(T)) + Σ_{p\ \text{odd}} v_p(N e_j(T))\log_2p`  — **size on the circle = depth in the tree + accidents at the split primes.**

This is the campaign in one line: `(K1)`/(TD) bounds the first term, `(K2)` is the second, and the left side is what an observer at infinity
can measure. `[X]` The tempting shortcut "(TD) holds already at infinity", `Σ_jΣ_g\log_2|e_j(T^g)| ≤ Ω(T)`, is **false** — `5 664` of `6 544` pair-free sets in `ℤ/16`,
excess up to `41.9` bits; `1 472/1 500` sampled in `ℤ/32`, up to `253` bits — while (TD) itself has `0` violations on the same sets. The excess is exactly the
odd part of the norms: (TD) is a statement about how the archimedean mass *splits* between the prime `2` and the odd primes, not about its size.

## 6½. A prime smaller than infinity: rigidity carried, accidents as aliases `[P]` / `[T]` / `[D]`

Over `𝔽_p`, `p ≡ 1 (n)`, a chord is the line `σ = w + w'c` in the plane `𝔽_p^2` (no conjugation: `w, w'` independent). `[T]` `experiments/ns1006h_finite_prime.py`: the largest pencil through a point
other than the centre, and the census of triple points.

| `n` | small `p` | large `p` |
|---|---|---|
| `16` | `7` chords at `p = 17`, `4` at `p = 97` | **exactly `3` chords and `544` triple points** at every prime tried, `337 ≤ p ≤ 10^6` |
| `32` | `9` at `p = 97`, `7` at `193` | all `1 339` split primes in `[3 000, 250 000)`: accidents at only **`44`** of them, in whole rotation orbits (`64`–`1 024` extra triples); a fourth chord once (`p = 32 257`); the last at `p = 156 353`; at the remaining `1 295` primes, and at `p ≈ 10^6`, exactly `3` and `6 720` |

`[P]` An accident is a nonzero `α = Σ_{k ≤ 12}±ζ^{a_k}` with `𝔭 \mid α`, hence `p ≤ |N(α)| ≤ ‖a‖_2^{\,n/2}` (AM–GM over the embeddings, Parseval): **no accident at all for `p > 12^{n/2}`**, and none from twelve distinct terms for
`p > 12^{n/4}` (`20 736` at `n = 16`). `[T]` They are far rarer than the random guess `\binom{\#\text{chords}}3/p` (which predicts `≥ 80` accidental triples at every `p < 250 000`): the twelve-term sums are small at
infinity, so their norms have few split prime factors.

`[D]` **Waves.** Over `\barℚ` a sum of `2^m`-th-root waves vanishes only by pairwise antiphase (N / Π). Over `𝔽_p` each wave is a position on the large circle `ℤ/p`, and an accident is an **alias**: the integer lifts
sum to a nonzero multiple of `p` (or to zero without pairing) — a short vector of the ideal lattice `𝔭 ⊂ ℤ[ζ]`, which is `(K2)`. The Nyquist condition is `|N(α)| < p`. A split prime has trivial
decomposition group, so reduction adds **no new symmetry, only aliases**; at a non-split prime Frobenius `x ↦ x^p` is one of the hidden twists `x ↦ x^g` made visible; at `2` all vertices collapse
and the centre of gravity of `t` points is `t \bmod 2`. The threshold picture of the prize is the same balance at scale: structured certificates (period, mirror, shell) are the same at every
large `p`; the aliases are the Elias term `\binom nt/p^{a−1}` of (B⁺), and `δ^*` is where the archimedean mass of `a` window conditions first pays `\log p` each.

## 6¾. Parity, and the dictionary of `e`, log, sqrt, determinants, integrals, volumes `[P]` / `[T]` / `[D]`

**Parity `[P]`.** With `a_j = e_j/\sqrt{e_t}` the mirror law is `a_{t−j} = \bar a_j`; for even `t` the middle coefficient `a_{t/2}` is real (the *diagonal*; `2\cos D` for chords). Once around the horizon circle `\sqrt{e_t} ↦ −\sqrt{e_t}`, so
`a ↦ −a` on a fibre of real dimension `t−1`: orientation-reversing iff `t` is even — the twist of §3³¹⁄₃₂. At the prime `2`: `e_j(T) ≡ \binom tj \pmod{1−ζ}`, so `e_1` (centre of gravity) is a unit iff `t` is odd; going up a dimension,
`e_j ↦ e_j − y\,e_{j−1}`, is Pascal's rule mod `2`: the unit pattern across dimensions is the Sierpiński triangle, symmetric under `j ↔ t−j`; row `2^k` is `1,0,…,0,1` (where the cosets `X^t − c` live), row `2^k−1` is all units. **A gap window
must fit inside a run of even `\binom tj`** (a unit is not zero) — presumably the "first digit" of the total-depth note.

**Dictionary `[D]`.** *`e`:* `x = e^{iθ}` turns addition of angles into multiplication; the horizon `e_t = e^{iΣθ}`. The `2`-adic logarithm kills roots of unity, so the tree is read by valuations, not logs. *log:* `\log_2|x−y|` is the chord in
bits; the product formula sums logs over places to zero. *sqrt:* the inverse fold — the half-angle `ξ`, the twist `\sqrt{e_t}`, the uniformiser `(1−ζ_{2n})^2 ∼ 1−ζ_n`, the Vandermonde as `\sqrt{\mathrm{disc}}`. *Integrals:* `\frac1nΣ_{x∈μ_n}x^k = [n\mid k]`; a syndrome is a
moment of the measure `Σc_τδ_τ`, piercing is a `t`-atom quadrature agreeing with the line on a window (Prony / Gauss–Szegő; unique decoding = uniqueness of Gauss quadrature); `∫\log|L_T| = 0` (Jensen), so the information is at the finite places.

**Volumes `[P]`, `[T]` brute force at `n = 16`.** `V(T) = ∏_{a<b}(x_a−x_b)` is one determinant read at two places: size `|V|` at infinity, depth `Ω(T) = \log_2N(V(T))` at `2`. Hadamard, `|V(T^g)| ≤ t^{t/2}`, summed over the twists:

> **`Ω(T) ≤ \tfrac n4\,t\log_2t`, with equality iff every twist is a Hadamard matrix, i.e. iff `T` is a coset of `μ_t`** — the period is the unique maximiser of volume at every place at once.
> (`n = 16`: max `Ω = 8, 16, 32, 40, 96` at `t = 2, 3, 4, 5, 8` against `8, 19.0, 32, 46.4, 96`; equality exactly at the cosets.)

> **Conservation: `Σ_{x∈T,\,y∉T}2^{v_2(x−y)} + 2Ω(T) = t\,m\,n/2`** (from `∏_{y≠x}(x−y) = n\,x^{n−1}`; checked on three sets) — a set deep inside is shallow towards its complement.

Other volumes: the concurrency determinant (`≤ 12` terms: small norm, few aliases, §6½); the Hurwitz determinant `∏(x_a+x_b)` (the Vandermonde of `T` against `−T`); `p^{a−1}` at the split prime (the Elias term); covolume `p` of the ideal lattice.
`[C]` (TD) read this way is a **stability** statement for the Hadamard extremum: large `Σ_jv(e_j(T))` should force `T` close to a coset.

## 6⅞. The stability attempt on (TD): what it gave `[T]` / `[X]` / `[D]`

All pair-free `T ∋ 0` in `ℤ/32`, `t = 3…6` (`122 000` sets; ring arithmetic `experiments/ns1006i_td_lib.py`, scratch drivers). `0` violations of (TD).
- `[T]` **Equality `D = Ω` occurs only at `t = 4`** (`1 112` of `3 640`; and always at `t = 2`): min slack `Ω` at `t = 3` (all records units), `12` at `t = 5`, `8` at `t = 6`. Equality lives on the rows `1,0,…,0,1` of the Sierpiński
  triangle, where every interior record is a non-unit — the pair-free relatives of the Hadamard extremum (e.g. the progression `\{0,4,8,12\}`: `D = Ω = 32`, records `12, 8, 12`).
- `[D]` Since `∏(x_a+x_b) = \det H` (Hurwitz) with diagonal `e_1…e_{t−1}`, **(TD) is the Hadamard–Fischer inequality `|\det H|_2 ≤ ∏|H_{jj}|_2` at the place `2`**; by the product formula it is equivalent to
  "the odd norm mass of `∏e_j` is at least the archimedean excess `Σ_g\log_2(∏|H^g_{jj}|/|\det H^g|)`" — the inequality that holds for positive-definite matrices holds here at the prime `2`, and mostly (not always, §6) at infinity.
- `[X]` **Ultrametric Hadamard on the Gram matrix fails.** `|V|^2 = \det(p_{k−i})` (Toeplitz in the power sums; `p_k = 0` for a coset — Hadamard's equality case), so `2Ω ≥ \mathrm{tropdet}(v(p_{k−i}))`; but `\mathrm{tropdet} < 2D` for **every** set
  with `t ≥ 4` (e.g. `\{0,1,2,3\}`: `12 < 16`). Power sums lose the depth through Newton's denominators; this joins the refuted "tropical dominance of the Hurwitz diagonal".
No proof of (TD) came out of this; the usable outputs are the equality pattern and the Hadamard–Fischer reading.

## 6¹⁵⁄₁₆. The fold on the primes above `p`: accidents are never fibre-symmetric `[P]` / `[T]`

`𝔭_g` and `𝔭_{g+n/2}` (`ω` and `−ω`) are the two sheets over one prime `𝔓` of `ℚ(ζ_{n/2})`; they are the farthest pair on the circle, the nearest in the tree, and the first to collide under the fold. Split `α = A(y) + xB(y)`, `y = x^2`.

> **Lemma F.** (i) `α` vanishes at both antipodal primes iff `𝔓 \mid A` and `𝔓 \mid B` — two accidents one level down, with the terms of `α` shared between them. (ii) `α` vanishes at `𝔭_g` alone iff `𝔓 \mid A^2 − yB^2` with `B ≢ 0`, and then
> `ω^g ≡ −A/B`: **the root is predicted from the level below** (the "dangerous point" of the total-depth note, now at the split prime). Iterating, vanishing on the whole fibre of `2^k` primes over a prime of `ℚ(ζ_{n/2^k})` splits `α` into `2^k`
> components that all vanish there; so for `p > K^{\,n/2^{k+1}}` (`K = ‖α‖_1`) **no accident is symmetric under the `k`-fold deck group**.

`[T]` `experiments/ns1006j_fold_accidents.py`, `n = 32`, `p = 3041, 17729, 30113, 32257, 156353`: all `2 240` accidental triples occur at **one** sheet, none at both; every one has both even and odd terms (`4`, `6` or `8` of `12`), i.e. is of type (ii).

`[D]` What this is and is not. It is the norm taken one fold at a time, and it turns "accident" into "a point predicted by the level below lands on the grid" at every level. At the prize (`p ≈ 2^{256}`) the bound bites only below conductor
`≈ 512/\log_2K`, which is why `(K2)` is a lattice computation *at the folded conductor* (handoff §1½). It does not bound the number of type-(ii) accidents: each is a single congruence `A^2 ≡ yB^2`, as cheap as before. So the fold gives
the **shape** of accidents at split primes (single-sheet, predicted, never fibre-symmetric) — not yet their count.

## 6³¹⁄₃₂. One integer at the bottom of the tower: depth and accidents share a budget `[P]` / `[T]`

The tree on `μ_n` is the order filtration of the group — `d_{\text{tree}}(x,y) = n/\mathrm{ord}(x/y)` — so every embedding `μ_n ⊂ 𝔽_p^× ⊂ ℤ_p^×` carries it intact (the tiling of `𝔽_p^×` by cosets of `μ_{2^k}`); what `p` does not see is the depth of *sums*.
Fold `α ↦ A^2 − yB^2` all the way down to `ℤ`: the accident at `𝔭` descends to `𝔓`, …, to `p \mid N(α)`, the depth descends to `v_2(N(α))`, and one integer holds both:

> **`|N(e_j(T))| = 2^{\,v(e_j(T))}·∏_{p}p^{\,\#\{\text{sheets of } p \text{ at which } e_j(T) \text{ vanishes}\}} ≤ ‖e_j(T)‖_2^{\,n/2}`**, i.e. `v(e_j) + Σ_p a_p\log_2p ≤ \tfrac n4\log_2‖e_j(T)‖_2^2`.

`[T]` `experiments/ns1006k_budget.py` (`n = 32`, `7 600` records of pair-free sets, exact norms by folding): depth `=` the `2`-part of the norm in every case; mean split (bits to `2` / to odd primes / budget): `2.2 / 7.3 / 17.5` at `t = 4`,
`1.8 / 14.6 / 27.5` at `t = 6`, `2.0 / 20.5 / 37.4` at `t = 8`. **The two compete**: mean odd mass falls with depth (`t = 6`: `18.6` bits at depth `0`, `8.5` at `6`, `2.1` at `12`, `0` at `14`), and the deepest records at `t = 4` (depth `≥ 8`) have
norm **exactly** `2^{d}` — a unit times a power of `1−ζ` — so they vanish at **no** split prime whatever. `[D]` A record deep at `2` is rigid at every `p`; a record that aliases at `p` is shallow at `2`. (K1)/(TD) and `(K2)` are the two halves of one
budget inequality, and the archimedean side fixes the total.

## 6⁶³⁄₆₄. The joint budget test: accidental windows are **not** suppressed `[T]` / `[X]`

Question: do consecutive records `e_j(T), e_{j+1}(T)` of one set vanish at a common sheet less often than independent records would (a "joint observer budget")? `experiments/ns1006m_window_census.py`, exhaustive, one sheet (the others are twists).

| `n = 32` | pair-free sets | accidental windows | independent guess | sets with pairs: windows |
|---|---|---|---|---|
| `p = 97`, `t = 5 / 6` | `139 776 / 512 512` | `32 / 320` | `41.6 / 213.4` | `224 / 128` |
| `p = 193` | | `0 / 64` | `7.5 / 53.7` | `224 / 64` |
| `p = 257` | | `0 / 128` | `7.1 / 24.7` | `288 / 0` |
| `p = 353` | | `0 / 64` | `2.9 / 13.6` | `224 / 0` |
| `p = 449` | | `0 / 64` | `1.6 / 8.8` | `224 / 0` |

Single records vanish at rate `0.8–1.06/p`. Windows come in whole orbits (multiples of `32`), and their number is what a Poisson count of orbits at the independent rate gives (`t = 6`: `5, 1, 2, 1, 1` orbits of `64` against `3.3, 0.8, 0.4, 0.2, 0.14` expected —
if anything an excess; `t = 5`: a mild deficit). At `n = 16` (`p = 97…401`, `t = 5…8`) there are `0` accidental windows against `≈ 6` expected — too few to decide. Windows of sets containing antipodal pairs are **independent of `p`** (`224`, `44`, `48` …): those are
the exact, structural ones. An earlier sampled version (`ns1006l_joint_budget.py`) agrees once the mirror window `(j, t−j)` — equal norms, conjugate sheets — and the degenerate prime `p = n+1` are set aside.

`[X]` **There is no joint budget at the level of consecutive records of one set**: accidents in a window are as frequent as independence predicts. This supports the additive form (B⁺) of the frame note — *census (exact, `p`-independent) + Elias term (random rate)* —
and says that the safety half cannot come from a suppression of aliases; it has to come from the Elias term being `< 1` at `a^*` together with the exact census. `[D]` *Landauer reading:* each fold `α ↦ A^2 − yB^2` erases one bit — which of the two antipodal
sheets carried the zero — so an accident's address is `m − 1` bits, erased one per fold, and what survives at the bottom is the integer `N(α)`; at the prime `2` there is one sheet and nothing to erase, and the fold doubles the depth instead.

## 6¹²⁷⁄₁₂₈. Hilbert or Sierpiński: the window map fills the plane `[T]` / `[D]`

Two tilings are present. **Sierpiński** is the exact side: units of the records follow Lucas (`\binom tj` odd), exact windows live on carry-free structures (unions of cosets, cubes — where `2^{\hat n}` sets have rank only `a\hat n`), a set of dimension `< 2`. **Hilbert** is what
the prize needs of everything else: the window map `T ↦ (e_j(T), …, e_{j+a−1}(T)) ∈ 𝔽_p^a` should be measure-preserving — every condition costs a full `\log p`. `[T]` `experiments/ns1006n_hilbert_or_sierpinski.py`, `n = 32`, exhaustive, `a = 2`:

| `p, t`, window | pair-free sets | `χ^2/\text{dof}` vs uniform on `𝔽_p^2` | cell `(0,0)` / mean cell |
|---|---|---|---|
| `97, 6, (1,2)` | `512 512` | `1.48` | `128 / 54.5` |
| `97, 6, (2,3)` | | `0.93` | `32 / 54.5` |
| `97, 7, (3,4)` | `1 464 320` | `1.04` | `288 / 155.6` |
| `193, 7, (2,3)` | | `0.98` | `96 / 39.3` |

The bulk is uniform (`χ^2/\text{dof} ≈ 1`; sets with pairs `0.6–3.2`): **Hilbert**. The one cell that matters, the origin, is the *fullest* cell in three of four cases, by a factor `≈ 2` (`4, 9, 3` rotation orbits against `1.7, 4.9, 1.2` expected) — individually weak
(`P ≈ 0.1` each), jointly suggestive: if there is a deviation from uniformity it is an **excess** at zero, not a deficit. `[C]` The statement to prove is therefore not "aliases are suppressed" (§6⁶³⁄₆₄: they are not) but **"off the explicit Sierpiński set the window map
is equidistributed, with an origin excess bounded by a constant factor"**; a constant factor costs `O(1)` bits against a margin of `2`–`4`, so the constant matters and should be measured at larger `p` and `a = 3`.

## 6²⁵⁵⁄₂₅₆. Who sits in the origin cell: the mirror pays half, exactly as predicted `[P]` / `[T]`

`[P]` For a **mirror window** `(j, t−j)` the two records are reflections, `e_{t−j} = e_t\bar e_j`: equal norms, conjugate sheets. For a **mirror-symmetric set** (`T = c − T`) each record is real up to a root of unity, so vanishing at the sheet `g` forces vanishing at `−g`.
Hence on a mirror window a mirror-symmetric set pays **one** condition, not two: rate `1/p`, not `1/p^2` — "a reflection halves the conditions" (handoff §1), now as a count. `[T]` `n = 32`, exhaustive (`experiments/ns1006o_origin_sets.py` and a scratch census):

| `p, t`, window | mirror-symmetric sets: in origin / `1/p` guess / `1/p^2` guess | other sets: in origin / `1/p^2` guess |
|---|---|---|
| `97, 7, (3,4)` mirror window | `96 / 92.4 / 0.95` | `192 / 154.7` |
| `193, 7, (3,4)` | `32 / 46.4 / 0.24` | `64 / 39.1` |
| `257, 7, (3,4)` | `64 / 34.9 / 0.14` | `0 / 22.0` |
| `97, 5, (2,3)` mirror window | `32 / 27.7 / 0.29` | `0 / 14.6` |
| `97, 6, (1,2)` **not** a mirror window | `0 / 120.1 / 1.24` | `128 / 53.2` |

On mirror windows the mirror-symmetric sets arrive at rate `1/p` (a hundredfold their `1/p^2` share) and account for the origin excess; on a non-mirror window they get no discount (`0` of `11 648`). The unsymmetric sets follow `1/p^2` up to orbit-count fluctuation
(`6, 2, 0, 0, 4` orbits of `32` against `4.8, 1.2, 0.7, 0.5, 1.7`). No `7`-set or `6`-set has an exact window over `\barℚ` at these positions, so "distance to an exact window" is empty here; two of the four `t = 6` origin orbits are minimal aliases
(`N(e_1) = 2^8·97`, `N(e_2) = 2^{14}·97^2`), nearly balanced sets, deep at `2`. **Reading:** the deviation of the window map from uniformity found in §6¹²⁷⁄₁₂₈ is the reflection discount — an exact, countable, Sierpiński-side term (it halves, and no
more) — and the remainder is Hilbert.

**Later (non-mirror windows against the prime) `[T]`.** `experiments/ns1006p_origin_vs_prime.py`: `n = 32`, `t = 6`, all `512 512` pair-free sets, all `17` split primes `97 ≤ p < 2000`, windows `(1,2)` and `(2,3)`. Origin sets occur only at `p ≤ 449`
(`128+32, 32, 64, 32, 32` at `p = 97, 193, 257, 353, 449`) and at none of the `12` primes `577 ≤ p ≤ 1889`. In rotation orbits: `10` observed against `5.6` expected over all primes (`P ≈ 0.06`) — **not a significant excess**; and because origin sets come in orbits of `32`,
the expected number of orbits beyond `p ≈ 500` is `< 0.3`, so this size cannot test large primes at all. Verdict: the non-mirror "excess" of §6¹²⁷⁄₁₂₈ is not established; it is compatible with a small-prime fluctuation. What *is* established is the mirror discount above.

## 6⁵¹¹⁄₅₁₂. The octaves of the accidents `[T]` / `[D]`

`experiments/ns1006q_accident_octaves.py`: `n = 32`, `t = 6`, all `512 512` pair-free sets, the ten split primes `p < 1000`, one sheet; `76 000` accidental records.
- **Index octave: flat.** Accident rate `0.95, 0.96, 0.83, 0.96, 0.95` (in units of `1/p`) at `j = 1…5`; the unit positions `j = 2, 4` (`\binom 6j` odd) alias exactly like the others. No dependence on `v_2(j)`.
- **Prime octave: flat.** No trend in `s = v_2(p−1)` (`5…8`): ratios `0.74–1.06`.
- **Depth octave: one bit per unit of depth, and one visible trade-off.** Over `\barℚ` the depth of `e_1` is geometric — `P(v = d) ≈ 2^{−d}` (`0.51, 0.25, 0.125, 0.06, …`): a unit of depth at `2` costs one bit, as a sheet at `p` costs `\log_2p` bits — each place is
  priced by its norm. For `j = 1, 5` accidental records have the **same** depth law as all records (mean `1.99` vs `1.95`): no correlation. For the middle, deepest record `j = 3` they are **shallower** (mean `4.18` vs `4.88`; depth `≥ 10`: `1.9\%` of accidents vs `7.1\%` of
  records) and rarer (`0.83/p`): the budget of §6³¹⁄₃₂ is visible only where the depth is a sizeable fraction of it.
`[D]` So accidents have no octave structure of their own: they are flat in `j`, flat in `v_2(p−1)`, and independent of depth until the depth starts to exhaust the norm. All octave structure is on the exact side.

## 7. The ladder list ↔ mca, followed in both directions `[P]` / `[T]`

**Rungs.** List decoding: a point `s ∈ W_T` (codimension `a`). pg: the same along a line. ca: `ℓ ⊂ W_T` (codimension `2a` in `\mathrm{Gr}(2,N)`). mca: `ℓ` meets `W_T` in one point (Schubert, codimension `a−1`), a fibration over `γ ∈ ℙ^1` whose point `γ = ∞` is the word `w` — an object of the rung below.

**Up — add a point `[P]`.** For a *spike line* `w = ε_{x_0}`: `u + γε_{x_0} ∈ W_T`, `x_0 ∉ T`, iff `φ_{x_0}u ∈ W'_T` on `D∖x_0` with `N−1` checks, and `γ` is determined by `T`; `x_0 ∈ T` would give `ℓ ⊂ W_T`. So **`\mathrm{Cert}_a(ℓ_{u,ε_{x_0}}; D, N) ≅ \mathrm{List}_{a−1}(φ_{x_0}u; D∖x_0, N−1)`**, the certificate
being the list element's value at the new point (this is `Proxigap/ListToMCA.lean`, `gyxk_*`; it is the contraction of §5 read upwards).

**Down — the certificate is a phantom point `[P]`.** On the adjacent-monomial line, `(T, γ)` pierces at rung `a` iff `L_T(X)(X − x)` has a window of `a` zero coefficients with `x = −e_k/e_{k−1}`: **the `a` dangerous points `x^*_k(T)` coincide, and the certificate is that common phantom point.**
When the phantom lands on `μ_n∖T`, `T ∪ \{x\}` is a `(t+1)`-set with a window of `a` vanishing records — a list-level event one dimension up; conversely each such `(t+1)`-set gives a certificate for every deleted point.

`[T]` `experiments/ns1006r_ladder.py` (`n = 32`, `p = 97, 193`, exhaustive): **UP `=` DOWN as sets of pairs** in every case (`256` and `2 272` pairs). Certificates at `a = 2`: `1 120` and `5 408` against `N/p = 1 441` and `5 284`. **The reflection discount travels along the ladder:** at `t = 6`, centred
window, phantoms land on the polygon `2 272` times against `1 450` for a uniform phantom — and the excess is the mirror discount of §6²⁵⁵⁄₂₅₆ one dimension up (the `96` mirror-symmetric `7`-sets on their mirror window, `7` deletions each `= 672`); at `t = 5`, window `2..3`, whose lift is not a mirror window,
there is no excess (`256` vs `312`). At `a = 3`, `t = 5` no certificate exists at `p = 97, 193` (guess `14.9`, `3.8` sets, i.e. `< 1` orbit): too small to test the discount at the mca rung itself.

`[D]` So the three statements of this note sit on one ladder: what is exact (period, mirror, right angle) is exact at every rung and moves by adding or deleting a point with the rung `a` shifting by one; what is random is random at every rung; and the open statement (I) has the same form at each rung — it cannot
be escaped by changing rung, only by proving it at one.

## 8. The case `(t, a) = (3, 2)` set up: Plücker coordinates are Schur polynomials `[P]` / `[T]` / `[C]`

**The equation `[P]`.** `W_T^⊥ = L_T·𝔽[X]_{<a}` has the rows `r_k = X^kL_T`, so its Plücker coordinates are the `a×a` minors of the shifted locator coefficients — by the dual Jacobi–Trudi formula, **the Schur polynomials `s_λ(T)`, `λ` in the `a × t` box** (up to sign). For `a = 2`,
`N = t+2`: a line `ℓ` meets `W_T` iff **`Σ_{i<j}P_{ij}(ℓ)\,m_{ij}(T) = 0`**, `m = r_0∧r_1`: one *linear* equation in the Plücker coordinates of `ℓ`, whose coefficients are Schur polynomials in the points. A monomial-pair line `(δ_i, δ_j)` is pierced by `T` iff the single coordinate
`m_{ij}(T)` vanishes. For `t = 3`: `m = (1,\ e_1,\ e_2,\ e_3,\ h_2,\ s_{21},\ e_1e_3,\ s_{22},\ e_2e_3,\ e_3^2)` with `h_2 = e_1^2 − e_2`, `s_{21} = e_1e_2 − e_3 = (x+y)(y+z)(z+x)`, `s_{22} = e_2^2 − e_1e_3 = e_3^2\,\bar h_2`. `(K1)` is the case `λ =` one column.

**Two tools `[P]`.** A Schur polynomial has non-negative coefficients (one monomial per semistandard tableau), so at `2`-power roots of unity (i) `s_λ(T) ≡ \#\mathrm{SSYT}(λ, t) \pmod{1−ζ}`: **it can vanish only if the number of tableaux is even** (the general form of "`\binom tj` even"); and
(ii) it vanishes iff **its tableaux cancel in antipodal pairs** — a perfect matching on tableaux, each matched pair being a half-turn.

**The monomial lines at `(3,2)`, solved `[P]`, `[T]` `experiments/ns1006s_schur_32.py` (`n = 16, 32, 64`, exact).** `h_2 = x^2+y^2+z^2+xy+yz+zx`: of the `15` matchings of its six tableaux only `x^2 = −y^2,\ z = −y` (and its images) is consistent: **`T = \{x, −x, ±ix\}`, a coset of `μ_4` minus a point**
(`n` sets), and the certificate — the phantom `−e_1` — *is the missing point*: the exact certificates at `t = 3` are the deletions of the period at `t+1 = 4` (the ladder of §7). `s_{21} = 0` iff `T` contains an antipodal pair (`\tfrac n2(n−2)` sets, but only `n/2` certificates `γ = −x^2`: the third
point is free). `s_{22}` is the mirror of `h_2`. The other seven coordinates never vanish (three tableaux, or a product of such). **No coordinate vanishes on a pair-free set.**

**Schur-(K1) `[C]`, `[T]` `experiments/ns1006t_schur_k1.py`.** *For pair-free `T`, no Schur polynomial `s_λ(T)`, `λ` in the `a × t` box, vanishes* — i.e. no monomial-pair line is pierced exactly by a pair-free set. `0` exceptions for `a = 2`: `t = 4, 5, 6` at `n = 16` and `t = 4` at `n = 32`
(every vanishing coordinate, `11`–`12` of them per `t`, lives on sets with antipodal pairs). It contains `(K1)` and has the same shape: an all-positive sum of roots of unity over tableaux, to be shown unmatched when `T` has no antipodal pair.

**The general line — what remains to set up.** `\mathrm{Gr}(2,5)` has dimension `6` and each piercing costs one linear condition, so six sets are free and **ten sets pierce a common line only if `\det\big(m_{ij}(T_r)\big)_{10×10} = 0`** (nine, using the Plücker quadrics): an integer polynomial in
thirty roots of unity whose monomials are products of tableaux — the "line eliminated" form of the handoff, now with explicit entries. The analogue of Theorem O is the classification of its antipodal matchings; by §2's dictionary each matched pair is an incidence between
two of the sets or a half-turn, and the expected outcome `[C]` is: period (`s_{21}`-type), `μ_4`-deletion (`h_2`-type), mirror, norm (`e_3 = ω`), and finitely many rigid configurations full at a bounded size.

## 9. `h_2` on pair-free sets, symbolically `[P]` / `[T]` / `[C]`

**Geometric criterion `[P]`.** `h_2(T) = Σ_{i≤j}x_ix_j` is the sum of the **directions** of the `t(t+1)/2` chords *and tangents* of `T` (`x_ix_j` is the direction of the chord `ij`, `x_i^2` of the tangent at `x_i`; §3½). All coefficients are `+1`, so at `2`-power roots of unity
> **`h_2(T) = 0` iff the chords and tangents of `T` can be matched in perpendicular pairs**, i.e. iff the representation function of `A + A` (unordered, with repetition; `x = ζ^a`) is `n/2`-periodic.
(Likewise `e_2(T) = 0` iff the chords alone pair perpendicularly.) For `t = 3` this gave `\{x, −x, ±ix\}` (§8): the tangent at `x` against the diameter, twice, and the two remaining chords against each other.

**Characteristic-2 shadow `[P]`.** If `T` is pair-free, `A ↦ \bar A ⊂ ℤ/h` (`h = n/2`) is injective, and `h_2(T) = 0` forces every residue of `ℤ/h` to have an **even** number of representations `\bar a_i + \bar a_j` (`i ≤ j`): `G_{\bar A} := Σ_{i≤j}q^{\bar a_i+\bar a_j} = 0` in `𝔽_2[q]/(q^h−1)`.
With `F_B = Σq^b` one has `G_B = F_B^2 + e_2(q^B) = F_B^2 + δ(F_B)` (the `δ`-structure of the Frobenius lift `q ↦ q^2`), and for `B = 2B_0 ∪ (2B_1+1)`:

> **`G_B = (G_{B_0} + q\,G_{B_1})^2 + q\,(F_{B_0}F_{B_1})^2`**, and since every element is uniquely `U^2 + qV^2`: **`G_B = 0 ⟺ G_{B_0} = q\,G_{B_1}` and `F_{B_0}F_{B_1} = 0`** in `𝔽_2[q]/(q^{h/2}−1)`.

(The first is `h_2(X ⊔ X') = h_2(X) + h_2(X') + h_1(X)h_1(X')` and Frobenius.) So vanishing at level `h` is a pair of conditions one level down: the two parity classes have *equal `G` up to one rotation* and *annihilating `F`* (`\mathrm{ord}_wF_{B_0} + \mathrm{ord}_wF_{B_1} ≥ h/2`, `w = q−1`).

**`[T]` `experiments/ns1006u_h2_char2.py`, `ns1006v_h2_recursion.py`.** The identity on all subsets of `ℤ/8`, `ℤ/16`. For `h = 4, 8, 16`: **no** nonempty `B ⊂ ℤ/h` has `G_B = 0` — so for `n ≤ 32` and every pair-free `T` of any size, `h_2(T) ≢ 0 \pmod 2`, i.e. `v(h_2(T)) < v(2)`: a (K1)-type
depth bound, not only non-vanishing. For `h = 32`, through the recursion (all `2^{32}` subsets as pairs of subsets of `ℤ/16`): exactly `128` sets have `G_B = 0`, all of size `12`, four translation classes (e.g. `\{0,1,2,4,6,8,9,10,17,20,22,25\}`); **none of their `2^{11}` lifts to `ℤ/64`
has `h_2 = 0`** (smallest `‖h_2‖_1 = 22`). Hence **`h_2(T) ≠ 0` for every pair-free `T ⊂ μ_{64}`, all sizes** — Schur-(K1) for `λ = (2)` through `n = 64`, exhaustively.

**What is and is not proved.** The first digit alone does not suffice from `n = 64` on (the shadow can vanish); the second digit (the signs `σ_{ij} = (−1)^{\text{carry}+ε_i+ε_j}`, which must balance on every residue) is needed, exactly as for (TD) ("carries ≤ pairs"). `[C]` *For every `m` and every pair-free `T ⊂ μ_{2^m}`,
the chords and tangents of `T` cannot be matched in perpendicular pairs.* The recursion gives the induction its shape: a counterexample at level `h` is a pair `(B_0, B_1)` at level `h/2` with `G_{B_0} = qG_{B_1}`, `F_{B_0}F_{B_1} = 0` **and** balanced signs; the four shadow classes at `h = 32` are the first
objects on which the sign condition has to do the work, and are the place to look for the mechanism.

## 10. Two countings: the geometric series of the accidents, and the figurate numbers of the tableaux `[P]` / `[T]`

**The geometric series, from the horizon `[P]`.** At rung `a` a set `T` pierces `ℓ` iff the two vectors `(r_k·u)_{k<a}` and `(r_k·w)_{k<a}` of `𝔽_p^a` are proportional, i.e. iff two points of `ℙ^{a−1}(𝔽_p)` coincide. Projective space is an affine space plus its horizon, and the horizon is the projective
space one dimension down: `|ℙ^{a−1}| = p^{a−1} + |ℙ^{a−2}| = 1 + p + ⋯ + p^{a−1} = (p^a−1)/(p−1)`. So the exact random rate of a certificate is
> `[X]` *(corrected in §62: this omits the case `L_Tu = 0`, `γ = 0`; the exact probability is `(p^a−1)/p^{2a−1}`, larger by the factor `≈ 1+1/p` — immaterial at the prize, visible at `p = 97`.)*
> **`1/(1 + p + ⋯ + p^{a−1}) = (p−1)/(p^a−1)`**, and the alias term of (B⁺) is `\binom nt(p−1)/(p^a−1)`, i.e. `\binom nt/p^{a−1}` corrected by the factor `1 − 1/p + O(p^{−2})`: each rung's horizon contributes the next term of the series.
Summed over all rungs, `Σ_{a≥1}1/|ℙ^{a−1}| < p/(p−1)`. (For a *list* — a point of `𝔽_p^a` equal to zero — the rate is `p^{−a}` and the series over rungs is `1/(p−1)`.) Measured rates (§6⁶³⁄₆₄, §7) cannot distinguish `1/p` from `1/(p+1)` at these sizes.

**Figurate numbers `[P]`.** The number of monomials of a Schur coordinate is its value at `(1,…,1)`, and these are the classical sums:
| coordinate | tableaux | as a sum | even iff (necessary for vanishing, §8) |
|---|---|---|---|
| `h_2` — chords and tangents | `t(t+1)/2 = Σ_{k≤t}k` | triangular | `t ≡ 0, 3 \pmod 4` |
| `h_3` | `\binom{t+2}3`; `Σ_{k≤t}k^2 = h_3(1^t) + h_3(1^{t−1})` | tetrahedral / pyramidal | |
| `h_2^2` — pairs of chords-and-tangents | `(Σk)^2 = Σ_{k≤t}k^3` | Nicomachus | |
| `s_{21}` | `t(t^2−1)/3` | twice tetrahedral | always |
| `s_{22} = h_2^2 − h_1h_3` | `t^2(t^2−1)/12` | `Σk^3 − t\binom{t+2}3` | `t ≢ 2 \pmod 4` |
`[T]` These parities match the exact zero sets of §8: `h_2` vanishes somewhere for `t = 3, 4` and nowhere for `t = 5, 6`; `s_{22}` for `t = 3, 4, 5` and not `t = 6`; `s_{21}` for every `t` (an antipodal pair with the other points free). The identity `Σk^3 = (Σk)^2` is Jacobi–Trudi at `(1,…,1)`: the pairs of
chords-and-tangents split into the tableaux of `s_{22}` and of `h_1h_3`.

## 11. The thresholds in bits, and the geometric series as the language of the problem `[P]` / `[T]` / `[D]`

**The alias threshold `[T]`** (`n = 2^{20}`, rate `1/2`, `\log_2p = 256`, budget `2^{126.857}`; `lgamma`). The average number of certificates of a line is `\binom nt(p−1)/(p^a−1)` (§10), and the maximum is at least the average: `\log_2` of it is `+199.5` at `a = 4096` and `−56.5` at `a = 4097`, then `−256` per
rung, `≈ −1\,048\,771` at `a = 8193`. So **`ε_{mca} > ε^*` for `a ≤ 4096` with no structure** (`δ^* ≤ δ_{IT} = \tfrac12 − 4097/2^{20}`), and from `a = 4097` on aliases are irrelevant on average.

**Three phases `[D]`.** `a ≤ 4096`: aliases (gas). `4097 ≤ a ≤ 8192`: **a band one octave wide with no aliases and no dependence on `p`**, in which the structured census `2^{n/M}`, `M = 2^{13}` (`≈ 2^{126.9}`–`2^{128}`) alone exceeds the budget. `a ≥ 8193`: the period must double, census `2^{64}`, plus `≈ 19` bits
of free budget and sparse component: safe by `≈ 63` bits. **`[X]` (corrected in §25): the `2^{64}` is Theorem 9's bound for `M = 2^{14}`, which does not apply at `a = 8193` (it needs `a − f ≥ 2^{14}`); the census at `8193` is `≈ 2^{124.5}` and the margin is `≈ 2.3` bits, not `63`.** The band is one octave because `\log_2p ≈ 2 ×` the budget's bits (in general `\log_2(\log_2p/\text{budget})` octaves); `δ^*` is **quantised** at the step `a^* = 2^{13}+1` of the staircase `2^{n/M(a)}`. The average is controlled by the geometric series;
the *maximum* over lines is not (pairwise/three-wise independence of far conditions bounds the variance, but there are `p^{2N}` lines), and needs the rank statement (BITS × WINDOW). What must be bounded at `a^*` is exact structure — (R), (I) — and worst-line aliases (`(K2)`), not average accidents.

**The geometric series `[P]`.** (i) A point of the moment curve *is* a geometric series: `ε_τ ↔ 1/(1−τY)`; a syndrome is `Σc_τ/(1−τY)`, a rational function with a simple pole at each error position, and piercing at rung `a` is rational approximation of `u(Y)+γw(Y)` to order `N` with `t` poles on the polygon
(the key equation), `a = N − t` being the overdetermination. (ii) The syndrome vector is the **first `N` terms**, `(1−(τY)^N)/(1−τY)`; the tail is the same set of poles twisted by `τ^N`, which at `N = n/2` is the parity `±1` of the vertex — Theorem 12; `Σ_{i<n/2}τ^i = n/2,\ 0,\ 2/(1−τ)` for
`τ = 1`, even, odd: the half-sum detects parity and its size is the inverse uniformiser. (iii) **The fold factors the series by octaves**: `1/(1−x) = ∏_k(1+x^{2^k})`, `(1−x^n)/(1−x) = ∏_{k<m}Φ_{2^{k+1}}(x)`; likewise `|ℙ^{a−1}| = ∏(1+p^{2^k})` for `a = 2^j`. (iv) At the prime `2`, `1+2+4+⋯ = −1`:
the sum of all octaves is the half-turn. (v) **The period attack is a lacunary series**: for a coset, `1/L_T = 1/(1−cY^t) = Σc^kY^{tk}`, and a window of length `a < t` between two terms sees nothing — "the period must exceed the window"; the census counts superpositions of lacunary series.
Dictionary: ratio `τ` = error position = pole = (mod `p`) the sheet `𝔭_g`; term `τ^i` = character `i`; `1−τ` = the prime above `2` (tree distance); `L_T` = finite product, records `e_j`; `1/L_T = Σh_kY^k`; truncation at `N` = the window.

## 12. Lattice and curve at `(3, 2)`: the same line through `n = 16, 32, 64` `[T]` / `[D]`

`N = t + a = 5` does not depend on `n`, so one line can be followed up the tower. `experiments/ns1006w_integer_lines.py`: all `4 580` lines `\mathrm{span}(u,w)`, `u, w ∈ \{−1,0,1\}^5`; then `F_ℓ(T) = ΣP_{ij}m_{ij}(T) ∈ ℤ[ζ]` and vanishing is exact (no prime, no accident). Counted: piercing `3`-sets that are
**scalene and pair-free** (no antipodal pair, not isosceles), at `n = 16, 32, 64`. `4 142` lines have none. The other `438` fall into exactly three growth laws:

| scalene pair-free piercing sets at `n = 16, 32, 64` | law | lines | reading |
|---|---|---|---|
| `2,2,2` · `4,4,4` · `8,8,8` | **constant** | `120` · `6` · `14` | isolated torsion points of the surface `X_ℓ`: already complete at `n = 16` |
| `6,14,30` · `12,28,60` · `14,30,62` · `20,52,116` · `24,64,144` | **linear**: `\tfrac n2−2`, `n−4`, `n−2`, `2n−12`, `\tfrac52n−16` | `20` · `10` · `2` · `40` · `4` | one-dimensional torsion cosets on `X_ℓ` |
| `22,126,590` … `132,756,3540` | **quadratic** | `222` | a binomial factor: a fixed point (sparse line: `u` or `w` a moment vector `ε_{±1}`, all sets through that point) or the norm |

`[D]` This is Laurent's theorem seen in the data, and it is statement (I) at `(3,2)` for these lines with the constant **`8`**: the torsion points of `X_ℓ` on no torsion coset number `2`, `4` or `8`, independently of `n`. Nothing grows except cosets, and the cosets that occur have dimension `1` (linear) or `2`
(a factor). The lattice-and-curve statement to prove is the uniform version: *for every line, the isolated part is `O(1)` and the one-dimensional cosets are `O(1)` in number* — for chords the constants were `0` and `5` (§3).

## 13. The cosets in the linear families, identified `[T]` / `[D]`

`experiments/ns1006x_cosets.py` (`n = 32, 64`; one representative line per linear law of §12; ordered piercing triples grouped by the invariants of every primitive direction `m ∈ \{−2..2\}^3`). **Only two kinds of one-dimensional coset occur, and together they cover every scalene
pair-free piercing set** (except the constant `2` of the law `n−2`):

| kind | coset | geometry | sets | certificates |
|---|---|---|---|---|
| **A** direction `(0,1,−1)` | `x = η ∈ μ_4` fixed, `yz = −η^2` | the chord `yz` is **parallel to the diameter through `η`** — equivalently the tangent at `η` is perpendicular to it (the tangent–chord pair of §9): a parallel class with one fixed point, i.e. the **mirror** | `n/2 − 2` each | up to one per set |
| **B** direction `(0,0,1)` | `x, y` fixed primitive `8`-th roots (`\{ζ_8^{±1}\}`, `\{ζ_8^{±3}\}`, `\{ζ_8, ζ_8^3\}`, `\{ζ_8^5, ζ_8^7\}`), `z` free | the line `ℓ` meets the secant `W_{\{x,y\}}`: a **`2`-sparse point** of `ℓ`; every `T ⊃ \{x,y\}` pierces at the same `γ` | `n − 6` each | **one** |

The five laws decompose as: `n/2−2 =` A; `n−4 =` A + A (`η = ±1`); `n−2 =` A + A (`η = ±i`) `+ 2` isolated; `2n−12 =` B + B; `\tfrac52n−16 =` B + B + A. The two isolated sets of the law `n−2` are `\{1, ζ_8, ζ_8^3\}` and its half-turn, the same at every `n`.

`[D]` So on these lines the census over `\barℚ` is complete and has the predicted shape: **period** (antipodal pair, `s_{21}`), **`μ_4`-deletion** (`h_2`), **mirror** (kind A — the parallel class, now with its fixed point on the axis), **sparse points** (kind B — many sets, one certificate), **fixed point / norm** (quadratic
families), and a **bounded isolated part (`≤ 8`) supported on `8`-th roots of unity** in the cases inspected. No coset of any other direction — no `(1,1,−2)`, no `(1,2,…)` — appears: nothing like a one-parameter family of orthocentres pierces a common line. In the lattice-and-curve picture: the curves on `X_ℓ`
that carry infinitely many lattice points are straight lines of the chart in the two "horizon" directions (a mirror, a fixed pole) and nothing else.

## 14. The totally real reading: symmetry = a subfield, and what real-field tools can and cannot do `[P]` / `[D]`

**Semi-invariance `[P]`.** For `g` odd, `σ_g(e_j(T)) = e_j(T^g)`. If `T^g = cT` (the set is invariant under the affine map `x ↦ c\,x^g` of §3) then `σ_g(e_j(T)) = c^je_j(T)`: the record is an eigenvector of `σ_g`, so it vanishes at a sheet `𝔭` iff it vanishes at `σ_g𝔭`, and up to a root of unity it lies in the
fixed field of `g`. The subfields of `ℚ(ζ_{2^m})` come in three families — `ℚ(ζ_{2^k})` (**period**), `ℚ(ζ_{2^k})^+` (**mirror**, totally real), `ℚ(ζ_{2^k}−ζ_{2^k}^{−1})` (the **perpendicular mirror**) — the four-group of a cross of axes, once per level. So *a symmetry of `T` is a subfield for its records.*
**Why only the mirror gives a discount.** A discount needs two *different* records of one window to be conjugate. `g = −1` sends record `j` to `t−j` (`\bar e_j = e_{t−j}/e_t`), so on a mirror window a mirror-symmetric set has half as many independent conditions — `[K:K^+] = 2`, measured in §6²⁵⁵⁄₂₅₆ — and
on any other window none. Every other `g` fixes the index `j`: invariance under `x ↦ x^3`, say, puts `e_j(T)` in `ℚ(\sqrt{−2})` (a Gaussian period) but identifies no two conditions. Periods act differently: they make records vanish *exactly* (lacunary series, §11), not conjugate to one another.

**What the real field gives `[D]`.** Theorem O is already a totally real proof (the six sines span the real subfield of `ℚ(ξ)`). Trace positivity on `K^+` (`|e_j|^2` totally positive) is the AM–GM budget of §6³¹⁄₃₂ and, as the handoff records, positivity arguments stop at Johnson. The `2`-adic `L`-functions of `K^+`
(Kubota–Leopoldt, Deligne–Ribet; Leopoldt's formula `L_2(1,χ) ∼ Σχ(a)\log_2(1−ζ^a)`) are statements about the `2`-adic logarithms of **chord lengths** — the multiplicative independence of sines, which has an archimedean and a `2`-adic form (Brumer) — i.e. about units and class groups. The prize is an **additive**
statement about non-units `e_j(T)`, `s_λ(T)`; no implication from the multiplicative theory to it is known to me, and none is claimed.

## 15. The cylinder of twists: character decomposition; and the sizes `1+q+⋯+q^{k−1}` `[T]` / `[D]`

**The chart.** Every odd `g` is `±3^j` mod `2^k`: the twists form a cylinder `\{±1\} × ℤ/2^{k−2}` on which `x ↦ x^g` is a translation, the mirror swaps the two rows, subfields are subgroups, and the primes above a split `p` sit one per point. `Σ_{j<n/4}3^j = (3^{n/4}−1)/2 ≡ n/2 \pmod n`: the product of `ζ^{3^j}` over the
orbit of the generator is `−1` (at `n = 32`: `1+3+9+27+17+19+25+11 = 112 ≡ 16`). Every non-trivial subgroup of `⟨3⟩` contains `1 + n/2`, which sends an odd vertex to its antipode, so **a pair-free set with an odd vertex has trivial stabiliser in `⟨3⟩`**: its orbit on the cylinder is full.

**Decomposition `[T]`** (`experiments/ns1006y_cylinder.py`, `n = 64`). The `2`-adic depth is *constant* on the cylinder (one prime above `2`), so only `F(j) = \log_2|e_k(T^{3^j})|` varies; its Fourier coefficients on `ℤ/16` are its components along the even Dirichlet characters of `2`-power conductor, the mean
being `\log_2|N e_k|` per twist. Measured `ℓ^2` mass by character order `2, 4, 8, 16`: a chord (a unit times `1−ζ^d`) `0.08, 0.21, 0.48, 1.04`; `1+i`: all `0`; the orthocentre `e_1` of `(1,4,11)`: `0.14, 0.26, 0.46, 0.73` (identical for `e_2`, its mirror); the progression `\{0,4,8,12\} ⊂ μ_{16}`, `e_2`: `1.27, 1.20, 0, 0`;
generic `6`- and `7`-sets: full spectrum, most mass at the top order, total fluctuation `≈ 1` bit. `[D]` **The conductor of the spectrum is the level of the subfield the record lives in** — structured records are band-limited on the cylinder, unsymmetric ones are full-band, like a cyclotomic unit — and
that is all the decomposition shows: it separates symmetric from unsymmetric, and carries no information about depth (constant) or about which sheets alias (too sparse to decompose). No route from the `L`-function side to the additive problem appears here.

**Sizes that are finite geometric sums `[D]`.** `1+2+⋯+2^{k−1} = 2^k−1` are the rows of Pascal's triangle with *every* entry odd: at `t = 3, 7, 15, …` every record of every `t`-set is a `2`-adic unit (depth `0`, nothing can vanish, §6¾). `STATE.md` records the campaign's sporadic flat sets at `n = 2, 3, 7` (Barker);
`3 = |ℙ^1(𝔽_2)|`, `7 = |ℙ^2(𝔽_2)|`, and the longest Barker length `13 = 1+3+9 = |ℙ^2(𝔽_3)|`: the sizes `(q^k−1)/(q−1)` of Singer difference sets, where flat autocorrelation is available. So the match is real and has a reason (finite projective geometry), but it concerns flat/unit behaviour, not the isolated
torsion points of §12, whose counts `2, 4, 8` are orbit sizes of a `2`-group and not geometric sums. `[X]`-caution: §97/§114 of the round note were not re-read for this remark.

## 16. Bounding with `2WT`: the window as a sampling band, the cell lemma, and the exact gap `[P]` / `[D]`

**Dictionary.** A syndrome is the DFT of the error at a contiguous band of `N` frequencies; `a = N − t` is the oversampling; the BCH bound is the uncertainty principle for a contiguous band; the period attack is the Dirac comb (teeth every `M` frequencies, a window shorter than `M` sees nothing); accidents are aliasing;
and (BITS × WINDOW), `\log_2|\mathrm{Cert}|·(a−1) ≤ n`, is the time–bandwidth count: **one bit per cell of `a−1` samples.** The `L^2` form of `2WT` (prolate functions, energy concentration) is a positivity statement and stops at Johnson (`K` is totally imaginary: positivity sees `|e_j|^2`, the prize is a phase condition, §14).
What can be made exact is the *rank* form: the line has `2N−2` degrees of freedom, a certificate spends some of them, and one must show that **a family of `m` certificates spends at least `(a−1)\log_2m`**.

**Cell lemma `[P]`** (`experiments/ns1006z_cell_lemma.py`, `200` random instances). *If every `T ∈ F_0` contains a block `A` and `T'` is disjoint from `A`, then `\mathrm{rank}(F_0 ∪ \{T'\}) ≥ \mathrm{rank}(F_0) + \min(a, |A|)`.* Proof: `ΣV_{T}`, `T ∈ F_0`, vanishes on `A`; on `V_{T'} = L_{T'}(1+γ'Z)𝔽[X]_{<a}`
evaluation at `A` is `c ↦ (c(x)L_{T'}(x))_{x∈A}` with `L_{T'}(x) ≠ 0`, of rank `\min(a,|A|)`. ∎ **Corollary.** Define the *score* `s(F) = \max[\min(a,|A|) + s(F_0)]` over subfamilies `F_0 ⊂ F` and blocks `A ⊂ \bigcap F_0` avoided by some member of `F`. Then `\mathrm{rank}(F) ≥ s(F)`, hence **a family
pierces a common line only if `s(F) ≤ 2N−2`**. On a cube of cosets with `b` coordinates each half contains a petal the other half avoids, so `s ≥ (a−1)b = (a−1)\log_2m`: the time–bandwidth law, with equality — Theorem 14 and the census are the case where every cell is a block.

**The gap, exactly `[D]`.** `2WT` bounds `m` whenever `s(F) ≥ (a−1)\log_2m`, i.e. whenever the family's bits are carried by blocks (a set of `≥ a−1` points on which membership is constant across a half of the family). Two regimes are then covered: block-structured families (score) and *uncorrelated* far families
(Lemma 2 of the frame note and its extensions: far conditions are independent, rank `≈ am`, so `m ≤ 2N/a`). What is not covered is the middle: families whose points are uncorrelated — conditioning on `a−1` points costs `a−1` bits, so the greedy score is only `\log_2m` — but whose *conditions* are nevertheless dependent. Such a
family is precisely a large set of isolated torsion points on one `X_ℓ`: statement (I). At `(3,2)` that set has `≤ 8` elements on every line tested (§12). So: **`2WT` + the cell lemma proves the law on everything that has cells; (I) is the statement that there is nothing else.**

## 17. (I) at `(3,2)` for every line, over `ℂ` — by a theorem in the literature `[P]` (citation verified) / `[D]`

**Theorem (Aliev–Smyth, *Solving algebraic equations in roots of unity*, Forum Math. 24 (2012), Thm 1.1; arXiv:0704.1747, statement read from the paper on 2026-09-19).** *For `f ∈ ℂ[X_1,…,X_n]`, `n ≥ 2`, of total degree `d`, the number of maximal torsion cosets on the hypersurface `\mathcal H(f) ⊂ 𝔾_m^n` is at most
`c_1(n)\,d^{c_2(n)}`, `c_1(n) = n^{\frac32(2+n)5^n}`, `c_2(n) = \tfrac1{16}(49·5^{n−2} − 4n − 9)`.* (A maximal `0`-dimensional torsion coset is an isolated torsion point. The same paper records the conjecture that the isolated points number `≤ c(n)\,\mathrm{vol}_n(\text{Newton polytope})`, after Ruppert and Beukers–Smyth's `22·\mathrm{Area}` for `n = 2`.)

**Corollary `[P]`.** For `(t,a) = (3,2)` and **every** line `ℓ ⊂ ℂ^5`: `F_ℓ = Σ_{i<j}P_{ij}(ℓ)m_{ij}` is a non-zero polynomial (the ten `m_{ij}` are, up to sign, distinct Schur polynomials, hence linearly independent) of total degree `≤ 6` in three variables, so the piercing `3`-sets of `ℓ` — for **all `n` at once**, and
for torsion of every order, not only `2`-power — lie on at most `c_1(3)·6^{14} = 3^{937.5}·6^{14} ≈ 10^{458}` maximal torsion cosets. In particular **the isolated piercing sets of any line number at most an absolute constant, and so do its one-dimensional cosets**: statement (I) at `(3,2)`, uniformly in `ℓ` and `n`, over `ℂ`.
With the classification of the two-dimensional cosets (binomial factors: norm, antipodal pair, fixed point — frame note) this gives `|\mathrm{Cert}_2(ℓ)| ≤ C(1+n) +` (the contribution of a binomial factor) for every complex line.

**What this does and does not settle `[D]`.** (i) The constant is astronomically far from the measured `8` (§12); the conjectured `c(3)·\mathrm{vol}_3` would be of the right order. (ii) It is a statement in characteristic `0`. The prize is over `𝔽_p`, where every point is torsion: a line over `𝔽_p` need not lift, and its
extra certificates are the aliases of `(K2)`; nothing here bounds them. (iii) **It does not scale**: at `(t,a)` the variety lives in `𝔾_m^t` with degree `≈ at`, and `c_1(t)d^{c_2(t)}` is doubly exponential in `t`; even the conjectural volume bound is `≈ (a)^{t}`-sized. At the prize `t ≈ 2^{19}`. So (I) is *known* at each fixed
`(t,a)` and *open* in the only sense the prize needs: a bound on the isolated part that is polynomial in `n` **uniformly in `t`**. What the 2-power setting adds to the general theorems — antipodal-only vanishing sums, no odd torsion (`ρ^3 = 1 ⇒ ρ = 1`), the fold — is exactly what such a uniform bound would have to use, as Theorem O did for chords (constant `0`).

## 18. A bound uniform in `t`: two free roots at a time `[P]` (re-derivation, to be audited) / `[T]`

**The slice.** Fix a line `ℓ`, a rung `a`, and a core `S` of `t−2` points; let `y, z` be free. `c_k(S ∪ \{y,z\}) = c_k(S) − (y+z)c_{k−1}(S) + yz\,c_{k−2}(S)` is of bidegree `(1,1)`, so every `2×2` minor of the piercing condition `\mathrm{rank}[r_k·u,\ r_k·w]_{k<a} ≤ 1` is a symmetric form `f(y,z)` of **bidegree `(2,2)`,
whatever `t`, `a`, `n`**: Newton polygon inside a square of normalised area `4`.

**Proposition (`2`-power Beukers–Smyth).** *Let `f ∈ ℂ[y^{±1},z^{±1}]` be irreducible and not a binomial. Then `f = 0` has at most `14·\mathrm{Area}(N(f))` points in `μ_{2^∞}^2`.* Proof sketch. (0) Writing the coefficients in a basis over `ℚ(μ_{2^∞})`, either `f` is proportional to a form over `ℚ(μ_{2^∞})` or the torsion points lie on two
coprime forms with polygons in `N(f)` (`≤ 2·\mathrm{Area}`, Bernstein). Rescale `y, z` by `2`-power roots of unity so that `f ∈ ℚ(ζ_{2^r})[y,z]` with `r` **minimal**. (1) A torsion point of order `2^k`, `k > r`: the automorphism `ζ_{2^k} ↦ −ζ_{2^k}` fixes `f` and sends the point to `(ε_1y, ε_2z)`, `ε ≠ (1,1)`; so it lies on
`f ∩ f(ε·)`: three curves, `≤ 2·\mathrm{Area}` each — **unless** `f(ε·) ∝ f`, in which case `f` is a function on an index-`2` sublattice: apply the fold (`\mathrm{Area}` halves, the map on torsion is `2`-to-`1`) and induct. (2) Order `≤ 2^r`: with `τ : ζ_{2^r} ↦ −ζ_{2^r}`, the point lies on `f ∩ f^τ(ε·)` for one of four
`ε`; if `f^τ(ε·) ∝ f` then rescaling by `ζ_{2^r}` on the coordinates with `ε_i = −1` and Hilbert 90 put `f` over `ℚ(ζ_{2^{r−1}})`, contradicting minimality; so `≤ 4·2·\mathrm{Area}`. Total `(6+8)\mathrm{Area}`. ∎ The only arithmetic used is that **every available Galois map is a half-turn**; for all torsion the constant is `22`.
For the bilinear chord pencil step (1) alone gives `6·1 = 6` ordered points `= 3` chords: Theorem O's bound.

**Corollary (uniform in `t`, `a`, `n`, `ℓ`).** For every core `S`, the chords `\{y,z\}` with `S ∪ \{y,z\}` piercing `ℓ` number **at most `28`**, apart from those on a binomial component of the slice (`yz = ρ` mirror, `y/z = ρ` rotation class, `y = η` fixed point, and their `(2,1)`-type variants) or a degenerate slice (`f ≡ 0`).
`[T]` `experiments/ns1006aa_slice_bound.py` (`t = 3`, core one point, all `4 580` integer lines, exact): slice counts are `0,1,2,3,4,5,6,8` — the same at `n = 32` and `64` — or grow with `n` (`n/2−2`, `n/2−1`, `n−2`, …, `\binom{n−1}2`): **the largest non-coset slice has `8` chords.**

`[D]` **What this is.** Rigidity of piercing families *in every two-dimensional direction*, with an absolute constant: Theorem O for an arbitrary core. With `k` free roots the same method (Aliev–Smyth) gives a constant depending on `k` only. **What it is not.** A bound on the number of piercing sets: the family can still be large
by moving many roots at once, and a bound uniform in the number of free roots is the open statement. It does say that any large family on one line is *locally sparse* — every set has `O(t^2)` neighbours at chord-distance one outside the cosets — which is the hypothesis a Sauer–Shelah/score argument (§5, §16) would need to start from.

## 19. Towards the dichotomy "a block, or independence": circuits of conditions `[P]` / `[D]`

Conditions of a certificate: the block `V_i = L_{T_i}(1+γ_iZ)𝔽[X]_{<a} ⊂ 𝔽[X]_{<N} ⊗ 𝔽^2`, of dimension `a`; a family pierces a common line iff the blocks span at most `2N−2` dimensions. Call a sub-collection a **circuit** if its blocks are dependent and any proper sub-collection is independent; a dependency is a pair of
syzygies `Σc_iL_{T_i} = 0 = Σγ_ic_iL_{T_i}`, `\deg c_i < a`, all `c_i ≠ 0`, the `γ_i` distinct.

**Circuit lemma `[P]`.** *Let `T_1,…,T_m` be a circuit. (i) `m ≤ 2N/a + 1`. (ii) For all `i ≠ k`: `\big|\big(\bigcap_{j ≠ i,k}T_j\big) ∖ T_i\big| < a`.* Proof. (i) Any `m−1` blocks are independent, so `a(m−1) ≤ 2N`. (ii) Eliminate `k`: `Σ_{i≠k}(γ_i−γ_k)c_iL_{T_i} = 0`; at a point of `\bigcap_{j≠i,k}T_j` outside `T_i` every term
but the `i`-th vanishes, so `c_i` vanishes there; `c_i ≠ 0` has degree `< a`. ∎ For `m = 3` this is Lemma 2 of the frame note (no far circuit of three), for `m = 4` its sunflower remark. In words: **every minimal dependency is a sunflower at scale `a`** — the common core of any `m−2` members lies, up to `a−1` points, inside each
of the other two — and **is small**: at most `≈ 129` sets at the prize, the free budget plus one. After contracting the common core (§5; the rung is unchanged) a circuit is a family in which any `m−2` members share fewer than `2a` points.

**Partial fractions in the certificate `[P]`.** If `c·L_T(1+γZ)` lies in the span of the blocks of `B_1,…,B_β`, then `c\,L_T = Σ_jc_jL_{B_j}` and `Σ_j(γ_j−γ)c_jL_{B_j} = 0`, i.e.
> **`c(X)\,L_T(X) = Σ_j \dfrac{d_j(X)\,L_{B_j}(X)}{γ_j − γ}`, `(d_j) ∈ \mathrm{Syz}_a(B) = \{Σd_jL_{B_j} = 0,\ \deg d_j < a\}`,**
a space of dimension `aβ − \dim ΣL_{B_j}𝔽[X]_{<a} ≥ aβ − N`. So relative to a spanning sub-family of at most `2N/a` certificates, every further certificate is a **rational function of `γ` with simple poles at the certificates already present** — the geometric-series form of §11, now in the certificate variable — cut out by:
the top `a−1` coefficients vanish, and the numerator splits over `μ_n`.

`[D]` **Where this leaves the dichotomy.** Matroid structure alone cannot give `m ≤ 2^{r/(a−1)}` (over a large field a rank-`r` configuration with no dependent triple can be arbitrarily large), so the polynomial structure must be used, and it enters in exactly two places: the sunflower property (ii), which says dependencies
come from shared cores — *blocks*, to which the cell lemma of §16 applies — and the partial-fraction formula, which says that a family of rank `r` is a subset of an explicit `(r − aβ + \dim\mathrm{Syz})`-parameter family of rational functions whose members must split over the polygon — to which the slice bound of §18 applies two
roots at a time. The missing step is to run the slice bound along a whole syzygy direction instead of one chord: *a one-parameter family `Σd_jL_{B_j}/(γ_j−γ)` splits over `μ_{2^m}` for `O(1)` values of the parameter unless it is a coset family*. For `β = 2`, petals of size `2`, that is Theorem O.

## 20. Discs do kiss: the node of the tree, `ℙ^1(𝔽_2)`, and the constant `3` `[P]` / `[D]` / `[X]`

`[X]` Earlier sections say that `2`-adic discs "never kiss". That is true of the naive metric (two discs are nested or disjoint) and misleading: a closed disc of radius `r` is the disjoint union of the open discs of radius `r` inside it, one per residue class, and those siblings are at mutual distance **exactly `r`** — their distance equals
their radius. In the Berkovich picture they meet at the type-II point of the closed disc, whose tangent directions are `ℙ^1` of the residue field. Here the residue field is `𝔽_2` at every level (total ramification), so **every node of the tree has `|ℙ^1(𝔽_2)| = 1 + 2 = 3` directions: up, and two children that kiss at it.**
Antipodal vertices are the basic kissing pair: `v(x − (−x)) = v(2)` is the radius of the smallest disc containing both, and their node is `x^2`. The tree is `3`-regular — it is the Bruhat–Tits tree of `\mathrm{PGL}_2(ℚ_2)`, which is also the dual tree of the Farey tessellation (three mutually tangent Ford circles at every Farey triangle):
the Farey technique and the `2`-adic tree are the same combinatorial object.

`[P]` **The `3` of Theorem O is this `3`.** In §18 a torsion point of high order lies on `f ∩ f(ε·)` for a sign twist `ε ∈ (ℤ/2)^2 ∖ 0`: three twists, the three points of `ℙ^1(𝔽_2)`, giving `3·2·\mathrm{Area}` ordered points — for the chord pencil, three chords. With `k` free roots the twists are `(ℤ/2)^k ∖ 0`, i.e. `|ℙ^{k−1}(𝔽_2)| = 2^k − 1 = 1+2+⋯+2^{k−1}`:
the finite geometric sums of §15 are the numbers of half-turn twists available to `k` roots. `[T]` `experiments/ns1006ac_ultrametric_trig.py`: the disc trees of vertices, midpoints `x+y` (the Farey mediant), orthocentres and `4`-sums at `n = 32`; occupancy at octave `2^ℓ` is decided by the residues of the points mod `2^ℓ` (digit locality), e.g. the
`4 032` scalene pair-free triangles occupy `560 = \binom{16}3` discs at level `16`, in clusters of `4` or `8`.

## 21. `k` free roots and the `2^k−1` twists; and which radius is the Hamming distance `[P]`-sketch / `[D]`

**`k` free roots.** With a core of `t−k` points the locator coefficients are of degree `1` in each free root, so every `2×2` minor of the piercing condition is a form `f(y_1,…,y_k)` of multidegree `(2,…,2)`, for all `t, a, n`. As in §18 (coefficients over `ℚ(ζ_{2^r})`, `r` minimal): a torsion point whose order exceeds `2^r` is sent by
`ζ ↦ −ζ` to `ε·y` for one `ε ∈ (ℤ/2)^k∖0`, hence lies on `f ∩ f(ε·)`; a point of order `≤ 2^r` lies on `f ∩ f^τ(ε·)` for one of `2^k` twists. **So the `2`-power torsion of the hypersurface lies on at most `2^k − 1 + 2^k` subvarieties of codimension `2`** (when `f(ε·) ∝ f`, fold and induct): *one dimension is gained for free, and the number of pieces
is `|ℙ^{k−1}(𝔽_2)| + 2^k`.* For `k = 2` the pieces are finite (§18: `14·\mathrm{Area}`). For `k = 3` each piece is a curve; projecting out one root (a resultant of two quadratics: bidegree `≤ (8,8)`, normalised area `128`, at most `2`-to-`1`) and applying §18 gives **at most `≈ 15·2·14·128 ≈ 5·10^4` isolated `2`-power torsion points on any `X_ℓ`
at `(3,2)`** — against `10^{458}` from the general theorem (§17) and `8` measured (§12). `[D]` For general `k` the recursion `N_k(d) ≲ 2^{k+1}·N_{k−1}(O(d^2))` squares the degree at every step, so the bound is doubly exponential in `k`: the twists buy one dimension per step, not a bound uniform in `k`. A uniform bound would need to
use all `2^k−1` twists *simultaneously* — that a torsion point and its `2^k − 1` sign-twists cannot all stay near `X_ℓ` — which is a statement about the whole orbit under `(ℤ/2)^k`, i.e. about the fold of all free roots at once (Thm 6/10 of the handoff), not one root at a time. (Sketch; constants to be audited.)

**The Hamming distance is the rung.** Three metrics live on the same set `ℤ/2^m`: the arc (Lee) distance — the circle, the archimedean place; `2^{−v_2(i−j)}` — the tree, the place `2` (the *lowest* differing bit); and the Hamming distance on binary digits — the Boolean cube (*all* differing bits), which is the geometry of the **census**
(a certificate of a cube of cosets is a vertex of `\{0,1\}^{n/M}`). For words and sets the Hamming distance is not a radius inside one dimension but the **dimension itself**: a Hamming ball of radius `t` around a word is the `t`-th secant variety `\bigcup_{|T|=t}W_T` of the moment curve, unique decoding is identifiability of that secant
variety (`2t ≤ N`), and `δ^*` is the secant order at which a line can meet it too often. Between certificates the separation lemma gives `|T ∖ T'| ≥ a`, i.e. **Hamming distance `≥ 2a`: the certificates of a non-sparse line form a constant-weight code of packing radius `a`.** The window is the Hamming radius: in the cube one flipped
coordinate is one coset, `2M ≥ 2a` points, and `a/n = (1−ρ) − δ` is the gap to capacity.

## 22. The relation lattice and the holonomy of a certificate `[P]` / `[T]`

**Definition.** For a line with rational (or cyclotomic) Plücker coordinates, `F_ℓ` is a fixed polynomial with `≤ 27` monomials at `(3,2)`. At a piercing set `T` its monomials fall into value classes — equal up to sign — with vanishing signed coefficient sums (§2's pairing, with multiplicities). The **relation lattice**
`Λ_T ⊂ ℤ^t` is generated by the differences of exponent vectors inside the classes: every generator is a monomial relation `x^α = ±1` (times a fixed root of unity for cyclotomic coefficients) that the cancellation at `T` forces. **`[P]`** (i) `t − \mathrm{rank}\,Λ_T` is the dimension of the torsion coset through `T` cut out by its own
cancellation pattern, and its direction is the kernel of `Λ_T`. (ii) If `Λ_T` has full rank, the **holonomy** `H_T = ℤ^t/Λ_T` is finite; the sets with the same pattern form a torsor under `\mathrm{Hom}(H_T, μ_{2^∞})`, so they number at most the `2`-part of `|H_T|`, and their points are roots of unity of order dividing `2|H_T|` (times the
orders in the coefficients): **a rigid certificate lives on a small sub-polygon, whatever `n` is; the odd part of the holonomy is invisible** (`ρ^3 = 1 ⇒ ρ = 1`). (iii) The number of patterns is bounded in terms of the number of monomials only. Hence, for such lines, the isolated part is bounded independently of `n` by an elementary
argument — (I) at fixed `(t,a)` without the general theorems — but with a constant like `\exp(O(t^2))`, not uniform in `t`.

**`[T]`** `experiments/ns1006ad_holonomy.py`, `n = 64`, the representative lines of §12–13, every scalene pair-free piercing set:

| line | one-parameter sets: kernel of `Λ_T` | rigid sets: `|ℤ^3/Λ_T|` |
|---|---|---|
| isolated `2` / `4` / `8` | — | `4` / `4` / `8` — pure `2`-groups |
| `n/2−2` | `28 ×` `(0,1,−1)` | `2 ×` order `4` |
| `n−2` | `56 ×` `(0,1,−1)` | `6 ×` order `4` |
| `2n−12` | `96 ×` `(0,0,1)` | `16 ×` order `8`, `4 ×` order `4` |
| `\tfrac52n−16` | `96 ×` `(0,0,1)`, `28 ×` `(0,1,−1)` | `16 ×` order `8`, `4 ×` order `4` |

**Every kernel is a mirror `(0,1,−1)` or a fixed pole `(0,0,1)`; every holonomy group is a `2`-group of order `4` or `8`, and the rigid sets are as many as (or fewer than) its order and sit on `8`-th roots of unity.** No odd part occurs on these lines (no orthocentre-type closure is needed at one free rung), and some members of a one-parameter
family become rigid at special parameter values where further monomials coincide. `[D]` This is the holonomy statement of the intuition in concrete form: *non-trivial continuous holonomy = a mirror or a pole (census); finite holonomy = a bounded cluster on a small sub-polygon*. What a proof uniform in `t` must show is that the clusters
cannot be numerous: that full-rank patterns with pairwise different sub-polygons cannot coexist on one line beyond `O(1)` — the cell lemma applies to them as soon as two clusters share a core.

## 23. The fold invariance as an induction invariant: the charged law, and exactly where the induction stops `[P]` / `[D]`

**Invariance `[P]`.** Under the fold `(n, N, a, M) ↦ (n/2, N/2, a/2, M/2)` a cube of cosets keeps its `n/M` bits, so `β := \log_2|\mathrm{Cert}|·a/n` is fold-invariant on periodic families: (BITS × WINDOW) is a scale-invariant law and the right invariant for an induction along the tower. Twists preserve the valuation of every exponent
(`3a = a + 2a` keeps the lowest non-zero digit), and mod `8` the twist group is the four-group (`g^3 = g`): the invariance is compatible with the whole symmetry group.

**The induction step `[P]` (Theorem 6 of the frame note, read as a recursion).** Split the certificates of a line by the number `α` of unpaired points of the carrying set. The fold sends the class `α` injectively (on `γ`) into the certificates of a line on `μ_{n/2}` at rung `(a−α)/2`. Hence, with `B(n,a)` the maximal number of bits,
> `B_α(n, a) ≤ B\big(n/2,\ (a−α)/2\big)`, and the invariant transforms as **`β ↦ β·(1 − α/a)`**: a paired set folds for free, **an unpaired point inflates the invariant by the factor `1/(1−α/a)`**.
Iterating `μ` times with total charge `f_μ = Σ2^iα_i` (Theorem 9): the rung after `μ` folds is `(a − f_μ)/M`, and as long as it is `≥ 1` the certificates inject into subsets of `μ_{n/M}`. Therefore:

> **Charged law `[P]`.** *For every line, the certificates carried by sets of low mass `≤ f` number at most `2^{n/M}`, `M` the largest power of two `≤ a − f`. In particular `\log_2|\mathrm{Cert}_{≤f}|·(a − f) ≤ 2n`:* **bits × (window − charge) `≤ 2n`.**
(The factor `2` is the rounding of `a − f` to a power of two; at `a = 2^{13}+1`, `f = 0` it is absent and the bound is the census `2^{n/2^{13}}`.) This is Theorem 9 in the form of the conservation law: the window is a budget, unpaired points spend it at the rate `2^{level}` each, and what is left buys a period.

**Where the induction stops `[D]`.** The recursion closes on every class with `f < a − 1` and says nothing when the charge exhausts the window (`(a−α)/2 < 1` at some fold): the residue `\mathcal N`. There the fold still maps certificates downstairs, but to rung `≤ 0`, where *every* set pierces, and the information is carried entirely by the cone
conditions (each unpaired site's error must be isotropic) that Theorem 6 drops. So an induction with invariant `β` needs one additional inequality, and only there: **an overcharged family pays for its excess charge with cone conditions, one independent condition per unpaired point beyond the window** — (LIFT). Today's results are
statements about exactly this class after the pairs are absorbed: it is pair-free (frame §5⁹⁹…), its two-root slices carry at most `28` chords (§18), its exact members on a line are one-parameter mirror/pole families or clusters with finite `2`-group holonomy on a small sub-polygon (§22), and its aliases are thermal (§6⁶³⁄₆₄). None of these
is yet the inequality; together they say what it must look like: *the cone conditions of an overcharged set are dependent only through a mirror, a pole, or a finite holonomy.*

## 24. How the cross of axes folds at the horizon; the trigonometry there `[P]`

**The sketch under the fold `x ↦ x^2`.** The rectangle `\{±x, ±\bar x\}` folds to the pair `\{x^2, \bar x^2\}`: the two vertical chords (at `±\cos θ`) fall onto one vertical chord at `\cos 2θ = 2\cos^2θ − 1` (on the axis the fold is the Chebyshev/Dickson map `u ↦ u^2 − 2`, `u = 2\cos D`), and each diagonal diameter `\{x,−x\}` collapses to the
point `x^2` — a tangent. On the horizon the fold is `c ↦ c^2`: the vertical class `c = 1` stays, the horizontal class `c = −1` becomes vertical. **The two perpendicular axes of the cross fold onto one axis; a right angle upstairs is a parallelism downstairs — a (Π) at level `n` is an (N) at level `n/2`.** The dichotomy of §2 is one
relation seen at two consecutive levels of the tower, and the chart folds as `(S, D) ↦ (2S, 2D)`.

**Trigonometry at the horizon.** A point at infinity is a slope, and the natural functions are the tangent and the secant (the mirror points are `ρ = \cos D/\cos(S−S_0)`, with poles where the chord is parallel to the axis). With `y = x^2 = e^{2iθ} ∈ μ_n`: `\tan θ = −i\,(y−1)/(y+1)`, the fold is the double-angle map
`τ ↦ 2τ/(1−τ^2)`, and
> **`\tan θ + i = \dfrac{2i}{1+y}`**, so `v(\tan θ + i) = v(2) − v(1+y)`.
Hence every slope of the polygon other than `0, ∞` is a `2`-adic unit, `\tan^2θ ≡ −1`, and **all the slopes lie in a small `2`-adic disc around `−i`** (and their conjugates around `+i`): the *circular points* `(1 : ±i : 0)`, where the circle itself meets the line at infinity. They are fixed by the double-angle map and
super-attracting for it (`\frac{d}{dτ}\frac{2τ}{1−τ^2} = \frac{2(1+τ^2)}{(1−τ^2)^2}` vanishes at `τ = ±i`). A slope is far from the circular point exactly when `y` is `2`-adically near `−1`, i.e. when the direction is near the perpendicular of the axis. So at infinity the archimedean picture is a full circle of directions, and the
`2`-adic picture is two tight clusters at the isotropic directions, contracted further by every fold: the horizon's version of "all vertices are `≡ 1`".

## 25. The `δ^*` rung itself: the numbers, and what safety there asks of a line `[T]` / `[X]` / `[D]`

`[X]` §11 and two replies of this session said that at `a^* = 8193` the census drops to `2^{64}` with `≈ 63` bits to spare. That is wrong: `2^{64}` is the foldable bound of Theorem 9 with `M = 2^{14}`, which needs `a − f ≥ 2^{14}`. At `a = 8193` only `M ≤ 2^{13}` is available. The correct accounting, from `PRIZE_GRAPH.md` (O026 §§115–164) and
recomputed here (`n̂ = 128`, `\log_2r = 254.857`, budget `ε^*r = 2^{126.857}`):

| quantity | bits |
|---|---|
| `\binom{128}{61}, \binom{128}{62}, \binom{128}{63}, \binom{128}{64}` | `123.970, 124.082, 124.149, 124.171` |
| Theorem 9's foldable bound at `M = 2^{13}`: `Σ_{\hat a≥1}\binom{128}{64−\hat a}` | `126.895` — **`0.04` bits above the budget**: the generic bound does not decide the rung |
| attack at `8192` (two-term / ternary lines): `3^{82}` | `129.967` — unsafe, given distinctness (the SVP statement (★′)) |
| extremal census known at `8193`: `1.35\binom{128}{62}` (five-set identity) | `124.515` — margin `2.34` bits |
| if the `π`-pencil family (`0.94\binom{128}{62}`) could share a line with it | `125.277` — margin `1.58` bits |
| what the budget allows | **`6.84 × \binom{128}{62}`** |

So the three phases are: aliases for `a ≤ 4096`; an exact, `p`-independent census above the budget for `4097 ≤ a ≤ 8192`; and at `a^* = 8193` an exact census **within `2.3` bits of the budget**. The threshold is still quantised at the bracket edge `2^{13}+1` (the attack at `8192` is "necessarily ternary", one bracket down it is binomial),
but safety at the rung is a statement with almost no slack: *the pierced family of any line is a union of periodic-plus-defect classes, each of size `≲ \binom{128}{62}`, and at most `6.84` of them (weighted) fit.* `PRIZE_GRAPH` records this as (S1), "every pencil's pierced family lies in `≤ 14` classes", with classes of unequal size.

`[D]` **What this session's results say at the rung.** (i) Aliases are irrelevant there (`≈ 2^{−10^6}` per line on average) and measured to be thermal, so the rung is decided over `\barℚ` — but `(K2)`/(★′) at `8192` is a worst-case lattice statement and is untouched. (ii) The exact side has the shape found at `(3,2)`: the certificates
of a line are a *bounded number* of coset families plus bounded clusters — on all `4 580` integer lines no line carries more than **three** one-parameter families (`\tfrac52n−16 =` pole + pole + mirror, §13), and every cluster has `2`-group holonomy of order `≤ 8` (§22). The rung needs the same statement with the constant
`6.84` in units of the top class: **the number of top-dimensional classes through one line is what the margin prices**, and the mirror enters as a class of its own (the "reflection family at layer 2"), with its discount exactly `2` (§14, second isomorphism theorem). (iii) The charged law (§23) is sharp here in the wrong direction by `0.04` bits,
so no soft bound will do: the proof at the rung has to *count classes on a line*, i.e. bound how many maximal torsion cosets of top dimension a single `X_ℓ` can contain. That is a finite, structural question — of the kind §13 answers at `(3,2)` — and not an asymptotic one.

## 26. The pencil statement for petals of size `3` and `4`, measured `[T]`

`experiments/ns1006ab_pencils.py` and `ns1006ae_pencils_corefree.py` (31-bit split prime; pencils `⟨L_{R_0}, L_{R_1}⟩` of monic degree-`r` locators, all bases containing the vertex `0`). Without a filter the large pencils are the trivial ones: a common core of `r−1` points (`n−r+1` members), a common core of `r−2` points times the
pencil of diameters or a parallel class (`n/2−1`, `n/2−2`). **After removing pencils whose members share a point:**

| `n, r` | core-free pencils with `≥ 3` members | sizes |
|---|---|---|
| `16, 3` | `36` | all of size **`3`** |
| `32, 3` | `540` | all of size **`3`** |
| `16, 4` | `24` unsymmetric, `20` made of antipodal pairs | **`3`**; the pair-type ones `3` or `4` (`= n/4`: the pencil of diameters of the folded polygon, i.e. the period) |

So the pencil statement holds in these ranges with the same constant as for chords: **a core-free pencil of cubics or quartics has at most three members that split over the polygon, unless it is a pencil in `X^2`** (every member a union of antipodal pairs), whose size is the period's. No mirror pencil exists for odd `r` without a fixed
point on the axis (that is a core). The number of three-member pencils grows fast (`36 → 540`, roughly `n^4`), exactly as the orthocentres do: many rigid configurations, none of which is a family. Example: `\{0,1,8\}, \{2,9,10\}, \{3,5,7\}` at `n = 16`. `[D]` With §19 this is the measured form of the missing step — along a
syzygy direction of two basis sets the splitting members are `≤ 3` — for petals up to size `4`.

## 27. Step B at toy scale: classes on one line near a bracket edge `[M]`

The direction (reply of 2026-09-19): the certificate count is the leading term of a super-geometric series over the fold levels (`\binom{n/2^μ}{·}`, `μ = 13, 14, …`), so the rung is decided by the **coefficient** `K` of `\binom{128}{62}` — how many top classes one line can carry — and `K` must be `< 6.84`.

**`(16, 8, 3)`, `M = 2`** (`experiments/ns1006af_classes_on_a_line.py`; all `4 368` sets, `3 805` lines: monomial pairs, two-term, palindromic, sparse; `p = 1179649`): the best line carries `20` certificates `= 0.36` of the unit `\binom 83 = 56`, of which **`12` come from pair-free sets** (`α = 5 > a`) and only `2`–`4` from the
foldable stratum. At `a = 3` the discounts (mirror: `3 → 2` conditions; norm) dominate — the same finding as the frame note's `n = 32`, `a = 3` — so this size says nothing about the rung.

**`(32, 16, 5)`, `M = 4`, the bracket edge `a = M+1`** (`experiments/ns1006ag_top_stratum.py`; top stratum only: two cosets of `μ_4` plus three free points, `56 672` sets in `28` classes; `1 413` lines). The extremal lines found are two-term lines with offset `M` and a sign, `(δ_i − δ_{i+4},\ δ_j − δ_{j+4})` and twists of them:
**exactly `28` certificates `= 1.00 ×` the number of classes**, carried by `36`–`60` sets in `9`–`15` of the classes (several free-point choices per class, distinct certificates). Monomial pairs carry `4`, one-slot lines `6`, random sparse lines `≤ 1`. So at the first size where the bracket-edge structure exists the coefficient found is
`K = 1.00`, on the line family `PRIZE_GRAPH` identifies (two-term / pencil lines); the families worth `1.35` and `0.94` at the prize were not reproduced by this search (only the top stratum was enumerated, and only these line families). Nothing here approaches a coefficient of `6`; nothing here is a bound.

## 28. Phase space: every structure map is symplectic, the census is the stabiliser states `[P]` / `[D]`

**The phase space.** Positions `x ∈ ℤ/n` (the exponent of a vertex) and frequencies `i ∈ ℤ/n` (the syndrome index): `ℤ/n × ℤ/n`, with the form `ω((x,i),(x',i')) = xi' − x'i`; one state occupies area `n`. An error vector is a function `f` on positions, the syndrome is `\hat f` on the band `[0, N)`. `[P]`, each by one line of algebra:

| map | on `f` | on phase space | |
|---|---|---|---|
| rotation `x ↦ x + c` | translation | `(x,i) ↦ (x+c, i)` | symplectic |
| window shift / multiplication by `X` | modulation | `(x,i) ↦ (x, i+1)` | symplectic; = product of two consecutive palindromic mirrors (§6¾) |
| mirror | `f(−x)` | `(x,i) ↦ (−x,−i)` | symplectic |
| twist `x ↦ gx`, `g` odd | dilation, `\widehat{D_gf}(i) = \hat f(gi)` | `(x,i) ↦ (gx, g^{−1}i)` | symplectic — but it scatters a contiguous window, which is why it is a symmetry of the exact structure and not of a line |
| fold `x ↦ 2x` | push-forward, `\widehat{Pf}(i) = \hat f(2i)` | `(x,i) ↦ (2x, i/2)` | symplectic on the even frequencies: **"cubes keep their digit" is conservation of phase-space area (étendue)** |
| Fourier | | `(x,i) ↦ (i,−x)` | symplectic |

These generate the Clifford group of `ℤ/n`. **A union of cosets of `μ_M` with one slot is a stabiliser state**: it lives on the Lagrangian lattice `⟨(n/M, 0), (0, M)⟩` (teeth every `n/M` positions, every `M` frequencies), of area exactly `n`. The window is a strip of `a` frequencies; it misses the state iff it fits between the teeth,
`a ≤ M`, and the state has `n/M ≤ n/a` independent position-translates: **the census is the count of stabiliser states invisible to the strip, and (BITS × WINDOW) is the statement that nothing else is invisible.** Even `t + a = N` is area bookkeeping: the band of `N` frequencies is spent on `t` units of localisation and `a` of window.

`[D]` **The right analogue is not the uncertainty principle but Hudson's theorem.** The `L^2` statement "a state concentrated away from a strip is approximately a comb" is positivity, and gives Johnson. The discrete Hudson theorem (Gross, 2006; odd dimension; quoted from memory) is of the other kind: *a pure state whose Wigner function is
non-negative is exactly a stabiliser state* — an exact hypothesis forcing exact Lagrangian structure. (R) and (I) have that shape: *exact invisibility to a window forces a stabiliser (periodic) structure, up to mirrors, poles and bounded clusters.* For `n = 2^m` the discrete Wigner function is not available in Gross's form (the dimension is
even), which is the phase-space face of the fact that all the difficulty here sits at the prime `2`. Optical dictionary, for orientation: Laue/Ewald (line = white beam, `γ` = wavelength, `T` = reciprocal-lattice point, symmetric line = zone axis), corner reflector (`M_cM_{−c} = −1`), Fabry–Pérot (certificates as poles, §19), Talbot
(self-imaging = the census; fractional distances `1/2^k` = the fold tower), caustics (tangent cases, discriminant zero).

## 29. Where cubing leaves the mirror: the `16`-gon, and the tree dictionary `[P]` / `[D]`

**Cubing, level by level `[P]`.** `i^3 = −i`: on `μ_4` the twist `g = 3 ≡ −1` *is* the mirror. On `μ_8` it is a different involution (`3 ≠ 7`, `3^2 = 9 ≡ 1`): the twist group `\{1,3,5,7\}` is the four-group of the cross, every subfield is a composite of `ℚ(i), ℚ(\sqrt2), ℚ(\sqrt{−2})`. On `μ_{16}` cubing has **order `4`**:
`⟨3⟩ = \{1,3,9,11\}`, the twist group is `ℤ/2 × ℤ/4`, the real subfield is cyclic of degree `4`, `2\cos(2π/16) = \sqrt{2+\sqrt2}` — the first nested radical — and cubing twice is `g = 9 = 1 + n/2`: **the identity on even vertices, the half-turn on odd ones** (`x^9 = x·x^8`). For odd `a`, `a^3 ≡ a \pmod{24}`.
**This is where the unsymmetric rigid configurations begin:** the orthocentre census `n(n−4)(n−8)/6` is `0` at the octagon (all `16` triple points are mirror points) and `256` at the `16`-gon; the finite-holonomy clusters of §22 live on `μ_8`, the last level on which every twist is an involution.

**The tree.** Node of `a ∈ ℤ/2^m` at depth `k`: `a \bmod 2^k` (low digits first); a node at depth `k` is a coset of `μ_{2^{m−k}}`, so subtrees are periods and blocks.

| on the polygon | on the tree |
|---|---|
| antipodes `x, −x` | the two sibling leaves under a bottom node (last digit `n/2`) |
| fold `x ↦ x^2` | erase the bottom layer |
| pair-free set | at most one leaf under each bottom node: a set of bottom nodes and one bit per node — the frame note's qubit per site |
| rotation | the adding machine (carries run down the tree) |
| twist `a ↦ ga` | a depth-preserving automorphism, trivial to depth `k` iff `g ≡ 1 \pmod{2^k}`: **the Galois filtration is the depth filtration** |
| `×3 = a + 2a` | depth `2`: the mirror; depth `3`: an involution (`1↔3`, `5↔7`, `2↔6`); **depth `4`: the first carry** (`3·3 = 0011_2 + 0110_2 = 1001_2`), order `4`, cycles `1→3→9→11`, `5→15→13→7` |
| `g = 1 + n/2` | fixes everything above the bottom layer and swaps the two children of every **odd** bottom node |

`[D]` From depth `4` on the twists and the fold are no longer independent — a twist applied twice is the fold's deck transformation on the odd half of the tree — which is the tree form of the second-digit problem (the carries of (TD), the sign condition of §9). And since every non-trivial subgroup of `⟨3⟩` contains `1 + n/2`, **a pair-free set
with an odd vertex is moved by every non-trivial twist in `⟨3⟩`**: the residue class has no symmetry in `⟨3⟩` to exploit, its orbit on the cylinder of §15 is full, and its records lie in no proper subfield fixed by a power of `3` (§14).

## 30. How the circle of the next dimension sits in the `2`-adic picture of the current one `[P]` / `[T]`

**The horizon.** The constant term of `L_T` is `(−1)^te_t = ζ^{H(T)}`, `H(T) = Σa_i + t\,n/2`. Adding a point `x = ζ^a` gives `H ↦ H + a + n/2`: **the new horizon, as a function of the new point, is a copy of the base circle rotated by `−e_t`** — an isometry for the arc metric *and* for the tree metric. The fibres of the horizon map are the
norm families (`≈ \binom nt/n` sets each), and the fibration of dimension `t+1` is the convolution of that of dimension `t` with the circle. Under the fold the horizon folds with the domain: `e_t(T^2) = e_t(T)^2`.

**The landscape `[P]`** (total-depth note §3⁵¹¹⁄₅₁₂). `D(T∪x) − D(T) = Σ_jv(x − x^*_j(T))`: the new circle sits in the `2`-adic plane of the `t−1` phantom points of `T`, and the depth gained is the total proximity of `x` to them; the energy gained, `Ω(T∪x) − Ω(T) = Σ_{y∈T}v(x+y)`, is the proximity to the antipodes of `T`.
Since `v(x − (−x)) = v(2)`, **no phantom can tell `x` from `−x` below depth `v(2)`: the landscape is a function on the folded circle `μ_{n/2}`.** That is how the next circle folds into the ultrametric of the current dimension — the new point is seen through one fold, and its last bit (the chirality of §29) is invisible to depth until `v(2)`.

**`[T]`** `experiments/ns1006ah_next_circle.py`, `n = 32`. `T = \{0,1,5,11\}` (`D = 3`, `Ω = 11`): over the `24` admissible `x`, `ΔD ∈ \{1,3,5\}` and `ΔΩ ∈ \{5,…,15\}`, both exactly `16`-periodic in `x`, `ΣΔD = 56 ≤ ΣΔΩ = 212`. The two equality sets `\{0,4,8,12\}` and `\{1,3,9,27\}` (the orbit of `1` under `⟨3⟩`), both with `D = Ω`:
**`ΔD = −16 = −v(2)` for every `x`** — a flat landscape: passing from the Pascal row `1,4,6,4,1` to the row `1,5,10,10,5,1` releases one full unit of `v(2)` whatever the new point is — while `ΔΩ ∈ \{4,8,12\}`, so the slack jumps from `0` to `20`–`28`. `[D]` Depth is stored in the Pascal row of the dimension and released when the dimension
changes; equality in (TD) is possible only on the rows `1,0,…,0,1` (§6⅞), and the next dimension always re-creates slack. The tiling picture: each dimension's circle is glued into the previous dimension's disc picture along the fold, and the certificate (the phantom) is the centre of the disc it must fall into.

## 31. One point after the fold: its fibre, norm, characteristic polynomial, determinant, and what each becomes at each place `[P]`

A point `x` over its site `y = x^2`. Everything the fold does is the arithmetic of the quadratic algebra `𝔽[x]/(x^2 − y)` at that site.

| notion | for the point `x` over `y = x^2` | what it is in the problem |
|---|---|---|
| fibre | `\{x, −x\}` — two sibling leaves | an antipodal pair; the deck transformation `x ↦ −x` is the twist `g = 1 + n/2` on odd vertices (§29) |
| characteristic polynomial of `x` on the site | `λ^2 − y`; trace `0`, determinant `−y` | the fibre's centre of gravity is the centre (`e_1 = 0`, `e_2 = −y`): a pair is invisible to odd records |
| norm of the locator | `N(X − x) = (X−x)(X+x) = X^2 − y` | the locator of the site, one level down |
| moment vector | `ε_x = ε'_y ⊗ (1, x)` | the site vector `(1,x)` lies on the cone `e_1^2 − y\,e_0^2 = 0`, whose two lines are the two lifts: one bit of chirality per singly occupied site |
| multiplication by `X − x` on `𝔽[Y] ⊕ X𝔽[Y]` | the matrix `\begin{pmatrix}−x & Y\\ 1 & −x\end{pmatrix}`, determinant `−(Y − y)` | its adjugate is multiplication by `−(X + x)`: **"multiply by the adjugate" is "multiply by the locator of the antipode"** |
| for a pair-free set `A` | `\det\begin{pmatrix}E_e & YE_o\\ E_o & E_e\end{pmatrix} = E_e^2 − YE_o^2 = (−1)^{|A|}F_{A^2}(Y)`; `\mathrm{Res}(E_e, E_o) = ±∏_{a<a'}(x_a + x_{a'}) ≠ 0` | Theorem 6's step; the Pell form `A^2 − yB^2`; coprimality of the even and odd parts is pair-freeness; its valuation is `Ω(A)` |
| discriminant of the fibre | `4y`; `v(x − (−x)) = v(2)` | the only ramified prime; depth cannot tell `x` from `−x` below `v(2)` (§30) |
| cost in the window | an unpaired point costs half a rung; a pair costs nothing and halves with the window | the charge `a = M\hat a + Σ2^iα_i` (§23) |
| horizon | the point contributes `a + n/2` to `H(T)`; a pair contributes `2a + n/2 ↦` the site's `y` with a half-turn | the horizon folds with the domain |

**At each place.** *At infinity:* the site algebra is `ℂ × ℂ`, the two lifts are antipodal on the circle, and the (Π) relations of §2 are relations between lifts of different sites. *At a split `p`:* `𝔽_p[x]/(x^2−y) ≅ 𝔽_p × 𝔽_p` — two sheets; a record `α = A + xB` vanishes on the sheet where `x ≡ −A/B` (Lemma F): **the point is predicted by
its site**, and an accident is a prediction that lands on the grid. *At `2`:* `𝔽_2[x]/(x^2 − y)` has the nilpotent `x − \sqrt y`; the fibre is a double point, `X − x ≡ X + x`, every element is `U^2 + xV^2` (§9), and what is a choice of sheet elsewhere is here a carry. *Over `ℚ(ζ_{n/2})`:* the form `A^2 − yB^2` is anisotropic — a site has
no isotropic vector until a split prime is chosen (frame §5). `[T]` The determinant identity and `∏(x_a+x_{a'}) ≠ 0` checked on `50` random pair-free sets mod `p` (inline check, this session).

## 32. Accidents, classified trigonometrically as far as it goes `[P]` / `[T]` / `[D]`

**No full classification exists** (listing the aliases of one prime is the lattice problem `(K2)`). What can be classified is the *type* of an accident, by what is left of the six-sine sum `D = Σ_i[\sin(t_i+d_i) + \sin(t_i−d_i)]` after its exact cancellations — the **residual**, a signed sum of `r` independent sines.

**`[P]` Exclusions.** A single sine `2\sin(πk/n) = |1−ζ^k|` has `2`-power norm, and so does any **product** of sines. Hence an accident (`𝔭 \mid D`, `D ≠ 0`, `p` odd) has a residual that is **not a product of sines**; in particular `r ≥ 3`, because `\sin A ± \sin B = 2\sin\frac{A±B}2\cos\frac{A∓B}2`. The same holds for any
trigonometric identity of the polygon: *what aliases is never a monomial in chord lengths* — chord lengths, their products and ratios (Ceva's form, the radius `ρ = \cos D/\cos(S−S_0)`, the Vandermonde) are blind to every odd prime. Aliasing needs a genuine **sum**.

**`[T]` What occurs** (`experiments/ns1006ai_accident_types.py`, `n = 32`, all `2 688` accidental concurrencies at `p = 3041, 3137, 17729, 30113, 32257, 156353`): **every one has the full residual `r = 6` — no pair of the six sines cancels exactly** — except `64` at `p = 32257` with `r = 5` (one sine vanishes identically; this is the prime with a
fourth chord). None has a surviving exact relation, although among all triples of disjoint non-parallel chords about `27\%` have exactly one (`r = 4`, not factorable) and `12\%` have `r = 5`. `[D]` Geometrically: an accidental concurrency is a triple of chords with **no right angle and no incidence at all** among its chords and the sides
they span — the opposite end from the exact triples, which have three. The absence of the intermediate types at these primes is the budget of §6³¹⁄₃₂: a shorter residual has a smaller norm (mean square `r/2` per twist), so it needs a smaller prime to alias; one expects `r = 4` accidents at `p ≲ 10^3` and none at the prize.

**In the sketch.** A chord misses a point `P` of the drawing by `δ = σ − w − \bar wc ≠ 0`; it passes through `P` mod `𝔭` iff `𝔭 \mid δ`. One drawing cannot show this: there are `n/2` Galois-twisted drawings, the product of the misses over all of them is a multiple of `p`, so in at least one twist the miss is large; and the tree sees only
the power of `2` in `δ`. Accidents live at a third place — a residue class on one of the `n/2` sheets above `p`, each carrying its own copy of the cross of axes in the plane over `𝔽_p`.

## 33. Accidents on the tree `[P]` / `[T]`

**Two trees.** (i) *The tree of primes.* The sheets above a split `p` are indexed by the odd `g`, i.e. by the **odd leaves** of the same binary tree (`ω^g` is a primitive root — an odd vertex of the polygon drawn in `𝔽_p`); the prime of `ℚ(ζ_{2^k})` below `𝔭_g` is the node `g \bmod 2^k`. By Lemma F an accident occupies **one root-to-leaf path**:
at every node exactly one of the two children carries it, and the branch taken is predicted by the level below (`ω ≡ −A/B`). Its address is `m−1` bits, one erased per fold. (ii) *The tree of the configuration.* An accident of `T` at the sheet `g` is an accident of the twisted set `T^{1/g}` at the base sheet, and a twist is a depth-preserving
automorphism of the vertex tree (§29): so an accident is a pair (configuration of leaves, tree automorphism from `\{±1\}×⟨3⟩`), and the accidents of one configuration are a subset of its twist orbit of size at most `\log_pN`.

**Where they sit `[T]`** (`n = 32`; the `2 304` accidental concurrencies at `p = 3041, 3137, 17729, 30113, 156353` against `20 000` random triples of disjoint non-parallel chords):

| | depth `v(\det)` of the concurrency determinant | odd endpoints among the six |
|---|---|---|
| accidents | **`3` (`1 920`) or `4` (`384`) — the two smallest values that occur** | `3` (`1 920`), `2` or `4` (`192` each) |
| all triples | `3, 4, 5, …, 32` (`22\%, 26\%, 13\%, 13\%, 8\%, …`) | `0`–`6`, binomially spread |

**Accidents sit at the top of the tree**: their determinant is as shallow as the tree allows, and their endpoints are split evenly between the even and the odd half. This is the budget `|N| = 2^{depth}·∏p^{sheets}` in its sharpest form — at these primes only the configurations that spend nothing at `2` have enough norm left for `p` — and it is the tree
counterpart of §32: no exact relation, full residual, minimal depth. `[D]` So the three places sort the configurations of the polygon cleanly: **deep in the tree ⇒ structured and alias-free; shallow and relation-free ⇒ the only place aliases can occur; exact ⇒ three right angles.** At the prize the same sorting says that the aliases of
the worst line, if any, are carried by configurations of minimal `2`-adic depth — the pair-free, parity-balanced, "generic" ones — which is the class (RESIDUE) is about.

## 34. How accidents fold: as numbers, not as configurations `[P]` / `[T]`

**`[P]`** Let `σ : ζ_n ↦ −ζ_n` generate `\mathrm{Gal}(ℚ(ζ_n)/ℚ(ζ_{n/2}))`. On a configuration it fixes the even vertices and sends each odd vertex to its antipode (`T ↦ T^σ`, the twist `g = 1+n/2`); on the primes it swaps the two sheets `𝔭, 𝔭'` over `𝔓`. For any record `α(T)`: `α(T)^σ = α(T^σ)`, so
> **`N_{rel}\,α(T) = α(T)·α(T^σ) = A^2 − yB^2`**, and `𝔭 \mid α(T) ⟺ 𝔭' \mid α(T^σ)`.
The fold of an accident is therefore the **pair `\{T, T^σ\}`** — the configuration and its odd-antipodal partner, carrying the accident on opposite sheets — with the product of the two records as the folded number; iterating, the bottom of the tower holds the whole twist orbit `\{T^g\}` and the integer `∏_gα(T^g)`, which `p` divides.
The folded *configuration* `T^2` plays no role: its record is a different element of the lower ring.

**`[T]`** (`n = 32`, the `1 472` accidental concurrencies at `p = 3041, 17729, 156353`): the squared configuration is concurrent mod `p` in **`0`** cases; `T` is accidental at the other sheet in `0` cases (Lemma F); `T^σ` is accidental at the other sheet in all cases and at the same sheet in none. On the exact side: the `3 136` mirror triple
points degenerate under the fold (the diameter becomes a point), and the `3 584` orthocentre triples fold to triples that are **not** concurrent — what folds is each relation (a right angle becomes a parallelism, §24), not the incidence.

`[D]` **So the fold treats the three kinds of vanishing differently.** Periodic structure folds as a configuration (a coset folds to a coset, the window halves: Theorem 6/9). Right-angle structure folds relation by relation, (Π) ↦ (N), and the incidence it produced is lost. An accident does not fold as a configuration at all: it folds only through the
norm, to a statement about an orbit of configurations one level down, and finally to `p \mid N(α) ∈ ℤ`. This is why the fold induction closes on the census, says nothing about aliases, and why `(K2)` is a statement at the *bottom* of the tower (a lattice at the folded conductor) and not along it.

## 35. The twist orbit on the horizon `[P]`

`H(T^g) = g·H(T)` (the correction `(1−g)\,t\,n/2` vanishes mod `n` because `1−g` is even): **the horizons of the twist orbit of `T` are the twist orbit of the single horizon point `ζ^{H(T)}`**, i.e. all roots of unity of the same order `n/2^{v}`, `v = v_2(H(T))` — one whole level of the horizon's tree. The map `g ↦ gH` has fibre
`\{g ≡ 1 \bmod n/2^v\} = \mathrm{Gal}(ℚ(ζ_n)/ℚ(ζ_{n/2^v}))`, so the orbit of `n/2` configurations covers its `n/2^{v+1}` horizon points `2^v`-to-one: **the orbit is wrapped `2^v` times around its horizon level — folded `v` times — and `v_2(H)`, the horizon depth, is an invariant of the orbit.** The mirror acts by `H ↦ −H`; the
fold by `H ↦ 2H`, raising the horizon depth by one; the product of the horizons over the orbit is `1` (the norm of a root of unity), as the product of the records is the integer `N(α)`. So an accident, which folds to its twist orbit and the integer `N(α)` (§34), projects onto the horizon as a single level of the tree, covered `2^{v}` times; the
horizon keeps the orbit's depth and forgets which member aliased. (Checked on random sets at `n = 32`.)

## 36. With and without the parallel postulate: the Klein model, and the tree as the other hyperbolic plane `[P]` / `[D]`

**The disc is a hyperbolic plane.** In the Beltrami–Klein model the chords of the circle are the geodesics, the vertices of the polygon are ideal points, and projective maps preserving the circle are the isometries. The three kinds of pencil of Theorem O are the three kinds of hyperbolic pencil:

| Euclidean / projective (parallel postulate: parallels meet on the horizon) | hyperbolic (no postulate) |
|---|---|
| chords through an interior point `P` | an *elliptic* pencil; the involution `x ↦ x'` is the **half-turn about `P`** |
| chords through an exterior point `P` | an *ultraparallel* pencil: all perpendicular to one geodesic, the polar of `P`; the involution is the **reflection in that geodesic** |
| a parallel class (a point of the horizon) | the ultraparallel pencil whose common perpendicular is a **diameter** — a mirror axis |
| chords through a vertex | a *parabolic* (asymptotic) pencil |
| the centre | the half-turn about the centre — the period |

So **Theorem O is a rigidity statement about the regular ideal `2^m`-gon:** *a hyperbolic half-turn or reflection maps at most six of its ideal vertices to ideal vertices, unless it is one of the polygon's own symmetries (the central half-turn, or the reflection in an axis).* The Euclidean and the hyperbolic readings have the same exceptional
cases, because the symmetry group of the ideal polygon is the same dihedral group; "beyond the circle" is the space of lines (pole ↔ polar, §3¾), and an exterior triple point is three geodesics with a common perpendicular. The parallel postulate only decides what one *calls* the exterior point; it does not change the problem.

**The tree is the hyperbolic plane at `2`, and there the statement is false.** The Bruhat–Tits tree is the `2`-adic analogue of the disc, with the same boundary. A "chord" `\{x,x'\}` is the tree geodesic between two leaves, through their meet; two such geodesics always share a node or a segment, and **through the root alone pass all `n^2/4`
chords joining the even half to the odd half** — no rigidity at all: in an ultrametric space every triangle is isosceles and concurrency is generic. The archimedean plane allows three chords through a point and the tree allows a quarter of all chords; an involution `σ ∈ \mathrm{PGL}_2(ℚ(ζ_n))` acts on both (an isometry of each
disc at infinity and of the tree), the orthocentre involutions are those with `2`-adic radius `0` (§3⅞), and the product formula is what reconciles the two counts. `[D]` In this language the open problem is not about parallels: it is the higher-rank version of the same rigidity — *how many ideal configurations a non-symmetric
isometry-like correspondence (a pencil of degree `r`, a line in `\mathrm{Gr}(2,N)`) can preserve* — and the two hyperbolic planes pull in opposite directions: rigid at infinity, floppy at `2`.

## 37. How the two hyperbolic planes fold together: one map `z ↦ z^2`, read at every place `[P]` (standard facts) / `[D]`

The fold is a single rational map of `ℙ^1`, and the polygon is its **backward orbit of the fixed point `1`**: `μ_{2^m} = \{z : z^{2^m} = 1\}` is the `m`-th preimage level, and *the binary tree of §29 is literally the tree of iterated preimages* (siblings = the two square roots; the fold = one step forward).

| place | the map `z ↦ z^2` there | what the preimage tree looks like |
|---|---|---|
| infinity (the disc) | a `2`-to-`1` branched cover of the disc, a hyperbolic **contraction** inside (Schwarz–Pick) and the angle-doubling, **expanding** map on the boundary; Julia set `=` the circle | the levels equidistribute to Haar measure on the circle: the polygon fills the boundary |
| `2` (the tree) | inseparable mod `2` (it *is* Frobenius); on the disc around `1`, `v(z^2−1) = \min(2v(z−1),\ v(2)+v(z−1))`: **depth doubles** until it reaches `v(2)`, then grows linearly; Julia set `=` the Gauss point | every level collapses to the single residue class of `1`; the levels converge to the root |
| a split `p` | separable, a `2`-to-`1` map of `𝔽_p^×`: the classical functional graph of squaring — cycles on the odd part of `𝔽_p^×`, with a complete binary tree of height `v_2(p−1)` hanging on every cyclic point | the polygon is the tree hanging on the fixed point `1`, truncated at depth `m`; for a Proth prime there are few cycles and tall trees (`p = 97 = 3·2^5+1`: cyclic points `\{1, 35, 61\}`, depths `0..5` with `3,3,6,12,24,48` points) |

So **the same tree is seen three times**: spread evenly around a circle (expanding side), crushed onto a point (the contracting, inseparable side), and hanging in the functional graph of squaring mod `p`. The two hyperbolic planes fold together because it is one map: on the archimedean plane it contracts the interior and expands the boundary,
on the `2`-adic plane it pushes everything toward the root, and the product formula is the statement that these two behaviours are the same height function seen at two places (the canonical height of `z^2` is the Weil height; its zeros are the preperiodic points, i.e. the roots of unity). `[D]` In this language the exact side of the prize
is a uniform *dynamical Manin–Mumford* statement for the squaring map on the backward orbit of `1` (equidistribution of small points — Bilu at infinity, its non-archimedean form at `2` — is the standard tool, and gives finiteness, not uniformity in `t`), and the alias side is a question about the functional graph of squaring at one prime.

## 38. Equidistribution of small points, made exact for `2`-power torsion `[P]` / `[T]`

**The orbit measure `[P]`.** The Galois orbit of `T = (ζ^{a_1},…,ζ^{a_t})` is `\{T^g : g` odd`\}`, and its Fourier coefficients on the torus are Ramanujan sums of `2`-power modulus, which take only three values:
> `\hat μ_T(c) = \frac2n Σ_{g\ \text{odd}} ζ^{g\,(c·a)} = +1` if `c·a ≡ 0`, `−1` if `c·a ≡ n/2`, `0` otherwise `(\mathrm{mod}\ n)`.
So the orbit measure is *exactly* Haar measure plus a signed sum over the lattice `Λ_T = \{c : c·a ≡ 0 \bmod n/2\}` — Bilu's equidistribution with the error term written out: the orbit is equidistributed to the scale of the shortest non-zero vector of `Λ_T`, and not at all beyond it.

**Small-relation lemma `[P]`.** *Let `ℓ` be defined over `ℚ`, `F_ℓ = Σq_μz^μ`. If `T` pierces `ℓ` then the whole orbit does, so `0 = ∫|F_ℓ|^2dμ_T = Σ_{(μ−ν)·a ≡ 0\,(n/2)} ± q_μq_ν`, whose `c = 0` part is `Σq_μ^2 > 0`. Hence `Λ_T` contains a non-zero vector of the difference set `N(F) − N(F)`* — for `a = 2`, a vector `c ∈ \{−2,…,2\}^t`,
`c ≠ 0`, with `c·a ≡ 0 \pmod{n/2}`. So **the piercing sets of a rational line lie on at most `5^t` explicit torsion cosets of codimension one, uniformly in `n`**; iterating on each coset produces the relation lattice of §22, and an isolated set is one whose `Λ_T` has `t` independent vectors in the box, which pins it to a sub-polygon of order
`≤ 2|\det| ≤ 2(2\sqrt t)^t`. For a line over `ℚ(ζ_{2^r})` the orbit is that of the twists `g ≡ 1 \bmod 2^r` and the modulus `n/2` becomes `n/2^{r+1}`. `[T]` `experiments/ns1006aj_equidistribution.py`: the orbit-average identity and the lemma hold on all `43 470` piercing sets sampled from the integer lines at `n = 64` (`0` without a small relation).

`[D]` **What the attempt gives.** The equidistribution method, run exactly, *is* the relation-lattice method: the "small points are equidistributed unless they lie on a coset" dichotomy becomes "`Λ_T` has a short vector", with the box given by the Newton polytope and no dependence on `n`. It reproduces finiteness at each `(t,a)` with the constant
`\exp(O(t^2))` of §22 and does not give uniformity in `t`: the box `\{−2..2\}^t` has `5^t` vectors, and nothing here prevents a different short vector for each of exponentially many sets. What it adds is an exact, checkable necessary condition for piercing a rational line — a short vector in one explicit lattice — which turns the search for
unknown families at the rung (§25) into a lattice enumeration rather than a search over sets.

## 39. Rigidity on the axis of the sketch, by trigonometry — from the horizon to the singularity `[P]` / `[T]`

Take the mirror axis of the sketch as the `x`-axis. A chord with midpoint direction `S` and half-width `D` meets it at **`ρ = \cos D/\cos S`**: `ρ = ∞` is the horizon (the chords parallel to the axis, `\cos S = 0`), `ρ = 0` the singularity (the diameters, `\cos D = 0`), `ρ = ±1` the two vertices on the axis (`D = ±S`).

**Proposition (axis rigidity).** *For chords that are not diameters, not parallel to the axis and not through its vertices: `\cos D_1\cos S_2 = \cos D_2\cos S_1` iff `(S_2, D_2) = (±S_1, ±D_1)` — the same chord or its mirror image. Hence every point of the axis other than the centre, the two vertices and infinity lies on the diameter and on **at most one**
mirror pair: between the horizon and the singularity the `(n−4)^2/4` mirror pairs cross the axis at pairwise distinct points.* Proof. Product-to-sum: `\cos(D_1+S_2) + \cos(D_1−S_2) − \cos(D_2+S_1) − \cos(D_2−S_1) = 0`, four cosines at multiples of `π/n`. `1, \cos(πk/n)`, `1 ≤ k < n/2`, are `ℚ`-independent, so the terms cancel in pairs.
*Left with left:* `2\cos D_1\cos S_2 = 0` — a diameter or a chord parallel to the axis. *Left with right:* either `D_1+S_2 ≡ ±(D_2+S_1)` and `D_1−S_2 ≡ ±(D_2−S_1)`, or `D_1+S_2 ≡ ±(D_2−S_1)` and `D_1−S_2 ≡ ±(D_2+S_1)`; adding and subtracting, the eight sign choices give exactly: `(S_2,D_2) = (S_1, ±D_1)` (the same chord), `(−S_1, ±D_1)`
(the mirror image), or `D_1 ≡ ±S_1` (the chord passes through a vertex of the axis). ∎ This proves directly the step of the census (§2) that used Theorem O ("no two pairs meet the axis at the same point"), and with the diameter it is the mirror case of Theorem O by pure trigonometry. `[T]` `experiments/ns1006ak_axis_rigidity.py`:
`36, 196, 900` distinct axis points `= (n−4)^2/4` at `n = 16, 32, 64`, one mirror pair each.

**The two places read the axis in opposite directions `[P]`, `[T]`.** `ρ` is a ratio of cyclotomic units times powers of `1−ζ`, so only the prime `2` divides it and the product formula reads
> **`Σ_g\log_2|ρ^g| = v(ρ) = v(2\cos D) − v(2\cos S)`** (checked for all `72, 392, 1 800` chords).
A point that is `2`-adically near the singularity (`v(ρ) > 0`) is, on average over the twisted drawings, archimedeanly **far** from the centre, and a point `2`-adically near the horizon is on average near the centre: going from the horizon to the singularity in the tree is going from the singularity to the horizon on the (averaged) circle. The
unit shell `v = 0`, where the orthocentres live, is where the two directions balance: `∏_g|ρ^g| = 1`.

## 40. Off the axis, by the same trigonometry `[P]` / `[T]`

**A line through the centre that is not an axis carries no coincidence at all `[P]`.** Let the line have direction `ψ`, a multiple of `π/n'` for some `2`-power `n' ≥ n`. Two chords cross it at the same point iff `\cos D_1\cos(S_2−ψ) = \cos D_2\cos(S_1−ψ)`; the four-cosine argument of §39, run in the `n'`-gon, gives: the same chord, or
`S_2 − ψ = −(S_1 − ψ)`, `D_2 = ±D_1` — the mirror image in the line, which is a chord of the `n`-gon only if `2ψ` is a multiple of `π/n`, i.e. only if the line **is** a mirror axis — or `D_1 = ±(S_1−ψ)`, a chord through the point `e^{iψ}`, which is not a vertex. So *on a line through the centre at a `2`-power-rational angle that is not
an axis, no two chords meet.* The mirror points of Theorem O exist because, and only where, the reflection in the line preserves the polygon.

**A general point: the third chord `[P]`** (§1–2, restated radially). `P = ρe^{iψ}` with `ψ` unknown: `\cos D_i = ρ\cos(S_i − ψ)`. Two chords determine `(ρ, ψ)`; eliminating both from three chords is the six-sine identity, whose only pairings off the axes are the three right angles: the altitudes. So off the axes every triple point is an
orthocentre `P = x_1+x_2+x_3`, and its position is again pure trigonometry:

> **`|P|^2 − 1 = −(2\cos A)(2\cos B)(2\cos C)`** (Euler's `OH^2 = R^2(1 − 8\cos A\cos B\cos C)`), `A, B, C` the angles of the triangle, multiples of `π/n`.

Hence **`P` is inside the circle iff the triangle is acute, on it iff right, outside iff obtuse**; going from the horizon toward the circle is letting one angle tend to `π/2`, and the centre is never reached (`8\cos A\cos B\cos C = 1` forces the equilateral triangle, which a `2^m`-gon does not contain). The power of the point is a *product* of
cosines: its norm is a power of `2`, so no odd prime ever moves an orthocentre onto the circle, and its `2`-adic depth is `Σ_iv(2\cos A_i) = Σ_i2^{v_2(k_i+n/2)}`, `k_i` the opposite arcs — deep exactly when the triangle is `2`-adically nearly right-angled. `[T]` `experiments/ns1006al_off_axis.py`: the identity on every triangle of the
`16`- and `32`-gon (error `< 10^{−14}`); the orthocentre triple points split as **`64` inside (acute) `+ 192` outside (obtuse) `= 256`** at `n = 16` and `896 + 2 688 = 3 584` at `n = 32`, exactly one to three.

`[D]` So the whole of the sketch is now trigonometric: on an axis, four cosines and the mirror; off the axes, six sines and the altitudes; the radial position is `\cos D/\cos S` on an axis and `1 − 8\cos A\cos B\cos C` off it, both monomials in cosines and therefore read identically by the circle and, through the product formula, by the tree.

## 41. The trigonometry of the signs: orientation = chirality + carry, and the second digit is linear `[P]` / `[T]`

**Orientation `[P]`.** Write a pair-free set as `T = \{a_i + ε_ih\}`, `h = n/2`, `a_i ∈ ℤ/h` distinct, `ε_i ∈ \{0,1\}` the chirality bit of §29. The chord or tangent `(i,j)` has the *unoriented* direction `c = a_i + a_j \bmod h` and the orientation
> **`σ_{ij} = (−1)^{\mathrm{carry}(a_i,a_j) + ε_i + ε_j}`**, `\mathrm{carry}(a,b) = [a+b ≥ h]`.
The carry is the `2`-cocycle of the non-split extension `0 → ℤ/2 → ℤ/n → ℤ/h → 0`; so **the sign pattern of a set is (the coboundary of its chirality cochain) + (the carry cocycle)**. A half-turn (Π) is a disagreement of orientations, an incidence (N) an agreement. `h_2(T) = 0` iff in every unoriented direction `c` the two orientations
occur equally often: `R_+(c) = R_−(c) = R(c)/2`.

**The digits.** *First digit:* `R(c)` even for all `c` — the characteristic-`2` shadow of §9, a condition on the `a_i` only. *Second digit:* `R_−(c) ≡ R(c)/2 \pmod 2`, i.e.
> **`Σ_{i\,:\,c−a_i∈A,\ c≠2a_i} ε_i ≡ R(c)/2 + \#\{\text{carrying pairs in class } c\} \pmod 2`, one equation per direction `c`:**
a **linear system over `𝔽_2` in the chirality bits**, with the carry cocycle as its right-hand side. Tangents drop out of the left side (`ε_i + ε_i = 0`): a tangent's orientation is decided by its carry alone.

**`[T]`** `experiments/ns1006am_signs.py`: for the four shadow classes of §9 (the only subsets of `ℤ/32` that pass the first digit) the system has rank `10` in `12` unknowns and is **inconsistent in all four cases** — no choice of chiralities balances the orientations even mod `4` (the best lift leaves `9` directions unbalanced, `‖h_2‖_1 = 22`). So
`h_2(T) ≠ 0` for every pair-free `T ⊂ μ_{64}` is now proved by **two digits of linear algebra**, without enumerating lifts: the first digit leaves four classes, the second kills them.

`[C]`/`[D]` *For every `m` and every `A ⊂ ℤ/2^{m−1}` passing the first digit, the second-digit system is inconsistent* — i.e. the carry cocycle, restricted to the directions of `A`, is never a coboundary of a chirality cochain compatible with the counts `R(c)/2`. This is the sign-level form of Schur-(K1) for `h_2`, and the same
structure (orientation = coboundary + carry; digit `k` = a system of degree `k−1` in the bits) holds for every record: the second digit of (TD) is linear in the chiralities, which is the precise sense of "carries ≤ pairs".

## 42. The obstruction found: the quarter-turn rectangle `[P]` / `[T]`

`[T]` `experiments/ns1006an_obstruction.py`: in all four shadow classes the smallest inconsistent sub-system of §41 has **two equations**, for the directions `c` and `c + h/2`, with the *same* left-hand side and different right-hand sides:
`c = a+b`: pairs `(a,b)`, `(a+\tfrac h2, b+\tfrac h2)`, one carry, rhs `0`; `c+\tfrac h2`: pairs `(a, b+\tfrac h2)`, `(b, a+\tfrac h2)`, no carry (mod `2`), rhs `1` — e.g. `\{1,4,17,20\}` with directions `5, 21`; `\{0,1,16,17\}` with `1, 17` (twice); `\{0,3,16,19\}` with `3, 19`.

**Quarter-turn lemma `[P]`.** Let `T` contain `x, y` and quarter-turn partners `x' = s\,i\,x`, `y' = s'\,i\,y` (`s, s' = ±1`; positions `a, b, a+h/2, b+h/2` — a rectangle of the folded polygon). The four chords they span have directions
> `xy + x'y' = xy\,(1 − ss')`, `xy' + x'y = i\,xy\,(s + s')`,
so their total is **`±2\,xy` or `±2i\,xy`, never `0`**: the chords `xy, x'y'` are perpendicular images of each other under the quarter-turn and cancel iff `ss' = 1`, the chords `xy', x'y` are parallel and cancel iff `ss' = −1`. The carry count is the same statement in exponents (`a+b` and `a+b+h` differ by one carry; `a + b + h/2`
occurs twice with equal carries). Hence **`h_2(T) = 0` requires, for every quarter-turn rectangle in `T`, further chords or tangents of `T` in the direction `±xy` or `±i\,xy` contributing `∓2`**; in the four shadow classes those directions have no other representative (`R = 2`), which is the inconsistency.

`[D]` The cohomological obstruction is therefore concrete: the carry cocycle evaluated on a rectangle `\{a, b, a+\tfrac h2, b+\tfrac h2\}` is the class of the quarter-turn `i` — the extension `ℤ/4 → ℤ/2` does not split — and the four chiralities cannot trivialise it. In the language of §2 it is a *mixed* configuration: one (Π) pair and one (N) pair
built on the same four points, which can never both cancel. `[C]` (second-digit lemma, to be tested at `h = 64`): every set passing the first digit contains a quarter-turn rectangle whose two directions are otherwise unoccupied, or an obstruction of the same type at a deeper quarter (`i` replaced by `ζ_8`, …).

## 43. The second digit at `h = 64`: every shadow is killed; the rectangle is only one of the obstructions `[T]` / `[X]` / `[C]`

`experiments/ns1006ao_second_digit_64.py` (`1.6` s). **Step 1.** The recursion applied twice lists all subsets of `ℤ/64` passing the first digit: since `F_{B_0}F_{B_1} = 0` forces one half to be `16`-periodic, `B_0 = P ∪ (P+16)`, one gets `G_{B_0} = q^{16}F_P(q^2)` and the other half `B_1 = 2C_0 ∪ (2C_1+1)` must satisfy `G_{C_0} = rG_{C_1}`,
`F_{C_0}F_{C_1} = r^7F_P` in `𝔽_2[ℤ/16]` — so `P` is determined by `(C_0, C_1)` and the search is over the `66 849` pairs of §9. Result: **`3 328` shadows in `52` translation classes**, of sizes `12` (`4` classes: the `h = 32` shadows doubled), `24` (`32`) and `28` (`16`); each re-verified (`G_B = 0`).

**Step 2.** The `𝔽_2`-linear second-digit system of §41 is **inconsistent for all `52` classes**. Hence, by two digits of linear algebra and no enumeration of lifts: **`h_2(T) ≠ 0` for every pair-free `T ⊂ μ_{128}`, of every size** — indeed `h_2(T) ≢ 0 \pmod 4`. (Completeness of Step 1 rests on the derivation above; the listed sets are verified.)

`[X]` **The conjectured form of the obstruction (§42) is too narrow.** A quarter-turn rectangle with both directions otherwise unoccupied occurs in only `4` of the `52` classes (the size-`12` ones). Smallest inconsistent sub-systems: two equations `c, c+h/2` with occupancy `R = 2` (size `12`) or **`R = 6`** (size `28`: the rectangle's
`±2` cannot be absorbed by the other two pairs either); **three equations** with occupancies `4, 8, 4` (`16` classes of size `24`), and **four equations** with occupancies `4,4,4,4` (`16` classes), neither closed under `c ↦ c + h/2`. `[C]` The statement that survives: *for every `m`, every set passing the first digit has an inconsistent
second-digit system* (`4/4` at `h = 32`, `52/52` at `h = 64`). The obstructions are cycles of directions on which the chirality bits cancel and the carry cocycle sums to `1`; the rectangle is the shortest such cycle, and the longer ones (`3` and `4` directions) are what a uniform proof has to describe.

## 44. The longer obstructions: closed chains of chords with the wrong winding parity `[P]` / `[T]`

**What a dependency is `[P]`.** In the second-digit system a chirality bit `ε_i` appears in the equation of a direction `c` once for every chord of `T` in that direction ending at `i` (tangents do not appear). A set `C` of directions is a dependency iff every point is the endpoint of an **even** number of the chords with direction in `C`:
the chords of `T` in those directions — *all* of them — form an **Eulerian graph, i.e. a union of closed chains of chords**. Summing the right-hand sides and using `Σ_{\text{edges}}(a+b) = Σ_{c∈C}R(c)\,\tilde c + h·\#\text{carries}` (`\tilde c ∈ [0,h)`):
> **the chain is an obstruction iff `\tfrac12\#\{\text{edges}\} + W` is odd, `W = \big(Σ_{\text{edges}}(a+b) − Σ_cR(c)\,\tilde c\big)/h`** — the number of times the running sum of the chords' midpoint directions wraps around the direction circle: a **winding number**.
So the second digit of `h_2` says: *every closed chain of chords of `T` that uses complete direction classes must have winding number of the parity of half its length.* (Compare the frame note's "winding, centre of mass".)

**The cycles found `[T]`** (§43; scratch print-out). *Two directions, `R = 2`:* the quarter-turn rectangle `x → y → x' → y' → x`, `4` edges, `W = 1`: `2 + 1` odd. *Two directions, `R = 6`:* three rectangles in the same two directions. *Three directions `(1, 20, 23)`, `R = 4, 8, 4`, `h = 64`:* the `16` chords form **one closed `16`-gon path**
`0–1–19–4–16–7–13–52–32–33–51–36–48–39–45–20–0`, every second side in the direction `20`, the others alternating between `1` and `23`; each of its `16` vertices is used twice; `9` sides carry: `8 + 9` odd. *Four directions `(1,3,19,49)`, `R = 4` each:* an Eulerian graph on `15` points (one of degree `4`), directions in two pairs differing by
a quarter of the direction circle (`3, 19` and `1, 49`); `9` carries: `8 + 9` odd. In every case the vertex set is a union of quarter-turn pairs `\{a, a+h/2\}` — the chains are invariant under the quarter-turn, which is why they close.

`[D]` **Meaning.** The rectangle is the shortest closed chain of chords invariant under the quarter-turn; the `16`-gon path is the same phenomenon with the chain closing only after going once around the quarter-turn orbit. The geometric content of the second digit is thus a **holonomy** statement of exactly the kind conjectured in the
reply of 2026-09-19: going around a closed chain of chords of `T`, the orientations (chiralities) cancel identically and what is left is the winding of the directions, which the carry cocycle counts mod `2`; `h_2(T) = 0` needs that winding to have a prescribed parity on *every* closed chain, and on every first-digit survivor at
`h = 32, 64` some chain violates it. `[C]` A uniform proof would show: *a set whose direction classes all have even size contains a quarter-turn-invariant closed chain with `\tfrac12\#\text{edges} + W` odd.*

## 45. The second digit as an Artin–Schreier equation; a proof of the obstruction where an odd term sits below `\mathrm{ord}\,F_A` `[P]` / `[T]` / `[C]`

**Reformulation `[P]`.** Write `x_i = s_iy_i`, `y_i = ζ^{a_i}` (`0 ≤ a_i < h`), `s_i = ±1`, `P_0 = Σy_i`, `N = Σ_{s_i=−1}y_i`. Since `Σx_i^2 = Σy_i^2` does not see the signs, `2h_2(T) = (P_0−2N)^2 + Σy_i^2` gives
> **`h_2(T) = h_2(T_0) − 2N(P_0 − N)`**, `T_0` the lift with all chiralities `0`.
Reducing mod `2` (`ℤ[ζ]/2 = 𝔽_2[q]/(q^h−1) = 𝔽_2[w]/w^h`, `N ↦ F_I` with `I ⊂ A` the set of negative chiralities): **`h_2(T) ≡ 0 \pmod 4` iff**
> **`F_I^2 + F_A\,F_I = K`, `K := \tfrac12h_2(T_0) \bmod 2`.**
The left side is `F_I(q^2) + F_A(q)F_I(q)` — Frobenius plus multiplication by `F_A`: an Artin–Schreier-type, `𝔽_2`-linear map. This is the system of §41 in closed form (its right-hand side `R(c)/2 + \mathrm{carry}(c)` is the coefficient of `K`), and the closed chains of §44 are the linear functionals vanishing on its image.

**Lemma `[P]`.** *In `𝔽_2[w]/w^h`, `F^2` has only even powers of `w` and `\mathrm{ord}(F_AF) ≥ f := \mathrm{ord}\,F_A`. Hence if `K` has a non-zero coefficient at an **odd** power `w^o` with `o < f`, the equation `F^2 + F_AF = K` has no solution `F` in the whole ring* — a fortiori none supported on `A`.

**`[T]`** (`experiments/ns1006ap_artin_schreier.py` and a scratch solver). For every first-digit survivor the equation is **unsolvable even in the full ring** (`4/4` at `h = 32`, `52/52` at `h = 64`), and the Lemma explains all the classes that are not doubled: `(f, o) = (10, 3)` for the four classes at `h = 32`; `(22, 11)` for the `32` classes of size
`24` and `(16, 3)` for the `16` of size `28` at `h = 64`. The remaining `4` classes at `h = 64` are `A = 2A'` with `A'` a survivor at `h = 32`; then `T ⊂ μ_{n/2}` is a pair-free lift of `A'` and the statement is the previous level's: induction on `m`.

`[C]` **What remains for every `m`:** *a set `A ⊂ ℤ/2^k` that passes the first digit and is not contained in a coset of `2ℤ/2^k` has an odd power of `w` in `\tfrac12h_2(T_0) \bmod 2` below `\mathrm{ord}_wF_A`.* Given this, `h_2(T) ≢ 0 \pmod 4` for every pair-free `T ⊂ μ_{2^m}`, by the Lemma and induction — Schur-(K1) for `λ = (2)`, with a depth
bound. The closed-chain statement of §44 is a consequence (an unsolvable linear system has a functional witnessing it), so it is not the statement to prove; this one is, and it is about two explicit invariants of `A`: the order of `F_A` and the odd part of one second-digit polynomial.

## 46. Two spheres: the circle as an equator `[P]` (standard) / `[D]`

**The projective sphere (the horizon is the equator).** The plane with its line at infinity is `ℝℙ^2`, and the circle is a conic in it: inside is the disc (the hyperbolic plane of §36), and **outside is a Möbius band — which *is* the Möbius band of chords of §3³¹⁄₃₂**, a chord corresponding to its pole. The core of the band is the set of diameters, whose
poles are the points at infinity: *the horizon is the core circle of the second dimension.* On the double cover `S^2` the circle becomes two latitudes, the disc two polar caps, the chords the equatorial belt (de Sitter space: the space of lines of the hyperbolic plane), and the horizon the equator; the antipodal map of this sphere is the
twist of the Möbius band.

**The Riemann sphere (singularity and horizon are the poles).** On `ℙ^1(ℂ)` the circle is the equator, the centre `0` the north pole and `∞` the south pole. The fold `z ↦ z^2` has exactly two critical points, **the singularity and the horizon**; it doubles the equator and fixes both poles. The inversion `P ↦ 1/\bar P` (the axis duality `J` of §3⅞)
is the reflection in the equator and exchanges the hemispheres. **Latitude is the radius**: `\log|P|` at infinity, `v(P)` at `2` (north pole `+∞`, south pole `−∞`, the equator the unit shell) — and by §39 the two latitudes run in opposite directions on average over the twists. Blowing up the poles gives two more circles: the tangent directions at
`0` are the directions of the **diameters**, the tangent directions at `∞` are the **parallel classes**; the polygon marks `n` points on each, the fold doubles all three circles, and `J` exchanges the two polar ones — the pencil of diameters with the perpendicular parallel class, as found. A chord is a circle through the south pole, so *every
chord passes through the horizon point*, and a pencil through `P` is the pencil of circles through `P` and `∞`: the centre (`P = 0`, the two poles: the meridians) and the horizon (`P → ∞`, a double point: circles tangent there) are its two degenerations.

`[D]` In this picture Theorem O says: the meridians (diameters) and the circles tangent to one another at the south pole (a parallel class) are the only pencils of circles through the south pole that meet the equatorial polygon in more than three vertex pairs; orthocentre pencils pass through a point of `2`-adic latitude `0`, mirror pencils through any
latitude on a meridian of symmetry.

## 47. The fold on the two spheres together: Graeffe at infinity, Frobenius at `2` `[P]` / `[T]`

**One map on every dimension `[P]`.** `\mathrm{Sym}^t(ℙ^1) = ℙ^t` (a `t`-set is its locator), the circle sits in `ℙ^2` as the conic of double points (`σ^2 = 4c`: the tangents), and the fold acts on all of them compatibly as `\mathrm{Sym}^t(z ↦ z^2)`. On locators this is the classical **Graeffe root-squaring step**:
> `E_{T^2}(X^2) = ±E_T(X)\,E_T(−X)` — *multiply by the locator of the antipodes* (§31).
On the Riemann sphere (`t = 1`) it fixes the two poles, its critical points. On the projective sphere (`t = 2`) it is `(σ, c) ↦ (σ^2 − 2c,\ c^2)`, i.e. `(S, D) ↦ (2S, 2D)` on the Möbius band of chords: `4`-to-`1`, **sending the core (the diameters, the horizon) onto the boundary (the tangents, the circle)** and the boundary to itself. It acts on
*lines* (the belt), not on *points* (the caps): the image of a pencil is not a pencil, which is why incidences do not fold (§34) while periods do.

**The same integer map at the two places `[P]`, `[T]`.** *At infinity* it doubles every angle: expanding on `\mathrm{Sym}^t(S^1)`, the torus where all the torsion lives. *At `2`* it is **Frobenius**: `E_T(X)E_T(−X) ≡ E_T(X)^2 \pmod 2`, so
> **`e_j(T^2) ≡ e_j(T)^2 \pmod 2`, and the depth of every record doubles under the fold as long as it stays below `v(2)`** (`1 814/1 814` records of random pair-free sets at `n = 32`; the other `29` reach `v(2)`).
So the fold is one map that *spreads* at the archimedean place and *squares* at the `2`-adic place, and the product formula ties the two rates: for a record with no odd primes, `Σ_g\log_2|e_j| = v(e_j)`, and both sides double. Roots of unity are exactly the points where both local heights vanish (on the unit torus at infinity, integral at `2`),
so the height cannot separate anything here; what connects the places is this **equality of doubling rates**, and what breaks it is (i) reaching `v(2)` — the carries, the second digit, §41–45 — and (ii) the odd primes — the aliases, which the fold carries only through the norm (§34).

`[D]` **What it explains.** Periodic structure survives the fold at both places (a coset is a fixed fibre of Graeffe and a Frobenius-fixed residue). Depth is a quantity that the fold can only double, never create below `v(2)`: a record deep after `k` folds was already non-unit before — which is the mechanism behind the total-depth law's
"depth is stored in the Pascal row" (§30). And the horizon maps onto the circle: the core of dimension two becomes the boundary, the tangents, which are the lower dimension — the precise sense in which each dimension folds into the horizon of the one below.

## 48. The fold at `v(2)`: the Graeffe carry term, and the carry chain as the binary digits of the sums `[P]` / `[T]`

**Exactly `[P]`.** From `E_{T^2}(X^2) = ±E_T(X)E_T(−X)`:
> **`e_j(T^2) = e_j(T)^2 + 2\,C_j(T)`, `C_j = Σ_{i<j}(−1)^{i+j}e_i(T)\,e_{2j−i}(T)`** (for `j = 1`: `p_2 = e_1^2 − 2e_2`).
So `v(e_j(T^2)) = \min\big(2v(e_j),\ v(2) + v(C_j)\big)` when the two differ, and **at a tie a further cancellation is possible — that is the carry**: the square of the record meets twice a cross-term of its neighbours `e_{j∓1}, e_{j∓2}, …`. Below `v(2)` the fold is Frobenius (§47); at `v(2)` it is Frobenius plus this one explicit bilinear term.
`[T]` `experiments/ns1006aq_fold_carries.py` (`ℤ[ζ_{64}]`, `1 648` records of random pair-free sets): the identity always; the square wins in `1 647` cases, and the single tie produced extra depth. Generic records never reach the carry; the structured ones (deep records, §6⅞) live at it.

**On the chirality side `[P]`.** Write the full exponent of a point as `A_i = a_i + ε_ih` (its binary digits are its path in the tree). The sign of the chord `(i,j)` relative to its unoriented direction is the **top binary digit of the integer sum `A_i + A_j`** — chirality bits plus the carry into that position (§41). The fold deletes the top digit of
every `A_i`: the old chirality is erased, the old top position-digit becomes the new chirality, and the carry cocycle moves down one bit. So the tower of second-digit conditions, one per fold, reads **the binary digits of the pairwise sums from the top down**, and the carries that link consecutive levels are the ripple carries of ordinary
addition — the frame note's remark that the shift operator is the ripple-carry adder, now at the level of signs.

`[D]` The two descriptions are the same carry. In `e_j(T^2) = e_j^2 + 2C_j` the factor `2` is `(1−ζ)^{h}` up to a unit, i.e. one full turn of the carry chain; `C_j` collects the pairs of records that the squaring map mixes, as `\mathrm{carry}(a,b)` collects the pairs of points whose sum overflows. What the fold does at `v(2)` is therefore:
*square, and add one overflow.* The open second-digit statements — "carries `≤` pairs" in (TD), the odd term of `K` below `\mathrm{ord}\,F_A` in §45 — are statements that this overflow cannot cancel the square except on periodic sets.

## 49. Binary and ternary: positions and chiralities, the twisted group ring, and what the fold does to each `[P]` / `[D]`

**Binary = positions.** A point is its exponent `A_i`, a binary string: a path in the rooted binary tree (§29). Multiplying points adds exponents, and the carries of that addition are the carry cocycle. Precisely, `ℤ[ζ_{2h}]` is the **group ring of `ℤ/h` twisted by the carry**: in the power basis `ζ^a·ζ^b = (−1)^{\mathrm{carry}(a,b)}ζ^{(a+b) \bmod h}`.
Every sign in this note — the orientation of a chord (§41), the `−1` of a half-turn (Π), the carrying pairs of §44 — is a value of this one cocycle.

**Ternary = sets.** A pair-free set assigns to each of the `h` sites (antipodal pairs) one of three states: empty, the lift `+`, the lift `−`. Equivalently **`T ↔ P_T = Σ_{x∈T}x = e_1(T)`, an element of `ℤ[ζ]` with balanced-ternary coefficients `s ∈ \{0,±1\}^h`** in the power basis; with pairs allowed there is a fourth state, invisible to `e_1`. Adding
two such vectors gives digits in `\{−2,…,2\}` — the box of short vectors of §38 — and a digit `±2` is not reduced by a ternary carry but by the `2`-adic one (`2 = \text{unit}·(1−ζ)^h`): this is the decomposition `P = P_0 − 2N` of §45. The `3` is everywhere the same `3`: three states of a site, three directions at a node of the tree
(`ℙ^1(𝔽_2)`; the rooted binary tree *is* the unrooted `3`-regular tree), three non-trivial sign twists of two roots (§20), and the census `3^{n/2M}` of the ternary lines of `PRIZE_GRAPH` — one free ternary digit per coset-site.

**Records in this language.** `e_1 = P_T` is the ternary vector itself; `p_2 = Σx_i^2` forgets the signs; `h_2 = (P_T^2 + p_2)/2` is computed in the twisted group ring, so the coefficient of a direction `c` in `P_T^2` is `Σ s_is_j(−1)^{\mathrm{carry}}` — *chiralities times carry*, §41's `σ_{ij}`.

**The fold: ternary → binary → ternary.** Squaring sends `P_T = Σs_iζ^{a_i}` to `p_2 = Σζ^{2a_i}`: **the signs are squared away — a ternary vector becomes the binary vector of its support** (one bit of chirality erased per point: the Landauer bit of §6⁶³⁄₆₄). Regrouping the sites of the folded polygon (`y` and `−y = ζ^{h}y`) the occupancies
`(\mathrm{occ}(y), \mathrm{occ}(−y))` become a new digit `\mathrm{occ}(y) − \mathrm{occ}(−y) ∈ \{0,±1\}`, with the state "both" again invisible: ternary once more, the old top position-bit now playing the chirality (§48). So the tower is an alternation *ternary (a set at level `k`) → binary (its support) → ternary (a set at level `k+1`)*, the binary
tree carrying the positions and the carry cocycle converting position-bits into signs at each step.

## 50. What the carries are, and how they fold into the horizon `[P]` / `[D]`

**One carry, three appearances.** (i) *Positions:* `\mathrm{carry}(a,b) = [a+b ≥ h]`, the overflow of adding two exponents — the `2`-cocycle of `ℤ/2 → ℤ/n → ℤ/h`, the sign in `ζ^aζ^b` (§49). (ii) *Digits:* a coefficient `2` is `h` units of depth, `2 = \text{unit}·(1−ζ)^h`; by Kummer–Legendre the number of carries in adding integers is a
`2`-adic valuation, `\#\text{carries}(A_1+⋯+A_t) = Σs_2(A_i) − s_2(ΣA_i) = v_2\big((ΣA_i)!/∏A_i!\big)`. (iii) *Records under the fold:* `e_j(T^2) = e_j^2 + 2C_j` (§48). They are the same thing: an overflow in the exponents is a sign, a sign turns a `1+1` that would cancel into a `2`, and a `2` is a full turn of depth.

**Every record is a cloud of horizons `[P]`.** The horizon of a set `S` is the point `∏_{x∈S}x = ζ^{Σ_{i∈S}A_i}` of the horizon circle (§30, up to the half-turn `(−1)^{|S|}`). Hence
> **`e_k(T) = Σ_{S⊂T,\ |S|=k}\ \mathrm{horizon}(S)`, `h_k(T) = Σ_{\text{multisets}}\mathrm{horizon}(S)`:** *the `k`-th record is the centre of gravity of the horizons of the `k`-subsets.*
A record vanishes iff that cloud balances on the horizon circle; its depth is how nearly it balances `2`-adically. For `k = 2` the horizon of a pair is its **oriented direction** `A_i + A_j \bmod n`: the chords and tangents of §9 *are* the `2`-horizons.

**How the carries fold into the horizon.** The horizon of `S` is computed by adding the exponents with all their carries; the fold acts on the horizon circle by `H ↦ 2H`, deleting the top binary digit. So:
- the cloud **after one fold** — the unoriented directions, the counts `R(c)` — is the *first digit*: it depends only on the positions mod `h`, no carry and no chirality enters (the characteristic-`2` shadow, digit locality);
- the **top digit of each cloud point** — its sheet over the folded horizon — is `Σ_{i∈S}ε_i + \text{(carry into the top position)}`: the *second digit*, chiralities plus carries (§41);
- each further fold peels the next digit, whose carry is the ripple from the digits below (§48).
**The carries are the fibre coordinates of the fold on the horizon circle**: what the fold forgets about each sub-horizon is exactly one carry-plus-chirality bit, and the tower of digits of a record is the tower of sheets of its horizon cloud.

`[D]` **Relation to the problem.** (K1)/(TD): a record of a pair-free set cannot vanish — the cloud of `k`-horizons cannot balance — and its depth is bounded by the energy; digit by digit this says the sheets of the cloud cannot be arranged to cancel, the arrangement being constrained because all `\binom tk` sheets are determined by only `t`
chirality bits and one fixed cocycle (§41, §45). The census: on a periodic set the cloud is a union of full fibres of the fold and balances identically at every level — the only way, conjecturally, to balance it (and the mirror pairs the cloud with its conjugate). Aliases: the cloud balances modulo one prime of one sheet of the *other*
tree (§33), with no relation to these carries. So the carries are the entire content of the `2`-adic side of the prize: **the prize's exact statements say that the horizon clouds of an unsymmetric set never balance, and the carries are the digits in which that failure has to be read.**

## 51. The second digit of `h_2`, proved for every `m`: two interlaced polygons and the product of their centres of gravity `[P]` / `[T]`

**The mechanism, geometrically.** Colour the vertices of the `n`-gon alternately: the **even** vertices form an inscribed `n/2`-gon, the **odd** vertices the same polygon turned by one step. Split `T = X ⊔ X'` accordingly. A chord or tangent inside one colour has an *even* direction (`x x' = ζ^{\text{even}}`), a chord joining the two colours an *odd* one.
Even and odd directions cannot cancel each other: `ℤ[ζ] = ℤ[η] ⊕ ζ\,ℤ[η]` (`η = ζ^2`) — the fold `z ↦ z^2` makes the ring a `ℤ/2`-graded module over the ring one level down. So the cross chords must cancel among themselves, and their sum is a **product**:
> **odd part of `h_2(T)` = odd part of `e_2(T)` = `Σ_{x∈X,\,y∈X'}xy = \big(Σ_Xx\big)\big(Σ_{X'}y\big)`** — the product of the two centres of gravity.
A product vanishes only if a factor does, and the centre of gravity of a pair-free set never vanishes (a vanishing sum of `2`-power roots of unity is a union of antipodal pairs). If `T` has one colour only, turn it by one step into `μ_{n/2}` (a unit factor) and repeat; a pair-free set with `≥ 2` points shows both colours at some level (at `μ_2` a pair-free set is a point).

**Theorem `[P]`.** *For every `m` and every pair-free `T ⊂ μ_{2^m}` with `|T| ≥ 2`: `e_2(T) ≠ 0` and `h_2(T) ≠ 0`. Quantitatively, at the first level `n'` where both colours occur, with `g = n'/4`, `B_0, B_1 ⊂ ℤ/g` the two colour classes and `u = \mathrm{ord}_wF_{B_0}`, `s = \mathrm{ord}_wF_{B_1}` (both `≤ g−1`):*
> **`v_π(\text{odd part}) = u + s ≤ 2g − 2 < 2g = v_π(4)`**, `π = 1−η`; hence **`h_2(T), e_2(T) ≢ 0 \pmod 4`**, indeed `∉ π^{u+s+1}ℤ[ζ]`.
*Proof.* `U = Σ_{B_0}±η^b` reduces mod `2` to `F_{B_0} ≠ 0` (distinct exponents mod `g`: this is where pair-free is used, and the signs — the chiralities — are invisible), so `v_π(U) = u < g = v_π(2)`; likewise `V`. The ideal `π^kℤ[ζ]` is graded, so `h_2 ∈ π^kℤ[ζ]` forces `UV ∈ π^kℤ[η]`. ∎

**In ternary (§49).** A pair-free set is a balanced-ternary word `x ∈ \{−1,0,1\}^h`; its reduction mod `2` is the *unbalanced* (binary) word of its support. The proof reads: *split the word into its even and odd letters; each half is a non-zero binary word whatever the signs; the cross term is the product of the two halves; a product of two numbers that are non-zero mod `2` is non-zero mod `4`.*
The balanced digits (chiralities) play no role — which is why §41–45 found the second-digit system inconsistent for **every** choice of signs.

**This closes the conjecture of §45**, and explains its numbers: the odd powers of `w` in `K` are the odd directions, `K_{\text{odd}} = q\,M(q^2)` with `M = UV/2 \bmod 2`, so `o = 2(u+s−g)+1`, and `f = \min(2\,\mathrm{ord}(U+V), 2s+1) > o` because `\max(u,s) < g`. `(f,o) = (10,3), (22,11), (16,3)` of §45 are `u+s−g = 1, 5, 1`. The first-digit condition `G_{B_0} = qG_{B_1}` is not needed.
**Corollary `[P]`.** With `e_1`, `e_t` and the mirror law `e_{t−j} = e_t\bar e_j` (§3³¹⁄₃₂): **`(K1)` holds for every pair-free `T` with `|T| ≤ 5`, every `m`** (previously `|T| ≤ 4`), and for `j ∈ \{1, 2, t−2, t−1\}` for every `|T|`.

**`[T]`** `experiments/ns1006ar_parity_grading.py` (`17` s): the identity and `v(UV) = 2(u+s)` on all `3 200` two-coloured pair-free sets of `μ_{16}` and on `38 452` random ones in `μ_{32}, μ_{64}`; on the `4·2^{11}` lifts of the first-digit survivors of §9 the bound `v_ζ ≤ 2(u+s)+1 = 35` is **attained** (`v_ζ(2) = 32`, `v_ζ(4) = 64`).

**What it does not do.** For `e_k`, `k ≥ 3`, the odd part is `Σ_{i\,\text{odd}}η^{(i−1)/2}e_{k−i}(X)e_i(Y)` — a sum of products, not a product; at `k = 3`: `e_2(X)e_1(Y) + η\,e_3(Y)` and `e_3(X) + η\,e_1(X)e_2(Y)` must both vanish, and nothing here forbids it. The grading reduces `(K1)` to statements about *two* polynomials one level down
(`E_X(z)` and the even/odd parts of `E_Y`), the second of which no longer has its roots on the circle; this is the same wall as (BF). Degree `2` is special because its only mixed term is `(1,1)`.

## 52. How far single graded products reach: not far `[T]` / `[X]`

**The fold as FFT `[P]`.** One fold is one butterfly of the radix-`2` FFT (`α = A(η) + ζB(η)`, `A = (α+τα)/2`, `ζB = (α−τα)/2`, `τ: ζ ↦ −ζ`); `j` folds give the `ℤ/2^j`-grading `ℤ[ζ] = ⊕_rζ^rℤ[η_J]`, `J = 2^j`, whose components are the Fourier coefficients over `\mathrm{Gal}(ℚ(ζ)/ℚ(η_J)) ≅ ℤ/J` (class `r` turned by `rs/J`). Parity of the degree and sign of the point
are Fourier-dual bits (bit reversal): sign = top bit of the exponent, parity = bottom bit, the fold shifts the exponent left, the inverse fold shifts right and chooses a free sign. For codes: even syndromes descend (`p_{2j}(T) = p_j(T^2)`), odd syndromes are the new checks of the level; pair-free = the part of an error pattern that is new at this level.

**Test `[T]`** `experiments/ns1006as_graded_products.py` (`5` min). `RESOLVED(T,k)`: `k ∈ \{0,1,2,t−2,t−1,t\}`, or for some `J` some graded component of `e_k(T)` is a *single* product `∏_re_{k_r}(X_r)` with all factors resolved. Every resolved case re-checked exactly (`e_k ≠ 0`). Coverage for `3 ≤ k ≤ t−3`:
`μ_{16}` (all sets): `k=3`: `384/1536`, `k = 4, 5`: `0`. `μ_{32}` (3000 random): `20\%, 9\%, 3\%, <1\%` for `k = 3,4,5,6`, `0` from `k = 8`. `μ_{64}`: `16\%, 9\%, 6\%, 4\%, 2\%` for `k = 3..7`, `≈0` from `k = 9`. Smallest unresolved: `\{0,…,5\}`, `k = 3`.
`[X]` **Single products do not reach `(K1)`**: they resolve sets concentrated on few colour classes (the caterpillars of the total-depth note) and nothing dense. Beyond degree `2` the components are genuine sums, and what is needed is an inequality on a sum of products one level down — (BF). The degree-`2` theorem of §51 stands by itself.

## 53. How to draw it: four panels `[D]` (numbers from §11, §25; curves between labelled points schematic)

`notes/fig_rung_curves.svg` (`experiments/ns1006at_draw_rung.py`). **A** bits against the rung `a` on an octave axis: the budget is a horizontal line, the alias average a cliff at `4096 | 4097` (`+199.5 → −56.5`), the exact census a staircase with steps at the powers of two; `δ^*` is where the staircase first passes under the budget (`129.97` at `8192`, `124.5` at `8193`).
**B** bits × window: the staircase is the hyperbola `\text{bits}·M = n` read at `M = 2^k` — each fold halves the circle and doubles the window; the budget cuts it next to the corner `M = 2^{13}` (`128` vs `126.857`), which is why the margin is thin. **C** the set on the circle, two colours (§51), its chords coloured by direction parity, and its fold on the
`n/2`-gon below. **D** the same sets as points of the cube `\{−1,0,1\}^h` in the lattice `ℤ[ζ] ≅ ℤ^h` (centre = empty set, reduction mod `2` = support, `|T|` = number of non-zero letters), and a line `u + γw` crossing classes: Step B asks how many it can meet (`< 6.84`). Also recorded here: the uncertainty-principle reading — Donoho–Stark
(`|supp||\widehat{supp}| ≥ n`, equality on cosets = fibres of the fold) **is** the sign/parity bit duality of §52; `(K1)` is the additive (Tao-type) principle `|supp| + |\widehat{supp}| ≥ n+1` restored by excluding the fibres (pair-free) `[C]`. PV / folded RS: their folding is along a rotation of large order with `E` inert (rotation = Frobenius);
the prize is over split primes, the opposite regime, and folding by `−1` is the FRI butterfly (2-interleaved RS), where pair-free errors are exactly those the fold does not help with `[D]`.

## 54. The spin ladder: how the fold links parity and digit, and the equation of an accident read upward from the horizon `[P]` / `[T]` / `[D]`

**Spin is literal `[P]`.** `ℤ[ζ] = ℤ[Z]/(Z^h+1)`: multiplication by `α` is the operator `α(Z)`, `Z` the shift on a ring of `h` sites with **antiperiodic** boundary (`Z^h = −1`): once around the `h`-gon is a sign — the `n`-gon is the double cover, a word is a spinor on the folded circle. Its plane waves have *odd* momenta `g`; over a split prime
they are the `h` sheets `ζ ↦ ω^g`, and `α(Z)` has eigenvalues `α(ω^g)`, determinant `N(α)`. **An accident is a zero mode mod `p` of an operator that is invertible over `ℚ`**; the number of accident sheets is the nullity.

**One fold = one qubit `[P]`.** In the basis even sites ⊕ odd sites, `α = A(η) + ζB(η)` acts as `A·1 + B·X_η`, `X_η = \begin{pmatrix}0&η\\1&0\end{pmatrix}`, `X_η^2 = η`: the *sublattice (parity) qubit*, with a twisted Pauli `X` whose square is not `1` but the shift one level down (that is the carry: `X_k^2 = X_{k−1}`, …, `X_1 = −1`; the `m−1` qubits are
not a tensor product in position space, they are in momentum space). Its two eigenvalues are `A ± \sqrt η\,B`: **the spin `s_k` is the sign of the square root chosen at the `k`-th inverse fold = bit `k−1` of the sheet index `g`.** So *parity of position at fold `k`* and *digit `k` of the momentum* are conjugate — the bit reversal of §52 — and the sheet `g = 1 + Σ_{k≥2}s_k2^{k−1}` is a configuration of `m−1` spins, a leaf of the tree of `2`-power roots of unity in `𝔽_p`.

**The ladder `[P]`.** `α_m = α`, `α_{k−1} = A_k^2 − ηB_k^2 = α_k·τ_kα_k ∈ ℤ[ζ_{2^{k−1}}]`, down to `α_1 = N(α) ∈ ℤ` — the horizon, the only level at which the accident is a statement about ordinary integers: `p \mid N(α)`. Read upward, with `x_k = ω_k^{g \bmod 2^k}`:
> **`x_k ≡ −A_k(x_{k−1})/B_k(x_{k−1}) \pmod p` (polarised node: the spins below determine the next spin), or `A_k(x_{k−1}) ≡ B_k(x_{k−1}) ≡ 0` (free node: both spins are accidents).**
An accident is a consistent path from `p \mid N(α)` up the tree; each inverse fold asks which of the two factors `α_k(±x_k)` carries the `p`. This is Lemma F (§6¹⁵⁄₁₆) applied at every level, and "accidents fold as numbers" (§35) read backwards: the sheet index is computed digit by digit, like a Hensel lift, from the horizon.

**`[T]`** `experiments/ns1006au_spin_ladder.py` (`3` s): all `25 930` pair-free sets of sizes `2..5` in `μ_{32}` containing `1`, records `e_1..e_{t−1}`, `p ∈ \{97,193,257,449,641\}`. The ladder started from `p \mid N` reproduces the accident sheets exactly in every case; **`v_p(N(α)) =` number of accident sheets** throughout (`(1,1)` or `(2,2)`); single-sheet accidents are
`82\%` (`p = 97`) to `100\%` (`p = 641`); free nodes `2400, 624, 144, 80, 0` — at `p = 257` every double accident is on a pair of sheets with ratio `−1` or `h−1` (an order-`2` Galois symmetry: the record lies in a subfield, §14), at the smaller primes there are also coincidences at rate `≈ 1/p^2`. Totals `15648, 6656, 6368, 3200, 1504` sheets against the
thermal `16355, 8220, 6173, 3533, 2475`. The mirror law holds as a spin statement: `e_k(T)` has an accident on `g` iff `e_{t−k}(T)` has one on `−g`. (Spin configurations are exactly equidistributed — a tautology here, the family of sets is Galois-closed.)

`[D]` **Classification in these words.** An accident is (i) a number at the horizon, `p \mid N(α)`, (ii) a path of polarised nodes — the generic case, one sheet, all spins forced — and (iii) free nodes, each costing another factor `p` in `N(α)`, which at large `p` occur only where a symmetry of `T` makes the two eigenvalues of a qubit equal. The budget `p^{\#\text{sheets}} ≤ |N(α)| ≤ ‖α‖_2^{h}`
counts free nodes. What the ladder does **not** give is which `α` admit a path at all: that is the membership of a short vector in the ideal lattice `𝔭_g` — `(K2)` — and is untouched.

**Overflow `[P]`/`[T]`.** The energy of `α` is archimedean and global: `\log|N(α)| = Σ_g\log|α^g|`, doubling in `\log` at every fold down the ladder; an accident on one sheet is that total reaching the quantum `\log p` at the horizon: `|N(α)| = p·(\text{cofactor})`. **No overflow below the quantum**: `|N(α)| < p` ⇒ no accident on any sheet.
It cannot be localised to a sheet — embeddings and sheets are both torsors under the same Galois group, with no canonical identification; only the total is shared (product formula). Scratch run on the `99 150` records of the table above (`\log_2|N| ≤ 24`): `0` accidents among the `7 104` records with `\log_2|N| < 8` for every `p ≥ 257`, and above the quantum the rate is
the thermal `h/p` within sampling (`p = 1153`: `0.0163`, `0.0127` vs `0.0139`), independent of the energy. At the prize `h\log_2‖α‖ ≫ \log_2p` for every non-trivial record, so the quantum forbids nothing there: overflow is always affordable, and only its *rate* (average) or the lattice statement `(K2)` (worst case) constrains it.

## 55. The two ends of the tower: dimension `0` and dimension `∞` `[P]` (standard facts) / `[D]`

**Dimension `0`** (`μ_2`, `ℤ`). The fixed point of the fold. One archimedean place, one spin (`±1`), no chords; a pair-free set is a point. It is where an accident is an integer statement (`p \mid N(α)`, §54) and where the `2`-adic observer stands: mod `π` every vertex is `1`, a set is seen only through `|T|`, and `e_k(T) ≡ \binom tk`: Pascal's triangle mod `2` (Sierpiński), with
Kummer's carries of `k + (t−k)` as depths. The census at the rung (`\binom{128}{62}`, §25) is a dimension-`0` number.
**Dimension `∞`** (`μ_{2^∞}`). (i) The inverse limit of the folds is the `2`-adic **solenoid**, locally *circle × `ℤ_2`*: the archimedean circle with the ultrametric as its fibre; its dual is `ℤ[1/2]` (frequencies with all octave subdivisions). On it the fold is **invertible** — the erased sign is kept in the fibre coordinate; the doubling map has entropy `\log 2` per fold.
(ii) `v(1−ζ_{2^k}) = 2^{1−k} → 0`: the value group becomes `ℤ[1/2]`, the completed field `ℚ_2(ζ_{2^∞})^\wedge` is perfectoid with tilt `𝔽_2((w^{1/2^∞}))` — the limit of the rings `𝔽_2[w]/w^h` in which every first digit of this note lives, and there Frobenius (= the fold) is bijective. (iii) Galois group `ℤ_2^× = \{±1\} × \overline{⟨3⟩}`: the mirror and the
cubing of §29, now a line. (iv) **No prime is split at infinity**: `p` splits only up to level `v_2(p−1)`, the height of the tree of `2`-power roots in `𝔽_p`; above it `p` is inert, the residue field is `𝔽_{p^{2^j}}`, an accident costs `2^j` conditions and the rate falls like `p^{−2^j}`. At infinity there are no accidents: only exact statements over `\barℚ` survive —
Theorem O and §51 ("for every `m`") are theorems at dimension `∞`.
`[D]` The prize sits between the ends: `m = 20`, `p` split. Dimension `0` supplies the counts (binomials, the staircase), dimension `∞` the geometry (torsion cosets, chords), and the split prime is the finite height at which the two are compared; accidents are the finite-height effect.

## 56. Lacunary = pullback, and a sweep of the radius to capacity at a small prime `[P]` / `[T]` / `[D]`

**Framing `[P]`/`[D]`.** A locator is *lacunary* iff `T` is a **pullback** through the covering `z ↦ z^M` (`L_T ∈ 𝔽[Y^M]`, a window `a < M` sees nothing, `2^{n/M}` choices — the staircase of §53); a pair-free set is a partial **section** of the (connected, spin) double cover and by `(K1)` its locator has no gap at all. Every set splits level by level as
`L_T(Y) = L_{sat}(Y^2)L_{pf}(Y)`. Dimension in the sense of the domain: `d+1` words ⇒ `d+1` syndrome vectors of `𝔽_p^a` dependent, rate `≈ p^{−(a−d)}`: list (`d=0`), PG/CA/MCA (`d=1`), interleaving (`d → ∞`, capacity).

**Sweep `[T]`** `experiments/ns1006av_radius_sweep.py` (`1` s): `n = 16`, `k = 8`, `p = 97`, `t = 1..7` (`a = 7..1`; capacity at `t = 8`). Random lines (150 per rung), all `28` monomial lines, and the number of antipodal pairs in each piercing polygon (`|T^2| = t −` pairs).

| `t` | `a` | random: mean `#T` (series §10) | mean bad `γ` | monomial max: bad `γ`, `#T` | pairs per piercer: all sets / random / best monomial | pair-free share there |
|---|---|---|---|---|---|---|
| `≤3` | `≥5` | `0 (0)` | `0` | `0, 0` | — | — |
| `4` | `4` | `0 (0.00)` | `0` | `4, 4` on `(e_0,e_4)` | `0.40` / — / **`2.00`** | `0` |
| `5` | `3` | `0.44 (0.46)` | `0.44` | `4, 48` | `0.67` / `0.71` / **`2.00`** | `0` |
| `6` | `2` | `83.2 (81.7)` | `54.8` | `80, 112` | `1.00` / `1.00` / `1.14` | `0.14` |
| `7` | `1` | `11324 (11440)` | `97` (all of `𝔽_p`) | `97, 11440` | `1.40` / `1.40` / `1.40` | `0.09` |

**Reading.** (i) *Exact phase* (`a ≥ 4`): random lines carry nothing; the only piercers are on structured lines and **every one is a pullback** — at `t = 4` the four squares' preimages `\{x,−x,y,−y\}` (two full fibres), at `t = 5` the same plus one defect point (`48` sets, still `4` values of `γ`: the defect does not create new `γ`). Folded, these polygons **halve** (`|T^2| = 2`): they are polygons of the circle below.
(ii) *Alias phase* (`a ≤ 3`): the geometric series takes over exactly (`0.44/0.46`, `83.2/81.7`, `11324/11440`), the piercers of random lines have the pair statistics of *all* sets (`0.71/0.67`, `1.00/1.00`): **aliases do not see the fold**; their polygons fold to polygons of nearly full size. (iii) At `a = 1` every `γ` is bad: the line is dissolved — the
`d ≥ a` end of the dimension ladder. So toward capacity the picture passes from *few rigid pullback polygons that halve under the fold* to *a gas of generic polygons that do not*, and the crossover rung is where `\binom nt ≈ p^{a−1}`. At the prize the same two populations are separated by the octave band of §11.

## 57. The tiling at the root of the tower, drawn `[P]` / `[D]`

`notes/fig_root_tiling.svg` (`experiments/ns1006aw_draw_root.py`). **A** the preimage tree of `1` under `z ↦ z^2` drawn planar (leaf order = bit-reversed exponent), root `1` — the fixed point, the singularity — at the centre, `μ_{16}` on the outer circle; the two colours of the edges are the two square roots, i.e. the sign chosen by each inverse fold (the spins of §54). FRI walks inward
along this tree: after all folds a word is one value at the root. **B** level `2`, where the lattice is still drawable: `ℤ[i]`, tiled by the powers of `π = 1+i`. Multiplication by `π` turns the square grid by `45°` and doubles the tile: `(π) ⊃ (2) ⊃ (2π) ⊃ …` are the `2`-adic balls around `0`, and the residue `ℤ[i]/π = 𝔽_2` is the checkerboard colour `a+b` — the parity colouring of §51 at this level.
One step of the ultrametric (index `2`) is one eighth-turn and a factor `\sqrt2` of the archimedean metric: the two metrics in one picture; `μ_4` sits in one colour class at mutual distances `π` or `2`. At level `k` the same picture lives in dimension `2^{k−1}` with `π = 1−ζ`, a rotation-scaling by `|1−ζ^g|` in each of the `2^{k−2}` planes, total volume factor `2`.
**C** a split prime at this level, `5 = (2+i)(2−i)`: the two ideal lattices are tilted square lattices of index `5`, mirror images of each other (the two sheets `i ↦ 3, 2`), meeting in `5ℤ[i]` (a free spin, cost `p^2`). An accident is a record landing on a coloured point; `(K2)` asks how short such a vector can be. `[D]` The "final lattice" after all folds is `ℤ` with the integer `N(α)` (§54);
the last level with geometry is this one, and everything above it is the same picture with more planes.

**Animated version of panel B.** `notes/fig_fold_zoom.svg` (`experiments/ns1006ay_zoom_fold.py`, SMIL, opens in a browser): an endless fall into `0 ∈ ℤ[i]`. All levels `π^kℤ[i]`, `k ∈ ℤ`, are drawn with dot size and line width `∝ \sqrt2^{\,k}` and colour by the parity of `k`; this picture is *exactly* invariant under `z ↦ π^2z = 2iz`, so turning `90°` while zooming by `2` loops seamlessly
(two folds per loop; static frames at `t = 0` and `t = 1` agree to `0.3\%` RMSE, and the frame at `t = ½` is the same picture with the two colours exchanged — one fold). Red: the polygon `μ_4` carried by each fold onto the circle of radius `\sqrt2^{\,k}`. The centre is the only point in every lattice: the singularity.

## 58. Frozen and free spins: why the split prime is the worst case for accidents `[P]` / `[T]`

**Mechanism `[P]`.** Frobenius at `p` acts on the sheets by `g ↦ pg`. If `p ≡ 1 \pmod{2^v}` exactly, it fixes the `v−1` lowest spins of `g` (**frozen**: the corresponding square roots already lie in `𝔽_p`) and moves the top `m−v` spins in orbits of size `f = \mathrm{ord}(p \bmod n)` (**free**: conjugate over `𝔽_p`, they can only vanish together). For one qubit `A + B\,X_η`:
if `\sqrt η ∈ 𝔽_p` the two eigenvalues `A ± \sqrt ηB` are separate `𝔽_p`-numbers and **one can vanish alone** (`−A/B ≡ \sqrt η`: the level below "computes the square root" — one condition, rate `1/p`); if `\sqrt η ∉ 𝔽_p` they are conjugate and vanish only together (`A ≡ B ≡ 0`: two conditions). A prime above `p` has residue field `𝔽_{p^f}`: **accident primes per record `≈ (h/f)\,p^{−f}`**.
The smooth-domain requirement `μ_n ⊂ 𝔽_p^×` (needed for the FFT) *is* `f = 1`: every spin frozen, every sheet separately killable — the accident rate `h/p` is the maximum over all primes of that size, and it is the price of FFT-friendliness. The prime `p` knows nothing of the tree except which spins are frozen; that is all the "relation" between the large prime and the `2`-power domain.

**`[T]`** `experiments/ns1006ax_frozen_spins.py` (`47` s), the `99 150` records of §54, accident primes `= \deg\gcd(α(X), X^{16}+1 \bmod p)/f`:

| `p` | `p \bmod 32` | `f` | frozen / free spins | found | `(h/f)p^{−f}·\#` |
|---|---|---|---|---|---|
| `97`, `193` | `1` | `1` | `4 / 0` | `15648`, `6656` | `16355`, `8220` |
| `17`, `113` | `17` | `2` | `3 / 1` | `2592`, `240` | `2745`, `62` |
| `31`, `223` | `31` | `2` | `0 / 4` (moved together) | `1616`, `32` | `825`, `16` |
| `7`, `23` | `7, 23` | `4` | `0 / 4` | `176`, `80` | `165`, `1.4` |
| `3`, `5` | `3, 5` | `8` | `0/4`, `1/3` | `252`, `0` | `30`, `0.5` |

The order of magnitude follows `p^{−f}` (compare `p = 97, 113, 23`: `15648, 240, 80`); at `p ≡ 17` every accident is the pair of sheets `\{g, g+16\}` — the top spin is free at every accident. The **excess** over the generic prediction (`113`, `31`, `23`, `3`) comes from symmetric records (`10\%` of the records have a non-trivial stabiliser up to a root of unity: sizes `2, 4, 8, 16` for `9328, 1048, 68, 2` records),
which lie in a smaller tower where `p` has smaller residue degree (§14). `[X]` A refined prediction `Σ(h/f)p^{−|⟨p,S⟩|/|S|}` overshoots (`4232, 298, 2378, 238, 607, 86, 132, 17`): "fixed up to a root of unity" is not "a unit times a subfield element" — the twist (the parity of the exponent of the root of unity) matters; not resolved here.

## 59. The alternation ternary → binary → ternary as a normal form: octave types, Pascal/Lucas, and what it is good for `[P]` / `[T]` / `[D]`

**Normal form `[P]`.** For any `T ⊂ μ_n` let `W_m` be its pair-free part (ternary letters) and `π^{−1}(S)` the rest (full fibres; `S ⊂ μ_{n/2}` a set — binary); repeat on `S`. Then, uniquely,
> **`L_T(Y) = L_{W_m}(Y)\,L_{W_{m−1}}(Y^2)\,L_{W_{m−2}}(Y^4)⋯`, `W_j ⊂ μ_{2^j}` pair-free, `t = Σ_j|W_j|\,2^{m−j}`** (supports at successive levels disjoint).
Every locator is a product of pair-free locators in lacunary variables, one per octave; the **octave type** `(|W_m|, |W_{m−1}|, …)` is a mixed binary expansion of `t`. By `(K1)` each factor has no gap, so the gap structure of `L_T` is read off the type. "Periodic plus defect" (§25) = type concentrated at octave `m − \log_2M` plus small entries above it.
**Pascal/Lucas `[P]`.** Counting by type is `(1+x)^n = (1+2x+x^2)^{n/2}`: per fibre, empty / one of two ternary letters / the pair (which becomes a point `y = x^2` below). Mod `2` the ternary letters disappear (`2x ≡ 0`): `(1+x)^{2} ≡ 1+x^2`, i.e. **Lucas' theorem is the fold** — the sign flips act freely on everything that is not a full fibre, so mod `2` only pullbacks are counted,
digit by digit; Kummer's carries are the depths. The records obey the same triangle with weights, `e_k(T ∪ x) = e_k(T) + x\,e_{k−1}(T)`, and reduce to it at dimension `0` (§55).
**`[T]`** `experiments/ns1006az_octave_types.py`: the size identity on all `8008` six-subsets of `ℤ/16`; in the sweep of §56 the piercers of the extremal structured line have types `(0,0,1,0,0)` (`t = 4`: the four cosets of `μ_4`, `L = Y^4 − c`) and `(1,0,1,0,0)` (`t = 5`: coset + one defect, `48` sets), while piercers of random lines have the type distribution of all sets (`(3,1,0,0,0)`, `(5,0,…)`, … in the same proportions).
**As an algorithm `[D]`.** (i) The factor `L_S(Y^M)` acts on the syndrome sequence separately on each residue class of the index mod `M`: the periodic part of an error is a common locator for `M` interleaved syndrome streams — RS on `μ_n` bundled along the cosets of `μ_M` is an `M`-interleaved (folded) RS code on `μ_{n/M}`, and a periodic set is a set of *symbol* errors of it. So the structured census is the list-decoding
behaviour of the coset-folded code; for generic error values interleaved decoding finds `S` when `a ≥ |S| = t/M` — "bits × window" again. (ii) Decoding octave by octave (strip the lowest octave by interleaved decoding, then treat the pair-free defects above it) is the fold used as a decoder, the inverse of FRI's direction. `[X]` It is a re-encoding of the same problem: it cannot beat the worst-case radius
(the adversary makes the `M` error streams proportional), and the constraint that makes pair-free errors special after one fold — the two folded error values at `y` are in ratio `±\sqrt y`, the sign being the ternary letter — is information-equivalent to the original word. What it does give is the right bookkeeping for Step B: classes on a line indexed by octave type.

## 60. "The origin of one dimension is the horizon of the one below", and what a Riemann hypothesis means in this picture `[P]` (standard facts, cited from memory) / `[D]`

**The gluing `[P]`.** A chain of spheres, the `0` of each glued to the `∞` of the next, is the **apartment of the Bruhat–Tits tree** of `PGL_2` over the `2`-adic field: every vertex is a `ℙ^1(𝔽_2) = \{0, 1, ∞\}` (valence `3`; §20), `0` and `∞` are the two neighbours along the axis, `1` is where a branch leaves. Multiplication by the uniformiser translates the axis by one step — the animation of §57 is this translation.
The local zeta integral is the **geometric series over the chain**, `∫_{ℤ_2}|x|^s d^×x = Σ_{k≥0}2^{−ks} = (1−2^{−s})^{−1}` (one term per shell = octave), and the inversion `J` (§3⅞), which exchanges the two ends, is the functional equation `s ↔ 1−s` (Tate: Fourier transform exchanges `|x|` and `|x|^{−1}`). The fixed locus of `J` is the unit circle — the horizon — and the critical line is its Mellin image.
**What RH says here `[D]`.** "All zeros lie on the fixed locus of the inversion": every cancellation is the one forced by the symmetry, none is accidental; equivalently square-root cancellation — the primes are as independent of the additive/archimedean structure as the functional equation allows.
**Three statements of this type that do live in our setting `[P]`.** (i) *The locator is a zeta function that satisfies its RH by construction*: `L_T` is self-inversive (the mirror law `e_{t−j} = e_t\bar e_j` is its functional equation) with all zeros on the unit circle — the shape of Weil's numerator `P(T/\sqrt q)`. The converse rigidity is **Kronecker's theorem** (an algebraic integer with all conjugates on the closed unit disc is `0` or a root of unity):
rigidity read from the horizon, and the engine of the budget (§6³¹⁄₃₂) and of §54's quantum. (ii) *Accidents are thermal*: for a fixed variety, Deligne's theorem gives `\#X(𝔽_p) = p^{d} + O(B\,p^{d−1/2})` — the measured rate `1/p` with square-root fluctuations. At the prize the complexity `B` exceeds `\sqrt p` by an astronomical factor, so this proves nothing there (the same regime statement as "the quantum forbids nothing", §54).
(iii) *At infinity the tower is rigid at `2`*: the main conjecture of Iwasawa theory (Mazur–Wiles, Wiles) is the RH of the tower — zeros of the `2`-adic `L`-function = eigenvalues of `γ` (a topological generator of `1+4ℤ_2`, our `⟨3⟩`-type twist) on the class-group module `X_∞`; for `ℚ(ζ_{2^∞})` Weber's theorem (the class number of `ℚ(ζ_{2^m})` is odd) gives `X_∞ = 0`, `λ = μ = 0`: **no accidents at the prime `2`, at any height.** That matches this note:
every `2`-adic statement has been exact (carries, digits), every accident lives at `p`, and above the height `v_2(p−1)` accidents die like `p^{−2^j}` (§55, §58).
`[X]`/`[D]` **Why this does not prove anything about `δ^*`.** RH-type theorems are averages over primes for a fixed object, or fixed complexity with `p → ∞`. The prize fixes one prime and lets an adversary choose the object, with complexity `≫ p`: worst case over a lattice (`(K2)`, Step B) — geometry of numbers, not `L`-functions. The interpretation explains why rigidity plus thermal accidents is the expected picture; the finding of §14 (no route from RH / Bost–Connes / `p`-adic `L`-functions) stands.

## 61. The "cosmological prime" = the place at infinity: where `π`, `e`, `γ`, `\sqrt2` enter the accounting, and what they cannot do `[P]` / `[T]` / `[X]`

**Identification `[P]`.** The prime whose constants are `π` and `e` is the archimedean place: its "ring of integers" is the Gaussian `e^{−πx^2}` (self-dual under Fourier transform), its local factor `π^{−s/2}Γ(s/2)`; `\sqrt2 = |1+i|_∞` is the size *at infinity* of the uniformiser *at `2`* (product formula `|π|_∞^2·|π|_2 = 1`, the `45°`-and-`\sqrt2` step of §57). It enters this problem in three exact ways.
**(i) The margin at the rung is a Gaussian constant `[T]`** (`experiments/ns1006ba_prime_at_infinity.py`). `\log_2\binom{128}{64} = 128 − \tfrac12\log_2(64π) − 0.003`: de Moivre–Laplace. So margin `= 126.857 − [128 − \tfrac12\log_2(64π) − 0.089 + 0.433] = 2.342` bits, and **the Gaussian deficit `\tfrac12\log_2(64π) = 3.826` bits is larger than the margin: with `2^{128}` in place of the central binomial the rung would be unsafe by `1.48` bits.**
The safety of `a^* = 8193` rests on `\sqrt{64π} ≈ 14.2` — the central limit theorem on the folded circle `μ_{128}` — against the census factor `1.35`, the `0.089` (`62` vs `64`) and the `1.143` bits by which `\log_2p` falls short of `256`.
**(ii) The product formula is the exact ledger of accidents over all primes `[P]`/`[T]`.** `Σ_g\ln|α^g| = \ln N(α) = v_2(N)\ln2 + Σ_pv_p(N)\ln p`, and (§54) `v_p(N) =` number of accident sheets at a split `p`: *archimedean energy = `2`-adic depth + Σ over all primes of (accident sheets) × `\ln p`*. Checked to `5·10^{−13}` on `300` records of `μ_{32}`.
**(iii) The typical energy contains Euler's `γ` `[T]`.** For `|T| = 64` in `μ_{256}`, over all embeddings: mean `\ln|e_1|^2 = 3.589` against `\ln t − γ = 3.582` (random phases: `3.576`) — `γ` is `−E\ln|\text{Gaussian}|^2`. For `k = 2,3,4`: `5.94, 7.64, 8.95` on roots of unity, `5.97, 7.72, 9.12` on independent random phases, asymptotic `k(\ln t−γ) − 2\ln k!` `= 5.78, 7.16, 7.97` (valid for `k ≪ \sqrt t`); `\ln\binom tk` is far above all of them
(`7.6, 10.6, 13.4`): the norm of a record is much smaller than the term count suggests. (The small deficit of roots of unity against random phases, growing with `k`, is not analysed.)
`[X]` **What it cannot do.** These are totals and averages. Which records are accidents *at a given prime `p`* is decided by the residue `ω \bmod p` — information at the place `p`, tied to the places `2` and `∞` only through the single linear constraint (ii). No archimedean constant, inserted in the budget, singles out the accidents of one prime; that would amount to factoring norms, or to `(K2)`.
What (i) does say for the proof: the rung is decided by an exact count *at the scale of the Gaussian correction*, so Step B needs the constant (`6.84` classes), not an order of magnitude.

## 62. The prime as a deformation parameter: certificates = exact part + a compound-Poisson geometric series of aliases `[P]` / `[T]` / `[X]`

**Exact expectation `[P]`.** For fixed `T` the map `(u,w) ↦ (L_Tu, L_Tw) ∈ (𝔽_p^a)^2` is onto, and `T` pierces the line (without containing it) iff `L_Tw ≠ 0` and `L_Tu ∈ 𝔽_pL_Tw`. Hence for a uniform line
> **`P(T\text{ pierces}) = (p^a−1)/p^{2a−1}`, `E\,\#\{T\} = \binom nt\,p^{1−a}(1−p^{−a})`** — the binomial (dimension `0`) divided by the window deformed by the prime; `p → ∞` removes it and leaves the exact, `p`-independent part (dimension `∞`), which is `0` for a random line.
`[X]` §10's `(p−1)/(p^a−1)` is this without the case `L_Tu = 0` (`γ = 0`) and is low by the factor `1−1/p`.
**`[T]`** `experiments/ns1006bb_alias_poisson.py` (`26` s, `4000` random lines each, `n = 16`, `k = 8`): mean `\#T` `= 82.60 ± 0.18` against `82.55` (§10's form: `81.71`, off by `4.8σ`); `0.4677 ± 0.0135` vs `0.4642`; `41.34` vs `41.49`; `17.87` vs `17.84`; `0.1165` vs `0.1173`.
**The distribution is compound Poisson — a geometric series over the rungs below `[T]`/`[D]`.** `\mathrm{Var}/\mathrm{mean}` of `\#T` is `1.56, 1.60, 1.26, 1.13` (`p = 97, 97, 193, 449`), not `1`: a smaller set `R`, `|R| = t−j`, that pierces at rung `a+j` (rate `≈ \binom n{t−j}p^{1−a−j}`) drags all its `\binom{n−t+j}{j}` supersets **with the same `γ`**. The cluster model `1 + Σ_jλ_jm_j(m_j−1)/λ` gives
`1.65, 1.73, 1.34, 1.14`. The number of **bad `γ`** — what `ε_{mca}` counts — is plain Poisson in the sparse regime (`\mathrm{Var}/\mathrm{mean} = 0.957, 0.995, 0.952`; histogram at `p = 193`: `3560/414/26` against `3557/417/24.5`) and sub-Poisson once the `γ`'s fill the field. So in distribution over lines the identification is complete: **cores are Poisson with a mean that is a geometric series in `1/p` over the rungs, each core
contributes one `γ` and a binomial cluster of sets.**
`[X]`/`[D]` **What this does and does not settle.** It is the whole story for a *typical* line, and at the rung it says aliases are absent (`≈ 2^{−10^6}`). The prize is about the *adversarial* line. There the alias mechanism is replaced by linear algebra: a line has `2N` coordinates and each certificate through a *far* set costs `a` independent conditions, so a designed line carries exactly `⌊(2N−2)/a⌋` of them and no more
(`A3` of `ns1006a`, previous session) — at rate `½` this is the hyperbola `n/a` of §53 (`≈ 127` at the rung, nothing against a budget of `2^{126.9}`). Everything above that is a family whose conditions are **dependent** — pullbacks plus defects (§56, §59) — and its size is Step B. So "exact part + deformation by `p`" identifies the accidents on average and in law; the worst case is a rank statement about dependent families, where `p` no longer appears at all.

## 63. "The archimedean prime is the coprime": the place at infinity as the residue `−1`, tested `[P]` / `[T]` / `[X]`

**Dictionary `[P]`** (Artin reciprocity for `ℚ(ζ_n)`). A prime `q ∤ n` acts on sheets and embeddings only through its residue `q \bmod n ∈ (ℤ/n)^×` — the residues *coprime* to `n`; the non-coprime residues are the tree (exponent `e = 2^kg`: `k` = depth, the `2`-adic coordinate; `g` = unit part, the Galois/angular coordinate). The real place acts as **`−1`** (complex conjugation, the mirror):
the place at infinity is "a prime `≡ −1 \pmod n`" — `f = 2` (`ℂ/ℝ`), `h/2` places, Frobenius = the mirror, all spins moved together (§58's rows `p = 31, 223`). It has no size of its own; its size is the observer's resolution: an *archimedean accident at resolution `ε`* is `|α^g|^2 < ε\,E|α|^2`, of Gaussian probability `ε = q^{−2}`, the same `(h/f)q^{−f}` law.
**`[T]`** `experiments/ns1006bc_archimedean_as_prime.py` (`25` s), the `99 150` records of `μ_{32}` (`E|e_k|^2/\binom tk = 1.000` exactly over this Galois-closed family); `6 218` records (`6.3\%`) are mirror-symmetric up to a root of unity.
(a) *The archimedean place is more rigid than a prime of the same size.* Pairs (record, complex place) below resolution `q^{−2}`: `q = 31`: `1056` (`320` generic + `736` mirror; Gaussian prediction for generic `774`); `q = 97`: `128` (all mirror; prediction `79`); `q = 223`: **`0`** (prediction `15`; the prime `223` has `32` accidents); `q = 1153`: `0`. Below `ε ≈ 10^{−4}` nothing: an integer combination of few roots of unity cannot be small
(product formula + integrality, Kronecker's side of §60) — there is a **floor** at infinity, none at a finite prime.
(b) *Who carries the accidents.* Share of accident primes lying on mirror-symmetric records (baseline `0.063`):

| `p` | `p \bmod 32` | mirror share | enrichment |
|---|---|---|---|
| `31`, `223` | `−1` | `0.901`, `1.000` | `×14.4`, `×15.9` |
| `17`, `113` | `17` | `0.068`, `0.000` | `×1.1`, `×0` |
| `97`, `193`, `257` | `1` (split) | `0.035`, `0.019`, `0.020` | `×0.6`, `×0.3`, `×0.3` |

`[X]` **So "accidents are divisible by the cosmological prime" is true exactly in the archimedean Frobenius class and false at the prize primes.** At primes `≡ −1` (and at infinity itself) accidents and near-vanishings concentrate on the records fixed by the mirror — there the record lives in the real subfield, where such a prime splits completely (§14's discount, seen from the prime's side).
At split primes (`p ≡ 1`, the prize case) mirror-symmetric records are *under*-represented (their norms are smaller — many are below the quantum of §54), and accidents are generic: thermal, with no archimedean signature. For the adversarial line the mirror is one class among the classes on a line (the reflection family, discount exactly `2`), while the census itself consists of pullbacks — sets "divisible" by a power of the **domain prime `2`** in the exponent (lacunary locators, §56, §59), not by `−1`.

## 64. The quantum framing continued: syndromes as spin states, certificates as eigenstates, three spectral regimes `[P]` / `[T]` / `[D]`

**Dictionary `[P]`** (classical facts in other words; `p > N`). The syndrome space `𝔽^N` is `\mathrm{Sym}^{N−1}(𝔽^2)`, a spin `j = (N−1)/2`; a tone `(1, x, …, x^{N−1})` is a **spin coherent state** (the moment curve is the orbit of the highest-weight vector). A word within distance `t` of the code is a state of **symmetric (Waring) rank `≤ t` with all its terms on the domain**; unique decoding is Sylvester's theorem on binary forms.
The locator is the **apolar form** (kernel of the catalecticant = Hankel window), and its Majorana stars are the error positions, on the equator (§46). A line `(u,w)` is a state of *(qubit) ⊗ (spin `j`)*: **`T` pierces it iff the filter `L_T` leaves a product state (Schmidt rank `2 → 1`), and `γ` is the direction of the qubit that remains**; rank `0` is correlated agreement; `d+1` words are a qudit.
For an FRI fold the line is *(even part, odd part)*: the line qubit **is** the parity qubit of §54 and `γ` the verifier's measurement direction.
**Certificates are eigenstates `[P]`.** `T` pierces at `γ` iff `(H_u + γH_w)\,c_T = 0`, `H_s` the `a × (t+1)` Hankel window: `γ` is a generalised eigenvalue, the locator an eigenvector, *with the side condition that the eigenvector splits over `μ_n`*. Three regimes:
> **point spectrum** `t+1 ≤ a` (unique decoding): `\ker H_γ ≠ 0` for at most `t+1` values of `γ` (common zeros of minors of degree `t+1`) — hence `≤ t+1` bad `γ` on any line not inside a `W_T`; **spectral curve** `t+1 = a+1` (`N = 2t`): one candidate `L_γ` for every `γ`, a rational curve of degree `≤ a`; each `x ∈ μ_n` is a root for `≤ a` values of `γ`, so `\#\text{bad } γ ≤ an/t = n`;
> **continuous spectrum** `t+1 ≥ 2a`: `\dim\ker H_γ = t+1−a` for every `γ`, of which `t+1−2a` is the constant part `\ker H_u ∩ \ker H_w` (the sets holding the whole line) and `a` dimensions move with `γ`. Linear algebra selects nothing; only the splitting condition does.
At the prize rung `t+1−2a = N−3a+1 ≈ 2^{19} − 24578 > 0`: **`δ^*` lies deep in the continuous regime.** Step B in these words: *how many split forms, modulo the constant part, can an `a`-dimensional linear system moving linearly in `γ` contain* — and the known families are those where the moving part points in lacunary directions.
**`[T]`** `experiments/ns1006bd_hankel_pencil.py` (`1` s; `n = 16`, `k = 8`, `p = 97`, `20` random lines, all `γ`): kernel dimensions `0,0,0,1,3,5,7` for `t = 1..7` at every `γ`; constant part `0,0,0,0,0,3,6` (`= \max(0, t+1−2a)`; one random line at `t = 5` had `1`); every certificate found by the exact search is an eigenvector.
On the monomial line `(e_0, e_4)` at `t = a = 4` the spectral curve is the straight line **`L_γ = 1 − γY^4`** in a lacunary direction, and the bad `γ` are exactly `μ_4 = \{1, 22, 75, 96\}`: *the bad parameters are themselves a coset of roots of unity* — the four cosets of `μ_4` of §56, now seen as the four eigenvalues at which the eigenstate's stars land on the polygon.

## 65. The Proth form `p = k·2^v + 1`, `k → ∞`: the generic dependence of both thresholds on the prime `[P]` / `[T]` / `[C]`

**Reading `[P]`.** `𝔽_p^× = μ_{2^v} × μ_k`: the domain is the `2`-part, `k` is the *coprime* cofactor (the index of the `2`-power tree in the multiplicative group; `k = 1`, Fermat, is the contaminated case `p = n+1` of §6⁶³⁄₆₄). Characteristic `0` — dimension `∞`, no accidents — is `k → ∞`.
(i) *Per record:* accident sheets `≈ h/p ≈ 1/(2k)` when `n = 2^v` — it depends on the cofactor only (`μ_{32}`: measured `0.158, 0.067, 0.064, 0.032, 0.015` for `k = 3, 6, 8, 14, 20` against `0.167, 0.083, 0.063, 0.036, 0.025`; the shortfall at larger `k` is the quantum of §54). For a **fixed** record the accident primes are exactly the split prime factors of `N(α)`: a finite set, empty once `k > |N(α)|/2^v`.
That is the precise sense in which the prime "at infinity" identifies everything divisible — and identifying them at a given `p` is factoring the norm.
(ii) *Per line:* aliases `= \binom nt p^{1−a}(1−p^{−a})` (§62), so the **alias threshold is `a_0(p) = n/\log_2p`** to within `2` rungs (`experiments/ns1006be_generic_delta.py`: `5244, 4116, 4097, 3278, 2732, 2049, 1025, 257` for `\log_2p = 200, 254.857, 256, 320, 384, 512, 1024, 4096`).
(iii) *The exact census does not depend on `p`, the budget does:* `B = \log_2p − 128`. `[C]` (conditional on Step B, i.e. on the structured census being the truth): **`a^*(p) = M+1`, `M` the smallest power of two with census`(n/M) ≤ B`, so `δ^*(p) = \tfrac12 − a^*/n ≈ (1−R) − 1/(\log_2p − 128)` up to the octave rounding** (`a^* = 16385, 8193, 8193, 4097, 4097, 2049, 513` for `\log_2p = 200, 254.857, 320, 384, 512, 1024, 4096`).
Both thresholds tend to capacity like `1/\log p` as `k → ∞`, and the unsafe band between them closes (its width is the ratio `\log_2p/(\log_2p−128)`, one octave at the prize). No Riemann hypothesis enters: capacity at infinity is the statement that the budget grows with `p` while the structure does not.
**The prize prime sits on the step `[T]`.** With the generic foldable bound `T9(\hat n) = (2^{\hat n} − \binom{\hat n}{\hat n/2})/2` as census, the step `M: 16384 → 8192` occurs at `\log_2p = 254.9`; the prize has `254.857` — `0.04` bits on the wrong side (§25) — and is rescued only by the true census `2^{124.5}`, i.e. by the Gaussian constant of §61 and the exact constant of Step B.

## 66. "The adversarial line is given by the Proth formula": the shape `1 + γY^{2^j}`, tested `[P]` / `[T]` / `[X]`

**The shape `[P]`.** A two-term line has syndrome `s(Y) = 1 + γY^{M}` — formally the Proth shape `p = 1 + k·2^v`: a unit, plus a free multiplier on a power of two. The parallel is structural: `2^v \mid p−1` is what puts the tree `μ_{2^v}` inside `𝔽_p^×` (`= μ_{2^v} × μ_k`); the gap `M = 2^j` is what makes the word `r(x) = 1 + γx^M` a **pullback** through `z ↦ z^M` of the affine function `1 + γy`
on the folded circle `μ_{n/M}`, invisible to every window `a ≤ M`. Its certificates are pullbacks `π_M^{−1}(S)` plus defects, and the bad parameters are ratios of records of `S ⊂ μ_{n/M}`, `γ_S = ± e_i(S)/e_j(S)` — the "cofactor" of the line, as `k` is of the prime; for `|S| = 1` they are roots of unity, i.e. lie in the tree.
**`[T]`** `experiments/ns1006bf_proth_shape.py` (`9` s), exact regime (`n = 16`, `k = 8`, `p = 1179649 = 9·2^{17}+1`), all two-term lines and all three-term lines `(e_i, e_j ± e_l)`:

| rung | best two-term line | two-term maxima by gap `1..7` | best line found |
|---|---|---|---|
| `t=4, a=4` | `1 + γY^4`: `4` bad `γ` (all in `μ_4`) | `0,0,0,4,0,0,0` | the same; next: `(e_0, e_2 ± e_6)`: `2` |
| `t=5, a=3` | `1 + γY^4`: `4` bad `γ`, `48` sets | `0,0,0,4,0,0,0` | the same |
| `t=6, a=2` | `1 + γY^2`: `40` bad `γ`, `56` sets | `0,40,0,36,0,8,0` | **`(e_0, e_1 ± e_7)`: `448` bad `γ`**, `490` sets; then `(e_0, e_3 ± e_5)`: `98` |

So: **while the window matters (`a ≥ 3` here) the extremal sparse line is exactly the Proth shape `1 + γY^{2^j}` with `2^j` the first power of two `≥ a`** — only even gaps carry anything, only the gap `4` for `a = 3, 4` — and its bad `γ` lie in the tree. This is the staircase of §53 seen on the line instead of on the sets (`a^* = M+1`).
`[X]` **Near capacity it fails**: at `a = 2` the mirror line `w = Y + Y^{−1}` (gaps `1, 7 ≡ −1`) beats the best Proth-shape line by `11×` (`448` vs `40`), and only `34` of its `448` bad `γ` lie in the `2`-part of `𝔽_p^×`; the second family is again mirror-symmetric (`3 + 5 = 8`). The extremal line there is given by the residue `−1` (the archimedean class of §63), not by a power of two.
Caveats: only `2`- and `3`-term lines were searched; the previous handoff records that the monomial-pair maximum is far below the census at another toy (`520` vs `26 245`), so "Proth shape = extremal" is a statement about the window-dominated rungs at this size, not a theorem. At the prize rung (`a = 8193`, window-dominated) the known attack at `8192` is of this shape (two-term / ternary lines, §25).

## 67. Proth + Pell + parity/sign: the bad `γ` are centres of gravity, exact counts, and the price list of a window row `[P]` / `[T]` / `[D]`

**What the bad `γ` are `[P]`.** Pencil rows (§64, `c_j = (−1)^je_j(T)`): `Σ_jc_js_{i+t−j} = 0`, `i < a`.
*Two-term (Proth-shape) line* `s = Y^{i_0}(1 + γY^M)`: rows `c_{J+i} + γc_{J+i−M} = 0`, `J = t−i_0`. For a pullback `T = π_M^{−1}(S)` only `c_{Ml} = ±e_l(S)` survive, so every row with `M ∤ J+i` is **empty**, and (for `a ≤ M`) the one remaining row *defines* `γ`:
> **`γ = e_l(S)/e_{l−1}(S)`, `l = (J+i)/M`** — a ratio of consecutive records of the folded set. `l = 1`: `γ = e_1(S)`, the **centre of gravity**; `l = s`: `γ = 1/\overline{e_1(S)}`, its inversion `J` (§3⅞); middle `l` (`2l−1 = s`): `γ = e_s(S)\,\overline{e_{l−1}}/e_{l−1}` — a root of unity times a point `\barα/α` of the **norm-one (Pell) torus** of `K/K^+`: `|γ| = 1` at every embedding.
Antipodal pairs do not move the centre of gravity (parity), and `e_1` is injective on pair-free sets (signs: the ternary cube of §53 D), so the number of bad `γ` for `l = 1, s` is the number of pair-free parts: **`B(\hat n, s) = Σ_{w ≡ s\,(2),\,w ≥ 1}\binom{\hat n/2}{w}2^w`** (with `w + (s−w)/2 ≤ \hat n/2`) — for `\hat n = 128`, `s = 63`: `(3^{64}−1)/2`.
At `a = M+1` a second row is non-empty and asks `e_l^2 = e_{l−1}e_{l+1}` — a generic condition: the family dies, which is the step of the staircase.
*Mirror line* `s = 1 + γ(Y + Y^{N−1})`, `a = 2`: rows `c_t + γc_{t−1} = 0` and `γ(c_t + c_0) = 0`. The second is **`e_t(T) = ∏x = −1`: a condition on the sum of the exponents**, and `γ = e_t/e_{t−1} = 1/\overline{e_1(T)}`. So the certificates are *all* `t`-sets with exponent sum `≡ n/2` and non-zero centre of gravity — `≈ \binom nt/n` of them.
**`[T]`** `experiments/ns1006bg_two_term_gamma.py` (`3` s; `n = 16`, `k = 8`, `a = 2`, `t = 6`, `p = 1179649`). Two-term lines: the certificates are exactly the `56 = \binom83` pure pullbacks; `γ = +e_l/e_{l−1}` with `l = 3,3,2,2,1,1` for `i_0 = 0..5`, as derived; distinct `γ`: **`40 = B(8,3)`** for `l = 1, 3` and **`24`** for the middle `l = 2` (torus points coincide more often: only the direction of the centre counts).
Mirror line: `490` sets, all with `∏x = −1` (exponent sum `8`); `497` sets have that sum, the `7` missing ones are the unions of three antipodal pairs (`e_1 = 0`, `7 = \binom83/8`); `γ = 1/\overline{e_1(T)}` for all `490`; **`448` bad `γ` = `449 − 1` distinct pair-free parts**. Every number is accounted for.
`[D]` **The price list of a window row**, for exact (`p`-independent) certificates: a row is (i) *empty* — free (lacunarity, i.e. a pullback); (ii) the row that *defines* `γ` — free; (iii) a *root-of-unity condition* (`e_t(T)`, or `e_s(S)` of the folded set, prescribed) — costs `\log_2n` bits instead of `\log_2p`: **the discount is `\log_2(p/n) ≈ \log_2k`, the Proth cofactor**; (iv) *generic* — costs `\log_2p`, met only by aliases.
An adversarial line is one on which a large family of sets has all its `a` rows of types (i)–(iii). Step B in these words: list the lines and families with no row of type (iv) at `a = 8193`, and count distinct values of the defining ratio — centres of gravity, their inversions, or torus points — on each.

## 68. The Fourier framing of a bad `γ`: a ratio of residues; and its path as the window slides `[P]` / `[T]`

**Residue `[P]`.** A syndrome sequence is `S_j = Σ_xc_xx^j`, with generating function `Σ_xc_x/(1−xY)`: a pole at every tone, and the **residue is the amplitude of the tone = the error value** (Forney's formula). Any `N` tones are a basis of the syndrome space, so write both words on a common set `R` of `N` tones: `u = Σ_Ru_x\,\mathrm{tone}_x`, `w = Σ_Rw_x\,\mathrm{tone}_x`. Then `u + γw ∈ W_T` (`T ⊂ R`) iff the combined residue vanishes on `R∖T`:
> **`γ = −u_x/w_x` on the dropped tones: a bad `γ` is a value that the residue ratio takes `a` times** — destructive interference of the two amplitudes at `a` tones at once (the "level sets of the `R`-sparse line" of `A4`, `ns1006a`).
On the Proth-shape line with `R = π_M^{−1}(S^+)`, the ratio is constant on each fibre (the `μ_M`-symmetry) and dropping the fibre over `y` gives `γ = e_l(S)/e_{l−1}(S)`, `S = S^+∖y` (§67): the two residues are *consecutive Taylor coefficients of the notch filter `L_S`* that silences all the other tones — `u` reads coefficient `l−1`, `w` reads coefficient `l`.
**Sliding the window `[P]`.** Moving the observed band by `M` frequencies moves `l ↦ l+1`. From `l\,e_l(S) = Σ_yy\,e_{l−1}(S∖y)`:
> **`γ_l = \frac{s−l+1}{l} × (\text{centre of gravity of } S \text{ with weights } e_{l−1}(S∖y))`** — a Pascal ratio (dimension `0`) times a re-weighted centre of gravity (the circle). `l = 1`: uniform weights, the plain centre of gravity. `l = s`: weights `e_s/y`, giving `1/\overline{e_1}`.
The mirror law makes the path symmetric under the inversion: **`γ_{s+1−l} = 1/\overline{γ_l} = J(γ_l)`** (same argument, inverse modulus), the mid-band value lies on the unit circle (the torus point of §67), and **`∏_lγ_l = e_s(S) = ζ^{Σ\text{exponents}}`**: the product over the whole band is a root of unity, the winding of the set. So as the window crosses the band, the bad `γ` goes from the centre of gravity to its mirror image in the horizon, crossing the horizon at mid-band, and the total turning is the holonomy.
**`[T]`** `experiments/ns1006bh_residues.py`: `1680/1680` (every `S^+ ⊂ μ_8` of size `4`, every `i_0`, every fibre; exact mod `p`): the residue ratio is constant on the fibre and equals `e_l(S)/e_{l−1}(S)`. In `μ_{32}`, `|S| = 7`: the weighted-centre formula, `γ_{s+1−l} = J(γ_l)` and `∏γ_l = e_s` to `10^{−9}`; e.g. `|γ_l| = 2.019, 1.081, 0.383, 1.000, 2.608, 0.925, 0.495` with arguments `0.215, 0.226, 0.215, 0.719, 0.215, 0.226, 0.215` (turns) — symmetric about mid-band, not monotone.

## 69. How a proof would go in the residue framing: the duality, the fold induction, and the one missing theorem `[P]` / `[T]` / `[C]`

**The statement `[P]`.** A line is a pair of functionals `(U, W)` on `P_{<N}` (polynomials of degree `< N`; `U(g) = Σ_xu_xg(x)`, integration against the residue measure). `(T, γ)` is a certificate iff `U + γW` kills `I_T = \{g : g|_T = 0\}`, i.e. iff **`U + γW` is a measure on `T`** — a quadrature formula with `t = N−a` nodes on the polygon (`a` fewer than a functional on `P_{<N}` is entitled to). `ε_{mca}` counts the `γ` for which the pencil of measures admits one.
**Duality `[P]`** (two-variable residue theorem). For `F = \{(T_i, γ_i)\}_{i<r}`, distinct `γ_i`: `\mathrm{Lines}(F) = V_F^⊥`, `V_F = Σ_i\{(g, γ_ig) : g ∈ I_{T_i}\}`. Syzygies `Σg_i = 0`, `Σγ_ig_i = 0` (the partial fractions in `γ`: `Σg_i/(γ−γ_i) = O(γ^{−3})`) are the polynomials `P(γ, Y)` of bidegree `≤ (r−3, N−1)` vanishing on `Z_F = \{(γ_i, x) : x ∈ T_i\}`. Counting dimensions,
> **`\dim\mathrm{Lines}(F) = h^1(Z_F) := |Z_F| − \mathrm{rank}\,(\text{evaluation of bidegree } (r−3, N−1) \text{ at } Z_F)`.** A family is carried by a line iff its point set on the grid (`γ`-line) × (polygon) **fails to impose independent conditions** — the dual of the Guruswami–Sudan / BCIKS interpolation. Generic value `\max(0, 2N − ra)`: the free budget.
Pairs never help (`A_T ∩ A_{T'} = 0` for `γ ≠ γ'`); three certificates are dependent iff some `g ≠ 0` of degree `< N` vanishes on `T_1 ∪ T_2 ∪ T_3` (close sets, `A2`/`A4`).
**The fold `[P]`.** If every `T_i = π^{−1}(S_i)`, split `P = P_0(γ, Y^2) + YP_1(γ, Y^2)`; both parts vanish on the folded set, so **`\dim\mathrm{Lines}(F) = 2\dim\mathrm{Lines}(F')`** with `(n, N, a) ↦ (n/2, N/2, a/2)`: rate and relative rung are preserved, the line upstairs is the (even, odd) pair of lines downstairs — the parity qubit. Pullback families descend until `a/M < 1`; at `a = M` the folded rung is `\hat a = 1` (capacity on `μ_{n/M}`, everything pierces: the census); at `a = M+1` the descent stops. That is the staircase, as an induction.
**`[T]`** `experiments/ns1006bi_duality.py` (`4` s; `n = 16`, `a = 2`): `h^1 = \dim\mathrm{Lines}` for families of `4, 8, 12, 20` certificates of the mirror line (`8, 1, 1, 1`) and for random families (`8, 0, 0, 0` = generic); pullback families on `1 + γY^2`, `r = 3..40`: `\dim\mathrm{Lines}(F) = 10, 4, 2, 2, 2 = 2 × (5, 2, 1, 1, 1)`.

**The proof, as a chain.** *Claim(`n, a`): every line has at most `B(n,a)` bad `γ`.*
1. `[P]` **Free part.** `r ≤ (2N−2)/a` costs nothing and is negligible (`127` at the rung).
2. `[P]` **Descent.** A family of pullbacks is a family one level down at the same relative rung: Claim(`n, a`) for pullbacks ⇐ Claim(`n/2, a/2`). Mixed sets: octave normal form (§59) — the pullback part descends, the pair-free part `W_m` stays.
3. `[C]` **Rigidity of the new part — the missing theorem.** *A family whose members have non-empty pair-free parts, with `r` beyond the free budget, has `h^1 = 0` unless it is one of finitely many explicit types (mirror / root-of-unity rows, §67), each of bounded multiplicity.* In the grid picture: an inverse Cayley–Bacharach theorem for point sets whose fibres are pair-free subsets of the `2^m`-gon.
Proved cases: `t = 2` fibres — chords — is Theorem O (`≤ 3`); records of degree `2` (§51); `(3,2)` over `ℂ` by Aliev–Smyth (§17). Measured: §13, §26. This is `(K1)` + the pencil statement + (I), in one sentence; it is where every route of this note ends.
4. `[C]`/`[T]` **Count at the bottom.** With 3, the bad `γ` at the rung are distinct values of the defining ratios on `μ_{128}` (§67–68) over the classes that can share a line: Step B, `< 6.84` classes, an exact finite count in which the Gaussian constant of §61 matters.
5. `[C]` **Accidental dependencies.** All of the above is over `\barℚ`; mod `p` a determinant can vanish by accident. One accident is thermal (§62); an adversary needs `≈ ra − 2N` simultaneous ones — `(K2)`, a worst-case lattice statement, open.
So the prize, in this framing, is: *(3) an inverse theorem for special point sets on the grid with pair-free fibres, (4) a finite count, (5) a lattice bound.* Nothing here proves any of the three.

## 70. Step 3 at its first open size, symbolically: a `(3,2)` line **is** three chords, and its certificates are the collinear triples on a nodal quartic `[P]` / `[T]` / `[C]`

**Normal form of the line `[P]`.** `N = 5`. The `2`-secant variety of the rational normal quartic is the cubic hypersurface `\det\mathrm{Hankel}_3 = 0`, so a line of `ℙ^4` has three `2`-sparse points `u + γ_jw = α_j\,\mathrm{tone}_{x_j} + β_j\,\mathrm{tone}_{y_j}`. Conversely six points `Z` of `ℙ^1` with a perfect matching `\{x_j, y_j\}` give a line: with `Π = ∏_Z(Y−z)`,
`e_j := \mathrm{tone}_{x_j}/Π'(x_j) + \mathrm{tone}_{y_j}/Π'(y_j)` satisfy `e_1+e_2+e_3 = 0` (Lagrange), and `ℓ = \mathrm{span}(e_1, e_2)`. **A generic `(3,2)` line = three chords** (`\dim\mathrm{Gr}(2,5) = 6`), endpoints anywhere on `ℙ^1`; the kind-B families of §13 are the chords whose endpoints lie on the polygon.
**Theorem `[P]`** (residue form). Let `Q_j = (Y−x_j)(Y−y_j)`. For a point `v = Σa_je_j` of `ℓ` and `g ∈ I_T`: `v(g) = Σ_ja_j\,(\mathrm{Res}_{x_j} + \mathrm{Res}_{y_j})(g/Π)`, and the three bracketed numbers sum to `0`. Hence
> **`T` pierces `ℓ` ⟺ for some `m ∈ ℙ^1` the function `(Y−m)L_T(Y)/Π(Y)` has opposite residues at the two ends of every chord ⟺ `(Y−m)L_T(Y) ∈ 𝒩_ℓ := ⟨Q_2Q_3,\ Q_3Q_1,\ Q_1Q_2⟩`.**
`m` is the phantom fourth point: after the notch filter `L_T`, both windowed words are the pure tone `m` (§68). Theorem O is the pencil `⟨Q_1, Q_2⟩` and its members with two roots on the polygon; `(3,2)` is the **net of pairwise products** and its members with three roots on the polygon.
**Collinearity `[P]`.** `z ↦ D(z) = (Q_2Q_3 : Q_3Q_1 : Q_1Q_2)(z)` is the Cremona image of a conic: a rational plane quartic `𝒟_ℓ` with three nodes (the chords: `D(x_j) = D(y_j)`). A member of the net is a line of `ℙ^2`, its roots the four points where it meets `𝒟_ℓ`. So **the certificates of `ℓ` are the collinear triples among the `n` points `D(μ_n)` of `𝒟_ℓ`**, the fourth point of the line being `D(m)`.
**Corollary `[P]`** (concurrent chords). If `Q_3 ∈ ⟨Q_1, Q_2⟩` (the three chords pass through one point `P`), then `𝒩_ℓ = \mathrm{Sym}^2⟨Q_1,Q_2⟩`, every member is a product of two chords through `P`, and `T` pierces iff it contains a polygon chord through `P`. By Theorem O there are at most three such chords unless `P` is the centre or at infinity: **at most `3` bad `γ`**, all of kind B.
**`[T]`** `experiments/ns1006bj_three_chords.py` (`12` s). `N1`: `\det\begin{pmatrix}u·c&w·c\\u·Yc&w·Yc\end{pmatrix} = \mathrm{const}(Z)·\det[Q_2Q_3, Q_3Q_1, Q_1Q_2, L_T, YL_T]` with one constant over all `T`, for random `Z ⊂ 𝔽_p` (three trials). `N2`: `22 500` matchings on six vertices of the `16`-gon: every generic concurrent triple (`104`) has **no** certificate beyond the three sparse-point families;
the concurrent exceptions (`154`) are the pencils of diameters / parallel classes (`56` or `70` extra sets); non-concurrent matchings have `0..18` extra sets. Followed up the tower (`n = 16, 32, 64`): a generic matching `[0,1|2,5|7,11]`: `2, 2, 2` extra sets, `5` bad `γ`; an orthocentre-type matching: `4, 4, 5` extra, `7, 7, 8` bad `γ`; two diameters and a chord: `16, 48, 112` extra (`= 2n−16`), bad `γ` `19, 49, 105` — linear growth only where the pencil of diameters is present.
`[C]` **What remains at this size:** *a `3`-nodal rational quartic `𝒟_ℓ` carries `O(1)` collinear triples of polygon points outside the families forced by a diameter pencil, a parallel class or a mirror* — (I) at `(3,2)` with a usable constant (Aliev–Smyth gives `3^{937.5}·6^{14}`). The per-line structure is now as explicit as in Theorem O: three quadratics and the products of pairs.

## 71. Reciprocal sums: the ledger of a record over all split primes, and over Proth primes `[P]` / `[T]`

Proth primes in the strict sense (`k < 2^v`) are not needed by the prize — it is open whether there are infinitely many, but by Dirichlet there are infinitely many primes `≡ 1 \pmod{2^v}` for every `v`, and the prize prime (`\log_2p = 254.857`, `v = 32`, `k ≈ 2^{223}`) is of Proth *form* only.
The reciprocal sums have a direct meaning here: a record has `≈ h/p` accident sheets at a split prime (§54), so its expected number of accident primes below `X` is `Σ_{p ≡ 1\,(n),\,p ≤ X}h/p = \log\log X + c_n` (Mertens in the progression; `φ(n) = h` cancels the rate exactly) — the Hardy–Ramanujan count of the prime factors of the norm, i.e. the ledger of §61 read prime by prime.
Scratch computation (sieve to `2·10^7`): `n = 32`: `0.77, 1.00, 1.18, 1.34, 1.38` at `X = 10^4, 10^5, 10^6, 10^7, 2·10^7` (`\log\log X − 1.44`); restricted to Proth primes the sum **converges** (`0.608, 0.644, 0.652, 0.654, 0.654`), as the full reciprocal sum of Proth primes does (`0.74728` below `2.75·10^6`, against the published `0.747392…`): over the strict Proth primes a record has a bounded expected number of accidents in total; over all split primes it has `\log\log|N(α)|`.

## 72. Three uses of Proth primes, read in this note's terms `[P]` / `[T]` / `[D]`

**den Boer / Pohlig–Hellman = the spin ladder `[P]`.** The reduction works in an auxiliary group `𝔽_p^×` of smooth order `p−1 = k·2^v` and extracts a discrete logarithm in the `2`-part one bit at a time: each step decides which square root one is on. That is §54 verbatim — the sheet of an accident is the discrete logarithm `g` of `ω^g` in `μ_{2^v}`, and the ladder `x_k ≡ −A_k/B_k` reads its bits from the root upward. The tree is the easy part of the group; the coprime part `μ_k` is where the difficulty lives (`k = 55` there, `k ≈ 2^{223}` for the prize prime).
**Fast reduction = the carry is a sign flip, twisted by `k` `[P]`.** `ℤ/p = ℤ[X]/(X−2,\ kX^v+1)`: overflow past bit `v` returns multiplied by `−1/k`, as overflow past position `h` in `ℤ[ζ] = ℤ[Z]/(Z^h+1)` returns with a minus sign (§41, §50); for Fermat primes (`k = 1`) it is exactly negacyclic. In lattice words: **a Proth prime is a prime whose base-`2` relation lattice `\{a : Σa_i2^i ≡ 0 \bmod p\}` contains the very short vector `(1, 0, …, 0, k)`.**
**When `2` is in the tree, the two lattices coincide `[T]`.** For `p = 65537`, `2` has order `32`: binary digits *are* coefficients in `ℤ[ζ_{32}]` on the sheet `ζ ↦ 2`, and `p = 2^{16}+1` is the relation `ζ^{16} = −1`. For Goldilocks `p = 2^{64}−2^{32}+1` (`p−1 = 2^{32}(2^{32}−1)`), **`8` is a primitive `64`-th root of unity**, and `α = 1 − 4ζ^{10} + 2ζ^{21} ∈ ℤ[ζ_{64}]` has `α(8) = p` and **`N(α) = p` exactly** (fold ladder, exact): the prime above `p` is principal with a trinomial generator of `‖α‖^2 = 21`,
about `2^{11}` times more likely than the Gaussian heuristic allows for a lattice of determinant `p` in dimension `32`. `[D]` Consequence for `(K2)`: the worst-case alias bound cannot be uniform in the prime — special-form (Proth / Solinas / generalised Fermat) primes put unusually short vectors into the ideal lattice at the low levels of the tree, and these persist in `ℤ[ζ_n]` for every `n ≥ 64`. This `α` is not a record of a set, and the prize prime has no small integer in its `2`-power tree, so nothing follows for the prize; it marks where a prime-independent argument would fail.
(Prime ladders — chains of nearby primes used to verify Goldbach-type statements — have no counterpart here.)

## 73. What is hard in Goldbach, and the same three difficulties here `[D]` (standard facts from memory)

Circle method: `r_k(n) = ∫_0^1S(α)^ke(−nα)\,dα`, `S(α) = Σ_{p≤n}e(pα)`. **Major arcs** (`α` near `a/q`, `q` small — Farey) carry the structure and give the main term; **minor arcs** must be shown not to cancel it. (1) *No slack in the binary problem*: for `k = 3`, `∫_{minor}|S|^3 ≤ \sup|S|·∫|S|^2` and Parseval leaves a factor to spare (Vinogradov; Helfgott with explicit constants plus a finite verification by prime ladders);
for `k = 2` Parseval is exactly the size of the main term — nothing to spare. Here: the generic bound at the rung misses by `0.04` bits and the true margin is `2.3` (§25, §61). (2) *Average versus every case*: binary Goldbach holds for almost all even `n`; the conjecture is the worst case. Here: a typical line is completely understood (§62), the prize is the adversarial line.
(3) *The parity barrier*: sieves cannot see the sign `λ(n) = (−1)^{Ω(n)}`; the known way through is **bilinear structure** (type-II sums). Here: the chiralities are invisible mod `2`, and §51 got through exactly where the cross term is a *product* of two sums; for `k ≥ 3` it is a sum of products and the barrier stands (§52).
Common root: an object defined multiplicatively (primes; roots of unity, locators) is asked an additive question (sums; vanishing of records, linear dependence), and one must show the two structures are independent up to the forced coincidences — major arcs there, pullbacks and mirrors here.

## 74. Helfgott, *Minor arcs for Goldbach's problem* (arXiv:1205.5252v4), read for what transfers `[P]` (their statements, from a machine summary of the HTML) / `[P]` (one lemma here) / `[D]`

**What the paper does.** Theorem 1.1 bounds `S_η(α, x) = Σ_nΛ(n)e(αn)η(n/x)` for `2α = a/q + δ/x`, `x ≥ 2.16·10^{20}`, with every constant explicit: for `q ≤ x^{1/3}/6` a bound of the shape `x\,(R\log δ_0q + 0.5)/\sqrt{δ_0φ(q)} + 2.5x/\sqrt{δ_0q} + …`, `δ_0 = \max(2, |δ|/4)`; for larger `q`, `0.2727\,x^{5/6}(\log x)^{3/2} + 1218\,x^{2/3}\log x`. Ingredients: Vaughan's identity (type I linear sums, type II bilinear sums) with one of the two `\log\log` losses recovered;
type I by Poisson summation and two successive rational approximations; type II by Cauchy–Schwarz and a large sieve for well-spaced points; the smoothing `η_2`. The qualitative novelty: **the bound is graded by `q` *and* by the distance `δ` from the rational, and `δ` is used as a gain** ("the error term `δ/x` is used to our advantage"). The theorem is asymptotic-with-constants; the range below `x_0` is closed by computation (prime ladders).
**Dictionary `[D]`.** `a/q` ↔ a pullback class of period `M = 2^j` (our Farey fractions are dyadic); `δ` ↔ the **defect** (the pair-free points added to a periodic set); major arcs ↔ exact census; minor arcs ↔ the part with no period; type II ↔ the bilinear decomposition `L_T = L_W(Y)L_S(Y^2)`, `e_k(T) = Σe_i(X)e_{k−i}(Y)` (§51, §59); large sieve ↔ Parseval over the `h` sheets, which exists at infinity (`Σ_g|α^g|^2 = h‖α‖^2`, the budget) but has no worst-case analogue mod `p` — that is `(K2)`; explicit constants + finite check ↔ Step B (`6.84`, §61).
**The `δ`-gain here: defects never create a new `γ` `[P]`.** On a two-term line `Y^{i_0}(1+γY^M)` let `T = π_M^{−1}(S) ∪ D`, `|D| = d < M`. Then `L_T = L_S(Y^M)L_D(Y)` is a sum of non-overlapping blocks `±e_l(S)·Y^{M(s−l)}L_D(Y)`, and a window row compares position `j` with `j−M`: the *same* coefficient of `L_D` in consecutive blocks. Every non-empty row therefore reads **`γ = e_l(S)/e_{l−1}(S)`, independently of `D`** (rows falling in the gap of a block are empty),
as long as the `a` offsets stay inside one block, i.e. `a ≤ M`. Example: `n = 32`, `M = 4`, `t = 13`, `T = π^{−1}(S) ∪ \{x\}`: `c_{13} = e_3x`, `c_9 = −e_2x`, `c_{10} = c_{11} = 0`, so `γ = e_3(S)/e_2(S)` for every `x`. Exhaustively at `n = 16`, `a = 3` (§56, §66): the `48` piercing sets are the `4` cosets of `μ_4` times `12` defect points, with `4` bad `γ`.
So in `ε_{mca}`, which counts `γ` and not sets, the distance from the periodic class costs nothing to the adversary *and gains him nothing*: the count is that of `d = 0`. `[C]` The general form to aim at: *the bad `γ` of a class "period `M` + defect `d`" are those of its periodic core* — a grading of step 3 of §69 by `(M, d)` in the way Theorem 1.1 is graded by `(q, δ)`.

## 75. Helfgott, *The ternary Goldbach problem* (arXiv:1501.05438v2), and what a "generalised proof with `k → ∞`" can and cannot be `[P]` / `[X]` / `[D]`

**Their architecture** (from a machine summary of the HTML). Circle method with the closing inequality `∫_{𝔪}|f_1f_2f_3| < ∫_{𝔐}f_1f_2f_3e(αn)`; major arcs (`q ≤ 300 000`) through the explicit formula with Gaussian smoothing and a **finite verification of GRH** (Platt) in place of zero-free regions; minor arcs log-free and graded by `δ` (§74); an analytic theorem for `n ≥ 10^{27}` and a **computer verification up to `8.8·10^{30}`**, overlapping it.
"Cubing amplifies the peaks much more than squaring": the main term beats the minor arcs for three primes; for two, "nobody knows how to prove a precise estimate on `\hat f(α)` for `α` in minor arcs".
**The same set-up here `[P]`.** Poisson summation over `𝔽_p^a` gives, for each `γ`, `\#\{T \text{ piercing at } γ\} = p^{−a}Σ_{λ ⊥ K_γ}S(λ)`, `S(λ) = Σ_{|T|=t}e_p\big(Σ_jλ_j(−1)^je_j(T)\big)` — an exponential sum over sets of a linear form in the records. The frequency `λ = 0` is the alias term `\binom ntp^{1−a}` of §62.
`[X]` **Why the circle method cannot close it.** It proves statements whose main term dominates square-root cancellation (`n^2/\log^3n` against `n^{3/2}`). At the rung the main term is `≈ 2^{−10^6}` and any `ℓ^∞` bound on `S(λ)` is at best `\sqrt{\binom nt} ≈ 2^{n/2}`: we are not estimating a count, we are proving the *absence of unexpected solutions* — past the binary case, not before it.
**The `k → ∞` theorem, which is true and elementary `[P]`.** For `a ≥ 2` each piercing set gives one `γ`, so `\#\text{bad }γ ≤ \binom nt`, and the rung is safe as soon as `ε^*p ≥ \binom n{N−a}`. So **for `\log_2p ≥ 128 + \log_2\binom n{N−a}` every rung `a ≥ 2` is safe and `δ^* =` capacity** — the Proth limit `k → ∞`, with no hypothesis. Thresholds for `n = 2^{20}`: `a = 2`: `1 048 694` bits; `a = 8193`: `1 048 509`; `a = 2^{17}`: `1 000 914`.
The conditional thresholds (census = truth, §65) are `258.0, 258.0, 252.5, 192.0` bits for `a = 4097, 8192, 8193, 16385`. The prize prime has `254.857`.
`[D]` **So the Helfgott-style programme exists but its two halves do not meet.** Analytic half: unconditional from `\log_2p ≈ 10^6` upward. The prize is at `255`: a factor `4000` in `\log p` below, and no computation can cover the interval — the "finite verification" would range over `p^{2N}` lines. What has to descend is the analytic half: replace the count `\binom nt` of *all* sets by the count of sets that *can* share a line — step 3 of §69 (rigidity), then Step B (the constant), then `(K2)`. Letting `k → ∞` removes `(K2)` and the constant but leaves step 3 untouched, since step 3 is already a statement over `\barℚ`.

## 76. Prime and coprime toward infinity: the tree is the fibre, the coprime roots are the horizon `[P]` (standard) / `[D]`

`p − 1 = k·2^v`, `𝔽_p^× = μ_{2^v} × μ_k`. There are two infinities. **`v → ∞`** (the tower): the prime part grows, split primes thin out (density `2^{1−v}` among primes, `Σ1/p ∼ 2^{1−v}\log\log x`), and in the limit no prime splits (§55). **`k → ∞`** (the field): the tree is a fraction `1/k` of the group, accidents fall like `1/(2k)` (§65), the limit is characteristic `0`.
Throughout, `φ(n)/n = \tfrac12`: the sheets (units, odd residues) are exactly half of `ℤ/n` and the other half is the tree below — each fold halves both, which is why `φ(n) = h` cancels the accident rate exactly in §71.
**The limit object `[P]`.** All roots of unity: `μ_∞ = μ_{2^∞} × μ_{\text{odd}}`. At the archimedean place both factors are dense on the circle and indistinguishable. At the prime `2` they are opposite: distinct roots of odd order are at distance **exactly `1`** (`X^m − 1` is separable mod `2`; they are the Teichmüller lifts, `μ_{\text{odd}} ≅ \bar𝔽_2^×`), while every `2`-power root is within distance `< 1` of `1` (`|ζ_{2^j} − 1|_2 = 2^{−2^{1−j}}`).
So the unit group is *Teichmüller × principal units*, and `μ_∞ = \bigsqcup_{η \text{ odd}}η·μ_{2^∞}`: a bundle whose **base is the horizon** (one point per residue class of `\bar𝔽_2^×` — the coprime part) and whose **fibre is the tree** (the prime part, the infinitesimal neighbourhood of a horizon point). `𝔽_p^× = μ_k × μ_{2^v}` is its finite shadow; a bad `γ` has a base coordinate (which coset of the domain) and a fibre coordinate (which vertex).
`[T]` On the mirror line of §66–67 (`p = 9·2^{17}+1`) `34` of the `448` bad `γ` lie in the fibre over `1`, against `448/9 ≈ 50` for a uniform spread over the base: generic bad `γ` are spread over the base; only the root-of-unity ones (`|S| = 1`, §66) sit in the tree.
`[D]` In the sketch: the horizon carries the coprime roots, each with a copy of the whole tree hanging under it; going to infinity in `k` adds horizon points, going to infinity in `v` lengthens every tree. The prize fixes the tree (`2^{20}`, inside `2^{32}`) and has a very large base (`k ≈ 2^{223}`): accidents are rare because a record must land on one prescribed base point, and cheap conditions are those that only constrain the fibre (§67, root-of-unity rows).

## 77. How the singularities of consecutive dimensions meet `[P]` (standard) / `[D]`

**In the tower.** `π_{k−1} = 1−ζ_k^2 = (1−ζ_k)(1+ζ_k) = π_k^2·\text{unit}`: the prime above `2` is one point at every level (total ramification), seen by level `k−1` with half the resolution of level `k`. It is singular for the fold because `d(z^2) = 2z\,dz` vanishes mod `2`: in characteristic `2` the fold is Frobenius, every point of the special fibre is critical, and the whole fibre is the fat point `𝔽_2[w]/w^h` of this note's first digits.
The fat point of level `k−1` sits inside that of level `k` as the **even powers of `w`** (the image of Frobenius) — the parity grading once more, and the reason the Artin–Schreier lemma of §45 works (`F^2` has only even powers). At dimension `∞` the fat point becomes `𝔽_2[w^{1/2^∞}]`, where Frobenius is bijective: the singularity is perfect.
**In the chain of spheres (§60).** Consecutive spheres meet at a **node**, locally `xy = π_{k−1}`. One level up this reads `xy = π_k^2`, an `A_1` singularity, and resolving it inserts a new `ℙ^1(𝔽_2)` at the node: **the tree of level `k` is the barycentric subdivision of the tree of level `k−1`** (ramified quadratic extension: every edge gets a midpoint vertex). The new sphere is the inverse fold — its two outgoing directions are the two square roots, the sign — and the radii `v(P)` of §3⅞ gain one binary digit:
octaves, half-octaves, quarter-octaves are the vertices added at each subdivision; at infinity the radii fill `ℤ[1/2]`. Sibling discs kiss at such a node (§20), and the valence `3 = |ℙ^1(𝔽_2)|` is unchanged by subdivision.
**In the ladder word / CA / MCA.** Certificates are a determinantal condition (rank `≤ 1` of the `a × 2` matrix `(L_Tu, L_Tw)`), and a determinantal variety is singular exactly along the next smaller rank: **correlated agreement (rank `0`) is the singular locus of the MCA variety (rank `≤ 1`)**, as a codeword is the singular case of a list. In dimension `d` the rank-`≤ d` locus is singular along rank `≤ d−1`: each dimension's objects are the singularities of the next.
`[D]` One sentence: *singularities nest — each dimension's singularity is the next dimension's singularity at half resolution, they meet in a node, and going up a dimension resolves the node by inserting a sphere, which is the choice of a sign.*

## 78. "Prove the prize": what that would take, and an audit of this note against O026 `[X]` / `[D]`

**The prize is not proved, and nothing in this note proves it.** Asked to prove it, the honest output is the list of what a proof consists of, from the campaign's own scoreboard (`PRIZE_GRAPH.md`, `notes/HANDOFF_O026_20260906.md`), read after §§51–77 were written:
1. **Attack at `8192`** — reduced (O026 §157) to `(★′)`: no box vector in an explicit `84`-dimensional lattice; generic with `61` bits of room; the certificate is one exact enumeration of `≈ 2^{55}` nodes. Not run.
2. **Safety at `8193`** — the census of every admissible pencil below `2^{126.857}`. Known extremal families: five-set pencil `1.35\binom{128}{62}`, `π`-pencil `0.94\binom{128}{62}` (O026 §§162–164). The residue, in O026's sharpest form (§§169–170): polygon roots of an explicit quadratic per `59`-set, equivalently three-incidence Möbius loci of the record ratio — "an accident statement at the specific prime, true for every sufficiently large smooth prime, without a known certificate".
3. **(O3)** one named computation of cost `≈ 2^{84}`; **(O4), (O5), (O6)** open.
None of these is a gap that an afternoon's symbolic work closes; item 2 is `(K2)`-shaped (§69 step 5), item 1 is a finite computation outside this session's reach.
**Audit `[X]`: what in §§51–77 was already in O026.** §67–68 (`γ =` ratio of consecutive records of the folded set; its Möbius dependence on one point) are special cases of O026 §§169–170 (shift recursion, record ratio `M_{S''}(x) = (a_2 − xa_1)/(a_1 − xa_0)`). §74 (defects never create a new `γ` on two-term lines) is a special case of the block theorem, O026 §136/§143/§150. §66 (two-term lines extremal while the window matters) restates O026 §115–116.
§51's corollary should read: *in the `ℤ`-form, with O026 §79 (`e_3(T) ≠ 0` for pair-free `T`, every `m`) and the mirror law, no record of a pair-free set with `|T| ≤ 7` vanishes*; what §51 adds is the **mod-`4` depth bound in degree `2` for every `m`** (the mod-`4` form of safety(3) is recorded in `PRIZE_GRAPH` as enumerated for `h ≤ 16` only).
**Believed new here** (not found in the scoreboard or the O026 headings; not checked against all `8500` lines): Theorem O and its census (§1–3); the parity-grading proof of §51; the spin ladder and `v_p(N) = \#`sheets (§54); `(h/f)p^{−f}` and the mirror enrichment at `p ≡ −1` (§58, §63); the exact alias law and its compound-Poisson form (§62); the three spectral regimes (§64); the duality `\dim\mathrm{Lines}(F) = h^1(Z_F)` and the fold doubling (§69); the three-chord normal form of a `(3,2)` line and the collinearity picture (§70).
**Where the two bodies of work meet.** O026's layer-2 residue asks how often a record ratio lands on the polygon; §70's normal form is the same question at `t = 3` with the whole line explicit (three chords, a nodal quartic), and Theorem O is its `t = 2` case. A proof of the residue over `\barℚ` would be a theorem of that type; at the specific prime it needs `(K2)`.

## 79. (R) as the parity / sign dichotomy: two involutions, a Klein four-group, four pure products `[P]` / `[T]` / `[D]`

**The two involutions `[P]`.** On the polygon: `ι: x ↦ −x` (**sign**, the geometric half-turn) and `τ: x ↦ x^{1+n/2} = χ(x)\,x`, `χ(x) = x^{n/2} = (−1)^{\text{exponent}}` (**parity**, the Galois half-turn `ζ ↦ −ζ`). *The link is the one character `χ`*: it is the parity of the exponent, the quadratic character that cuts out the fold (`\ker χ = μ_{n/2}`), and the factor by which `τ` differs from the identity — **`τ` is `ι` applied to the odd-parity points only.**
For `T = X ⊔ X'` (even / odd exponents): `ιT = −X ⊔ −X'`, `τT = X ⊔ −X'`, `ιτT = −X ⊔ X'`. They commute: a Klein four-group `V`. The same `τ` acts on frequencies, `j ↦ j(1+n/2)`: it moves the odd checks by half the band (bit reversal, §52).
**On records.** `e_j(ιT) = (−1)^je_j(T)`: **sign is the parity of the *index***. `e_j(τT) = τ(e_j(T))`: **parity is the parity of the *value*** in `ℤ[ζ] = ℤ[η] ⊕ ζℤ[η]`. Two `ℤ/2`-gradings of the locator `E_T(z)`, one in `z`, one in `ζ`.
**Klein factorisation `[P]`.** For `ε, ε' = ±1`:
> **`E_T + ε'E_{τT} + εE_{ιτT} + εε'E_{ιT} = (E_X + εE_{−X})\,(E_{X'} + ε'E_{−X'})`.** The four isotypic components of the locator under `V` are **pure products** of the sign-symmetrised (index-even) and sign-antisymmetrised (index-odd) parts of the two colour classes.
`z^j` occurs in the two components with `(−1)^{[ε=−]+[ε'=−]} = (−1)^j`, and these have different value-parity (`ε' = +`: in `ℤ[η]`; `ε' = −`: in `ζℤ[η]`), so they cannot cancel each other: **`e_j(T) = 0` iff both vanish at `z^j`.** §51 is `j = 2`, where one of the two is the single term `e_1(X)e_1(X')`.
`J = 2` is the only level at which this happens: for `2^j` colours the group rotating each class independently splits `E_T` into products `∏_rE_r^{(c_r)}`, but a bigrade (index, value) then contains `J^{J−2}` of them.
**The dichotomy `[P]`.** `T` is a pullback iff `ιT = T` iff only the component `(+,+)` is non-zero: the locator lives in `ℤ[η][z^2]` — trivial for both gradings, *lacunary*. `T` pair-free with both colours: all four components are non-zero polynomials (each factor has a non-zero constant or linear term, `e_1 ≠ 0`). (R)/`(K1)` is the statement that then *no coefficient* of the relevant pair vanishes simultaneously — a statement about coefficients of products, where the factors are known term by term only one level down.
**The same dichotomy on the residue side `[P]`.** For a measure `Σλ_x\mathrm{tone}_x` on `T`, even-index syndromes are the measure `Λ^+ = Σ_{\text{fibre}}λ_x` on `T^2`, odd-index syndromes the measure `Λ^- = Σ_{\text{fibre}}xλ_x`. On a **full fibre** `(Λ^+, Λ^-) = (λ_x+λ_{−x},\ x(λ_x−λ_{−x}))` are independent: the even and odd lines decouple — M3's doubling. On a **pair-free point** they are locked, `Λ^- = x\,Λ^+`: the odd line sees the even line's weights twisted by the section `y ↦ x(y)` of the double cover.
So a pair-free certificate upstairs is an *interleaved* certificate downstairs — two words on `μ_{n/2}`, common support `T^2` (of relative size `2δ`, beyond capacity, so the support alone constrains nothing) — whose two error vectors are in the prescribed ratio `x(y)`. The spectrum of a section on `μ_{n/2}` is `\{σ_{1−2j}(e_1(W))\}_j`, the Galois orbit of its centre of gravity, and has **no zero** (`e_1 ≠ 0` on pair-free sets): a section is nowhere band-limited, a pullback is invisible below its period. That is the mechanism (R) asserts in general.
**`[T]`** `experiments/ns1006bk_klein.py`: the factorisation (`160` identities, exact, `μ_{64}`), the vanishing criterion (`263` records), the residue form (`200` measures mod `p`, `0` mismatches).
`[D]` **What this gives and what it does not.** It derives the link: sign = index parity, parity = value parity, tied by `χ`; pullback = trivial for both, pair-free = all four components alive; decoupled versus locked residues. It reproves closure of `(K1)` under adding one or two points of the other colour (`Y_1 = ζe_1z`: `e_j(T) = 0` would force `e_{j−1}(X) = 0`). It does not prove (R): beyond `|X'| = 2` the components are sums of at least two terms, and the needed input is a statement about two *polynomial* products one level down — (BF) again, now with its symmetry group visible.

## 80. Epsilon-induction on the tree of a set, transfinite induction along the tower, and what each can and cannot carry `[P]` / `[T]` / `[X]`

**The well-founded structure `[P]`.** A finite pair-free `T ⊂ μ_{2^k}` is a hereditarily finite object: `T = X ⊔ ζX'` by colour, with `\tilde X, \tilde X'` pair-free in `μ_{2^{k−1}}`, down to points (if one colour is empty, rotate and descend). **`∈`-induction** = structural induction on this tree: *if `P` holds for points, is rotation-invariant, and `P(\tilde X) ∧ P(\tilde X') ⇒ P(X ⊔ ζX')`, then `P` holds for every finite pair-free set, at every level.*
What fits: "all four Klein components are non-zero" (§79); `e_2, h_2 ≢ 0 \bmod 4` (§51 — it needs only `e_1 ≠ 0` of the children); Lucas/type counting (§59); the energy `Ω_k(T) = Σ_{a<b}2^{v_2(t_a−t_b)}`, which is *defined* by the `∈`-recursion **`Ω_k(T) = 2Ω_{k−1}(\tilde X) + 2Ω_{k−1}(\tilde X') + |X||X'|`**, `Ω(\text{point}) = 0`.
**The invariant and its node step.** With `D_k(T) = Σ_{0<j<t}v_k(e_j(T))` (`v_k(1−ζ_{2^k}) = 1`, so `v_k = 2v_{k−1}` below) and the tie formula `v_k(α + ζβ) = 2\min(v_{k−1}α, v_{k−1}β) + [\text{tie}]` for `α, β ∈ ℤ[η]` (the two Klein components of a record, §79): non-lacunarity `(K1)` ⇐ **(TD)** `D_k ≤ Ω_k` ⇐ the **node inequality**
> `D_k(X ⊔ ζX') ≤ 2D_{k−1}(\tilde X) + 2D_{k−1}(\tilde X') + |X||X'|` at every node.
`[X]` This is exactly **(BF)** of `notes/THE_TOTAL_DEPTH_LAW_20260918.md` (previous session): the `∈`-induction was already set up there, and its node step is proved only for `|X'| = 1` and `2+2`. `[T]` `experiments/ns1006bl_node_induction.py` re-verifies it in the two-colour form: `0` violations on all `3 200` two-coloured pair-free sets of `μ_{16}` (equality `512` times), `1 425` random ones in `μ_{32}`, `377` in `μ_{64}`; the slack is always even.
With `|X'| = 2`, `e_j(T) = [a_j + ηq\,a_{j−2}] + ζ\,s\,a_{j−1}` (`a_j = e_j(X)`, `s = y_1+y_2`, `q = y_1y_2`): using only the odd component gives `D_k ≤ 2D_{k−1}(X) + (|X|+1)(2σ+1)`, which is *not* enough (`σ = v(s) ≥ 1`); the even component's cancellations `a_j + ηq\,a_{j−2}` are where the inequality is decided, and nothing here controls them.
**For families, the node step changes the dimension `[P]`/`[D]`.** By §79 a certificate at level `k` is an interleaved certificate at level `k−1` for the pair (even line, odd line), free on full fibres and locked by the section on pair-free points. So the `∈`-step for (R) maps `(n, d) ↦ (n/2, 2d)`: circle size against interleaving dimension, `n·d` constant — the bits × window hyperbola again. After `m` steps the circle is a point and the statement is linear algebra over `𝔽` about which **sections** (ternary words) are compatible:
the induction "from the horizon to the singularity" ends in the dimension-`∞` end of the ladder word / CA / MCA (§55), and the inductive hypothesis has to be a statement about `2^j`-interleaved codes with section-locked supports — stronger than MCA for lines. Pullback families need no strengthening (M3); that is why they are understood.
**Transfinite induction along the tower `[P]`/`[X]`.** Levels `k < ω`; the limit stage `ω` is `μ_{2^∞}` (characteristic `0`, the perfectoid limit of §55). Finitary statements pass to `ω` trivially (a finite set lives at a finite level), and "for every `m`" theorems (Theorem O, §51, O026 §79) are theorems at `ω` read downwards — the induction from the other end. **The induction does not continue past `ω`**: adjoining roots of a second prime (stage `ω+1`) breaks the hypothesis —
at conductor `20` the fold-injective set `\{2,5,7,8,9,16\}` has `e_3 = 0` (O026 §83). So the well-founded induction lives inside one prime's tower, and the coprime part (§76) enters only through the base field, not through the induction.

## 81. The pole lemma: a family on a line needs a window of the line to contain polygon tones `[P]` / `[T]`

Setting `(t, a) = (3, 2)` (the argument is the same for any `t` at `a = 2`). `F_ℓ(T) = \det\begin{pmatrix}u·r_0 & u·r_1\\ w·r_0 & w·r_1\end{pmatrix}` is symmetric of degree `2` in each `t_i`: `F = Σφ_{ijk}t_1^it_2^jt_3^k` over the cube `\{0,1,2\}^3`.
**Lemma (levels) `[P]`.** If `F_ℓ` vanishes on a torsion coset `(ξ_1s^{α_1}, ξ_2s^{α_2}, ξ_3s^{α_3})` then for every integer `λ` the sum of `φ_{ijk}ξ^{(i,j,k)}` over the lattice points of the cube on the plane `iα_1+jα_2+kα_3 = λ` is zero. The two extreme planes meet the cube in a vertex, an edge or a face, according to how many `α_i` vanish. Computing those faces (`sympy`), with `p_{ab} = u_aw_b − u_bw_a`:

| family | necessary condition |
|---|---|
| all three points move, same direction | `p_{01} = p_{34} = 0` |
| all three move, mixed directions | `p_{12} = p_{23} = 0` |
| one fixed point `η`, the other two opposite (kind A of §13) | `P_1(η) = 0` |
| one fixed point `η`, the other two alike | `P_0(η) = P_2(η) = 0` |
| two fixed points (kind B) | `F(ξ_1, ξ_2, ·) ≡ 0`: a node of `𝒟_ℓ`, a `2`-sparse point of the line (§70) |

where **`P_r(Y) = p_{r,r+1} − p_{r,r+2}Y + p_{r+1,r+2}Y^2 = \det\begin{pmatrix}u_r&u_{r+1}&u_{r+2}\\w_r&w_{r+1}&w_{r+2}\\Y^2&Y&1\end{pmatrix}`.**
**Reading.** Every condition says the same thing at a different scale: *a window of consecutive syndromes of the line contains a sparse combination of polygon tones.* Window of length `2`: the two words are proportional there (`p_{r,r+1} = 0` — what a two-term line does everywhere). Window of length `3`: the line contains a pure tone; it always contains two (the roots of `P_r`), the condition is that one of them is **a root of unity** — the fixed point of the mirror family.
Window of length `5`: the line contains a two-tone point; it always contains three (the three chords), the condition is that a chord has **both ends on the polygon**. The vertices of the cube are the two poles `0, ∞` of the rotation axis (`t_i → 0` or `∞`): a family exists only if the line is special as seen from the poles.
**Corollary `[P]`.** A `(3,2)` line with `p_{01}p_{34} ≠ 0`, `p_{12}p_{23} ≠ 0`, no root of unity among the roots of `P_0, P_1, P_2`, and no chord on the polygon carries **no positive-dimensional family at all**: all its certificates are isolated torsion points of `X_ℓ` (finitely many, independently of `n`, by Laurent; with an effective constant only through Aliev–Smyth).
**`[T]`** `experiments/ns1006bm_pole_lemma.py` (`14` s): the identities symbolically; on all `4 580` integer lines, **every one of the `298` lines whose scalene pair-free count grows from `n = 16` to `32` satisfies at least one condition with roots of unity — `0` exceptions**; `1 056` lines satisfy none (and do not grow). The conditions are necessary, not sufficient (`3 226` non-growing lines satisfy one): the inner levels impose more.
`[D]` For (R) this separates the two halves cleanly at this size: *families* are governed by windows of the line containing polygon tones (explicit, checkable from the Plücker coordinates), and what is left is the isolated part — statement (I).

## 82. What sits between the prime part and the coprime part of `p = κ·2^v + 1` `[P]` / `[T]` (scratch)

**The number.** `κ·2^v ≡ −1 \pmod p`: in `𝔽_p` the cofactor *is* `κ = −2^{−v}`, and the product of the two parts is `−1`, the first node of the tree (the sign). **The points.** `μ_{2^v} ∩ μ_κ = \{1\}` (the root); every `x ∈ 𝔽_p^×` is uniquely `x_{\text{tree}}·x_{\text{cop}}` with `x_{\text{tree}} = x^{aκ}`, `x_{\text{cop}} = x^{b2^v}`, where **`aκ + b2^v = 1`** (Bézout: the CRT idempotents of `ℤ/(p−1) = ℤ/2^v × ℤ/κ`). **The vectors.** `(a, b)`; and `(1, 0, …, 0, κ)`, the short vector of the base-`2` relation lattice of `p` (§72).
**The dynamics (Fitting decomposition of the fold).** On `𝔽_p^×` the fold `x ↦ x^2` is **nilpotent on the tree** (`v` folds send `μ_{2^v}` to `1`) and a **permutation of the coprime part** (`κ` odd). Hence `μ_κ = \bigcap_j(𝔽_p^×)^{2^j}`: *the coprime part is exactly the set of infinitely `2`-divisible elements* — the points with square roots of every order inside `𝔽_p` — and it is what survives all folds (the eventual image; the solenoid of §55 at the prime `p`).
The functional graph of the fold is: cycles on `μ_κ` (lengths `\mathrm{ord}_d(2)`, `d \mid κ`), with a binary tree of height `v` hanging at every cycle point — the bundle of §76 with its dynamics. The depth of `x` in that graph is `v − v_2(\log_gx)`: the number of folds needed to reach `μ_κ`.
**`[T]`** `p = 97 = 3·2^5+1`: `11·3 − 1·32 = 1`; points at depth `0..5`: `3, 3, 6, 12, 24, 48`; cycles on `μ_3`: `1 + 2`. `p = 641 = 5·2^7+1`: `77·5 − 3·128 = 1`; depths `5, 5, 10, …, 320`; cycles `1 + 4`. `p = 9·2^{17}+1`: `101945·9 − 7·2^{17} = 1`.
`[D]` For the problem: the domain lies in the nilpotent part (it folds to a point — FRI), a bad `γ` is a general element with a tree coordinate `γ^{aκ}` and a coprime coordinate `γ^{b2^v}`; exact structure can only constrain the tree coordinate (root-of-unity rows, §67), while an alias must hit a prescribed coprime coordinate as well, at cost `\log_2κ` more bits — the discount of M5 read from the other side.

## 83. The cube, its centre, its diagonals, and short lattice vectors: where the accidents are `[P]` / `[T]`

**Dictionary `[P]`.** A pair-free set is the point `x(T) ∈ \{−1,0,1\}^h` of `ℤ[ζ] = ℤ^h`, and that point *is* its centre of gravity `e_1(T) = Σx_aζ^a` (§53 D, §67). The centre of the cube is the empty set. An accident of `e_1` at the sheet `g` is **a cube point lying in the ideal lattice `Λ_g = \{a : Σa_cω^{gc} ≡ 0\}`** (index `p`): a short vector of `Λ_g` (`‖·‖_∞ = 1`, `‖·‖_2^2 =` weight). A coincidence of two bad `γ` (§67) is a **difference of two cube points** in `Λ_g`, a box vector in `\{−2..2\}^h` — this is `(★′)`.
Energy (§54): `|N(α)| ≤ ‖α‖_2^{h} = \text{weight}^{h/2}`.
**Near the centre nothing can happen `[P]`.** Weight `1`: a root of unity, a unit. Weight `2`: `±ζ^a ± ζ^b`, a chord — a unit times a power of `1−ζ`, norm a power of `2`. So **the shortest possible accident has weight `3`: a triangle whose centre of gravity (equivalently its orthocentre, §1) vanishes mod `𝔭`.**
**The diagonals `[P]`.** A diagonal (full section, weight `h`) is `2/π − 2N_I` (`π = 1−ζ`, `Σ_{a<h}ζ^a = 2/π`), so **every diagonal has `2`-adic valuation exactly `h−1`**, that of the main diagonal `2/π`, whose norm is `2^{h−1}`: all of the main diagonal's energy sits at the prime `2` and it is never an accident; the other diagonals carry the odd part `N/2^{h−1}` and are accidents iff `p` divides it. The centre of the *binary* cube `\{0,1\}^h` is `1/π`, the inverse uniformiser: outside the ring, beyond the horizon.
**`[T]`** `experiments/ns1006bn_cube_accidents.py` (`1` s, `n = 32`). All `3^{16}` cube points at `p = 97`, one sheet: accidents by weight `0, 0, 64, 288, 1280, 5408, 15680, 33600, 59392, 85216, 92960, 76096, 47200, 20608, 5312, 672` for `w = 1..16`, against the thermal `\binom{16}w2^w/p = 0.3, 4.9, 46, 300, 1441, 5284, 15096, 33966, …, 676`; total `443 776` against `(3^{16}−1)/p = 443 781`. Shortest accident: weight `3`.
The `2^{16}` diagonals: `v_2(N) = 15` for **all** of them; mean `\log_2N = 25.7` of a possible `32`, of which `15` at the prime `2` and `10.7` odd; accident sheets `10752, 4608, 4096, 1536, 1536` at `p = 97, 193, 257, 449, 641` against thermal `10810, 5433, 4080, 2335, 1636` — the deficit is the diagonals whose odd part is `< p` (`2816, 6400, 8960, 14592, 18688` of them).
`[D]` So: accidents are absent at the centre and on the first two shells (where the geometry is units and chords), begin with triangles, and are thermal by weight from there out; on the diagonals nearly half the energy is locked at the prime `2`, which is the tree's share, and only the remainder is available to `p`. The worst-case question `(K2)` / `(★′)` is how short a vector of `Λ_g` of the relevant *shape* (a record, or a difference of two centres of gravity) can be — at the prize `p^{1/h} ≈ 1.0003`, so short vectors abound and only the shape constrains.

## 84. What makes a point grow into a line or into a circle `[P]` (standard) / `[D]`

**One discriminant.** A point grows by iterating a one-parameter group `\exp(tA)`. `A` nilpotent (`ε^2 = 0`, dual numbers): `1 + tε` — a **line** (the additive group, unipotent, parabolic: two fixed points merged into one). `A` with `A^2 = −1` (complex numbers): `\cos t + i\sin t` — a **circle** (elliptic). `A^2 = +1` (split-complex): a **hyperbola** (hyperbolic). These are the Pell conics `x^2 − Dy^2 = 1` with `D < 0`, `D = 0`, `D > 0`, and Möbius maps with `\mathrm{tr}^2 − 4 < 0, = 0, > 0`;
over `𝔽_p` their groups have orders **`p+1`, `p`, `p−1`**. The line is the boundary case between circle and hyperbola — the degenerate conic, where the two fixed points of the rotation collide: a singularity. For a chord pencil through `P` (§1): `P` inside the circle is elliptic, outside hyperbolic, **on the horizon parabolic** (the tangent).
**Closing up.** Infinitesimally line and circle agree (the tangent line; `\exp` wraps the line onto the circle, kernel `2πiℤ` — where `π` and `e` enter). What turns the line into a circle is a **period**, i.e. torsion: `x^n = 1`. The line has none (order `p`, prime: no subgroups, no fold, no tree); the circle has order `p ∓ 1 = κ·2^v`, and its `2`-part is the tree. `2`-adically: `\log` identifies the principal units deep enough with an additive disc, and **the roots of unity are exactly its kernel** —
they live in the shallow shell `v(ζ_{2^k}−1) = 2^{1−k} ≤ 1`, where the exponential does not converge: the circle is the part of the neighbourhood of `1` that the line cannot see.
`[D]` **In the problem both are present and they are coupled.** The pencil parameter `γ` lives on a *line* (`u + γw`, additive, order `p`); the sets `T` live on a *circle* (the polygon, multiplicative). A certificate sends circle data to a point of the line (`γ =` a ratio of records, §67); an accident is an *additive* coincidence among *multiplicative* objects (a sum of roots of unity `≡ 0`); exact structure is what is compatible with both (pullbacks: subgroups of the circle; their `γ`'s: values of rational functions on them).
That a set cannot be structured for both operations at once is the sum–product phenomenon; (R) and (K) are, in these words, its statement for the polygon: the line meets the circle's structure only where the fold forces it.

## 85. The problem as ball packing: three packings, one product formula, and a strengthening that fails `[P]` / `[T]` / `[X]`

**(i) The `2`-adic packing: a set is a union of maximal balls `[P]`.** `2`-adically the polygon is a tree of balls: the ball around `x` of size `M` is the coset `xμ_M`, and **antipodal points are the *closest* pair** (`v(x−(−x)) = v(2)`, the largest valuation), adjacent vertices the farthest. Every `T ⊂ μ_n` is uniquely a disjoint union of **maximal balls** (cosets of `2`-power subgroups contained in `T`) — the dyadic decomposition, which is the octave normal form of §59 — and a ball has a binomial locator:
> **`L_T(Y) = ∏_{B}\big(Y^{|B|} − c_B\big)`, `c_B = x^{|B|}`.** *Pair-free ⟺ every maximal ball is a point ⟺ `T` is a packing at the finest scale* (no two points in one smallest ball). `L_T` has at most `2^{b(T)}` monomials (`b` = number of balls), supported on subset sums of the ball sizes: few large balls = lacunary = invisible to short windows; many points = dense.
**(ii) The Hamming packing.** `\{δ\text{-close words}\} = \bigcup_{|T|=t}W_T`, an arrangement of `\binom nt` subspaces of codimension `a`. At the rung they are nowhere near covering (average multiplicity `\binom ntp^{−a} ≈ 2^{−10^6}`): the space is almost empty. `ε_{mca}` asks how many of them one line can thread; a generic line threads `≤ 2N/a` (M2), and the dangerous lines run along the subspaces' common intersections `W_{T∩T'}` — alignment, not density, is the enemy.
**(iii) The lattice packing.** `(★′)` is a cube packing: two centres of gravity give the same `γ` iff a box vector lies in `Λ_g`, i.e. iff the cubes `λ + [−1,1]^{h'}`, `λ ∈ Λ_g`, overlap. In the campaign's `84`-dimensional sublattice the box has `≈ 2^{193.6}` points against covolume `p = 2^{254.9}`: generically a packing with `61` bits of room (O026 §157); certifying it is the SVP computation.
**`[T]`** `experiments/ns1006bo_ball_packing.py` (`8` s): the product formula exactly, on all `32 767` subsets of `μ_{16}` containing `1` and on `3 800` random sets with planted balls in `μ_{32}, μ_{64}`.
`[X]` **Generalised non-lacunarity is false.** The natural strengthening of `(K1)` — *the support of `L_T` is exactly the set of subset sums of its ball sizes* — fails in `612` of the `32 767` cases at `n = 16` (`10/3000` at `32`, `1/800` at `64`). Smallest: `T = \{1, ζ^2\} ∪ \{±ζ\}`: `e_2 = ζ^2 − ζ^2 = 0`, the chord `1ζ^2` cancelling against the diameter `±ζ` (a perpendicular pair, the (Π) of §2 and the criterion of §9).
So balls of *different* sizes can interfere; what is conjectured is only that points do not interfere with points (`(K1)`), and what is proved is that balls of one size do not (a pullback of a pair-free set inherits its non-vanishing). This is why (R) has to be stated with "pair-free part" and "pullback part" kept separate, and why mixed sets carry the certificates that are neither periodic nor generic (the defects, §74).

## 86. The census as a tiling of the cube one dimension below, and the Hamming radius of the budget `[P]` / `[T]` (scratch) / `[D]`

**The cube below.** At the step, certificates are pullbacks of subsets `S` of the folded circle `μ_{\hat n}` (`\hat n = n/M = 128`): vertices of `\{0,1\}^{\hat n}`, on the layer `|S| = s = \hat n/2 − \hat a` (`\hat a = a/M`, the folded rung). **The Hamming radius is `s`, the folded number of errors; the rung is its complement to the equator, `\hat a = \hat n/2 − s`.** The census of all admissible sizes is a Hamming ball around `∅` (equivalently around the full set).
**The budget is a Hamming ball of radius between `62` and `63` `[T]`.** `ε^*p = 2^{126.857} = 0.4528·2^{128}`: slightly less than half of the cube. Balls around `∅` in `\{0,1\}^{128}`: radius `62`: `2^{126.662}` (`0.3955` of the cube); **radius `63`: `2^{126.895}` (`0.4648`)** — which is exactly Theorem 9's foldable bound `Σ_{\hat a ≥ 1}\binom{128}{64−\hat a}` of §25; radius `64`: `2^{127.098}`.
So the `0.04` bits of §25/§65 are: *the budget falls just short of the Hamming ball of radius `\hat n/2 − 1` in the cube of the folded circle.* The prize is safe at `8193` only because one line does not thread the whole ball but about `1.35` of its outer layers (`0.089` of the cube).
**The tiling `[P]`.** On the plain two-term line the map `S ↦ γ(S)` (a centre of gravity, §67) is constant exactly on the sets with the same pair-free part `W`, so the layer is tiled: **`\binom{\hat n}{s} = Σ_w\binom{\hat n/2}{w}2^w\binom{\hat n/2 − w}{(s−w)/2}`** — the coefficient of `x^s` in `(1+2x+x^2)^{\hat n/2}` (§59). A tile is (ternary word `W`) × (a **Hamming sphere of radius `q = (s−w)/2` in the pair-cube `\{0,1\}^{\hat n/2−w}`, the cube one further dimension below**): its radius is the number of antipodal pairs, the part of `S` that the next fold swallows.
The number of bad `γ` is the number of tiles, `2^{100.4}` for `s = 62, 63, 64`, the largest tiles having radius `30`–`31` pair-swaps. The adversary's gain from `2^{100}` (plain line) to `2^{124.5}` (the census-bearing pencils, "fibre one", O026 §123) is **un-tiling**: choosing the functional so that the tiles shrink to points.
`[D]` Parametric form: the step `M` is where the Hamming ball of radius `\hat n/2 − 1` in `\{0,1\}^{n/M}` is comparable to `ε^*p`, i.e. `n/M ≈ A + 1`; the knife-edge at the prize is the statement that `A + 1.143 = 128` is a power of two.

## 87. Lines closing into circles at infinity: the pencil lives on `ℙ^1`, and the fold of a line is the tangent double-angle map `[P]` / `[T]` (scratch) / `[D]`

**A line plus its point at infinity is a circle `[P]`.** The pencil `u + γw` is a projective line: `γ = ∞` is the word `w`, and `ε_{mca}` is invariant under Möbius reparametrisation `(u,w) ↦ (αu+βw, γ'u+δw)`. So the bad set is a subset of `ℙ^1(𝔽_p)`, `p+1` points — the line was a circle all along. Lines are the circles through `∞` (inversive geometry); in the disc model a horocycle is a circle whose centre has reached the horizon (§84: the parabolic case between elliptic and hyperbolic).
**The line can then be folded `[P]`/`[T]`.** The Cayley map `z = (1+iγ)/(1−iγ)` carries `ℙ^1` to the multiplicative picture, and the fold `z ↦ z^2` becomes **`γ ↦ 2γ/(1−γ^2)`, the double-angle formula for the tangent** (checked on all `98` points of `ℙ^1(𝔽_{97})`, `i = 22`). If `i ∈ 𝔽_p` (the prize case) `ℙ^1(𝔽_p) = 𝔽_p^× ∪ \{0,∞\}`, `p+1 = (p−1)+2`: the folded line is the split circle with its two poles, and carries the tree of height `v`.
If `i ∉ 𝔽_p` the same map identifies `ℙ^1(𝔽_p)` with the true circle `x^2+y^2 = 1` of order `p+1` (stereographic projection) — for `p = 2^{31}−1` this *is* the domain of circle-based STARKs (from memory: Haböck–Levit–Papini), folds `(x,y) ↦ x` and `x ↦ 2x^2−1`. For a prime `κ2^v+1` the true circle has `p+1 = 2(κ2^{v−1}+1)` points and a tree of height `1`: the two circles over `𝔽_p` trade their trees.
**What it says here `[T]`/`[D]`.** (i) The certificate quadric of §64/§70 is `ℙ^1 × ℙ^1` with coordinates (`γ`, phantom point `m`): **(the pencil's line) × (the domain's circle), both closed at infinity** — the two rulings. (ii) The bad set inherits the rotations that preserve the line: on the two-term line `(e_0 \mid e_2)` the `40` bad `γ` are **`5` cosets of `μ_8`** (`γ(ηS) = ηγ(S)`); on the mirror line the exponent-sum condition cuts the symmetry down to `±1` (the `448` are not `μ_{16}`-closed).
(iii) Over `ℂ` the compactified `γ`-line is the same Riemann sphere on which the polygon is the equator: the window-sliding path of §68 runs from inside the equator to outside through a point on it, and `J` is the reflection in the equator.
`[D]` So "lines folding into circles toward infinity" is exact: at infinity the additive and the multiplicative pictures are one sphere with one marked point (line) or two (circle); separating the double point at `∞` into `0` and `∞` is the passage from `𝔾_a` to `𝔾_m`, and the tree appears on whichever circle has the `2`-power order.

## 88. Sphere packing on the Riemann sphere: one sphere per place, and where the packing actually lives `[P]` / `[T]` (scratch) / `[X]`

The bad `γ`'s of a line are points of `ℙ^1(K)`, `K = ℚ(ζ_{\hat n})`; every place `v` of `K` gives a Riemann sphere `ℙ^1(K_v)` with its chordal metric `δ_v`, and for `γ ≠ γ'` the product formula reads **`Σ_vd_v\log δ_v(γ,γ') = −d\,(h(γ)+h(γ'))`**: the total repulsion between two points, summed over all the spheres, is fixed by their heights.
**At a split prime `𝔭`: a tiling into `p+1` discs `[P]`.** `ℙ^1(K_𝔭)` is the disjoint union of `p+1` residue discs (the branches at the Gauss point), and two bad `γ` collide in `𝔽_p` iff they lie in one disc (`δ_𝔭 < 1`). So `(★′)` is a **packing: at most one bad `γ` per disc**, and the budget says the occupied discs are a fraction `≤ 2^{−128}` of the sphere.
`[X]` The product formula does not enforce it: a collision at `𝔭` costs `\log p` of repulsion, affordable as soon as `h(γ)+h(γ') ≥ \log p/d` (`≈ 2` bits per point at the prize, against heights of tens of bits) — the quantum of §54 once more.
**At the prime `2`:** three discs at the first level (`ℙ^1(𝔽_2)`), then the tree; a centre of gravity `e_1(S)` lies in the disc of `1` or of `0` according to the parity of `|S|`.
**At an archimedean place the points are *not* packed `[T]`.** For the folded circle `μ_{16}`: the `3^8 = 6561` centres of gravity of the ternary cube, seen at one embedding, fill a **regular `16`-gon** — the zonogon `Σ_a[−ζ^a, ζ^a]`, circumradius `1/\sin(π/16) = 5.126`, apothem `5.027`, both attained — with minimum distance `0.019` between distinct points: the cube projects onto the polygon, and crowds it (`2^{100}` points in a `128`-gon of radius `41` at the prize).
**The packing lives in the product of all the spheres `[P]`/`[T]`.** Under the Minkowski embedding `1, ζ, …, ζ^{d−1}` are orthogonal of length `\sqrt d` (Gram matrix `d·I`, checked): `ℤ[ζ] = \sqrt d\,ℤ^{d}`, a *cubic* lattice, the ternary cube is an honest cube in it, and distinct centres of gravity are at distance `≥ \sqrt d` (`2.828` for `d = 8`, attained).
So no single Riemann sphere sees the packing: at `∞` each sphere sees the shadow of a cube (a polygon), at `𝔭` each sphere sees occupied discs, and the statement that the two pictures are compatible — a cube point of `\sqrt dℤ^d` landing in a prescribed disc — is `(K)`.
`[D]` Majorana's picture (§64) is the same sphere used the other way: there the stars of a locator sit on the equator; here the values `γ` of a pencil sit on the sphere, and `J` reflects them in the equator (§68).

## 89. Accidents live on a surface, and the rate is a ratio of geometric series: the sphere formula `[P]` / `[T]` (scratch)

**The surface `[P]`.** For a fixed `T`, the pair `(L_Tu, L_Tw)` is a point of `ℙ^{2a−1}(𝔽_p)` (an `a × 2` matrix up to scale), uniform when the line is. `T` pierces (at some `γ ∈ ℙ^1`, the point `γ = ∞` included) iff the matrix has rank `1`, i.e. iff the point lies **on the Segre variety `ℙ^{a−1} × ℙ^1`** — for `a = 2` the quadric surface `ℙ^1 × ℙ^1 ⊂ ℙ^3`, the certificate quadric of §64/§70/§87: (the pencil's line) × (a point of the window). Accidents are the `𝔽_p`-points *of the surface*; everything off it is rank `2`.
**The rate is a ratio of point counts, each a geometric series `[P]`/`[T]`.** `|ℙ^{m−1}(𝔽_p)| = [m]_p = 1 + p + ⋯ + p^{m−1}`, the Riemann sphere itself being `[2]_p = 1 + p`. Hence
> **`P_a = \dfrac{|ℙ^{a−1}|·|ℙ^1|}{|ℙ^{2a−1}|} = \dfrac{[a]_p[2]_p}{[2a]_p} = \dfrac{1+p}{1+p^a} = p^{1−a}(1+p^{−1})(1 − p^{−a} + p^{−2a} − ⋯)`**, and the expected number of piercing sets of a uniform line is `\binom nt(1+p)/(1+p^a)`.
Checked by brute force (`p = 3, 5`, `a = 2, 3`: `16/40`, `36/156`, `52/364`, `186/3906`). It refines §62: the affine count `\binom ntp(p^a−1)/p^{2a}` is this minus the point `γ = ∞` (`83.399 = 82.548 + 0.851` at `n = 16`, `a = 2`, `p = 97`; measured `82.60` for finite `γ`). For `d+1` words the surface is `ℙ^{a−1} × ℙ^d` and `P = [a]_p[d+1]_p/[a(d+1)]_p`.
**Inflating the sphere `[P]`.** Each term `p^j` of `[m]_p` is a cell `𝔸^j`: projective space is built by attaching one cell per dimension, the horizon of each stage being the whole previous stage (`ℙ^{m−1} = 𝔸^{m−1} ⊔ ℙ^{m−2}`, §10). By Weil the same series is the Poincaré polynomial of `ℙ^{m−1}(ℂ)` at `t^2 = p`: `1 + t^2 + ⋯ + t^{2(m−1)}` — one sphere `S^{2j}` per term. Raising the rung by one inflates the ambient space by two cells and the surface by one: the rate drops by a factor `≈ p`. At `a = 1` the surface is everything (`P = 1`: capacity).
**The archimedean version, with `π`.** Replace counts by volumes, `\mathrm{vol}\,ℙ^{m−1}(ℂ) = π^{m−1}/(m−1)!`: the density of near-rank-one matrices at resolution `ε` (§63) is `\frac{(2a−1)!}{(a−1)!\,π^{a−1}}\,ε^{2(a−1)}(1+o(1))` — the same three spaces, the prime replaced by the resolution, the `q`-integers by `π^j/j!` (`1, 1.91, 6.08` for `a = 1,2,3`).
`[D]` So yes: accidents live on a surface — the Segre surface of rank-one windows — and appear or disappear as the ambient sphere is inflated rung by rung; the geometric series is the cell structure of that inflation. What this does not touch is the adversarial line, for which the point `(L_Tu, L_Tw)` is not uniform: the structured families are the lines whose points are *forced* onto the surface for many `T` at once (§69).

## 90. The frequency of the sphere and its surface tension `[P]` / `[D]`

**Frequency `[P]`.** The syndrome space is `\mathrm{Sym}^{N−1}(ℂ^2)`, spin `j = (N−1)/2` (§64): a sphere carrying `N = 2j+1` states, i.e. band-limited to degree `N−1` — for integer `j` the spherical harmonics of degree `j`, Laplace eigenvalue `j(j+1)`. **The frequency of the sphere is `N`**, its Planck cell (Rayleigh length) `≈ 1/N`; a tone is a coherent state, one cell wide.
The polygon has spacing `1/n = (1−ρ)/N`: **the grid is finer than the Rayleigh length by the factor `1/(1−ρ)`** (`2` at rate `½`) — decoding is super-resolution of spikes on a sub-Rayleigh grid, and the rung `a = N − t` is the oversampling: the number of band frequencies in excess of the number of spikes. Each fold halves `N` and `n` together: the ratio, hence the rate, is the invariant (M3).
**Surface tension `[D]`, with exact numbers.** (i) *Isoperimetry of the cube below.* Certificates at the step sit on the top layers of the Hamming ball in `\{0,1\}^{\hat n}` (§86), its **surface**: cube/equator `= 2^{128}/\binom{128}{64} = 14.20 ≈ \sqrt{64π} = 14.18`; ball of radius `63` / its surface layer `= 6.71`; budget / `\binom{128}{62} = 6.84`.
The margin is the statement that a line carries `1.35` surface layers while the budget holds `6.84`: **what keeps the rung safe is the ratio of volume to surface, the Gaussian constant `\sqrt{π\hat n/2}` of §61** — the "surface tension" of the halo drawn around `δ^*`.
(ii) *Young–Laplace form of the answer.* The step is where the ternary census `3^{n/2M}` meets the budget: `c\,n/M = A` with `c = \tfrac12\log_23`, and the campaign's closed form is `a^* − 1 =` the smallest power of two `≥ c\,n/A` (`c\,n/A = 6550.6 → 8192`). Compare `R = 2γ_s/Δp`: **radius = surface tension / pressure, with `γ_s = c\,n` bits (the entropy of the ternary census per unit of `1/M`, i.e. per unit curvature) and pressure `A = \log_2(ε^*p)`**;
the octave rounding puts `a^*−1` in `[c\,n/A, 2c\,n/A)`. More pressure (a larger field) shrinks the bubble towards capacity like `1/A` (§65); the knife-edge of the prize is a bubble whose Laplace radius (`6550`) sits just under the next octave.
`[D]` Both readings are formal but carry exact constants; neither is a proof of anything. They say the same as §86: `δ^*` is decided on a surface, at the scale of the Gaussian correction.

## 91. The butterfly inequality is false `[X]` / `[P]` / `[T]`

Asked to prove (BF) at a node with two odd points. **It cannot be proved: it is false.**
**Counterexample `[T]`.** `T = \{4,7,8,12,18,26,28,34,47,54\} ⊂ ℤ/64`, `S =` its even part (`8` points), `U = \{7, 47\}`: `v(e_j(T)) = (6,0,10,14,14,14,10,0,6)`, so **`D(T) = 74 > D(S) + D(U) + |S||U| = 48 + 8 + 16 = 72`.** The valuations were computed twice, by division by `1−ζ` and as `v_2` of the norm (fold ladder), with the same result. (TD) itself holds there with room: `D(T) = 74 ≤ Ω(T) = 144`; the children have slack (`D(S) = 48`, `Ω(S) = 120`) and (BF) wrongly charges the parent against their `D` instead of their `Ω`.
Extent (`experiments/ns1006bp_bf_refuted.py`, `25` s): at `n = 32`, `|U| = 2`, **all `91 840` nodes up to rotation satisfy (BF)** — conductor `64` is the first failure; at `n = 64`: `2` violations (excess `4`) in `2 500` random nodes with `|U| = 2`, none found with `|U| = 3, 4`; **(TD): `0` violations throughout.** The earlier checks (`THE_TOTAL_DEPTH_LAW` §3½; §80 here) sampled too thinly at conductor `64` to meet them.
**The exact structure at `|U| = 2` `[P]`.** With `U = \{x_1, x_2\}`, `α_i = v(e_i(S))`, `β = v(x_1+x_2)`, and `ρ^2 = ω = −x_1x_2` (`±ρ` is the antipodal pair on the diameter parallel to the chord `x_1x_2`):
> **`v(e_j(T)) = \min(δ_j,\ β + α_{j−1}) + [δ_j = β + α_{j−1}]`, `δ_j = v\big(e_j(S) − ω\,e_{j−2}(S)\big) = v\big(e_j(S ∪ \{±ρ\})\big)`.**
(From (NT): `e_j(T) = c_j − πb_1a_{j−1}` with `c_j = d_j + b_1a_{j−1}`, all of `c_j, d_j, b_1a_{j−1}` of even valuation, leading coefficients in `𝔽_2` cancelling at a tie.) In the counterexample `α = (0,6,8,6,8,6,8,6,0)`, `β = 8`, `δ = (6,0,10,\mathbf{20},14,\mathbf{20},10,0,6)`: the records of `S` with the pair `±ρ` attached are much deeper (`20`) than those of `S` (`8`), and `D(S)` does not see it.
**Consequence for the `∈`-induction (§80).** (TD) survives every test, but **its node step is not (BF)**, and no inequality in `D` of the children alone can be: the parent's depth is governed by the depths of `S ∪ \{±ρ\}` — a set *with* an antipodal pair, whose records may even vanish (`δ = ∞` occurs) — capped by `β + α_{j−1}`. An inductive invariant has to control `v(e_j(S) − ωe_{j−2}(S))` for all roots of unity `ω`, i.e. the distance from the record sequence of `S` to a two-step geometric recursion — more than (TD), less than the full valuation data.
This retracts the programme "(TD) ⇐ (BF) at every node" of `THE_TOTAL_DEPTH_LAW` §3½; Theorems 1 and 2 there (`|U| = 1`, `2+2`) remain true as stated.

## 92. Unfolding the prime from the base to the polygon: what the short vectors are at every level `[P]` / `[T]`

**The lattices.** At level `d = 2^{k−1}` the prime above `p` is `Λ_d = \{a ∈ ℤ^d : Σa_cω_d^c ≡ 0\}`, index `p`, in the cubic lattice `\sqrt d\,ℤ^d` (§88); `Λ_d ⊂ Λ_{2d}` (even positions), so short vectors persist upward. Folding down is the relative norm (§54), which squares the coordinate scale and halves the dimension; **unfolding takes the square root of the length.**
**`[T]`** `experiments/ns1006bq_short_vectors_tower.py` (LLL; exact for small `d`, an upper bound beyond). `p = 1179649`: `d = 1`: `p`; `d = 2`: `(993, −440)`, `993^2 + 440^2 = p` (Fermat's two squares: length exactly `\sqrt p`); `d = 4`: `(12, 23, −20, −4)`, length `33.0` (`p^{1/4} = 32.96`); `d = 8`: `(1,−2,4,−1,4,2,−2,0)`, length `6.78` (`p^{1/8} = 5.74`); `d = 16`: coordinates `≤ 2`; `d = 32, 64`: **coordinates `0, ±1`**, weights `8, 4` (length `2.00` at `d = 64`: four signed roots of unity summing to `0` mod `p`).
A `40`-bit prime: `\sqrt p = 2^{20}` exactly at `d = 2`, then `1024.0, 39.2, 7.4, 5.0, 3.5`. **While `d < \log_2p`: (bits per coordinate) × (number of coordinates) `≈ \log_2p`** (`20.2, 19.9, 18.3, 18.6` for `d = 1,2,4,8`) — the determinant, and the same hyperbola as bits × window.
**Two regimes `[P]`.** *Dense* (`d ≲ \log_2p`): the short vectors fill their coordinates, size `p^{1/d}` (Minkowski). *Sparse* (`d ≫ \log_2p`): coordinates saturate at `±1` and the short vectors are **cube points of small weight**, the weight `w` being fixed by counting, `\binom dw2^w ≈ p` — i.e. they *are* the accidents of centres of gravity (§83). Weights `1, 2` are impossible (units and chords), so the limit as the domain grows to the whole group `𝔽_p^×` is **weight `3`: `g^a + g^b = g^c`, the addition table of the field in multiplicative coordinates (Zech logarithms).**
"Multiplication is addition with itself": on the polygon a product is a sum of exponents and the fold is `e ↦ e + e`; the lattice `Λ_d` is the record of how the field's *addition* looks in those coordinates, and its shortest members are the cheapest additive coincidences: `x + x = 2x` (the vector `(2, −1)`, present when `2` is a vertex — Fermat primes, and `8` for Goldilocks, §72), then `x + y = z`, then longer signed sums.
**At the prize `[T]` (counting).** `d = 2^{19}`: the first weight with `\binom dw2^w ≥ p` is **`w = 15`**; below that a pair-free set generically has no sheet on which its centre of gravity vanishes. On the folded circles, where the census lives, **the whole cube is smaller than `p`: `3^{64} = 2^{101.4}` on `μ_{128}` (`d = 64`) and `3^{128} = 2^{202.9}` on `μ_{256}` (`d = 128`) — generically *no* cube point lies in the lattice at all**, which is why distinctness of centres of gravity on `μ_{128}` is the generic case and `(★′)` is an absence statement with room to spare.
`[D]` So unfolding from the base: `p`, then two squares, then vectors whose coordinates shrink by square roots until they are single signs, then fewer and fewer signs — down to three. The prize polygon sits deep in the sparse regime, its census circle `μ_{128}` in the regime where nothing short exists generically; `(K)` is the statement that the *structured* vectors (records, differences of centres of gravity) are no exception.

## 93. Energy and surface tension of a point divisible by a larger prime `[P]` / `[T]` (scratch) / `[D]`

**Energy is conserved; the prime takes a share `[P]`/`[T]`.** The energy of a point `α` is archimedean and fixed by the set: `E(α) = \log_2|N(α)| = Σ_g\log_2|α^g|`. The ledger (§61) splits it as **`E = (\text{depth at } 2) + Σ_p(\text{sheets at } p)·\log_2p + \log_2(\text{cofactor})`**. Divisibility by a prime above a *larger* `p` does not raise `E`; it needs `E ≥ \log_2p` (the quantum) and takes that much out of the cofactor.
On the `99 150` records of `μ_{32}` (mean energy `13.34` bits, of which `1.34` at the prime `2`): accident records have the *same* mean energy at every `p` (`13.4, 13.3, 13.1, 13.4, 13.2, 13.2` for `p = 97 … 1153`), while the mean cofactor falls as the prime grows (`4.18, 3.56, 3.22, 2.81, 2.30, 1.50` bits) and the share of **ground states**, `N(α) = 2^{\text{depth}}·p` exactly (the record generates the prime ideal up to the prime above `2`), rises from `53\%` to `77\%`.
The limit is §72's Goldilocks trinomial: all of the energy is one prime.
**Surface tension = entropy per point; the critical nucleus `[P]`/`[D]`.** Accidents are thermal (§62, §83): in a class of `2^S` configurations the expected number divisible at a given sheet is `2^{S − \log_2p}` — a Boltzmann weight with energy cost `\log_2p` (in bits, temperature `1`). For sparse sets of `w` points on a polygon of `d` fibres, `S(w) = \log_2[\binom dw2^w]`, and the marginal entropy **`σ = dS/dw ≈ \log_2(2d/w)` bits per point** plays the role of a surface tension: a set must reach the
**critical size `w^* = \log_2p/σ`** before divisibility by `p` becomes possible at all (`w^* = 15`, `σ ≈ 16` at the prize polygon, §92). A larger prime raises the barrier linearly in `\log p` and leaves `σ` unchanged: bigger nuclei, same tension.
**Free energy of a line.** `F(a) = (a−1)\log_2p − \log_2\binom n{N−a}`: each window row beyond the one that defines `γ` costs a quantum (§67's price list), the entropy is that of the sets. Aliases exist iff `F < 0`, i.e. `a < a_0 = n/\log_2p` (§65); at the prize rung `F ≈ +1.04·10^6` bits. Exact structure is what has **zero cost**: rows that are empty or root-of-unity (cost `\log_2n`), so its free energy is `−S` of the periodic class, and the budget `A` is the pressure it is held against (§90).
`[D]` In one picture: a point carries a fixed energy; primes are quanta drawn from it; the tree (the prime `2`) draws first (depth), a large prime draws one quantum if the point has it to give and the class is large enough to find such a point; what is left is the cofactor. Surface tension is the entropy that each added point brings, and it is the same for every prime.

## 94. "The troubling lines fail to become a circle": the discriminant of the folded pencil `[P]` / `[T]` / `[X]`

**The folded pencil is a conic `[P]`** (O026 §111). One fold is the norm `s(Y) ↦ s(Y)s(−Y)`; a pencil `u + γw` becomes `N(u) + γM + γ^2N(w)`, `M = u(Y)w(−Y) + u(−Y)w(Y)`: the Veronese point `(1, γ, γ^2)` — a line becomes a circle. Its discriminant is a perfect square,
> **`M^2 − 4N(u)N(w) = \big(u(Y)w(−Y) − u(−Y)w(Y)\big)^2`.**
So the conic is degenerate in exactly two ways: **`u/w` even** in `Y` (discriminant `0`: a **double line** — the pencil is the pullback of a pencil one level down, and stays a line under the fold; e.g. `1 + γY^M`, `M` even) or **`u/w` odd** (`M = 0`: a line in `γ^2` — the pencil is anti-invariant under the deck transformation `Y ↦ −Y`; e.g. the mirror line `1 + γ(Y + Y^{N−1})`, odd-gap two-term lines). Otherwise the folded pencil is a genuine conic.
**`[T]`** `experiments/ns1006br_conic_degeneracy.py`. All `364` two- and three-term lines at `n = 16`, `k = 8` (exact regime), rungs `a = 2, 3, 4`: **the `192` lines whose folded pencil is a genuine conic carry no bad `γ` at all, at any rung; every line with a bad `γ` is degenerate** — double lines carry `4, 4, 62` (`a = 4, 3, 2`), lines in `γ^2` carry `0, 0, 448`. On this family the intuition is exact: the troubling lines are the ones that fail to become a circle.
`[X]` **It is not a theorem.** On the `4 580` integer lines at `(t,a) = (3,2)`, `n = 32`: `593` lines with a *genuine* folded conic exceed the free budget (up to `155` bad `γ`). They are lines through a **sparse point**: `467` have a vanishing consecutive Plücker coordinate (a tone at a pole `0` or `∞`, §81), the other `126` contain a tone of the polygon (e.g. `u = (1,1,1,1,1)`, the tone at `x = 1`).
So the statement that survives is: *beyond the free budget a line either fails to become a circle under the fold (its ratio `u/w` is even or odd), or it passes through a sparse point* — the second alternative being what dominates when `N` is tiny (rate `≈ 1`) and what the block theorem and the pole lemma handle. At the prize rung the census-bearing pencils of O026 §123 are of the first kind.
`[D]` Why it should be so: a genuine conic meets the hyperplane arrangement of the folded certificates with Bézout multiplicity `2` per fold (O026 §111(d)), but the fold destroys the window condition of a general line (§111(c)); only a pencil that descends as a *line* keeps its certificates through the fold (M3). "Failing to become a circle" is M3's hypothesis read on the line instead of on the sets.

## 95. Sparse points as the poles of the sphere: an exact dictionary, and a criterion that does not discriminate `[P]` / `[T]` / `[X]`

**Dictionary `[P]`.** On the sphere of tones the rotation axis has poles `0` and `∞`. **The coordinate frame of the syndrome space is the pair of osculating flags of the moment curve at the two poles**: `e_0` is the tone at `0`, `⟨e_0,…,e_j⟩` the `j`-th osculating space there; `e_{N−1}` the tone at `∞`, `⟨e_{N−1−j},…,e_{N−1}⟩` its osculating spaces. A vector with few non-zero coordinates is a *sparse point whose tones sit at the poles, with multiplicity*.
The rotations `x ↦ λx` act by `\mathrm{diag}(1, λ, …, λ^{N−1})`, and **their fixed points on the space of lines are the coordinate planes `⟨e_i, e_j⟩` — the two-term lines**: the Proth-shape lines are the lines fixed by the rotation of the sphere, which is why their bad sets are unions of rotation orbits (§87).
Every condition of the pole lemma (§81) is of one kind: *the line meets a flat spanned by polygon tones and osculating spaces at the poles, of total dimension `N−2`* — `p_{34} = 0`: it meets `⟨e_0,e_1,e_2⟩`; `P_1(η) = 0`: it meets `⟨\mathrm{tone}_η, e_0, e_4⟩` (a `3`-sparse point with two of its tones at the poles); a node: `⟨\mathrm{tone}_x, \mathrm{tone}_y\rangle`. For a family in which all points rotate together (`T_s = sT_0`) the argument is equivariance:
`F_ℓ(sT_0) = 0` for all `s` forces `T_0` to pierce every weight-homogeneous piece `Σ_{i+j=c}p_{ij}m_{ij}` of the line separately, and the extreme weights are `p_{01}` and `p_{N−2,N−1}`.
**`[T]`** `experiments/ns1006bs_poles.py` and scratch. Of the `593` lines of §94 (genuine folded conic, beyond the free budget): `343` have first- or second-order contact with the moment curve at a pole or a vertex (contain a tone, meet a tangent line, or meet an osculating plane at a pole); `186` more have a `2`-sparse point with both tones among poles and vertices; `64` neither.
`[X]` **As a criterion this does not discriminate on integer lines.** Control: among `300` *calm* genuine-conic lines, `185` have such contact and `41` a `2`-sparse point (troubling: `177` and `97` of `300`); and the weakest form — meeting one of the `45 892` planes spanned by three generalised tones — holds for `60/60` troubling **and** `60/60` calm lines. For lines with coordinates in `\{−1,0,1\}` the frame *is* the polar frame, so almost every such line is special at the poles;
only the `2`-sparse condition is enriched (`32\%` vs `14\%`). The dictionary is exact; the hoped-for characterisation "troubling = meets the poles" is not supported at `(3,2)`. What did separate cleanly was §94's discriminant on the window-dominated family.

## 96. Which axis is folded, what happens to sets and cosets, and where the butterfly inequality loses its room `[P]` / `[T]` / `[C]`

**Two kinds of fold `[P]`.** The circle has two kinds of involution. The **half-turn** `z ↦ −z` has no fixed point; its quotient is a circle (`z ↦ z^2`), every fibre is a pair, and a set is described fibre by fibre by four states — empty, `+`, `−`, both: *ternary plus the pair*. A **mirror** `z ↦ \bar z` has two fixed points (the vertices on its axis); its quotient is a segment (`z ↦ z+\bar z`); on the axis the alphabet is *binary* (present / absent), elsewhere ternary plus the pair.
The half-turn is the product of two perpendicular mirrors; circle-based STARKs fold by mirrors, alternating the axis (`(x,y) ↦ x`, then `x ↦ 2x^2−1`), we fold by the half-turn. After any fold the image is a plain set — *binary* — which the next fold re-reads in its own fibres — *ternary* again. The pullbacks of the two kinds are the two exact families of this note: **periodic sets** (invariant under the half-turn; locator in `Y^2`) and **mirror-symmetric sets** (invariant under a reflection; self-reciprocal locator) — and the two degenerate conics of §94.
**Sets and cosets under the half-turn fold `[P]`/`[T]`.** A ball `xμ_M` folds onto the ball `x^2μ_{M/2}`, two-to-one; an antipodal pair folds to a point; a point to a point. **But the fold can create pairs: two pair-free points that are quarter-turn partners, `x` and `±ix`, fold to an antipodal pair.** `T` survives `j` folds as a set of `|T|` points iff it has at most one point in every coset of `μ_{2^j}` (checked on `2 000` random sets) —
such sets are sections of the `2^j`-fold cover, an alphabet of `2^j + 1` letters per coset (`3, 5, 9, …`), collapsing to binary after the folds. So the oscillation is: *ternary* (signs over the first fold) → *binary* (the folded set) → *ternary plus pairs* (the folded set over the second fold), and the pairs that appear at the second reading are exactly the quarter-turn partners of the original set.
**This is where (BF) loses its room `[T]`/`[C]`.** `experiments/ns1006bt_fold_creates_pairs.py` and scratch, `n = 64`. Nodes with `|S| = 8`, `|U| = 2`, by the number `q(S)` of quarter-turn pairs in `S`: `q = 0`: excess `D(T) − [D(S)+D(U)+|S||U|] ≤ −16` on `250` nodes (mean `−40`); `q = 1`: `≤ −6`; `q = 2`: a violation (`+2`). With `|S| = 4..8`, `|U| = 2, 3`, `500` nodes per class: **no violation and maximal excess `0` whenever `q(S) ≤ 1`; violations (`+2`, `+4`) only with `q(S) ≥ 2`.** All three counterexamples of §91 have `q(S) = 2`.
`[C]` So the obstruction to the node inequality is not the first fold but the second: the children of a node are pair-free, their squares need not be, and the depth that (BF) fails to account for is the depth of records of sets with *created* pairs (§91's `S ∪ \{±ρ\}`). A corrected node statement should carry `q` — the number of pairs the next fold will create — alongside `D`.

## 97. The sum of all waves, their frequencies, and rotation `[P]` / `[T]` (scratch)

**Waves are the eigenfunctions of rotation `[P]`.** The wave of frequency `j` is `χ_j(x) = x^j`; the rotation `x ↦ ζx` multiplies it by `ζ^j`. *Frequency = the eigenvalue exponent of the rotation* (angular momentum, winding number); the rotation operator is `ζ^{F}`, `F` the frequency operator. Dually a point `x = ζ^e` is, as a function of `j`, a wave of frequency `e`: **position on the circle = slope of the phase across the window** (shift theorem). A syndrome sequence `S_j = Σ_{e∈T}c_eζ^{ej}` is a sum of `|T|` waves in `j`, and decoding is spectral estimation.
Rotating `T` modulates the window (`S_j ↦ ζ^{cj}S_j`); sliding the window rotates each amplitude (`c_e ↦ ζ^{ej_0}c_e`): the two generate the phase space of §28.
**The sum of all waves is a point `[P]`/`[T]`.** `Σ_{j<n}x^j = n·δ_{x=1}`: every wave adds at the vertex `1`, they cancel everywhere else; the spectrum of a point is flat (perfect localisation = all frequencies at once). It is the trace of the rotation carrying `1` to `x`. By parity (`n = 16` checked): **even waves** (those that descend through the fold, `χ_{2j}(x) = χ_j(x^2)`) sum to `\tfrac n2(δ_1 + δ_{−1})`; **odd waves** (new at this level, anti-invariant under the half-turn) sum to `\tfrac n2(δ_1 − δ_{−1})` —
the Ramanujan sum, i.e. the trace `ℚ(ζ) → ℚ`: `h` at `1`, `−h` at `−1`, `0` elsewhere. So the spike is *half symmetric part plus half sign part*: the parity/sign decomposition of §79 applied to `δ_1`. The sum of all frequencies is `n(n−1)/2 ≡ n/2`: the product of all vertices is `−1`, the half-turn.
**The window's sum is the geometric series.** `Σ_{j<N}x^j = (1−x^N)/(1−x)` (Dirichlet kernel): for `N = n/2` it is `n/2` at `1`, `0` at the other even vertices, and **`2/(1−x)` at the odd vertices** — the inverse uniformiser (§11), of modulus `1/\sin(πe/n)`; at the neighbour of `1` this is `5.126` for `n = 16`, the circumradius of the zonogon of centres of gravity (§88): the same number, `2/|1−ζ|`.
**The waves of a set are the logarithmic derivative of its locator `[P]`.** `Σ_{j≥0}p_j(T)Y^j = Σ_{x∈T}\frac1{1−xY}`: each point contributes its geometric series; this is `−Y\frac{d}{dY}\log` of the locator — Newton's identities, the passage from the additive data (waves, power sums) to the multiplicative data (records). A pullback `π_M^{−1}(S)` has waves only at multiples of `M` (`p_j = M\,p_{j/M}(S)` or `0`; checked: the `μ_4`-cosets of `\{1, ζ\}` in `μ_{16}` ring at `j = 0, 4, 12` only): **a comb**, silent in any window shorter than its period.
`[D]` Rotation links everything: waves are its eigenvectors, frequency its eigenvalue, the fold halves the rotation group and keeps the even waves, the sign character `δ_1 − δ_{−1}` is what the odd waves add, and a periodic set is one whose waves are invariant under a subgroup of rotations — hence supported on the dual subgroup of frequencies.

## 98. The angular momentum of Euler's `e`, and the fold as the squaring in its limit `[P]` / `[T]` (scratch)

**One unit.** `e^{x}` is the eigenfunction of `d/dx` with eigenvalue `1`; `e^{iθ}` is the wave of angular momentum `1` (`−i\,d/dθ`), `e^{ijθ}` of angular momentum `j` (§97). `e` itself is that unit evaluated along the real (hyperbolic) direction for unit time: the growth factor of one unit of generator, where `e^{iπ} = −1` is the same unit along the circle for the time `π` — the half-turn.
**On the tower the unit is halved at every level `[P]`.** `ζ_n = e^{2πi/n}` has angular momentum `1` on its own circle, but seen from the folded circle (angle `φ' = 2φ`) it is `e^{iφ'/2}`: **angular momentum `½`, a spinor** (§54: odd frequencies `g` are the half-integer momenta `g/2` of the circle below); from `j` levels down it is `2^{−j}`. At dimension `∞` the momentum of the generator tends to `0` and what remains is the generator itself: `2^k(ζ_{2^k} − 1) → 2πi` (`6.2832i` to `4` digits at `k = 12`).
**The fold is the squaring in Euler's limit `[P]`.** `e^x = \lim_k(1 + x/2^k)^{2^k}`: take an element at distance `2^{−k}` from `1` and **fold it `k` times** (`2.4414, 2.6379, 2.7130, 2.7180, 2.71826` for `k = 2, 4, 8, 12, 16`). The tower of roots of unity is this limit read backwards: `ζ_{2^{k+1}}` is the square root of `ζ_{2^k}`, converging to `1` like `1 + 2πi/2^k`. So `e` is the infinite fold of the infinitesimal rotation.
**At the two places the fold has opposite signs `[P]`/`[T]`.** Archimedean: squaring expands (angle doubling, entropy `\log 2` per fold, §55) and square roots contract to `1`. `2`-adic: squaring *contracts* the disc around `1` — `v((1+x)^2 − 1) = v(x) + 1`, e.g. `v_2(5^{2^k} − 1) = k+2` (checked, `k ≤ 12`) — and square roots leave the field. One fold costs `\log 2` of expansion at `∞` and gains `v(2) = 1` of depth at `2`: the product formula for the fold.
`e = \exp(1)` does not exist `2`-adically (`\exp` converges only for `v(x) ≥ 2`; `e^4` does exist): the unit of angular momentum is an archimedean object, its `2`-adic shadow is the contraction rate, and the roots of unity are exactly the points the `2`-adic logarithm cannot see (§84).

## 99. Two classical lenses: Ramanujan's sums are the wavelets of the tree; Riemann's explicit formula is the census `[P]` / `[T]`

**Ramanujan: `c_{2^k}` are the Haar wavelets `[P]`/`[T]`.** For `n = 2^m`, `c_{2^k}(c) = 2^{k−1}` if `2^k \mid c`, `−2^{k−1}` if `2^{k−1} ∥ c`, `0` otherwise (checked: `[1,−1,…]`, `[2,0,−2,0,…]`, `[4,0,0,0,−4,…]`, `[8,0,…,−8,…]`): as functions of the vertex they are the **Haar wavelets of the `2`-adic tree**, one per octave. A Ramanujan expansion over `2`-power moduli is therefore the wavelet transform of the polygon, and:
> **the DFT of a set at a frequency of `2`-adic valuation `k` reads only its octave-`k` detail coefficients.** At `k = 0` these are the **balanced-ternary letters** `1_T(a) − 1_T(a+\tfrac n2) ∈ \{−1,0,1\}`; the sums `1_T(a) + 1_T(a+\tfrac n2) ∈ \{0,1,2\}` are the scaling coefficients handed to the level below.
So the oscillation ternary → binary → ternary (§49, §96) *is* the Haar transform (difference, sum) repeated octave by octave; the centre of gravity and all odd power sums are the top octave (checked at every odd frequency on `200` sets); the fold is the low-pass branch; pair-free means the top octave determines the set.
**Riemann: an explicit formula for a root-of-unity row `[P]`/`[T]`.** The number of `t`-subsets of `ℤ/n` with exponent sum `s` (the census of a row that prescribes `e_t(T)`, §67) is
> **`\dfrac1n\displaystyle\sum_{d \mid \gcd(n,t)}(−1)^{t+t/d}\,c_d(s)\binom{n/d}{t/d}`** — a main term `\binom nt/n`, plus one oscillating term per level `d = 2^k` of the tower, each a **census of the folded circle `μ_{n/d}`**, with a Ramanujan sum as its amplitude. Checked for `n = 16`, `t ≤ 8`, all `s` (`0` mismatches); it gives the `497` of the mirror line.
This is the shape of `ψ(x) = x − Σ_ρx^ρ/ρ − …`: the smooth term is the thermal count (one row costs a factor `n`), the "zeros" are the levels of the fold, and their contributions are the pullback families. On `μ_{128}`, `t = 62`: main term `2^{117.1}`, level-`2` term `2^{53.6}·c_2(s)`.
**The zeta function of the fold `[P]`.** The doubling map has `2^k − 1` points of period dividing `k`, so its dynamical zeta function is `\exp Σ_k(2^k−1)t^k/k = (1−t)/(1−2t)`: a pole at `t = ½` (the entropy `\log 2` of §55, §98) and a zero at `1`. **Its periodic points are the roots of unity of odd order — the coprime part — and its pre-periodic points are the `2`-power tree** (§76, §82): the two halves of `μ_∞` are the two halves of the dynamics.
`[D]` In their words: Ramanujan would expand everything in `c_q`; here that expansion is the octave decomposition we have been using, and its first coefficient is the ternary word. Riemann would write the count as main term plus oscillations; here the oscillations are indexed by the folds and each is a smaller copy of the same count. Both say that the structure of the problem is self-similar along the tower, and that what is *not* self-similar — the pair-free top octave — is where (R) lives.

## 100. The Haar decomposition applied to (R) `[P]` / `[T]` / `[C]`

**The transform `[P]`.** Along the fold: `d_0(a) = 1_T(a) − 1_T(a+h)` (the ternary letters), `s_0(a) = 1_T(a) + 1_T(a+h) ∈ \{0,1,2\}` (the folded multiset); then `d_1, s_1` from `s_0`, and so on (§99). In these coordinates the vocabulary of this note is: **periodic of period `2^j` ⟺ `d_0 = ⋯ = d_{j−1} = 0`** (a low-pass signal); pair-free ⟺ `|d_0| = s_0`; a defect point = one non-zero detail in every octave; a maximal ball of size `2^j` (§85) = a scaling coefficient that is full at octave `j` and not above.
**The rows that cost nothing, in Haar coordinates `[P]`/`[T]`.** *Empty rows* are octaves without detail. *The sign row* is `∏_{x∈T}x = ζ^{Σ_aa\,s_0(a)}·(−1)^{\#\text{negative letters} + \#\text{pairs}}`: a low-pass phase times **the parity of the negative top-octave letters** (checked on `3 000` sets). These are the only two kinds (§67).
**The residue measure `[P]`/`[T]`.** For a measure `λ` on `T`, §79's `(Λ^+, Λ^-/x)` are the Haar scaling and detail coefficients of `λ` on each fibre (checked, `500` measures): the even line sees the scaling coefficients, the odd line the details. On a full fibre they are independent; on a half fibre **`|\text{detail}| = |\text{scaling}|`, the sign being the ternary letter** — locked.
Iterating `j` times is the wavelet-packet (polyphase) tree: `2^j` interleaved lines on `μ_{n/2^j}` (§80), in which a point of `T` that is alone in its coset contributes an error vector *directed along its tone* `(x^{−r})_{r<2^j}` (rank one, no freedom), and a full coset contributes a free vector of `𝔽^{2^j}`. Interleaved decoding gains exactly on full-rank blocks and nothing on tone-directed ones: that is the asymmetry between periodic and pair-free parts, in one sentence.
**(R) in Haar form `[C]`.** *Beyond the free budget, the certificates of a line at rung `a` are low-pass down to octave `≈ \log_2a` — no Haar detail above it — up to a bounded number of wavelets (the defects), the only other admissible freedom being the sign row.* The window of `a` rows resolves every detail of scale `< a`; a family can be large only if those details are absent.
**`[T]`** `experiments/ns1006bv_haar_R.py`, `n = 16`, `k = 8`, exact regime, the `364` sparse lines; mean number of non-zero details in octaves `0..3`. **`a = 4`: certificates of the troubling lines `(0, 0, 1, 1)`** against `(3.2, 2.3, 1.4, 0.6)` for all `4`-sets — nothing above octave `\log_2a = 2`, exactly. `a = 3`: no line exceeds the free budget. `a = 2`: `(2.0, 2.3, 1.2, 1.0)` against `(4.0, 2.5, 1.5, 0.6)`: half of the top-octave detail is gone — the mixture of pullback families (no top octave) and sign-row families (generic top octave, constrained only in parity).
`[D]` What the decomposition buys: (R) becomes a **compressibility** statement in a fixed orthogonal basis (low-pass + few wavelets), the two free row types become (no detail, parity of detail), and the asymmetry of the fold becomes (free block, tone-directed block). What it does not buy is a proof: Newton's identities mix the octaves (`e_2 = (p_1^2 − p_2)/2` multiplies the top octave by itself and subtracts the second), and that mixing is where §51 worked and (BF) failed.

## 101. The baseband `[P]` / `[D]`

Three meanings, which agree. **(i) In frequency: the code is the baseband.** A codeword is a polynomial of degree `< k`: a signal band-limited to the frequencies `[0, k)`, sampled at `n` points — oversampled by `1/ρ`. The `N = n−k` check frequencies are *out of band*; errors are wideband, and the syndromes are the out-of-band energy that betrays them. Multiplying by `x^c` moves the band (modulation); the position of the window is a carrier and matters only through which consecutive records it reads (§68).
**(ii) Under the fold: decimation.** `f(z) = P(z^2) + zQ(z^2)` is the polyphase split: two signals of bandwidth `k/2` on `n/2` samples; bandwidth and sampling rate halve together, so the rate is invariant (M3). After all folds the baseband is a single constant (DC) — FRI's final check.
**(iii) For certificates: the low-pass part.** In Haar coordinates (§100) a certificate at rung `a` is *baseband plus a few wavelets*: the baseband is the folded set `S ⊂ μ_{n/M}`, `M ≈ a`, and the wavelets are the defects. The census lives entirely in the baseband.
**At the prize the baseband is `μ_{128}`: `128` samples of one bit each, `2^{128}` configurations, against a budget of `126.857` bits** (`0.4528` of them, §86). Parametrically the step of the staircase is where the baseband's sample count meets the budget's bit count, `n/M ≈ A + 1` — bits × window = `n`, read as (samples in the baseband) × (decimation factor) `= n`.
`[D]` So `δ^*` is the largest radius at which the baseband is still too small to hold more distinct certificates than the budget allows; (R) says nothing outside the baseband (and the sign row) can carry a family; (K) says the prime does not create one.

## 102. The carrier and the modulation `[P]` / `[D]`

**(i) The pencil is a modulated carrier.** In `u + γw` the word `u` is the carrier, `γw` the sideband, and **`γ` the modulation index**. The two extremal shapes are the two classical amplitude modulations: the two-term line `Y^{i_0}(1 + γY^M)` is **single-sideband** (carrier plus one sideband at offset `M`), the mirror line `1 + γ(Y + Y^{−1})` is **double-sideband AM**, `1 + 2γ\cos θ` (two symmetric sidebands; §66–67). `Y^{i_0}` only places the signal in the window: a carrier frequency, which decides which consecutive records are read (§68).
A bad `γ` is a modulation depth at which the modulated word comes within distance `t` of the band-limited signals (§101).
**(ii) A periodic set is a comb of carriers bearing the baseband `[P]`.** Pulling back by `z^M` is upsampling: the indicator of `π_M^{−1}(S)` has period `n/M`, so its spectrum — and likewise its locator `L_S(Y^M)` — lives on the multiples of `M` (§97): **teeth at `0, M, 2M, …`, each carrying one sample of the baseband's spectrum** (`p_l(S)`, resp. `e_l(S)`).
The window is a band-pass filter of width `a`. The price list of §67 is then: *no tooth in a row* — empty, free; *one tooth in the window* — the row that defines `γ = e_l/e_{l−1}`; *two teeth* (`a > M`) — a second, generic condition, the family dies: the staircase counts teeth per window. A defect `D` convolves the comb with the short filter `L_D`: every tooth grows **sidebands** of width `|D|`, and rows inside one tooth's sidebands all repeat the same `γ` — sidebands duplicate the message, which is §74's "defects create no new `γ`".
**(iii) Signs are phase-shift keying, and the fold is the squaring loop `[P]`.** A pair-free set is a **BPSK** signal: each occupied fibre carries the carrier `ζ^a` with one bit of phase, `e_1(T) = Σ_ad_0(a)ζ^a`. The classical way to recover a carrier from BPSK is to *square* the signal — `(±\cos ωt)^2 = \tfrac12(1+\cos 2ωt)` — which strips the data and doubles the frequency: that is the fold `x ↦ x^2`. For `2^j`-PSK one takes the `2^j`-th power; sections of the `2^j`-fold cover (§96) are `2^j`-PSK symbols, and `z ↦ z^{2^j}` strips them.
So the inverse fold is *modulation* (choosing a phase per symbol, one bit per fold), the fold is *demodulation to the carrier*, and the information the fold erases — the Landauer bit of §6 — is the keyed phase.
**(iv) Rotation and modulation are conjugate `[P]`.** Rotating the polygon modulates the window (`S_j ↦ ζ^{cj}S_j`); sliding the window modulates the amplitudes (§97). They generate the Heisenberg group of §28; a carrier is an eigenvector of one and a translate under the other.
`[D]` In these words: the code is the baseband, the checks listen out of band, a certificate family is a baseband message sent on the comb of carriers that the fold provides, the adversary's only freedoms are where to put the window and how deep to modulate, and (R) says there are no other carriers.

## 103. Working in the frequency domain: the fold splits the frequency axis, and a lemma on sections per fold `[P]` / `[T]`

**The spectrum and the fold `[P]`.** The syndromes `S_j` (`j` in the check band) are the out-of-band spectrum of the word (§101). For an error measure `λ` on `T`, `S_j = Σ_xλ_xx^j`, and the fold acts on the *frequency axis* by polyphase: **`S_{2i} = Σ_yΛ^+_yy^i`** (the spectrum of the scaling measure on the folded circle) and **`S_{2i+1} = Σ_yΛ^-_yy^i`** (the spectrum of the detail measure, twisted by `x`); even and odd lines of §79 are the even- and odd-indexed syndromes.
For a pair-free error the two are **one measure sampled at half-integer frequencies**: `S_j = Σ_yλ_y\,x(y)^j = Σ_yλ_y\,y^{j/2}`, the section `x(y)` deciding at each point which square root "`y^{1/2}`" means. A full fibre contributes two independent measures instead.
**Lemma (two sections per fold) `[P]`.** *Let `t ≤ N/2`. A line (not contained in `W_T`) has at most two bad `γ` whose certificates are pair-free, have a given fold `Y = T^2` and full support.* *Proof.* If two such certificates exist at `γ_1 ≠ γ_2`, the even samples determine `λ(γ) = A + γB` on `Y` uniquely (Vandermonde, `t ≤ N/2`), the odd samples determine `μ(γ) = A' + γB'`, and a certificate with section `σ` requires `μ_y = σ_yx_0(y)λ_y` for every `y`:
for each `y` and each sign **one linear equation in `γ`**. Where the two certificates differ at `y`, the `+` equation is used up by one `γ` and the `−` equation by the other, so a third `γ` would need a degenerate equation, i.e. `λ_y(γ_3) = 0`; where they agree the equation is degenerate and the sign is forced. If they agree everywhere the line lies in `W_T`. ∎
**`[T]`** `experiments/ns1006bw_frequency_domain.py`: `150` designed lines through two certificates with a common fold and different sections (`n = 16`, `t = 4 = N/2`): the number of bad `γ` with that fold is **`2` in all `150`**. Beyond `N/2` the lemma must fail, and does: on the mirror line (`t = 6`) one fold carries `32 = 2^{t−1}` sections — all those of the right sign parity (§100).
`[X]` Scope: `t ≤ N/2` is the unique-decoding range, where `ε_{mca}` is already understood (§64, point spectrum); the lemma is the locking mechanism made exact, not progress at the rung. For `t > N/2` the measures on `Y` have `t − N/2` free parameters on each of the two lines and the count per fold can be exponential.
**§94 in frequency `[P]`/`[T]`.** The folded pencil is a double line iff the two spectra are combs on the same parity class of frequencies (up to a common filter, `u = c(Y)U(Y^2)`, `w = c(Y)W(Y^2)`), a line in `γ^2` iff they sit on opposite classes, a genuine conic otherwise (`364/364` sparse lines). With period `M` in place of `2`: **a troubling line is one whose check-band spectra are combs of spacing `M ≥` the window** — the dual of "certificates are combs in position" (§102), and the frequency-domain form of (R) for lines.

## 104. The general formula for the residual frequencies, from the horizon to the singularity `[P]` / `[T]`

**Formula `[P]`.** Write `T` as its disjoint union of maximal `2`-adic balls `B` (§85), `|B| = 2^b`, label `c_B = x^{|B|}`. A ball rings exactly on the multiples of its size, `Σ_{x∈B}x^j = |B|\,c_B^{\,j/|B|}` if `|B| \mid j` and `0` otherwise, so
> **`p_j(T) = \displaystyle\sum_{B\,:\,|B| \,\mid\, j}|B|\;c_B^{\,j/|B|}`**, and for `j = 2^vg`, `g` odd: **`p_j(T) = σ_g\big(\mathrm{CG}_v(T)\big)`, `\mathrm{CG}_v(T) := Σ_{x∈T}x^{2^v} = Σ_{|B| ≤ 2^v}|B|\,c_B^{\,2^v/|B|}`** — *the spectrum at `2`-adic depth `v` is the Galois orbit of the centre of gravity of the `v`-times folded set, and only the balls of size `≤ 2^v` contribute to it.*
Generating function: `Σ_jp_jY^j = Σ_B|B|/(1 − c_BY^{|B|})`, the logarithmic derivative of `L_T = ∏_B(Y^{|B|} − c_B)` (§85, §97). Successive centres obey the carry recursion `\mathrm{CG}_{v+1} = \mathrm{CG}_v^2 − 2e_2(T^{2^v})` (§48).
**Reading from infinity to the singularity.** At the horizon (`v = 0`, the odd frequencies) only single points ring: the spectrum is that of the pair-free part, its ternary word (§99). Each step towards the singularity admits the balls of the next size and squares the carriers of the smaller ones. At the singularity (`j = 0`) everything rings and `p_0 = |T|`. Conversely the frequencies at which a ball of size `M` is *silent* — the residual frequencies of everything else — are the non-multiples of `M`.
**The window `[T]`.** A window of `N` consecutive frequencies contains `N/2, N/4, N/8, …` frequencies of valuation `0, 1, 2, …` (checked: `16, 8, 4, 2, 1, 1` for `N = 32`): the geometric series again, one term per octave. A set of period `M` is audible on `N/M` of them — at the prize `2^{19}/2^{13} = 64`, exactly the check band of the folded circle `μ_{128}` — while a single pair-free point is audible on all `2^{19}`.
**`[T]`** `experiments/ns1006bx_residual_frequencies.py`: the formula on `400` random sets with planted balls in `μ_{64}` (sizes `1, 2, 4, 8, 16`), all `64` frequencies: `25 600` pairs, `0` mismatches.
`[D]` This is the frequency-domain form of the octave normal form, and it says where each part of a set can be heard: periodic parts only deep (near the singularity), pair-free parts everywhere and first at the horizon. With weights (an error measure rather than an indicator) a full ball rings at every frequency with `|B|` free amplitudes (§100), which is why the formula governs *indicators* — records and their power sums — and not syndromes.

## 105. What has to be pinned down, and the fundamental question `[D]`

**The question, in one sentence.** *When roots of unity of `2`-power order cancel additively, is the fold the only reason?* — i.e. is every exact additive coincidence among points of the `2^m`-gon explained by pullbacks (`z ↦ z^2`), mirrors and root-of-unity rows, and does reduction modulo the prime add nothing in the worst case?
The same question in the other languages of this note: *can a section of the spin double cover be band-limited?* (a pair-free set silent on a window); *can the top Haar octave conspire with itself?* (§100); *is the polygon's additive structure independent of its multiplicative structure except through `z^2`?* (sum–product for `μ_{2^m}`, §84).
**What must be pinned down, in order.**
1. **(R), rigidity over `\barℚ`** — the fundamental one. Its core is non-lacunarity `(K1)`. What is missing is not evidence but an **inductive invariant closed under the fold**: (TD) `D ≤ Ω` survives every test, but its proposed node step (BF) is false (§91), because the fold *creates* antipodal pairs out of quarter-turn partners (§96) and the depth of records of sets with one created pair, `v(e_j(S) − ωe_{j−2}(S))`, is not controlled by `D(S)`. Pin down the quantity that is.
2. **The exact count at the rung** (Step B): how many top classes one line can carry, against `6.84`. Finite, structural, and unavoidable because the generic bound misses by `0.04` bits (§86).
3. **(K), independence at the prime**: no accidental family in the worst case; a short-vector statement in ideal lattices, not uniform in the prime (§72), plus on the attack side the one enumeration certifying `(★′)`.
(The campaign's scoreboard lists further items, (O3)–(O6), not examined in this note.)
**Why it is hard, in one line each.** There is no slack (the budget is a Hamming ball of radius `62.8` against a census bound of radius `63`). The truth is delicate: balls of different sizes *do* interfere (§85), (BF) fails, and the natural criteria fail at small `N` (§94–95). Every available tool bounds `2`-adic valuations from below; the problem needs bounds from above.

## 106. Looking for the fold-closed invariant: the diagonal is the saturation threshold; what is closed under the fold, and what still is not `[P]` / `[T]` / `[X]`

**The diagonal `[P]`.** Absolute depth `w = v/v(2)`: `w(2) = 1`, **`w(1+i) = ½`**. The fold does fold diagonally: a quarter-turn pair is a fibre of the fold *modulo the diagonal prime*, `(1+xz)(1+ixz) = 1 + (1+i)xz + ix^2z^2 ≡ 1 + ix^2z^2 \pmod{1+i}` — to first order it is the pullback of the point `ix^2`. In general a pair at turn `1/2^{k+1}` is a pullback modulo an element of depth `2^{−k}`, and **`Ω(T)/h = Σ_{a<b}w(x_a+x_b)` is the sum of those precisions**: `½` per quarter-turn pair, `¼` per eighth-turn pair, …
**Saturation identity `[P]`.** From Graeffe, `e_j(T^2) = ±(e_j(T)^2 + 2C_j)` (§48), for *every* multiset `T`:
> **`\min\big(w(e_j(T^2)),\,1\big) = 2\,\min\big(w(e_j(T)),\,½\big)`** — the fold doubles every depth below the diagonal and saturates at `w = 1`.
**Two geometric series `[P]`/`[T]`.** Layer cake: **`D_{≤1}(T) := Σ_j\min(w(e_j(T)),1) = Σ_{k≥0}2^{−k}H(T^{(k)})`**, `H(M)` the depth of the multiset `M` inside the half-octave `[½, 1]`, `T^{(k)}` the `k`-fold folded multiset; and `Ω(T)/h = Σ_{k≥1}2^{−k}A(T^{(k)})`, `A(M)` the number of antipodal pairs of `M` (a pair at turn `1/2^{k+1}` becomes antipodal after `k` folds). Both exact (all pair-free sets of `μ_{16}`, `2 000` random ones in `μ_{32}, μ_{64}`).
`[X]` **The termwise "half-octave law" fails.** `H(T^{(k)}) ≤ ½q(T^{(k)})` (`q` = quarter-turn pairs) has `150` violations, the first being `T = \{1, i\}`: its energy `½` is booked at `k = 0`, its depth appears at `k = 1`, where the pair has become antipodal and the record vanishes. No shift of the bookkeeping repairs it (deep sets such as the main diagonal have `H > 0` with no antipodal pair). This is the campaign's refuted "per-octave law".
**What *is* closed under the fold `[P]`/`[T]`.** By the saturation identity the truncated law at `s = 2^{−K}` for `T` is the law capped at `1` for its `K`-th fold:
> **`(TD_{2^{−K}})(T) ⟺ (TD_1)(T^{(K)})`: `Σ_j\min(w(e_j(M)),1) ≤ Σ_{a<b}\min(w(x_a+x_b),1)` for the multiset `M = T^{(K)}`** (antipodal or coincident pairs count `1`).
`(TD_1)` is a statement about reductions mod `2`, i.e. in `𝔽_2[w]/w^h` — and it is closed under the fold by construction, on the class of *multisets*, which the fold does not leave. `[T]` `0` violations on every fold of every pair-free set of `μ_{16}` and of `1 900` random sets in `μ_{32}, μ_{64}` (`12 644` checks, `1 214` equalities).
So **the fold-closed invariant exists for all depth below `w = 1`: it is the first-digit law on multisets**, and the whole sub-`2` depth profile of a set is the first-digit profile of its folds, scale by scale.
**What is still not closed.** Depth above `w = 1` — records divisible by `2`, the carry term `2C_j` — is invisible to `(TD_1)` and to the fold; it is governed by the signs (the second digit, §41–45, §51), and there the only inductive step on the table was (BF), which is false (§91). `(K1)` needs all depths. The invariant asked for is therefore: `(TD_1)` on multisets **plus** a second-digit statement closed under the butterfly — not found here.

## 107. The second digit in a form closed under the colour split: signs enter through one multiplicative character `[P]` / `[T]` / `[X]`

**All digits at once `[P]`.** Let `T = (A, N)`: positions `A ⊂ ℤ/h`, `N` the points with sign `−1`, `T_0` the all-positive lift. Then exactly
> **`E_T(z) = E_{T_0}(z)·B_N(z)`, `B_N(z) = ∏_{i∈N}\dfrac{1−y_iz}{1+y_iz}`** (the generating function of Schur's `Q`-functions of `N`, `≡ 1 \bmod 2`), and **`B_{N ⊔ N'} = B_NB_{N'}`**.
The whole dependence of the records on the signs is this one multiplicative character; it is closed under *any* partition of the points, in particular under the colour split `T = S ⊔ ζU`, where also `E_{T_0} = E_{S_0}E_{ζU_0}`. What is *not* multiplicative in a simple way is only the sign-free factor `E_{T_0}`, which depends on the fold alone.
**The second digit `[P]`.** Modulo `4`: `B_N ≡ 1 − 2P_N`, `P_N(z) = Σ_{i∈N}\frac{y_iz}{1+y_iz}` — the waves of the negative points (§97), **additive** in `N`. So `E_T ≡ E_{T_0}(1 − 2P_N) \pmod 4`, and where the first digit vanishes (`\bar e_j(A) = 0` in `R = 𝔽_2[q]/(q^h−1)`):
> **`s_j(A,N) = κ_j(A) + Σ_{i∈N}q^{a_i}\,\bar e_{j−1}(A∖a_i)`, `κ_j = \tfrac12e_j(T_0) \bmod 2`** — affine-linear in the sign bits. Hence *some section of the fold `A` has `e_j ≡ 0 \pmod 4` iff `κ_j(A) ∈ V_j(A) := \mathrm{span}_{𝔽_2}\{q^a\bar e_{j−1}(A∖a) : a ∈ A\}`.*
This is §41–45 for every record (there `h_2`, quadratic; here linear), and under the colour split `V^T = V^S * \bar E_U + \bar E_S * V^U` (convolution in `j`), `κ^T = κ^S*\bar E_U + \bar E_S*κ^U + (\text{the digit carry of } \bar E_S\bar E_U)` — "carries ≤ pairs" in its exact form: the only term that is not a derivation is sign-free.
**`[T]`** `experiments/ns1006bz_second_digit.py` (`3` s). The congruence on `300` random sets. **`h = 16`: over all folds `A ∋ 0` of `ℤ/16` there are `358` pairs `(A, j)` with vanishing first digit, and in none of them `κ_j ∈ V_j`: no record of any pair-free set of `μ_{32}` is `≡ 0 \pmod 4`** — by linear algebra over `𝔽_2`, without enumerating sections (`|A| = 6, 8, 10, 12, 13, 14`: `3, 96, 105, 93, 26, 35`).
`[X]` **It is not a theorem for every `m`.** On the wall `A = [0,32)∖\{0,16\}` (`h = 32`) the first digit vanishes for `j = 3, 7, …, 27` and **`κ_{15} ∈ V_{15}`**: some section has `e_{15} ≡ 0 \pmod 4` — the known depth-`2` family (`v(e_{15}) = 64 = 2h`, `THE_TOTAL_DEPTH_LAW`). So the second-digit statement cannot be non-vanishing; it has to be a bound, and continue to the third digit.
**What has been found and what has not.** Found: the structure closed under the colour split — signs act through the character `B_N`, additively at the second digit; an `𝔽_2`-linear criterion for a mod-`4` zero; its census through `h = 16`. Not found: the inequality that bounds the depth above `w = 1` and is inherited through `E_{T_0} = E_{S_0}E_{ζU_0}`; the obstruction in the measured cases is not of the simple "odd power below the order" type of §45 (the orders of `V_j` are mostly even with gaps, and the residual of `κ_j` sits in a gap).

## 108. Lacunary series: Hadamard, Fabry–Pólya, Kolmogorov–Zygmund, and what they say here `[P]` (classical, cited from memory) / `[T]` / `[D]`

**Hadamard: the polygon is the singular skeleton of the fold's own series `[P]`.** `f(z) = Σ_kz^{2^k}` is the standard example of a Hadamard-lacunary series with the unit circle as natural boundary, and it satisfies **`f(z) = z + f(z^2)`**: it is the formal solution of the cohomological equation of the fold. At a `2^m`-th root of unity all terms with `k ≥ m` equal `1`, so `f` blows up radially exactly at `μ_{2^∞}`: *the vertices of the polygons are the singularities of the series that the fold generates*, dense on the horizon; level `m` is where the first `m` terms still oscillate.
**Fabry–Pólya: gaps force spreading — an arc uncertainty principle `[P]`/`[T]`.** Pólya's form: if the exponents have density `D`, every arc of the circle of convergence longer than `2πD` contains a singularity. The syndrome generating function `Σ_jS_jY^j = Σ_xc_x/(1−xY)` has radius of convergence `1` and its singularities are the error positions; `S_j` is `n`-periodic in `j`, so a spectrum supported on `Λ ⊂ ℤ/n` has density `|Λ|/n`, and:
> **if the DFT of a function on `μ_n` is supported on `|Λ| = k` frequencies, it cannot vanish at `k` consecutive vertices** (every arc longer than `2πk/n` meets its support). Checked on `μ_{32}`: longest zero runs `1, 2, 3, 5, 7` for `k = 2, 3, 4, 6, 8` — the bound `k−1`, attained. Dually (swap the two sides) this is the **BCH bound**: a `t`-sparse error has at most `t−1` consecutive vanishing syndromes — the MDS property every window argument of this note rests on.
Applied to a locator: **`T` contains no run of more than `(\#\text{non-zero records}) − 1` consecutive vertices**; pullbacks of intervals attain it. So the classical gap theorems give *arc* statements, and pullbacks are their extremal case (density `1/M`, a point in every arc of length `2π/M`).
`[D]` **(R) is the arithmetic converse, and it is not classical.** Pólya says gaps in the coefficients force the roots to spread; (R)/`(K1)` say that on the `2^m`-gon gaps force *exact periodicity* — a lacunary locator is a pullback — and that without periodicity there are no gaps at all. The quoted "converse" of Pólya's theorem (sharpness: for every density there are series with no singularity on a shorter arc) is the statement that pullbacks exist; ours is the statement that nothing else does.
**Kolmogorov–Zygmund: one wave per octave behaves like independent signs `[P]`/`[D]`.** The Hadamard-lacunary frequencies here are the tower itself, `1, 2, 4, …`: `χ_{2^k}(θ)` is, up to smoothing, the `k`-th binary digit of the angle (the Rademacher functions), so `Σ_ka_kχ_{2^k}` is a sum of nearly independent variables — a.e. convergence iff `Σa_k^2 < ∞` (Kolmogorov), not a Fourier series of an integrable function otherwise (Zygmund), Gaussian limit (Salem–Zygmund).
For a set, the dyadic subsequence of its spectrum is `p_{2^k}(T) = \mathrm{CG}_k(T)`, the centres of gravity of its successive folds (§104): the classical theory says these behave thermally unless the digits are correlated, i.e. unless the set has structure along the tree — the same dichotomy (thermal / pullback) as everywhere else in this note, with `Σa_k^2` playing the role of the energy.
**Radius of convergence at the two places.** At `∞` the radius is `1` and the singularities on it are the error positions (or the whole horizon, for `f`); at `2` the relevant radius is that of `\exp`/`\log` (§84, §98): roots of unity sit in the shell where `\exp` diverges. A comb spectrum (spacing `M`) is an arithmetic progression, not Hadamard-lacunary — its gaps are bounded — which is why it is *detected* by a long enough window (`a > M`), while the dyadic tower is never detected by any finite one.

## 109. Working in the horizon: the first-digit world, its master statement, and the arc in closed form `[P]` / `[T]` / `[D]`

**What lives in the horizon.** Modulo `2` every sign disappears and `ζ ↦ q = 1+w`: the horizon is `𝔽_2[[w]]`, the ring of §106's fold-closed invariant. Its master statement is the campaign's
> **(TD₂)** for distinct integers `v_1,…,v_n`, over `𝔽_2[q]`: `Σ_{0<j<n}\mathrm{ord}_{q=1}\,e_j(q^V) ≤ Σ_{a<b}2^{v_2(v_a−v_b)}`,
which by §106 carries every truncated law `(TD_{2^{−K}})` and hence the whole depth profile below `w = 1`. Equivalent readings (the first two are the campaign's): *the product of all coefficients of `E` divides the resultant of its even and odd parts* (in characteristic `2` Orlando's product is the Vandermonde); *`∏_je_j((1+w)^V)` has no more zeros in the open `2`-adic unit disc than the Vandermonde*, i.e. an inequality between **Iwasawa `λ`-invariants** in `ℤ_2[[w]]` (`μ = 0` on both sides, since the top subset sum is unique);
and as a deformation: moving `ξ` through the disc around `1`, the configuration `\{ξ^{v_a}\}` *has a vanishing record at most as often as two of its points collide* — collisions happen only at `ξ ∈ μ_{2^∞}`, where the configuration is one of our polygons.
**From the singularity to the horizon (Hadamard–Kronecker) `[P]`.** The syndromes are the Taylor jet at the origin of `Σ_xc_x/(1−xY)`, a function whose poles lie on the circle of convergence at the error positions. Kronecker: the Hankel matrices of the jet have rank `= \#` poles; Hadamard: their ratios locate them. Decoding is pole detection on the horizon from data at the singularity, a pencil `u+γw` is a pencil of jets, and a bad `γ` is a jet that continues to a function with `t` poles, all on the polygon (§64's Hankel pencil is Hadamard's determinant with a finite window).
**The arc, exactly `[P]`/`[T]`.** For `n` consecutive vertices the records are Gaussian binomials, `e_j = q^{\binom j2}\binom nj_q`, so with `g(d) = 2^{v_2(d)}`: **`v(e_j) = Σ_{i<j}[g(n−i) − g(i+1)]`** — in `ℤ[ζ]` too, for `n ≤ h` (checked for all `2 ≤ n ≤ 32`, `0 < j < n`, in `ℤ[ζ_{64}]`). Hence `D(\text{arc}) = (n−1)G(n) − 2B(n)`, `Ω(\text{arc}) = B(n) = Σ_{m<n}G(m)`, `G(n) = Σ_{d≤n}g(d)`, and **(TD) for arcs is `(n−1)G(n) ≤ 3Σ_{m<n}G(m)`**:
no violation for `n ≤ 2^{16}`, equality exactly at `n = 2, 4`. This reproduces the ratios measured in `THE_TOTAL_DEPTH_LAW` for the full half-system — `D/Ω = 0.9167, 0.8125, 0.7125, 0.6250` at `n = 8, 16, 32, 64` — and continues them (`0.398` at `2^{10}`, `0.250` at `2^{16}`): the ratio decays like `1/\log n`. So for arcs, of every length at every level, `(K1)` and (TD) hold with explicit depths; the law is tight only for the smallest arcs.
`[D]` The horizon is where the problem is cleanest — no signs, no primes other than `2`, a statement "elementary enough to hand to anyone" — and where half of it (all depth below `w = 1`) lives. It is also where pole detection takes place. What the horizon cannot see is the other half: depth above `1` and the signs (§107).

## 110. The radial and the angular centres of gravity `[P]` / `[T]` (scratch)

**Two centres, two records `[P]`.** A set on the horizon has a *vector* centre of gravity `e_1(T)/t` — a point inside the disc, with a radius `R = |e_1|/t` and a direction `\arg e_1` — and an *angular* centre, the mean of its angles `μ = \tfrac1tΣθ_k`, which lives on the circle itself. They are the **first and the last record**: `e_t(T) = ∏x = e^{itμ}`, so *the angular centre is a `t`-th root of `e_t`* (the `t`-fold ambiguity is the choice of branch), while the vector centre is `e_1/t`.
**The mirror law is their relation:** `e_{t−1} = e_t\,\overline{e_1}` — rotate by the total angle, reflect. Hence `1/\overline{e_1} = e_t/e_{t−1}`: the inversion `J` of the vector centre is the ratio of the last two records (§67–68: the mirror line reads the angular centre in its root-of-unity row and the vector centre in its defining row; the window path runs from `e_1` to `J(e_1)` and its total turning is `e_s`, the angular centre).
**Even and odd `[P]`/`[T]`.** `\log\big(e_1/t\big) − iμ = Σ_{k≥2}κ_k\,i^k/k!` is the cumulant generating function of the angles at frequency `1`: **the radial part collects the even cumulants, `\log R = −κ_2/2 + κ_4/24 − ⋯`, the angular offset the odd ones, `\arg e_1 − μ = −κ_3/6 + κ_5/120 − ⋯`.** So the vector centre falls inside the circle by half the variance of the angles, and its direction departs from the angular centre by the skewness.
Checked on clustered `7`-sets of the `256`-gon: `R = 0.998796, 0.997101, 0.988354, 0.8825` against `0.998796, 0.997101, 0.988354, 0.8826`; offsets `0, 10^{−6}, 9.2·10^{−5}, 0.01403` against `0, 10^{−6}, 9.2·10^{−5}, 0.01394`. At frequency `j` the same holds for `p_j/t` with `κ_k(ij)^k/k!`.
The mirror `θ ↦ −θ` kills the odd cumulants: for a mirror-symmetric set the two centres have the same direction (the axis), which is why such records are real up to a root of unity (§14, §63). **Radial = even = mirror-invariant; angular offset = odd = what the mirror reverses** — the parity/sign dichotomy of §79 on the angle distribution itself.
**At the other place.** Every point of the polygon is purely angular (`|x| = 1`, `v(x) = 0`); all radial information is created by *addition*. The vector centre leaves the horizon at both places at once — `R < 1` and `v(e_1) > 0` — and the product formula (§61) ties the radial coordinates across all places, while Galois ties the angular ones (`σ_g` multiplies every angle by `g`). A balanced set (`R` small) is a deep set (`v` large, or accidents), which is the energy ledger seen from the centre of gravity.

## 111. Centres of gravity, lattice points and vectors: the polygon is an orthoplex, the pair-free sets are its faces `[P]` (classical geometry) / `[T]` (scratch)

In the coefficient lattice `ℤ[ζ] = ℤ^h` (orthogonal in the Minkowski metric, §88):
- **The vertices of the `n`-gon are `±e_c`**, the `2h` minimal vectors of `ℤ^h`: the vertices of the **`h`-dimensional cross-polytope** (orthoplex).
- **A set of vertices spans a face of the orthoplex iff it contains no antipodal pair.** So *pair-free sets = faces* (`3^h − 1` of them: `6560` for `h = 8`, as counted), `|T| = \dim + 1`, and the centre of gravity `e_1(T) = Σ_{x∈T}x` is `t` times the **barycentre of the face** — a point of the cube `\{−1,0,1\}^h` of weight `t`. Full sections are the facets, and they correspond to the **vertices of the dual cube** (its diagonals, §83): cube and orthoplex are dual, which is the duality between the first record (`‖e_1‖_∞ = 1`) and the last (`e_t = ±e_c`, a vertex again: `‖e_t‖_1 = 1`).
- **Vectors between lattice points are chords.** Moving one point `x → x'` changes the centre of gravity by `x' − x = ±e_b ± e_a`, a short root; flipping a sign changes it by `−2x`, a long root: **the chords of the polygon are the root system `C_h`** — each short root up to sign is a pair of parallel chords, each long root a diameter (`\binom n2 = 120 = 2·56 + 8` for `h = 8`). A coincidence of two bad `γ` (a box vector, §83) is a sum of such roots lying in `Λ_g`.
- **Multiplication by `ζ` is the Coxeter element of `B_h`**: the signed cyclic shift, of order `n = 2h` (the Coxeter number), with eigenvalues `ζ^g`, `g = 1, 3, …, n−1` — *the exponents of `B_h` are the sheets*. Its eigenplanes are the complex embeddings; the first is the Coxeter plane, in which **the orthoplex projects to the regular `n`-gon (its Petrie polygon) and the cube to the regular zonogon of §88**. Rotations and Galois conjugations act by signed permutations, i.e. inside the Weyl group of `B_h`; the mirror law `e_{t−1} = e_t\overline{e_1}` says `e_{t−1}` is the image of `e_1` under one such symmetry, fixed by the angular centre.
- **Records are lattice points of bounded `ℓ^1`-norm**, `‖e_k(T)‖_1 ≤ \binom tk`, the coordinates being the signed counts of `k`-subsets by exponent sum (§50); an accident is such a point lying in the index-`p` sublattice `Λ_g`.
`[D]` So the vector centre of gravity is a lattice point of the cube, the angular centre a vertex of the orthoplex, the vectors joining centres are roots, i.e. chords, and everything we see on the circle is the shadow of this configuration in one Coxeter plane — the other `h/2 − 1` planes are the other embeddings, and the product formula is the statement that a lattice point cannot be short in all of them at once.

## 112. The orbits of the primes: rotate, reflect, conjugate, squeeze `[P]` / `[T]`

**Four motions `[P]`.** Let `p` split and `α` generate a prime above it (when principal). In the Coxeter plane (the first embedding, §111):
- **Rotate** — multiply by a root of unity: the `n` associates `ζ^cα` form a regular `n`-gon on the circle of radius `r_1 = |α^{(1)}|`. *Same prime ideal.*
- **Reflect** — complex conjugation: the mirror `n`-gon on the same circle; it is the prime `𝔭_{−g}`, a different ideal (sheet `g ↦ −g`, all spins conjugated, §54).
- **Conjugate** — the other Galois elements: the primes `𝔭_{g'}` sit on circles of radius `r_{g'} = |α^{(g')}|`; conjugate sheets share a radius, so there are `h/2` circles carrying two `n`-gons each, and **`∏_gr_g = N(α) = p`**.
- **Squeeze** — multiply by a real unit (Pell: `1+\sqrt2` at level `8`, the cyclotomic units in general, ratios of diagonals to sides, §Pell): the radii move on the hyperbola `∏r_g = p` — the log-unit lattice of Dirichlet. Rotations and reflections are the finite, *angular* part of the orbit; units are the *radial* part.
So the orbit of a prime element under all symmetries is: `n` rotations × `2` (mirror) × `h/2` (circles) × (a lattice of squeezes of rank `h/2 − 1`), and on ideals only Galois acts, simply transitively on the `h` sheets: `(ℤ/n)^× = \{±1\} × ⟨5⟩` — one reflection and one rotation *of the sheets*, of order `h/2`. A fold merges the antipodal sheets `g, g + n/2` (§6); a non-split prime has Frobenius orbits of size `f` on the same set (§58).
**`[T]`** `experiments/ns1006cb_prime_orbits.py`, `notes/fig_prime_orbits.svg` (level `8`): `p = 17`: `α = −2ζ − ζ^2`, radii `2.798, 1.474`, product `4.1231 = \sqrt{17}`; `p = 41`: `2.042, 3.135`; `p = 97`: `α = −3ζ − 2ζ^2`, `4.635, 2.125`, product `\sqrt{97}`. One squeeze by `1+\sqrt2` sends `(2.798, 1.474) ↦ (6.755, 0.610)`. In the figure: blue = rotations of `α`, red = its mirror image, green / gold = the two other primes on the second circle.
`[D]` **The "visual angular fold".** Rotate-and-reflect generates the dihedral picture on each circle: `2n` points, the two `n`-gons interleaved at an angle fixed by `\arg α` — for a record that *is* divisible by the prime, this is the angular position of the accident relative to the polygon. Folding (`z ↦ z^2` on the domain, the relative norm on the prime) multiplies the elements of the two antipodal sheets and lands on a circle of the level below, of radius `r_gr_{g+n/2}`: the two `n`-gons collapse onto one `n/2`-gon, angles add. Accidents of a record `β` are then literally incidences: `β` lies on one of these polygons' lattice, i.e. `β/α` is an algebraic integer.

## 113. Squeezing the ring until it becomes a line: two limits, one picture `[P]` / `[T]` (scratch) / `[D]`

**(A) The unit squeeze taken to the limit `[P]`/`[T]`.** Multiply a prime element by `ε^k` (`ε = 1+\sqrt2` at level `8`). One circle grows without bound, the other shrinks to the centre: for `p = 17`, `(r_1, r_3) = (2.798, 1.474), (6.755, 0.610), (16.31, 0.253), (39.37, 0.105), (95.05, 0.043), (229.5, 0.018), (554.0, 0.0074)`, product `\sqrt{17}` throughout; the coefficients are `(0,−2,−1,0) → (−2,−3,−3,−1) → ⋯ → (−140,−268,−239,−70)`.
A circle of infinite radius is a line (the horocycle of §84, §87), and the lattice points `αε^k` hug the *irrational* hyperplane `\ker σ_3`: in `ℤ[\sqrt2]`, `ε^k = a_k + b_k\sqrt2` with `a_k/b_k = 1, 3/2, 7/5, 17/12, 41/29, 99/70, 239/169 → \sqrt2` — the Pell convergents. **The limit line is the archimedean prime of the embedding that is being squeezed to zero**: a finite prime is a sublattice of index `p`, the prime at infinity is a hyperplane with no lattice point on it, and "divisible by it to resolution `λ^{−k}`" (§63) is "within `λ^{−k}` of that line". Squeezing trades all the energy of one embedding for the other: the ledger (§61, §93) with one place emptied.
**(B) The conic squeezed to a double line `[P]`/`[T]`.** The Pell conic `x^2 − Dy^2 = 1` becomes a pair of lines as `D → 0` (§84); for a pencil the conic is the folded pencil and `D` its discriminant `(u(Y)w(−Y) − u(−Y)w(Y))^2` (§94). Take `u = e_0`, `w = e_4 + s\,e_5` at `(16,8)`, `a = 4`: the discriminant is `∝ s^2`. **At `s = 0` (the double line) there are `4` bad `γ`; at `s = 1, 2, 4, 2^{10}, 2^{16}, 12345` there are none.** The certificates do not thin out as the ring is squeezed — they are absent for every `s ≠ 0` and appear only on the line itself.
What does vary continuously is the certificate *form*: it is linear in `s` and vanishes at `s = 0`, `F_{ℓ_s}(T) = s·F'(T)`, so a pencil that is `2`-adically close to the line (`s = 2^k`) has certificate forms of depth `≥ k\,v(2)` — arbitrarily deep, never zero; with `s` small at infinity they are near-certificates at resolution `|s|`.
`[D]` **One picture.** In both limits a closed curve (a ring of associates, a conic of folded words) degenerates to a line, the structure sits *on* the line and not near it, and approaching the line buys depth (or archimedean smallness) linearly while the count stays `0`. That is the shape of the whole problem: exact families live on a thin degenerate locus (pullbacks, mirrors: `D = 0`), depth measures the distance to it, and the prize asks that nothing off the locus reaches it by accident.

## 114. Routh's algorithm on the first-digit law: the real twin is Hadamard's inequality, the algorithm is weighted deletion, and the induction on degree does not close `[P]` / `[T]` / `[X]`

**What was tried.** (TD₂) (§109) says `v(e_1⋯e_{n−1}) ≤ v(Δ_{n−1})`: the diagonal of the Hurwitz determinant of `E = Σe_jY^j` against the determinant, which is `∏_{a<b}(x_a+x_b)` (Orlando) — in characteristic `2` the Vandermonde, `= \mathrm{Res}(E_e, E_o)`, `E_o(Y^2) = E'`. Routh's algorithm computes `Δ_{n−1} = ∏_kρ_k`, `ρ_k = Δ_k/Δ_{k−1}`, one pivot per degree, each step replacing the polynomial by one of degree one less. The hope: an induction on the degree in place of the fold or the colour split. Everything below is in the horizon `𝔽_2[[w]]`, `x_a = (1+w)^{v_a}`, exact (polynomials in `w`, fraction-free Routh array: every entry is a Hurwitz minor).
**The real twin `[P]` (classical: Routh, Stieltjes).** Put `β_i = ρ_{i+1}/ρ_{i−1}` (`1 ≤ i ≤ n−1`, `ρ_0 = 1`). The records are the continuants of the `β`'s:
> `e_{2m} = Σβ_{i_1}⋯β_{i_m}` over `1 ≤ i_1 ≪ ⋯ ≪ i_m ≤ n−1` (gaps `≥ 2`), `e_{2m+1} = e_1·Σβ_{i_1}⋯β_{i_m}` over `2 ≤ i_1 ≪ ⋯ ≤ n−1`; and **`ρ_k` is the left-packed term of `e_k`**: `ρ_{2m} = β_1β_3⋯β_{2m−1}`, `ρ_{2m+1} = e_1β_2β_4⋯β_{2m}`.
For `x_a > 0` all `β_i > 0`, so `e_k ≥ ρ_k` term by term and `∏_{a<b}(x_a+x_b) = ∏ρ_k ≤ ∏e_k` — Hadamard's inequality for the (totally non-negative) Hurwitz matrix. **(TD) is the same inequality at the place `2`: `|∏_{a<b}(x_a+x_b)|_2 ≤ ∏_k|e_k|_2`.** At the real place it is proved termwise, by positivity: nothing cancels inside a continuant. At `2` the termwise statement is false (below), and the law is exactly a bound on the *total* cancellation the continuants can carry. (The twin is for positive reals; it is not a statement about the complex embeddings of the polygon.)
**Routh in characteristic `2` is weighted deletion.** For `S ⊂ T` let `c_S := e_{|S|}(S)·\mathrm{Vand}(S)`, so `v(c_S) = Ω(S)`.
- `[P]` **`Δ_k = Σ_{|S|=k}c_S`.** `Δ_k = s_{δ_k}(x_1,…,x_n) = P_{δ_k}(x;−1)`, and the Hall–Littlewood formula gives `P_{δ_k} = Σ_{|S|=k}e(S)∏_{a<b∈S}(x_a+x_b)∏_{a∈S,c∉S}\frac{x_a+x_c}{x_a−x_c}`, whose last factor is `≡ 1 \bmod 2`. The `k`-th Hurwitz minor is the partition function of the `k`-subsets with weight `w^{Ω(S)}`: `v(Δ_k) ≥ \min_{|S|=k}Ω(S)`, with equality iff the number of minimisers is odd.
- `[T]` (`[P]` for `k = 1`: `e_1E + E' = Y·Σ_ax_a^2E_{T∖a}`) **the whole Routh orbit:** with `A_k` the fraction-free rows, **`Δ_kA_k(Y^2) + Δ_{k−1}\,Y\,A_{k+1}(Y^2) = Σ_{|S|=k}c_S^2\,E_{T∖S}(Y)`** — the `k`-th remainder is the `c^2`-weighted average of the record polynomials of the complements of the `k`-subsets (Sylvester's subresultant formula, with `\mathrm{Vand}·\mathrm{Vand}^- = \mathrm{Vand}^2`). Its `Y`-coefficient:
  > **`ρ_{k+1}/ρ_k = Δ_{k+1}Δ_{k−1}/Δ_k^2 = ⟨e_1(T∖S)⟩_{|S|=k}`** — each Routh step multiplies the pivot by a weighted mean *centre of gravity* of the complements, and `Ω(T) = Σ_{k<n−1}(n−1−k)\,v⟨e_1(T∖S)⟩_k`.
- `[T]` **`n` even: every second pivot is a unit**, `v(Δ_{2m}) = v(Δ_{2m−1})` — all `9 908` subsets of `[0,16)` through `0` with `n = 2, 4, 6, 8`. `[P]` for `m = 1`: `Δ_2 = p_1^3 + p_3` and `v(p_3) = v(p_1) > 0`, because `q ↦ q^3` is an automorphism of `𝔽_2[[w]]` (the Galois action survives in the horizon). So Routh collapses to Euclid on `(E_e, E_o) = (E + YE', E')` with `n/2` pivots, `Σr_{2m−1} = Ω`, and on the same sets these are positive and non-decreasing, `0 < r_1 ≤ r_3 ≤ ⋯` `[T]`. For `n` odd a pivot can have negative valuation (first: `\{0,1,2,4,6\}`, `r = (0, 13, −3, 10)`).
**`[X]` The induction on degree does not close.** Three forms, each false:
1. *Termwise Fischer* `v(e_k) ≤ v(ρ_k)` (the real proof read at `2`): the `4`-arc has `v(e_2) = 2`, `v(ρ_2) = 0`.
2. *The law along the orbit*, `D(F_k) ≤ Ω(F_k) = Σ_{i>k}v(ρ_i)` for the `k`-th remainder `F_k`: false for `105/1365`, `72/3003`, `476/5005`, `516/6435` sets at `n = 5, 6, 7, 8` (none for `n ≤ 4`); `\{0,1,2,4,6,9\}` has slack `(10, 3, −1, 6, 0)`. The remainders are *averages* of record polynomials, not record polynomials, and the law is not a law about polynomials with roots in one residue disc (`u_1+u_2+u_3+u_4 = 0` kills `e_1` with distinct roots): it uses that the `x_a` are monomials in `q`, and one Routh step forgets that.
3. *The tail law* `Σ_{j≥k}v(e_j) ≤ v(Δ_{n−1}/Δ_{k−1})` — pivots against the *original* records, a telescoping strengthening: `0` violations on all `9 948` sets with `n ≤ 7` (and on the `6 435` with `n = 9`, scratch), and **exactly two at `n = 8`**: `T = \{0,1,4,6,9,10,11,15\}` and its mirror, `v(e_j) = (4,4,4,28,4,4,4)`, `D = Ω = 52`, pivots `(4, 10, 14, 24)` — an equality case of (TD₂) in which the middle record alone carries more than half of the total and exceeds the largest pivot, so no majorisation between pivots and records survives either.
A census of Hadamard's inequality on the principal minors of the Hurwitz matrix (`n = 8`, `250` sets, scratch) found it unviolated only on the full matrix, on the minors supported on odd indices (the Hurwitz matrix of `E'`) and on trivially triangular ones: no chain of principal minors carries the law up one index at a time.
**What survives `[P]`.** For `n` even, with `b_m = v(β_{2m})` (the `β_{odd}` are units) and the continuants `K_m = e_{2m}`, `K'_m = e_{2m+1}/e_1`:
> **(TD₂) `⟺ Σ_{m=1}^{n/2−1}\big[v(K_m) + v(K'_m)\big] ≤ Σ_{m=1}^{n/2−1}(n/2 − m)\,b_m`** — the right side is the valuation of the left-packed terms `β_2β_4⋯β_{2m}` of the `K'_m`; the `8`-arc: `16 + 0 ≤ 3·2 + 2·6 + 2 = 20`.
`[D]` So Routh's algorithm names the law — it is Hadamard's inequality with positivity taken away — and gives exact formulas for every quantity in it, but not a proof: the `2`-adic substitute for positivity is "no ties", ties are the entire content, and the equality case above shows the budget can be spent in a single record, so a proof has to be global in `j`. This matches (BF) false (§91), the per-octave law false (§106) and the incremental form false (`THE_TOTAL_DEPTH_LAW` L3): every local refinement of (TD) tried so far fails, several of them only barely.
**`[T]`** `experiments/ns1006cc_routh.py` (`12` s): H1 the continuant, `e_k ≥ ρ_k` and Hadamard over `ℚ_{>0}` (`1 400` identities); R1, R2 on all subsets of `[0,8)` through `0` (`518` stages); R3; X1–X3 with the counts and witnesses above asserted; (TD₂) re-checked on the `16 383` sets visited, `0` violations.

## 115. Stability theory, root locus and Wald's maximin: the Routh–Hurwitz criterion of the polygon, synchronised branches, and the game that defines `δ^*` `[P]` / `[T]` / `[C]` / `[X]` / `[D]`

**Stable polynomials: the dictionary `[P]`/`[D]`.** Read `E_T(Y) = ∏(1+x_aY)` as a characteristic polynomial, poles `−1/x_a`.
- *Hurwitz-stable* `⟺` `T` lies in an open half-circle (rotate first; a rotation multiplies `e_j` by a unit).
- Orlando's `Δ_{n−1} = ∏_{a<b}(x_a+x_b)` is the determinant of the **Lyapunov operator** `X ↦ DX + XD` on skew matrices: *pair-free `⟺` the Lyapunov equation is uniquely solvable `⟺` no pole pair `(s, −s)`.* An antipodal pair is a pole pair `±s`, marginal stability of Hopf type; `e_n` is a unit, so the other boundary (a pole at the origin) never occurs: **on the polygon the only way to lose stability is a fibre of the fold.**
- `Ω(T) = Σ_{a<b}v(x_a+x_b)` is the total `2`-adic **stability margin** — each pair contributes its closeness to being antipodal, `h/2^k` at turn `1/2^{k+1}` (§106) — and (TD) says *the records cannot be deeper in total than the margin is thin.*
- **Hermite–Biehler.** `E = E_e(Y^2) + YE_o(Y^2)` is stable iff the roots of `E_e` and `E_o` interlace. The split is by the fold variable `Z = Y^2`, and `\mathrm{Res}(E_e,E_o) = ±∏_{a<b}(x_a+x_b)` (checked mod a split prime), so `Ω = v(\mathrm{Res}(E_e,E_o))` — with the leading coefficients normalised, `Σ_{i,j}v(ξ_i − η_j)`: the `2`-adic proximity of the two root sets that would interlace.
- **Stodola's condition** (stable `⟹` all coefficients positive) is `(K1)`; the **Routh–Hurwitz criterion** (stable `⟺` all `Δ_k > 0`) is (RH) below. Over `ℝ` the second gives the first because the continuant of §114 has positive terms; on the polygon the continuant exists (given (RH)) and `(K1)` says it does not cancel completely.
- `[X]` Newton's inequalities (log-concavity: `2v(e_k) ≤ v(e_{k−1}) + v(e_{k+1})`) fail at `2` on the `8`-arc (`14 > 0 + 6`): of the classical inequalities of stable polynomials only Hadamard's is a candidate at `2`.
**(RH), the Routh–Hurwitz criterion of the polygon `[C]`, measured `[T]`.**
> **For pair-free `T ⊂ μ_{2^m}` every Hurwitz minor `Δ_k(T) = s_{δ_k}(T)`, `1 ≤ k ≤ |T|`, is non-zero** — Routh's first singular case (zero pivot in a non-zero row) never occurs.
`k = 1` is `e_1 ≠ 0`, `k = |T|−1` is Orlando's product; in between the statement is new to the repository (grep). No exception on all `6 544` pair-free sets of `μ_{16}`, all `25 930` sets through `1` with `|T| ≤ 5` in `μ_{32}`, and `8 000 / 2 000 / 300` random sets in `μ_{32}, μ_{64}, μ_{128}` (non-vanishing modulo the split prime `998244353` proves non-vanishing in `ℤ[ζ]`). It is a statement of the same kind as `(K1)`: a Schur function — `s_{δ_k}` in place of `s_{1^k}` — that does not vanish on pair-free sets; in the horizon `Δ_k ≢ 0` always (§114).
`[P]` `s_{δ_k}` lies in the ring of odd power sums, so it is blind to antipodal pairs: `Δ_k(T) = Δ_k(T^{pf})`, which is `0` for `k > |T^{pf}|`. Hence, given (RH), **Routh's array of any `T` has exactly `|T^{pf}|` regular rows, then a row of zeros, and its auxiliary polynomial is `L_{sat}(Y^2)`**: Routh's *second* singular case — "roots symmetric about the origin" in every textbook — is the fold, and the octave normal form (§59) is Routh's algorithm iterated on its own auxiliary polynomials. `[T]` `9 000` random sets in `μ_{16}, μ_{32}, μ_{64}`, no exception.
**Root locus `[P]`/`[T]`.** A line `u + γw` is a root locus with gain `γ`: open-loop poles the locator of `u` (`γ = 0`), open-loop zeros the locator of `w` (`γ = ∞`), closed-loop polynomial `L_γ` the null vector of the Hankel pencil (§64). For `N = 2t` it is unique; at the prize rung the kernel has `t+1−a` dimensions — pole placement with spare freedom. **A bad gain is one at which all `t` closed-loop poles sit on vertices of the polygon at once.** Each vertex lies on the locus at `≤ a` gains (`L_γ(x)` has degree `≤ a` in `γ`), so the locus visits the polygon `≤ an` times and `\#\text{bad} ≤ an/t`.
`[T]` `(n,k,p) = (16,8,97)`, `t = a = 4`: twelve random lines visit the polygon `15.7` times on average (`≈ n`: a quartic in `γ` has one rational root on average) and *never more than twice at the same gain*; the two-term line `(e_0,e_4)` has `L_γ = 1 − γY^4`, `16` visits, **all at `4` gains, `4` at a time**; the mirror line `(e_0+e_7, e_3−e_4)` has `30` visits: `2` bad gains, `2` gains with three vertices, `8` with two.
So every line meets the polygon about equally often; **structure is synchronisation of the branches** — `L_γ(Y) = Λ_γ(Y^M)` locks them into `M`-stars that reach the polygon together — and (R) says nothing else synchronises them. The *crossover equation* of root-locus analysis, `u(s)w(−s) − u(−s)w(s) = 0` (gains at which the locus has a pole pair `±s`), is the discriminant of the folded conic of §94 `[P]`.
**Wald's maximin `[D]`/`[T]`/`[X]`.** `δ^*` is the value of a game against nature: the verifier chooses the rung, nature (the prover) the line, the payoff is the slack `A − \log_2\#\text{bad}(ℓ, a)`, and `δ^* = \max\{δ : \min_ℓ \text{payoff} ≥ 0\}`; the `2.3` bits are the robustness margin of the decision. Averages over lines (Poisson, §62; the circle method, §75) are the *Bayes* value under the uniform prior and say nothing about the maximin value; Wald's least favourable prior is the point mass on the extremal family. Robust control has three tools for such a game and each has its counterpart:
the **small-gain theorem** (a norm bound valid for every perturbation, conservative) is the large-field theorem M8 and the Johnson-type bounds; **Kharitonov's and the edge theorem** (the worst case over a polytope of polynomials is attained on finitely many structured extreme members) are (R); and the failure of vertex results under unstructured perturbations is (K).
`[T]` The toy game `(n,k) = (8,4)`, rung `a = 2` (`t = 2`, `N = 4`), **all** lines of `ℙ^3(𝔽_p)`, projective count of bad points (`experiments/ns1006cd_control.py` C4; `p = 73` scratch, `6` min):
| `p` | lines | histogram of `\#`bad `= 0,1,2,…` | `V(2) = \max_ℓ` | maximisers |
|---|---|---|---|---|
| `17` | `89 030` | `14376, 35256, 21640, 11064, 5958, 456, 256, 24` | **`7`** | `24` |
| `41` | `2 898 086` | `1420636, 1136264, 238744, 82256, 19306, 600, 280` | **`6`** | `280` |
| `73` | `28 797 990` | `19439596, 8138696, 903544, 277904, 37370, 600, 280` | **`6`** | `280` |
The top of the histogram is the same at `p = 41` and `73` (`600` lines with five bad points, `280` with six): it is structural. **The `280` maximisers are exactly the lines `W_S ∩ W_{S'}` for the `280 = \binom83\binom53/2` pairs of disjoint triangles `S, S'`**: two planes of `ℙ^3` meet in a line, which meets the three sides of each triangle, and the six chords are the six sides (asserted for every maximiser at `p = 41`). `96` of them have a mirror symmetry (among them `(e_0+e_3,\ e_1−e_2)`, `6` at each of `20` primes `≤ 457`), `8` a rotation, `176` none; the two-term (edge) lines give `4` at every prime; at `p = 17` aliases add a seventh point on `24` lines.
In general, for `N = 2t`, `ℓ = W_S ∩ W_{S'}` with `|S| = |S'| = t+1` disjoint carries `2(t+1)` bad points — `[T]` `(16,8,97)`, `t = 4`: exactly `10` on `40/40` random double simplices, all facets of `S` or `S'`, against `4` on the best monomial line (§56). This is the **sparse component** of `THE_SECTION_FREE_FRAME` §2 (level sets of an `R`-sparse line, `≤ t+1` per component; `CHAIN.md` B130's retraction), occurring twice — which Lemma 1 there allows because `|S ∪ S'| > N`.
`[C]` (dimension count, verified only at the two sizes above) a line can lie in up to `⌊(N−2)/(a−1)⌋` generic `W_S`, `|S| = t+1`, with `t+1` level-set certificates each: `≈ N^2/a`, at the prize `64·2^{19} ≈ 2^{25}` — `64` times the single-component figure quoted there, and still nothing against `2^{126.857}`.
**Reading.** `[X]` The literal edge theorem — worst case on two-term lines — is false, and at toy size the least favourable lines are not periodic at all but *sparse*. The Kharitonov set has three kinds of members: periodic (two-term lines), mirror (a sign row), both exponential in `n/M`, and sparse (simplices), polynomial in `n`; which one is least favourable depends on the scale, and the periodic census overtakes only when `3^{n/2M}/(n/M) ≫ N^2/a`. (R) is "nothing else"; (K) is "at the given prime nothing beats them" — true here at `p = 41, 73`, **false at `p = 17` (`7 > 6`): both statements, and the non-uniformity of (K) in the prime, are visible at toy size.**
`[D]` What the framing buys: a name and a classical home for each open statement — `(K1)` = Stodola, (RH) = Routh–Hurwitz, (TD) = Hadamard at `2`, (R) = Kharitonov/edge, (K) = robustness of the vertex result, `δ^*` = a maximin value — and one new measured conjecture, (RH). What it does not buy: a proof; the classical proofs all run on positivity, which `2` does not have (§114).
**`[T]`** `experiments/ns1006cd_control.py` (`40` s): C1 (RH); C2 zero row `=` fold; C3 the root-locus visit counts above (asserted); C4 the exhaustive games at `p = 17, 41` with histograms, maximiser counts, symmetry classes and the double-triangle structure (asserted), the two structured lines at `20` primes; C5 the double simplices at `(16,8,97)`.

## 116. The Boolean ring, ANF and the universality of NAND: the horizon is ANF with a carry, and universality argues the wrong way `[P]` / `[T]` / `[D]`

**Question.** Can the prize be proved from the universality of NAND in the Boolean ring — "if the fold were not the only mechanism there would be more operations"?
**What is exactly true `[P]`.** `1 + x_aY` *is* NAND in algebraic normal form, so `E_T(Y) = ∏_a(1+x_aY)` is an AND of NANDs and the records are the homogeneous parts of its ANF. Put `w_i = q^{2^i} + 1` (`= w^{2^i}` in the horizon), `i < s`. Then `q^v = ∏_{i∈v}(1+w_i)` (Lucas), and the monomials `w_I = ∏_{i∈I}w_i` are a basis of three rings that differ only in the square of a variable:
> **Boolean** `w_i^2 = w_i` (functions on the cube; Frobenius is the identity) · **Reed–Muller** `w_i^2 = 0` (the group ring of `(ℤ/2)^s`: exponents add by XOR, no carry; powers of the radical are the RM codes) · **horizon `𝔽_2[ℤ/2^s]`: `w_i^2 = w_{i+1}` — the carry, which is Frobenius, which is the fold.**
The `w`-expansion of a set `F ⊂ ℤ/2^s` is its ANF (coefficient of `w^i` `= \#\{v ∈ F : v ⊇ i\} \bmod 2`, the superset Möbius transform; `[T]` `2 000` random sets), and **depth is the first non-zero ANF coefficient in the integer order of the monomials** (Reed–Muller theory orders them by degree `|I|` instead).
So the intuition has a precise true form. In the Boolean ring everything is Lucas pointwise — `e_j(ω) = \binom{m(ω)}{j} \bmod 2`, `m(ω) = \#\{a : t_a ∩ ω = ∅\}`, depth `0` or `∞` — and the horizon ring has exactly **one more operation, the carry; all depth is carry.** And over `ℤ` the ideal of additive relations among `2^m`-th roots of unity is principal, `(x^h+1)`: the antipodal pair is the *only* additive relation. That proves `(K1)` for `j = 1` and reduces every `j` to a counting statement — the subset sums `N_r(j) = \#\{|S| = j : σ(S) ≡ r\}` are not antipodally balanced — but it does not prove it: one relation can be triggered by many subsets at once.
**Why universality is not a proof: Post's lattice `[P]`/`[T]`.** Universality is expressive completeness, and by the Galois correspondence between clones and invariant relations a set of operations preserves a non-trivial relation **iff it is not complete**. A rigidity theorem needs an invariant, hence *non*-universality. The non-linear operation actually present is the carry of integer addition, and the full adder `\{x⊕y⊕z, \mathrm{MAJ}\}` generates exactly the `8` self-dual idempotent functions of three variables (Post's `D_1`; NAND is not among them). Its invariant is the bit complement `v ↦ 2^s−1−v`, a reflection of the polygon: **the mirror law is the Post invariant of the carry.**
But **with the constants `0, 1` the full adder generates all `256` functions: adding a constant is universal**, and the points of `T` are constants. `[D]` So the operations that build subset sums preserve no Boolean relation at all. This is consistent with every closure-type invariant tried so far failing — (BF) §91, the per-octave law §106, the Routh orbit §114 — and it says where not to look: what makes (TD) true cannot be a closure property of the operations; it has to come from the *symmetric* way a record is assembled (the sum over **all** `j`-subsets), which universality does not see.
**Control: remove the carry `[T]`.** In the Reed–Muller ring (`e_j(T) = Σ_{|S|=j}q^{⊕S}`) records **vanish**: among the sets through `0` in `(ℤ/2)^4`, on `35/455`, `483/3003`, `435/6435` of those of size `4, 6, 8` (none of odd size); on every affine subspace of dimension `≥ 2` (`50/50`; `[P]` on a subspace every non-zero product of two points occurs `2^{d−1}` times) and on non-affine sets as well (`\{0,…,5\}`, `j = 3`). With the carry — the same sets, integer exponents — no record vanishes, and the plane `\{0,1,2,3\}` has `e_2` of depth `2`.
**So `(K1)` and (TD₂) are statements about the carry: it is what resolves the vanishing records of the carry-free world to finite depth, and the law bounds by how much.** In the carry-free world every point is its own antipode and subspaces play the role of pullbacks.
`[D]` **Answer: no.** NAND's universality cannot prove the prize, for a structural reason — complete clones have no invariants — and the adder with constants is complete. What the framing gives: the horizon as "ANF with a carry" (the fold is the one extra operation), depth as a first ANF coefficient, the mirror law as the Post invariant of addition, and a control experiment showing that the carry is the whole content of the first-digit law.
**`[T]`** `experiments/ns1006ce_nand.py` (`2` min): B1 the ANF identity; B2 the carry-free control with the counts above asserted, against the carried records; B3 the two clone closures.

## 117. Is the carry the ternary tree? Yes as generate / propagate / kill, no as arithmetic mod `3` `[P]` / `[T]` / `[D]`

**The carry alphabet is ternary `[P]`.** A fibre `\{x, −x\}` of the fold carries two occupancy bits `(a, b)`. In the theory of adders the pair of input bits at one position has a *carry status*: **K**ill `(00)`, **P**ropagate `(01, 10)`, **G**enerate `(11)`. That is the fibre: empty, one point (with a sign: which one), an antipodal pair. Counting by status is `(K + P + G)^h = (1 + 2x + x^2)^h = (1+x)^{2h}` — §59's "ternary/binary alternation" — and
> **the ternary tree (`3^h` pair-free sets, the `3` of `c = ½\log_23` in the closed form for `a^*`) is exactly the set of configurations that generate no carry: `3 = K + P_+ + P_-`. The carry is the fourth state, `G`, and it leaves the tree for the octave below.**
**The fold is a half adder `[P]`/`[T]`.** Modulo `2` (in `ℤ[ζ]/2 = 𝔽_2[ℤ/h]`, where `−1 = 1`): `E_T(Y) = ∏_{P}(1 + xY)·∏_{G}(1 + x^2Y^2)`. The sum bit `a ⊕ b` stays in this octave, the carry bit `a ∧ b` moves to the variable `Y^2` of the next — the same identity `(1+xY)^2 = 1 + x^2Y^2` as the carry `w_i^2 = w_{i+1}` of §116. Carried points can pair up again, so the octave normal form `L_T = ∏_jL_{W_j}(Y^{2^{m−j}})`, `t = Σ|W_j|2^{m−j}` (§59), is **carry propagation**, a maximal `2`-adic ball of size `2^k` (§85) is a carry chain of length `k`, and "pair-free" means "carry-free".
Along the tree the node states are *full / empty / mixed* with `(F,F) ↦ F`, `(E,E) ↦ E`, everything else `↦ M` — Kleene's three-valued logic; the maximal `F`-nodes are the balls.
**The carry of a record is a sign `[P]`/`[T]`.** For `T = (A, ε)` (positions `A ⊂ ℤ/h`, signs `ε`): `e_j(T) = Σ_{|S|=j}\big(∏_{a∈S}ε_a\big)(−1)^{\mathrm{wrap}(S)}ζ^{σ_A(S) \bmod h}`, `\mathrm{wrap}(S) = ⌊σ_A(S)/h⌋` — the carry out of the low bits of the subset sum. The letters of the ternary word enter multiplicatively and linearly (the character `B_N`, §107); the carry enters through the wrap. For the positive lift, where the first digit vanishes (`N_r` even for every `r`),
> **`κ_j(r) = N_r/2 + N_r^- \pmod 2`**, `N_r = \#\{S : σ_A(S) ≡ r\}`, `N_r^- = \#\{S : \text{odd wrap}\}` — the second digit of §107 is **two carries: the carry of the count and the parity of the wraps**, and a record vanishes mod `4` iff the signs of the ternary word can cancel them (`κ_j ∈ V_j`).
**Not mod `3` `[P]`.** The three states form a monoid (`P` neutral, `K` and `G` absorbing; on the tree, Kleene logic), not the group `ℤ/3`: there is no subtraction of carries. And no function of the exponent modulo `3` is defined on the polygon, because `ℤ/2^m` has no quotient of order `3`. The number `3` does act, differently: `(ℤ/2^m)^× = ±⟨3⟩`, so `q ↦ q^3` generates the Galois action that survives in the horizon (§114), and `3v = v + 2v` is itself an addition with carries.
`[D]` So: the ternary tree is the carry-free part of the fold, the carry is what connects one ternary level to the next (pairs become points), and at the level of records the carry is the sign that the ternary letters have to cancel. This is a restatement of §41 (orientation `=` chirality `+` the carry cocycle of `0 → ℤ/2 → ℤ/n → ℤ/h → 0`), §59, §85, §107 in one language; it proves nothing new.
**`[T]`** `experiments/ns1006cf_carry_ternary.py` (`3` s): K1 status counts on all `65 536` subsets of `ℤ/16`; K2 the half-adder identity on `3 000` random subsets of `ℤ/16`, `ℤ/32`; K3 the wrap formula on every record and the two-carry formula on the `238` records with vanishing first digit among `6 000` random folds (`h = 16`; both carries present in `199`).

## 118. Which way the spheres twist, chirality, and positivity as resonance `[P]` / `[T]` / `[D]`

**Two different `ℤ/2`'s `[P]`.** The twists of the polygon are the Galois maps `x ↦ x^g`, `g` odd, and `(ℤ/2^m)^× = \{±1\} × ⟨3⟩` (§15). The factor `⟨3⟩` is the *winding number* (orientation-preserving); **`g = −1` is the mirror, and that is the chirality in the geometric sense**: it reverses the sense of rotation and conjugates every record, `e_j(T^{−1}) = \overline{e_j(T)}`.
The "chirality bit" `ε` of §29/§41 — which of `x, −x` — is something else: the sheet of the double cover (a spin), exchanged by the deck transformation `x ↦ −x`, which is a half-turn and preserves orientation. Together with the mirror it gives the Klein four-group of §79.
**Which way.** Each archimedean sphere (§88) belongs to a *pair* of conjugate embeddings `g, −g`: the two chiralities are the same place seen from its two sides, and `J` (§68) is the reflection in the equator. **No absolute value sees the handedness**: `|e_j(T^{−1})|_v = |e_j(T)|_v` at every archimedean `v`, and the depths agree (`[T]` `1 159` records in `μ_{64}`); at a split prime the mirror exchanges `𝔭` and `\bar𝔭`, i.e. the generator `ω` and `ω^{−1}` of the same domain, so the census of accidents is mirror-symmetric too. The problem is achiral.
What does twist is the sheet: once round the horizon `\sqrt{e_t} ↦ −\sqrt{e_t}` (§6¾), a Möbius half-twist of the bundle of palindromic coefficients, non-trivial iff `t` is even. A half-twist is a class in `ℤ/2`, not in `ℤ`: it has a parity and no direction. So "which way" has no intrinsic answer, and "whether" is the parity of `t`.
**Positivity is resonance `[P]`/`[T]`.** `p_f(T) = Σ_{x∈T}x^f` is `t` times the centre of gravity of `T` wound `f` times round the circle, and `|p_f(T)| ≤ t` with **equality iff the wound set is a single point, iff `T` lies in one coset of `μ_{\gcd(f,n)}`** — for `f = 2^k`, inside one `2`-adic ball (`[T]` all `2`-, `3`-, `4`-subsets of `ℤ/32`, all `f`). Yes: positivity — every term in phase, equality in the triangle inequality — is exactly the centre of gravity reaching the rim when the winding matches the period of the set. A pullback of period `M` resonates at the multiples of `n/M` and is silent elsewhere (the comb of §103).
**Why the real proof has no analogue `[P]`/`[T]`.** Hadamard's inequality (§114) needs every term of a continuant in phase. For a record, `e_j(T) = Σ_Sζ^{σ(S)}`, the available substitute is *sector positivity*: if `T` lies in an arc of `w` steps and `jw < n/2`, all terms lie in an open half-plane and `|e_j(T)| ≥ \binom tj\cos(πjw/n) > 0`. Twists are Galois, so **one winding `g` at which `T^g` is sector-positive proves `e_j(T) ≠ 0`.** Share of random pair-free sets for which some twist makes every record positive:
| `n` | `t = 2` | `3` | `4` | `5` | `6` | `≥ 7` |
|---|---|---|---|---|---|---|
| `32` | `100` | `100` | `27` | `6` | `0` | `0` |
| `64` | `100` | `100` | `58` | `19` | `1` | `0` |
| `128` | `100` | `100` | `80` | `43` | `1` | `0` |
| `256` | `100` | `100` | `87` | `68` | `4` | `0` |
(per cent, `300` sets each). **Positivity exists only in the cluster regime** — a handful of points that some winding gathers into a short arc; `j·w < n/2` with `w ≥ t−1` forces `t ≲ \sqrt n`, and generic sets fall out at `t = 6`. Beyond it there is no winding at which a set is positive, the terms of a record point in all directions, and what the law bounds is the cancellation itself: that is why the work is done at the place `2`, by carries (§116–117), and not at infinity, by phases.
`[D]` One picture for both halves of the question: a winding that matches the set gives resonance (positivity, the rim); the mirror winding gives the conjugate; and the twist that has no direction is the sign of the square root — the spin — which is where the carry lives.
**`[T]`** `experiments/ns1006cg_winding_positivity.py` (`3` s): W1 resonance; W2/W3 the sector bound and the table above; W4 mirror invariance of depths.

## 119. Bits as coordinates on the tower, what is complete at `8`, and the fold path `[P]` / `[T]` / `[D]`

**The bits are the coordinates in the dimensions below `[P]`.** For `x = ζ^v`, `v = Σv_i2^i ∈ ℤ/2^m`: the image of `x` on the folded circle `μ_{2^k}` is given by the `k` low bits of `v`; one fold deletes the *top* bit, which is the sheet (`x` or `−x`); so **a point is a path in the preimage tree, bit `i` is the branch taken between `μ_{2^i}` and `μ_{2^{i+1}}`**, and `v_2(a−b)` — the quantity `Ω` is made of — is the number of common low bits, the level down to which two paths coincide (`[T]` all pairs in `ℤ/64`).
In the horizon the same bits are the variables of §116: `q^v = ∏_i(1+w_i)^{v_i}`, `w_i = w^{2^i}`, one variable per octave. A set `T` is a subtree, and its nodes carry the states `K/P/G` of §117.
**What is complete at `8` `[P]`/`[T]`.** `(ℤ/8)^× = \{1,3,5,7\}` is the four-group, generated by **the mirror `−1` and the sheet swap `5 = 1 + 4`** (`g = 1 + n/2` is the half-turn on odd vertices and the identity on even ones): at the octagon the two `ℤ/2`'s of §118 are the *whole* twist group, `3 = −5` is their composite, and `\mathrm{Gal}(ℚ(ζ_8)) = V_4` with the three quadratic subfields `ℚ(i), ℚ(\sqrt2), ℚ(\sqrt{−2})`.
It is complete in a stronger sense: every odd square is `≡ 1 \pmod 8`, and conversely **an odd `g` is a square mod `2^m` iff `g ≡ 1 \pmod 8`** (`m ≤ 12` checked; Hensel at `2` starts at `8`), i.e. `ℤ_2^×/(ℤ_2^×)^2 = (ℤ/8)^×`: the obstruction to un-folding a twist is exactly "mirror, sheet", and nothing new appears above `8`. What does appear above `8` is the winding `⟨3⟩` of order `2^{m−2}` — twists that are not involutions, where the unsymmetric rigid configurations begin (§29).
The quadratic Gauss sum of the polygon is `Σ_vζ^{v^2} = (1+i)\sqrt n` for every `n = 4,…,1024`: its phase is the vertex `ζ_8`, the diagonal of §106. `[D]` The other famous eights (signatures of even unimodular lattices, Bott periodicity) are this same phase, the Weil index of `x^2` at the prime `2`; nothing here uses them.
**The sequence of bits is a fold path — of a point, of a monomial, and of an error set `[P]`/`[T]`.** With the FRI fold `f ↦ f_e + γf_o`:
- *a point* `x` is queried along `x, x^2, x^4, …`: its bits read from the top, the sheet at each round;
- *a monomial* follows the bits of its exponent: **`x^j ↦ ∏_iγ_i^{j_i}`** (all `j < 32`), the multilinear monomial — the ANF monomial of §116 with the challenges in place of the `1+w_i`; a codeword folds to the multilinear evaluation of its coefficient vector at `(γ_0,…,γ_{m−1})`;
- *an error set* `T` folds to `T^2` (delete the top bit of every point): `[T]` `300` pair-free sets, a generic challenge leaves exactly `T^2`; **the folded error at `x^2` vanishes exactly at `γ = −x`** on a singly occupied fibre — the challenges that lighten the word are the antipodes of its own error points.
So the relative weight along the path is **`δ_k = 2^k|T^{(k)}|/n ∈ [δ, 2^kδ]`**: it doubles at every carry-free (pair-free) level and stays put at a pullback level. **The path is the unique-decoding path exactly while `δ_k < (1−ρ)/2`**; a pair-free error set leaves the unique-decoding radius after `\log_2\frac{1−ρ}{2δ}` folds, a pullback never does. Past that point the path can branch (several codewords within `δ_k`), and MCA at radius `δ` is the measure of the branching at one fold: a bad `γ` is a challenge at which the folded word is close to a codeword that is *not* the fold of a common one.
`[D]` So: yes, the bits are the coordinates in the dimensions below; yes, `8` is where mirror and sheet together exhaust the twists and the square classes; and the bit sequence is the path — unique for points and monomials always, for words only inside the radius that the carries allow. `δ^*` is the statement of how far outside it one fold still does not branch.
**`[T]`** `experiments/ns1006ch_bits_paths.py` (`< 1` s): P1 bits and levels; P2 the four-group, squares mod `2^m`, `1+n/2`, the Gauss sum; P3 monomial paths and the fold of error sets over a split prime.

## 120. What the phases show, at infinity and at the singularity `[P]` / `[T]` / `[D]`

**Points: the two places read the same bit string from opposite ends `[P]`/`[T]`.** At infinity a vertex is a pure phase — `|x| = 1`, angle `2π·0.v_{m−1}…v_0`, the bits read from the **top** (the first bit is the half-turn). At the singularity (the prime `2`, `ξ → 1`) a vertex has **no phase at all**: `x ≡ 1 \pmod π`, and the residue field `𝔽_2` has a single unit; it has only a depth, `v(x−1) = 2^{v_2(v)}`, the bits read from the **bottom**. At a split prime it is again a pure phase (`μ_n ⊂ 𝔽_p^×`) and there is no modulus.
So the antipode `−1` is the farthest vertex from `1` at infinity and the nearest at `2`, and for a chord the two readings are tied by the product formula: **`Σ_{g\ \mathrm{odd}}\log_2|1 − ζ^{gv}| = 2^{v_2(v)}`** — *depth at the singularity `=` log-size at infinity, summed over the windings* (`n = 4,…,256`, every `v`).
**Records: one polynomial, read at two places `[P]`/`[T]`.** `f_j(ξ) = Σ_{|S|=j}ξ^{σ(S)} ∈ ℤ[ξ]` has `f_j(1) = \binom tj` and `f_j(ζ) = e_j(T) = c∏_ρ(ζ − ρ)`. **At the singularity every term is in phase** — it is the one place where positivity (§118) is automatic — so nothing cancels by interference there; what cancels is the *count*, `\binom tj`, through its carries (Kummer), and the depth of a record is the `2`-adic proximity of `ζ` to the zeros `ρ`. At infinity modulus and phase are the real and imaginary parts of the same sum, `Σ_ρ\log(ζ − ρ)`.
Moving `ξ = e^{iθ}` from the singularity (`θ = 0`) to the horizon point (`θ = 2π/n`), `f_j/\binom tj` is the characteristic function of the subset sums: the phase winds at the rate of the mean subset sum — the *angular centre of gravity* of §110 — and departs from that line only where the modulus dips towards a zero, by a jump of about `π`.
`[T]` (`μ_{64}`, `t = 5`, `j = 1, 2`): for clusters (inside an arc of `6` steps) the detrended phase never leaves `(−π/2, π/2)` — `0/120`, positivity carried all the way from the singularity to the horizon; for generic pair-free sets it does in `33/120` (up to `3.74` rad): interference. **The linear part of the phase shows where the set is; the excursions show how close it came to cancelling.** Neither shows the depth, which is read off the same zeros in the other metric.
**The phase of the fold itself `[P]` (classical; Weil's reciprocity quoted from memory).** The singularity does carry one phase, that of the quadratic map. The Gauss sum of the polygon is `(1+i)\sqrt n` (§119): modulus `\sqrt n`, phase `ζ_8`, and by Landsberg–Schaar (`[T]` `p = 2^m ≤ 256`, `q = 1,…,9` odd) that phase is the Fresnel phase `∫e^{iπx^2}dx = e^{iπ/4}` of `x^2` at infinity.
In Weil's form the local phases of `x^2` multiply to `1` over all places; for a `2`-power conductor only `∞` and `2` contribute, so **the `45°` seen at infinity is the inverse of the phase of the fold at the singularity** — the phase counterpart of the product formula above, and the exact content of "the fold also folds diagonally" (§106).
`[D]` So: at infinity the phases show position (the linear winding), interference (the excursions) and, for the fold, `45°`; at the singularity there is no phase to show — everything is aligned, which is why cancellation there is a matter of carries — except the fold's own eighth root of unity, which reciprocity identifies with the one at infinity. Moduli obey a product formula (depth `=` size); phases obey a reciprocity law (`45° · (−45°) = 1`). Neither proves anything about the prize.
**`[T]`** `experiments/ns1006ci_phases.py` (`2` s): F1 the chord identity and the antipode; F2 the factorisation over the zeros and the phase tracking; F3 Landsberg–Schaar.

## 121. The orthocentre proof as a necessary-and-sufficient statement: what each ingredient buys, where the theorem is really true, and what the prize needs of it `[P]` / `[T]` / `[X]` / `[D]`

**The statement is an iff `[P]`.** Three chords pass through a point (not the centre, not a vertex) **iff** they are the altitudes of an inscribed triangle or a diameter with two chords mirrored in it; and then no fourth chord passes.
*Sufficiency* is elementary and holds for every even `n`: `P = x_1+x_2+x_3` lies on the altitude from `x_i`, which meets the circle again at `−x_jx_l/x_i`, a vertex iff `−1 ∈ μ_n`. *Necessity* uses exactly two things (§2): **(i)** the `12` roots of unity of the six-sine relation can cancel only in antipodal pairs, so each cancellation is an incidence (N) or a half-turn (Π), and off the centre, the circle and infinity only half-turns are left; **(ii)** `ρ^3 = 1 ⟹ ρ = 1` — no `3`-torsion — which excludes the fourth chord and makes the triangle unique.
**Where the theorem is really true `[T]`/`[X]`.** Census of all points of the plane with `≥ 3` chords, `4 ≤ n ≤ 36` (`experiments/ns1006cj_orthocentre_iff.py`):
- odd `n`, and `n = 4, 6`: no such point at all;
- **every even `n ≥ 8` with `3 ∤ n`** (`8, 10, 14, 16, 20, 22, 26, 28, 32, 34`): the dichotomy holds exactly — every concurrent triple is an altitude or a mirror triple, multiplicity `≤ 3` — and for `4 \mid n` the census formula `n(n−4)(n−8)/6 + n(n−4)^2/8` holds too;
- **every multiple of `6`** (`12, 18, 24, 30, 36`): it fails — `60, 1 404, 2 856, 17 100, 9 468` concurrent triples of neither type, multiplicities `4, 5, 5, 7, 5` (Poonen–Rubinstein's pattern, here including the exterior of the circle).
`[X]` So the §0 heading "of the `2^m`-gon" is a sufficient hypothesis, not the necessary one: **the conclusion needs "no `3`-torsion", not "`2`-power".** What `2^m` buys is ingredient (i) for free and for sums of *any* length — the sines at multiples of `π/n` are linearly independent only then; at `n = 10, 20` they are dependent, and the twelve-term relation does not use the dependencies (verified triple by triple in §123). The proof in §2 is a proof for `2^m` only.
**The two ingredients, generalised `[P]`.** (i) *Lam–Leung at `2^m`, any length:* every vanishing `ℤ`-combination of `2^m`-th roots of unity is a combination of antipodal pairs (the ideal of relations is `(x^h+1)`, §116). Hence **every exact dependency among certificates — the vanishing of a determinant, expanded into monomials in the points — is a perfect matching of its monomials into pairs (N) or (Π), i.e. a system of binomial equations: a torsion coset.** Theorem O is the case of eight hexagons, one up to renaming.
(ii) *No odd torsion:* in `μ_{2^∞}` every relation `ρ^k = 1` with `k` odd forces `ρ = 1`, so a binomial system matters only through the `2`-part of its exponents — which is why the only maps that survive are folds (`x ↦ x^{2^e}`), mirrors and half-turns, and why the half-turn is "the only non-trivial thing a vanishing sum knows".
**What the prize needs of it `[D]`.** A proof in this style is *sufficient* and far more than *necessary*:
- *necessary and sufficient for the prize* is one inequality, `\max_ℓ\#\text{bad}(ℓ, a^*) ≤ ε^*p`, together with the attack one rung below — a **count with a factor `≈ 5` to spare** (`6.84` against `1.35`, §86), at one rung, at one prime;
- *the orthocentre style proves a classification* — all consistent matchings carrying more than the free budget are periodic, mirror, root-of-unity or sparse (§115) — which is (R), the iff. The count needs only the "only if" half, only above the free budget, and only up to that factor: unclassified families are harmless if they are few.
- *what does not carry over:* the number of matchings. Six sines have `8` hexagons; the determinant of a family at the prize rung has astronomically many monomials, and sorting the consistent matchings *is* (R). And ingredient (i) is a theorem over `\barℚ` only: modulo `p` sines are dependent, a cancellation need not be a matching, and the difference is (K).
So the necessary-and-sufficient orthocentre proof, for chords, is: *antipodal cancellation `+` no `3`-torsion*, and nothing else; for the prize its role is the template of (R) — cancellation `=` incidence or half-turn, half-turn `=` fold — not the statement that has to be proved, which is weaker and numerical.
**`[T]`** `experiments/ns1006cj_orthocentre_iff.py` (`4` s, floating point with tolerance `10^{−7}`; the `2`-power rows are exact in `ns1006c`): the census above, with the lists of `n` where the dichotomy holds and fails, and the type counts at `n = 8, 16, 32`, asserted.

## 122. Replacing the words by qudits: a line is one Pauli error, `γ` is a measurement basis, and MCA is an uncertainty principle across the mutually unbiased bases `[P]` / `[T]` / `[D]`

**The dictionary `[P]`.** Put a qudit of dimension `p` on every vertex. A Pauli error `X^aZ^b` (`a, b ∈ 𝔽_p^n`) has the syndrome pair `(u, w) = (Ha, Hb)`: **one quantum error is one line.** The transversal Clifford shear `(a,b) ↦ (a+γb, b)` sends the `X`-syndrome to `u + γw`, so the points of the line are the syndromes read in the **`p+1` mutually unbiased bases** of a qudit, indexed by `γ ∈ ℙ^1(𝔽_p)` (for qubits proper, `p = 2`, the three points `u, w, u+w` are the `Z`-, `X`-, `Y`-components: the three discs of §88). Then:
| code words | qudits |
|---|---|
| `u, w ∈ W_T` for one `T` (correlated agreement) | the error has **symplectic weight** `|\mathrm{supp}\,a ∪ \mathrm{supp}\,b| ≤ t`, up to the code |
| `u + γw ∈ W_T` | in the basis `γ` the error *reads* as one of weight `≤ t` |
| bad `γ` | a basis in which a heavy error is misread as a light one |
| `ε_{mca}` | the probability that a random basis is fooled — the verifier's challenge is a choice of measurement basis (§64) |
This is a different quantisation from §64 (there the pencil parameter was a qubit over `ℂ` tensored with a spin; here it is the basis label of `𝔽_p`-qudits) and from the phase space of §28 (positions × frequencies of the polygon); the three agree on what `γ` is — a measurement direction.
**The uncertainty identity `[P]`/`[T]`.** Without the code: every position is invisible in exactly one basis, `γ = −a_x/b_x`, so **`Σ_{γ∈ℙ^1}\big(w_s − \mathrm{wt}(a+γb)\big) = w_s`** — a Pauli error of symplectic weight `w_s` looks lighter by exactly `w_s` in total over the `p+1` bases (`200` random errors, `p = 97`). With the code, at `(16,8,97)`, `t = 5`: an error of symplectic weight `t+1` is misread as weight `t` in **exactly `t+1` bases**, `γ = −a_x/b_x` with `x` the invisible position, and one of weight `t+2` in none (`30` errors each, exact search). That is the sparse component of §115 — the simplex `W_S` — named: *the bases in which one error position disappears*.
**What the code adds, and what the prize says in this language `[D]`.** The light reading in the basis `γ` need not be the shear of one fixed representative: the nearest code word may change with `γ`. That degeneracy is where the periodic families come from — an error that is heavy in every honest sense but, in `3^{n/2M}/(n/M)` bases, coincides with a light error *plus a code word that depends on the basis*. The prize is then:
> **no Pauli error on the register is heavy (symplectic weight `> δn` modulo the code) and yet reads as `δ`-light in more than `ε^*(p+1)` of the mutually unbiased bases** — an uncertainty principle for a Reed–Solomon-encoded register, with `δ^*` the largest `δ` for which it holds.
**What quantum information offers and what it does not `[D]` (results quoted from memory).** *Discretisation of errors:* a general error is a superposition of Pauli errors and the syndrome measurement collapses it onto one of them, so the quantum problem is the classical problem for all lines at once — nothing new is needed, and nothing new is gained. *Entropic uncertainty relations* for a complete set of `d+1` mutually unbiased bases (Ivanović, Sánchez-Ruiz; Maassen–Uffink for two) bound the **average** over the bases;
the prize needs the **number of exceptional bases** to within `2^{−128}` of the whole: Bayes against maximin once more (§115). The framing gives the statement a clean name and places the verifier's randomness where it belongs; it does not supply the missing theorem.
**`[T]`** `experiments/ns1006ck_qudits.py` (`1` s): M1 the line as the shear orbit; M2 the uncertainty identity; M3 the `t+1` bases of a weight-`(t+1)` error and none at `t+2`.

## 123. The fundamental ternary torsion `[P]` / `[T]` / `[D]`

**It is `ω`, with `1 + ω + ω^2 = 0`** — the equilateral triangle, the second fundamental vanishing sum of roots of unity after the antipodal pair `1 + (−1) = 0`. An inscribed triangle has its orthocentre at the centre iff it is equilateral, so it is exactly the configuration Theorem O excludes by hypothesis ("not the centre") and the `2^m`-gon excludes by arithmetic: pair-free vanishing subsets of `μ_n` number `0` for `n = 4, 8, 16` and `2, 2, 8, 2, 26, 8` for `n = 6, 10, 12, 14, 18, 20` (`[T]` U1).
**It is the gate through which everything else enters `[T]`.** The concurrency determinant `\det(1,\ x_i+x_i',\ x_ix_i')` is a signed sum of `12` roots of unity. Over **every** concurrent triple of **every** even `n ≤ 36`: all `23 952` altitude triples and all `21 408` mirror triples cancel in antipodal pairs; all `30 888` triples of neither type do not — and these occur only for `3 \mid n`.
At `n = 10, 14, 20, 22, …` no triple uses an odd polygon at all, although pentagons and heptagons are available; at `n = 30` the pentagon does appear, in `7 380` of the `17 100` exceptional triples, but only alongside the triangle. So §121's two ingredients are one: **the failures of Theorem O are the ternary torsion, and other odd torsion enters only through it** (in this range; Poonen–Rubinstein's list of relations of weight `≤ 12` is the classical statement, quoted from memory).
**Every `3` in this problem is `1 + 2`, never an element of order `3` `[P]`.** Three chords through a point (`ρ = ρ^{−2}`: one point ratio against the two endpoints of a chord); three sign twists `(ℤ/2)^2 ∖ 0` (§18); the three letters `K, P_+, P_-` of the ternary tree and the `3` of `c = ½\log_23` (§117); the three points of `ℙ^1(𝔽_2)`, the Pauli axes (§122); the generator `3 = 1 + 2` of the twist group, of infinite order `2`-adically (§15).
The symmetry group of the problem, `\{x ↦ c\,x^g\}`, has order `n^2/2`: **it is a `2`-group, and no element of order `3` acts anywhere.** The maps of order `3` that would permute these triples — `\mathrm{GL}_2(𝔽_2) ≅ S_3` cycling the three twists or the three Pauli axes, `ω ∈ 𝔽_4^×` cycling `P_+ → P_- → G` — are not symmetries: the last one would turn a point into a pair. That is the sense in which the ternary structure is a monoid and not `ℤ/3` (§117).
**At the prime `2` `[P]`.** `μ_3 = 𝔽_4^×` is the first *unramified* phase (`2` has order `2` mod `3`), while the `2`-power tower is *totally ramified* (`N(1−ζ) = 2`, residue field `𝔽_2` at every level): the tower never acquires `ω`; all of its growth is depth, none is phase (§120). In the maximal abelian extension of `ℚ_2` the two directions are complementary — the ramified one with group `ℤ_2^× = ±3^{ℤ_2}`, the unramified one generated by the odd roots of unity, `μ_3` first: **`3` is the generator of what the tower has (winding) and the first thing it lacks (phase).**
**At the prize prime `[T]`.** `r − 1 = 2^{32}·3·k'` with `3 ∤ k'`: the BLS12-381 scalar field *does* contain `ω` (`1 + ω + ω^2 ≡ 0` checked), the domain `μ_{2^{20}}` does not. The ternary torsion sits in the coprime cofactor `κ` of the Proth form (§72–§77), invisible to every exact structure of the domain; it can reach the problem only as any other field element does, through (K).
`[D]` So the fundamental ternary torsion is the one relation this problem is built to avoid. Its absence is ingredient (ii) of §121, the reason the symmetry is a `2`-group, the reason the singularity has no phase — and it is why the "ternary" of the tree is a count (`1 + 2`) and not a symmetry.
**`[T]`** `experiments/ns1006cl_ternary_torsion.py` (`6` s): U1 pair-free vanishing subsets; U2 the twelve-term cancellation type of every concurrent triple, `n ≤ 36`, against its geometric type, and the pentagon count at `n = 30`; U3/U4 the `2`-group, total ramification, `\mathrm{ord}_3(2) = 2`, and the factor `3` of `r − 1`.

## 124. Pythagoras' theorem on a root of unity: the right angle is the vanishing cross term, the `2`-power rings are the cubic lattices, and `ω` gives the hexagon `[P]` / `[T]` / `[D]`

**On `ω` the theorem acquires a cross term `[P]`.** `|a + bζ|^2 = a^2 + b^2 + ab\,(ζ + \barζ)`. Pythagoras — no cross term — holds iff the trace `ζ + \barζ` vanishes, iff `ζ = ±i` (`[T]` all primitive roots, `n ≤ 64`). At `ω = −\tfrac12 + \tfrac{\sqrt3}2i` the legs `\tfrac12, \tfrac{\sqrt3}2` do satisfy it (that is where `\sqrt3` comes from, as `\sqrt2` comes from `ζ_8`), but the *norm form* is the law of cosines at `120°`: **`|a + bω|^2 = a^2 − ab + b^2`**, the cross term being `\mathrm{Tr}(ω) = −1`, i.e. the relation `1 + ω + ω^2 = 0` itself.
**The `2`-power rings are exactly the cubic lattices `[P]`/`[T]`.** For the whole power basis the cross terms are the traces `\mathrm{Tr}(ζ^{a−b})`, Ramanujan sums; **they all vanish iff `n` is a power of `2`** (`3 ≤ n ≤ 64`: exactly `n = 4, 8, 16, 32, 64`). So `ℤ[ζ_{2^m}] = \sqrt h\,ℤ^h` (§88) *is* Pythagoras' theorem holding for the entire basis, and the first ring where it fails, `ℤ[ω]`, has Gram matrix `\begin{pmatrix}2&−1\\−1&2\end{pmatrix}`: the hexagonal lattice `A_2`, six minimal vectors (`μ_6`) instead of four.
**Thales is Pythagoras is the antipodal relation `[P]`/`[T]`.** For any set, `Σ_{x∈T}|y−x|^2 = 2t − 2\,\mathrm{Re}(\bar y\,e_1(T))` — the parallel-axis theorem: the moment of inertia of `T` about a point of the circle is fixed by its centre of gravity. It is independent of `y` iff `e_1(T) = 0`: for an antipodal pair it is `4` (the right angle in a semicircle), for an equilateral triangle `6`. **The two fundamental vanishing sums are the two "Pythagorean" configurations**, and on the `2^m`-gon only the first exists: the only constant-inertia sets are the pullbacks.
**Pythagoras for a record `[P]`/`[T]`.** Because the basis is orthogonal, for `e_j(T) = Σ_rM_rζ^r` (`M_r` the signed number of `j`-subsets with sum `r`, §117):
> **`\frac1hΣ_{g\ \mathrm{odd}}|σ_g\,e_j(T)|^2 = Σ_rM_r^2`**, and by AM–GM **`|N(e_j)| ≤ (Σ_rM_r^2)^{h/2}`** (`811` records in `μ_{32}`).
The mean square size of a record over all windings is the *collision count* of its subset sums; this is the energy bound M9 (`p^{\#\text{sheets}} ≤ |N(α)| ≤ ‖α‖_2^h`) with its reason attached. In a ring with cross terms the right side would be a quadratic form in the `M_r`, not a sum of squares.
**The ternary fold, for comparison `[T]`/`[D]`.** On `μ_{3^m}` the fold is `x ↦ x^3`, the vanishing subsets are the unions of triangles (`μ_9`: exactly the `7` unions), and a fibre has `1 + 3 + 3 + 1` states: the carry-free tree is *septenary* (`7 = 2^3 − 1`, as `3 = 2^2 − 1`), the lattice is a product of hexagonal ones, and nothing is orthogonal. The problem posed on a `3`-power domain would have more short vectors per volume and no right angle to lean on; every exact tool of this note — the six-sine lemma, the cube, the spin ladder `A^2 − ηB^2` (a twisted Pythagoras at each level, `A^2 + B^2` at the bottom) — is Pythagoras' theorem read in `ℤ[ζ_{2^m}]`.
`[D]` So: Pythagoras on the cube root of unity gives `a^2 − ab + b^2`, and the missing `ab` is the whole difference between the two worlds — a right angle is a vanishing trace, a vanishing trace is an orthogonal basis, an orthogonal basis is the cube, and the cube is why collisions, energies and half-turns are all this problem ever sees.
**`[T]`** `experiments/ns1006cm_pythagoras.py` (`< 1` s): Y1 cross terms; Y2 the cubic rings; Y3 the parallel-axis identity, Thales and the triangle; Y4 the mean-square identity and the norm bound; Y5 vanishing subsets of `μ_9`.

## 125. The cube one dimension below `[P]` / `[T]` / `[D]`

**As a lattice: the cube is two orthogonal copies of the cube below `[P]`/`[T]`.** `ℤ[ζ] = ℤ[η] ⊕ ζℤ[η]`, `η = ζ^2` (§51): `α = A(η) + ζB(η)`, even sites and odd sites, and because the basis is orthogonal (§124) **`‖α‖^2 = ‖A‖^2 + ‖B‖^2`** — Pythagoras between the two colours. So `ℤ^h = ℤ^{h/2} ⊥ ℤ^{h/2}`, the lattice form of `(1+x)^n = ((1+x)^2)^{n/2}`, and multiplication by `ζ` is the twisted swap `X_η` of §54 (`X_η^2 = η`): one fold `=` one qubit.
Three maps go down: the **trace** `α ↦ 2A` (projection on the even copy); the **norm** `α ↦ α·α(−ζ) = A^2 − ηB^2` (a twisted Pythagoras: again no cross term; `200` random `α`, `h = 16`); and the **fold of a vertex**, which is the norm up to the colour sign, `(ζ^k)^2 = (−1)^kN(ζ^k)` — the orthoplex with `2h` vertices (§111) covers the orthoplex below `2`-to-`1`, and the sign is the fold character `χ` of §79.
**As the ternary cube of pair-free sets: signs are forgotten, quarter-turn partners cancel `[P]`/`[T]`.** A pair-free set is a point `ε ∈ \{−1,0,1\}^h`, its centre of gravity `e_1(T) = Σε_kζ^k`. One dimension below sits the centre of gravity of the folded multiset, `e_1(T^2) = p_2(T)`, and
> **`p_2(T)_k = [k \text{ occupied}] − [k + h/2 \text{ occupied}]`**, a point of the ternary cube `\{−1,0,1\}^{h/2}`.
The map forgets every sign (the top bit, §119) and sends a coordinate pair to `+1`, `−1`, or `0` — where `0` is either *both empty* or *both occupied*: a quarter-turn pair `\{x, ix\}` folds to the antipodal pair `\{x^2, −x^2\}` and cancels (§96). The fibres have size `2^w5^{h/2−w}` (`w` non-zero coordinates): per coordinate `2 + 2 + 5 = 9 = 3^2`, the centre alone receives `5^{h/2}` sets (`625` of `6 561` at `h = 8`; all sets checked).
So **the cube below is again a ternary cube, of half the dimension, and the fold pushes the centres of gravity towards its centre**: a coordinate is `0` with probability `5/9`, not `1/3`. The zero coordinates hide the distinction *kill / generate* (§117) — which is exactly the information (BF) would have needed (§91, §96).
**Further down: shorter and fatter `[T]`.** `p_{2^e}(T)` lies in the box `[−2^{e−1}, 2^{e−1}]^{h/2^e}`: each fold halves the dimension and doubles the side, and every point of every box is attained (`h = 8`: `81, 25, 9` points against `6 561` sets). At the bottom the single coordinate is *(even positions) − (odd positions)*, the parity grading of §51. This is the Haar pyramid of §100/§104 drawn as a tower of boxes; the information a fold discards is the ratio of consecutive volumes, `3^h → 3^{h/2} → 5^{h/4} → 9^{h/8} → ⋯ → h+1`.
**As the Boolean cube of all subsets (§86).** `\{0,1\}^n` is fibrewise `\{K, P_+, P_-, G\}^h`; the cube below, `\{0,1\}^h`, is the `G`-part — the pairs, which become points — and a layer of it is tiled by (ternary word) × (Hamming sphere in the pair-cube, one further dimension below). The budget is a Hamming ball of radius between `62` and `63` in the cube of the folded circle `μ_{128}`.
`[D]` One sentence: the cube one dimension below is the same cube at half the dimension — orthogonally embedded as the even sites (lattice), reached by squaring (norm, up to the colour sign), and, for sets, reached by forgetting the signs and cancelling quarter-turn partners; what the descent loses at each step is a sign and the difference between empty and full.
**`[T]`** `experiments/ns1006cn_cube_below.py` (`< 1` s): D1/D2 the orthogonal splitting, the norm form and the fold of the vertices; D3 the projection of the ternary cube with its fibre sizes (all `3^8` sets); D4 the tower of boxes.

## 126. One more dimension below: the second fold turns cancellation into reinforcement `[P]` / `[T]` / `[D]`

**The step `[P]`/`[T]`.** With `\mathrm{occ}` the occupancy of `T ⊂ ℤ/n`, the dyadic power sum `p_{2^e}(T) = Σx^{2^e}` has coordinates **`c_k = Σ_j(−1)^j\,\mathrm{occ}(k + j\,n/2^{e+1})`**, `k < n/2^{e+1}`. Two points at distance `n/2^{e+1}` have opposite signs in `p_{2^e}` and *the same sign* in `p_{2^{e+1}}`:
> **what cancels at one level is doubled at the next.** A quarter-turn pair `\{x, ix\}` is invisible in `p_2` — coordinate `0`, indistinguishable there from an empty fibre (§125) — and reappears in `p_4` as `±2`: `x^4 + (ix)^4 = 2x^4`. (`\{1, i\} ⊂ μ_{16}`: `p_2 = 0`, `p_4 = (2, 0)`; `2 000` pairs at all levels.)
This is the carry of §117 made visible in the cube: *generate* looks like *kill* one dimension below and like a *double point* two dimensions below. The fold does not destroy the information; it converts **interference into multiplicity**, and the next fold reads the multiplicity.
**Nothing is lost in total `[T]`.** `T ↦ (t, p_1, p_2, p_4, …, p_h)` is injective on all `2^{16}` subsets of `ℤ/16`: the tower of boxes of §125 is the Haar transform of the set (§100), level `e` holding the detail coefficients at scale `2^e`. Each level forgets something (the sign; empty versus full), and the level below returns it in another form (a `0` or a `±2`).
**The lattice two below `[P]`/`[T]`.** `ℤ[ζ] = \bigoplus_{r<4}ζ^rℤ[θ]`, `θ = ζ^4`: four orthogonal copies (positions mod `4`), and the norm is nested, `N_{ζ→θ}(α) = N_{η→θ}(A^2 − ηB^2)`, the product over the four twists `g ≡ 1 \pmod{n/4}` (`100` random `α`): a Pythagorean form of a Pythagorean form — the spin ladder of §54, two rungs at once.
**The law two below `[T]`.** Iterating the saturation identity of §106: **`\min(w(e_j(T^4)), 1) = 4\min(w(e_j(T)), ¼)`** (`1 216` records of pair-free sets in `μ_{32}`). Two folds quadruple every depth below `¼`, and everything at or above `¼` is already saturated: from two dimensions below one sees the depth profile only in its lowest quarter-octave, exactly. In general `K` folds show the depths below `2^{−K}` and nothing else — the first-digit law on the multiset `T^{(K)}` is (TD) truncated at `2^{−K}`.
`[D]` So each step down trades resolution for multiplicity: the positions get coarser, the coordinates get larger, cancelling pairs become double points, and the depth that remains visible shrinks by half while being read twice as finely. Going all the way down is FRI — the word becomes one number — and the prize asks how much can go wrong at the *first* step, where only the sign is forgotten.
**`[T]`** `experiments/ns1006co_two_below.py` (`1` s): G1 cancellation `→` reinforcement; G2 injectivity of the dyadic spectrum; G3 the nested norm; G4 the quadrupling identity.

## 127. Platonic solids and the tessellations of the horizon: the polygon is one vertex of `\{3, N\}`, and the solids are what the ternary torsion would add `[P]` / `[T]` / `[D]`

**The tessellation that belongs here `[P]` (classical).** The hyperbolic plane carries the Farey tessellation `\{3,∞\}` by ideal triangles; its symmetry group is `\mathrm{PSL}_2(ℤ) = ℤ/2 * ℤ/3` — **the free product of the two fundamental torsions of §123** — and its dual graph is the trivalent tree, which is also the Bruhat–Tits tree of `\mathrm{PGL}_2` over `ℚ_2` and over every level of the (totally ramified) `2`-power tower: `q + 1 = 3` with `q = 2`. A rooted binary tree *is* a trivalent tree, `3 = 1 + 2` (parent and two children): the fold tree of the polygon is a subtree of it. The horizon is `ℙ^1`, the cusps.
At level `N` the tessellation folds to the regular map **`\{3, N\}`** on the modular curve `X(N)`: vertices `=` cusps, `N` triangles round each. `[T]` (brute force over `ℤ/N`):
| `N` | `2` | `3` | `4` | `5` | `6` | `7` | `8` | `16` |
|---|---|---|---|---|---|---|---|---|
| vertices, triangles | `3, 2` | `4, 4` | `6, 8` | `12, 20` | `12, 24` | `24, 56` | `24, 64` | `96, 512` |
| surface | sphere | **tetrahedron** | **octahedron** | **icosahedron** | torus | genus `3` | genus `5` | genus `81` |
with `\mathrm{PSL}_2(ℤ/N) = A_4, S_4, A_5` for `N = 3, 4, 5` (orders and element-order statistics checked). **So yes: the Platonic solids are the spherical members of the one family of regular tessellations that the horizon carries, and on the `2`-power tower the octahedron `X(4)` is the last sphere** — from `N = 8` on the surface is hyperbolic (`\{3,8\}`, genus `5`), another face of "what is complete at `8`" (§119).
**Where the polygon sits `[P]`/`[T]`.** At a cusp the elliptic curve degenerates to the multiplicative group, and its `N`-torsion contains `μ_N`: **the polygon is the vertex figure of `\{3,N\}`** — the `N` triangles round one vertex, rotated by the unipotent element, twisted by the torus. The symmetry group of the polygon problem, `\{k ↦ gk + c\}` on `ℤ/n` (§3), is exactly the stabiliser of one cusp, the Borel subgroup of `\mathrm{PGL}_2(ℤ/n)`: order `n^2/2`, a `2`-group, of index **`|ℙ^1(ℤ/2^m)| = 3·2^{m−1}`** in the full group (`m ≤ 7`). For `N = 4` it is the dihedral group of the square sitting at one vertex of the octahedron.
**What the solids add is the ternary torsion `[P]`.** The elements that move one vertex to another are the rotations of the triangular faces, of order `3`: `A_4 = V_4 ⋊ ℤ/3`, `S_4 = V_4 ⋊ \mathrm{GL}_2(𝔽_2)` — the problem's Klein four-group (§79) extended by precisely the map of §123 that cycles the three twists, the three Pauli axes, the three points of `ℙ^1(𝔽_2)`; the icosahedron adds the quinary torsion as well. The factor `3` of the index above is that element. The problem, having no odd torsion, never leaves its vertex: **it sees the vertex figure and the vertex stabiliser, and nothing of the solid.**
Consistently, the places where odd torsion *is* present are where Theorem O fails (§121: `6 \mid n`; multiplicity `7` needs `30 \mid n`, the icosahedral `2·3·5`), and the exceptional rational-angle configurations of the literature are icosahedral (Kedlaya–Kolpakov–Poonen–Rubinstein; quoted from memory).
`[D]` Two cautions. The octahedron here (`X(4)`, six cusps) is not the orthoplex of §111 (`2h` vertices in `ℤ^h`), whose large symmetry group `B_h` also fails to act. And this is the modular picture of full level structure on elliptic curves; the prize problem is its degeneration at one cusp, so the tessellation organises the *neighbours* of the problem (domains on elliptic curves, where the fold is a `2`-isogeny and other cusps exist), not the problem itself. Nothing here bears on `δ^*`.
**`[T]`** `experiments/ns1006cp_platonic.py` (`< 1` s): H1/H2 the table above, with `|\mathrm{PSL}_2(ℤ/N)| = N·\#\text{cusps}` and the element orders of `A_4, S_4, A_5`; H3 `|ℙ^1(ℤ/2^m)| = 3·2^{m−1}` and the `2`-group.

## 128. Petrie polygons: the domain is one, the horizon has another, and the second is the ternary torsion lifted by the golden ratio `[P]` / `[T]` / `[D]`

**The polygon is the Petrie polygon of the orthoplex `[P]`/`[T]`.** The orbit of `e_0` under the Coxeter element of `B_h` — the signed cyclic shift, multiplication by `ζ` (§111) — has `2h = n` vertices, and the Coxeter-plane projection sends it to the regular `n`-gon (`h = 4,…,32`). The *defining* property of a Petrie polygon — any `h` consecutive vertices lie in one facet, no `h+1` do — reads here: **an arc of `h` consecutive vertices is pair-free, and one more vertex creates an antipodal pair.** Facets of the orthoplex are the half-circles; "pair-free" is "contained in a face"; the Petrie polygon is the way of walking through all the vertices that stays in a face as long as possible.
The Petrie polygon of the dual cube consists of the `2h` sign vectors with one sign change, i.e. those same half-circle arcs, and its projection is **the rim of the zonogon of §88**: the `n` extreme centres of gravity, at radius `1/\sin(π/n)`. The arcs are therefore extremal twice over: largest `|e_1|` at infinity, and the one family whose depths are known in closed form (§109).
**The horizon has its own Petrie polygons `[T]` (the identification is Singerman–Strudwick's, quoted from memory).** In the Farey tessellation a Petrie path turns alternately left and right: it is generated by the Fibonacci matrix `F = \begin{pmatrix}1&1\\1&0\end{pmatrix}`, and in `\{3,N\}` its length is the least `k` with `F_k ≡ 0`, `F_{k+1} ≡ ±1 \pmod N`. For `N = 3, 4, 5` this gives **`4, 6, 10`** — the skew quadrilateral, hexagon and decagon of the tetrahedron, octahedron and icosahedron, the Coxeter numbers of `A_3, B_3, H_3` — and on the `2`-power tower **`3·2^{m−1}`** (`m ≤ 14`), which is also the Pisano period and `|ℙ^1(ℤ/2^m)|`, the index of §127.
**The Fibonacci element is the ternary torsion, lifted `[P]`/`[T]`.** `x^2 − x − 1 ≡ x^2 + x + 1 \pmod 2`: **the golden ratio reduces to `ω`**, `F` is the element of order `3` of `\mathrm{GL}_2(𝔽_2)` that cycles the three points of `ℙ^1(𝔽_2)` (§123), and `ℤ_2[φ] = ℤ_2[ω]` is the unramified quadratic extension — the direction complementary to the totally ramified tower of the domain. Its order doubles with the level, `3, 6, 12, 24, …`: the ternary torsion unfolds along the `2`-power tower exactly as `−1` unfolds into `ζ`.
On `ℙ^1(ℤ/2^m)` the orbits of `F` are: one `3`-cycle (`m = 1`, the triangle), one `6`-cycle (`m = 2`, the Petrie hexagon through all six vertices of the octahedron), and **from `m = 3` on two cycles of length `3·2^{m−2}`** — the horizon is a single Petrie polygon up to `N = 4` and splits at `8`, once more (§119, §127).
`[D]` So there are two Petrie polygons in the picture, one for each fundamental torsion. The binary one — the orbit of `ζ`, order `2^m`, totally ramified at `2` — *is* the domain, and its facet property is the pair-free property. The ternary one — the orbit of the golden ratio, order `3·2^{m−1}`, unramified at `2` — walks round the horizon from cusp to cusp and never acts on the problem (§127). The Platonic solids are where the second closes up after `4`, `6`, `10` steps. None of this touches `δ^*`.
**`[T]`** `experiments/ns1006cq_petrie.py` (`1` s): PT1/PT2 the two Petrie polygons of the orthoplex and the cube; PT3 the Fibonacci lengths; PT4 `φ ≡ ω` and the orbits on `ℙ^1(ℤ/2^m)`, `m ≤ 8`.

## 129. The fold creates the symmetries: one four-group per level, and where the special numbers come from `[P]` / `[T]` / `[D]`

**The statement `[P]`/`[T]`.** On exponents the fold `μ_{2^{m+1}} → μ_{2^m}` is reduction modulo `2^m`, and every symmetry descends. What one *unfolding* adds is the kernel of the reduction:
- **the problem**: `G_m = \{k ↦ gk + c\}`, `|G_m| = 2^{2m−1}`, and `\ker(G_{m+1} → G_m) = \{1,\ \text{half-turn},\ 1 + n/2,\ \text{their product}\}` — **a Klein four-group, the `⟨ι, τ⟩` of §79** (sign and sheet twist), at every level (`m ≤ 7`). The symmetry group of the `2^m`-gon problem is an `m`-fold tower of four-groups over `\{±1\}`: *every symmetry it has was created by a fold.*
- **the horizon**: `|\mathrm{PGL}_2(ℤ/2^m)| = 6·8^{m−1}` and the kernel of each reduction is elementary abelian of order `8` (`m ≤ 3`, brute force); `|ℙ^1(ℤ/2^m)| = 3·2^{m−1}`.
So each fold multiplies by **`2, 4, 8 = 2^{\dim}`** for the horizon `ℙ^1` (`\dim 1`), the problem's group (the Borel subgroup, `\dim 2`) and the full group (`\dim 3`), over the base counts **`3 = |ℙ^1(𝔽_2)|`** and **`6 = |\mathrm{GL}_2(𝔽_2)|`** at the residue field. That is where the numbers of §119–§128 come from: `3·2^{m−1}` (Petrie length, Pisano period, number of cusps-directions, index of the problem's group), `2^{2m−1}`, `6·8^{m−1}`, and `24 = 3·8 = |S_4|`.
**The engine: lifting the exponent `[P]`/`[T]`.** For odd `u`: `v_2(u^2 − 1) = v_2(u−1) + v_2(u+1) ≥ 3` — two consecutive even numbers, one of them divisible by `4` — and `= v_2(u−1) + 1` once `u ≡ 1 \pmod 4`. **One fold raises the level by exactly one, except the first, which jumps straight to `8`.** Hence everything periodic along the tower doubles its period per level (`\mathrm{ord}(3) = 2^{m−2}`, Pisano `3·2^{m−1}`), and hence "complete at `8`" (§119): the irregular part of the fold is over by then.
Including the ternary torsion: **the fold kills every unit modulo `N` iff `N \mid 24`** (`N ≤ 200`: exactly `2, 3, 4, 6, 8, 12, 24`) — `8` for the binary part, `3` for the ternary one. This is the multiplicative twin of the saturation identity of §106 (depth doubles per fold below the diagonal).
**Kinds of new twist `[T]`.** The mirror `−1` appears modulo `4`, the independent involution `5` (the sheet) modulo `8`, the first twist of order `4` (the winding) modulo `16`; from there on `(ℤ/2^m)^× = ⟨−1⟩ × ⟨3⟩` (`m ≤ 12`) and nothing new *in kind* is ever created — the tower is self-similar from the `16`-gon up, which is also where the unsymmetric rigid configurations begin (§29).
`[D]` So the intuition is right, in this precise form: the fold is the only source of symmetry here; each level contributes one four-group to the problem and one `𝔽_2`-vector space of dimension `3` to the horizon; and the special numbers are residue-field counts times `2^{\dim}`, with `8` marking the end of the fold's irregular start and `24 = 8·3` the modulus at which both fundamental torsions are still invisible to it.
The three currencies that carry exact structure (M5: period, mirror, sign row) line up with the half-turn `ι`, the base twist `−1` and the sheet twist `τ` — a reading, not checked beyond §79. What the statement does **not** give is the converse the prize needs: that nothing *other* than these symmetries produces exact families — (R).
**`[T]`** `experiments/ns1006cr_fold_symmetries.py` (`< 1` s): S1 the four-group kernels; S2 `|\mathrm{PGL}_2(ℤ/2^m)|` and its kernels; S3 lifting the exponent and the divisors of `24`; S4 the kinds of twist.

## 130. Fermat, Thabit, Mersenne: which torus carries the polygon — hyperbola, circle, or line `[P]` / `[T]` / `[D]`

**The trichotomy `[P]`.** Over `𝔽_p` the Pell conic `x^2 − Dy^2 = 1` (§84, §113) is a group of order `p − (D/p)`: **`D` a square — the hyperbola `xy = 1`, the multiplicative group, order `p−1`** (split, *hyperbolic*: two fixed points on `ℙ^1`, the saddle); **`D` a non-square — the circle `x^2 + y^2 = 1` when `p ≡ 3 \pmod 4`, order `p+1`** (non-split, *elliptic*: no fixed point); **`D = 0` — the double line of §113, the additive group, order `p`** (*parabolic*, flat). A `2^v`-gon needs `2^v` to divide the order.
`[T]` `p−1` and `p+1` are consecutive even numbers, so **for every odd prime exactly one of them is divisible by more than `2`** (all primes `< 20 000`): a prime is *hyperbolic* (`p ≡ 1 \bmod 4`, `i ∈ 𝔽_p`, the polygon lives on the multiplicative group) or *elliptic* (`p ≡ 3 \bmod 4`, the polygon lives on the circle), never both — the lifting-the-exponent fact of §129 once more, and `24 \mid p^2 − 1`: `μ_{24} ⊂ 𝔽_{p^2}` for every `p > 3`. The flat case never carries a `2`-power polygon in odd characteristic; its home is characteristic `2`, the additive (Artin–Schreier, carry-free) world of §116.
**The four named families are the two tori with coprime part `1` or `3` `[T]`.**
| | `κ = 1` (no coprime part) | `κ = 3` (the ternary torsion alone) |
|---|---|---|
| hyperbola, `p − 1 = κ2^v` | **Fermat** `2^v + 1` (`17, 257`) | **Thabit, second kind** `3·2^v + 1` (`13, 97, 193`) |
| circle, `p + 1 = κ2^v` | **Mersenne** `2^v − 1` (`31, 127`) | **Thabit, first kind** `3·2^v − 1` (`23, 47, 191`) |
Brute force on these ten primes: the group is cyclic of the stated order, the fold (squaring) is `2`-to-`1` on the `2`-part, and its eventual image (§82) is `μ_κ` — a single point for Fermat and Mersenne, and for both Thabit kinds `μ_3` with the dynamics **`1 + 2`**: one fixed point and the `2`-cycle `ω ↔ ω^2`. On the circle the fold is `(x, y) ↦ (2x^2 − 1, 2xy)`: on the `x`-coordinate the Chebyshev / double-angle map of §87 — the circle domains of the Mersenne-field STARKs are this case.
**So, to the two questions `[D]`.** *Mersenne primes are not the flat case but the round one*: no coprime part, the polygon on the circle `x^2+y^2 = 1`, Pythagoras itself as the domain (§124). The saddle is the *split* side, `p − 1 = κ2^v`, i.e. Fermat, Thabit of the second kind and all Proth-type primes; Thabit primes (either kind) are the ones whose coprime part is exactly the ternary torsion `μ_3` — the smallest possible non-trivial coprime part. `p = 97`, the prime of most toy experiments here, is one (`3·2^5+1`).
**The prize prime `[T]`.** `r ≡ 1 \pmod 4`, `v_2(r−1) = 32`, `v_2(r+1) = 1`: the hyperbolic side. Its coprime part `κ = (r−1)/2^{32}` is `3·11·19·10177·125527·859267·906349^2·2508409·2529403·52437899·254760293^2` (product checked; `223` bits): **composite, divisible by `3`, not of the form `3·2^n ± 1`** — `r` is none of the four families and not even a Proth number in the strict sense (`κ > 2^v`). The coprime part is large and generic; by §82 that is what makes an alias expensive (it must hit a prescribed coprime coordinate), and by M8 it is the direction in which the problem becomes easy.
`[D]` The geometry of the three conics is the geometry of §127 seen in one group element: elliptic, parabolic, hyperbolic. The prize lives on the hyperbola; the same questions make sense on the circle (the fold, the polygon, the mirror law and the `2`-adic side are identical; only the archimedean picture changes), and that is a neighbouring problem, not this one.
**`[T]`** `experiments/ns1006cs_tori_primes.py` (`< 1` s): Q1 the dichotomy and `24 \mid p^2−1`; Q2/Q3 the ten primes (order, cyclicity, eventual image, the Chebyshev form of the fold); Q4 the prize prime and the factorisation of its coprime part.

## 131. `p = κ2^v`: the flat case is the prime `2` itself `[P]` / `[T]` / `[D]`

**The equation `[P]`.** Between `p − 1 = κ2^v` (hyperbola) and `p + 1 = κ2^v` (circle) sits `p = κ2^v`, the order of the additive group — the line, the flat case of §130. For a prime it has one solution, **`p = 2`**; for a field, `q = 2^v`. The flat case is not another family of primes: it is the residue characteristic of the fold, the place where the singularity of this whole note lives.
**What the three groups are at `q = 2^v` `[T]`** (`q = 16, 64`). The hyperbola has order `q − 1 = 2^v − 1`, a **Mersenne number**: odd, no `2`-torsion at all, and the fold `x ↦ x^2` is **Frobenius, a permutation** (cycle lengths dividing `v`) — all cycle and no tree, the opposite extreme of §82. The circle has order `q + 1 = 2^v + 1`, a **Fermat number** when `v` is a power of `2`: odd again. The whole `2`-power structure is on the flat side, order `2^v`. (So the instinct "Mersenne is flat" has this much in it: Mersenne numbers count the units, and the folds, of the flat world.)
**The flat domain has many folds `[T]`.** The additive group is `(ℤ/2)^v`, not cyclic; it has `2^v − 1` subgroups of order `2`, hence **`2^v − 1` folds `q_β(x) = x^2 + βx`**, each `𝔽_2`-linear and `2`-to-`1` with fibres `\{x, x+β\}` (the pair is a *translate*, since `−1 = 1`), and the locator of a saturated set is a polynomial in `q_β(Y)` — the pullback, with `q_β(Y)` in place of `Y^2`. The polygon has one fold; the flat domain has a projective space `ℙ^{v−1}(𝔽_2)` of them.
**The fundamental relation there is ternary, and `(K1)` is false `[P]`/`[T]`.** In characteristic `2` the basic vanishing sum has three terms, **`x + y + (x+y) = 0`** — a line of `ℙ^{v−1}(𝔽_2)`, three points, `3 = 1 + 2` as an actual relation (§123). Every subspace `W` of dimension `≥ 2` sums to zero and has a *linearised* locator: `e_j(W) = 0` unless `|W| − j` is a power of `2` (`180` random subspaces of `𝔽_{64}`). Such a `W` is pair-free for every fold `β ∉ W`, so "pair-free `⟹` no record vanishes" fails outright.
The exact structures are all the subspaces — `1, 63, 651, 1395, 651, 63, 1` of them in `𝔽_2^6`, against one subgroup of each order in `μ_{64}` — and their sparse subspace polynomials are what limits list decoding of Reed–Solomon codes on such domains (Ben-Sasson–Kopparty–Radhakrishnan; quoted from memory).
`[D]` So the three cases are: **round** (circle, Mersenne-type primes), **saddle** (multiplicative group, Proth-type primes, the prize) and **flat** (additive group, characteristic `2`). The first two share everything in this note — one fold, a cyclic `2`-group, a carry, depth; the flat one is the carry-free world of §116 made into a domain: no depth, many folds, a ternary relation, and rigidity replaced by linear algebra.
That contrast is a reason for the choice the prize makes: a cyclic `2`-power domain in a large prime field has the *fewest* exact structures available. (With its `𝔽_2[t]`-module structure — the fold `x^2 + tx` is "multiplication by `t`" for the Carlitz module — the flat world does regain a single distinguished fold and a totally ramified prime `t`; that function-field twin of `μ_{2^m}` is not explored here.)
**`[T]`** `experiments/ns1006ct_flat_case.py` (`< 1` s): Z1 Frobenius as a permutation, the odd orders `q ± 1`; Z2 the `2^v − 1` folds; Z3 subspaces: zero sum, linearised locators, pair-freeness for outside folds, and the Gaussian-binomial counts.

## 132. The toy maximin game at `(16, 8)`: solved for `a ≥ 5`, bracketed at `a = 4`, open below — and won everywhere by sparse lines `[P]` / `[T]` / `[X]` / `[D]`

**Setting.** `n = 16`, `k = 8`, `N = 8`, rung `a`, `t = 8 − a`; bad points counted projectively, over `p = 1179649` (aliases negligible) and re-checked at other primes. Exhausting the lines is impossible here (`≈ p^{12}` of them), so the game is attacked through its structure. A **simplex** is `W_S` with `|S| = t+1`, of codimension `a−1`; a line inside it has `t+1` bad points, one per facet (the basis in which one position is invisible, §122). A line costs `2(a−1)` of the `12` dimensions of the Grassmannian per simplex, so `⌊6/(a−1)⌋` generic simplices fit: `(t+1)⌊6/(a−1)⌋` bad points.
| `a` | `t` | proved upper bound | best line found | what it is | best two-term line |
|---|---|---|---|---|---|
| `7, 6, 5` | `1, 2, 3` | `t+1` (point spectrum, §64) | **`2, 3, 4`** | one simplex | `0` |
| `4` | `4` | `16` (spectral curve, §64) | **`10`** | two disjoint simplices | `4` |
| `3` | `5` | — | **`24`** | a line in *four* simplices (generic triples give `18`) | `4` |
| `2` | `6` | — | **`206`** | a line in `132` hyperplanes `W_S` (another in `26`: `104`) | `40` |
**`a ≥ 5` is solved:** `V(a) = t+1`. **`a = 4` `[T]`:** all `630 630` rotation classes of pairs of disjoint simplices were run at `p = 97` (`10` min, scratch): `630 590` lines with exactly `10` bad points and `40` with `11`; those `40` are aliases (`10` at `p = 193` and `1179649`). So over `\barℚ` *every* double-simplex line has exactly `10`, no extra certificate ever appears (a vertex of `S ∪ S'` is already visited `4` times, the maximum the spectral curve allows), and `10 ≤ V(4) ≤ 16`.
**`a = 3` `[T]`/`[X]`: the dimension count is not the truth.** Three generic simplices give `18`, but local search found a line lying in **four**: `\{0,1,8,10,12,15\}, \{0,3,6,10,11,13\}, \{1,4,6,9,13,14\}, \{2,6,7,8,13,15\}` — `24` bad points, identical at `p = 12289, 65537, 1179649`, every certificate a facet, **and the configuration has no affine symmetry `k ↦ gk + c` at all.** Sixteen conditions met in a `12`-dimensional family, with no period, no mirror and no sign row: an exact family of the kind (R) has to list or bound, and none of the three currencies explains it.
**`a = 2`:** close to capacity the sparse structures proliferate — a line through a point of the secant `W_{\{x_0,x_7\}}` lies in `126` hyperplanes through those two vertices — and the search kept improving (`42 → 104 → 206`); the maximum is unknown.
**What the game shows `[D]`.** (i) At this size the periodic families never win: two-term lines give `0, 0, 0, 4, 4, 40` against `2, 3, 4, 10, 24, 206`. The sparse count is polynomial (`≈ N^2/a`), the periodic one exponential (`3^{n/2M}/(n/M)`, M6); they cross near `n/M ≈ 12` at `n = 32` and `n/M ≈ 36` at the prize — **no game at `(16, 8)` can see the regime the prize lives in**; the smallest that could is `(32, 16)` at `a = 4`, which cannot be exhausted but can be probed family by family.
(ii) Every line found is an intersection of spaces `W_S`, and its bad points are facets: in the dual, *a space spanned by a few locators that contains many more*. That is the (R)-question in its barest form, and the four-simplex line says its answer is not "symmetry only", even at toy size. (iii) For the prize this costs nothing — sparse families are `≈ 2^{25}` (§115) — but for the inverse theorem of step B it means the statement must allow exceptional sparse configurations and bound their *number*, not exclude them.
**`[T]`** `experiments/ns1006cu_toy_game_16_8.py` (`20` s): T1 one simplex and the two-term lines at every rung; T2 `300` double simplices and the alias example; T3 the four-simplex line (two primes, facets, no symmetry) and random triples `≤ 18`; T4 the two `a = 2` lines with their `26` and `132` hyperplanes. The exhaustive `a = 4` run and the searches are scratch.

## 133. Lines over the prize prime, their meeting at infinity and at the singularity, and the three conics `p − 1, p, p + 1` `[P]` / `[T]` / `[D]`

**The formula `[P]`/`[T]`.** Over a split prime (`p ≡ 1 \bmod 4`, the prize case) there is no complex conjugation; the plane has coordinates `(X, Y) = (z, \bar z)`, the unit circle is the **hyperbola `XY = 1`**, a vertex is `(x, 1/x)`, and
> **the chord through `x, x'` is `X + cY = s`, `c = xx'` (its direction, a root of unity), `s = x + x'`; two chords are *parallel* iff `c = c'` and *perpendicular* iff `c' = −c`**
(orthogonality for the form `XY`, whose unit sphere is the circle) — the same formulas as over `ℂ` (§1, §3½), checked on all `14 400` pairs of chords of the `16`-gon over `𝔽_{97}`. Perpendicular directions exist inside the polygon because `−1 ∈ μ_n`.
**How lines meet at infinity, and how that is tied to the centre `[P]`/`[T]`.** Parallel chords meet at the point at infinity `[c : −1 : 0]`; there are `n` such points, one per direction. The midpoints of the chords of direction `c` lie on the diameter `X = cY`, which is the **polar** of that point at infinity; and the pole of the whole line at infinity is the centre. So the two degenerate pencils of Theorem O — *through a point at infinity* (a parallel class, the mirror `M_c`) and *through the centre* (the diameters, the half-turn) — are exchanged by the polarity of the circle: mirror and period are pole and polar.
**How they meet at the singularity `[T]`.** Modulo `π = 1 − ζ` every vertex is `1`, so every chord has `c ≡ 1` and `s ≡ 0`: all chords reduce to the one line `X + Y = 0`, through the centre; and `c` and `−c` differ only at depth `v(2)`. **At the singularity parallel and perpendicular are the same thing (`−1 = 1`), and the pencil at infinity merges with the pencil at the centre.** The two currencies that are polar to each other at infinity are *equal* at `2`; they separate, digit by digit, as the depth grows — the mirror at depth `v(2)`, exactly where signs first become visible (§107).
**The three cases are one sphere with `2`, `1`, `0` punctures `[P]`/`[T]`.** A projective conic is a `ℙ^1` and has `p+1` points; the group is the conic minus its points at infinity: the **hyperbola** has two (its asymptotic directions, the `0` and `∞` of the multiplicative group) — order `p−1`; the **parabola** one — order `p`; the **circle without rational points at infinity** none — order `p+1` (`p = 31, 97, 127, 193`; for `p ≡ 1 \bmod 4` the circle `x^2+y^2 = 1` has two points at infinity, `[1 : ±i : 0]`, and is the hyperbola in disguise). So yes: **`p − 1, p, p + 1` are one sphere `ℙ^1` with two, one or no punctures** — over `ℂ` a cylinder, a plane, a sphere — and the shape is decided by how the conic meets the line at infinity: in two points, tangentially, or not at all.
For the prize prime the punctures are rational: the directions `c = 0, ∞` are honest points, and the twists `x ↦ x^g` are the homotheties of the cylinder. `[D]` The points at infinity of the circle over `ℂ` are the classical *circular points* `[1 : ±i : 0]`: at a prime `≡ 1 \bmod 4` they become rational because `i` does — the same `i` whose presence decides which torus carries the polygon (§130).
**`[T]`** `experiments/ns1006cv_lines_conics.py` (`1` s): V1 the chord formula, parallel/perpendicular, midpoints on the polar diameter; V2 the point counts of the three conics; V3 the reduction of every chord modulo `π`, by exact valuations in `ℤ[ζ_{32}]`.

## 134. Gravity toward the minimum: valuations as least action, the fold as an adjunction, and carries as chip firing on a poset (Birkhoff) `[P]` / `[T]` / `[D]`

**Least action is the ultrametric inequality `[P]`.** `v(a+b) ≥ \min(v(a), v(b))`, with equality unless the two are tied: a valuation is a (min, +) quantity, the term of least action wins, and *something new happens only where the minimum is attained twice* (the tropical principle; Newton polygons are its graph, and the zeros of `f_j(1+w)` sit at their corners, `THE_TOTAL_DEPTH_LAW` L10). So "gravity toward the minimum" is exact here — and it also says where the difficulty is: **in a record `e_j = Σ_Sζ^{σ(S)}` every term is a unit, all `\binom tj` actions are tied, and no term dominates.** The content of `(K1)` and (TD) is that ties do not conspire beyond a budget.
**Depth is the least element of an order ideal `[P]`/`[T]`.** In the horizon `q^v = Σ_{i ⊆ v}w^i`: a point is the *principal ideal* `↓v` of the Boolean lattice of bits (§116, §119); a set is a mod-`2` sum of principal ideals; the depth order (the integer order on `i`) is a linear extension of the lattice order; and the depth of anything is the least element that survives. E.g. `v(x_a + x_b) = \min(↓a \,△\, ↓b) = 2^{v_2(a−b)}`, the lowest differing bit (all pairs in `ℤ/256`). `Ω(T) = Σ_{a<b}v(x_a + x_b)` is then the logarithmic (Coulomb) energy between `T` and `−T` in the `2`-adic metric — a hierarchical pair energy on the tree, close pairs weighing most — and (TD) says the records cannot fall deeper than that energy.
**The fold is an adjunction `[P]`/`[T]`.** On subsets, **image `⊣` pullback `⊣` saturated part**: `π_∃(T) ⊂ S ⟺ T ⊂ π^{−1}(S)` and `π^{−1}(S) ⊂ T ⟺ S ⊂ π_∀(T)` (all `T, S` at `n = 8`). The carry alphabet of §117 is the gap between the two adjoints — *kill* `∉ π_∃`, *propagate* `∈ π_∃ ∖ π_∀`, *generate* `∈ π_∀` — pair-free means `π_∀(T) = ∅`, a pullback means `π_∃(T) = π_∀(T)`, and `T ↦ π^{−1}π_∀(T)`, `T ↦ π^{−1}π_∃(T)` are the interior and the closure: the largest pullback inside `T` and the smallest one around it.
**Carries are chip firing on the causal tree, and Birkhoff's theorem applies verbatim `[P]`/`[T]`.** Let a `2`-adic ball *fire* when both its halves are present (two points become one point of the level below, §117). The balls that can ever fire are the full balls of `T`; ordered by inclusion they form a forest `P_T`, the causal order of the fold. Then:
> **the reachable states are exactly the down-sets of `P_T` — the distributive lattice `J(P_T)` of Birkhoff's representation theorem, with the full balls as its join-irreducibles; every maximal firing sequence has the same length `|P_T|` and the same end, the octave normal form of §59** (the abelian property — in chip-firing theory this is called the *least action principle*); every state is a factorisation of the one locator `L_T`, and the final state is the one with the fewest factors.
(`[T]` simulated on `811` subsets of `ℤ/16`, among them every set with `≥ 14` points; factorisations checked over a split prime.) Every finite distributive lattice is also a lattice of stable matchings, with the *rotations* as join-irreducibles (Blair; Gusfield–Irving; quoted from memory): in that dictionary **a carry is a rotation**, the unfolded set is one extreme matching and the normal form the other.
`[D]` So the intuition is right for the *structured* half of the problem and says exactly why the other half is hard. Pullback structure obeys a least-action principle with a distributive lattice behind it: causality is the tree order, the carry is the elementary move, the normal form is the unique minimum, and nothing depends on the order of moves. The pair-free half has no such lattice: all actions are tied, there is no minimiser to fall towards, and the only "gravity" available is the energy bound `D ≤ Ω` — which is the conjecture.
**`[T]`** `experiments/ns1006cw_least_action.py` (`3` s): A1 ideals and the lowest differing bit; A2 the two adjunctions; A3 the firing game against the down-sets of `P_T`, confluence, lattice closure and the factorisations.

## 135. Unbalanced signs `[P]` / `[T]` / `[D]`

**Definition `[P]`.** Write a record of a pair-free set `T = (A, ε)` as `e_j(T) = Σ_{r \bmod h}M_rζ^r`, `M_r = N_r^+ − N_r^-`: in the direction `r` there are `N_r` subset products, `N_r^+` with sign `+` and `N_r^-` with sign `−`, the sign of a product being *(product of its letters) × `(−1)^{\mathrm{wrap}}`* (§117). Because `1, ζ, …, ζ^{h−1}` is a basis (Lam–Leung at `2^m`),
> **`e_j(T) = 0` iff the signs are *balanced* in every direction, `N_r^+ = N_r^-` for all `r`.** "Unbalanced signs" is the vector `M = (M_r)` itself: the record, read as a point of the cube `ℤ^h` (§88); `Σ|M_r|` is how much survives the cancellation, `ΣM_r^2` its mean square over the windings (§124), and the depth of the record is the depth of `M` in the `π`-adic filtration. `(K1)` says: *the signs of a pair-free set are never balanced.*
**Nothing cancels without frustration `[P]`/`[T]`.** If in every direction all products have the same sign, then `|M_r| = N_r` and `Σ|M_r| = \binom tj`: the record is as large as it can be. Cancellation needs *both* signs inside one direction, and then a whole direction must split exactly in half. For `j = 1` there is one product per direction, so `e_1` is never balanced — this is the trivial case of `(K1)`. At `n = 16`, of the `28 432` records (all pair-free sets, all sign choices) exactly half, `14 192`, have no frustrated direction at all.
**For `e_2` this is a statement about a coloured graph `[P]`.** The products are the edges of the complete graph on `A`; the directions `a + b \bmod h` colour the edges so that every colour class is a **matching** (the classical sum-colouring of `K_h`; tangents `2a ≡ r` are not edges); the sign of an edge is `ε_aε_b(−1)^{[a+b ≥ h]}`, i.e. *the carry signing plus a cut* — the letters act exactly by the cut space of the graph (§41). Hence:
> **`e_2(T) = 0` iff some cut, added to the carry signing, makes every colour class exactly half negative.** §51 is the theorem that no cut does, not even modulo `4`.
**How close the signs come to balancing `[T]`** (`n = 16`, all `6 560` pair-free sets and all letters; least number of unbalanced directions / least `Σ|M_r|`):
| `t` | `j = 1` | `2` | `3` | `4` | `5` | `6` | `7` |
|---|---|---|---|---|---|---|---|
| `4` | `4/4` | `3/4` | `4/4` | | | | |
| `6` | `6/6` | `3/5` | `3/4` | `3/5` | `6/6` | | |
| `8` | `8/8` | `6/10` | `8/12` | `7/12` | `8/12` | `6/10` | `8/8` |
No record is balanced (this is `(K1)` at the `16`-gon), but the signs come close: at `t = 6`, `j = 3`, sixteen of the twenty products cancel and the record survives in three directions with `Σ|M_r| = 4`; at `t = 8`, `j = 4`, fifty-eight of seventy cancel. The imbalance is palindromic in `j` (the mirror law).
`[D]` So "unbalanced signs" is the positive form of the whole problem: a vanishing record is a perfectly balanced election in every direction at once, the letters of the ternary word are the only votes that can be changed, the carry fixes the rest, and the conjecture is that a perfect balance is never reached — with (TD) bounding how nearly, in the `2`-adic sense, it can be.
**`[T]`** `experiments/ns1006cx_unbalanced_signs.py` (`< 1` s): B1–B3 the census at `n = 16` (no balanced record; no frustration `⟹` `Σ|M_r| = \binom tj`; the table; Parseval and the palindrome on an example); B4 the least number of unbalanced directions of `e_2` by `t`.

## 136. A `2WT` bound that can be proved, and how it sits next to bits × window `[P]` / `[T]` / `[D]`

**Three statements of time–bandwidth type.** (§16 has the dictionary: positions are time, the `a` rows of the window are the band, and (BITS × WINDOW), `(a−1)\log_2\#\mathrm{Cert} ≤ n + o(n)`, is "one bit per cell of `a−1` samples".)
1. *Exact, classical:* a `t`-sparse error has at most `t−1` consecutive vanishing syndromes (BCH `=` Fabry–Pólya, §108). This is the `2WT` theorem with no approximation in it, and every window argument rests on it.
2. *Proved here — an incidence bound.* **Projection lemma `[P]`/`[T]`:** `φ_x(v)_j = v_j − x\,v_{j−1}` kills `\mathrm{tone}(x)` and sends `\mathrm{tone}(y)` to `(y−x)\,\mathrm{tone}'(y)`: seen from a vertex `x`, the game `(n, N, t)` is the game `(n−1, N−1, t−1)` **at the same rung** on the remaining points (a rational normal curve projected from one of its points is a rational normal curve). The bad `γ` of `ℓ` having a certificate through `x` are exactly the bad `γ` of `φ_x(ℓ)` with a certificate avoiding `x` (`64` line–vertex pairs at `(16,8)`, `a = 3`; a bad `γ` cannot become a correlated agreement, since `φ_x(ℓ) ⊂ W'_{T∖x}` would mean `ℓ ⊂ W_T`).
   Counting incidences, `t·\#\text{bad}(ℓ) ≤ Σ_x\#\text{bad}_x(ℓ) ≤ n·V(n−1, N−1, t−1)`, and descending to the point-spectrum regime (`t+1 ≤ a`: at most `t+1`, §64):
   > **`\#\text{bad} ≤ a\,\binom ns\Big/\binom ts = a\binom nt\Big/\binom{n−s}{a−1}`, `s = t+1−a = N+1−2a`,** for every line and **every evaluation set** (nothing about roots of unity is used).
   `s = 1` is the spectral-curve bound `an/t = n` of §64; in general it improves the large-field theorem M8 (`\#\text{bad} ≤ \binom nt`) by the factor `\binom{n−s}{a−1}/a`.
3. *Conjectured, sharp:* (BITS × WINDOW). It predicts the prize rung to `1\%`: `(a^*−1)·A/n = 0.991`.
**The three side by side `[T]`.**
| game `(n, N, a)` | best line found (§115, §132) | proved bound 2 | `(a−1)\log_2\#\text{bad}` against `n` |
|---|---|---|---|
| `(8,4,2)` | `6` (the exact maximum) | `8` | `2.6 ≤ 8` |
| `(16,8,5)`, `(16,8,6)`, `(16,8,7)` | `4, 3, 2` (exact) | `4, 3, 2` | `8.0, 7.9, 6.0 ≤ 16` |
| `(16,8,4)` | `10` | `16` | `10.0 ≤ 16` |
| `(16,8,3)` | `24` | `168` | `9.2 ≤ 16` |
| `(16,8,2)` | `206` | `1456` | `7.7 ≤ 16` |
| the prize | — | `2^{987\,158}` (M8: `2^{1\,048\,381}`) | `128` bits allowed by the law, `126.857` available |
**How they are related `[D]`.** Bound 2 *is* a `2WT` bound — it counts how often the locus of the line can visit the polygon, (number of bad gains) × (time width `t`) `≤` (window) × (circle), iterated `s` times — but each projection step pays a factor `n/t ≈ 2`, so it grows like `2^s` with the distance `s = N+1−2a` from the unique-decoding regime: it is exact at `s ≤ 1` and hopeless at the prize, where `s ≈ 2^{19}`. (BITS × WINDOW) is the same area count done *once*, globally: `n` points, cells of `a−1`, one bit per cell.
The whole difficulty is the difference between the two: the projection argument treats the `s` vertices it removes as independent choices, and the conjecture says they are not — a certificate bit needs a whole cell. §16's cell lemma proves this for families that have cells; statement (I)/(R) is that there are no others; and the four-simplex line of §132 is a reminder that "no others" is false in the small and has to be meant as a count.
**`[T]`** `experiments/ns1006cy_2wt_bound.py` (`6` s): L1 the projection lemma; L2/L3 the table above and the prize figures.

## 137. The depth law rethought with regular and Petrie polygons: depth is integration along the Petrie polygon, regular polygons are its extremals, and one fold kills them `[P]` / `[T]` / `[D]`

**Depth along the Petrie polygon `[P]`.** In `ℤ[ζ] = ℤ^h` multiplication by `ζ` is the Coxeter element `c`, one step along the Petrie polygon (§111, §128), and `π = 1 − c` is the finite difference along it. So **the depth of a vector is the number of times it can be integrated along the Petrie polygon**: `(1−c)ℤ^h = D_h`, the checkerboard lattice (index `2`, even coordinate sum), and `ℤ^h ⊃ D_h ⊃ (1−c)^2ℤ^h ⊃ ⋯ ⊃ (1−c)^hℤ^h = 2ℤ^h` is a chain of `h` sublattices of index `2`. A ternary vector `ε ∈ \{−1,0,1\}^h` is a set; a tone `ζ^r` is a vertex; a record is the signed multiset of *Petrie sums* of the sub-faces (§135), and its depth is how smooth that multiset is along the polygon.
**The support bound, and its extremals `[P]`/`[T]`.** Modulo `2` the vectors of depth `≥ k` are the repeated-root cyclic code `C_k = ((1+x)^k)`, whose minimum distance is `2^{i+1}` for `h(1−2^{−i}) < k ≤ h(1−2^{−i−1})` (already derived in `notes/LITREV_20260830_techniques.md`; re-checked at `h = 8, 16`). Read as a statement about depth:
> **a vector with `s ≥ 1` odd coordinates has depth `≤ h\,(1 − 2^{−⌊\log_2s⌋})`** — an uncertainty principle: few unbalanced directions (§135) `⟹` shallow. **Its extremals are the regular polygons:** at `h = 16` the vectors of weight `2^i` and depth `≥ h(1−2^{−i})` are *exactly* the cosets of the subgroup of order `2^i` of the direction circle (`i = 1,…,4`).
For records: `w(e_j) ≤ 1 − 2^{−⌊\log_2s_j⌋}` whenever the first digit is non-zero, `s_j ≤ \min(h, \binom tj)` the number of odd directions (`3 637` records of random pair-free sets in `μ_{32}, μ_{64}`, equality in `4`). This is an *upper* bound on a single valuation, of the kind `(K1)` needs, unconditional — but only below `w = 1`, and only as strong as the support is small.
**The deepest sets are halves of balls `[P]`/`[T]`.** For `j = 1` the odd directions are the positions, so the deepest centres of gravity of `M` points belong to the sets whose positions form a regular `M`-gon of `ℤ/h`: **half of a regular `2M`-gon of `μ_n`, one vertex from each antipodal pair, with any signs** — depth exactly `h(1 − 1/M)` (`M = 2, 4, 8`). For the Petrie-consecutive half the centre of gravity is a geometric series, `x·2/(1 − ζ_{2M})`; `M = 2` is the diagonal `1 + i` of §106. These sets are pair-free, yet `T ⊔ (−T)` is a ball: they are as close to a pullback as a pair-free set can be.
**One fold kills them `[T]`.** `c^2 = c' ⊕ c'` on even and odd sites, so depth doubles on each copy (§125); and a regular polygon of directions is a pullback of the *position* circle `ℤ/h → ℤ/(h/2)` (its points come in quarter-turn pairs, §96), so its fold has every coordinate even: **the extremal first digits are precisely those that vanish after one fold** — the saturation `w ≥ ½` of §106, seen on its extremals, and the configurations that broke (BF) in §91.
`[D]` **The depth law in this language.** Both sides of `D ≤ Ω` count regular polygons. `Ω(T) = Σ_{a<b}n/|\mathrm{Poly}(x_a, −x_b)|`: a pair contributes the reciprocal size of the regular polygon it spans with the antipode — small polygons weigh most. And a record is deep only if its odd directions contain regular polygons, `1 − 2^{−i}` per `2^i`-gon at best. The law says that **regular-polygon structure among the directions of the records can only come from regular-polygon structure among the points** — quantitatively, and summed over `j`. The support bound proves the easy half (no polygon, no depth); the hard half is that the polygons in the records are paid for by polygons in the set. Not proved.
**`[T]`** `experiments/ns1006cz_polygon_depth.py` (`1` s): R1 the minimum distances (`h = 8, 16`); R2 the extremal words are the regular polygons (`h = 16`); R3 the support bound on records, and the halves of regular `2M`-gons; R4 the fold of a regular polygon of directions is even.

## Fence

`[P]`: §6's product-formula identities; the Hadamard bound on `Ω` and the conservation identity of §6¾; the radius formula (U1)–(U3); the mirror law; the norm bound on accidents; Theorem O with its census, the lemma and its dictionary, the five-coset description of the torsion of the concurrency hypersurface,
the deletion–contraction identity and the Pascal bound. `[T]`: O1–O7 in the stated ranges. `[C]`: the degree-`r` statement of §4.2 and the
"block" form of §5. Poonen–Rubinstein is quoted from memory and not used. **The prize is not proved.**
