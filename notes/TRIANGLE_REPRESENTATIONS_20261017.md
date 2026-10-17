# The triangle twice: representations of the records and operations within rows and submatrices

**2026-10-17, symbolic only, no harness.** Companion to framework §§320–321 (`notes/RADIX2_DFT_FRAMEWORK_20261009.md`) and to the parallel session's `notes/INDEPENDENT_LUCAS_WINDOW_20261016.md`. Status tags as in `AGENTS.md`: `[P]` proved on the page, `[D]` derived reading, `[C]` conjecture. Conductor `N = 2h`, `h = 2^K`, `ζ = ζ_N`, `π = ζ − 1`, `π^h = 2·unit`. A configuration `E` is a multiset of `t` vertices of `μ_N`; its locator is `F_E(X) = Π_{x∈E}(1 + xX)` and its records are `e_j(E) = [X^j]F_E`. A pencil `(x^a, x^b)` with offset `ℓ = a − b` asks that the two rows `(e_{a−k+i})_{i<g}` and `(e_{b−k+i})_{i<g}` of a window of `g` consecutive layers be proportional.

The purpose of this note is to lay out the representations of these objects in which the operations the campaign keeps naming (rotate, mirror, flip, fold, shift along a row, difference along a row, take a submatrix, change base, diagonalise) are each a one-line act, and to record what each representation proves. Two statements here are new theorems of the toy of §320: a Descartes bound on the window at one vertex (§3) and the identification of the Pascal matrix as the change of base from hues to π-adic digits (§1).

## 1. The triangle appears twice `[P]`

**As rows.** At one vertex `u` with `a` points on one sheet and `b` on the other the locator is `(1 + uX)^a(1 − uX)^b`, so the records are a row of Pascal's triangle with `b` of its factors sign-flipped (framework §320).

**As the matrix of a base change.** In `Z[ζ]` every vertex is a row of the unsigned triangle read in base `π`:

    ζ^m = (1 + π)^m = Σ_k C(m, k) π^k .

A hue histogram `Δ = Σ_m Δ(m) ζ^m` (any element of the group ring, in particular any record, which is `Σ_g m_g(E, j) ζ^g` with `m_g` the number of `j`-subsets of product `ζ^g`) therefore has digit vector `c = Δ·P`, `c_k = Σ_m Δ(m) C(m, k)`: **the Pascal matrix is the change of base from the hue basis `(ζ^m)` to the digit basis `(π^k)`.** The inverse base change is the signed triangle, `π^k = Σ_j (−1)^{k−j} C(k, j) ζ^j`, i.e. `P^{−1} = DPD` with `D = diag((−1)^i)`. So the antipode (the sheet flip, `x ↦ −x`) and the inverse base change are the same matrix, and the toy's "signs" are the direction in which the triangle is read.

**The digit basis is orthogonal for the valuation.** Reduce the digit vector to `0 ≤ k < h` using `π^h = 2·unit`. Two terms `c_k π^k`, `c_{k'} π^{k'}` with `k ≠ k'` below `h` have valuations `k + h·v₂(c_k)` and `k' + h·v₂(c_{k'})`, which are distinct because they are distinct modulo `h`. Hence

    v_π(Σ_{k<h} c_k π^k) = min_k ( k + h·v₂(c_k) ) ,

the lowest point of the digit staircase `(k, h·v₂(c_k))`: the valuation of a record is read off its Pascal transform without any cancellation, which is what "diagonalising" means here, and it is the formula that `o026sk` computes. The turn recursion `v = h·r + J_r` (framework §249) is this staircase read as "content `r` then order `J_r` of the primitive part".

**A configuration is a submatrix.** The vertices of `E` are `t` rows of `P`, so `E` is the `t × h` submatrix `M_E = (C(m, k))_{m∈E, k<h}` of the triangle, read in the ring `Z[π]/(π^h − 2·unit)`; mod `2` it is the Lucas submatrix `[k ⊆ m]`. The records are the elementary symmetric functions of the rows of `M_E` as elements of that ring, and the window is a condition on `M_E`. The fold `m ↦ 2m` doubles the exponents, `C(2m, 2k) ≡ C(m, k) (mod 2)`, so on `M_E` the fold is the Frobenius spreading of the columns: the Sierpiński self-similarity and the fold are one map.

## 2. The Pascal group `[P]`

