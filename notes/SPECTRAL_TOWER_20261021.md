# THE SPECTRAL TOWER: FIELD AND TOWER IN ONE OBJECT (2026-10-21)

Discussion note, parametric in `(N, p, h, j)` and hence in `(N, ρ, δ, b)`. Companion to `notes/FOLD_UNFOLD_TOWER_20261021.md`,
which works in **set space** (which `t`-sets are bad). This note works in the Fourier dual, **direction space** (which linear
combinations of the window conditions a set satisfies), because that is the only place where the field prime and the 2-adic
tower act on the same object. Status tags as in the round note. Harness `experiments/o026wl_spectral_tower.py` checks every
identity below exactly at `N = 16` (every direction, every subset, three primes and windows).

**The claim of the note.** There is one object, the grand partition function over window directions, on which the tower acts by
polyphase decimation of the direction and the field acts through the additive character. Four exact laws follow. The fold
recursion, the alphabet law and the Fourier barrier of the fold note are its first three laws; Conjecture B is the first moment
of the fourth. The merged conjecture is a decorrelation statement across the directions that are not fold-invariant, and it
descends exactly along the tower, one level at a time, with the odd-frequency directions as the per-level input.

---

## 1. The object `[P]`

Fix `N = 2^n`, a prime `p ≡ 1 mod N`, `ψ(a) = e^{2πi a/p}` on `F_p`, and a window length `h`. By the tube reduction (fold note §1½)
every line is controlled, up to `poly(N)`, by the line-free count
> `bad_j(h) = #{A ⊂ μ_N : |A| = j, p_1(A) = ⋯ = p_h(A) = 0 in F_p}`, `p_m(A) = Σ_{x∈A} x^m`,
the number of `j`-subsets whose indicator has a Fourier gap at frequencies `1..h` over `F_p`.

A **direction** is `ξ ∈ F_p^h`; its **window polynomial** is `f_ξ(x) = Σ_{m≤h} ξ_m x^m`, a codeword of the window code `RS_{h+1}` on
`μ_N` with zero constant term; for a set, `f_ξ(A) = Σ_{x∈A} f_ξ(x) = ξ·P(A)` with `P(A) = (p_1(A), …, p_h(A))` the **window vector**
(the DFT of `1_A` on the window). The object is
> **`Z(ξ; Y) = Π_{x∈μ_N} (1 + Y·ψ(f_ξ(x)))`**, `Z_j(ξ) = [Y^j] Z(ξ; Y) = Σ_{|A|=j} ψ(f_ξ(A))`.
`Z(0; Y) = (1 + Y)^N`, `Z_j(0) = C(N, j)`. The fugacity `Y` handles distinctness of the points exactly: no sieve is needed.

**Law 1 (count).** `bad_j(h) = p^{−h} Σ_{ξ∈F_p^h} Z_j(ξ)`. Orthogonality of `ψ`. The main term `ξ = 0` is the random rate
`C(N, j) p^{−h}`; everything else is the sum over nonzero directions.

**Symmetries.** Rotation `x ↦ ζx` sends `ξ_m ↦ ζ^m ξ_m` and fixes `Z`: `Z` lives on `F_p^h / μ_N` (the torus action, the orbit
units of the counts). Scaling `ξ ↦ cξ`, `c ∈ F_p^×`, acts as the Galois element `σ_c` of `Q(ζ_p)`: `Z_j(cξ) = σ_c Z_j(ξ)`.

---

## 2. Law 2: the shell law, the tower on directions `[P]`

Let `V_v = {ξ : ξ_m = 0 unless 2^v | m}` be the directions supported on the frequency shell of 2-adic valuation `≥ v`,
`F_p^h = V_0 ⊃ V_1 ⊃ ⋯ ⊃ {0}`. For `ξ ∈ V_v`, `f_ξ = f_{ξ↓} ∘ π^v` with `ξ↓ ∈ F_p^{⌊h/2^v⌋}` the coefficients re-indexed by `m/2^v`, so
> **`Z_N(ξ; Y) = Z_{N/2^v}(ξ↓; Y)^{2^v}`** for `ξ ∈ V_v`.

Consequences.
- *Fold recursion.* `F_p^h = {0} ⊔ ⨆_v (V_v ∖ V_{v+1})` turns Law 1 into an exact decomposition of `bad_j(h)` by fold depth of the
  direction. Summing over `V_v` alone gives `p^{h_v}·#{A : Σ_y m_A(y) y^k = 0, k ≤ h_v}` with `m_A` the `μ_{2^v}`-multiplicity function of
  `A` and `h_v = ⌊h/2^v⌋`: the multiplicity problem at level `N/2^v`, which is §215/§216 of the round note in direction space.
