# Conj:SA is a **large-values estimate** for the quadratic Weyl sum over `μ_n` — and the whole gap is one power of `λ`

*2026-07-27. Follows the hot-prime hunt. Measuring where in the `|S|`-spectrum the excess actually
lives turns Conj:SA into a statement of a familiar analytic type, puts the record `n^{18/5}` and the
target `n³` on one axis, and identifies an unswept literature. Script:
`experiments/hot_prime_weyl_spectrum.py`.*

---

## 1. What the spectrum says `[MEASURED]`

With `S(u,v) = Σ_{x ∈ μ_n} e_p(ux + vx²)`, the corpus identity is
`R₃ = p⁻² Σ_{u,v} |S(u,v)|⁶`. Splitting that mass by the band `|S|/√n` at `n = 64`, comparing a
**cold** prime (`Exc = 0`) with two **hot** ones:

| `p` | `Exc` | `[0,1)` | `[1,2)` | `[2,3)` | `[3,4)` | `[4,5)` | `[5,6)` | `[6,∞)` |
|---|---|---|---|---|---|---|---|---|
| 4289 | **0** | 29727 | 864152 | 622344 | 16298 | 0 | 0 | 3736 |
| 7937 | **73728** | +467 | −8319 | −37690 | **+86446** | **+35469** | 0 | −2645 |
| 15809 | **16128** | +251 | −2394 | −11685 | **+29654** | **+3762** | 0 | −3461 |

(rows 2–3 are differences against the cold prime; they sum to `Exc` exactly, `73728` and `16127`.)

> ### `[FINDING]` The excess is **neither a resonance nor a bulk shift**. It is mass *moved out of*
> `|S| ∈ [1,3)√n` *into* `|S| ∈ [3,5)√n` — the large-deviation shoulder, sitting right at the
> Gaussian maximum `√(2n ln p) ≈ 4.4√n`. **The extreme tail `|S| > 6√n` moves the wrong way**
> (it *decreases* at hot primes), and `max|S| = n` exactly at every prime — it is the trivial
> `(u,v) = (0,0)` term.

`[CONSEQUENCE]` **Any method that controls only `max|S|` is blind to Conj:SA.** Weil/Deligne-type
pointwise bounds, and the Cohn–Elkies/LP majorant, cannot distinguish `Exc = 0` from `Exc = 18n²`,
because the two primes agree at the top of the spectrum and differ only in the shoulder. That is a
proof of what `orbits_glossary_and_LP_majorant_attempt.md` found empirically, and it retires the
whole "find a resonance" family of ideas.

---

## 2. The moment ladder — where the arithmetic enters, exactly `[THM + VERIFIED]`

```text
      p⁻² Σ_{u,v} |S|²  =  n                        — trivial (orthogonality)
      p⁻² Σ_{u,v} |S|⁴  =  R₂  =  2n² − n           — EXACTLY 2-universality, det = xy(y−x)
      p⁻² Σ_{u,v} |S|⁶  =  R₃                       — Conj:SA
```

Verified at `n = 64`: the 2nd and 4th moments are `64` and `8128` at the hot prime `7937` and at the
cold prime `4289` — **identical to the last digit** — while the 6th moments differ by `73728`.

> **Moments 2 and 4 carry no arithmetic at all; every prime in the window has the same ones. The
> entire content of Conj:SA is the sixth.**

### `[THE STATEMENT THIS MAKES]` Conj:SA says `S` is **Gaussian at the sixth moment**.

For a complex Gaussian, `E|S|^{2k} = k!·(E|S|²)^k`. With `E|S|² = n`:

```text
      Gaussian:   E|S|⁴  =  2n³⁻¹  =  2n²          measured exactly:  R₂  =  2n² − n
      Gaussian:   E|S|⁶  =  6n³                    the diagonal:      D₃  =  6n³ − 9n² + 4n
```

**`D₃` — the quantity Conj:SA subtracts — is precisely the complex-Gaussian sixth moment**, to leading
order, and `R₂` is precisely the Gaussian fourth. So:

