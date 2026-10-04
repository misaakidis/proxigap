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

## L5. Status

- Proved here: the dictionary L0 (chords are differences of `V`'s, products of half-index `U`'s; `𝔏_ε` is `π^{2n_1}` times a unit); the a-ladder as multiplication by `\sqrt2 − η`
  with the Lucas sequence in the multiplicity; the four-chord-product form of `G` and its unit-equation form; the exact antipodal step-down; the symmetry reduction of the coincident
  polynomial to `Λ = V_4(y)` with the forced factor `(yw)^3`.
- Computed exactly: no non-antipodal step-down is exact (`n = 32`); `Γ_{n_1}` for `n_1 ≤ 19` — degree, leading coefficient, irreducibility, real roots `> 2`, all non-forced zeros at
  rung `4` attached to the deep holes.
- Not found: a step-down in `n_1` for admissible configurations; a use of the unit-equation form that resolves the second-order tie; the law for the `2`-adic positions
  `\{3/4, 1, 5/4, 3/2\}` of the attached roots as a function of `n_1`; the deformation of L4.2 from the coincident configuration to a general one at rung `4`.

**Nothing here bounds anything at the prize parameters. The prize is not proved.**
