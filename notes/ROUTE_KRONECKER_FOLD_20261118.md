# The degree folds by a maximum

*2026-11-18. Harness `experiments/o026zzx_kronecker_fold.py` (PASS, about fifteen seconds).*

For a rational function `f = P/Q` set `deg f = deg P − deg Q`, with `deg 0 = −∞`. The fold is the unique splitting `f(x) = f_e(x^2) + x f_o(x^2)`.

`[P]` Over a field of characteristic zero, every rational `f` satisfies

```
deg f = max(2 deg f_e, 2 deg f_o + 1).
```

Proof. Write `P = P_e(x^2) + x P_o(x^2)` and `Q = Q_e(x^2) + x Q_o(x^2)`. Then `Q(x) Q(−x) = D(x^2)` and `P(x) Q(−x) = A(x^2) + x B(x^2)`, where

```
D = Q_e^2 − y Q_o^2,
A = P_e Q_e − y P_o Q_o,
B = P_o Q_e − P_e Q_o,
```

and `f_e = A/D`, `f_o = B/D`. The summand `Q_e^2` of `D` has degree `2 deg Q_e` and leading coefficient a square; `−y Q_o^2` has degree `2 deg Q_o + 1` and leading coefficient the negative of a square. Each of those is nonzero whenever the summand is present, and the two degrees have opposite parity, so

```
deg D = max(2 deg Q_e, 2 deg Q_o + 1) = deg Q.
```

The same parity applied to `A(x^2) + x B(x^2)` gives `deg P + deg Q = max(2 deg A, 2 deg B + 1)`, the left side being `−∞` when `P = 0`. Cancelling a common factor subtracts one integer from the numerator degree and from the denominator degree, so `deg f_e = deg A − deg D` and `deg f_o = deg B − deg D`, with `−∞ − n = −∞`. Therefore

```
max(2 deg f_e, 2 deg f_o + 1) = deg P + deg Q − 2 deg Q = deg f.
```

`[T]` Read as polynomials, the two sequences of the length-2 rank-sum counterexample satisfy the identity. The zero polynomial has degree `−∞`. For `1 + x` both sectors are the constant `1`, of degree `0`, and `max(0, 1) = 1`. The harness checks every numerator and denominator with coefficients in `{−1, 0, 1}` and degree at most `4` (`58806` pairs), and every pair with coefficients in `{−2, −1, 0, 1, 2}` and degree at most `2` (`15500` pairs). On the `6480` pairs of degree at most `3` with coefficients in `{−1, 0, 1}`, the degrees after cancelling `A/D` and `B/D` agree with these differences.

`[X]` The Hankel rank of the coefficient sequence is a different integer from this degree, so the maximum does not carry a rank defect onto the sector of larger degree. The coefficients of `1 + x` are `1, 1, 0, 0, …`. The matrix

```
| 1  1 |
| 1  0 |
```

has determinant `−1`, and the Hankel rank is `2`, while the degree is `1` and both sector degrees are `0`. For `1/(1 − x) = Σ x^n` the degree is `−1` and the Hankel matrix has every entry `1`, so its rank is `1`. The denominator degrees of this series and of its two sectors `1/(1 − y)` are `1, 1, 1`, and `max(2, 3) = 3`. Section 42 counts the values of one challenge ratio on the invariant supports. The degree identity does not supply that count. The structured claim does not follow. The prize is not proved.

## Denominators

For `f = P/Q` in lowest terms with `deg P < deg Q`, the Hankel rank of the series at infinity is `deg Q`. The sector functions are `f_e = A/D` and `f_o = B/D`.

`[P]` For every nonzero polynomial `Q`,

```
deg(Q_e^2 − y Q_o^2) = deg Q.
```

This is the identity `deg D = deg Q` above. The degrees `2 deg Q_e` and `2 deg Q_o + 1` have opposite parity, and each leading coefficient that occurs is a square or the negative of a square, so the two summands of `D` do not cancel.

`[X]` The reduced denominator of each sector need not have degree `deg Q − deg gcd(A, B, D)`. For

```
f = (1 + 2x) / (x + x^2),
```

`deg Q = 2`, `D = y^2 − y`, `A = −y`, `B = 2y − 1`, and `gcd(A, B, D) = 1`. The reduced denominator of `A/D` is `y − 1`, of degree `1`. The reduced denominator of `B/D` is `D`, of degree `2`. The factor `y` divides `A` and `D` and does not divide `B`. Thus `gcd(A, B, D) = 1` while one sector denominator has degree strictly less than `deg Q`. A drop in that degree is not the appearance of a common factor of `A`, `B`, and `D`. The passage from a rank drop to the challenge count in section 42 is not this polynomial condition. The prize is not proved.

