# Attack on Lemma M◦: non-extension of large edge-primes

*2026-07-26. Companion to `thmH_dist_obstruction.md`. Goal: prove that every odd
prime factor of `M_n^◦` is `< n²`.*

---

## 0. Reduction to non-extension

**Lemma M◦.** `P⁺(M_n^◦) < n²`.

A sufficient package:

1. **Non-extension at large primes.** If `A,B` are disjoint, `p ≥ n²`, `p ≡ 1 (mod n)`,
   and `p | G(A,B)`, then no `C` disjoint from `A ∪ B` satisfies
   `p | G(A,C)` and `p | G(B,C)`.
2. **Small unmatched primes.** Every prime dividing some disjoint `G_△` that is
   *not* of the form “same-embedding h≥3” is still `< n²` (empirically true; e.g.
   `17` at `n=32`).

Non-extension ⇒ no same-embedding `h ≥ 3` at `p ≥ n²` (take the three fibres as
`A,B,C`), which is exactly H_dist for `p ≡ 1 (mod n)`, `p ≥ n²`. The obstruction
then also forces every same-embedding prime of `M_n^◦` to be `< n²`. Remaining
mismatched-embedding primes of `M_n^◦` need a separate size bound (or a proof that
they cannot exist above `n²` either — measured: they do not).

**Measured support for (1).** At every tested window hot pair `(n,p)` with a distinct
`h=2` bucket `{A,B}`, the number of disjoint `C` with `p | G(A,C)` and `p | G(B,C)`
is `0`. At `n=64`, partners of `(0,1,2)` carrying any `q ≥ 4096` never complete a
mutually-disjoint triangle retaining `q` in `G_△`.

---

## 1. Same-embedding half of non-extension ≡ H_dist

WLOG `A,B` collide in the standard embedding of `μ_n ⊂ 𝔽_p` (absorb Gal-action into
exponent scaling). If `C` collides with both at the *same* embedding, then
`{A,B,C}` is an `h ≥ 3` bucket. So same-embedding non-extension **is** H_dist.

The new content is therefore:

- mismatched-embedding non-extension for disjoint `C` at `p ≥ n²`;
- a direct proof of H_dist (same-embedding), or an independent bound on
  mismatched primes in `M_n^◦`.

---

## 2. Why mismatched extension should fail when disjoint

For `p | G(A,C)` via a different embedding `σ_k` (`k ≠ 1` in `(ℤ/nℤ)*`), the scaled
pair `(kA, kC)` collides in the standard model. Disjointness of `{A,B,C}` is not
preserved under independent scalings of different edges: `kA` and `kB` need not
relate to the original collision of `(A,B)`.

Empirically, requiring *both* legs `AC` and `BC` to carry the same large `p` (each
via some embedding) forces the embeddings to align, reducing to same-embedding —
already ruled out by H_dist on the computer-assisted range, and the target of the
same-embedding half.

**Conjectural lemma (alignment).** For pairwise-disjoint `A,B,C` and
`p ≥ n²`, `p ≡ 1 (mod n)`,
```text
p | G(A,B), p | G(A,C), p | G(B,C)
```
implies there exists a single `k ∈ (ℤ/nℤ)*` such that `(kA,kB,kC)` share an
`(e₁,e₂)` in `𝔽_p`.

If alignment holds, non-extension reduces entirely to H_dist.

---

## 3. Direct attack on H_dist (same-embedding)

Given `p ≥ n²` and three pairwise-disjoint triples with the same `(e₁,e₂)`:

- `|U| = 9`, `P(φ) | X^n−1`, `deg = 9`.
- Area minor has `v_p(N(area)) ≥ 3` (`[MEASURED]`), often `odd(N(area)) = p^3`.
- Char-0: no such configuration (`CharZeroVacuity`).

Needed: a height/valuation inequality forcing `p < n²`, or a density argument
replacing Corvaja–Zannier’s `n^{2/3}` by `O(1)` on this cubic-pencil locus.

The Stepanov ceiling (`targetE_stepanov_ceiling.md`) blocks degree-only methods.
The open move is density-aware (`s²/p ≤ 1`).

---

## 4. Status

| claim | tag |
|---|---|
| unrestricted Lemma M | **[FALSE]** |
| Lemma M◦ | **[OPEN]** |
| non-extension of large edge-primes on disjoint triangles | **[MEASURED]**, proof open |
| alignment conjecture (mismatched ⇒ same embedding when disjoint) | **[OPEN]`** / **[MEASURED]`** favourably |
| H_dist for `p ≥ n²` | **[OPEN]** general; **[THM]** for `n ≤ 128` window |