> ```text
>      Exc  =  R₃ − D₃  =  ( the deviation of the 6th moment of S from its Gaussian value )
>      Conj:SA  ⟺  the quadratic Weyl sum over μ_n is Gaussian at the 6th moment up to O(1).
> ```
> `S` is **exactly** Gaussian at moments 2 and 4 — no error term, no hypothesis. Conj:SA asks that it
> stay Gaussian one moment further, within a constant factor. **An interval fails this, by exactly
> `log N`** (`J_{3,2}(N) ≍ N³ log N` against the Gaussian `N³`). That is C4 again, and it is now a
> one-line statement: *intervals are non-Gaussian at the sixth moment by a log; `μ_n` is conjectured
> not to be.* And `E|S|⁴ = 2(E|S|²)²` is exactly the complex-Gaussian
> relation, so `S` is Gaussian through fourth moments for free — the same phenomenon as `R` being
> Poisson through second moments (`rotation_normalisation_and_the_R_route_no_go.md` §2), in the dual
> variable.

---

## 3. The reformulation `[DERIV — the headline]`

Let

```text
      N(λ)  :=  #{ (u,v) ∈ F_p² :  |S(u,v)|  ⩾  λ√n } .
```

Layer-cake on `Σ|S|⁶ = n³∫₀^∞ 6λ⁵ N(λ) dλ` gives, since `D₃ ≈ 6n³` is the `λ = O(1)` bulk:

> ### `Conj:SA  ⟺  ∫ 6λ⁵ N(λ) dλ  =  O(p²)`  over the shoulder `λ ⩾ λ₀`.

And the fourth-moment identity gives the trivial estimate for free, by Chebyshev:

```text
      N(λ)  ⩽  p⁻²·(Σ|S|⁴)/(λ⁴n²) · p²  =  (2n²−n)/(λ⁴n²) · p²  ≈  2p² λ^{−4} .
```

Feeding `N(λ) ≪ p²λ^{−4−δ}` back through the layer-cake, and cutting at `λ_max = √n`:

```text
      Exc  ≪  n^{4 − δ/2} .
```

| `δ` | consequence | status |
|---|---|---|
| `0` | `Exc ≪ n⁴` | the trivial bound — **it is exactly the 4th moment, i.e. 2-universality** |
| `2/3` | `Exc ≪ n^{11/3}` | Corvaja–Zannier / M7 |
| `0.8` | `Exc ≪ n^{18/5}` | the VS-ladder record, `RESULTS.md:395` |
| **`2`** | **`Exc ≪ n³ log n`** | **one log short — see below** |
| `2+ε` | `Exc ≪ n³` | **Conj:SA** |

> **The entire history of this problem is a march in `δ`, and the whole remaining gap is
> `λ^{6}` vs `λ^{4.8}` — one and a fifth powers of `λ`.**

`[CORRECTION to my first pass, and it sharpens the target]` At exactly `δ = 2` the layer-cake integral
is `∫6λ⁵·p²λ^{−6}dλ = 6p²∫dλ/λ = 3p² ln n`, **logarithmically divergent** — so `N(λ) ≪ p²λ^{−6}`
gives `Exc ≪ n³ log n`, not `n³`. That is not a defect of the reformulation; it is the whole point:

> ### `n³ log n` is exactly the **interval** answer `J_{3,2}(N) ≍ N³ log N`.
> So **the profile `N(λ) ≍ p²λ^{−6}` *is* the interval, and the `log` in Vinogradov's `J_{3,2}` is
> precisely the divergence of `∫dλ/λ`.** Conj:SA says `μ_n` beats an interval by removing that log,
> i.e. that its large-values profile is *strictly steeper* than `λ^{−6}`. Constraint (C4) — "any proof
> must distinguish `μ_n` from an interval" — is, in this coordinate, the single statement
> `δ > 2` rather than `δ = 2`. Every other coordinate stated C4 as a side condition to remember; here
> it *is* the conjecture. The `n⁴`↔`n³` "factor `n` cushion" seen in
> every other coordinate today (`h ⩽ n` vs `h = O(1)`; `Σ3h/ΣR ≈ 1/(2n)`; `Σ C(h,2) ⩽ n⁴/36`) is
> *this same* one statement: the trivial large-values bound is off by `λ²`.

**And there is enormous room.** The Gaussian truth is `N(λ) ≈ p²e^{−λ²}`, and `e^{−λ²} ≪ λ^{−6}` from
`λ ≈ 2` on — at `λ = 4` the required bound is **≈2000× weaker than the truth**. Conj:SA does not ask
for square-root cancellation; it asks for a *polynomially* weak large-values estimate in a regime
where the truth is exponentially small.

---

## 3a. The profile, measured `[MEASURED — `n = 64`]`

