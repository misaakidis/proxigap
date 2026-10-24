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
- *One fold is the whole termwise saving.* `B_j(1)` is the folded binomial. `[X]` (2026-10-21, later) The sentence "a generic direction
  has `|Z_j(ξ)| ≈ √C(N, j)` (random phases), so no termwise bound can go below the square root" is retracted: the second moment over
  directions is `≈ C(N, j)` but it is carried by rare tilted directions, and a generic direction is subexponential (§5.97). What stands:
  bounds that use only the first power sum stop at the square root, and B is cancellation across directions, Law 4.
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
  sparse polynomials over subgroups). `[X]` (2026-10-22) "`h_o ≈ N/512`" corrected: the structured threshold is `g* = c*/(2(b−λ)) = 1/64` at
  rate ½ and 255 bits, so `h ≈ N/64` and `h_o ≈ N/128`; still four orders of magnitude above the compounding reach.
- Over `C` the subgroup `μ_N` behaves like a generic evaluation set for this question, modulo the tower (§5½). B says the same holds
  modulo `p`. In additive-combinatorial terms: **the multiplicative subgroup `μ_N ⊂ F_p` has no more `±1` vanishing sums of odd powers
  than a random set of the same size.** The weakest instance, `s = 4`, `h_o = 1`, is `x_1 ± x_2 ± x_3 ± x_4 = 0` in `μ_N`, whose random
  count `N⁴/p` is below `1` at the prize and whose truth at a given prime is decidable only by an `N²`-size computation. No known
  method proves such statements for an individual prime at exponential strength; the averaged form over primes is Chebotarev.

## 5⅞. Windows as subsets of the Galois group: the odd sector in the primes above `p` `[P]`

**Setup.** `p` splits completely in `Q(ζ_N)`: the `N/2` primes above it are `𝔭_k = σ_k^{−1}(𝔭)`, `k ∈ (Z/N)^×`, where `𝔭` is the prime
of the chosen embedding `ζ ↦ ζ̄ ∈ F_p`. For a pair-free `T` let `V_T = p_1(T) = Σ_{x∈T} x ∈ Z[ζ_N]`, the `±1`-vector of §5½. For odd `k`,
`p_k(T) = σ_k(V_T)`, so
> `p_k(T) ≡ 0 mod 𝔭` for all `k ∈ W` ⟺ `V_T ∈ 𝔞_W := Π_{k∈W} 𝔭_k`,
an ideal of norm `p^{|W|}`. **The odd window is a subset `W` of the Galois group, and B_odd is the equidistribution of the ternary
vectors `V_T` of weight `s` modulo the product `𝔞_W` of the conjugate primes it names.** Equivalently, with `V_T(X) = Σ_{x∈T} X^{e_x}`
the `0/1` polynomial of the exponents, `T` is bad iff `V_T(ζ̄^k) = 0` for all `k ∈ W`, i.e. iff `V_T` is a `0/1` codeword of the cyclic code of
length `N` over `F_p` with zero set `{ζ̄^k : k ∈ W}`. For the interval window this is a BCH-type code with respect to `β = ζ̄²`, and for the
full window `{1, …, h}` it is the Reed–Solomon code itself: **the line-free B is the weight distribution of `0/1` codewords of
`RS[N, N − h]` over `F_p`**, the object of the Cheng–Wan and Li–Wan subset-sum work, where the known tools stop at `N > √p`.

**Zero sets and the budget.** Let `Z(T) = {k odd : V_T ∈ 𝔭_k}`. Since `V_T ≠ 0` and `|N(V_T)| ≤ s^{N/4}` (fold note §6.97),
`p^{|Z(T)|} ≤ s^{N/4}`, so **`|Z(T)| ≤ N log₂ s / (4b)` for every pair-free `T`**: at most a `log₂ s / (2b)` fraction of the odd frequencies
can vanish modulo `p`. This decides B for `h_o` above that bound (the horizon conductor `2/g ≲ 46`) and is slack by `p^{h_o − 1}` below it.

**Ball windows descend; interval windows carry.** Let `U_m = {k ≡ 1 mod 2^m} = Gal(Q(ζ_N)/Q(ζ_{2^m}))`, `|U_m| = N/2^m`.
- *Ball window `W = U_m`.* `𝔞_{U_m} = 𝔮 O_N` with `𝔮` the prime of `Z[ζ_{2^m}]` below `𝔭`, and `Λ_{U_m}(X) = Π_{k∈U_m}(X − ζ̄^k) = X^{N/2^m} − ζ̄^{N/2^m}`,
  a binomial. In the basis `{ζ^e : e < N/2^m}` of `Z[ζ_N]` over `Z[ζ_{2^m}]`, `V_T = Σ_e c_e ζ^e` with `c_e = ζ^{−e} Σ_{x∈T∩ζ^eμ_{2^m}} x`, and
  `V_T ∈ 𝔮O_N ⟺ c_e ∈ 𝔮` for every fibre `e`. Pair-freeness is a within-fibre condition (`−1 ∈ μ_{2^m}`), so the fibres are independent and
  > **`bad_odd^{U_m}(s) = [Y^s] P_m(Y)^{N/2^m}`, `P_m(Y) = Σ_{F ⊂ μ_{2^m} pair-free, p_1(F) ≡ 0 mod p} Y^{|F|}`:**
  B for a ball window at conductor `N` is exactly the **one-condition problem at conductor `2^m`**, raised to the power `N/2^m`. A relative
  error `ε` at conductor `2^m` amplifies to `(1 + ε)^{N/2^m}`. Heights decide the small balls: a nonempty pair-free `F ⊂ μ_{2^m}` has
  `|N(p_1(F))| ≤ |F|^{2^{m−2}} ≤ 2^{(m−1)2^{m−2}}`, so for `p > 2^{(m−1)2^{m−2}}` the only term of `P_m` is `1` and **`bad_odd^{U_m}(s) = 0` for all
  `s ≥ 1`**. At `b = 255` this is `m ≤ 7` (`2^{192} < p`). At `m = 8` heights fail (`2^{448}`), the random count `3^{128}/p ≈ 2^{−52}` is a tail, and
  the statement "no pair-free subset of `μ_{256} ⊂ F_p` has zero sum" is the first open ball instance; at `m = 9` the count `3^{256}/p ≈ 2^{151}`
  is a major arc. `[X]` (2026-10-22) "a ball window with `m = 9` has `N/512` conditions, the size of the prize window" corrected: the prize
  window has `h_o ≈ N/128` odd conditions (`g* = 1/64`), which is the ball `U_7`, conductor `128`, inside the heights regime. **So the ball
  window of the prize's size has no sign-sector accidents at the prize prime, provably, while the interval window of the same size is the
  open problem**: same number of conditions, shape decides.
- *Interval window `W_m = {1, 3, …, 2^m − 1}`* (`h_o = 2^{m−1}`). `W_m` is a set of coset representatives of `U_m`, so `𝔞_{W_m}` contains exactly
  **one** prime above each of the `2^{m−1}` primes of `Z[ζ_{2^m}]` over `p`: a section of the fibration of primes, where the ball is a full fibre.
  Applying `σ_k`, `k ∈ W_m`, to the basis `ζ^e` produces `ζ^{ke} = ζ^{r} ζ_{2^m}^{q}` with a carry `q = ⌊ke/(N/2^m)⌋` into the coefficient field,
  so the interval conditions mix the fibres and nothing descends. The 2-adic balls of frequencies are carry-free and are decided at their own
  conductor; the archimedean intervals carry, and B is the interval case. This is the Lucas–Kummer carry of the fold note at the field prime.
  (The pair-free `T` is a section of `μ_N → μ_{N/2}` and the interval window is a section of the primes over `Z[ζ_{2^m}]`: the problem is
  sections against sections.)

## 5.95. The sign condition as a Pell equation and a Wronskian `[P]`

