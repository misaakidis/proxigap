# DRAFT for the gate — (Refl) at level 4: the Lucas-sequence reading (a-ladder, step-down lemmas, the bridge, the coincident polynomial)

*Session of 2026-10-04, in parallel with the main draft `DRAFT_refl4_20261002.md` (whose numbering and notation — §7, §8, §52 — this note
uses and does not touch). **Ungated; no lane has read it.** Tags are the author's own estimate. Scripts: `notes/o026_scripts/refl4_20261002/lucas_*.py`
(scratch; each runs in seconds; not yet a harness). `t = ζ_{2n}`, `σ_i = t^{k_i}`, `k_i ≡ 1 \pmod 4`, `y_i = σ_i + σ_i^{−1}`, `n_1 = 2m + 1`;
`v` is the valuation with `v(1 − t) = 1`, `v(2) = n`; `ν` the one with `ν(2) = 1`. **The prize is not proved.***

---

## L0. The dictionary: everything in sight is a Lucas sequence in one variable `[P]`

Put `y := t + t^{−1}` and let `V_k(y) = t^k + t^{−k}`, `U_k(y) = (t^k − t^{−k})/(t − t^{−1})` be the Lucas sequences with parameters `P = y`, `Q = 1`
(the Dickson/Chebyshev polynomials `V_k = 2T_k(y/2)`, `U_k = U_{k−1}^{Cheb}(y/2)`). Then, for every configuration,

- `y_i = V_{k_i}(y)`, `z_i := σ_i − σ_i^{−1} = (t − t^{−1})\,U_{k_i}(y)`, `w_i := τy_i = i\,z_i`, `c_i = y_i^2 − 2 = V_{2k_i}(y)`;
- the **fold** is the Lucas doubling `V_{2k} = V_k^2 − 2` (the rung ladder `n_0 → n_0/2 → ⋯` is the doubling formula iterated), and the
  three-term tie of 11.5 is `V_{k+l} = V_kV_l − V_{k−l}`;
- the **bridge** between the two sequences is the Pell identity `V_k^2 − (y^2 − 4)\,U_k^2 = 4`, i.e. `y_i^2 − z_i^2 = 4` (the hyperbola of 52.1), i.e.
  `y_i^2 + w_i^2 = 4` (the circle); the quarter turn `τ` is `(y, w) ↦ (w, −y)` and **exchanges the `V`-sequence with the `U`-sequence**;
- the deep hole is a term of the same sequence, `\sqrt2 = V_{n/4}(y)` (`ζ_8 = t^{n/4}`), so a chord from it is a *difference of two `V`'s*, and
  `V_a − V_b = (A − A^{−1})(B − B^{−1})`, `A = t^{(a+b)/2}`, `B = t^{(a−b)/2}`: a product of two `U`-type factors at half index. With `a = n/4`
  even and `b = k_i` odd, `A, B ∈ μ_{4n}` and `A − A^{−1} = A^{−1}(t^{a+b} − 1)` is an associate of `π = t − 1`. Hence
  > **`𝔏_ε(C) := ∏_i(ε\sqrt2 − y_i) = π^{2n_1}·(\text{cyclotomic unit})`, `ε = ±1`** — the Pell vector of §52 is `(b, a) = ((𝔏_+ + 𝔏_−)/2,\ (𝔏_+ − 𝔏_−)/(2\sqrt2))`,
  > and its two components are, up to the fixed power of `π`, units.
  (`𝔏_+ = ω^{−n_1}∏_i(ω − σ_i)(ω − σ_i^{−1})`, `ω = ζ_8`: the `2n_1` chords from one deep hole, each of valuation `1`; this is 8.2 chord by chord.)

## L1. The a-ladder is multiplication in the Pell plane `[P]`; `[T]` (`lucas_ladder.py`, `n = 32`)

Adding an unpaired pair of `y`-value `η` sends `∏(Y − y_i) = Y a(Y^2) + b(Y^2)` to `(Y a + b)(Y − η)`, i.e. at `Y^2 = 2`
> **`(a, b) ↦ (b − ηa,\ 2a − ηb)`**, `M(η) = −η·1 + J`, `J = \begin{pmatrix}0&1\\2&0\end{pmatrix}`, `J^2 = 2`.

So the ladder is multiplication by `\sqrt2 − η` in `ℤ[ζ][J] ≅ ℤ[ζ]^2`; `\det M(η) = η^2 − 2 = c`, `\operatorname{tr} M(η) = −2η`, and `M(η)` satisfies the Lucas
characteristic polynomial `X^2 + 2ηX + c` with roots `−η ± \sqrt2`. For `k` coincident points the Pell vector *is* a Lucas sequence in the multiplicity:
`a_k = U_k(−2η, c)`, `b_k = \tfrac12V_k(−2η, c)`, `b_k ± \sqrt2a_k = (±\sqrt2 − η)^k`. The two velocity combinations of §52 are `Q_1 = e_1a + b`, `Q_2 = e_3a + e_2b`.
`[T]`: on random `7`-configurations of the `32`-gon the ladder from `(0, 1)` equals `(a(2), b(2))` and `b^2 − 2a^2 = ∏c_i` exactly.

**L1.1 The unit form of the ladder** `[P]`. Put `u_i := (\sqrt2 − y_i)/(−\sqrt2 − y_i)` and `u := ∏_iu_i = 𝔏_+/𝔏_−` (this is `(−1)^{n_1}B` of 7.2 at `Y = \sqrt2`).
The ladder is *multiplicative* in `u` and *additive* in the rapidity `\operatorname{artanh}(y_i/\sqrt2)`: `u = (−1)^{n_1}e^{−2Σ_i\operatorname{artanh}(y_i/\sqrt2)}`.
Each `u_i` is a cyclotomic unit, and `2`-adically `u_i − 1 = −2\sqrt2/(y_i + \sqrt2)` has `v(u_i − 1) = 3n/2 − 2` (`[T]`: `46` at `n = 32`): **the units of
the ladder are all `≡ 1` to depth `3n/2 − 2`**, far deeper than anything the configuration itself produces at the first digits.

## L2. The certificate polynomial as four chord products, and as a unit equation `[P]`; `[T]` (`lucas_fourterm.py`)

Substituting `a = (𝔏_+ − 𝔏_−)/(2\sqrt2)`, `b = (𝔏_+ + 𝔏_−)/2` into 52.2 (`G = Q_2τQ_1 + τQ_2Q_1 + 2(n_1−1)Q_1τQ_1`, with `𝔏'_{ε} := 𝔏_{ε}(τC) = ∏_i(ε\sqrt2 − w_i)`):
> **`8G = Σ_{ε,ε'∈\{±1\}} εε'\ 𝔏_ε(C)\,𝔏'_{ε'}(τC)\,ℛ_{εε'}`,**
> `ℛ_{εε'} = (e_3 + ε\sqrt2e_2)(τe_1 + ε'\sqrt2) + (τe_3 + ε'\sqrt2τe_2)(e_1 + ε\sqrt2) + 2(n_1 − 1)(e_1 + ε\sqrt2)(τe_1 + ε'\sqrt2)`

(`e_k = e_k(y)`, `τe_k = e_k(w)`). The four products are the chord products from the four deep holes, `ε\sqrt2 ↔ ζ_8, ζ_8^5` to `C` and `ε'\sqrt2 ↔ ζ_8^7, ζ_8^3`
to `τC` — the last sentence of 52.2 written out. Writing `ℛ_{εε'} = A + ε\sqrt2B + ε'\sqrt2C + 2εε'D`: `D = e_2 + τe_2 + 2(n_1 − 1) = 2Λ_σ` (the `𝒦_{22}` of 52.2),
`B = e_2τe_1 + τe_3 + 2(n_1−1)τe_1`, `C = e_3 + e_1τe_2 + 2(n_1−1)e_1`, `A = e_3τe_1 + e_1τe_3 + 2(n_1−1)e_1τe_1`.

**L2.1 Unit-equation form** `[P]`. Dividing by `𝔏_−𝔏'_−`:
> **`G = 0 ⟺ ℛ_{++}\,u\,u' − ℛ_{+−}\,u − ℛ_{−+}\,u' + ℛ_{−−} = 0`, `u = 𝔏_+/𝔏_−`, `u' = τu`:**
*a Möbius relation between two cyclotomic units, with coefficients the first three moments of the configuration and of its quarter turn.* At the horizon
(`n_2 = 0`) the same substitution in `Q_2 + (n_1−1)Q_1 = 0` gives `u = (α − \sqrt2β)/(α + \sqrt2β)`, `α = e_3 + (n_1−1)e_1`, `β = e_2 + n_1 − 1`: the unit must be
the Cayley transform of the moment vector. This is the Diophantine shape of the problem — a unit equation — but the coefficients move with the configuration,
so the classical finiteness theorems for unit equations (fixed coefficients) do not apply as they stand.

**L2.2 What the four-term form shows and does not** `[T]`. At `n = 32`, `n_1 = 7` (four configurations): each of the four terms has valuation `96`, their alternating
sum `236 = 3n + 140`: **`140` units of cancellation among four terms** — the second-order tie of 7.4 in these coordinates. Expanding `u = 1 + δ`, `u' = 1 + δ'`
(`v(δ), v(δ') ≥ 3n/2 − 2`) gives `8G/(𝔏_−𝔏'_−) = 16Λ_σ + δ(2\sqrt2C + 8Λ_σ) + δ'(2\sqrt2B + 8Λ_σ) + δδ'ℛ_{++}`; the three correction terms have naive valuations
near `100` and the whole has `236`, so the cancellation is *inside the corrections*, not between `16Λ_σ` and them. The form is exact and symmetric; it does not resolve the tie.

## L3. Step-down lemmas in `n_1`: only the antipodal one is exact `[P]`/`[T]` (`lucas_ladder.py`, `n = 32`)