`N(λ)/p²` at the hot prime `7937` (`Exc = 18n²`) and the cold prime `4289` (`Exc = 0`), against the
three reference profiles. `δ` is fitted from `N/p² = λ^{−4−δ}`:

| `λ` | hot `N/p²` | hot `δ` | cold `N/p²` | cold `δ` | free `2λ⁻⁴` | interval `λ⁻⁶` | Gaussian `e^{−λ²}` |
|---|---|---|---|---|---|---|---|
| 1.5 | 1.03e−1 | 1.61 | 1.05e−1 | 1.56 | 3.95e−1 | 8.78e−2 | 1.05e−1 |
| 2.0 | 1.65e−2 | 1.93 | 1.77e−2 | 1.82 | 1.25e−1 | 1.56e−2 | 1.83e−2 |
| 2.5 | 1.97e−3 | **2.80** | 1.73e−3 | **2.94** | 5.12e−2 | 4.10e−3 | 1.93e−3 |
| 3.0 | 3.13e−4 | **3.35** | 5.22e−5 | 4.97 | 2.47e−2 | 1.37e−3 | 1.23e−4 |
| 3.5 | 7.16e−5 | **3.62** | 3.53e−6 | 6.02 | 1.33e−2 | 5.44e−4 | 4.79e−6 |
| 4.0 | 1.68e−5 | **3.93** | 5.44e−8 | 8.07 | 7.81e−3 | 2.44e−4 | 1.13e−7 |
| 4.5 | 6.11e−6 | **3.98** | — | — | 4.88e−3 | 1.20e−4 | 1.61e−9 |

Three things, and they are the point of the whole note:

1. **The measured `δ` exceeds `2` throughout the range that matters.** For `λ ⩾ 2.5` the hot prime
   gives `δ ≈ 2.8 → 4.0` and the cold prime `≈ 2.9 → 8.1`. Conj:SA needs `δ > 2`. **The truth is
   comfortably on the right side of the target, and by a margin that is visible rather than
   asymptotic.**
2. **The cold prime is Gaussian to two digits** (`1.05e−1` vs `1.05e−1`, `1.77e−2` vs `1.83e−2`,
   `1.73e−3` vs `1.93e−3`); the hot prime is **up to `150×` above Gaussian at `λ = 4`** — yet still
   `15×` *below* the interval profile `λ^{−6}`. So even a hot prime beats an interval, which is
   exactly the content of C4.
3. **The free Chebyshev bound is lossy by `4×` at `λ = 1.5` and `460×` at `λ = 4`.** That is the room
   available, in the coordinate where it needs to be exploited.

`[DUAL QUANTISATION — a consistency check]` `S(u,v) = S(uw, vw²)` for every `w ∈ μ_n` (substitute
`x → wx`), so the level sets of `|S|` are unions of orbits of size `n` — or `n/2` on `u = 0`, whose
stabiliser is `{±1}`. The measured counts obey it: `385 = 1 + 6n`, `1057 = 1 + 16n + n/2`, with the
isolated `1` being the trivial frequency `(0,0)`. This is **Lemma 6's quantisation in the dual
variable** — the same `{0} ∪ [·, ∞)` phenomenon as `T₂`.

---

## 3b. What the best conceivable *pointwise* bound buys — and why it is still one log short `[DERIV]`

The exact 4th moment also lets one run the pointwise route to its ceiling. Peel the trivial frequency
(`|S(0,0)| = n`, contributing `n⁶/p² ≈ n²`), then use `|S|⁶ = |S|²·|S|⁴`:

```text
      R₃  ⩽  n⁶/p²  +  ( max_{(u,v) ≠ (0,0)} |S| )² · p⁻² Σ|S|⁴
          =  O(n²)  +  ( max_{≠0} |S| )² · (2n² − n) .
```

So the whole pointwise route is governed by one quantity, and the arithmetic is entirely in it:

| assume | get |
|---|---|
| `max_{≠0}|S| ⩽ n` (trivial — Weil is *no better* at `|G| ≍ √p`) | `Exc ≪ n⁴` |
| `max_{≠0}|S| ≪ √(n log p)` (full square-root cancellation, the Gaussian truth) | **`Exc ≪ n³ log n`** |
| `max_{≠0}|S| ≪ √n` (no log — false) | `Exc ≪ n³` |

