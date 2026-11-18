# The split-bialgebra and co-syndrome calculus on `μ_{2^n}`

Working note, 2026-11-18. Companion to `notes/SPARSE_SYNDROME_IDEAL_20261114.md` and
`notes/INDEPENDENT_SCROLL_PICTURE_20261116.md`. Not a numbered round-note result and not a
change to the scoreboard. Harness: `experiments/o026zzab_split_bialgebra_cosyndrome.py`
(stdlib + numpy, PASS). Tags follow `AGENTS.md`.

**Status: nothing here proves the conjecture. The prize is not proved.**

---

## 1. Correction to the single-shift trace reading `[X]` / `[P]`

`[X]` Reading the single affine equation `(A_e + A_o) + z(B_e + B_o) = 0` (the zero shift
`(Λ ⋆ (a + z b))_0 = 0` of `notes/INDEPENDENT_SCROLL_PICTURE_20261116.md` §§66–69) as a bound
past unique decoding or as a discharge of modulo-`p` equidistribution is false.

`[P]` Let `C = RS[F_p, μ_N, k]`, `D = N − k`, error budget `e`, and agreement excess
`a = D − e`. For a fixed split locator `Λ` of degree `e`, agreement of `u_0 + z u_1` with `C`
off the root set of `Λ` is the full `a`-row system

    (Λ ⋆ (s_0 + z s_1))_r = 0,    0 ≤ r < a.

Linearity in `z` bounds the roots *for one fixed `Λ`* by `1` (when `Λ` is not in the vertex
`Λ ⋆ s_0 = Λ ⋆ s_1 = 0`). Summing `1` over the `C(N, e)` split locators yields only the
trivial union bound `C(N, e)`. When `a ≥ 2`, a locator contributes a bad challenge at all only
if the two vectors `Λ ⋆ s_0, Λ ⋆ s_1 ∈ F_p^a` are collinear (`rank[Λ ⋆ s_0 | Λ ⋆ s_1] ≤ 1`),
which imposes `a − 1` polynomial conditions across the window. Every bound beyond `C(N, e)` —
unique decoding, Johnson, and capacity alike — has to act across the window on all supports at
once.

---

## 2. The self-dual split bialgebra and dyadic fiber-rank tomography

Let `N = 2^n` and let `p` be a prime with `N | p − 1`, so `μ_N ⊂ F_p^×` and `2 ∈ F_p^×`. The
word space `ℋ_N := F_p^{μ_N}` carries two mutually dual commutative bialgebra structures,
intertwined by the Fourier transform `ℱ : ℋ_N → F_p[X]/(X^N − 1)`,
`w ↦ S(X) = Σ_{j=0}^{N−1} s_j(w) X^j`, `s_j(w) = Σ_{x ∈ μ_N} w(x) x^j`:

- **Lagrange (Hadamard) algebra `(ℋ_N, ⊙, Δ_*)`:** pointwise product `(u ⊙ v)(x) = u(x) v(x)`
  on the orthogonal idempotents `{δ_x}_{x ∈ μ_N}`. The Hamming weight `wt(w)` is the rank of
  the multiplication operator `f ↦ w ⊙ f`.
- **Fourier (co-syndrome) algebra `(F_p[X]/(X^N − 1), ·, Δ_⊙)`:** multiplication modulo
  `X^N − 1` is cyclic convolution of syndromes, dual to `⊙`:
  `S(u ⊙ v)(X) ≡ N^{−1} S(u)(X) S(v)(X) (mod X^N − 1)`. Because `Σ_{x ∈ μ_N} x^m = 0` for
  `1 ≤ m ≤ N − 1`, the code `RS[μ_N, k]` is the subspace `s_k = … = s_{N−1} = 0`, splitting
  every Fourier series into an unknown gap `S_G(X) = Σ_{j=0}^{k−1} s_j X^j` and a known
  syndrome window `S_W(X) = Σ_{j=k}^{N−1} s_j X^j`.

For any dyadic depth `r ∈ {0, …, n}`, set `M = 2^r` and `s = N / M = 2^{n−r}`. Writing
`w(x) = Σ_{j=0}^{M−1} w_j(x^M) x^j` along `1 → μ_M → μ_N → μ_s → 1` (`x ↦ x^M`) identifies
`ℋ_N` with the product of twisted fiber algebras

    ℋ_N ≅ ∏_{y ∈ μ_s} A_{M, y},    A_{M, y} := F_p[T] / (T^M − y).