- *Structured sets are the blind sets.* If `A` is `μ_{M}`-closed, `M = 2^v`, then `f_ξ(A) = M·f_{ξ_v↓}(Ā)` depends only on the component
  `ξ_v` of `ξ` in `V_v`. The character `ξ ↦ ψ(f_ξ(A))` factors through the projection onto `h_v` coordinates, so the set is bad with
  probability `p^{−h_v}` instead of `p^{−h}`: it is blind to the `h − h_v` directions outside the shell. The structured law of the fold
  note (`log L = b_G h_G / g`) is the statement that blindness is bought by closure, at the alphabet cost `h_G`. Harness claim 5 checks
  that the `μ_4`-closed bad sets are exactly the bad sets of the window `⌊h/4⌋` at level `N/4`.
- *What B says here.* B is the statement that no set is accidentally blind: a set that is not `μ_{2^v}`-closed sees every direction
  outside `V_v` at the random rate.

---

## 3. Law 3: the butterfly, the field inside one fold `[P]`

Write `f_ξ = f_e(x²) + x f_o(x²)` (polyphase). For `y ∈ μ_{N/2}` let `F(y) = f_e(y)` and `u(y) = x f_o(x²)` at either root `x² = y`
(the two roots give `±u`). Pairing the two points of each diameter,
> **`Z(ξ; Y) = Π_{y∈μ_{N/2}} ( 1 + 2 cos(2π u(y)/p)·ψ(F(y))·Y + ψ(F(y))²·Y² )`.**

The odd part of the direction enters only through the real weights `2 cos(2π u(y)/p) ∈ [−2, 2]` on the middle coefficient of each
diameter; the even part enters through the phases `ψ(F(y))` and is the direction `ξ↓` one level down.

**Odd content.** `κ(ξ) = 1 − N^{−1} Σ_{x∈μ_N} |cos(2π g_o(x)/p)|`, `g_o(x) = x f_o(x²)` the odd part of `f_ξ`. Since `p` is odd,
`|cos(2πu/p)| = 1` iff `u = 0`, and an odd polynomial of degree `< N` vanishing on `μ_N` is zero, so
> `κ(ξ) = 0 ⟺ ξ ∈ V_1`; every direction with an odd frequency has positive odd content.

**Bound.** Cauchy on `|Y| = r` and Jensen on the concave function `c ↦ log(1 + 2rc + r²)` give
> `|Z_j(ξ)| ≤ B_j(κ(ξ))`, `B_j(κ) = min_{r>0} r^{−j} (1 + 2r(1 − κ) + r²)^{N/2}`,
with `B_j(0) ≈ C(N, j)` and `B_j(1) ≈ C(N/2, j/2) ≈ √C(N, j)`. This is the Fourier barrier of the fold note (§4¾) with the first
power sum `|η|/N` replaced by the sharper `1 − κ`.

**Readings.**
- *The field interpolates the alphabets.* At `cos = ±1` a diameter contributes `(1 ± ψY)²`, the free alphabet; at `cos = 0` it
  contributes `1 + ψ²Y²`: both points or neither, the silent diameter of the alphabet law. The merged coefficients of the structured
  families (`1 + 2Y`, `1 + Y + Y²`) are the limiting shapes; the field prime realises every intermediate weight through the values of
  the odd part modulo `p`.
- *One fold is the whole termwise saving.* `B_j(1)` is the folded binomial. A generic direction has `|Z_j(ξ)| ≈ √C(N, j)` (random
  phases), so no termwise bound, iterated or not, can go below the square root; what B needs is cancellation across directions, Law 4.
- *The odd sector is the Chebyshev line.* For a purely odd direction (`f_e = 0`) the partition function is real,
  `Z(ξ; e^{iφ}) = 2^{N/2} e^{iNφ/2} Π_y (cos φ + cos θ_y)`, `θ_y = 2π u(y)/p`, and `Z_j(ξ)` is the circle average of
  `e^{i(N/2−j)φ} Π_y (cos φ + cos θ_y)`. This is the object of the 2-adic lanes (Pell coordinates, fold trace, Chebyshev line) with the
  angles `2πk/N` of the roots of unity replaced by the field angles `2πu/p`, `u` the values of an odd window polynomial on `μ_N`
  modulo `p`. The merge is literal: same product, angles from the field.

---