**L3.1 Step-down 0 (antipodal pair)** `[P]`. `M(−η)M(η) = (2 − η^2)·1 = −c·1`: *merging an antipodal pair multiplies the Pell vector by its own Pell norm.* Hence the
exact rule 7.5, `G_{n_1}(C ∪ \{y, −y\}) = −c^2\,G_{n_1−2}(C)` (`[T]`: exact on the `32`-gon).

**L3.2 Step-down `r` (a pair that becomes antipodal after `r` folds)** `[T]`. Pairs `(k, k + n/2^r)`: `r = 1` is the `τ`-pair `\{σ, iσ\}` (whose folded `c`-values are
antipodal, `c_2 = −c_1`), `r = 2` is `\{σ, ζ_8σ\}`, `r = 3` is `\{σ, ζ_{16}σ\}`. Tested whether `G_5(\text{rest})` divides `G_7(\text{rest} ∪ \text{pair})` in `ℤ[ζ_{64}]`
(exact division via the norm), six admissible instances each: `r = 1`: divides in `4/6`, `r = 2`: `3/6`, `r = 3`: `0/6`; a coincident pair `(k, k)`: `0/4`. Where it divides, the
quotient has no recognisable form and its valuation varies (`8, 16, 24`) while `v(G_7) = 140` throughout (§5). So
> **there is no exact step-down other than the antipodal one**: a pair that collides at a lower rung is a zero of the certificate *function* at that rung
> (71.2 (1)), not a factor of the certificate *value* at the horizon.
This makes 7.5's remark ("for `n_1 ≥ 7` there is no such factorisation") precise and extends it to the `τ`-pair; route 7.6 (ii) in its naive form is closed.

## L4. The coincident configuration: Lucas sequences in the multiplicity, and a polynomial in `V_4(y)` `[P]`/`[T]` (`lucas_coinc.py`, `lucas_coinc_lambda.py`; `n_1 ≤ 19`, seconds)

All `n_1 = 2m + 1` unpaired points at one free `σ` (a `2`-adic or complex variable; `y = σ + σ^{−1}`, `w = i(σ − σ^{−1})`, `y^2 + w^2 = 4`). Then `𝔏_ε = (ε\sqrt2 − y)^{n_1}`,
`𝔏'_{ε'} = (ε'\sqrt2 − w)^{n_1}`, `e_k = \binom{n_1}{k}y^k`, and L2 reads
> **`Γ_{n_1}(σ) := G(σ, …, σ) = \tfrac18Σ_{ε,ε'}εε'\,(ε\sqrt2 − y)^{n_1}(ε'\sqrt2 − w)^{n_1}\,ℛ_{εε'}(y, w)`** `[P]`
— four `n_1`-th powers of the chords from the four deep holes to `σ` and `iσ`: four Lucas sequences in the multiplicity. Computed exactly in `ℤ[ζ_8][σ^{±1}]`:

**L4.1 Shape** `[P]` for the symmetry, `[T]` for the rest (`n_1 = 3, 5, …, 19`). `Γ_3 = 0`. For `n_1 ≥ 5`,
> **`Γ_{n_1}(σ) = −(yw)^3\,Π_{n_1}(Λ)`, `Λ := σ^4 + σ^{−4} = V_4(y) = y^4 − 4y^2 + 2`,** `Π_{n_1} ∈ ℤ[Λ]` of degree `m − 1 = (n_1 − 3)/2`,
> leading coefficient **`(−1)^m\,2^9\binom{m+1}{3}\binom{m+2}{3}`** (`m = 2..9` checked), `Π_{n_1} = (\text{content})·P_{n_1}` with `P_{n_1}` primitive and **irreducible over `ℚ`**.
On the unit circle `σ = e^{iθ}`: `Γ_{n_1} = 8\sin^3(2θ)\,Π_{n_1}(2\cos 4θ)`. *Why `Λ`:* `G` is odd under each of the reflection `σ ↦ σ^{−1}` (`w ↦ −w`), the antipode
(`y ↦ −y`) and the quarter turn (`(y,w) ↦ (w,−y)`) — `a` is even and `b, e_1, e_3, Q_1, Q_2` odd in the points for `n_1` odd — and so is `yw`; the quotient is
invariant under the dihedral group of the square acting on `σ`, whose invariant is `Λ`. The factor `−(yw)^3 = i(σ^2 − σ^{−2})^3` carries the forced triple zeros at
`σ^4 = 1` — the bottom zeros `3, 3, 3` at `t = 1, −1, ±i` — and nothing else is forced.

| `n_1` | `P_{n_1}(Λ)` (primitive) | content | roots `Λ` (all real, all `> 2`) |
|---|---|---|---|
| 5 | `Λ − 62` | `2^{11}` | `62` |
| 7 | `5Λ^2 − 1196Λ + 9876` | `−2^{12}` | `8.564, 230.64` (`= (598 ± 32\sqrt{301})/5`) |
| 9 | `5Λ^3 − 3234Λ^2 + 85308Λ − 340696` | `5·2^{12}` | `4.895, 22.47, 619.4` |
| 11 | `35Λ^4 − 50088Λ^3 + 3004104Λ^2 − 34043040Λ + 87268400` | `−5·2^{11}` | `3.693, 10.22, 48.27, 1368.9` |
| 13 | `35Λ^5 − 97122Λ^4 + 11270008Λ^3 − 263755536Λ^2 + 1784582896Λ − 3337160608` | `7·2^{12}` | `3.128, 6.624, 18.94, 91.54, 2654.7` |
| 15 | `21Λ^6 − 102852Λ^5 + 20873580Λ^4 − 873537760Λ^3 + 11488163760Λ^2 − 54020983872Λ + 79197973824` | `−7·2^{14}` | `2.811 … 4687.6` |
| 17 | `105Λ^7 − 845826Λ^6 + … − 16084936964992` | `3·2^{14}` | `2.614 … 7713.4` |

The smallest root tends to `2` from above (the coincident point approaches the deep hole, `Λ = 2 ⟺ y^2 = 2`), the largest grows like `n_1^4`. **No root has `|Λ| ≤ 2`:
the coincident configuration is a certificate at no point of the unit circle** (trivially inadmissible, but the location of its zeros is what matters next).

**L4.2 Where the zeros are, `2`-adically** `[T]` (`n_1 ≤ 19`). The Newton polygon of `Γ_{n_1}(1 + ρ)`: `3` roots at `ν(ρ) = 1` (`σ = −1`), `6` at `ν = 1/2` (`σ = ±i`), and
**all `4(n_1 − 3)` remaining roots at `ν(ρ) = 1/4`**: on the circle of rung `4`, the deep-hole rung. Finer, from the Newton polygon of `P_{n_1}(μ − 2)`, `μ = Λ + 2 = (y^2 − 2)^2
= σ^{−4}(σ^4 + 1)^2`, with `ν(σ − ζ) = ν(σ^4 + 1) − 2 = ν_2(μ)/2 − 2` for the nearest primitive `8`-th root `ζ`:

| `n_1` | `ν_2(μ)` of the roots (multiplicity in `Λ`) | `ν(σ − ζ_8)` |
|---|---|---|
| 5, 7 | `6` (all) | `1` |
| 9, 11 | `13/2` (2), `6` (rest) | `5/4`, `1` |
| 13, 15 | `6` (3, 4), `11/2` (2) | `1`, `3/4` |
| 17, 19 | `7` (2), `6` (3, 4), `11/2` (2) | `3/2`, `1`, `3/4` |

So every non-forced zero of the coincident certificate function is **attached to a deep hole**: `ν(σ − ζ_8) ∈ \{3/4, 1, 5/4, 3/2\} > 1/4 = ν(ζ_8 − 1)`, i.e. `y ≡ \sqrt2` to the
first digit beyond `\sqrt2` and not to the second (`y^2 − 2 = 8ξ`, `ν(ξ) ∈ \{−1/4, 0, 1/4, 1/2\}`). In particular
> **(Steep) holds for the coincident configuration at every horizon `n_0 ≥ 8`**: no zero in the annulus `0 < ν(ρ) ≤ 1/n_0`; all zeros sit at rungs `≤ 4`.
Since `k_i ≡ 1 \pmod 4` makes every admissible configuration fold at rung `4` to the deep-hole fibre `\{±ζ_8\}` (a single reduced point, 68.4), `Γ_{n_1}` is the
**rung-`4` model of every configuration**; the attached roots of §68 at that rung are, in the coincident limit, exactly the roots of `P_{n_1}`.

**L4.3 Diophantine reading** `[P]`/`[D]`. `Π_{n_1}(Λ) = 0` is the exponential equation `ℛ_{++}u_0^{n_1}u_0'^{\,n_1} − ℛ_{+−}u_0^{n_1} − ℛ_{−+}u_0'^{\,n_1} + ℛ_{−−} = 0` in the units
`u_0 = (\sqrt2 − y)/(−\sqrt2 − y)`, `u_0' = τu_0`, with coefficients quadratic in `y, w`: its solutions are the real algebraic numbers `Λ > 2` of the table (`ℚ(\sqrt{301})` for
`n_1 = 7`), never roots of unity (archimedean: `|Λ| > 2`; `2`-adic: `Λ ≡ −2 \pmod{2^{11/2}}`, attached). The Lucas-sequence step-down `V_{2k} = V_k^2 − 2` says that the
configuration folded twice, `Λ = V_4(y)`, is the only variable the coincident certificate sees — the quarter-turn and reflection symmetries quotiented out, as in 63.1.

## L6. The series that gives the accident mass exactly, and the series that gives it in expectation `[P]`/`[T]` (2026-10-04; `budget_series.py`, about a minute)

*Asked which geometric or infinite series gives the budget and the accidents exactly.* Two series, one per side of the norm identity 28.1.