Multiplication by `w(y) = Σ_{j=0}^{M−1} w_j(y) T^j` on `A_{M, y}` in the basis
`(1, T, …, T^{M−1})` has the `M × M` `y`-circulant matrix `C_{M, y}(w(y))` whose `(i, col)`
entry is `w_{i−col}(y)` for `i ≥ col` and `y · w_{M+i−col}(y)` for `i < col`.

`[P]` **Theorem 1 (Dyadic fiber-rank tomography).** Let `N = 2^n`, `M = 2^r | N`, `s = N / M`.
1. *Untwisted interleaving.* Whenever `M | k`, `w ∈ RS[μ_N, k]` iff `w_j ∈ RS[μ_s, k/M]` for
   all `0 ≤ j < M`.
2. *Split-rank additivity.* For `s < N` (i.e. `M ≥ 2`), the identity

       wt_{μ_N}(w) = Σ_{y ∈ μ_s} rank_{F_p} C_{M, y}(w(y))

   holds for all `w ∈ F_p^{μ_N}` if and only if `N | p − 1`.
   *Proof.* `T^M − y = ∏_{ξ^M = y} (T − ξ)` splits into `M` distinct linear factors over `F_p`
   for every `y ∈ μ_s` iff `μ_N ⊂ F_p^×`, i.e. `N | p − 1`. Then `A_{M, y} ≅ F_p^M`
   diagonalizes `C_{M, y}(w(y))` over `F_p` as `diag(w(ξ) : ξ^M = y)`, whose rank is the
   exact fiber weight. If `N ∤ p − 1` while `s | p − 1`, some `y ∈ μ_s` is a quadratic
   non-residue in `F_p`, so `T^2 − y` is irreducible at the first step and `C_{2, y}` takes
   only even ranks `{0, 2}`, never `1`. ∎
3. *One binary step (`M = 2`).* `C_{2, y}(u_0, u_1) = [[u_0, y u_1], [u_1, u_0]]` has
   `½ Tr C_{2, y} = u_0` (the even FRI fold, using `2 ∈ F_p^×`) and
   `det C_{2, y} = u_0^2 − y u_1^2 = w(x) w(−x)` (the split hyperbolic spin cone). Fiber
   weights `0, 1, 2` are the origin, the punctured cone `u_0 = ±x u_1`, and its complement.
4. *Full-depth rate-½ duality (`M = k = N/2`).* When `k = N/2` and `M = N/2` (`s = 2`,
   `μ_2 = {+1, −1}`), `RS[μ_2, 1]` consists of constants: `2 s(w) := w(+1) − w(−1)` is the
   syndrome and `w(+1) + w(−1)` is unconstrained modulo `RS[μ_N, N/2]`. Hence

       dist(w, RS[μ_N, N/2]) = min_{a − b = 2 s(w)} (rank_{F_p} C_{N/2, +1}(a) + rank_{F_p} C_{N/2, −1}(b)).

`[T]` Harness claim 1: verified for all `M ∈ {1, 2, 4, 8, 16}` on `μ_{16} ⊂ F_{97}` (400 words
across weights `0..16`), at non-split `p = 41` (`y` of order `8`, ranks `{0, 2}`), and
exhaustively over all `5^4 = 625` words on `μ_4 ⊂ F_5`.

---

## 3. Why Archimedean multiplicity stops at Johnson, and what descends modulo `X^N − 1`

`[D]` Guruswami–Sudan list decoding gains equations beyond Berlekamp–Welch by imposing formal
derivatives `∂_X^a ∂_Y^b Q(x, u(x)) = 0` of order `< r`. In two variables that costs the
Archimedean Taylor triangle `C(r + 1, 2) ~ r^2 / 2` linear conditions per point while yielding
only `r` univariate zeros of `Q(X, P(X))`, producing `√(k N)` and the Johnson wall
`1 − √ρ`. Moreover, `∂_X` does not descend to the group ring `F_p[X]/(X^N − 1)` because
`∂_X(X^N − 1) = N X^{N−1} ≢ 0`.

