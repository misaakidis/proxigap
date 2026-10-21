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

## 6. Status

One object, `Z(ξ; Y)` over window directions, carries both structures: the tower decimates `ξ` by frequency shells (Law 2) and the
field acts through `ψ` on the values of the window polynomial (Laws 3, 4). The fold recursion is the shell law; the structured families
are the sets blind to the odd directions; the Fourier barrier is the one-fold butterfly; the Chebyshev line of the 2-adic lanes is the
odd sector with field angles. Conjecture B is the first moment over the non-fold directions, descends exactly along the tower, and
is not reached by the second moment. The prize is not proved.