**L6.1 Exact, per configuration (the archimedean side)** `[P]`; `[T]`. With `c = ±1` (checked on four configurations) the resultant formula 29.1 splits by the modulus of the roots:
> **`Σ_p a_p(C)\log p = n\,m(G''_C) − w_0\log 2 + Σ_{|α|>1}\log|1 + α^{−n}| + Σ_{|α|<1}\log|1 + α^{n}| + Σ_{|α|=1}\log|2\cos(nφ_α/2)|`,**
`m(G'') = Σ_{|α|>1}\log|α|` (Jensen), `α = e^{iφ_α}` on the circle. Expanding `\log(1 + x) = Σ_{k≥1}(−1)^{k−1}x^k/k`: the roots off the circle give the **geometric-type series
`Σ_k(−1)^{k−1}P_{nk}/k`** in their waves (`P_j` the power sums of the roots or their reciprocals inside the disc), the roots on the circle give the **Fourier series
`Σ_k(−1)^{k−1}\cos(nkφ)/k`** of `\log|2\cos(nφ/2)|`. `[T]` (`n = 32, 64, 128`, four configurations, twelve cases): the identity holds to five decimals against the exact factored norms.
Sizes for `[1,5,9,13,17]`: Mahler term `23.0, 46.0, 92.1`; `−w_0\log 2 = −58.2`; off-circle waves `35.1, 34.2, 32.3` (bounded, converging slowly: partial sums `50.2, 26.0, 30.4, 33.0, 34.4`
at `K = 1, 2, 4, 8, 16` for `n = 32`, because the inside roots reach `|β| = 1.0000`); circle term `36.7, 28.9, 15.3`; accident mass `36.6 = 8\log 97`, `50.9 = 8\log 577`, `81.5 = 8\log 26497`.
**Most roots lie on the unit circle and many are not roots of unity** (`200` of `260`, of which `56` are not roots of unity; `624` of `708`, `380`; `293` of `468`, `181`; `304` of `492`, `140`):
their Fourier term is what moves from rung to rung (`[1,37,9,13,17]`: `−4.8, 63.1, 15.6` against accidents `∅, 641^{16}, 2113^8·248447^8`). The circle term is *not* `\log 2` times a count
of `2`-power roots (`36.7` vs `11.1`), and the off-circle roots do *not* pair exactly as `α ↔ 1/\bar α`. So the series is exact, its leading term is the Mahler measure, its correction is
bounded in `n` but oscillating, and it is geometric only in the off-circle part.

