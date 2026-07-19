# The list kernel as a Reed–Solomon coset weight distribution

*2026-07-19. A reformulation that puts the whole list kernel in native coding
language, unifying the divisor / Dickson / fold threads and reproducing
collision-separation for free. The reframe is exact; the residual is a
±1-restricted RS weight enumerator. Honest: this reorganizes and unifies, and
gives a classical toolbox (MacWilliams / MDS / coset weight distributions); the
binary restriction remains the crux.*

## The reformulation

Write a subset M ⊆ {0,…,s−1} as its 0/1 indicator `1_M`. With ζ a primitive
s-th root of unity in 𝔽_p, the power sums are the values of the indicator
polynomial at powers of ζ:

  p_j(M) = Σ_{i∈M} ζ^{ij} = (H·1_M)_j,   H_{j,i} = ζ^{ij}  (j = 1…w).

So `H` is the `w × s` **Vandermonde check matrix**, `C = ker H` is the
`[s, s−w, w+1]` **Reed–Solomon / narrow-sense BCH code** over 𝔽_p (MDS), and

  **X_z = #{ weight-m binary vectors with syndrome z }**,
  **Λ_max = the maximum, over cosets, of the number of weight-m binary vectors.**

The list challenge is the **uniformity of the constant-weight-binary syndrome
distribution** of a Reed–Solomon code — a classical coset-weight-distribution
question.

## What the coding view gives for free (`experiments/coding_reframe.py`)

- **MDS ⇒ small weight is injective.** Any `w` columns of `H` are independent
  (Vandermonde/MDS), so for `m ≤ w` distinct weight-m vectors have distinct
  syndromes: **Λ_max = 1**. Verified (μ_16, w=2: m=2 → Λ_max=1; w=3: m=3 → 1).
- **Collision-separation = minimum distance.** Two weight-m binary vectors with
  the same syndrome differ by a codeword of `C` supported on their symmetric
  difference; `d(C) = w+1`, so **|M △ M′| ≥ w+1** — our collision-separation
  lemma, now a one-line consequence of the BCH bound. Verified (min |M△M′| = 6
  ≥ 3 for w=2; = 8 ≥ 4 for w=3).
- **The MDS weight enumerator is the annealed backbone.** `C` is MDS, so its
  weight distribution is known in closed form; `A_{w+1} = C(s,w+1)(p−1)` counts
  the minimum-weight codewords — the collision skeleton.

## The residual is a ±1-restricted weight enumerator

A syndrome collision between two *binary* vectors is a codeword whose non-zeros
are `+1` (on M∖M′) and `−1` (on M′∖M). So **only codewords with entries in
{−1, 0, +1} count** — the moment ladder is the **±1-restricted (bounded-height)
weight enumerator of the RS code**, `|C ∩ {−1,0,1}^s|` by weight, not the full
𝔽_p enumerator. This is the same binary-vs-𝔽_p restriction that has been the
crux throughout, now phrased as "how many Reed–Solomon codewords live in the
±1 cube" — a specific, well-posed object (codewords of small height; RS ∩ box).
Lit sweep #12 targets it.

## Bonus: the sign condensate is empirically vacuous (Piece A resolved)

Separately, scanning **all** supports T ⊆ μ_s (2-power domains) for the sign
layer `N(T,z) = #{ε∈{±1}^T : Σ ε_j r_j = z}` in the annealed regime
(`2^{|T|} ≥ p`): `max_z N(T,z) / (2^{|T|}/p)` stays **O(1)** (1.6–6.0, worst at
the smallest annealed |T|, shrinking with |T|) for **every** support — μ_16/𝔽_17,
μ_16/𝔽_97, μ_32/𝔽_97, μ_32/𝔽_193 (and to s=128, MCA-track cross-check). So for
**2-power s** there is no sign condensate. **Caveat (2-power-specific):** this is
*not* a general subgroup fact — non-2-power orders have z=0 sign condensates
(μ_24 → 16×, μ_48 → 256×). The dissociation uses the absence of odd-prime cosets
in μ_{2^v}, so any proof of it must invoke `s = 2^v`; the Halász + subgroup-energy
argument is factorization-blind and would wrongly "close" the non-2-power cases
too. Piece A vanishes only in the (correct) 2-power scope, and its proof carries
a 2-power-ness obligation. Only the **joint** decorrelation (Piece B) remains
open regardless.

## Working the Pless/MacWilliams moments (`experiments/macwilliams_moment.py`)

The second moment, derived in coding language and verified exact:

  **Σ_z X_z² = C(s,m) + Σ_{d≥w+1} C(s−2d, m−d)·P_d,   P_d = #{balanced ±1
  codewords of C of weight 2d}** (= our G_d).

This *is* the gas-pair factorization, and collision-separation becomes a distance
fact: the ±1 codewords avoid every weight below 2(w+1) (strictly stronger than
the general min distance w+1). Direct second moment = the factorization to the
integer in every case (5406, 1106, 222712 — verified).

**But MacWilliams/MDS does not bound P_d.** The MDS weight enumerator gives the
*full* 𝔽_p-valued count A_{2d} = C(s,2d)Σ_j(−1)^j C(2d,j)(p^{2d−w−j}−1) in closed
form — but

  **A_{2d}/P_d ≍ p^{2d−w}/2^{2d}** (measured 10⁵–10¹¹, growing with d),

because A_{2d} counts all 𝔽_p codewords of that weight while P_d counts only the
±1 ones. (Exponent corrected per lit-sweep-#12 validation: the MDS leading term
is `A_{2d} ≍ C(s,2d)·p^{2d−w}`, not `p^{2d−w−1}` — off by a factor p; the
exponential-lossiness conclusion is unchanged.) The alphabet-uniform machinery is **exponentially lossy** for the binary
restriction. So Pless/MacWilliams reproduces the factorization and the annealed
backbone elegantly, and gives the collision skeleton for free — but it does
**not** break the wall. The residual is exactly `P_d = |C ∩ {−1,0,1}^s|` by
weight (RS codewords in the ±1 cube), whose *annealed* value C(s,2d)C(2d,d)/p^w
being achieved is the same open equidistribution, now for bounded-height RS
codewords. That object — not the full weight enumerator — is where a Stepanov /
bounded-height-codeword argument would have to bite (sweep #12).

## Status

- Reformulation Λ_max = RS coset weight-m distribution: **[THEOREM, elementary]**.
- Collision-separation = min distance w+1; m ≤ w ⇒ Λ_max = 1: **[THEOREM]**
  (MDS), verified.
- Residual = ±1-restricted RS weight enumerator: **[reframed, open]** — the same
  binary restriction, now with the MacWilliams/MDS/coset-weight toolbox and a
  concrete "codewords in the ±1 cube" target (sweep #12).
- Sign condensate vacuous (fold-descent Piece A): **[verified empirically]**;
  the fold-descent's only remaining open piece is the joint decorrelation (B).

Unifies the divisor, Dickson, and fold threads under one classical object.
Independent of the MCA track; feeds the LIST challenge only.