## 4. Law 4: the trace law, B as a first moment over directions `[P]` identity, `[D]` reach

Group the nonzero directions into projective classes `[ξ]`, `(p^h − 1)/(p − 1)` of them. By the Galois action,
> `Σ_{c≠0} Z_j(cξ) = Tr_{Q(ζ_p)/Q} Z_j(ξ) = p·E_j(ξ)`, `E_j(ξ) = #{A : |A| = j, f_ξ(A) = 0} − C(N, j)/p`,
the error of the **single-condition count** in direction `ξ`. Hence
> **`bad_j(h) = C(N, j) p^{−h} + p^{1−h} Σ_{[ξ]} E_j(ξ)`**, and B reads `Σ_{[ξ]} E_j(ξ) ≤ 2^{o(N)}·C(N, j)/p` plus the structured part.

**Second moment, exact.** `Σ_{ξ≠0} E_j(ξ)² = p^{h−2} [ (p−1)²·bad_j² + (p−1)·Σ_{classes} n² ] − (p−1)² C(N,j)²/p²`, where `n` runs over the
sizes of the projective classes of nonzero window vectors `P(A)`: the variance over directions is the **projective collision count** of
window vectors. For window vectors in general position it is `≈ p^{h−1} C (1 + C/p^h)`, i.e. `E_j² ≈ C/p` on average, the Poisson value.
The `k`-th moment counts `k`-tuples of sets with linearly dependent window vectors: the moments over directions are the configurations
of `k` sets of the fold note (2 7/8), one for each `k`.

**Reach of the second moment `[D]`.** Cauchy–Schwarz over the `p^{h−1}` directions gives `|Σ_{[ξ]} E_j| ≤ p^{h−3/2} √C`, against the
requirement `C/p`: it certifies B iff `p^{2h−1} ≤ C(N, j)`, i.e. for `h` up to **half** the counting-threshold margin. This is the
Johnson phenomenon in direction space: the pairwise argument reaches the square root and stops. B at the threshold is the statement
that the single-condition errors of the non-fold directions cancel to first order beyond what their second moment implies.

---

## 5. The merged conjecture and its descent `[C]` + `[P]`

**(B_spec at level `N`, window `h`).** For every `j`,
> `Σ_{[ξ] ∉ V_1} E_j(ξ) ≤ 2^{o(N)}·C(N, j)/p`:
the directions with positive odd content are decorrelated to first order.

**Descent `[P]`.** By Law 2 the directions in `V_1` are the level-`N/2` problem (with multiplicities), so
> `bad_N(h) = p^{h_1 − h}·bad^{mult}_{N/2}(h_1) + p^{−h} Σ_{ξ∉V_1} Z_j(ξ)`,
and B at `(N, h)` follows from B at `(N/2, h_1)` for the multiplicity problem together with B_spec at `(N, h)`. Iterated, B at the
singularity is B_spec at every level down to the horizon, each level asking only about its own odd directions. This is the honest
residual of the fold note's §3.1 in direction space: the fold moves nothing, but it **separates** the directions by the level at which
their odd content first appears, and the field acts at each level through the cosine weights of that level alone.

**What is proved and what is not.** Laws 1–4 are exact and checked. B_spec is Conjecture B; the second moment over directions is exact
and insufficient by exactly a square root; the symmetries of §1 (torus, Galois, fold) are the only exact correlations among directions
that this note knows, and B_spec says they are the only ones to first order.

---

## 5½. The odd sector is the sign sector `[P]`

**Decomposition.** For `A ⊂ μ_N` let `m_A : μ_{N/2} → {0, 1, 2}` be its multiplicity function on the diameters, `S = {m_A = 1}` the
singletons (`s = |S|`), `D = {m_A = 2}` the doubles (`d = |D|`, `j = s + 2d`), and `T = A ∩ π^{−1}(S)` the pair-free part, which is a
choice of one root `s_y x_y` (`s_y = ±1`) over each `y ∈ S`. Then, for `k` even, `p_k(A) = Σ_y m_A(y) y^{k/2}`; for `k` odd the doubles
cancel and `p_k(A) = p_k(T) = Σ_{y∈S} s_y x_y^k`. Hence
> **`A` is bad ⟺ (even) `Σ_y m_A(y) y^i = 0` for `i ≤ h_e = ⌊h/2⌋` and (odd) `Σ_{y∈S} s_y x_y^k = 0` for odd `k ≤ h`.**
The even conditions see only the multiplicity function; the odd conditions see only the signs. Law 2 is the even half; the odd half
is a **signed sum of odd moments over the singletons**, and B_spec says the two halves are independent at the exponential scale.