**L6.2 In expectation, per prime (the non-archimedean side)** `[P]` for the identities, `[C]` for the model. `a_p = Σ_{𝔭|p}f·Σ_{j≥1}\mathbf 1[𝔭^j \mid G''(ζ)]` (Legendre's form). Under one
draw per prime ideal with equidistribution at every level `𝔭^j` (Conjecture IV, all levels), **`E[a_p] = n\,Σ_{j≥1}p^{−fj} = n/(p^f − 1)`** — the geometric series in `1/N𝔭`, which
corrects 70.3's `n/p^f` by the higher multiplicities. Summed with weight `\log p`, the expected mass is the logarithmic derivative of the Dedekind zeta function of `ℚ(ζ_{2n})`,
`Σ_𝔭\log N𝔭\,Σ_jN𝔭^{−js} = −ζ_K'/ζ_K(s)`, at `s = 1` — divergent, and cut off by the height: a prime can divide `G''(ζ)` only if `N𝔭 ≤ H_C := |N_C|/2^{w_0}`, and Mertens for `K` gives
`Σ_{N𝔭≤H}\log N𝔭/(N𝔭 − 1) = \log H + O(1) = n\,m(G'') − w_0\log 2 + O(1)`: **Mertens on the prime side equals Jensen on the archimedean side**; the two series agree on the conserved
total and on nothing finer. The prize prime's term is one Euler factor, `n\log q/(q − 1)` per configuration, i.e. `B_q ≈ |𝒞|\,n/(q − 1)`; the `−1` is the geometric series of the
multiplicities. What is not in either series is the *distribution* over primes for a given configuration (the Frobenius orbits of `8` of 35.2 make the accidents come in packets of
`8\log p`), which is the content of Conjecture IV.

**Nothing here bounds anything at the prize parameters. The prize is not proved.**

## L7. The mechanisms, symbolically: weights, the fold, the shallow regime proved, the deep regime reduced to a derivative bound `[P]`/`[D]`/`[T]` (2026-10-04; `lucas_moebius_terms.py`, four evaluations at horizon `64` via `census32.py`'s routines)

*Asked to continue symbolically and understand the mechanisms. Notation: `n` the horizon, `t = 1 + x`, `g_C = G''_C ∈ ℤ[C_{2n}]` the polygon certificate with collapse expansion `Σ_j c_j x^j`, `w_0 = \min\{j : c_j \text{ odd}\}`; `v` in `π`-units (`v(2) = n`), `ν` with `ν(2) = 1`.*

**L7.1 (Steep) is automatic below the horizon; its content is the deep regime** `[P]`. Give the term `2^a x^j` the weight `an + j`; by Lemma 9.2 the valuation of `g(ζ_{2n})` is the least weight present when the lightest term is unique. If `w_0 < n`, the term `x^{w_0}` has weight `w_0`, every term with `j < w_0` has `v_2(c_j) ≥ 1` hence weight `≥ n > w_0`, and every term with `j > w_0` has weight `≥ j > w_0`: the lightest term is unique and `v(g(ζ_{2n})) = w_0`. So **(Steep) is a one-line theorem whenever `w_0 < n`**, i.e. whenever the degeneration count stays below the horizon. The whole difficulty is the regime `w_0 ≥ n`, where `G''(ζ_{2n})` is divisible by `2^{⌊w_0/n⌋}` and the question is the exact power; `⌈w_0/n⌉` is the number of `2`-adic digits in play (68.2). Every configuration of the `32`-gon is deep (`w_0 ≥ 84 > 32`).

**L7.2 The weighted group ring and the fold** `[P]`. Let `A_m^{(r)} := (ℤ/2^r)[x]/((1+x)^{2m} − 1)` with weight `w_m(2^a x^j) = am + j` (the valuation at a generic point of the circle of rung `m`, in `π_m`-units). By Kummer, `(1+x)^{2m} − 1 = Σ_{j≥1}\binom{2m}{j}x^j` has `w_m(\binom{2m}{j}x^j) = m(\log_2 2m − v_2 j) + j ≥ 2m`, with equality exactly for `j ∈ \{m, 2m\}`: the fold relation is **`x^{2m} + 2x^m + (\text{heavier}) = 0`**, homogeneous of weight `2m` in its two lightest terms. Hence reduction modulo `t^{2m} − 1` (folding the polygon) replaces every term by terms of weight `≥` its own: **folding never lowers the term-weight**, and the fold `g ↦ g^{(m)} := g \bmod (t^{2m} − 1)` fixes `c_j` for `j < m` modulo `4`, for `j < m/2` modulo `8`, … (66.1, 68.1) — the digit `a + 1` of `c_j` is a property of the configuration modulo `2m` for `j < 2m/2^a`.

**L7.3 Step (b) of the induction, proved in the shallow regime** `[P]`. Let `C` be admissible at horizon `n`, let `m < n` be a rung at which the folded configuration `C^{(m)}` (positions modulo `2m`) is non-colliding — hence admissible at horizon `m` — and assume the theorem at horizon `m` for `C^{(m)}`: in `g^{(m)} := g_{C^{(m)}}` the term `x^W`, `W := w_0(C^{(m)})`, is the unique term of `m`-weight `≤ W`. **If `W < 2m`, then `g_C` has no zero on the circle of rung `m`.** *Proof.* A term `2^a x^j` of `g_C` with `am + j ≤ W` has `j ≤ W − am < 2m/2^a` for every `a ≥ 0` (for `a = 0, 1` because `W < 2m`; for `a ≥ 2` because `W − am < 0`), so by L7.2 its coefficient agrees with that of `g^{(m)}` modulo `2^{a+1}`. Hence the terms of `m`-weight `≤ W` of `g_C` and of `g^{(m)}` coincide: `x^W` is the unique lightest term of `g_C` in the `m`-weighting. The function `r ↦ \min_j(ν(c_j) + jr)` (the Newton polygon read as a function of `ν(x) = r`) therefore has the single minimiser `j = W` at `r = 1/m` and, by continuity in `r`, on both sides of it; its slope does not jump at `r = 1/m`, so no root of `g_C(1 + x)` has `ν(x) = 1/m`. ∎ So **in the shallow regime the induction on the horizon closes by itself**: the theorem for the folded configuration at its own horizon, transported by the fold law, forbids both exact and near zeros on the circle. At the top rung `m = n` this is L7.1 again (`W = w_0 < 2n` is the case `r = 2` of 66.2).

**L7.4 The deep regime, reduced to a derivative bound** `[P]` for the reduction, `[D]` for its meaning. When `W ≥ 2m` the fold law does not reach all terms of weight `≤ W` (it gives the second digit only below `m`, and `2x^j` with `m ≤ j ≤ W − m` is unseen). Write exactly `g_C = g^{(m)} + (t^{2m} − 1)R`. Since `w_m(t^{2m} − 1) = 2m`, **the conclusion of L7.3 holds as soon as `w_m(R) > W − 2m`.** Expanding `t^{2mq} − 1 = q(t^{2m} − 1) + \binom q2(t^{2m}−1)^2 + ⋯` gives `R = R_0 + (t^{2m} − 1)R_1 + ⋯` with the **binomial fibre-moments of the certificate along the fold**
> `R_s := Σ_e \binom{q_e}{s+1}\,g_e\,t^{e \bmod 2m}`, `q_e := ⌊e/2m⌋`,
so (b) at rung `m` holds if `w_m(R_s) > W − 2m(s+1)` for all `s ≥ 0`. Writing `k_i = 2mK_i + κ_i` (`0 ≤ κ_i < 2m`) and `e = α·k` for the monomials `σ^α` of the universal certificate `Φ`, `q_e = Σ_iα_iK_i + ⌊α·κ/2m⌋`, hence
> **`R_0 = Σ_i K_i·(σ_i∂_iΦ)(t^κ) + \mathrm{Carry}(t^κ)`, `\mathrm{Carry} := Σ_αΦ_α⌊α·κ/2m⌋\,t^{α·κ}`:**
the first fibre-moment is the sum of the **point-derivatives of the certificate at the folded configuration, weighted by the lifts `K_i`** (the velocities, invisible to the fold), plus a carry term that depends only on the folded configuration. Since the lifts are arbitrary, the sufficient condition at `s = 0` is `w_m((σ_i∂_iΦ)(C^{(m)})) > W − 2m` for every point `i`, and `w_m(\mathrm{Carry}) > W − 2m`: **the certificate's derivative along any one of its points is at most two folds shallower than the certificate itself, at an admissible configuration on its own horizon.** This is 63.3's Hensel inequality in finite form, and it is where the proof has to go. Sanity check on the fundamental case: for `n_1 = 5`, `σ_i∂_iΦ/Φ = Σ_{l≠i}σ_i/(σ_i + σ_l) + σ_i∂_i𝒮/𝒮`, and `w_m(Φ/(σ_i+σ_l)) = W − 2^{v_2(k_i−k_l)} ≥ W − m/2 > W − 2m` because an admissible pair collides below its horizon; the `𝒮` term costs at most `20`, harmless for `m ≥ 16` (and rungs `4, 8` are degenerate for every configuration anyway).

**L7.5 The exact-zero law, corrected and proved in one direction** `[P]`/`[T]`. At a primitive `2m`-th root with `m ≥ 8`, `c = ζ^2 + ζ^{−2}` is a unit, so the merge rule `G_{n_1}(…, σ, −σ, …) = −c^2G_{n_1−2}(…)` makes a single collision a zero **only if the rest is already a zero**; the identically vanishing certificates are `G_1 ≡ G_3 ≡ 0`. Hence: *reduction to `≤ 3` points ⟹ exact zero* `[P]`, and for `n_1 = 5` one collision suffices (which is the pair factorisation), while for `n_1 ≥ 7` it does not. `[T]` at horizon `64`, `n_1 = 7`: one antipodal pair on the `64`-gon with five separated points, `e_{32} = 0`; two pairs (reduced `[1,1,1]`), `e_{32} = 1`; three pairs (reduced `[1]`), `e_{32} = 2`; one pair at rung `16` only, `e_{32} = 0`. The converse (*exact zero ⟹ reduction to `≤ 3` points*) is the theorem at horizon `m` for the reduced configuration, i.e. the induction hypothesis. At rung `4`, `c = 0` and any antipodal pair is a zero; the bottom circles are the coincident model's `(σ^4 − 1)^3`.

**L7.6 The parity mechanism on the simplest moment** `[P]`/`[T]`. `Λ_σ = |Σ_iσ_i|^2 − 1 = (n_1 − 1) + Σ_{i<l}y_{il}`, `y_{il} = t^{d_{il}} + t^{−d_{il}} = 2 + (t^{d_{il}} − 1)^2t^{−d_{il}}`, and `(t^d − 1)^2 = π^{2M_d}·(1 + O(π^{4}))` with `M_d = 2^{v_2 d}` the rung where the pair collides. So `Λ_σ ≡ Σ_{i<l}π^{2M_{il}}u_{il}` with units `u_{il} ≡ 1`, and by Lemma 9.2
> **`v(Λ_σ) = 2M^*`, `M^*` the smallest rung at which an *odd* number of pairs collide** (an even count ties and sinks).
`[T]`: `[1,5,9,13,17]` has `6` pairs at rung `4` and `3` at rung `8`: `v = 16`; `[1,5,…,25]` has `12` at `4`, `6` at `8`, `3` at `16`: `v = 32`. This is the whole content of "valuation = parity of a count" (the Tower Lemma's engine) on the simplest symmetric function of the configuration; the certificate is built from such functions, and `w_0 = Σ_mφ(2m)e_m` is the same mechanism one level up.

**L7.7 The Möbius form cancels in two layers** `[T]` (`n = 32`). In `8G = 8D·𝔏_−𝔏'_− + δ\text{-term} + δ'\text{-term} + δδ'ℛ_{++}` (L2.2 with the denominators cleared): for `[1,5,…,25]` the four terms have valuations `188, 160, 160, 188` and the sum `236`; the two `δ`-terms (quarter turns of each other) cancel first (`160 → 190`), then the `τ`-symmetric remainder cancels (`188 → 236`). The moment numbers obey `v(Λ_σ) = n`, `v(B) = v(C) = n + 6`, `v(A) = v(ℛ_{++}) = 2n + 4` on all three configurations tried, and `v(𝔏_+ − 𝔏_−) = 2n_1 + 3n/2 − 2`. The quarter-turn symmetry organises the first layer; the second layer is the tie of 7.4 and is not explained by the form.

**L7.8 Status.** Proved here: L7.1 (the content of (Steep) is `w_0 ≥ n`), L7.2, L7.3 (the induction step (b) in the shallow regime), the reduction L7.4, the direction `⟸` of L7.5, L7.6. Not proved: the derivative bound of L7.4 (`w_m(σ_i∂_iΦ) > W − 2m` and the carry term) for `n_1 ≥ 7` in the deep regime — the statement the whole problem now rests on in this lane; it says the certificate of an admissible configuration, at its own horizon, is never more than two folds deeper than its derivative along any one of its points.

**Nothing here bounds anything at the prize parameters. The prize is not proved.**

## L8. Working on the core: the gradient of the certificate, what the induction does and does not need, and the local structure at a degeneration `[P]`/`[T]`/`[D]` (2026-10-04; `lucas_gradient.py`, six configurations, every point; no census)

*Asked to work symbolically on the core open problem. Three results and one clarification.*

**L8.1 The point-derivative is never deep: the gradient bound of L7.4 holds with a fold to spare** `[T]`. The derivative `D_iG := σ_i∂_{σ_i}G` along one point was computed exactly (dual numbers through the construction; `D_iy_i = σ_i − σ_i^{−1}`, `D_i` commutes with the quarter turn). With `W = w_n(G)` the weight of the certificate at its own horizon and `w_n(D_iG)` that of the derivative, the loss `W − w_n(D_iG)` was, point by point:

| horizon `n`, configuration | `W` | losses `W − w_n(D_iG)` by point | needed: loss `< 2n` |
|---|---|---|---|
| `32`, `[1,5,9,13,17,21,25]` | `140` | `24, −8, 24, −16, 24, −8, 24` | `64` |
| `32`, `[1,5,9,13,17]` | `116` | `16, 8, −16, 8, 16` | `64` |
| `32`, `[1,5,9,45,49]` | `116` | `16, 8, −24, 8, 16` | `64` |
| `64`, `[1,5,9,13,17,21,25]` | `172` | `24, −40, 24, −16, 24, −16, 24` | `128` |
| `64`, `[1,33,5,9,13,21,25]` | `164` | `16, 16, 16, 16, 0, 16, 16` | `128` |
| `64`, `[45,61,29,9,33,−23,−63]` | `204` | `−24, 8, 8, 32, 32, 32, 32` | `128` |

Every loss is `≤ 32 ≤ n/2`, one full fold inside the bound `2n` that L7.4 needs; the derivative always has a unique lightest term except once (`[1,5,…,25]` at `64`, point `5`, a tie at weight `212`, deep). Negative losses occur at points in a symmetric position of the configuration (the centre `13` of `[1,…,25]`; `9` in `[1,5,9,45,49]` is the one point off the mirror `k ↦ 50 − k`): there the derivative is *deeper* than the value. The naive local-product prediction "loss `≤` the deepest pair rung of the point" fails (`24 > 16` for the end points of `[1,…,25]`); the right reading is that `D_i` can lower the order of each exact zero whose degeneration involves point `i` by at most one, so the loss is at most a sum of distinct rungs `≤ n/2`, i.e. `< n` by the binary series `n/2 + n/4 + ⋯ = n − 1` (§66.4) — one fold better than needed. `[D]`: that mechanism explains `24 = 16 + 8` for the end points (they open the rung-`16` triple and the rung-`8` degeneration) and `0` for the central point of a mirror-symmetric set (the derivative inherits the symmetry's zeros); it is not proved.

**L8.2 What the rung induction does and does not need** `[P]`. (Steep) at horizon `n` is the statement about the circle of rung `n` alone: every zero strictly inside it contributes exactly one unit to `v(G(ζ_{2n}))`, exact or near, so the collision law at the lower rungs is **not a logical prerequisite** of (Steep) — it is the *strategy* by which the draft hopes to control the top circle (the digits of the lower rungs feed the first digit `w_0 = Σ_mφ(2m)e_m + \text{near}`, and 66.4 bounds the near count). Two further clarifications. (i) The step "(b) at circle `m` for a configuration at horizon `n`" is the top-circle statement for *the same integer vector* viewed at horizon `m`, with a non-canonical lift (positions `κ + 2mK` rather than `κ ∈ [0, 2m)`); L7.3–L7.4 transfer it from the canonical lift by the fold law, and that transfer is the only content the induction on the horizon adds. (ii) Attached roots at a rung point `ζ` are governed by the **polygon moments** `μ_j(ζ) := Σ_e g_e e^jζ^e` (`G(ζe^L) = Σ_jμ_j(ζ)L^j/j!`): no root attached to `ζ` ⟺ `v(μ_j(ζ)/j!) ≥ v(μ_0(ζ)) − j` for all `j ≥ 1`. Writing `e = e_0 + 2nq_e` with `e_0 ∈ [0, 2n)`, `μ_j(ζ) ≡ Σ_{e_0}g^{(n)}_{e_0}e_0^jζ^{e_0} \pmod{2n}`: **the attached-root question at the horizon depends on the lift only through terms divisible by `2n`**, i.e. it is a statement about the canonical polygon certificate `g^{(n)} ∈ ℤ[C_{2n}]` and its moments with canonical exponents. So the core open problem is exactly: *for the canonical polygon certificate of an admissible configuration with `w_0 ≥ n`, the term `x^{w_0}` is the unique term of `n`-weight `≤ w_0`* (66.2 for all digits), and nothing at the lower rungs is needed for it.

**L8.3 The local structure of the certificate at a degeneration, and the velocity law for the orders** `[P]`. Let `n_1 = 7` and let `P = \{1,2\}`, `P' = \{3,4\}` be two disjoint pairs, `H_P = \{σ_2 = −σ_1\}`. The merge rule on `H_{P'}` gives `Φ_7|_{H_{P'}} = −c_3^2\,Φ_5(σ_1,σ_2,σ_5,σ_6,σ_7)` as an identity in the remaining variables, and `Φ_5 = ∏_{i<l}(σ_i+σ_l)\,𝒮_5\,·\text{mono}` vanishes simply on `H_P`. Hence, with `ε_P := σ_2/(−σ_1) − 1` and `ε_{P'}` likewise measuring the opening of the two pairs,
> **`Φ_7 = ε_P\,A + ε_{P'}\,B + O(ε^2)`,** `A = c_3^2\,σ_1∏_{l=5}^{7}(σ_l^2 − σ_1^2)∏_{5≤i<l≤7}(σ_i+σ_l)\,𝒮_5(σ_1,−σ_1,σ_5,σ_6,σ_7)·\text{mono}`, `B` the same with the pairs exchanged,
both explicit products of two-point factors and of `𝒮_5` at an antipodal configuration. Along the curve `t ↦ t^k` near a primitive `2m`-th root `ζ` where the two pairs are antipodal (`d_P := k_2 − k_1 ≡ m`, `d_{P'} ≡ m \pmod{2m}`), `ε_P = −(t^{d_P} + 1) = d_Pρ' + O(ρ'^2)` with `t = ζ(1+ρ')`, so
> **`G(ζ(1+ρ')) = ρ'\,(d_PA + d_{P'}B)(ζ^k) + O(ρ'^2)`:**
the order at `ζ` is `1` unless the **velocity combination** `d_PA + d_{P'}B` vanishes at `ζ^k`, and a root attached to `ζ` exists iff `v(d_PA + d_{P'}B) ` exceeds the second-order coefficient's valuation by more than one circle radius. This is 68.5's "the near height is a property of the reduced multiset *together with the velocities*" made exact for the reduced multiset `[1,1,1]`: the velocities are the odd multiples of `m` by which the two pairs miss antipodality, and the coefficients `A, B` are the `n_1 = 5` certificates of the surrounding points. For three disjoint antipodal pairs (reduced `[1]`), `Φ_7` vanishes identically on each codimension-two locus `H_{P'} ∩ H_{P''}` (it equals `c^2c'^2Φ_3 ≡ 0` there), so all three first derivatives `A, B, C` vanish on the codimension-three locus and the order is `≥ 2` for every choice of velocities — the `e_m = 2` of L7.5. In general: **the order of the exact zero is at least the number of antipodal pairs minus `(n_1 − 3)/2`, and the velocities decide the excess.**

**L8.4 Status of the core after this.** The derivative bound that the deep-regime transfer needs (L7.4) is confirmed on every point of six configurations with a fold to spare and has a stated mechanism (one order per degenerate rung, binary series). The transfer itself is therefore not where the problem is. The problem is the top circle of the canonical polygon certificate (L8.2): the second and higher digits of `c_j(g^{(n)})` for `j ≤ w_0 − an`, `a = 1, …, ⌊w_0/n⌋`. What is known about those digits is Kummer's description (`c_j = Σ_e g_e\binom ej`; the `(a+1)`-st digit is made by `a` carries, a carry by two exponents agreeing in a column, 66.3) and the degenerate-rung structure of L8.3. What is not known is why the carries of the lower columns never reach the digit that decides the horizon. Nothing here proves it.

**Nothing here bounds anything at the prize parameters. The prize is not proved.**

## L9. Retraction of the uniform (Steep); the target is (Core₂); torsion cosets and 2-adic rapidities `[X]`/`[P]`/`[T]`/`[D]` (2026-10-04, later)

**L9.1 Retraction** `[X]`. The uniform (Steep) — *all `w_0` zeros of the certificate lie strictly inside the horizon circle* — stated as the target in L7–L8 and in `REFL4_WHAT_TO_PROVE_20261004.md` §2, **is false.** Source: the Galois lane's exhaustive orbit census of the `1,464,320` seven-pair configurations at horizon `64` (reported by the 2-adic lane, proxigap-98): `1024` configurations in `32` Galois orbits, all lifts of the fold `\{1,17,33,49\} + (5,37) + 9` with odd sheet parity, have `v_{64}(G''(ζ_{128})) ≠ w_0`; **none is a certificate**, so (Core₂) holds on the whole `64`-gon. Re-checked here on two of them (`lucas` lane, one evaluation each, zero accounting of L7–L8): `[−63,−59,−55,−47,−31,−27,49]` has `w_0 = 196`, horizon valuation `212`, and one Newton segment of `64` roots at `ν = 1/64` — on the horizon circle, attached (each at distance `5/256` from a rung point, excess `64·(5/4 − 1) = 16` ✓); `[−63,−59,−55,−31,−27,−15,17]` has `w_0 = 228`, valuation `196`, and a block of `96` roots at `ν = 1/96`, beyond the horizon (each contributes `64/96` instead of `1`: deficit `32` ✓). The failures are deep (`w_0 ≥ 3n`); the shallow-regime theorem L7.3 is untouched, as are L7.1, L7.2, L7.4 (a sufficient condition), L7.5, L7.6, the data of L8.1 and the local structure L8.3. Also retracted with it: the collision law at a separated rung as a general statement (68.5; the horizon is separated), and the reading of L8.2 that the top circle carries no zero. The zero accounting itself is confirmed by the two examples.

**L9.2 The target** `[P]`. (Core₂) ⟺ `e_n = 0` ⟺ the certificate has no *exact* zero at the primitive `2n`-th roots of unity; attached roots on the horizon circle and blocks beyond it are allowed, they only move the valuation (`v = \#\{\text{inside}\} + Σ_{\text{attached}} nν(ζ−ρ) + Σ_{\text{outside}} nν(ρ)`, finite iff `e_n = 0`). By L7.5 the proved direction of the exact-zero law is *degenerate ⟹ exact zero*; (Core₂) at every horizon is the converse at the top rung: **an admissible configuration is never an exact zero of its own horizon.** The 2-adic lane's final form of the same statement: `\operatorname{Tr}_{ℚ(ζ_n)/ℚ(ζ_{n/2})}(Q_2/Q_1) ≠ −2(n_1 − 1)` — the tie against the constant never cancels completely.

**L9.3 Geometric form: torsion cosets of the universal certificate** `[P]`/`[D]`. `G''_C(ζ_{2n}) = Φ_{n_1}(P)` with `P = (ζ_{2n}^{k_i})_i` a `2`-power torsion point of the torus `𝔾_m^{n_1}` and `Φ_{n_1}` the universal certificate. The degenerate loci are torsion cosets of subtori contained in `\{Φ = 0\}`: `\{σ_2 = −σ_1, σ_4 = −σ_3\}` is the coset of `\{σ_1 = σ_2, σ_3 = σ_4\}` by the torsion point `(1,−1,1,−1,1,1,1)`, on which `Φ_7 = c^2c'^2Φ_3 ≡ 0`; likewise every choice of `(n_1 − 3)/2` disjoint pairs. Hence
> **(Core₂) at every horizon ⟺ the only torsion cosets contained in `\{Φ_{n_1} = 0\}` that meet the admissible locus (`k_i ≡ 1 \pmod 4`, distinct Klein classes) are the degenerate ones.**
By Lang–Laurent the torsion points of `\{Φ = 0\}` lie in finitely many torsion cosets of subtori contained in it, so for each `n_1` the possible exceptions ("sporadic cosets") are finitely many; a sporadic coset `ζ_0T` of positive dimension would be a *structured family* of configurations cut out by linear congruences `γ·k ≡ \text{const} \pmod{2n}` — exactly the kind of family 70.4 could not exclude. The Galois census at `64` shows none for `n_1 = 7` at that horizon; for `n_1 = 5` the identification is the factorisation. The standard proof of Lang's theorem for tori is a descent `P ↦ P^2` with Galois conjugates — the fold law in another dress — and gives finiteness, not identification. `[D]`: this is the user's thesis "no non-symmetric coincidences in characteristic zero" in its precise form: *the torsion zeros of the universal certificate are exactly those forced by the merge rule.*

**L9.4 The ladders in genuinely 2-adic rapidities** `[P]`. The small quantities are `\sqrt2/y_i` (valuation `n/2 − 2`), not `y_i/\sqrt2`. Put `θ_i := \operatorname{artanh}(\sqrt2/y_i)`, `Θ := Σ_iθ_i` (the 2-adic logarithm kills torsion, so this is the total rapidity of L1.1), `\tanh Θ_Q := \sqrt2/e_1`, `\tanh Θ_F := \sqrt2β/α` with `α = e_3 + (n_1−1)e_1`, `β = e_2 + n_1 − 1`; all four have valuation `n/2 − 2`. The Pell identity `\cosh^2 − \sinh^2 = 1` then gives the closed forms
> **`Q_1 = −𝔏_−e^{−Θ}\,\dfrac{e_1}{\sqrt2}\,\dfrac{\sinh(Θ − Θ_Q)}{\cosh Θ_Q}`, `F = −𝔏_−e^{−Θ}\,\dfrac{α}{\sqrt2}\,\dfrac{\sinh(Θ − Θ_F)}{\cosh Θ_F}`, `𝒞^* := n_1 − 1 + \dfrac{Q_2}{Q_1} = \dfrac{F}{Q_1} = \dfrac{α}{e_1}\,\dfrac{\sinh(Θ − Θ_F)}{\sinh(Θ − Θ_Q)}\,\dfrac{\cosh Θ_Q}{\cosh Θ_F}`,**
and the certificate is `𝒞^* + τ𝒞^* = 0` (§5). `Q_1 = 0` is the vanishing of the velocity defect `Θ − Θ_Q` (relativistic sum of the velocities equals the plain sum); `F = 0` is `Θ = Θ_F`. To first order `Θ − Θ_Q = \sqrt2\,(Σ_i 1/y_i − 1/e_1) = \sqrt2\,(e_1e_{n_1−1} − e_{n_1})/(e_1e_{n_1})`, the hook of 8.3, and `Θ − Θ_F = \sqrt2(Σ_i1/y_i − β/α)`. So **the needed cosine sum is the ratio of the two velocity defects weighted by `α/e_1 = n_1 − 1 + e_3/e_1`, and (Core₂) says this ratio is never exactly odd under the quarter turn.** In `G = FτQ_1 + Q_1τF` the leading term is the bilinear form `(α/\sqrt2)(τe_1/\sqrt2)\,δ_Fδ'_Q + (e_1/\sqrt2)(τα/\sqrt2)\,δ_Qδ'_F` in the four defects `δ_F = Θ − Θ_F`, `δ_Q = Θ − Θ_Q` and their quarter turns, with the `\sinh` corrections cubic; the two-layer cancellation of L7.7 is the quarter-turn pairing of the two products followed by the tie inside the defects. The second-order (Hessian) term the 2-adic lane locates the anomaly in is the mixed term in `δ_Q δ'_Q` after the `\sinh` expansion; not computed here.

**L9.5 Status.** Proved here: nothing new beyond the identities of L9.4 and the equivalence L9.3. Retracted: the uniform (Steep) as a target (L9.1). The open statement is (Core₂) in any of three equivalent forms — `e_n = 0`; the trace of `Q_2/Q_1` down one fold never equals `−2(n_1−1)`; no sporadic torsion coset of the universal certificate meets the admissible locus. **The prize is not proved.**

## L10. The matching theorem: at 2-power conductor every torsion zero of the universal certificate is an antipodal matching of its monomials `[P]`/`[D]` (2026-10-04, later; symbolic, nothing run)

*Prompted by the 2-adic lane's reading of L9.3 ("the fold is the descent; classify the torsion cosets of `X_{n_1} = \{Φ_{n_1} = 0\}`, an algebraic question with no 2-adics in it"). For 2-power torsion the classification problem has an exact and elementary form.*

**L10.1 Vanishing sums of 2-power roots of unity are antipodal** `[P]`. Let `ζ` be a primitive `2^{M+1}`-th root of unity and `C_r ∈ ℤ` (`r ∈ ℤ/2^{M+1}`). Then `Σ_rC_rζ^r = 0` iff `C_r = C_{r+2^M}` for every `r`. *Proof.* The minimal polynomial of `ζ` is `X^{2^M} + 1`, so `\{1, ζ, …, ζ^{2^M−1}\}` is a `ℚ`-basis of `ℚ(ζ)` and `Σ_rC_rζ^r = Σ_{r<2^M}(C_r − C_{r+2^M})ζ^r`. ∎ (At odd or mixed order the vanishing sums are richer — `p`-cycles `Σ_jζ_p^j = 0` — which is why `X_{n_1}` has many odd-order torsion zeros, the odd cyclotomic factors of the unfolded certificate; the 2-power case is the simplest possible.)

**L10.2 The matching theorem** `[P]`. Write the universal certificate `Φ = Φ_{n_1} = Σ_αΦ_ασ^α` (finitely many `α ∈ ℤ^{n_1}`, `Φ_α ∈ ℤ[i]`). Let `P = (ζ^{k_1}, …, ζ^{k_{n_1}})`, `ζ` primitive of order `2^{M+1}`. The vector `k` induces on the monomial set the **collision pattern**: `α ∼ α'` iff `(α−α')·k ≡ 0`, and `α ⊥ α'` iff `(α−α')·k ≡ 2^M \pmod{2^{M+1}}`. Then
> **`Φ(P) = 0` ⟺ for every class `[α]` of `∼`, `Σ_{α'∼α}Φ_{α'} = Σ_{α''⊥α}Φ_{α''}`** (L10.1 applied to `C_r = Σ_{α·k≡r}Φ_α`),
and in that case **`Φ` vanishes identically on the torsion coset `𝒯_k := \{σ : σ^{α−α'} = 1 \text{ for } α∼α',\ σ^{α−α'} = −1 \text{ for } α⊥α'\}`**, which contains `P`: on `𝒯_k` all monomials of a class coincide and antipodal classes carry opposite signs, so `Φ|_{𝒯_k} = Σ_{[α]}\big(Σ_{∼}Φ − Σ_{⊥}Φ\big)σ^{α} = 0`. ∎ This is Lang–Laurent for 2-power torsion with the coset written down, no finiteness theorem used: **every 2-power torsion zero of the universal certificate lies on a torsion coset of a subtorus contained in `X_{n_1}`, namely the one cut out by its own collision pattern.** The degenerate cosets of L9.3 are the special case where the pattern is generated by `σ_l = −σ_i` for enough disjoint pairs (the merge rule makes the matching explicit: each antipodal pair cancels the monomials of `Φ_{n_1}` in pairs down to `Φ_{n_1−2}`, and `Φ_{≤3} ≡ 0`).

**L10.3 (Core₂) as a finite combinatorial statement per `n_1`** `[P]`. A *vanishing pattern* of `Φ_{n_1}` is an equivalence-plus-antipodality relation on its monomial set satisfying the balance of L10.2; there are finitely many, and they depend on `Φ_{n_1}` alone. A configuration at horizon `n = 2^M` is a certificate iff its collision pattern is a vanishing pattern. Hence
> **(Core₂) at every horizon ⟺ no vanishing pattern of `Φ_{n_1}` is realised by an admissible `k` (`k_i ≡ 1 \pmod 4`, distinct Klein classes modulo `2^M`) at any `M`.**
Realisability of a fixed pattern is a system of linear congruences `(α−α')·k ≡ 0` or `2^M \pmod{2^{M+1}}` together with the admissibility inequations; the differences `α − α'` have entries bounded by the degree of `Φ` in each variable, so for large `M` each congruence is one of finitely many integer relations `(α−α')·k = j·2^{M+1}` or `(2j+1)2^M`, `|j|` bounded. A pattern whose relations have rank `< n_1` gives a positive-dimensional coset and a **structured family** of certificates present at every sufficiently large `M` (scaling the lattice); a pattern of full rank gives isolated torsion points whose coordinates are `2^M·(\text{bounded rationals}) + \text{bounded}`, i.e. points attached to a fixed low-order torsion point — and these are the near-structured configurations of §68 and L9.1 made exact. For `n_1 = 5` the only vanishing patterns are the degenerate ones (the factorisation: a zero needs a vanishing pair factor); for `n_1 = 7` the question is open, but it is now a question about the monomial set of one fixed polynomial, with no 2-adic analysis, no Newton polygon and no valuation in it: *can the monomials of `Φ_7` be antipodally matched by an assignment of seven points that keeps them in distinct Klein classes?* The Galois lane's census says not at horizon `64`.

**L10.4 Characteristic zero against the prime, in one sentence** `[D]`. Over `ℤ[ζ]` a certificate at 2-power conductor is an antipodal matching of the monomials of the universal certificate (L10.1): every cancellation is a symmetric one — the user's thesis "no non-symmetric coincidences in characteristic zero" is L10.1 verbatim. Over `𝔽_p` the powers `ζ^r` are no longer linearly independent (the residue degree `f` is `< 2^M`), so `Σ C_rζ^r ≡ 0 \pmod{𝔭}` has non-symmetric solutions, at rate `n/p^f` (70.3) — the accidents are exactly the vanishing sums that the prime allows and characteristic zero forbids. On the effective side: the matching theorem makes an effective Lang–Laurent bound unnecessary for the positive-dimensional cosets (they are read off the pattern), and for the isolated points the known general bounds (Aliev–Smyth) are, as I recall them, far above `2^{31}` for seven variables; the route to the prize size is the classification of vanishing patterns, not a torsion-order bound.

**L10.5 What this does not do.** It does not classify the vanishing patterns of `Φ_7`; it does not bound `n_1`; it does not touch the prime. **The prize is not proved.**

## L11. The reduced imbalance vector: an exact, tie-free formula for the horizon valuation, and the digit count `s(k)` `[P]`/`[T]` (2026-10-04, later; three evaluations at horizon `64`)

*Prompted by the 2-adic lane's imbalance-vector form of L10 (its draft §95). Notation: `n = 2^M` the horizon, `v(2) = n`, `G'' = i·f` with `f ∈ ℤ[t^{±1}]` the integer certificate (`resid.py`).*

**L11.1 Antisymmetry and the sine form** `[P]`; `[T]`. `G'' = (1 − ι)P` (2-adic lane, fact 1) gives `f_{−e} = −f_e` for every exponent — checked on three configurations — so
> `G''(ζ) = i\,Σ_{e>0} f_e\,(ζ^e − ζ^{−e}) = i\,Σ_{e>0} f_e\,ζ^{−e}(ζ^{2e} − 1)`,
a sum of sines. Every exponent of `f` is `≡ 2 \pmod 4` (63.1), so every term has valuation exactly `4` (`v(ζ^{2e} − 1) = 2^{v_2(2e)} = 4`), and the whole content of the valuation is the cancellation among `422` (resp. `354`, `124`) terms of equal size: a stratification by `v_2(e)` is empty, the structure is the sub-mask one of §19 (`ζ^{2e} − 1 ≡ Σ_{j ⊆ 2e}π^j \pmod 2`).

**L11.2 The reduced imbalance vector and the exact formula** `[P]`; `[T]`. For `r ∈ [0, n)` put `C_r := Σ_{e ≡ r \ (2n)} f_e` and **`D_r := C_r − C_{r+n}`** (the class imbalance of L10.2, one representative per antipodal pair). Then `G''(ζ)/i = Σ_{r<n}D_rζ^r` with `\{ζ^r\}_{r<n}` a `ℤ`-basis, so `G''(ζ) = 0 ⟺ D = 0` (L10.1), and with `ζ = 1 + π`,
> **`v\big(G''(ζ_{2n})\big) = \min_{0 ≤ j < n}\big(j + n·v_2(c^{red}_j)\big)`, `c^{red}_j := Σ_{r<n} D_r\binom rj`,**
**exactly and with no tie**: two indices `j ≠ j'` below `n` have `j + n v_2(c_j) ≢ j' + n v_2(c_{j'}) \pmod n`, so the minimum is attained once and Lemma 9.2 applies with one least term. `[T]`: `212 = 20 + 64·3`, `196 = 4 + 64·3`, `108 = 44 + 64·1` on the three configurations of L9.1. The tie inequality of the 2-adic lane (its §95.2: after a tie of the first two digits the excess is at most half a fold unless a second tie) is the unreduced form of the same computation — reducing `t^{r+n}` to `−t^r` through `ζ^n = −1` is exactly what replaces the pair `c_{w_0}π^{w_0} + 2c_{w_0−n}π^{w_0−n}` by the single reduced coefficient; in the reduced form there is nothing left to tie.

**L11.3 The digit count and the content of (Core₂)** `[P]`. Let `s(k) := \max\{s : D ≡ 0 \pmod{2^s}\}` (`∞` iff `D = 0`). Then `v(G''(ζ)) ≥ s(k)·n`, `v < (s(k)+1)n`, and
> **(Core₂) ⟺ `s(k) < ∞`; `s(k) ≥ 1 ⟺ w_0 ≥ n`** (the reduction of `f` to the `n`-gon is `D \bmod 2`, and its vanishing is the first digit vanishing below `n`, i.e. L7.1).
On the three configurations `s = 3, 3, 1`: the two near-certificates of L9.1 have imbalance vectors divisible by `8` and the generic one by `2` only; the horizon valuation is `s·n` plus the position of the first coefficient of `D/2^s` that is odd, read through the binomial transform (`20`, `4`, `44`). The 2-adic lane's proposal "an admissible pattern balances to at most `L` digits" is **`s(k) ≤ L(n_1)` uniformly in the horizon**, which implies (Core₂) with `v ≤ L n + n`; on everything known for `n_1 = 7`, `L = 3`. The digit machinery of §§66–88 is the computation of `D \bmod 2^s`; what is needed is a reason that `D \bmod 2^{L+1}` is never zero for admissible `k` — an identity in `(ℤ/2^{L+1})[C_n]` for the imbalance vector, with `L + 1 = 4` on present evidence.

**L11.4 Status.** L11.2 is the cleanest exact statement of the horizon valuation in this lane; it adds no new bound. **The prize is not proved.**

## L12. An attempt through the splitting of primes: the certificate value lives in the horizon field, its valuation is `4 \bmod 8`, its norm is `16` times an eighth power, and what the primes can and cannot do for (Core₂) `[P]`/`[T]`/`[D]` (2026-10-04, later)

*Asked to attempt the problem through the splitting of prime ideals in Galois extensions. Notation: `K = ℚ(ζ_{2n})`, `H = ⟨ι, τ⟩ ⊂ \mathrm{Gal}(K/ℚ)` the deck group (`ι: ζ ↦ ζ^{−1}`, `τ: ζ ↦ ζ^{1+n/2}`, order `8`), `L := K^H = ℚ(ζ_{n/2})^+ = ℚ(\cos 4π/n)` the horizon field, of degree `n/8`.*

**L12.1 Where the certificate value lives** `[P]`; `[T]`. In the ring `ℤ[t]/(t^n+1)` the certificate `G'' = G/2` (with `i = t^{n/2}`, `\sqrt2 = t^{n/4} + t^{−n/4}`) satisfies **`τG'' = −G''` and `ιG'' = +G''`** (checked on three configurations; the Laurent polynomial `f` of L11 with `G'' = i f` is `ι`-antisymmetric, and `ι(i) = −i`): the value is **real**, `G''(ζ) ∈ K^+`, and **odd under the quarter turn**. Since `K^+/L` is cyclic of degree `4` with group `⟨τ⟩`, the `(−1)`-eigenspace of `τ` on `K^+` is a one-dimensional `L`-space, spanned by `c := ζ^2 + ζ^{−2} = 2\cos(2π/n)` (`τc = (iζ)^2 + (iζ)^{−2} = −c`). Hence
> **`G''(ζ_{2n}) = 2\cos(2π/n)·Z`, `Z ∈ L = ℚ(\cos 4π/n)`,** and (Core₂) ⟺ `Z ≠ 0`.
The deck group has thus been divided out exactly: the certificate is one element of the real cyclotomic field two folds below the horizon, times a fixed unit-like factor of valuation `v(c) = 4`.

**L12.2 Two exact consequences** `[P]`; `[T]`. (i) The prime above `2` is totally ramified in `K/ℚ` with `[K:L] = 8`, so `v_K(x) ∈ 8ℤ` for `x ∈ L`; therefore
> **`v\big(G''(ζ_{2n})\big) ≡ 4 \pmod 8` for every configuration with `G'' ≠ 0`.**
`[T]`: all eleven known horizon valuations — `84, 92, 100, 108` at `32`; `108, 140, 164, 196, 212, 228` at `64`; `84` at `128` — are `≡ 4 \pmod 8`; in the `n_1 = 5` law `w_0 = Σ_{i<l}2^{v_2(k_i−k_l)} + 20` the pair count at rung `4` is `ab` with `a + b = 5`, always even, as it must be. In particular no configuration ever has `v = 2n`, `3n`, …, and the digit count `s(k)` of L11.3 satisfies `v = s n + (\text{position})` with the position `≡ 4 \pmod 8`. (ii) `N_{K/ℚ}(c) = ∏_{a}(ζ^{4a} + 1) = Φ_{n/2}(−1)^4 = 16`, so
> **`N_{K/ℚ}(G''(ζ)) = ±16·N_{L/ℚ}(Z)^8`:** the norm is sixteen times an eighth power. `[T]`: `2^{84}·97^8 = 16·(2^{10}·97)^8`, `2^{108}·17^8 = 16·(2^{13}·17)^8`, `641^{16}`, `193^8·5503^8`. This is why every accident exponent `a_p` is a multiple of `8` (28.2, 35.2): not an orbit count but the degree `[K:L] = 8`.

**L12.3 The accidents as primes of the horizon field** `[P]`; `[T]`. An odd prime `p` is an accident for `C` iff some prime `𝔭` of `L` above `p` divides `Z`. The primes of `L` above `p` have residue degree `f_L = \mathrm{ord}(p \bmod n/2)/[\text{…}]`, and `p` **splits completely in `L` iff `p ≡ ±1 \pmod{n/2}`**, i.e. iff `\mathrm{Frob}_p ∈ H`, iff its residue degree in `K` is `≤ 4`. The expected accident mass at `p` is `Σ_{𝔭|p} f_𝔭/p^{f_𝔭}`-weighted, so the completely split primes (`n/8` primes of degree one, rate `(n/8)/p` per configuration) dominate overwhelmingly — this is the residue-degree selection of 70.3, now with the exact threshold: **every one of the eleven accident primes of §§28–29 is `≡ ±1 \pmod{n/2}`** (`97, 17, 113 ≡ 1 \pmod{16}`; `577, 1409, 641 ≡ 1 \pmod{32}`; `26497, 193, 2113 ≡ 1`, `5503, 248447 ≡ −1 \pmod{64}`), while a prime with `\mathrm{Frob}_p ∉ H` has residue degree `≥ 8` in `K` and rate `≲ n/p^8`. By Chebotarev the completely split primes have density `8/n` among all primes; the accident primes are drawn from that thin set.

**L12.4 Local–global, and why the odd primes cannot carry the proof** `[P]`/`[D]`. `Z ≠ 0` iff some prime of `L` does not divide `Z`. At the prime above `2` this is the digit problem of L11. At an odd prime `p` inert-like in `L` (residue degree `n/8`, residue field `𝔽_{p^{n/8}}`) the statement "`Z ≢ 0 \pmod 𝔭` for every admissible `C`" would give (Core₂) at once, and heuristically it holds as soon as `p^{n/8} ≫ (2n)^{n_1}` (the number of configurations): for `n_1 = 7` that needs `n ≳ 2^{11}`, and at the prize (`n_1` comparable to `n`) it never holds. Worse, there is no mechanism behind it — `Z \bmod 𝔭` is exactly the quantity whose non-symmetric cancellations are the accidents — so this route trades the 2-adic problem for a true-by-counting statement with no structure. The prime `2` is the only prime at which the certificate has structure, because it is the only prime at which the fold is the metric (71.3). `[D]`.

**L12.5 The splitting of `2` in the splitting field of the certificate** `[P]`. The 2-adic factorisation of `G''(t)` — slopes `1/m` with residue `1` giving totally ramified factors of degree `m`, new-residue blocks giving unramified parts `𝔽_{2^f}`, non-dyadic slopes giving wild-plus-tame factors — is the local Galois structure of the splitting field of the certificate at `2`, and `Φ_{2n} \mid G''` requires a totally ramified factor of degree `n` with residue `1`: the Newton polygon statement in Galois dress, with no new leverage. Per configuration, (Core₂) can be *certified* by Frobenius cycle types (Dedekind: if the core of `G''` has a cycle type modulo some `p` forcing transitivity, it is irreducible and cannot contain `Φ_{2n}`), which is what the Galois lane's "generic Galois group `S_{2n−40}`" is; it is not a uniform argument.

**L12.6 The prime side in this language** `[D]`. At a prize prime `q ≡ 1 \pmod{2n}` the `n/8` primes of `L` above `q` are the embeddings up to the deck group, and `B_q = (n/8)·\#\{C : Z_C ≡ 0 \pmod{𝔮_1}\}·8/…`; equidistribution of `Z_C \bmod 𝔮` over configurations (Conjecture IV) is the statement that the hypersurface `\{Φ_{n_1} = 0\}` meets the torsion subgroup `μ_{2n}^{n_1} ⊂ (𝔽_q^×)^{n_1}` in the expected `(2n)^{n_1}/q` points. Since `2n ≈ q^{1/4}` at the prize, this is an exponential sum over a multiplicative subgroup of size `q^{1/4}` — the sum–product regime of Bourgain–Glibichuk–Konyagin, not the Riemann-hypothesis regime (§21, line 733) — and the known bounds, nontrivial for subgroups larger than `q^ε`, degrade with the number of variables; a uniform statement for `n_1 ∼ n` is not in sight.

**L12.7 Status.** New and exact: L12.1–L12.3 (`G'' = 2\cos(2π/n)·Z` with `Z` in the horizon field; `v ≡ 4 \bmod 8`; `N = ±16·N_L(Z)^8`; accident primes are the primes of `L` dividing `Z`, and the split ones `p ≡ ±1 \pmod{n/2}` dominate). None of it bounds `Z` away from zero. **The prize is not proved.**

## L13. The general case: the deck group of level `M`, the isotypic components of the needed value, and what "8" is `[P]`/`[D]` (2026-10-04, later; one check at level `4`)

*Asked to stop at the pattern `8` and work in the general case. The `8` of L12 is `|D_4|`, the dihedral group of level `4`; here is the structure for every level `M` (a power of two, `4 ≤ M ≤ n`), every `n_1`, every horizon `n`.*

**L13.1 The deck group and the horizon field of level `M`** `[P]`. The fold `z ↦ z^M` has deck group `μ_M` acting on the `2n`-gon by `t ↦ ζ_Mt`, i.e. `τ_M := (ζ ↦ ζ^{1+2n/M}) ∈ \mathrm{Gal}(K/ℚ)` of order `M`; with the reflection `ι: ζ ↦ ζ^{−1}` it generates the dihedral group **`D_M = ⟨τ_M, ι⟩`** of order `2M` (`ιτ_Mι = τ_M^{−1}`), a subgroup of `\mathrm{Gal}(K/ℚ) ≅ (ℤ/2n)^×` consisting exactly of the elements `±(1 + 2jn/M)`. Its fixed field is the **horizon field of level `M`**, `L_M := K^{D_M} = ℚ(ζ_{2n/M})^+ = ℚ(\cos(2πM/n))`, of degree `n/(2M)`, and `K^{⟨τ_M⟩} = ℚ(ζ_{2n/M})` of degree `n/M`. Level `4`: `D_4 = ⟨τ, ι⟩`, `L_4 = ℚ(\cos 4π/n)`, `[K:L_4] = 8`. The prime above `2` is totally ramified throughout, so **`v_K(x) ∈ 2M·ℤ` for `x ∈ L_M` and `v_K(x) ∈ M·ℤ` for `x ∈ ℚ(ζ_{2n/M})`**; a prime `p` splits completely in `L_M` iff `p ≡ ±1 \pmod{2n/M}` iff `\mathrm{Frob}_p ∈ D_M` iff its residue degree in `K` divides `M` (rotations) or equals `2` (reflections).

**L13.2 Isotypic components** `[P]`. By the normal basis theorem `K ≅ L_M[D_M]` as an `L_M[D_M]`-module, so for every one-dimensional character `χ` of `D_M` (there are four: `χ(τ_M) = ±1`, `χ(ι) = ±1`) the eigenspace `K^χ := \{x : σx = χ(σ)x\ ∀σ ∈ D_M\}` is a **one-dimensional `L_M`-space, `K^χ = c_χ·L_M`** for any nonzero `c_χ` in it; and for each character `ψ` of the cyclic deck group `⟨τ_M⟩` with values in `μ_M ⊂ K`, the eigenspace `\{x : τ_Mx = ψ(τ_M)x\}` is a one-dimensional `ℚ(ζ_{2n/M})`-space `c_ψ·ℚ(ζ_{2n/M})`. Consequently, for any `x ∈ K^χ` (resp. in a `ψ`-eigenspace): **`v_K(x) ≡ v_K(c_χ) \pmod{2M}`** (resp. `\pmod M`), **`N_{K/ℚ}(x) = N_{K/ℚ}(c_χ)·N_{L_M/ℚ}(x/c_χ)^{2M}`** (resp. an `M`-th power times a constant), and the odd primes dividing `x` are the primes of `L_M` (resp. of `ℚ(ζ_{2n/M})`) dividing `x/c_χ`, with the completely split ones, **`p ≡ ±1 \pmod{2n/M}`**, dominating by the residue-degree selection. Level `4` with `χ(τ) = −1`, `χ(ι) = 1`, `c_χ = ζ^2 + ζ^{−2}`, `v(c_χ) = 4`, `N(c_χ) = 16` is L12; the `8` is `2M`, the `4 \bmod 8` is `v(c_χ) \bmod 2M`, the `±1 \bmod n/2` is `±1 \bmod 2n/M`.

**L13.3 The needed value and its components** `[P]` at level `4`, `[D]` at level `M`. At level `4` the certificate is `G = Q_1·τQ_1·(𝒞^* + τ𝒞^*)`, `𝒞^* = F/Q_1 = n_1 − 1 + Q_2/Q_1` the cosine sum the full part would need (§5, L9.4); `𝒞^*` is real and fixed by the antipode `τ^2` (both ladders are odd), so the deck group acts on it through `⟨τ⟩/⟨τ^2⟩ ≅ ℤ/2` and
> **`Ψ := −\tfrac12(𝒞^* + τ𝒞^*) = (κa)^+ − Λ_σ` is the deck-average of the needed value, lies in `L_4 = ℚ(\cos 4π/n)`, and `G = −2\,Q_1τQ_1\,Ψ`;**
`Q_1τQ_1 ∈ K^χ` (it is `τ`-odd and real) carries the eigenvector, which is why `v(G'') ≡ 4 \pmod 8` (L12.2) while `v(Ψ) ∈ 8ℤ`: checked, `v(Q_1) = 46, 26, 26 ≡ 2 \pmod 4` and `v(G) − n − 2v(Q_1) = 16, 32, 32 ∈ 8ℤ` on three configurations. The certificate condition "`𝒞_𝔽 = 𝒞^*`" says the needed value is an honest value of the full part, i.e. lies in the line `K^χ` where every `Σ_𝔽 2\cos 2θ_j` lives (`\cos 2θ` is `τ`-odd and `ι`-even), and (Refl) at level `4` says *the needed value of an admissible configuration is never in that line*, measured by its one component outside it, the deck-average `Ψ`. At level `M` `[D]`: the full orbits are the orbits of size `M` of `⟨τ_M^2, ι⟩` with invariant `2\cos(Mθ/2)`, which `τ_M` negates, so the honest values again fill the line `K^χ` with `χ(τ_M) = −1`, `χ(ι) = 1`; the needed value `𝒞^*_M(C)` is fixed by `τ_M^{M/2}` (the antipode) and decomposes under `⟨τ_M⟩/⟨τ_M^{M/2}⟩ ≅ ℤ/(M/2)` into `M/2` components `e_ψ𝒞^*_M`, `ψ(τ_M) ∈ μ_{M/2}`, of which the one with `ψ(τ_M) = −1` is the honest line and the other **`M/2 − 1` are the obstructions** — the "first `M − 1` harmonics" of 11.2 and the "one rung-`2` condition per component of the deck group" of the image note §53.2. Each obstruction `e_ψ𝒞^*_M` lies in `c_ψ·ℚ(ζ_{2n/M})`, the real one (`ψ = 1`, the deck-average `Ψ_M`) in `L_M`; `(R_M)` says they do not all vanish, and **the sufficient statement generalising level `4` is `Ψ_M(C) ≠ 0`: the deck-average of the needed value is nonzero.** Its valuation lies in `2M·ℤ`, its norm from `K` is a `2M`-th power, its accident primes are primes of `L_M` with the split ones `p ≡ ±1 \pmod{2n/M}` dominating.

**L13.4 What is level-independent already** `[P]`. The matching theorem L10 and the reduced-imbalance formula L11 use only the `2`-power order of the torsion point, not the level: at every level the certificate (or each of its components) is an integer combination of `2n`-th roots of unity whose vanishing is an antipodal matching of its monomials, and whose valuation is `\min_{j<n}(j + n v_2(c^{red}_j))` for the reduced imbalance vector of that component. The fold law and the shallow-regime step (L7.2–L7.3) are statements about a fixed element of `ℤ[C_{2n}]` and hold for each component. What changes with the level is only which group divides the components out — `D_M` — and hence the moduli `M`, `2M`, `2n/M` in L13.2.

**L13.5 Status.** The group-theoretic structure (L13.1–L13.2, L13.4) is proved for every level; the identification of the components with the level-`M` certificate (L13.3) is proved at level `4` and read off the image note at level `M`. None of it shows `Ψ_M ≠ 0`. **The prize is not proved.**

## L5. Status

- Proved here: the dictionary L0 (chords are differences of `V`'s, products of half-index `U`'s; `𝔏_ε` is `π^{2n_1}` times a unit); the a-ladder as multiplication by `\sqrt2 − η`
  with the Lucas sequence in the multiplicity; the four-chord-product form of `G` and its unit-equation form; the exact antipodal step-down; the symmetry reduction of the coincident
  polynomial to `Λ = V_4(y)` with the forced factor `(yw)^3`.
- Computed exactly: no non-antipodal step-down is exact (`n = 32`); `Γ_{n_1}` for `n_1 ≤ 19` — degree, leading coefficient, irreducibility, real roots `> 2`, all non-forced zeros at
  rung `4` attached to the deep holes.
- Not found: a step-down in `n_1` for admissible configurations; a use of the unit-equation form that resolves the second-order tie; the law for the `2`-adic positions
  `\{3/4, 1, 5/4, 3/2\}` of the attached roots as a function of `n_1`; the deformation of L4.2 from the coincident configuration to a general one at rung `4`.

**Nothing here bounds anything at the prize parameters. The prize is not proved.**