Write `σ_T(Z) = E(Z²) + Z·O(Z²)` (even and odd parts; `deg E = ⌊s/2⌋`, `deg O = ⌊(s−1)/2⌋` generically). Since
`σ_T(Z)σ_T(−Z) = (−1)^s σ_S(Z²)`,
> **`E(Y)² − Y·O(Y)² = (−1)^s σ_S(Y)`**: the sections `T` over `S` are the `2^s` solutions of the Pell equation with norm `σ_S` in `F_p[Y]`,
and Newton's identities (`p_{2i+1} = (2i+1) e_{2i+1}` once the lower odd ones vanish, `p > h`) give
> the odd conditions ⟺ `e_1 = e_3 = ⋯ = e_{2h_o − 1} = 0` ⟺ **`deg O ≤ ⌊(s−1)/2⌋ − h_o`**: the Pell solutions with a short odd part.
Over `C` every solution has `deg O` maximal (§5½), so the short solutions are purely modular. Equivalently, with `φ_T(Z) = σ_T(Z)/σ_T(−Z) =
Π_{x∈T} (Z − x)/(Z + x)` (zeros `T`, poles `−T`, `φ_T(−Z) = 1/φ_T(Z)`),
> `log φ_T(Z) = −2 Σ_{k odd} p_k(T) Z^{−k}/k`, so the odd conditions ⟺ `φ_T(Z) = 1 + O(Z^{−2h_o−1})` at infinity,
and in terms of the Wronskian `𝒲 = σ_T′(Z)σ_T(−Z) − σ_T(Z)σ_T′(−Z)`, an even polynomial with `𝒲 = ±2p_1(T) Z^{2s−2} + ⋯` and
`𝒲/(σ_T(Z)σ_T(−Z)) = ∓Σ_{x∈T} 2x/(Z² − x²)`,
> the odd conditions ⟺ **`deg 𝒲 ≤ 2s − 2 − 2h_o`**,
with the coefficient of `Z^{2s−2−2i}` equal to `±2 Σ_{m≤i} (−1)^{i−m} e_{i−m}(S) p_{2m+1}(T)`, triangular in the odd power sums. These are the
Pell coordinates and fold-plane certificates of the 2-adic lanes, now at the field prime: the sign sector is the set of sections whose
Möbius ratio is flat to order `2h_o` at infinity.

## 5.97. The dilation orbit carries the whole partition function; generic directions are subexponential `[P]`

**Newton in direction space.** Taking logarithms in `Z(ξ; Y) = Π_x (1 + Yψ(f_ξ(x)))`,
> **`log Z(ξ; Y) = Σ_{m≥1} (−1)^{m+1} (Y^m/m)·S(mξ)`, `S(mξ) = Σ_{x∈μ_N} ψ(m f_ξ(x))`,**
as formal power series: the power sums of the phases `ψ(f_ξ(x))` are the spectrum at the **dilates** `mξ` of the direction, and
`Z_j(ξ)` is the cycle-index polynomial in `S(ξ), S(2ξ), …, S(jξ)`. For `p ∤ m`, `S(mξ) = σ_m(S(ξ))` is a Galois conjugate in
`Q(ζ_p)`, so `Z_j(ξ)` is a fixed polynomial in the first `j` conjugates of the single algebraic integer `S(ξ)`, and the single-condition
error of Law 4 is `E_j(ξ) = p^{−1} Tr_{Q(ζ_p)/Q}` of it. The dilation orbit `{mξ}` is the direction-space form of the Galois orbit.

**Full-spectrum Cauchy bound.** On `|Y| = r < 1` the series converges absolutely (`|S| ≤ N`), so with `r = 1 − 1/N` and `r^{−j} ≤ e`,
> **`|Z_j(ξ)| ≤ e·exp( Σ_{m≥1} (1 − 1/N)^m |S(mξ)| / m )`.**
The terms with `p | m` contribute `(N/p)·log(1/(1 − r^p)) = o(1)`. Parseval over directions, `Σ_ξ |S(ξ)|² = p^h N` (the window separates
the points of `μ_N`), gives `avg_ξ |S(mξ)|² = N` for every `p ∤ m`, hence `avg_ξ Σ_m r^m|S(mξ)|/m ≤ √N·log N + o(1)` and, by Markov,
> **for all but a `1/L` fraction of the directions, `|Z_j(ξ)| ≤ exp(1 + L√N log N) = 2^{o(N)}.**
A generic direction is subexponential, not `√C(N, j)`. The `√C` of the second moment `avg_ξ |Z_j(ξ)|² ≈ C(N, j)(1 + C/p^h)` is the
log-normal effect of a product: it is carried by the rare directions whose phases are tilted. (For `N` i.i.d. uniform unimodular `z_x`,
`E|e_j(z)|² = C(N, j)` while `e_j(z) = e^{O(√N log N)}` with high probability.) So the Jensen bound of §3 and of the fold note §4¾ stops at the
square root only because it keeps the first power sum alone; with the whole dilation orbit the generic direction is harmless.

**Where the mass is, and what B is.** Write `|S(ξ)| = tN`. In the model where the window code behaves like independent phases, the
directions with tilt `t` number `≈ p^h e^{−I(t)N}` (`I(t) ≈ t²` small `t`) and each has `|Z_j(ξ)| ≈ e^{c(t)N}` with `c(t) ≈ t(1 − O(t))`, so
`Σ_{ξ≠0} |Z_j(ξ)| ≈ p^h e^{max_t (c − I)(t) N}`, exponential, while `Σ_{ξ≠0} Z_j(ξ) ≈ 0` by assumption. **B is therefore not smallness of
the terms but cancellation among the tilted directions**, and no bound on absolute values reaches it at the threshold. The content of B
in this frame is twofold: the window code over `μ_N` has tilted codewords at the random rate `e^{−I(t)N}` and their phases `arg Z_j(ξ)`
are equidistributed. The first half is a large-deviation statement for exponential sums `Σ_{x∈μ_N} ψ(g(x))` over the window code; the
MDS property fixes the moments of `S(ξ)` up to order `h` and gives `#{ξ : |S(ξ)| ≥ tN} ≤ p^h (h/(2e t² N))^{h/2}`, which at the threshold
`h ≈ N/64` is `p^h 2^{−0.05N}` at `t = ½`, far from the random `e^{−0.28N}`. Structured tilted directions exist: `g = c·x^{N/2^k}` with
`2^k ≤ b` has `|S(g)| = (N/2^k)|η^{(2^k)}_c|` up to about `0.8N` for the `c` that put `cμ_{2^k}` in a quarter arc, and the frequency `N/2^k`
is inside the window exactly when `h ≥ N/2^k`, i.e. at depth `k ≥ log₂(1/g)` of the shell law; these contribute `C(N, j) e^{−Θ(N)}` each
and a bounded number of orbits, harmless.

**At the prize scale.** The subexponential bound is `2^{O(√N log N)} ≈ 2^{10^6}` at `N = 2^{24}`, far above the allowance `2^{127}`; so even
for generic directions the asymptotic form of B and the prize form differ, and the prize form needs the cancellation for them too.

## 5.98. Value distributions: the first moment as a Laplace sum, and the complete weight enumerator `[P]` + `[D]`

**Cross-reference.** The dilation identity of §5.97 is the Landau expansion of the fold note §4¾ (`−log Z/N = −Σ_k (−1)^{k+1}(Y^k/k) m_k(ξ)`,
`m_k = S(kξ)/N`). What is new there is the Cauchy bound on the circle `|Y| = 1 − 1/N`, the Parseval average over directions, and the
log-normal reading; together they correct the barrier statement of §4¾ ("every termwise bound on the Fourier side has error at least `√C`"):
that holds for bounds through the first power sum alone, and the full orbit gives `2^{o(N)}` for a generic direction. The barrier that
remains is the one stated at the end of §4¾ and in §5.97: B is cancellation among the tilted directions.