The triangle is a one-parameter group: with `L` the creation matrix (`L_{i,i−1} = i`), `P^s = exp(sL)` has entries `s^{i−j} C(i, j)` and `P^s P^{s'} = P^{s+s'}`. Rows of `P^s` are the coefficient lists of `(1 + sX)^i`. Consequently:

- `P^{−1} = DPD` is the signed triangle (the antipode), `P^2 = (2^{i−j}C(i, j))` carries one factor of `2` per step down a diagonal (the turn weights of the jet of §320), and `P^2 ≡ I (mod 2)`: **the Sierpiński matrix is an involution modulo `2`**, which is why digit zero is sign-blind.
- For `s = u ∈ μ_N`, the rows of `P^u` are the one-vertex locators at `u`, and `P^u = P·P^{u−1}` with `(P^{u−1})_{ij} = (u − 1)^{i−j} C(i, j)`, `v_π(u − 1) = 2^{v₂(m)}` for `u = ζ^m` (framework §321): the vertex's deviation from the attractor `1` enters one diagonal at a time, with the fold depth as the valuation per step.
- The locator of any configuration is a product of rows taken from the powers `P^{u_v}`, `F_E = Π_v Row_{t_v}(P^{u_v})`, so the whole problem is written inside the group `{P^s}`: a configuration is a choice of `h` group elements and `h` row indices, the records are the coefficients of the product of the chosen rows.

## 3. Within a row: shift, step, flip, and a Descartes bound on the window `[P]`

The operations that stay inside a row are multiplication by `X^ℓ` (shift along the row), by `(1 + X)` (the Pascal step, one row down), by `(1 − X)` (a sign step, one row down the signed triangle), and by `(1 − γX^ℓ)` (the pencil). A window of `g` layers is rank one at one vertex iff `(1 − γ'X^ℓ)F` has a run of `g` zero coefficients, `γ' = γu^{−ℓ}`, and `γ'` is a ratio of two integers in the window, hence real (framework §320 item 5).

**Lemma (real-rooted rows).** Let `G` be a real polynomial of degree `n` with `G(0) ≠ 0` and `ρ_G` real roots (with multiplicity). Call a maximal run of `r ≥ 1` zero coefficients strictly between nonzero ones an interior gap. Then

    Σ over interior gaps of (r − 1 if r is odd, r if r is even)  ≤  n − ρ_G .

*Proof.* Descartes' rule bounds the positive roots by the sign changes `V(G)` and the negative roots by `V(G(−X))`. Walk the coefficient sequence. An adjacency of two consecutive nonzero coefficients contributes exactly `1` to `V(G) + V(G(−X))`: a change of sign counts for `G`, no change counts for `G(−X)`. A gap of `r` zeros between `c_m` and `c_{m+r+1}` spans `r + 1` adjacencies and contributes `[c_m c_{m+r+1} < 0] + [c_m c_{m+r+1}(−1)^{r+1} < 0]`, which is `2[c_m c_{m+r+1} < 0]` for `r` odd and exactly `1` for `r` even. So `V(G) + V(G(−X)) ≤ n − Σ_gaps (r − 1 or r)`, and `ρ_G ≤ V(G) + V(G(−X))`. ∎

Applied to `F = (1 + X)^a(1 − X)^b`, which has all `t` roots real: `F` has no two consecutive zero coefficients, and every single interior zero is flanked by coefficients of opposite sign. Applied to `G = (1 − γ'X^ℓ)F`, degree `t + ℓ`, with `ρ_G = t + ρ` where `ρ ∈ {0, 1, 2}` is the number of real roots of `1 − γ'X^ℓ` (`1` for `ℓ` odd; for `ℓ` even, `2` if `γ' > 0` and `0` if `γ' < 0`): a window of `g ≥ 2` zero coefficients lies inside a gap of length `r ≥ g`, whose deficit is at least `g − 1`, so

**Theorem (Descartes bound at one vertex).** If a pencil of offset `ℓ` is rank one on a window of `g` layers for a one-vertex configuration, then `g ≤ ℓ + 1 − ρ`: at most `ℓ` for `ℓ` odd, at most `ℓ − 1` for `ℓ` even with positive ratio, and at most `ℓ + 1` for `ℓ` even with negative ratio. A pencil whose offset is less than `g − 1` pierces no one-vertex configuration on any window of `g` layers. `[P]`

