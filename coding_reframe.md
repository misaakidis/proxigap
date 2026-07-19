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
μ_16/𝔽_97, μ_32/𝔽_97, μ_32/𝔽_193. So there is **no sign condensate**: roots of
unity are additively dissociated enough (near-annealed subgroup energy) that the
signed sum is annealed for *every* T, not just generic ones. Piece A of the
fold-descent decorrelation — the count of bad supports — is therefore vacuous;
only the **joint** decorrelation (Piece B) remains open.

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