> ### `[CONSEQUENCE]` **Even a perfect pointwise square-root-cancellation bound only reaches the
> interval answer `n³ log n`.** Conj:SA is *strictly* beyond every pointwise estimate, because the
> Gaussian maximum genuinely is `√(2n ln p)` — measured `4.9√n` at `n = 64, p = 7937` against
> `√(2 ln p) = 4.24`. The missing log cannot come from a bound on `max|S|`; it can only come from the
> **distribution** of `|S|`, i.e. from `δ > 2` in §3.

`[AND THE POINTWISE INPUT IS ITSELF OPEN]` For a multiplicative subgroup `G ⩽ F_p^*` at exactly
`|G| ≍ √p`, Weil gives only `|Σ_{x∈G} e_p(ux)| ⩽ √p ≈ n` — the trivial bound — because the sum
decomposes into `m = (p−1)/n` Gauss sums each of modulus `√p`. `|G| ≍ p^{1/2}` is the classical
barrier for subgroup exponential sums. So the pointwise route needs an open theorem to reach a bound
that is *still* one log short of the target.

**That is the cleanest statement of the shape of this problem I have:** the pointwise ceiling is
`n³ log n` = the interval, and Conj:SA is exactly the claim that `μ_n` beats the interval — which
by §3 is a statement about the large-values profile and nothing else.

---

## 4. Literature verdict — I was wrong about the route, right about the object `[SWEPT]`

A full sweep of the large-values literature came back. **Three of the four reasons I gave below for
pursuing this are refuted.** Recording that before anything else.

### 4.0 The object is named, and our record IS the published record

By orthogonality, `p⁻²Σ_{u,v}|S(u,v)|^{2s} = J_s(μ_n)`, the **quadratic Vinogradov system** —
in the subgroup literature, `Q_3(1,2;G)` of Ostafe–Shparlinski–Voloch. So:

| | |
|---|---|
| our 2nd moment `= n` | `J_1` |
| our 4th moment `= 2n²−n` | `J_2` — the literature source is **Kurlberg–Rudnick 2001, Lemma 5** |
| **our open 6th moment** | **`J_3(μ_n)` = `Q_3(1,2;G)`** |

> **`[OSV 2024, Cor. 3.4]`** `Q_3(m,n;G) ≪ τ^{11/3} + τ⁵/p` for `G ⩽ F_p^*`, `τ = |G|`, with no
> hypothesis on `τ` vs `√p`.
> *Ostafe–Shparlinski–Voloch, "Weil sums over small subgroups", Math. Proc. Camb. Phil. Soc. 176
> (2024) 39–53, arXiv:2211.07739.*

At `n ≍ √p` the second term is `n⁵/p ≈ n³` — already harmless — so the bound is `n^{11/3}`.
**That is exactly our banked M7**, arrived at independently. Two consequences worth flagging loudly:

1. **`n^{11/3}` is the published world record for our exact quantity.** M7 is not a curiosity; it
   reproduces the state of the art.
2. **`RESULTS.md:395`'s `n^{18/5} = n^{3.6}` would *beat* it** (`11/3 = 3.667`). If that claim
   survives, it is a publishable improvement on OSV 2024, not merely an internal step. `[FOR THE
   CORPUS LANE — this raises the stakes on refereeing `n^{18/5}` considerably.]`

Second-best for arbitrary `A ⊆ F_p` with `|A| ≪ p^{1/2}`: `J_s(A) ≪ |A|^{2s−2−1/9}`, i.e. `n^{35/9} =
n^{3.889}` at `s=3` — **Mansfield–Mudgal 2024, Thm 1.3** (arXiv:2310.02950), weaker because it never
uses multiplicativity. They state `J_s ≪ |A|^{2s−3+ε}` as the desirable target and record it **open**.

### 4.1 `[CORRECTION]` The `δ`-ladder has no partial-credit regime

My §3 table presented `δ` as a dial with intermediate progress meaningful. **For bounded `λ` that is
false.** Chebyshev on the `2s`-th moment gives `N(λ) ⩽ p²λ^{−2s}J_s/n^s`, so any `J₃ ⩽ Cn^{3+κ}`
yields `N(λ) ⩽ Cp²n^{κ}λ^{−6}` — which beats the free `2p²λ^{−4}` **only if `Cn^κ ≪ λ²`**. For `λ` in
a bounded range that forces `κ = 0` *and* an absolute constant.