## The cancelled factor

`[P]` For `f = P/Q` in lowest terms, the reduced denominator of `A/D` has degree `deg Q − deg gcd(A, D)`, and the reduced denominator of `B/D` has degree `deg Q − deg gcd(B, D)`. Indeed `deg D = deg Q`, and reducing a fraction cancels exactly the gcd of its numerator and its denominator. For a strictly proper series this degree is the Hankel rank of that sector. The zero numerator has gcd equal to `D` and reduced denominator `1`, of degree `0`. The harness checks the equality on every pair of degree at most `3` with coefficients in `{−1, 0, 1}` (`6480` pairs).

`[X]` An irreducible factor of `gcd(A, D)` need not be linear. For

```
f = 1 / (x^4 − 2),
```

`Q_o = 0`, `D = (y^2 − 2)^2`, `A = y^2 − 2`, and `gcd(A, D) = y^2 − 2`. This polynomial has degree `2`. By the rational-root theorem its only possible rational roots are `±1, ±2`, and none is a root, so it is irreducible over `Q`. It is not of the form `y − c`. The cancelled factor is not a challenge. The poles of `x^4 − 2` are not in `μ_N`. The prize is not proved.

## Locators

`[P]` Let `N = 2^n` and let `Q = ∏_{α ∈ T} (x − α)` for a subset `T` of `μ_N`. For every numerator,

```
D(y) = (−1)^{|T|} ∏_{α ∈ T} (y − α^2)
```

in `Q(ζ_N)[y]`. Each square `α^2` lies in `Q(ζ_N)`, so this product is a product of linear factors. Both `gcd(A, D)` and `gcd(B, D)` divide `D`, and therefore every irreducible factor of either is `y − α^2` for some `α ∈ T`. The root `α^2` is the image of the error point `α` under the fold `x ↦ x^2`. A cancelled factor has no root outside the folded error support.

`[T]` At `N = 8`, for `T = {1, −1, i}` and numerator `1`,

```
D = −(y − 1)^2 (y + 1),    gcd(A, D) = gcd(B, D) = y − 1,
```

up to units of `Q(i)`. The cancelled root `1` is `1^2 = (−1)^2`. The folded error `i^2 = −1` does not divide either gcd. The same product formula for `D` holds for every nonempty subset of `μ_8`.

For a strictly proper series in lowest terms, the Hankel ranks of the two sectors are `|T| − deg gcd(A, D)` and `|T| − deg gcd(B, D)`. The degree that drops is a sum of multiplicities of roots `α^2`, so the support of the rank drop is a subset of the folded error support. That containment is the input the sector count in section 42 uses. Equidistribution modulo `p` is not used. The prize is not proved.

## One key equation

`[X]` The norm of one key-equation window is not the key equation of the folded locator. Let `Λ = ∏_{α ∈ T} (x − α)` and let `(Λ ⋆ s)_j = Σ_i λ_i s_{j+i}` for `j < w − |T|`. The generating polynomial is `G(x) = Σ_j (Λ ⋆ s)_j x^j`, and its norm is `G(x) G(−x)`, a polynomial in `y = x^2`. The folded syndromes are the even and the odd subsequences, and the folded locator is `∏ (y − α^2)`.

The smallest support is `T = {1} ⊂ μ_2`, with `Λ = x − 1`. The syndrome of the word that is `1` at `−1` and `0` at `1` is `s_j = (−1)^j`. At length `2` the window is the constant `−2` and the norm is `4`. The folded syndromes are `(1)` and `(−1)`, each shorter than the folded locator `y − 1`, so both folded windows are empty and the folded polynomial is `0`. At length `4` the same word has

```
G = −2 + 2x − 2x^2,    G(x) G(−x) = 4 + 4y + 4y^2,
```

while both folded windows are the zero sequence of length `1`. The norm does not descend to the folded key equation. The prize is not proved.

## The wrap

`[X]` There is no polynomial `R` for which the length-4 window is a cyclic product. The proposed identity is

```
G(x) = Λ(x) E(x) + (x^N − 1) R(x).
```

Here `N = 2`, `Λ = x − 1`, and `G = −2 + 2x − 2x^2`. Both `Λ` and `x^2 − 1` vanish at `x = 1`, so the right-hand side vanishes at `x = 1` for every polynomial `E` and every polynomial `R`. The left-hand side is `G(1) = −2`. The congruence does not hold, and there is no wrap term whose norm is `4(1 + y + y^2)`. The folded windows are zero for a separate reason: each folded syndrome is constant of length `2`, and `y − 1` kills a constant sequence. The prize is not proved.

## A zero window