`[P]` What *does* descend to `Z[μ_N][X]/(X^N − 1)` — over `Z`, with neither `N` nor `p`
inverted — are the coalgebra operations dual to Hadamard powers and group endomorphisms: ring
powers `S(X)^r` and Adams/sign twists `S(X^q)`, `S(−X)`. For `α ∈ μ_N`, put
`e_α(X) := Σ_{j=0}^{N−1} (α X)^j ∈ Z[μ_N][X]/(X^N − 1)`. Since `(α X) e_α(X) ≡ e_α(X)` and
`Σ_{j=0}^{N−1} (α β^{−1})^j = N δ_{α, β}`, we have over `Z`:

    e_α(X) · e_β(X^q) ≡ N δ_{β, α^q} e_α(X)  (mod X^N − 1),
    e_α(X) · e_β(−X)  ≡ N δ_{β, −α}  e_α(X)  (mod X^N − 1).

---

## 4. Universal co-syndrome gap separation and the antipodal pair extractor

Let `w = Σ_{α ∈ E} w_α δ_α` have support `E ⊆ μ_N` with `|E| ≤ e`, let
`Λ(Z) = Σ_{i=0}^e c_i Z^i` vanish on `E`, and set `Λ̃(X) := Σ_{i=0}^e c_i X^{−i}` in
`Z[μ_N][X]/(X^N − 1)`.

`[P]` **Theorem 2 (Co-syndrome gap separation and pair extraction).**
1. *Universal binomial gap identity.* For **every** partition `Z/NZ = W ⊔ G` of the frequencies
   into `S(X) = S_W(X) + S_G(X)` and **every** integer `r ≥ 1`,

       Λ̃(X) · S_W(X)^r ≡ (−1)^r Λ̃(X) · S_G(X)^r   (mod X^N − 1).

   *Proof.* By orthogonality of `{e_α}`, `S(X)^m ≡ N^{m−1} Σ_{α ∈ E} w_α^m e_α(X) (mod X^N − 1)`
   for every `m ≥ 1`. Since `X^{−i} e_α(X) ≡ α^i e_α(X)`, `Λ̃(X) e_α(X) = Λ(α) e_α(X) = 0` for
   all `α ∈ E`, so `Λ̃(S_W + S_G)^m ≡ 0 (mod X^N − 1)` for all `m ≥ 1`. Multiplying the
   `(r − j)`-th identity by `(−1)^j C(r, j) S_G(X)^j` and summing over `0 ≤ j ≤ r − 1`
   telescopes to `Λ̃(X)(((S_W + S_G) − S_G)^r − (−S_G)^r) = Λ̃ S_W^r − (−1)^r Λ̃ S_G^r ≡ 0`. ∎

2. *Stacked co-syndrome Hankel matrix.* For `W = [k, N − 1]` (`D = N − k`) and `G = [0, k − 1]`,
   `supp(S_G^r) ⊆ [0, r(k − 1)]` and `supp(Λ̃) ⊆ [−e, 0]`. Hence for every `r ≥ 1` and every
   frequency `J` in the clean zone

       r(k − 1) + 1 ≤ J ≤ N − 1 − e,

   the coefficient `[X^J](Λ̃(X) S_W(X)^r mod (X^N − 1)) = 0` is a linear equation in
   `(c_0, …, c_e)` with entries homogeneous of degree `r` in `s_k, …, s_{N−1}` over `Z`.
   Stacking `r = 1, 2, …` forms an `R × (e + 1)` matrix `M(s)` of rank `≤ e` at every point of
   `V_e`; when `M(s)` has generic rank `e + 1`, its `(e + 1) × (e + 1)` minors lie in the
   integral sparse-syndrome ideal `I_e(Z)` and bound all `e`-close challenges (structured and
   accidental alike) on any line outside their zero locus by the minor degree.