**The odd sector is empty over `C`.** In the basis `{ζ^e : 0 ≤ e < N/2}` of `Z[ζ_N]`, `ζ^{N/2} = −1` folds every exponent to a
sign times a residue mod `N/2`, and `T` is pair-free iff its exponents are distinct mod `N/2`. So `p_1(T)` has coefficients `±1` on
exactly `s` positions and is nonzero for `T ≠ ∅`. For odd `k`, `x ↦ x^k` permutes `μ_N` and preserves pair-freeness
(`(x/y)^k = −1` with `k` odd forces `x/y = −1`), so `p_k(T) = p_1(T^k) ≠ 0`. Every odd power sum of a nonempty pair-free set is a
nonzero algebraic integer; this is Lam–Leung for 2-power conductor in one line, and it is why the structured sets are exactly
the sets with `S = ∅` at every level. **Every accident in the odd sector is a purely modular event.** The budget `|N(e_1(A))| ≤ s^{N/4}`
of the fold note §6.97 is the norm of this `±1` vector.

**Dual-code form.** Fix the roots `x_y`. The odd conditions say that the sign vector `(s_y)_{y∈S}`, extended by zero, is a ternary
codeword of the dual of the twisted Reed–Solomon code `{(x_y Q(y))_{y∈μ_{N/2}} : deg Q < h_o}`, `h_o = ⌈h/2⌉`. For a fixed support `S`
of size `s ≥ h_o` the codewords supported on `S` form the GRS code of dimension `s − h_o` with multipliers `1/(x_y σ_S′(y))`, so
> `bad_odd(s) = Σ_{|S| = s} #{R : deg R < s − h_o, R(y) = ±x_y σ_S′(y) for all y ∈ S}`:
the number of sign patterns on `S` whose Lagrange interpolant of `(±x_y σ_S′(y))` drops `h_o` degrees. The weight enumerator of the
dual code is known exactly (MDS); B_odd is the statement that the proportion of weight-`s` codewords with all values `±1` is `(2/(p−1))^s`,
up to `2^{o(N)}`: a statement about the **value distribution of low-weight Reed–Solomon codewords on a subgroup**, not about their number.

**MDS exactness.** For `s ≤ h_o` the Vandermonde in the distinct `y ∈ S` forces `s_y x_y = 0`, so `bad_odd(s) = 0`, and Fourier
inversion gives the exact direction sum
> `Σ_{η ≠ 0} e_s(2 cos θ_η) = −2^s C(N/2, s)` for `1 ≤ s ≤ h_o`,
where `e_s` is the `s`-th elementary symmetric function of the `N/2` numbers `2 cos(2π g_η(x_y)/p)` and `η` runs over the odd directions.
Equivalently, any `h_o` coordinates of a random codeword are independent and uniform, so every `s`-point statistic with `s ≤ h_o` is
exactly random. **B_odd is the regime `s > h_o`, beyond the independence degree of the code**, where the only handle is the dual
weight distribution, i.e. the problem itself.

**Entropy accounting at the counting threshold `[P]` for the formulas, `[D]` for the reading.** A typical `j`-set at density `δ` has
`s = δ(1−δ)N` singletons and `d = δ²N/2` doubles. With `h_o = h_e = h/2` and `hb = N H(δ)` (the counting threshold), the random
exponents per point are
> signs: `σ(δ) = δ(1−δ) + ½ H(2δ(1−δ)) − ½ H(δ)`, completion by doubles: `−σ(δ)`.
Since `δ < 2δ(1−δ) ≤ ½` for `δ < ½`, `H(2δ(1−δ)) ≥ H(δ)` and `σ(δ) ≥ δ(1−δ) > 0` (`σ(½) = ¼`). So at the threshold the sign sector is
**above** its own threshold by at least `δ(1−δ)N` bits (about `2^{N/4}` pair-free sets with vanishing odd moments at rate ½), and the
completion by doubles is **below** by the same amount: of those `2^{σN}` sets about one admits a completion. The odd half of B is a
major-arc statement (a count `≫ 1` equals its random value) and the even half, given the odd one, is a tail statement (a count `≪ 1`
has no accidents). The two are tied by the twisted target `Σ_{y∈D} 2 y^i = −p_{2i}(T)`, which is the Forney twist of the fold note.

## 5¾. What a proof of B_spec must do `[D]`