> **So for bounded `λ`, the large-values question and the sixth moment are literally the same problem,
> and nothing short of `J₃ ≍ 6n³` with an absolute constant helps at all — not even `n³ log n`.**
> The ladder in §3 is a correct *equivalence*, and it correctly identifies `δ > 2` as the target and
> `μ_n`-beats-interval as the content. It is **not** a route with intermediate wins. I oversold it.

This also **confirms** the paucity reading: an independent computation of `J₃(μ_n)/n³` gives
`5.49, 5.79, 5.88, 5.94, 5.99` at `n = 16, 32, 64, 128, 256` → `6`. That is exactly §2's "`S` is
Gaussian at the sixth moment", verified from the other side, and it says Conj:SA is a **paucity**
statement — only the permutation solutions survive — which is strictly stronger than the
Vinogradov-type exponent conjecture.

### 4.2 `[CORRECTION]` The machinery I pointed at does not transfer

- **No large-values / level-set theorem exists for subgroup support, at any size of `μ_n`.** The
  literature is uniformly pointwise maxima or full moments; **Chebyshev-on-moments is the entire
  toolkit**. There is no intermediate "how many frequencies are large" theorem to borrow.
- **Bombieri–Iwaniec / Huxley**: presuppose an interval and a smooth real phase (Poisson, Farey
  dissection, double large sieve). No finite-field or subgroup analogue exists.
- **Montgomery / Jutila large values for Dirichlet polynomials**: input is well-spacing of points in
  `ℝ` plus the Dirichlet mean value theorem. Nothing to transfer.
- **Decoupling / efficient congruencing**: Bourgain–Demeter–Guth and Wooley carry an `N^ε` in the
  **diameter**; `μ_n` has diameter `≈ p` with `|μ_n| ≈ p^{1/2}`, so `p^ε` swamps everything. Mudgal's
  diameter-free programme exists **only for `A ⊆ ℤ`** and cannot transfer, since the two congruences
  do not lift to equations over `ℤ`. This is why Mansfield–Mudgal wrote a separate finite-field paper.
- **Chen–Shparlinski "On large values of Weyl sums"**: despite the title, Hausdorff-dimension metric
  theory for real coefficients over `[1,N]`. Not applicable.

So my "unswept and large literature" claim was wrong: it is unswept because **it does not exist**.

### 4.3 `[NEW LEAD]` The `√p` barrier has a specific pressure point

Two walls coincide exactly at `n = √p`:
- **completion/Weil**: completing `S(G;f)` to a full sum costs `p^{1/2}`, which *equals* `n` — so
  Weil is exactly trivial here. (This is §3b's observation, confirmed: OSV eq. (1.3) says nontrivial
  only for `τ ⩾ p^{1/2+ε}`.)
- **Stepanov/point-count**: after `x → x^s` with `s = (p−1)/τ`, the curve has degree `d ≈ 2s ≈ 2√p`,
  and Weil's `q + O(d²q^{1/2})` is worse than trivial once `d ⩾ q^{1/2}` — OSV say "which is exactly
  the range of our interest". Only **Voloch's** `#{F=0} ⩽ 4d^{4/3}p^{2/3} + 3p` survives.

> **The `d^{4/3}` in Voloch's bound is where the `11/3` comes from.** Sharpening that single exponent
> is the most direct attack on `n^{11/3}`, and it is a concrete, local question rather than a
> programme.

And for `(m,n) = (1,2)` the OSV curve degenerates to a **translated modular hyperbola**
`(u−A)(v−A) = (A²−B)/2`. **That is exactly the hyperbola collapse already in
`experiments/self_dual_incidence_count.py`** (`(u₂−c)(u₃−c) = D`, `c = v₁+v₂−1`,
`D = (v₁−1)(v₂−1)`) — arrived at independently, and it is the real content of the problem.

### 4.4 `[LOOP CLOSED]` Voloch's `d^{4/3}` **is** Corvaja–Zannier's `n^{2/3}`, and we have measured its lossiness

OSV substitute `x → x^s` (`s = (p−1)/τ ≈ n`) to convert "`x ∈ μ_n`" into "`x` is an `s`-th power",
raising the curve degree to `d ≈ 2s ≈ 2√p`. Voloch then gives `4d^{4/3}p^{2/3} + 3p`. In the original
variables that same curve is the conic `Σx_i = A, Σx_i² = B` intersected with `μ_n` — **which is
`R(z)`**, and the bound it yields pointwise is exactly Corvaja–Zannier's `R(z) ≪ n^{2/3}`.