`[P]` Let `Λ = ∏_{α ∈ T} (x − α)` for `T ⊂ μ_N`, and let `s` be a sequence of length `N`. If the cyclic convolution `(Λ ⋆ s)_j = Σ_i λ_i s_{(j+i) mod N}` is the zero sequence, then `M(y) = ∏_{α ∈ T} (y − α^2)` annihilates both folded syndromes. The sequences `j ↦ β^j`, for `β ∈ μ_N`, are eigenvectors of the convolution, with eigenvalue `Λ(β)`. The kernel is the span of those with `β ∈ T`. For such a `β` the even subsample is `k ↦ (β^2)^k` and the odd subsample is `k ↦ β (β^2)^k`. Both are eigenvectors of convolution by `M` on sequences of length `N/2`, with eigenvalue `M(β^2) = 0`.

`[T]` The point mass at `1` on `μ_2` is the sequence `(1, 1)`. Its cyclic window under `x − 1` is zero, and both folded sequences are `(1)`, which `y − 1` kills. The same holds for every point mass on every nonempty subset of `μ_8`, and for the sum of the point masses in that subset (`1024` masses).

This is descent of a genuine key-equation zero for one support; a sum of two supports is still open. Equidistribution modulo `p` is not used. The prize is not proved.

## One challenge

`[P]` Let `a` and `b` be sequences of length `N`, and let `z` be the unique scalar with `Λ ⋆ (a + zb) = 0`. Then the same `z` satisfies

```
M ⋆ (a_e + z b_e) = 0,    M ⋆ (a_o + z b_o) = 0,
```

where `M(y) = ∏_{α ∈ T} (y − α^2)` and the subscripts are the even and odd subsamples. Indeed `a + zb` lies in the kernel of `Λ`, so the zero-window descent applies to it. If either folded pencil determines a unique challenge, that challenge equals `z`. A sum of two characters is one element of that kernel and is already covered.

`[T]` At `N = 4` with `T = {1}`, the sequences `a = (−4, 1, −9, −14)` and `b = (1, 0, 2, 3)` have upstairs challenge `5`, and both parities of `y − 1` give `5`. With `T = {1, −1}`, the sequences `a = (0, −1, 3, −4)` and `b = (1, 0, 0, 1)` have challenge `3` upstairs and on both parities.

Several locators, each with its own `z`, are still open. Equidistribution modulo `p` is not used. The prize is not proved.

## Two challenges

`[P]` Let `Λ` and `Γ` be locators with unique challenges `z_Λ` and `z_Γ` on one pencil `(a, b)`, and let `M` and `H` be the folded locators `∏(y − α²)` and `∏(y − γ²)`. The one-challenge identity puts `z_Λ` into both parity equations of `M` and `z_Γ` into both parity equations of `H`. Whenever a parity of `M` determines a unique challenge, that challenge is `z_Λ`, and likewise for `H` and `z_Γ`. If the folded image of `b` is zero, the denominator of the ratio vanishes and that upstairs value is absent from the set of unique folded challenges. The unordered pair of the unique folded challenges is `{z_Λ, z_Γ}` with those absent values removed. The number of distinct challenges that survive the fold is the number one level down.

This identifies the set of challenges, not each locator with its own fold.

`[T]` At `N = 4`, `Λ = x − 1` and `Γ = x² + 1`, with `a = (1, 0, −1, 0)` and `b = (0, 1, 2, 1)`, the challenges are `1` and `0`. The folded locator `y − 1` gives `1` on the even subsample, and its odd denominator vanishes. The folded locator `(y + 1)²` gives `0` on both parities. On the same domain, `Λ = x − 1` and `Γ = x + 1` with `a = (1, −7/3, 1, −7/3)` and `b = (0, 2/3, 0, 2/3)` have challenges `5` and `2`, and both parities of `y − 1` have vanishing denominator.

Equidistribution modulo `p` is not used. The prize is not proved.

## The common vanishing

`[X]` The even and odd parts of the locator pairing are `A_e = Σ_r λ_{2r} s_{2r}` and `A_o = Σ_r λ_{2r+1} s_{2r+1}`, the two sector pairings of section 66. Their sum is the zero-shift `(Λ ⋆ s)_0`. Vanishing of both sums does not force the columns to vanish. At `N = 4` with `Λ = x − 1`, the syndrome `a = (1, 1, 0, 0)` has `A_e = −1` and `A_o = 1`, so the sectors cancel, while `Λ ⋆ a = (0, −1, 0, 1)`. The syndrome `b = (1, 1, 1, 0)` has the same pairings, while `Λ ⋆ b = (0, 0, −1, 1)`. Neither column is zero, so the common vanishing is not a vertex. At `N = 2` both locators have the two column entries equal up to sign, and this is the smallest domain. The prize is not proved.
