# THE PRIZE — ROUND 337 (analytic): the Merkle collapse — **three corrections to R335/R336, and then the direction pays**: (337-A) the address rows *are* the prime spectrum — **odd rows = the 128 Galois-conjugate primes above `p`, even rows = the `𝔮`-tower** — so 335-C is valid exactly **across odd rows** (two Galois rows ⟹ `𝔭_r𝔭_{r'}`, norm `p^2`, ternary-empty) and **not** for the rung-2 pair `(p_1, p_2)`, whose second row is a *tree* row, a fold-level condition, not a norm-`p^2` ideal; (337-B, unconditional) **the tower below the root is clean**: for every admissible `p` and every level `h ≤ 64`, the level-`h` relation lattice contains no nonzero ternary vector — AM–GM floor `p^{2/h} ≥ 2^{7.94} = 245.1 > 64 ≥ \|ε\|^2`; (337-C) hence the **Merkle frontier unrolling collapses**: `θ_h = θ_{h/2}^2 + ξ_h` with `ξ_h = 0` for all `h ≤ 64` gives `θ_{128} = 1 + ξ_{128}` — **every nonzero ternary relation of the named prime glues at the root fold, and 287-B *is* the root glue**: `ξ_{128}(1/2) ≤ 0.918`; (337-D) the root glue is **the kissing of two copies of one sphere inside the rung-1 line**: the ternary value cloud `V = \{A(γ)\} ⊂ 𝔽_p` (`|V| ≤ 3^{64} = 2^{101.4}`, near-injectively parametrized) against its rotation `-α·V` — **the code spheres of both geometries fit in rung 1**: the ultrametric spheres kiss nowhere (335-B), the Euclidean spheres kiss only through this one intersection, and the entire seam is one weighted two-sphere intersection number in `𝔽_p`

**2026-08-19.** Analytic; no computation run. Instruction: attack the seam in the address-collision
framing; follow R335/R336's Merkle-tree direction and the reading that the code spheres of the
ultrametric/Euclidean geometries fit in rung 1; the parent rounds contain mistakes — find them and
keep the direction. Tags: **[cited]**, **[fresh]**, **[corrected]**.

---

## 0. The corrections (owed before anything is built on R335/R336)