**`Z_j(ξ)` is a function of the value distribution.** Let `m_ξ(v) = #{x ∈ μ_N : f_ξ(x) = v}`, `v ∈ F_p`, and `ρ_ξ = m_ξ/N`, a probability
measure on the `p` points `e^{2πiv/p}` of the circle. Then exactly
> `Z(ξ; Y) = Π_v (1 + Yψ(v))^{m_ξ(v)} = exp( N ∫ log(1 + Y e^{iφ}) dρ_ξ(φ) )`, `S(mξ)/N = ρ̂_ξ(m)`.
Two directions with the same value multiset have the same `Z`. A window polynomial takes each value at most `h` times and at least `N/h`
distinct values (`(X^N − 1) | Π_i (f − a_i)` forces `vh ≥ N`), so `ρ_ξ` has atoms `≤ h/N` and support `≥ N/h`: at the threshold `g ≈ 1/128`,
at least `128` values. The rotation orbit of `ξ` (size `N` generically) has the same `ρ`; no other symmetry of the window preserves it.

**Saddle point.** For `|Y| < 1` the exponent is analytic in `Y`, and `[Y^j]` by steepest descent gives
> `Z_j(ξ) ≈ exp( N·G_δ[ρ_ξ] )`, `G_δ[ρ] = ∫ log(1 + Y*e^{iφ}) dρ(φ) − δ log Y*`, `∫ Y*e^{iφ}/(1 + Y*e^{iφ}) dρ(φ) = δ`,
with a complex saddle `Y*` and a polynomial prefactor. For the uniform measure `G ≡ 0` to leading order (`∫ log(1 + Ye^{iφ}) dφ/2π = 0`
for `|Y| < 1`), which is the subexponential generic direction of §5.97; for `ρ = δ_0`, `G = H(δ) ln 2` and `Z_j = C(N, j)`, the main term.
The modulus `e^{N Re G}` and the phase `e^{iN Im G}` are both functionals of `ρ_ξ`.

**The first moment as a Laplace sum.** Grouping directions by value distribution,
> `Σ_{ξ≠0} Z_j(ξ) = Σ_ρ 𝒩(ρ) e^{N G_δ[ρ]}`, `𝒩(ρ) = #{ξ : ρ_ξ = ρ}`,
and B says this is `≤ 2^{o(N)} C(N, j) + p^h·(structured)`. Writing `𝒩(ρ) = p^h e^{−N I_code(ρ)}`, the random-code rate is the entropy
`I_rand(ρ) = log p − H(ρ)`-type large deviation, and in that model `max_ρ Re(G − I) > 0` (§5.97), so the sum of moduli is exponential and the
first moment is small only because the phases `N Im G[ρ]` are equidistributed across the tilted `ρ`. **B in this frame:** (i) the value
distributions of the window code over `μ_N` have a large-deviation rate `I_code ≥ I_rand − o(1)` on the tilted set, and (ii) the Laplace sum
over tilted `ρ` has no real stationary point other than `ρ` uniform, i.e. the only complex saddle with `Re(G − I) ≥ 0` is the main term. The
structured directions are exactly those where `I_code < I_rand`: a fold-invariant `ξ ∈ V_v` has a value distribution supported on `N/2^v`
values with atoms `2^v/N`, a rate deficit of `v` bits per point, and §2 shows these are the structured law.

**Complete weight enumerator.** The same grouping is the complete weight enumerator `CWE_C(z) = Σ_{c∈C} Π_v z_v^{m_c(v)}` of the window
code `C = {f_ξ}` evaluated at `z_v = 1 + Yψ(v)`:
> **`p^h · Σ_{A bad} Y^{|A|} = CWE_C( z_v = 1 + Yψ(v) )`,**
and the MacWilliams identity for complete weight enumerators sends it to the dual, where `ẑ_v = p·1[v = 0] + pY·1[v = −1]` picks out the
`{0, −1}`-codewords of `C^⊥ = RS[N, N − h]`: the bad sets themselves. So B is the statement that the complete weight enumerator of the
Reed–Solomon window code on a subgroup is random-like at the one point `z_v = 1 + Yψ(v)`, `Y` at the saddle. The ordinary weight
enumerator of an MDS code is known in closed form; the complete one depends on the evaluation set, and for `μ_N` its structured part is the
shell law. `[D]`: this is the object on which a proof must act, and the only known handle on it is the `h`-wise independence of §5½.

## 5.99. Diagonal orbits, the Weil-flat product, and the heavy tail of the fourth moment `[P]`

**Two one-parameter families through a direction.** The Galois (dilation) orbit `{mξ}` of §5.97 has conjugate partition functions.
The **diagonal orbit** `{c·ξ : c ∈ F_p^×}`, `(c·ξ)_m = c^m ξ_m`, comes from `x ↦ cx`: `f_{c·ξ}(x) = f_ξ(cx)`, so
> `Z(c·ξ; Y) = Π_{y ∈ cμ_N} (1 + Yψ(f_ξ(y)))`
is the partition function of the **same** polynomial on the coset `cμ_N`. The stabiliser contains `μ_N` (the rotations), so the orbit has
`e = (p−1)/N` distinct partition functions for a direction with `ξ_1 ≠ 0`, one per coset, and `F_p^h ∖ 0` is a union of about `p^{h−1}`
such orbits. Since the cosets partition `F_p^×`,
> **`Π_{c ∈ F_p^×/μ_N} Z(c·ξ; Y) = Π_{y∈F_p^×} (1 + Yψ(f_ξ(y))) = exp( Σ_{m≥1} (−1)^{m+1} (Y^m/m)·W(m f_ξ) )`, `W(g) = Σ_{y∈F_p^×} ψ(g(y))`,**
and `W` is a **complete** exponential sum: `|W(mf_ξ)| ≤ (h−1)√p + 1` for `p ∤ m` (Weil), `W = p − 1` for `p | m`. Consequences, all exact
to Weil precision:
- *Spectra along the orbit sum to nothing.* `Σ_c S(c·(mξ)) = W(mf_ξ) = O(h√p)` for every `m`: the mean spectrum over the orbit is
  `O(hN√p/p)`, which is `2^{−82}` at the prize.
- *Moments along the orbit are collision counts.* `Σ_c |S(c·ξ)|^{2k} = ((p−1)/N)·#{(w, w′) ∈ μ_N^{2k} : p_m(w) = p_m(w′) ∀ m ∈ supp ξ} +
  O(N^{2k−1} h √p)`. For `k ≤ h/2` only the trivial collisions exist (Newton), so the spectrum has exact Gaussian moments `k! N^k` along
  every generic orbit as long as `N^k h ≪ √p`, i.e. `k ≲ (b/2 − log₂ h)/log₂ N ≈ 4` at the prize; for `ξ ∈ V_v` the `w ∈ μ_{2^v}`
  terms give `2^v` times the Gaussian value, the shell law once more.
- *The product is flat, the sum is the question.* On `|Y| = r`, `Σ_c log|Z(c·ξ; Y)| = O(h√p log N)`, so the geometric mean of the
  coset partition functions over an orbit is `1 + 2^{−82}` at the prize, for every `θ`, while the quantity B needs is the arithmetic
  mean of their `j`-th coefficients: B per orbit says `|Σ_c Z_j(c·ξ)| ≤ e·2^{o(N)}`. In the independent-phase model `E[Z(c·ξ; Y)] = 1`
  exactly (`E ψ = 0` factor by factor) while `E|Z|` is exponential, so the orbit average is `1` plus a fluctuation `√(2^N/e)`: the diagonal
  orbit redistributes the cancellation of §5.97 among the `e` cosets of one polynomial, it does not remove it.
- *The whole group is a theorem.* For the evaluation set `F_p^×` itself the same identity bounds every coefficient:
  `|[Y^j] Π_{y∈F_p^×}(1 + Yψ(f(y)))| ≤ e·p^{(h−1)√p+1}`, so the gapped count over `F_p^×` is `C(p−1, j)p^{−h} + O(p^{h√p})` for every
  window `h ≪ √p/log p`. This is the Li–Wan regime, and it is exactly what the subgroup forbids: `μ_N` is one coset out of `e`.