`[X]` (retracted 2026-10-17, framework §324.6: the live one-class pencils have offset an even multiple of `8192`, so the bound holds with slack and the attack is not on the boundary; the odd multiple `8192` is dead at digit zero. The sentence is kept as written.) The campaign's attack pencil has offset `ℓ = 8192` and rung `g = 8193 = ℓ + 1`: it sits exactly on the Descartes boundary, in the only admissible case (`ℓ` even, `γ' < 0`), and saturating the bound requires the zero run to be exactly the window with opposite-sign flanks and no other interior zero anywhere in `G`. This is the third time the pair `(8192, 8193)` appears as "a gap of `g − 1` against a window of `g`": once 2-adically at digit zero (the Lucas gap, framework §321.1), once as the class period of the attack pencil (framework §319), and now archimedeanly, as the longest zero run a two-term polynomial can carve into a real-rooted row. The three are different theorems; the coincidence of their boundary is the design `t = h − g`, `ℓ = g − 1`.

Beyond one vertex the locator's roots are on the unit circle, not the real line, and Descartes does not apply (`X^N − 1` has all roots on the circle and a zero run of `N − 1`); the 2-adic Newton polygon of `F_E` is flat (all roots are units) and does not constrain zero runs either. So the Descartes bound is strictly a one-antipodal-pair statement, and the general window is the same question for a sum of twisted rows (§6).

## 4. Submatrices `[P]` / `[D]`

- **The window** is the `2 × g` submatrix of the record sequence at two offsets; its `2 × 2` minors are the two-column skew Schur functions of §291, and in the toy they are `K_{m+ℓ}K_{m'} − K_{m'+ℓ}K_m`, Hankel-type minors of one integer sequence.
- **Total positivity.** The Toeplitz matrix of an unsigned row `(1 + X)^t` is totally positive (its coefficients form a Pólya frequency sequence, as those of any real-rooted polynomial with non-positive roots do), so all its minors are non-negative and the interior `2 × 2` minors are strictly positive: no window of an unsigned row is ever rank one, which is the monotone-ratio statement of §320 in its matrix form. Sign flips are precisely the loss of total positivity: `(1 − X)^b` is the Toeplitz inverse of the PF series `(1 − X)^{−b}`, and a product of a PF sequence with the inverse of one is neither. **Accidents are the minors that total positivity no longer protects** `[D]`. The Lindström–Gessel–Viennot reading (minors of `P` count non-intersecting lattice paths) says the unsigned triangle has no accidental cancellations at all; every cancellation in the problem is a sign.
- **Mod `2`** the configuration's submatrix is the Lucas matrix `[k ⊆ m]` and every row is the indicator of a subcube of the digit cube; a window of consecutive layers is an interval of integers, which is a disjoint union of at most `2 log₂ g` dyadic subcubes, and "the window meets a Lucas layer" is "one of those subcubes meets the subcube of `t`" (the gap theorem of §321.1 in cube language).
- **Reed–Muller over the ring.** Fix the folded multiset and let the sheet bits vary over `{0, 1}^t`. By framework §310 the digit-`r` map of each record is a polynomial of degree `≤ r − 1` in the sheet bits with values in `R = F_2[ε]/ε^h`: a Reed–Muller codeword of order `r − 1` over `R`, `h` bits per layer. The exact set through `r` turns is the common zero set of `g` such codewords. Over `F_2` itself (the toy, `h = 1`) the Ax–Katz theorem would make the number of zeros of each such map divisible by `2^{⌈t/(r−1)⌉−1}`; over `R` the `gh` coordinates swamp the `t` variables and Ax–Katz says nothing, which is the correct statement of why the problem is not a counting-mod-2 problem on the cube: the digits are `h` bits each, not one `[D]`.

## 5. Digits across bases `[P]` / `[D]`

| representation | object | rotation `E ↦ ζ^cE` | antipode `E ↦ −E` | mirror `E ↦ E^{−1}` | fold `E ↦ E²` |
|---|---|---|---|---|---|
| hue histogram `Δ ∈ Z^{N}` (group ring) | record `= Σ Δ(m)ζ^m` | cyclic shift by `cj` | shift by `h` (antipodal transfer) | `m ↦ −m` | decimation `m ↦ 2m` |
| π-adic digits `c = Δ·P` | same record | multiply by `P^{c}`-type ramp `(1 + π)^{cj}` | multiply by `(1 + π)^{hj} = (1 + 2·unit)^j`, invisible at digit `0` | signed reversal | Frobenius on digits |
| sign string `d ∈ Z^h` (imbalance per vertex) | configuration | cyclic shift of positions | `d ↦ −d` | reversal of positions | `|d|` then merge antipodal positions |
| ternary string `d ∈ {−1,0,1}^h` | pair-free configuration | shift | negate | reverse | `|d|` merged: the pair-free set descends to a multiset of doubles |
| Pascal rows `M_E` (`t × h`) | configuration | rows `m ↦ m + c` | rows `m ↦ m + h` (`≡` same rows mod `2`) | rows `m ↦ −m` | rows `m ↦ 2m`, columns spread |
| Walsh spectrum on the sheet cube | digit-`r` maps | — | complement of all bits | — | Frobenius |

Two facts tie the rows of the table together. (i) The base-`ζ` and base-`π` representations of the same number differ by the Pascal matrix, exactly as a base-`10` and a base-`11` expansion of an integer differ by binomials of `11 = 10 + 1`; "digits across bases" in the campaign's sense is literally this. (ii) The exponent digits of a vertex are its π-adic digits (framework §306), so the binary expansion of `m` and the Lucas pattern of row `m` are the same data, and the fold tree, the ultrametric, and the dyadic blocks of the force (framework §315) are three names for the columns of `M_E`.

Over `F_p` the same table holds with base `p`: Lucas in base `p` for the unsigned part, and a digitwise factorisation of the one-vertex locator with at most one carry per digit (framework §320 item 7). The campaign's field half is the table read modulo an odd prime, where a `π`-unit may lie in a prime of odd norm; the exact half is the table over `Z`.

## 6. What I want to explore next, in this order

1. **The twisted-row sum.** The general window is the condition on `Σ_v (rows of P^{u_v})` products; the Descartes lemma fails because the roots leave the real line. Look for the replacement: for a polynomial with all roots on the unit circle the natural count is not sign changes but the argument principle, and a zero run of length `g` in the coefficients is a vanishing of `g` Fourier coefficients of `F_E(e^{iθ})` against `e^{−imθ}`; a Turán-type or Bombieri–Vaaler-type lower bound on the Fourier coefficients of a product of `t` factors `(1 + e^{i(θ+θ_v)})`, all of modulus `≤ 2`, is the archimedean statement that would replace Descartes. `[C]` that the run length is bounded by the number of distinct folded vertices plus the offset.
2. **The Pascal group as the arithmetic of the vertices.** `P^s P^{s'} = P^{s+s'}` is additive, the vertices are multiplicative; the records live in the additive span. Write the relation complex `C_E` of framework §282 as a statement about the subgroup of the Pascal group generated by `P^{u_v}`; the kernel `(1 + X^h)` of the group ring is `P^{u}P^{−u} = I`, i.e. "a vertex and its antipode cancel", and this should give the Conway–Jones statement of the parallel session as a matrix identity.
3. **Total positivity as the no-accident certificate.** Characterise the sign strings `d` for which the Toeplitz matrix of `Π_v (1 + u_vX)^{d_v}` has all interior `2 × 2` minors nonzero on the window, in the real form (Chebyshev line) where the coefficients are real; the pair-free case is `d ∈ {−1, 0, 1}^h` and the question is which ternary strings keep the PF property of the unsigned row after the twist by the phases.
4. **The digit staircase of a window.** The valuation of each record is the lowest point of its staircase `(k, h·v₂(c_k))` (§1); a rank-one window needs the two rows' staircases to coincide up to a common shift at every layer. Draw the `g` staircases of a window as a surface over (layer, digit) and read the Lucas gap theorem, the force kernel (framework §313), and the degenerate digits (framework §319) as three features of that surface: the flat floor at digit zero on Lucas layers, the slope at digit one, and the plateaux where the two rows agree.
5. **The signed Sierpiński strip** with hue colouring for `N = 16, 32`: rows `(1 + X)^a(1 − X)^b` for all `(a, b)`, each coefficient coloured by its `2`-adic valuation and hatched by sign; the zero runs, the Descartes boundary `g = ℓ + 1`, and the bell of multiplicities are all visible on one page. This is the picture to draw when drawing is allowed.

The prize is not proved.