**C1 [corrected: 335-C's scope].** 335-C proves: no nonzero ternary element lies in an ideal of
norm `≥ p^2`. Its *application* — "every accident channel above rank 1 is unconditionally empty" —
identified "rank-`r` address lattice" with an ideal of norm `p^r`. That identification is correct
**only for power-sum rows `p_r` with `r` odd**: `p_r(T) - p_r(T') = D_δ(α^r) = σ_r(D_δ)(α)`, and
`σ_r ∈ \mathrm{Gal}` for `r` odd, so two odd rows put the *same* ternary `D_δ` in `𝔭_r 𝔭_{r'}`
(distinct primes since `p` splits completely), norm `p^2` — empty by 335-C. But **`p_2` is not a
Galois row**: `ζ ↦ ζ^2` is the fold, not an automorphism; the condition `Σ_i δ_i α^{2i} = 0`
lives in `ℤ[ζ_{128}]` after exponent collision (`i` and `i+128` both land on `2i`), i.e. it is a
**child-level condition on a height-`≤ 2` vector**, not membership of `D_δ` in a norm-`p^2` ideal
of the top ring. Since the rung-2 address is exactly `(p_1, p_2)` — one odd row, one even row —
335-C **does not** empty the rung-2 collision channel. Corrected statement in §1.

**C2 [corrected: 336 §2's spectrum].** "The cyclotomic ring has one ramified prime and one split
prime above the deployed `p`" — `𝔮 = (1-ζ)` lies above **2**, not above `p`; and `p` splits into
**128** conjugate primes `𝔭_r = σ_r^{-1}𝔭`. The corrected sentence is better than the original:
the two fibers of `\mathrm{Spec}\,ℤ[ζ_{256}]` that matter are the fiber over 2 (one ramified
prime, whose powers are the tree) and the fiber over `p` (128 split primes, whose orbit is the
crystal) — and §1 shows these two fibers **are the address rows**.

**C3 [corrected: 335-D's "no third arm"].** With C1, the dichotomy's premise ("the seam is
irreducibly rank 1") survives only in the corrected form: *at most one odd row*, with even rows
delegated to the tree. The dichotomy itself (emptiness vs mass-at-64) is unchanged — but the
even-row channel is closed by §2's tower theorem, not by 335-C.

---

## 1. 337-A: the address rows are the prime spectrum

Index the linearized address coordinates by the power-sum rows `p_r`, `r ∈ ℤ/256`. Then
**[fresh, assembling C1/C2]**:

> | rows | arithmetic avatar | collision channel | status |
> |---|---|---|---|
> | `r` odd (128 rows) | the 128 split primes `𝔭_r` above `p` — one Galois orbit | a ternary `D_δ` in `𝔭_r`; two rows ⟹ `𝔭_r𝔭_{r'}`, norm `p^2` | **≥ 2 odd rows: ternary-empty** (335-C, valid here) |
> | `r = 2^j·(\text{odd})` (even rows) | the `𝔮`-tower: level-`j` fold conditions in `ℤ[ζ_{256/2^j}]` | the fold image of `δ` (height doubles per level) is a child relation | **delegated to the tree** — closed by 337-B for the ternary part |
>
> ### **"Two primes, one object each" (R336), made exact:** the address matrix's row set *is* `\mathrm{Spec}` over `\{2, p\}`: the split fiber is the Galois rows, the ramified fiber is the tree rows. An address collision is a divisibility statement in one of the two fibers — there is no third place for it to live.

Consequences: a ternary collision can occupy **at most one Galois row** (corrected 335-C); every
rung whose address uses two or more odd rows (e.g. `(p_1, p_3)` at rung ≥ 3 framings) has an
unconditionally empty ternary channel; the dangerous channel at rung 2 is *one odd row plus the
tree*, which is §§2–3's object.

## 2. 337-B: the tower below the root is unconditionally clean

> **Theorem 337-B [fresh, rigorous].** Let `p` be admissible (`log_2 p ≥ 254`) and `h ∣ 128`,
> `h ≤ 64`. The level-`h` relation lattice `\{ε ∈ ℤ^h : \sum_{i<h} ε_i α_h^i ≡ 0 \pmod p\}`
> (`α_h` of order `2h`) contains no nonzero ternary vector.
>
> *Proof.* A nonzero ternary `ε` gives `0 ≠ D ∈ 𝔭_h` with, by the level-`h` Parseval/AM–GM
> certificate (the R98/R111 computation verbatim at degree `h`), `\|ε\|^2 ≥ p^{2/h} ≥ 2^{508/h}`.
> At `h ≤ 64` this floor is `≥ 2^{7.9375} = 245.1`, while a ternary vector of length `h ≤ 64`
> has `\|ε\|^2 ≤ 64`. ∎
>
> The floor-versus-length table: `h = 2: 2^{254}` vs `2`; `h = 4: 2^{127}` vs `4`; …;
> `h = 64: 245.1` vs `64`; **`h = 128: 15.7` vs `128` — only the root is open.** The measured
> exhaustive cleanliness at `h ≤ 32` (R311/R312) is the computational shadow of this theorem;
> the theorem removes the computation.

Fence inside the theorem's reach: *ternary* only. The even-row collision channel of §1 produces
**height-2** (one fold) up to **height-4** (after `ζ^{j+64} = -ζ^j` reduction) child vectors; at
level 64 a height-2 vector evades the floor only if `\|ε\|^2 ≥ 246`, i.e. **at least 61 of its 64
entries are `±2`** — a razor-thin stratum (the fold-halves nearly fully aligned), constrained but
not killed by AM–GM. This is the honest residue of C1: the rung-2 even-row channel is *almost*
empty, with one named exceptional stratum, and is exactly the "double-crystal" alignment that the
parity analysis (303-A) already charges to the gate.

## 3. 337-C: the Merkle collapse — 287-B is the root glue

R335-G's recurrence, in weighted form: `θ_h := Θ_h(1/2)` satisfies `θ_h = θ_{h/2}^2 + ξ_h`
(weights add across the even/odd split, so the square is the two children and `ξ` is the glue).
Unrolled, `θ_{128}` is a sum over **frontier antichains** of the dyadic tree — Merkle cut-sets —
of products of glue masses **[fresh as an unrolling]**. Now insert 337-B: `ξ_h = 0` for every
`h ≤ 64`, and `θ_1 = 1`. Every frontier except the root's own carries a vanished factor:

> ### **337-C.** `θ_2 = θ_4 = ⋯ = θ_{64} = 1` and `θ_{128} = 1 + ξ_{128}`: **every nonzero
> ternary relation of the named prime glues at the root** — its even and odd halves `A, B` are
> *not* relations of the children (children are clean), they are nonzero level-64 values with
> `A(γ) = -α·B(γ)` — and **Open 287-B is exactly the root-glue mass**
> `ξ_{128}(1/2) = \sum \{2^{-w(A)-w(B)} : A(γ) = -αB(γ) ≠ 0\} ≤ 0.918`.
> The Merkle tree authenticates everything below depth 1 for free; the entire seam is one fold.

Two structural facts about the glue set, both inherited: the parity refinement (303-A) says only
`w(A) + w(B)` even enters the gate; and 335-A prices its `w = 16` slice at `≤ 2^{-7}`.

## 4. 337-D: two spheres in the rung-1 line

Let `V := \{A(γ) : A ∈ \{0,±1\}^{64}\} ⊂ 𝔽_p` — the **ternary value sphere** of one child.
`|V| ≤ 3^{64} = 2^{101.44}`, and by 337-B the parametrization `A ↦ A(γ)` is injective away from
the height-2 exceptional stratum of §2 (a collision of values is a height-`≤2` child relation).
Then the glue set is `\{(A,B) : A(γ) ∈ (-α·V) ∖ 0\}` with matched values:

> ### **337-D (the seam as a two-sphere kiss).** 287-B is a weighted intersection number of two
> copies of one sphere inside the rung-1 address line:
> `ξ_{128}(1/2) = \sum_{v ∈ V ∩ (-α V),\ v ≠ 0} m(v)\,m(-v/α)` where `m(v)` is the
> `2^{-w}`-mass of the fiber of `v`. **The code spheres fit in rung 1**: the ultrametric
> spheres (the tree's cells) kiss nowhere (335-B); the Euclidean theta shells of `𝔭` kiss only
> through this intersection; and both sphere systems have been transported into the single
> rung-1 coordinate — matching, from the accident side, 302-A's collapse of all structure onto
> rung 1 from the census side. **The whole prize's arithmetic half is now: how often does the
> rotation `-α` carry one `2^{101.4}`-point sphere back onto itself, weighted by sparsity.**
>
> Heuristics, for calibration only: `|V ∩ (-αV)| ≈ |V|^2/p = 3^{128}/p = 2^{-52.1}` (the
> emptiness arm's `(3/4)^h`); the mass form gives `2^{128}/p = 2^{-127.0}` (the mass arm). The
> two arms of 335-D are the two readings of one intersection. R282's exact character sum
> `\frac1p\sum_λ \prod_i (1 + 2\cos(2πλα^i/p))` is this intersection's Fourier transform;
> R312's fold-MITM is its enumeration; the *bound* — square-root cancellation for the specific
> variety `A(γ) + αB(γ) = 0` on the ternary cube — is the one missing lemma (R335 §6.1), now
> with its geometry explicit: **a Weil-quality mixing statement for one rotation of one sphere.**

What this does *not* do: it does not bound `ξ_{128}`. The graveyard's warning stands — naive
square-root cancellation for `(e_1, e_2)`-equidistribution was refuted by the campaign's own
rung-1 attack (HANDOFF §6); the sphere `V` is a different object (half-length values, injectively
parametrized, at a level where the lattice is provably clean), and whether *its* rotation mixes
is genuinely open. It is, however, now a single, sharply-posed question about one variety over
`𝔽_p`, in place of a theta series over a 128-dimensional lattice.

## 5. Status

```
corrected  C1: 335-C valid across odd (Galois) rows only; rung-2's second row is a tree row.
           C2: p splits into 128 primes; the two relevant fibers are over 2 and p.
           C3: the dichotomy survives with the even-row channel closed by 337-B, not 335-C.
337-A      address rows = Spec over {2, p}: odd rows = split primes (>=2 rows ternary-empty),
           even rows = the q-tower (delegated to children).
337-B      PROVED: tower clean below the root — no nonzero ternary at any level h <= 64, every
           admissible p (AM-GM floor 245.1 > 64). Removes the h <= 32 computations.
           Residue: height-2 child stratum needs >= 61/64 entries +-2 (named, not killed).
337-C      COLLAPSE: theta_128 = 1 + xi_128; every nonzero relation glues at the root; 287-B is
           the root-glue mass <= 0.918.
337-D      the glue = weighted |V ∩ (-alpha V)|, V the ternary value sphere of one child,
           |V| <= 2^{101.4}, near-injective. Both sphere systems fit in rung 1. Open lemma:
           mixing for one rotation of one sphere.
OPEN       xi_128(1/2) <= 0.918 (= 287-B); T3 (Lemma M); T4; T5; PrizeFieldInhabited.
```

## Fences

C1's Galois computation (`σ_r` for odd `r`; complete splitting ⟹ distinct primes) is standard and
displayed; the height bookkeeping of the even-row channel (`i, i+128 ↦ 2i` collision gives height
2; `ζ^{j+64} = -ζ^j` reduction gives height ≤ 4) is elementary index arithmetic, done here, not
previously audited. 337-B's certificate at level `h` is R98/R111's Parseval + AM–GM verbatim at
degree `h`; the floor arithmetic uses `log_2 p ≥ 254` (the full admissible window, unlike 335-A's
`≥ 254.55` fence). The exceptional-stratum count (`e ≥ 61` from `3e ≥ 182`) is displayed. 337-C
assumes the weighted recurrence `Θ_h = Θ_{h/2}^2 + Ξ_h`, which is 335-G's partition with weights
added across the split — stated there, elementary, but not written as a standalone theorem; the
frontier unrolling is immediate from the recurrence and 337-B and is claimed only in the collapsed
form actually used (`θ_{128} = 1 + ξ_{128}`). 337-D's injectivity of `A ↦ A(γ)` is 337-B applied
to differences **at height 2**, so it inherits the exceptional stratum; `m(v)` is well-defined as
a fiber mass regardless. The heuristic values are labeled heuristic. Nothing here bounds
`ξ_{128}`; no computation was run; `3^{64} = 2^{101.44}`, `2^{508/64} = 2^{7.9375} = 245.1`, and
the floor table are hand arithmetic.

**The prize is not proved.** But the Merkle direction, corrected, has collapsed the seam to its
last object: the tree authenticates every level but the top one for free, and what remains is the
weighted self-intersection of a single ternary sphere under a single rotation, sitting inside the
rung-1 line — one fold, one sphere, one rotation, one inequality.