**The fourth moment over directions is heavy-tailed.** By Parseval over `ξ`,
> `Σ_ξ |Z_j(ξ)|^4 = p^h·#{(A_1, A_2, A_1′, A_2′) : P(A_1) + P(A_2) = P(A_1′) + P(A_2′)}`,
and the quadruples with `1_{A_1} + 1_{A_2} = 1_{A_1′} + 1_{A_2′}` as functions (the **exchange** solutions) already give
> `Σ_ξ |Z_j(ξ)|^4 ≥ p^h · Σ_d C(N, d)·C(N − d, 2j − 2d)·C(2j − 2d, j − d)²`
(`d` doubles, `2j − 2d` singletons, `C(s, j−d)` ways to split them). At `j = N/2` the sum is `≈ 2^{2.5N}` against the Gaussian value `2C² ≈ 2^{2N+1}`
for the nonzero directions: the distribution of `Z_j` over directions has a fourth moment `2^{N/2}` times the Gaussian one. This is the
exact form of the log-normal reading of §5.97, and it kills the model "window vectors `P(A)` independent across sets", which would make
`Z_j(ξ)` Gaussian of variance `C`. More generally `Σ_ξ Z_j(ξ)^k = p^h·#{(A_1, …, A_k) : Σ_i 1_{A_i} has a Fourier gap on `[1, h]`}`: the
`k`-th moment over directions is B for `{0, …, k}`-valued functions, so **the moment method over directions is circular at every order**,
each moment being the same problem with a larger alphabet, and the `k → ∞` limit is the lattice of all gapped integer functions, of index
`p^h` in `Z^N`, whose successive minima at the counting threshold are `O(1)`.

**Lam–Leung for integer functions.** The basis argument of §5½ needs nothing about `0/1` values: for any `φ : μ_N → Z`,
`Σ_x φ(x) x = 0` in `Z[ζ_N]` iff `φ(x) = φ(−x)` for all `x`, since the coefficient of `ζ^e` (`e < N/2`) is `φ(ζ^e) − φ(−ζ^e)`. Hence over `C`
every integer-valued function with a Fourier gap on `[1, h]` is `μ_{2^{⌊log₂ h⌋+1}}`-invariant, every moment over directions counts, over `C`,
only the fold-invariant multisets, and every excess modulo `p` in every moment is an accident: the tower explains the characteristic-zero
part of the whole moment hierarchy at once.

## 5.995. The root-count identity: `h` conditions are one condition on the dilation orbit of the set `[P]`

For a direction `ξ` with full support (`ξ_m ≠ 0`, `m ≤ h`) and a set `A`, put `g_A(c) = f_ξ(cA) = Σ_{x∈A} f_ξ(cx) = Σ_{m≤h} ξ_m p_m(A) c^m`, a
polynomial of degree `≤ h` in the dilation `c ∈ F_p^×` with coefficients `ξ_m p_m(A)`. It vanishes identically iff `P(A) = 0`, and otherwise has at
most `h` roots. Hence
> **`A` is bad ⟺ `f_ξ(cA) = 0` for more than `h` dilations `c` ⟺ for every dilation:**
the `h` window conditions are the single condition "`f_ξ` sums to zero on the set", tested along the dilation orbit `{cA}`. Counting pairs,
> `Σ_{c ∈ F_p^×/μ_N} n_{c·ξ}(0) = e·bad_j(h) + N^{−1}·R_ξ`, `R_ξ = Σ_{A not bad} #{c ∈ F_p^× : g_A(c) = 0} ∈ [0, h·C]`,
with `n_{c·ξ}(0) = #{A : (c·ξ)·P(A) = 0}` the one-condition counts of §4 along the diagonal orbit of §5.99. The orbit average of the
one-condition counts is `bad_j(h)` plus the mean number of roots of the `g_A` divided by `N`; for a random polynomial of degree `h` over `F_p`
that mean is `1`, and `(C/p)·(1 − 1/N)` is what the identity returns when `bad` takes its random value. So the `h`-condition count is encoded
in the root statistics of `C(N, j)` polynomials of degree `h`, and B asks for their mean root count to relative precision `p^{1−h}`. The identity
is exact and does not break the circle; it shows once more that the subgroup enters only through the sets `A ⊂ μ_N` whose dilates are tested,
while the dilations themselves range over the whole group.

## 5.999. The model problem as ternary vectors in an ideal lattice; the cyclotomic line `[P]` + `[D]`

**Lattice form.** Fix `m`, `d = 2^m`, and the prime `𝔮 = (p, ζ_d − a)` of `Z[ζ_d]` above `p`, `a ∈ F_p` of order `d`. Reducing exponents by
`ζ_d^{d/2} = −1`, a pair-free `F ⊂ μ_d` is a vector `v ∈ {0, ±1}^{d/2}` and `p_1(F) ≡ 0 mod 𝔮` iff `Σ_e v_e a^e ≡ 0 mod p` iff `v ∈ 𝔮`, viewed as
the lattice `L = {v ∈ Z^{d/2} : v·(1, a, …, a^{d/2−1}) ≡ 0 mod p}` of index `p`. So
> **`P_m(Y) − 1 = Σ_{v ∈ L ∩ {0,±1}^{d/2}, v ≠ 0} Y^{wt(v)}`:** the one-condition problem at conductor `d` is the count of ternary vectors in the
ideal lattice `𝔮`, by weight. The knapsack weights are the geometric progression `a^e`, so this is a subset sum with digits `{0, ±1}` in "base
`a`" where `a^{d/2} = −1`: balanced expansions modulo `p` that wrap around.

**Poisson.** With `θ_e(m′) = 2π·{m′a^e/p}`, the count is `p^{−1} Σ_{m′ ∈ F_p} Π_{e<d/2} (1 + 2cos θ_e(m′))`, the Fourier form of §5½; the set of angle
vectors `{θ(m′)/2π}` is the **cyclotomic line** `{m′·(1, a, …, a^{d/2−1})/p mod Z^{d/2}}`, the dual lattice `L^*`, and the test function
`Π_e (1 + 2cos θ_e)` has Fourier support exactly the ternary cube. The Weyl sums of the line are the indicators of `L`: the line is
equidistributed against every trigonometric polynomial whose frequency support avoids `L ∖ 0`, and the ternary cube is the first support that
does not. Everything is one statement in three languages: ternary vectors of `𝔮`, zero-sum pair-free subsets of `μ_d ⊂ F_p`, and the
distribution of the cyclotomic line on the torus.

**Regimes at `b = 255`.** Gaussian heuristic `λ_1(L) ≈ √(d/(4πe))·p^{2/d}`:
- `m ≤ 7` (`d ≤ 128`): heights, `|N(p_1(F))| ≤ (d/2)^{d/4} < p`, so `L` has **no** ternary vector: `P_m = 1` exactly (§5⅞).
- `m = 8` (`d = 256`, dimension `128`): `λ_1² ≈ 119`, below the cube's circumradius² `128`, so the lattice has about `2^{11}` vectors inside the
  cube's circumsphere and the random count of ternary ones is `3^{128}/p ≈ 2^{−52}`. "No ternary vector" is **cube emptiness**, a finite statement
  about one lattice of dimension `128`, certifiable in principle by enumeration below radius `√128` from a strongly reduced basis, not by `λ_1`
  alone (the BKZ-20 value `885` of STATE §210 is an approximation, about `7` times the heuristic `λ_1²`). This is the tail regime of the horizon.
- `m ≥ 9` (`d ≥ 512`): `3^{256}/p ≈ 2^{151}` ternary vectors expected; the statement is a count, not an emptiness, and no certificate exists.
  The pointwise bound `|1 + 2cos θ| ≤ 3e^{−0.11θ²}` loses `e^{0.74·d/2}` against the true mean `∫ log|1 + 2cos θ| = 0`, so the theta series of `L^*`
  does not control the count: the count needs the signs of the factors, i.e. the fine equidistribution of the cyclotomic line against a test
  function with log singularities at `θ = ±2π/3`.

**Reading.** The three registers of the fold note (ternary Ring-SIS, cube emptiness, knapsack) are the one-condition problem at one conductor;
the sign sector of §5½ at conductor `N` with `h_o` conditions is the same statement for the ideal `𝔞_W` of §5⅞, dimension `N/2` and index
`p^{h_o}`. At the prize the ball window of the prize's size reduces to conductor `128`, where heights settle it, and the interval window does not reduce at all. `[D]`: a certificate of
cube emptiness at conductor `256` for the prize prime would settle the first open ball instance; the lattice work that would produce it is
suspended by the user's instruction and is not proposed here.

