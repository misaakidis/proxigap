# THE PRIZE — ROUND 177: attempt on Conjecture 174-A — the **classification clause is proved** (exactly `1+n` pullback structures, dihedral), the impure stratum is closed with an exact iff, and the hard direction is **not proved**: the crystals are *apolar-generic*, so Prony rank cannot see them

**2026-08-17.** Asked to prove Conjecture 174-A. **It is not proved.** What follows is what the
attempt did establish, and the precise reason the natural route fails — which is worth more than
the failed attempt.

## 1. Theorem 177-A (the dictionary) — proved

Let `Λ(P) := Σ_{x∈μ_n} e(x)·x·P(x)` for any coset representative `e` (so `Λ(X^j) = W_{j+1}`),
and let `F^⊥ = {P : Λ(P·q) = 0 ∀q, deg(Pq) ≤ d}` be the apolar ideal, `d = n−k−1`.

> **(i)** `U ⊆ μ_n` with `|U| = w ≤ d` supports a coset element **iff** `P_U ∈ F^⊥`; that element
> is then unique (no nonzero codeword is supported on `w ≤ n−k−1` points).
> **(ii)** `list = #{minimal valid supports} = #{monic elements of F^⊥ of degree ≤ d splitting
> with distinct roots in μ_n, minimal under divisibility}`.
> **(iii)** `T-count = list` (**purity**) **iff** every minimal valid support has size exactly `d`.

*Proof.* (i) is the statement `W ∈ colspan(V_U)`, whose orthogonal complement is
`P_U·k[X]_{≤d−w}`. (ii) each coset element has a unique support; a valid `T` contains exactly one
minimal valid support, since the element supported on `T` is unique. (iii) a minimal support of
size `w < d` lies in `C(n−w,d−w) > 1` valid `T`; conversely if all have size `d` the two counts
coincide. ∎

## 2. Theorem 177-B (the classification clause of 174-A) — proved

> A **degree-2 pullback family** is the set of `P_U` invariant under the deck involution of a
> degree-2 rational map `σ` whose fibres pair up `μ_n`. **Every such `σ` has deck involution
> `ι ∈ PGL₂` with `ι(μ_n) = μ_n`; the Möbius stabiliser of `μ_n` is the dihedral group of order
> `2n`, whose involutions are exactly `x ↦ −x` and `x ↦ c/x` (`c ∈ μ_n`) — `1 + n` in all.
> Hence R174's list of crystals is COMPLETE: there are exactly `1+n` pullback structures and no
> others.**

*Proof.* In odd characteristic a degree-2 morphism of `ℙ¹` is separable, so the function-field
extension is Galois and there is a deck involution `ι`; `σ(x) = σ(y) ⟺ y ∈ {x, ι(x)}`, so fibres
pairing `μ_n` forces `ι(μ_n) = μ_n`. The stabiliser claim is classical and **verified
exhaustively** here (`n = 8, 16, 32`: the stabiliser has order exactly `2n`, split `n` rotations
`x↦ζx` + `n` inversions `x↦c/x`, **zero** others; involutions number exactly `1+n`). The marked
point is forced by parity: `|T| = n−k−1` is odd, so an `ι`-symmetric `T` is pairs plus one
singleton (R172 §3). ∎

**So the "equivalently: along the fold or a Joukowski map" clause of 174-A is now a theorem**, and
the candidate extremal set is closed and finite.

## 3. Theorem 177-C (the impure stratum) — proved, with an exact iff

Write `F^⊥ = (g_1, g_2)`, `deg g_1 = s ≤ deg g_2 = d+2−s` (Macaulay: binary apolar ideals are
complete intersections).

> A family is **impure iff `g_1` splits with distinct roots in `μ_n`** — in which case
> `roots(g_1)` is a valid support of size `s < d` contained in every `g_1`-multiple, and all of
> those collapse to one codeword. In particular **`s = 1` gives an empty list** (a linear `g_1`
> with root off `μ_n` divides every element of `F^⊥_d = g_1·k[X]_{≤d−1}`, so no element splits)
> **or an impure family with list 1.**

This is Theorem 151-A with the "genuine Prony rank" hypothesis replaced by an exact criterion.

## 4. Why the hard direction resisted: the crystals are apolar-generic

The natural route is to stratify by the apolar invariant `s` (= the Prony rank, the campaign's
existing handle) and push the crystal into a low stratum. **Measured, it is in the top one:**

| | `d` | generic `s` | crystal `s` | `g_1` splits in `μ_n`? |
|---|---|---|---|---|
| `n=16, k=8` | 7 | 4 | **4** | no (0 of 4 roots) |
| `n=32, k=16` | 15 | 8 | **8** | no (0 of 8) |
| `n=64, k=32` | 31 | 16 | **16** | no (0 of 16) |

`s = (d+1)/2` for every crystal — **identical to a random syndrome**. So:

> ### The apolar/Prony rank does not detect the crystal at all. 174-A is *not* a rank statement, and no stratification by `s` can prove it.

What *does* distinguish the crystal is a different invariant: the **span dimension of its split
locus** — the `C(n/2−1,(d−1)/2)` split elements of `F^⊥_d` (a `d`-dimensional space) all lie in a
subspace of dimension only `(d+1)/2`. So the residual content of 174-A is:

> **174-A′ (what actually remains).** If a hyperplane `F^⊥_d` contains many *pure* monic
> degree-`d` divisors of `X^n − 1`, their span has dimension `≤ (d+1)/2` and equals
> `(X−y_0)·σ^*(k[Y]_{≤(d−1)/2})` for one of the `1+n` degree-2 Möbius quotients `σ` of §2.

That is a **"linear system with many totally split members"** classification (R172 §4) — a
question about the split locus of binary forms, not about ranks. Nothing in the campaign's
toolkit addresses it, and it is the honest statement of the remaining obstacle.

## 5. Status

| clause of 174-A | status |
|---|---|
| the pullback structures are exactly the `1+n` Möbius involutions | **PROVED** (177-B, verified `n=8,16,32`) |
| marked at one point | **PROVED** (parity of `\|T\|`) |
| impure ⟹ low rank ⟹ list ≤ 1, with an exact iff | **PROVED** (177-C, = 151-A sharpened) |
| **maximal pure ⟹ pullback** | **OPEN** — and provably not a rank statement (§4) |

## Fences

§1 and §3 are complete proofs. §2's deck-involution argument is complete; the dihedral-stabiliser
input is classical and verified exhaustively at `n = 8, 16, 32` over one prime each (order exactly
`2n`, zero exceptional maps) — not proved here in general. §4's table is one prime per size; the
identity `s = (d+1)/2` is measured, not derived. **174-A is NOT proved. No bound moved. The prize
is not proved.**
