# The bilinear decorrelation is 2-power-forced

*2026-07-19. Discharges the obligation flagged by the MCA track: the fold-descent's
joint (bilinear) decorrelation — Piece B — is genuinely dependent on `s = 2^v`.
It is not merely "unproven off 2-power"; it is **false** off 2-power, via explicit
odd-prime-coset condensates. Hence any correct proof must invoke 2-power-ness, and
the factorization-blind tools (Halász, subgroup energy, additive dissociation)
cannot supply it — they would "prove" the false general-s statement.*

## The object

Piece B is the joint anticoncentration of the sign form and the folded form —
concretely, the signed sums of the parabola points `(r_j, r_j²)`:

  N₂(T; z₁,z₂) = #{ ε ∈ {±1}^T : Σ_{j∈T} ε_j r_j = z₁,  Σ_{j∈T} ε_j r_j² = z₂ },

annealed ≈ 2^{|T|}/p². Decorrelation = `max_{z₁,z₂} N₂ ≤ poly · 2^{|T|}/p²`.

## Lemma (odd-prime cosets are cheap joint vanishing sums)

**Let `q` be an odd prime dividing `s`, `ω` a primitive `q`-th root of unity in
`μ_s`, `a ∈ μ_s`, and `C = {aω^i : i=0,…,q−1}` the `μ_q`-coset. Then for every
`1 ≤ k ≤ q−1`,**

  **Σ_{i=0}^{q−1} (aω^i)^k = a^k Σ_i ω^{ki} = 0.**

*Proof.* `gcd(k,q)=1` since `1 ≤ k ≤ q−1` and `q` is prime, so `ω^k` is again a
primitive `q`-th root of unity, and the sum of all `q`-th roots of unity is 0. ∎

So a **single** `μ_q`-coset kills *all* of `p_1,…,p_w` simultaneously whenever
`w < q` — in particular `Σr = Σr² = 0`. It is a joint `E_w`-vanishing
configuration of weight `q`.

## Corollary — structural joint condensates exist iff `s` has an odd prime factor

- **Odd prime `q | s` (`q > w`):** the `μ_q`-coset is joint-vanishing, and its
  signed sums concentrate — a joint condensate. Verified
  (`experiments/bilinear_2power.py`): the `μ_3`-coset is exactly `(Σr,Σr²)=(0,0)`
  and its joint fiber is super-annealed by 42× / 1.3e3× / 2.4e3× / 3.4e2× for
  μ_12/𝔽_13, μ_24/𝔽_73, μ_48/𝔽_97, μ_36/𝔽_37. **Decorrelation fails.**
- **2-power `s`:** the only prime is 2, and `w ≥ 2`, so `q = 2 ≤ w`: the `μ_2`
  coset `{a,−a}` gives `Σ(±a)^k = a^k(1+(−1)^k)`, which vanishes only for *odd*
  `k` — it never kills `p_2`. So **no single coset is joint-vanishing.** The
  smallest joint-vanishing 2-power structure is a `μ_4`-coset
  `{a, ia, −a, −ia}`, but its members are `±`-pairs; in the sign layer (one
  representative per pair) it reduces to `{a, ia}`, whose signed sums
  `(ε₁a + ε₂ia,\; a²(ε₁ − ε₂))` take 4 distinct values over the 4 sign patterns —
  **no joint condensate.** (The 2-power scan shows only finite-size Poisson
  fluctuation, no structural spike.)

## Conclusion: Piece B is 2-power-forced

The joint decorrelation is **false** for any `s` with an odd prime factor `> w`
(explicit `μ_q`-coset condensates), and holds only for `s = 2^v`. Therefore:

1. **The obligation is discharged as genuine.** Just as the MCA track found for
   the sign condensate (Piece A: μ_24 → 16×, μ_48 → 256×), the bilinear
   decorrelation is 2-power-specific — not an artifact of incomplete search.
2. **Any correct proof must invoke `s = 2^v`.** Concretely, it must use the
   absence of odd-prime cosets `μ_q ⊂ μ_s` — equivalently, that the only vanishing
   sums are built from the `μ_{2^j}` tower, whose seeds are `±`-pairs broken by the
   sign layer.
3. **Factorization-blind tools cannot prove it.** Halász over 𝔽_p, subgroup
   additive energy, and additive-dissociation bounds depend only on `|μ_s|` and
   the energy exponent, not on the factorization of `s`. They would certify the
   *false* general-`s` decorrelation, so they cannot be the whole proof — the
   2-power input has to enter separately (via the fold tower / the structure of
   char-0 vanishing sums, Lam–Leung).

This mirrors and reinforces the Piece A obligation: both halves of the
fold-descent decorrelation are 2-power-forced by the same odd-prime-coset
mechanism, and the correct scope of the fold-descent is exactly `s = 2^v` — the
FRI-relevant domains. Independent of the MCA track; feeds the LIST challenge only.