## 5.9999. The first open ball instance at the prize prime: exact statement and structure `[P]` for the reductions, `[D]` for the heuristics

**The prime and the lattice.** `r = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001` (BLS12-381 scalar field, 255 bits,
`v₂(r − 1) = 32`, so `μ_{256} ⊂ F_r`; BN254 has `v₂ = 28` and also qualifies). Let `a ∈ F_r` have order `256` and
> `L = { v ∈ Z^{128} : Σ_{e<128} v_e a^e ≡ 0 mod r }`, `det L = r`.
`L` is the prime ideal `𝔮 = (r, ζ_{256} − a)` of `Z[ζ_{256}]` in the power basis (`ζ^{128} = −1`). The power basis is orthogonal for the canonical
embedding of a 2-power cyclotomic field, so the coefficient norm is the canonical norm divided by `√128`.

**The statement.** `(CE_{256})`: `L ∩ {0, ±1}^{128} = {0}`. By §5⅞ and §5.999 this is "no nonempty pair-free subset of `μ_{256} ⊂ F_r` has zero
sum", i.e. `P_8(Y) = 1` at `r`. The choice of `a` is immaterial: the lattices for different `a` are the Galois conjugates `𝔮_u`, and `F ↦ F^u` is a
bijection of pair-free sets carrying one count to the other.

**Structure.**
- *Symmetry.* Multiplication by `ζ` maps `𝔮` to itself; in coordinates it is the signed shift `(v_0, …, v_{127}) ↦ (−v_{127}, v_0, …, v_{126})`, an
  isometry of order `256` acting freely on nonzero vectors and preserving the ternary cube. Every nonzero norm level of `L` therefore has a
  multiple of `256` vectors. The Gaussian count of lattice vectors of norm² `≤ 128` is `2^{2.84} ≈ 7`, so if `L` is random modulo its symmetry
  there is, with probability about `97 %`, **no** vector of norm² `≤ 128` at all; then `λ_1(L)² > 128`, which implies `(CE_{256})` outright, since a
  ternary vector has norm² equal to its weight `≤ 128`. The heuristic value is `λ_1(L)² ≈ 124`. The AM–GM (heights) bound gives only
  `λ_1(L)² ≥ r^{1/64} ≈ 15.8`, which is exactly why conductor `256` is the first open case (§5⅞).
- *Polyphase.* `v = (x, y)` with `x, y ∈ Z^{64}` the even and odd coefficients, and `v ∈ L ⟺ x(a²) + a·y(a²) ≡ 0 mod r`, with `x(a²), y(a²)` the
  conductor-128 values. Heights at conductor 128 give `x(a²) ≠ 0 ≠ y(a²)` for nonzero ternary `x, y`, so `(CE_{256})` says the two sets `{x(a²)}`
  and `{−a·y(a²)}`, of `3^{64}` residues each, are disjoint away from `0`; the expected number of intersections is `3^{128}/r ≈ 2^{−52}`.
- *What is not available.* Transference, `λ_1(L) ≥ 1/λ_{128}(L^*)`, loses a factor of order the dimension; AM–GM gives `15.8`; the ideal is not
  principal in general (the class number of `Q(ζ_{256})` is large), so no short-generator argument applies. The only form of certificate is an
  exact enumeration of the ball of radius² `128`, either showing it empty or listing its points and checking that none is ternary. Pruned or
  sieving searches find vectors but do not certify absence.

**What a certificate would prove.** `(CE_{256})` at `r` gives, for **every** 2-power conductor `N ≥ 256`, `bad_odd^{U_8}(s) = 0` for all `s ≥ 1`:
no pair-free subset of `μ_N ⊂ F_r` has all its odd power sums at frequencies `≡ 1 mod 256` vanishing. It would settle the first open ball
instance for the prize prime and extend the heights regime by one conductor. It says **nothing** about the interval window of the prize (§5⅞)
and nothing about the major-arc conductor `512`, where `2^{151}` ternary vectors are expected and no certificate exists. Its negation would be a
ternary vector of `𝔮`, an accident at conductor 256 where the random count is `2^{−52}`: a genuine anomaly of the prime `r` and the first
counterexample to the random model at a prize-shaped prime. No computation is proposed in this note; whether to run one is the user's decision.

**Measured, 2026-10-22 `[T]`/`[M]` (experiment lane, package `notes/o026_scripts/ce256_20261022/`, harness `o026wm`; an independent run in this
session with a different `ω` gave the same trajectory, `338` at BKZ-40).** `ω = 5^{(r−1)/256}`.
- Pipeline: at a 40-bit prime `≡ 1 mod 256` BKZ-40 finds a ternary vector of norm² `8` (GH `12`), as it must.
- Conductor 128 (dim 64): complete unpruned enumeration certifies **no nonzero vector of norm² `≤ 700`** (`2^{29.9}` nodes, 137 s; heights give
  `> 64`); best found `1162` against GH `1017`.
- Conductor 256 (dim 128): BKZ trajectory of the best norm² `1500, 640, 482, 365, 342, 263, 247, 242` at LLL and blocksizes `20, 30, 40, 50, 60, 65, 70`
  (`9013` s), on the Chen–Nguyen model (`251` predicted at 70; GH reached only at blocksize `≈ 128`). **No ternary vector anywhere; two independent
  vectors of norm² `242`, `1.95 × GH`.** Full unpruned enumeration at radius² `128` needs `2^{100.7}` nodes from the BKZ-70 basis (`2^{91.9}` from an
  HKZ basis), about `1.6·10^{16}` CPU-years at the measured `3.9·10^6` nodes/s; the shift symmetry saves at most `2^7`; ternary meet-in-the-middle costs
  `3^{64}`. Pruned runs found nothing (probabilistic only). **Nothing is certified at conductor 256; no counterexample exists among the short
  vectors seen.** Expected points with norm² `≤ 128`: `7.2`, hence about `2.4 %` chance that any exist (they come in orbits of 256); expected ternary
  vectors `2^{−52}`.
- The same report measured the coset lumpiness of §5.97/§5.9995 at 33-bit primes: `max_y (1/N) Σ_{z∈yμ_N} log₃|1 + 2cos(2πz/p)|` over **all** cosets is
  `0.897, 0.739, 0.557, 0.415, 0.299, …, 0.003` for `N = 32, 64, 128, 256, 512, …, 2^{22}`, with `sd/√N = 1.348` as for i.i.d. angles and the maximum
  following `1.348·√(2 ln(p/N)/N)`: the tilted cosets are exactly as numerous as the independent-phase model predicts, no more. The crossing of `½`
  is at `N ≈ 14.5 ln(p/N)`, about `2600` at 255 bits.

The first open ball instance therefore stands as stated: decided for conductor 128, undecidable by enumeration at 256 on any machine, with the
random model confirmed at every measurable point.

## 5.9995. Where the absolute-value method breaks: exact thresholds `[P]` for the identities, `[D]` for the random-model values

**The method.** Bound `|Σ_{ξ≠0} Z(ξ; 1)| ≤ Σ_{ξ≠0} Π_x |1 + ψ(f_ξ(x))| = Σ_{ξ≠0} Π_x |2cos(πf_ξ(x)/p)|` and compare with the main term `2^N`. The first
absolute moment is a complete weight enumerator: with `|cos t| = (2/π) Σ_{k∈Z} w(k) e^{2ikt}`, `w(0) = 1`, `w(±k) = (−1)^{k+1}/(4k² − 1)`,
`Σ_k w(k) = π/2`, linearity of the code gives exactly
> `Σ_ξ Π_x |cos(πf_ξ(x)/p)| = (2/π)^N p^h ( 1 + T_abs )`, `T_abs = Σ_{c ∈ C^⊥ ∖ 0} Π_{x} w(c_x)` (`c_x` lifted to `(−p/2, p/2]`),
i.e. `T_abs = CWE_{RS[N, N−h]}(z_v = w(v)) − 1`, the complete weight enumerator of the dual Reed–Solomon code at the point `z_v = w(v)`, dominated
by dual codewords with small values (`w(±1) = 1/3`, `w(±2) = −1/15`). Its random value `((π/2)^N − 1)/p^h` reproduces the `ξ = 0` term exactly, so
in the random model the nonzero directions contribute `(4/π)^N (p^h − 1)` in absolute value.