3. *Completion of the `D = 2e` first-degree law (`[X]` on unrestricted `k + 3`).* At `D = 2e`,
   substituting the `e × e` Hankel minors `c_i(s)` (`deg_s c_i = e`) into the `r = 2` clean
   zone `J ∈ [2k − 1, N − 1 − e]` yields

       N − 2k − e + 1 = 3e − N + 1

   quadratic co-syndrome forms `Φ_J^{(2)}(s) := [X^J](Λ̃(s; X) S_W(X)^2 mod (X^N − 1))` in
   `I_e(Z)` of degree `e + 2` whenever `3e ≥ N`.
   - `[X]` `notes/SPARSE_SYNDROME_IDEAL_20261114.md` §7 conjectured `d_0 = k + 3` with `2`
     forms for all `N = 2^m, D = 2e, e ≥ 2`. All six points tested there satisfied `e ≤ k + 1`
     (`e + 2 ≤ k + 3`, colliding at `(8, 6, 3)` where `k + 3 = e + 2 = 5` and
     `3e − N + 1 = 2`). When `e ≥ k + 2` (rates `ρ ≤ 1/4` from `N = 16` on), `k + 3 < e + 2`
     and `(I_e)_{k+3} = 0`: `[T]` at `(N, D, e, k) = (16, 12, 6, 4)`, `(I_6)_d = 0` across all
     `16` rotation weights for `d ≤ 7 = k + 3`, while at `d = 8 = e + 2` the forms `Φ_J^{(2)}`
     give `3e − N + 1 = 3` linearly independent invariants (weights `3, 4, 5`).
   - `[T]` Across `(8, 6, 3)`, `(16, 12, 6)`, `(16, 14, 7)`, and `(32, 24, 12)`, `Φ_J^{(2)}`
     yields `2, 3, 6, 5 = 3e − N + 1` independent forms in degree `e + 2`. Every `2`-power case
     now tested obeys `d_0 = max(k + 3, e + 2)` with `max(2, 3e − N + 1)` forms (`[C]` in
     general). At `(8, 6, 3)`, `Φ_3^{(2)}(s)` equals the exact `28`-term primitive integer
     quintic of `(I_3)_5` identically in `Z[s_2, …, s_7]` (differing in its `(Q_0, …, Q_3)`
     locator decomposition only by the identically vanishing Hankel row syzygy
     `s_7 (s_4 c_0 + s_5 c_1 + s_6 c_2 + s_7 c_3) = 0`).

4. *Antipodal pair extractor.* In `Z[μ_N][X]/(X^N − 1)`,

       S(X) · S(−X) ≡ N Σ_{{α, −α} ⊆ E} w_α w_{−α} (e_α(X) + e_{−α}(X))   (mod X^N − 1).

   Every singleton error (`α ∈ E, −α ∉ E`) vanishes identically; pair-free words satisfy
   `S(X) S(−X) ≡ 0 (mod X^N − 1)`; and for an arbitrary mixed support with `d_2 ≤ ⌊e/2⌋`
   antipodal pairs and any number of singletons, `S(X) S(−X)` is purely even in `X` and
   annihilated by the degree-`d_2` pair locator `∏_{{α, −α} ⊆ E} (Y − α^2)` on `μ_{N/2}`. Its
   relative support density satisfies `d_2 / (N/2) ≤ e / N` and never doubles.

`[T]` Harness claims 2–4 verify items 1–4, including `(16, 4, 6)` (minor degree `8`, past
unique decoding `5`, and direct line root bound over `F_{97}`) and `(32, 8, 12..13)` (minor
degrees `14, 17`, past unique decoding `11`).

---

## 5. Boundary twist congruence and Graeffe–Bezout dyadic descent

At rate `ρ = 1/2` (`2k = N`), the linear `r = 2` clean zone `[2k − 1, N − 1 − e]` is empty for
`e ≥ 1`. Instead, the window polynomial folds down the `2`-power tower across the dyadic gap
`k = 2^m`. Put `Λ_rev(X) := X^e Λ̃(X) = Σ_{i=0}^e c_{e−i} X^i = c_e ∏_{q=1}^e (1 − x_q X)`.