So the three routes we have been treating as distinct — OSV's `n^{11/3}`, CZ/M7's `n^{11/3}`, and the
`3h ⩽ R` route — all lose **the same `n^{2/3}`**, and it is the same `n^{2/3}` as `11/3 − 3`.

**And we have measured how lossy that pointwise input is.** From the rotation-normalised scans,
`max_z R(z)` over the whole window:

| `n` | measured `max_z R` | CZ/Voloch allows `n^{2/3}` | Poisson prediction `≈ ln(p²)/ln ln(p²)` | lossiness |
|---|---|---|---|---|
| 64 | 10 | 16 | 8.5 | 1.6× |
| 128 | 12 | 25 | 9.3 | 2.1× |
| 256 | 18 | 40 | 10.1 | 2.2× |
| 512 | 15 | 64 | 10.8 | 4.3× |
| 1024 | 14 | 102 | 11.5 | 7.3× |

> **The truth is `max_z R ≍ log p / log log p`, not `n^{2/3}`** — it is a Poisson maximum, matching the
> exact first-and-second-moment computation of §2 of the companion note. The pointwise input every
> known route uses is lossy by `n^{2/3}/log n`, and **that is the entire exponent gap.**

This is a *coherent* picture rather than a new route: it says improving Voloch's `d^{4/3}` for our
specific curve is not a side quest — it is the same target as everything else on the board. It also
says why it is hard: the truth is logarithmic and the tool is polynomial.

**Read in full:** OSV arXiv:2211.07739 §1.2, §2.2 (Lemma 2.2), §3.1–3.2 (Lemma 3.3, Cor. 3.4) — 8
pages. Then Mansfield–Mudgal §1 and Lemma 3.1 for the independent hyperbola-incidence technique,
which does *not* use multiplicativity and could plausibly be combined with subgroup structure.

---

## 4x. Why I thought this was worth pursuing `[SUPERSEDED by §4 — kept for the record]`

1. **It satisfies all four constraints.** (C1) a large-values estimate produces an explicit constant;
   (C2) it is not a classification; (C3)/(C4) `μ_n` enters as the support of the sum, so the
   `n = 2^v` structure and the difference from an interval are available rather than erased —
   for an interval `S(u,v)` is a classical Weyl sum and the corresponding count is the known
   `J_{3,2}(N) ≍ N³ log N`.
2. **It is the first coordinate in which the record and the target are the same kind of object**
   differing only in an exponent, so partial progress is meaningful: **any `δ > 0.8` beats the
   record**, and no classification is needed.
3. **The literature is unswept and it is large.** Large values of exponential sums and Dirichlet
   polynomials: Bombieri–Iwaniec, Huxley's method, Heath-Brown's `k`-th derivative and
   determinant methods, Montgomery's and Jutila's large-values theorems, Bourgain–Demeter decoupling
   (which proves exactly the mean-value form of `J_{3,2}` for intervals). The corpus has swept
   incidence geometry, sum-product, Littlewood–Offord, `p`-adic Newton polygons, and universal
   hashing; **it has not swept large values.**
4. **The measurement points at the right `λ`.** The excess sits at `λ ∈ [3,5]`, i.e. `|S|² ≈ 10n`
   — deep in the range where a `λ^{−6}` bound is far from the Gaussian truth but where Chebyshev
   on the fourth moment is genuinely lossy.

`[CAVEAT — the honest one]` The `λ` cut-off at `√n` is where `(0,0)` and its companions sit; the
derivation above treats them as negligible (`n⁶/p² ≈ n²`, i.e. `O(1)·n³/n`), which is correct but
should be written out carefully before the reduction is banked as a theorem rather than a derivation.
The band table is `n = 64` only — **two hot primes and one cold one, at one scale.** The *direction*
of the effect (shoulder up, extreme tail down, moments 2 and 4 fixed) is unambiguous and is what the
argument uses; the numerical profile is not claimed to be stable across `n`.

---

## 5. Status