**Thresholds (random model, `b = 255`, `λ` ignored).**
- Full alphabet: the method proves the count iff `p^h (4/π)^N ≤ ε·2^N`, i.e. **`h ≤ N·ln(π/2)/ln p = N/391`**, which is `65 %` of the counting
  threshold `h_c = N/255` and `1/6` of the structured threshold `h* = N/64`.
- Sign sector (alphabet `{∅, +, −}`, `E|1 + 2cos θ| = 1.436`): `h_o ≤ (N/2)·ln(3/1.436)/ln p = N/480`, against the prize's `h_o* = N/128`.
- One condition at conductor `d` (half-coset of `n = d/2` points): the method works iff **`n > ln p/ln(π/2) = 391`**, i.e. `d ≥ 1024`. At `d = 512` it
  fails even if every dilate of `μ_{512}` were perfectly equidistributed: the model problem at conductor 512 is sign cancellation by construction.
  At `d = 1024` it works given the first absolute moment, which by Poisson is the weighted count `Σ_{k ∈ 𝔮 ∖ 0} Π_e w(k_e)` of small-integer vectors of
  the ideal lattice `𝔮_{1024}(p)`, random value `((π/2)^{512} − 1)/p ≈ 2^{78}`; a Gaussian majorant of `|cos|` turns this into a theta series whose
  Poisson dual is the absence of dual vectors of norm `≲ 1`, i.e. "no Gauss period of `μ_{1024}` at `p` within `4 %` of its maximum", a weak BGK-type
  statement that is surely true, not provable by the explicit bounds, and not certifiable by enumeration (dual SVP at radius `λ_1/4` in dimension
  `512` has an astronomically large tree). The majorant's cost, `∫M/∫|cos| ≈ 1.13` against the allowance `1.11` at `255` bits, is marginal at `1024`
  and comfortable at `2048`.

**Conclusion for the prize.** Absolute values cannot pass `h = N/391` under any equidistribution hypothesis, the structured threshold is at
`h* = N/64`, and between `h_c` and `h*` the gap fails anyway by the attack. So the conditional theorem lives entirely in the regime `h ≥ h*`,
where the random count is `≪ 1` and B is "no accidents": a first-moment cancellation that no absolute bound sees. The constant `ln(π/2)/ln 2 ≈ 0.65`
is the exact fraction of the counting margin that absolute-value Fourier reaches.

## Experiments requested (for the experiment lane)

One harness, stdlib plus numpy, runtime under three minutes, docstring with the claims, asserts on the numbers.
1. **Sign-sector decomposition (§5½), exact.** `N = 16`, `p ∈ {17, 97}`, `h ∈ {1, 2, 3, 4}`, every `j`; `N = 32`, `p = 97`, `h ∈ {2, 3}`, `j ≤ 8`:
   `A` bad ⟺ (even conditions on `m_A` for `i ≤ ⌊h/2⌋`) and (odd conditions on the signed singleton sum for odd `k ≤ h`).
2. **MDS exactness (§5½).** `N = 16`, `p = 17`, `h ∈ {1, 3, 5}` (`h_o = 1, 2, 3`), all `s`: `Σ_{η≠0} e_s(2cos θ_η) = −2^s C(8, s)` for `1 ≤ s ≤ h_o`
   to `10^{−6}`, and `p^{−h_o} Σ_η e_s = #{pair-free T, |T| = s, odd conditions}` for every `s`.
3. **Rates at toy scale (§5½ accounting), measured.** `N = 32`, `p = 353`, `h = 4`, `s ∈ {4, 6, 8}`: pair-free `T` with the odd
   conditions against `2^s C(16, s)/p²`; completions `D ⊂ μ_16 ∖ S` with `Σ_{y∈D} 2y^i = −p_{2i}(T)`, `i = 1, 2`, against `C(16−s, d)/p²`
   for `d ≤ 2`; and `Σ_{(T, D)}` equal to the direct `bad_j(4)` at `j = s + 2d`.
4. **Fibre factorization for ball windows (§5⅞), exact.** `N = 32`, `p ∈ {97, 353}`, `m = 2` (`W = U_2 = {1, 5, 9, …, 29}`, 8 conditions) and
   `m = 3` (`W = U_3`, 4 conditions): `#{pair-free T, |T| = s, p_k(T) = 0 for k ∈ W} = [Y^s] P_m(Y)^{32/2^m}` with `P_m` the generating
   polynomial of pair-free `F ⊂ μ_{2^m}` with `p_1(F) = 0 mod p`, for every `s`; and `P_2 = P_3 = 1` at these primes (heights: `2^{2^{m−2}(m−1)} < p`
   fails for `m = 3`, `p = 97`, so compute `P_3` directly there and check the identity, not the vanishing).
5. **Wronskian degree drop (§5.95), exact.** `N = 16`, `p = 97`, all pair-free `T` with `|T| ∈ {3, 4, 5}`, `h_o ∈ {1, 2}`: the odd conditions hold
   iff `deg 𝒲 ≤ 2s − 2 − 2h_o`, `𝒲 = σ_T′(Z)σ_T(−Z) − σ_T(Z)σ_T′(−Z)` over `F_p`; and the coefficient of `Z^{2s−2−2i}` equals
   `±2 Σ_{m≤i} (−1)^{i−m} e_{i−m}(S) p_{2m+1}(T)` for `i ≤ 2` (fix the sign from `i = 0`).
6. **Dilation identity and Cauchy bound (§5.97), exact.** `N = 16`, `p = 17`, `h = 2`, every `ξ`: `Z_j(ξ)` equals the cycle-index
   polynomial in `S(ξ), …, S(jξ)` (`e_j` from power sums), and `|Z_j(ξ)| ≤ e·exp(Σ_{m≤200} (1−1/N)^m |S(mξ)|/m)` for `j = 8`.
7. **Log-normal check (§5.97), measured.** `N = 32`, `p ∈ {97, 353}`, `h = 2`, `j = 16`: over all nonzero `ξ`, report the median, the 90th
   and 99th percentiles of `log₂|Z_j(ξ)|`, the mean of `|Z_j(ξ)|²` against `C(32, 16)`, and the fraction of directions carrying 90 % of
   `Σ|Z_j|²`. The claim is median `≪ ½ log₂ C` with the mass in a small fraction.
8. **Diagonal orbit (§5.99), exact.** `N = 16`, `p = 97` (`e = 6`), `h = 2`, ten random `ξ` with `ξ_1 ≠ 0`: `Π_{c∈F_p^×/μ_N} Z(c·ξ; Y)`
   equals `Π_{y∈F_p^×}(1 + Yψ(f_ξ(y)))` coefficientwise; `Σ_c S(c·(mξ)) = W(mf_ξ)` for `m ≤ 5`; `Σ_c |S(c·ξ)|² = (p−1)/N·#{(w,w′) ∈ μ_N² :
   w^m = w′^m, m ∈ supp ξ} + Weil error`, printing the error against `(h−1)√p + 1`.
9. **Exchange lower bound (§5.99), exact.** `N = 16`, `p = 17`, `h = 2`, `j = 4`: `Σ_ξ |Z_j(ξ)|⁴` against `p^h·Σ_d C(16, d)C(16−d, 8−2d)C(8−2d, 4−d)²`
   (must be `≥`) and against the Gaussian `C⁴ + (p^h − 1)·2C²`.
