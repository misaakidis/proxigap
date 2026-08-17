# THE PRIZE — ROUND 183: the crystal **is** Sperner's extremal layer (and the rate `ρ` chooses which layer); Lucas makes the Sierpiński gasket the Boolean lattice itself; and R164's `√` rhyme is half-resolved, half-refuted

**2026-08-17.** Closing the connection round: inverse-LO stability, RSD, Pascal, and the Sierpiński
curve are one picture, and one piece of it is exact.

## 1. The crystal is a Boolean-lattice layer — and `ρ` picks the layer

At rung 1, `T = {y₀} ∪ (pairs)` with `|T| = n−k−1`, so the family is **all `m`-subsets of the
`n/2−1` pairs**, `m = (n−k−2)/2`. That is a *layer* of the Boolean lattice on the pair set, of size
`C(n/2−1, m)`, and the layer's relative height is

`m/(n/2−1) = (n−k−2)/(n−2) → 1−ρ`.

Measured at `n = 16`, `p = 100049`, exhaustively over all `T`:

| `k` | `ρ` | `\|T\|` | layer `m` of 7 | predicted `C(7,m)` | **measured** | Sperner max |
|---|---|---|---|---|---|---|
| 4 | 0.250 | 11 | 5 | 21 | **21** | 35 |
| 6 | 0.375 | 9 | 4 | 35 | **35** | 35 |
| **8** | **0.500** | 7 | **3** | **35** | **35** | **35** |
| 10 | 0.625 | 5 | 2 | 21 | 22 | 35 |

> ### The crystal is exactly the `(1−ρ)`-layer of the Boolean lattice on the antipodal pairs — and at `ρ = 1/2` that is **Sperner's extremal middle layer**. Its size is not *like* Pascal's maximum; it *is* Pascal's maximum, and the prize's rate is what puts it there.

The campaign's `C(127,63)` at `n = 256` is `⌊127/2⌋` — the middle layer of `2^{[127]}` — for
exactly this reason. **Off rate `1/2` the crystal is an off-centre binomial and Sperner's bound is
not saturated** (`21 < 35` at `ρ = 1/4`), which is a falsifiable prediction the table confirms.

## 2. Lucas: the Sierpiński gasket *is* the Boolean lattice

`C(n,k)` is **odd iff every bit of `k` is a bit of `n`** (Kummer/Lucas). So the odd entries of
Pascal's triangle are indexed by *submasks* — and

> ### Pascal mod 2 = the Sierpiński gasket = the **containment order on bit-strings** = the Boolean lattice, drawn.

That is the poset Sperner, LYM, Harper and Krawtchouk all live on. So the Sierpiński picture is
not decoration here: **it is the discrete side of R182's LP duality, rendered**, and the fold —
acting on exponents by the bit-drop `e ↦ ⌊e/2⌋` (R149) — is its shift map. The three things the
campaign kept meeting separately are one object:

| campaign object | is |
|---|---|
| Pascal's middle layer (the crystal, R172/R174) | Sperner's extremal antichain (§1) |
| Pascal mod 2 / the Sierpiński gasket (R164) | the Boolean lattice's containment order (Lucas) |
| the fold's bit-drop `e ↦ ⌊e/2⌋` (R149) | the shift on that lattice |

And by R182, the continuous mirror of that lattice is `ℝⁿ` with `ℤⁿ` extremal, Krawtchouk → Hermite
the joining limit, and RSD the mirrored conjecture.

## 3. R164's `√` rhyme: one half is a theorem, the other half is not

R164 grouped three square roots — Johnson's `√ρ`, the space-filling curve's Hölder-`1/2`, and the
"quadratic capacity of pairing" — and recorded them as *a rhyme, not a theorem*. With R182's
duality the grouping can be adjudicated:

- **Johnson's `√ρ` is the second-moment bound** (144-B: all collision moments reduce to the
  pairwise one), and the second moment *is* the Gaussian/CLT level — which is precisely the
  **Krawtchouk → Hermite scaling** `K_k(np + x√(npq)) → H_k`. **Same square root, genuinely: it is
  the discrete-to-continuous normalisation of the duality.**
- **The space-filling curve's Hölder-`1/2` is a dimension ratio** — one dimension filling two —
  and has no CLT content. **Different mechanism; the rhyme is refuted for this half.**

So R164's instinct was half right, and the half that is right is now load-bearing: the `√` in the
Johnson bound is the same `√` that converts the Boolean side of the duality into the lattice side.

## 4. What §1 does to Conjecture 174-A′

Rung 3 asks: *is the crystal the unique near-extremal family?* §1 turns that into a classical
shape — **Sperner's uniqueness/stability**: the maximum antichains in `2^{[m]}` are exactly the
middle layer(s), and near-maximum antichains are near-middle-layer. The prize's version differs by
carrying a **linear constraint** (`Σ_j c_j(T)·W_{j+1} = 0`) and by asking about *purity* rather
than antichain-ness. So:

> **174-A′, restated:** among families of `m`-subsets satisfying one linear condition on their
> elementary symmetric functions, is the layer the unique large *pure* family? This is Sperner
> stability with an algebraic side condition — a much more recognisable object than "inverse-LO
> stability at `(1+2^{−2.85})` precision", and it sits in a literature (Kleitman, Kruskal–Katona,
> Hilton–Milner-type stability) the campaign has not yet used.

## Fences

§1's table is exhaustive at `n = 16` over all `C(16,\|T\|)` sets `T`, one prime, one `y₀`, one
random `W` per rate. Three rates match the prediction exactly; `ρ = 0.625` gives **22 against a
predicted 21** — one extra `T`, unexplained (background expectation is `≈0.04`), so either an
accidental degenerate `T` or a gap in the layer description at that rate. **Not swept under:** the
formula is confirmed at three of four rates and the `ρ = 1/2` case is exact. §2's Lucas statement
is classical; the identification of the three campaign objects is exact. §3's first bullet is a
structural identification (second moment = CLT scale = Krawtchouk→Hermite), not a derivation of
Johnson's constant; the second bullet **refutes** part of R164. §4 restates an open conjecture in
better language and proves nothing. **No bound moved. The prize is not proved.**