| item | tag |
|---|---|
| `p⁻²Σ|S|² = n` and `p⁻²Σ|S|⁴ = 2n²−n` — **identical at hot and cold primes** | **[THM + VERIFIED]** |
| moments 2 and 4 carry no arithmetic; **the entire content of Conj:SA is the 6th** | **[DERIV]** |
| `S` is complex-Gaussian through 4th moments for free (`E|S|⁴ = 2(E|S|²)²`) | **[THM]** |
| **`D₃ = 6n³−9n²+4n` IS the complex-Gaussian 6th moment**, so `Exc` = deviation from Gaussian | **[DERIV]** |
| **`Conj:SA ⟺ S is Gaussian at the 6th moment up to `O(1)`**; an interval fails by exactly `log N` | **[DERIV]** |
| the hot-prime excess lives in `|S| ∈ [3,5)√n`, moved out of `[1,3)√n` | **[MEASURED — `n=64`]** |
| the extreme tail `|S| > 6√n` **decreases** at hot primes; `max|S| = n` at all primes | **[MEASURED]** |
| ⟹ **any method controlling only `max|S|` is blind to Conj:SA** (retires LP/Weil-pointwise) | **[DERIV]** |
| **`Conj:SA ⟺ ∫6λ⁵N(λ)dλ = O(p²)`**, `N(λ) = #{(u,v) : |S| ⩾ λ√n}` | **[DERIV — headline]** |
| `N(λ) ≪ p²λ^{−6}` gives `Exc ≪ n³ log n` — **exactly the interval answer `J_{3,2} ≍ N³log N`** | **[DERIV]** |
| so **C4 ("distinguish `μ_n` from an interval") is, here, exactly `δ > 2` vs `δ = 2`** | **[DERIV]** |
| the 4th moment gives `N(λ) ⩽ 2p²λ^{−4}` free — **and that is exactly the trivial `n⁴`** | **[DERIV]** |
| `N(λ) ≪ p²λ^{−4−δ} ⟹ Exc ≪ n^{4−δ/2}`; record is `δ = 0.8`, target `δ = 2` | **[DERIV]** |
| the required bound is `≈2000×` weaker than the Gaussian truth at `λ = 4` | **[DERIV]** |
| **measured `δ ≈ 2.8–4.0` (hot) and `2.9–8.1` (cold) for `λ ⩾ 2.5` — both exceed the needed `δ > 2`** | **[MEASURED]** |
| cold prime is Gaussian to two digits; hot prime is `150×` above Gaussian but `15×` **below** `λ^{−6}` | **[MEASURED]** |
| the free Chebyshev bound is lossy by `4×` (`λ=1.5`) to `460×` (`λ=4`) | **[MEASURED]** |
| dual quantisation `S(u,v) = S(uw,vw²)` ⟹ `N(λ) ≡ 1 mod n/2`; verified `385 = 1+6n`, `1057 = 1+16n+n/2` | **[THM + MEASURED]** |
| pointwise ceiling: `max_{≠0}|S| ≪ √(n log p)` + exact 4th moment ⟹ `Exc ≪ n³ log n` only | **[DERIV]** |
| ⟹ **Conj:SA is strictly beyond every pointwise bound**; the missing log is distributional | **[DERIV]** |
| and the pointwise input is itself open — Weil is trivial at `|G| ≍ √p`, the classical barrier | **[DERIV]** |
| the object is `J₃(μ_n) = Q_3(1,2;G)`, the **quadratic Vinogradov system** | **[LIT]** |
| **`n^{11/3}` = OSV 2024 Cor. 3.4 is the published record — our M7 reproduces it independently** | **[LIT]** |
| **⟹ `RESULTS.md:395`'s `n^{18/5}` would *beat* the published record** | **[FOR THE CORPUS LANE]** |
| our 4th moment `2n²−n` is Kurlberg–Rudnick 2001 Lemma 5 | **[LIT]** |
| independent numerics `J₃/n³ = 5.49, 5.79, 5.88, 5.94, 5.99 → 6` confirm the Gaussian/paucity reading | **[LIT — confirms §2]** |
| `[CORRECTION]` for bounded `λ` the `δ`-ladder has **no partial credit**: `Cn^κ ≪ λ²` forces `κ=0` | **[LIT — I oversold §3]** |
| `[CORRECTION]` Bombieri–Iwaniec, Huxley, Montgomery, Jutila, decoupling **do not transfer** | **[LIT]** |
| **no large-values theorem exists for subgroup support at any size** — Chebyshev is the whole toolkit | **[LIT]** |
| `[LEAD]` Voloch's `d^{4/3}` is where `11/3` comes from — sharpening it is the direct attack | **[LIT — actionable]** |
| the OSV curve at `(m,n)=(1,2)` **is** our translated modular hyperbola | **[LIT — independent confirmation]** |