`[P]` **Theorem 3 (Boundary twist congruence and Graeffe–Bezout descent).**
1. *Polynomial split before cyclic reduction.* For `w = Σ_{q=1}^e u_q δ_{x_q}` (`x_q^N = 1`),
   in the ordinary polynomial ring `Z[μ_N][X]` (without reducing mod `X^N − 1`),

       Λ_rev(X) · S_W(X) = X^k P_L(X) − X^N P_R(X),

   with `deg P_L, deg P_R ≤ e − 1` and zero interior coefficients in degrees `[k + e, N − 1]`.
   In `Z = X^{−1}`, setting `A_{L, R}(Z) := Z^{e−1} P_{L, R}(Z^{−1})` gives the boundary
   congruence

       A_L(Z) ≡ Z^k A_R(Z)   (mod Λ_0(Z)).

   *Proof.* `Σ_{j=k}^{N−1} (x_q X)^j = (x_q^k X^k − x_q^N X^N)/(1 − x_q X) =
   (x_q^k X^k − X^N)/(1 − x_q X)` since `x_q^N = 1`. Multiplying by `Λ_rev(X)` clears every
   denominator `1 − x_q X`, leaving polynomials `P_L, P_R` of degree `≤ e − 1` with
   `A_L(x_q) = x_q^k A_R(x_q)` at each root of `Λ_0`. ∎

2. *Uniform binary step (`k = 2k'`).* Define the Graeffe operator
   `𝒢(Λ)(Y) := (−1)^e Λ(Z) Λ(−Z)` (`Y = Z^2`, `deg_Y 𝒢(Λ) = e`) and the conjugation operators

       𝒯_Λ^+(A)(Y) + Z · 𝒯_Λ^−(A)(Y) := A(Z) Λ(−Z)    (Y = Z^2).

   Whenever `k = 2k'` is even, multiplying `A_L(Z) − Z^{2k'} A_R(Z) ≡ 0 (mod Λ_0(Z))` by
   `Λ_0(−Z)` yields — **with no case split between singletons and antipodal pairs** — two
   congruences at half the gap `k' = k / 2`:

       𝒯_{Λ_0}^±(A_L)(Y) ≡ Y^{k'} 𝒯_{Λ_0}^±(A_R)(Y)   (mod 𝒢(Λ_0)(Y)).

   After `n = log_2 N` steps on `μ_{2^n}`, every split divisor terminates at the support-free
   binomial `𝒢^{∘ n}(Λ_0)(U) = c_e^{2^n} (U − 1)^e` (`U = Z^{2^n}`).

`[T]` Harness claim 5 verifies Theorem 3 on pure singletons, pure antipodal pairs, and mixed
supports on `μ_{16} ⊂ F_{65537}` down all four steps to `(U − 1)^e`.

---

## 6. Unified picture and the exact remaining problem `[D]`

1. **One bound for structured and prime parts together.** Any form `Φ ∈ I_e(Z)` produced by
   this calculus has integer coefficients and vanishes on `V_e` at every split prime `p` at
   once. On any line `s_0 + z s_1` where `Φ(s_0 + z s_1) ≢ 0`, characteristic-0 crystal bad
   challenges and modulo-`p` accidents are bounded simultaneously by `deg Φ`, with no
   equidistribution hypothesis.
2. **Where the 1-slot operators stop.** Stacking linear-in-`Λ̃` clean zones across
   `1 ≤ r ≤ ⌊(1 − δ)/ρ⌋` gives `Σ_r (1 − δ − rρ) N ≈ (1 − δ)^2 N / (2ρ)` equations against
   `δ N + 1` locator unknowns, crossing unique decoding for `ρ < 1/2` up to
   `(1 − δ)^2 = 2ρδ` and contributing `0` rows at `ρ = 1/2` for `r ≥ 2`. Naive iteration of
   `𝒢^{∘ n}` doubles `s`-degree at each step to `e · 2^n = e N`, whereas in the list-decoding
   regime `a = D − e ≪ e` the true cut-out scale (`notes/SPARSE_SYNDROME_IDEAL_20261114.md`
   §12) is `~ C(N, e)^{1/a} ≈ 2^{H_2(δ)/η}`.
3. **The remaining step.** Lift Theorem 2 from the 1-slot quotient `Z[X]/(X^N − 1)` to the
   `d`-slot symmetric tensor torus `Z[X_1, …, X_d]^{S_d} / (X_i^N − 1)` (the polarization ring
   of `I_e`), using the conjugation `𝒯^±` across slots to construct integral forms of degree
   `d ≲ C(N, e)^{1/a}` whose common zero set contains no line outside `V_e ∪ Sec_a(C)`.
   **The prize is not proved.**