- Prove equidistribution of the signed odd-moment map `T ↦ (p_k(T))_{k odd ≤ h} ∈ F_p^{h_o}` over pair-free `T` at the exponential
  scale, for `s` up to `δ(1−δ)N`, beyond the `h_o`-wise independence that the MDS property gives for free; then independence from the
  twisted completion. Both are first moments over `p^{h_o}` directions; termwise bounds and second moments stop at the square root
  (Law 4), because `p^{h_o}` times the typical `√(2^s C(N/2, s))` of a term exceeds the allowance `2^s C(N/2, s)` exactly when the
  random count exceeds `1`.
- The one proved case is `h_o = 1` (§218 end windows: the saving `(1 − 2δ(1−δ)(1 − |η|/N))^{N/2}` from a subgroup bound on the Gauss
  period compounds over the `N` points and beats `p`). The same compounding beats `p^{h_o}` for `h_o ≤ cN/b` with `c` the per-point
  saving, about `11` conditions at `N = 2^{24}`, `b = 255`, provided the Bourgain-type bound `|Σ_{x∈μ_N} ψ(f(x))| ≤ N p^{−ε}` holds
  for every non-constant polynomial `f` of degree `≤ h` on the subgroup (to be confirmed in the literature: Bourgain 2005, sums of
  sparse polynomials over subgroups). The threshold needs `h_o ≈ N/512`: four orders of magnitude more.
- Over `C` the subgroup `μ_N` behaves like a generic evaluation set for this question, modulo the tower (§5½). B says the same holds
  modulo `p`. In additive-combinatorial terms: **the multiplicative subgroup `μ_N ⊂ F_p` has no more `±1` vanishing sums of odd powers
  than a random set of the same size.** The weakest instance, `s = 4`, `h_o = 1`, is `x_1 ± x_2 ± x_3 ± x_4 = 0` in `μ_N`, whose random
  count `N⁴/p` is below `1` at the prize and whose truth at a given prime is decidable only by an `N²`-size computation. No known
  method proves such statements for an individual prime at exponential strength; the averaged form over primes is Chebotarev.

## Experiments requested (for the experiment lane)

One harness, stdlib plus numpy, runtime under three minutes, docstring with the claims, asserts on the numbers.
1. **Sign-sector decomposition (§5½), exact.** `N = 16`, `p ∈ {17, 97}`, `h ∈ {1, 2, 3, 4}`, every `j`; `N = 32`, `p = 97`, `h ∈ {2, 3}`, `j ≤ 8`:
   `A` bad ⟺ (even conditions on `m_A` for `i ≤ ⌊h/2⌋`) and (odd conditions on the signed singleton sum for odd `k ≤ h`).
2. **MDS exactness (§5½).** `N = 16`, `p = 17`, `h ∈ {1, 3, 5}` (`h_o = 1, 2, 3`), all `s`: `Σ_{η≠0} e_s(2cos θ_η) = −2^s C(8, s)` for `1 ≤ s ≤ h_o`
   to `10^{−6}`, and `p^{−h_o} Σ_η e_s = #{pair-free T, |T| = s, odd conditions}` for every `s`.
3. **Rates at toy scale (§5½ accounting), measured.** `N = 32`, `p = 353`, `h = 4`, `s ∈ {4, 6, 8}`: pair-free `T` with the odd
   conditions against `2^s C(16, s)/p²`; completions `D ⊂ μ_16 ∖ S` with `Σ_{y∈D} 2y^i = −p_{2i}(T)`, `i = 1, 2`, against `C(16−s, d)/p²`
   for `d ≤ 2`; and `Σ_{(T, D)}` equal to the direct `bad_j(4)` at `j = s + 2d`.

## 6. Status

One object, `Z(ξ; Y)` over window directions, carries both structures: the tower decimates `ξ` by frequency shells (Law 2) and the
field acts through `ψ` on the values of the window polynomial (Laws 3, 4). The fold recursion is the shell law; the structured families
are the sets blind to the odd directions; the Fourier barrier is the one-fold butterfly; the Chebyshev line of the 2-adic lanes is the
odd sector with field angles. The odd sector is the sign sector: a signed sum of odd moments over the singletons, empty over `C` by a
one-line argument, exactly random up to the independence degree `h_o` of the window code, and above its own threshold by `σ(δ)N ≥ δ(1−δ)N`
bits while the completion by doubles is below by the same amount. Conjecture B is the first moment over the non-fold directions, descends
exactly along the tower, is not reached by the second moment, and in its sharpest form says that `μ_N ⊂ F_p` has no more `±1` vanishing
sums of odd powers than a random set. The prize is not proved.