10. **Stickelberger membership (conditional note §9.2)** — *resolved without computation (conditional note §9.4): every element of the Stickelberger ideal has coefficient sum divisible by 128 and `θ_W` has sum 4, so `θ_W ∉ S`; do not run.* *Sharpened in conditional note §9.11: `θ_W` acts on `Cl(Q(ζ_64))[17]` by `9 ≠ 0`, so `θ_W ∉ Ann(Cl⁻) ⊇ S⁻` and principality of `𝔞_W` is a condition on `r`; see item 15.* Original request: `G = (Z/512)^×` (order 256), `θ = Σ_{a∈G} {a/512}·σ_a^{−1}`
    the Stickelberger element, `S` the Stickelberger ideal, generated over `Z` by `512·θ` and `θ_c = (c − σ_c)θ = Σ_a ⌊ca/512⌋ σ_a^{−1}` for `c ∈ G`
    (Washington §6.2). Decide whether `θ_W = Σ_{k∈{1,3,5,7}} σ_k^{−1}` lies in `S`, and in `S + Z·(Σ_a σ_a)`: Hermite normal form of the 257 generator
    vectors in `Z^{256}`, then membership. Report yes/no and, if yes, the coefficients. Then the same for the ball window `U_7 = {k ≡ 1 mod 128}`
    (frequencies `1, 129, 257, 385`), which §5⅞ proves empty by descent, as a control.
11. **Flatness of ternary sequences (conditional note §9.3), search, evidence only.** Over ternary sequences `x ∈ {0,±1}^{256}` of weight
    `250 ≤ s ≤ 255`, minimise the negaperiodic AM–GM defect `D(x) = Σ_{k odd < 512} log₂(s/|Σ_e x_e ζ^{ke}|²)` (equivalently minimise
    `Σ_{τ≠0} C(τ)²`, `C` the negaperiodic autocorrelation) by simulated annealing or tabu search from many random starts, several CPU-hours. Report the
    best `D` found, its `Σ_{τ≠0} C(τ)²`, the sequence, and the distribution of `D` over random sequences for scale. The threshold of interest is
    `D ≤ 3.9` bits (`Σ C² ≲ 1350`); a best value far above it is evidence for the flatness lemma. Also run the same for length 128 (conductor 256,
    weights `≥ 124`) as a calibration where the lemma is known to hold at 255 bits by §9.2.
12. **The window indicator on small class groups (conditional note §9.5), exact, PARI/GP.** For `K_v = Q(ζ_{2^v})`, `v = 6, 7` (`h = 17`,
    `h = 359057`), compute `Cl(K_v)` with its `Z[G]`-action (`bnfinit`, then the action of `σ_u` on the class group generators), and for the interval
    indicators `θ_W = Σ_{k∈W} σ_k^{−1}` with `W = {1}, {1,3}, {1,3,5}, {1,3,5,7}` report `|ker(θ_W | Cl^−)|` and `|θ_W·Cl^−|`. Controls: the Stickelberger
    elements `θ_c` must annihilate `Cl^−`; the norm element must act as zero on `Cl^−`. Also report, for a few primes `p ≡ 1 mod 2^v` of 20–30 bits, whether
    the degree-one prime `𝔭` above `p` is principal and whether `𝔭^{θ_W}` is principal (`bnfisprincipal`). Purpose: the size of `ker θ_W` governs for how many
    primes the edge instance `𝔞_W` is principal; small kernels at `v = 6, 7` are evidence for the pattern at `v = 9`.
13. **`ν(N, p)`, the maximal number of odd-frequency DFT zeros of a pair-free ternary vector (conditional note §9.7).** Exhaustive at
    `N = 32` (supports and signs, `3^{16}` vectors) for primes `p ≡ 1 mod 32` with `b = 7..40` bits (several per bit size); by random and
    annealed search at `N = 64, 128` for `b = 10..60`. Report `ν(N, p)`, the weight attaining it, the heights value `(N/4)log₂(s)/b`, the random
    prediction (solve `#T·C(N/2, m) p^{−m} = 1`), and `2N/b`. Purpose: the constant `c` in `ν ≈ cN/b` and whether `ν` ever exceeds the random
    value; the conjecture (U) is `ν < 2N/b`.

14. **Norm distribution and primes-per-`T` at small conductor (conditional note §9.9).** (a) Random `±1` polynomials, `10^4` per conductor,
    `d = 64, 128, 256, 512, 1024, 2048`: `log₂ N(T) = Σ_{k odd < d} log₂|T(ζ^k)|²` by an FFT of length `2d`; report mean and sd against
    `(d/2)(log₂ s − γ/ln 2) + 0.72` and `√((π²/6 − 1)d/2)/ln 2`, the skewness, and the fraction above `255d/64`; also ternary `T` of weight
    `s = ⌈d/2⌉, ⌈3d/4⌉` (same formulas in `s`). (b) Exact: conductor 32 (`d = 16`), all `±1` polynomials (`2^{16}`), `N(T)` as the exact
    integer resultant with `Φ_{32}`, factored; for every prime `p ≡ 1 mod 32` dividing some `N(T)` record `ν_p(T)` (odd `k` with `T(ζ^k) ≡ 0`
    modulo one fixed prime above `p`); report the distribution over `T` of `#{p : ν_p(T) ≥ m}`, `m = 1, 2, 3`, against the heights bound
    `⌊(d/2)log₂ s/(m log₂ p)⌋`, and the maximal `ν_p` per prime. Purpose: the Dirichlet law for the norm, and the slack of the
    primes-per-`T` bound (it cannot be exceeded; the question is by how much it over-counts).

15. **The class of the prime above `r` in `Q(ζ_64)` and `Q(ζ_128)` (conditional note §9.11), exact, PARI/GP in the nix shell.** `r` = the BLS12-381
    scalar modulus `0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001`. (a) `K6 = bnfinit(polcyclo(64), 1)`; check `K6.cyc == [17]`;
    `P = idealprimedec(K6, r)[1]`; report `bnfisprincipal(K6, P, 0)` (zero or not is the result; nonzero expected with probability `16/17`). Also report
    `bnfisprincipal(K6, Q, 0)` for `Q = nfgaloisapply(K6, s, P)` with `s` the automorphism `x ↦ x^5`, and the ratio of the two classes in `Z/17`
    (it is `ψ(5)^{∓1}`, an element of order 16 in `F_17^*`; this pins the action character empirically against `o026wp`). `bnfcertify(K6)` if it finishes.
    (b) `K7 = bnfinit(polcyclo(128), 1)` (degree 64; GRH-conditional is fine, say so): check `K7.cyc == [359057]`; the class of a degree-one prime
    above `r`, reduced mod 17 and mod 21121. (c) `Q(ζ_256)` only if (a) and (b) both give the zero class. Purpose: a nonzero class in (a) or a nonzero
    21121-part in (b) closes level 512 of B at `r` (conditional note §9.11); the result is `[T]` and is the one computed input at `r` in the chain.

16. **REM statistics of the cyclotomic partitioning instance (conditional note §9.15), measured.** Odd sector, full-weight `t ∈ {±1}^d`, `d = N/2`,
    window `W = {1, 3, …, 2m−1}`, energy `E(t) = (Σ_e t_e a^{ke} mod p)_{k∈W}`, `‖E‖ = max_k min(E_k, p − E_k)`, `a` of order `N`. (a) `N = 64`
    (`d = 32`), `m = 1, 2, 3`, primes `p ≡ 1 mod 64` with `b = 50..60`, 100 primes each: the ground state `‖E‖_min` by meet-in-the-middle (sort the
    `2^{16}` half-sums; for `m ≥ 2` sort on the first coordinate and check the others), normalised `u = (M/2)(2‖E‖_min/p)^m`, `M = 2^{d−1}` (doublets
    removed): mean, median, `P(u > 1)`, `P(u > 2)` against `Exp(1)` (`1, 0.693, 0.368, 0.135`); the ten lowest levels per prime and their spacing
    ratios against Poisson; the near-zero density (count below the `x` where REM expects 20) against `1`. (b) `N = 128` (`d = 64`), `m = 1, 2`,
    `b = 70..80`: sample `2^{24}` configurations and report the density only. (c) Controls: random weights, and random geometric weights `g^e`
    (which share the unit weight and the doublets). Purpose: whether the cyclotomic instance stays REM as `d` grows, and whether for `m > 1` the
    window coordinates of `E(t)` show any correlation (REM predicts none).

