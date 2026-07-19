# An open problem: the ℓ∞ mass of power-sum fibers on a multiplicative subgroup

*A self-contained open problem in additive combinatorics / analytic number theory,
equivalent to the list-decodability of Reed–Solomon codes on a smooth domain above
the Johnson bound (Arnon–Boneh–Fenzi, "Open Problems in List Decoding and
Correlated Agreement", ePrint 2026/680), and to the soundness margin of FRI-based
STARK proofs. 2026-07-19.*

## The problem

Let `p` be prime and `μ_s ⊆ 𝔽_p^×` the multiplicative subgroup of order `s | p−1`.
For an integer `w ≥ 1` define the **truncated power-sum map** on `m`-element
subsets,

  `E_w : \binom{μ_s}{m} → 𝔽_p^w,  E_w(M) = \big(\textstyle\sum_{a∈M} a,\ \sum_{a∈M} a^2,\ …,\ \sum_{a∈M} a^w\big),`

and its fiber counts `X_z = \#E_w^{-1}(z)`. The average fiber is
`A = \binom{s}{m}/p^w`.

> **Conjecture (smooth-domain list bound).** For all `p, s | p−1, m ≤ s` and
> `1 ≤ w ≤ m`,
> `\displaystyle \max_{z∈𝔽_p^w} X_z \ \le\ (m\,s)^{O(1)}\cdot \max\!\big(1,\ A\big).`

Equivalently: *no low-moment pattern is achieved by more than polynomially many
`m`-subsets, beyond what a uniformly random map would give.*

The interesting and open regime is a **small subgroup with several constraints**:
`s ≈ √p`, `w ≥ 2`, and `m = Θ(s)` (equivalently code dimension `k = m − w = Θ(s)`);
and one may take `s = 2^v` (the FFT/FRI-native case), which is where the
application and the cleanest structure live. There `A` can be `≪ 1` (so the bound
asserts `poly(s)`) or `≫ 1`.

## Three equivalent faces

Let `ζ` be a primitive `s`-th root of unity in `𝔽_p`. The following count the same
`X_z`, up to explicit bijection.

1. **Vanishing sums of roots of unity.** By the symmetry `E_w(ζM) = (ζ^j z_j)_j`
   every fiber is a translate of `X_0`, and
   `X_0 = \#\{M ⊆ μ_s : |M|=m,\ \sum_{a∈M} a^j = 0\ (1 ≤ j ≤ w)\}` —
   the number of weight-`m` **simultaneous vanishing sums** of `s`-th roots of
   unity in `𝔽_p`.

2. **Reed–Solomon cosets.** With `H_{j,i} = ζ^{ij}` the `w×s` Vandermonde,
   `X_z = \#\{v∈\{0,1\}^s : \mathrm{wt}(v)=m,\ Hv=z\}` — the number of
   weight-`m` binary vectors in a fixed coset of the `[s,\,s−w,\,w+1]` MDS
   Reed–Solomon code `C = \ker H`. So `\max_z X_z` is the maximum, over cosets,
   of the number of constant-weight binary words.

3. **A subgroup-curve collision count.** The dominant term reduces to
   `\sum_{A} Y_A`, `Y_A = \#\{c : \prod_{a∈A}(x−a)=c \text{ splits into } w{+}1
   \text{ roots in } μ_s\}`, and `Y_A ≤ E(A)/(w(w+1))` where
   `E(A) = \#\{(x,y)∈μ_s^2 : \prod_A(x)=\prod_A(y)\}` is the number of
   `μ_s×μ_s`-points on a plane curve of degree `w+1`.

## What is known

- **Interior (`s > w√p`).** `\max_z X_z ≤ A + \binom{w√p + m − 1}{m}`, by Weil on
  the subgroup (`|\sum_{a∈μ_s} e_p(k·φ(a))| ≤ w√p` for a degree-`≤w` phase `φ`)
  plus the Newton identity. This is `poly·A` in the deep interior.
- **Average.** `X_z = X_{ζ⋆z}`; the generic fiber averages to exactly `A`.
- **The extremal configurations.** The over-represented (`X_z ≫ A`) fibers are the
  cosets of the prime subgroups `μ_d ⊆ μ_s` (`\prod_A = x^d − c`) — the classical
  Lam–Leung / (for `s = 2^v`) Sivek vanishing sums. They are **exactly countable
  and polynomial** in number. The conjecture is thus: *only these structured
  fibers are large.*
- **Second moment.** `\sum_z X_z^2` is `poly·A^2 p^w` (annealed), provable via a
  `w`-dimensional dual character sum whose main-dominance uses that
  `\int \log|1+2\cosθ|\,dθ = 0` (Mahler measure of `1+z+z^2` is 1) and Weil.
- **Bounded `w`.** For fixed degree `w+1`, `E(A) ≤ \mathrm{poly}(w)` follows from
  subgroup-points-on-a-curve bounds (García–Voloch; Corvaja–Zannier;
  Makarychev–Vyugin, `≪ D^3|H|^{2/3}`), settling the conjecture for bounded excess.

## Why it is hard

The difficulty is entirely the passage from the **second moment to the maximum**.
Cauchy–Schwarz gives only `\max_z X_z ≤ (\sum_z X_z^2)^{1/2}`, which loses a factor
`p^{w/2}`; and the higher moments `\sum_z X_z^{2r}` grow with `r` at the boundary
(the maximum is driven by the structured condensate, invisible to the second
moment). So the conjecture is a **rigidity / ℓ∞ statement** — "a large fiber forces
coset structure" — not an `L^2` estimate.

Every structural lever tried reduces to the multiplicative **fold** `x ↦ x^2`
(which underlies both the subgroup tower and FRI). But the fold is provably blind
to the open part: under `x ↦ x^2` a plane curve's degree *drops* only if it is
already a polynomial in `x^2, y^2`, i.e. **fold-invariant** — which is exactly the
condensate locus (`\prod_A = f(x^2)`). The fold reduces the degree precisely on the
configurations that are already counted, and gives no leverage on the generic
("gas") configurations that carry the conjecture. A degree-reducing descent of
subgroup-restricted curve counts under squaring — the one tool that would close the
`w = Θ(s)` case — is absent from the literature (Weil descent, Frobenius/trace-zero
towers, Garcia–Stichtenoth Kummer towers, and Corvaja–Zannier all optimize a
different morphism), and faces this algebraic obstruction.

## Entry points

- **Prove `E(A) ≤ C(w)` for a *fixed generic* `A` at `s ≈ √p`** by a two-variable
  Stepanov argument, identifying precisely the degenerate locus (`\prod_A = x^{w+1}
  − c`) that must be excluded. This settles bounded `w` cleanly and isolates the
  condensate.
- **Count the accidental (characteristic-`p`) vanishing sums** — those that vanish
  mod `p` but not over `ℚ` — and show they are annealed after removing the
  Lam–Leung/Sivek structural family. This is face (1) of the problem.
- **Bounded-height Reed–Solomon codewords.** Bound `|C ∩ \{−1,0,1\}^s|` *by weight*
  (face (2)): the maximum number of weight-`m` ternary vectors in a coset. Even the
  unweighted count `|C ∩ \{−1,0,1\}^s| ∼ 3^s/p^w` is provable by the dual character
  sum; the weight-resolved maximum is the open piece.

## Scope

The Johnson bound is proved unconditionally, so this problem is *not* about the
soundness of currently deployed proximity tests; it is the barrier to pushing
Reed–Solomon list decoding — and hence FRI/STIR/WHIR rate — from the Johnson bound
up to capacity on a worst-case smooth domain. A positive answer would resolve the
list-decoding challenge of ePrint 2026/680 for smooth domains; a
counterexample (a genuinely accidental, non-coset family of `n^{Ω(1)}` vanishing
sums) would refute it and locate the true list-decoding radius.