17. **Per-line maxima for structured lines at `n = 32` (Ethereum note §10), exact.** `RS[F_p, μ_32, k]`, `k = 16, 8`, every size `m` with `h = m − k ∈ {2, …, 6}`,
    witnesses of size exactly `m` (`terminal-lean` `Chain/Shrink`), syndromes from the moments `M_A[r] = Σ_{a∈A} a^r/z_A′(a)` as in
    `notes/o026_scripts/per_line_20261024/binomial_lines.py`. Lines: (a) all monomial pencils; (b) binomial lines `(x^a, x^b + c·x^d)`, `c ∈ μ_32 ∪ {0}`;
    (c) 10⁴ random lines with coefficients in `μ_32 ∪ {0}` supported on three monomials each. Primes: one ≈ `2^{30}` and BabyBear. Report per `(k, m)` the
    maximum number of distinct bad challenges, the line attaining it, and the ratio to `n·Γ_rung(ρ, g)`, `Γ_rung = max C(N, ρN + 1)` over `1/ρ ≤ N ≤ 1/g`. Purpose:
    whether any structured line exceeds the corrected (G0′) bound, and whether the `h = 2` product `(n/2)·Γ_rung` persists at `n = 32`. `C(32, m)` sets per size
    make (b) heavy; (a) first.
18. **The five axes (Ethereum note §12): harness, and the rung census at `n = 32`, exact.** (a) *Harness* (minutes; next free letter at commit time),
    at `n = 16`, `p = 1073741857`: the orbit law §12.2 on every monomial pencil (`|Bad ∖ {0}| ≡ 0 mod n/gcd(n, a−b)`; the census values 40, 89, 97 as
    whole orbits); the octave law §12.4 (`Bad_8(ℓ) ⊆ Bad_16(π^*ℓ)` for 200 random lines on `μ_8`, `k_8 ∈ {2, 4}`, every `m_8`); the fold identity §12.5(ii)
    and Graeffe §12.5(iii) on random words; the divisibility of §12.3 (every challenge of a two-harmonic line with a `μ_M`-periodic witness complement
    has `M | a − b`); spike lines §12.6 (at least `⌊δn⌋ + 1` bad challenges, the chosen values among them); the 448 closed form (448 distinct
    `e_1(T) ≠ 0` with `ΠT = (−1)^{τ+1}` in `Z[ζ_16]` at `(k, m) = (8, 10)` and `(4, 6)`, equal to the bad count of `(x^k, x^{k+1} + x^{15})`); the §12.7
    arithmetic (127.41 / 133.53 and 157.52 / 170.86 bits; prize menu `log₂Γ_per` 124.1 at `a = 8193`, 251.6 at `a = 8192`). (b) *Rung census at `n = 32`*
    (extends item 17; after 17(a)): for the lines of item 17 and §115's two-term lines with `M ∈ {1, 2, 4}`, `k ∈ {16, 8}`, `h ∈ {2, …, 6}`, give every bad
    challenge its **rung**, the largest `M` such that some witness complement `T` (`|T| = n − m`) is `μ_M`-periodic. Report per line the counts per rung,
    split into free (`gN ≤ 2`) and rigid (`gN > 2`) rungs, and the orbit size; report per `(k, m)` the maxima over lines of the total, of the rigid-rung
    total (does it ever exceed `n`?), and of the ratios to `n + Γ_per` (§12.7 sum form) and `n·Γ_per` (§11 product form). Work in record form (§12.1); for
    monomial pencils and two-term lines only the low records and `ΠT` enter, so a meet-in-the-middle split `μ_32 = μ_16 ⊔ ζμ_16` should suffice. Primes:
    `1073741857` (`≡ 1 mod 32`) and BabyBear. Purpose: whether any line carries positions times shapes (refuting the sum form (G0″)) and whether rigid rungs
    ever carry more than one challenge per point.

19. **The lifting lemma (conditional note §9.45): harness, and the exceptional set at `N = 8`, exact.** (a) *Harness* (minutes; next free letter at commit
    time): over `Z[ζ_8]` and modulo primes `p ≡ 1 (mod 8)`, assert `K_T H_T = 0` and `rank K_T = a` modulo `p` for every `t`-set; for 200 random lines, `T` is an error
    set for `γ` (direct agreement check as in `o026xu`) iff `U_T + γV_T = 0`, `V_T ≠ 0`, and `rank[U_T V_T] ≤ 1` iff `Λ²K_T·π(ℓ) = 0`; for a structured line over
    `Z[ζ_8]` (a monomial pencil), its challenges reduce modulo `𝔭` to the `F_p` line's challenges as in (L). (b) *Exact test of Theorem 1 at `N = 8`*: for
    `k ∈ {2, 4}` and every margin `a ≥ 2`, compute `Λ_mca(8, a; F_p)` exactly over all lines by enumerating Plücker points of `G(2, D)(F_p)` (`D = 4`: about
    `p⁴` points, feasible for `p ≤ 113`; `D = 6`: sample, or restrict to `p = 17`) at `p ∈ {17, 41, 73, 89, 97, 113}` and several larger primes. Theorem 1
    predicts one value `Λ₀(8, a)` for all `p` outside a finite set `E(8, k, a)`. For each prime where the maximum differs, take a maximizing line's family
    `𝒯(ℓ)`, compute a Gröbner basis of `I_𝒯` over `Q(ζ_8)` (Sage or sympy over the cyclotomic field), and check case (E): `π(ℓ)` lies on no component of
    the generic fibre's closure, the saturation `I : p^∞` exceeds `I`, and `p` divides the reported elimination constant. Report `E(8, k, a) ∩ [2, 1000]`
    and `Λ₀(8, a)`. Purpose: the first exact check that every line over `F_p` is a characteristic-0 line except at the primes of an explicit finite set.
    (c) *(A_C) on every line* (Theorem 1′): at `N = 8` exactly and at `N = 16` by sampling and local search over all of `G(2, D)(F_p)`, the maximum of the
    number of distinct bad challenges over **all** lines at several primes `p ≡ 1 (mod N)` between `10³` and `10⁵`. Values stable across primes estimate
    `Λ₀`. Compare with the structured maximum (monomial, pull-back, two-term and Klein lines); a stable gap would be an extremal complex line outside the
    structured families, i.e. a counterexample to the equality form of (A_C). Report the maximizing lines' families and whether they are defined over `Q(ζ_N)`.
## 6. Status

One object, `Z(ξ; Y)` over window directions, carries both structures: the tower decimates `ξ` by frequency shells (Law 2) and the
field acts through `ψ` on the values of the window polynomial (Laws 3, 4). The fold recursion is the shell law; the structured families
are the sets blind to the odd directions; the Fourier barrier is the one-fold butterfly; the Chebyshev line of the 2-adic lanes is the
odd sector with field angles. The odd sector is the sign sector: a signed sum of odd moments over the singletons, empty over `C` by a
one-line argument, exactly random up to the independence degree `h_o` of the window code, and above its own threshold by `σ(δ)N ≥ δ(1−δ)N`
bits while the completion by doubles is below by the same amount. Conjecture B is the first moment over the non-fold directions, descends
exactly along the tower, is not reached by the second moment, and in its sharpest form says that `μ_N ⊂ F_p` has no more `±1` vanishing
sums of odd powers than a random set. In the primes above `p` the window is a subset of the Galois group: ball windows (2-adic congruence classes) descend fibrewise to the one-condition problem at their own conductor and are decided by heights up to conductor 128 at 255 bits, while interval windows are sections of the fibration of primes and carry; the prize window is an interval. The dilation orbit of a direction carries its whole partition function (Newton), generic directions are subexponential, the Fourier mass sits in the rare tilted directions, and B is their cancellation, not their size; grouped by value distribution the first moment is a Laplace sum over the complete weight enumerator of the window code at z_v = 1 + Yψ(v), and B says that enumerator is random-like at that one point. Along the diagonal orbit of a direction the coset partition functions multiply to a Weil-flat function, so the whole group is a theorem and the subgroup is one coset out of e; the fourth moment over directions is 2^{N/2} above Gaussian by exchange quadruples, and every moment over directions is B for a larger alphabet. The prize is not proved.
