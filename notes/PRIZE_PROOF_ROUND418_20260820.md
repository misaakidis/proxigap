# THE PRIZE — ROUND 418 (analytic; the address calculus, and one closed form that subsumes it): **the whole digital picture collapses to a single identity — substituting `θ = z/(1+z)` turns the certificate's generating function into `F(z) = (1+z)^m\prod_c(1+θφ_c)^{μ_c}` with `φ_c = x^c-1`, because in characteristic `2` a doubled cell is exactly `(1+θφ_c)^2 = 1+θ^2φ_{2c}` — so **`\bar E_j = \sum_r \binom{m-r}{j-r}h_r` with `h_r = e_r(\{φ_c\}^{μ_c})`**, the configuration entering only through a multiset and the pencil only through a row of binomial coefficients (verified `15000/15000`); the weights are one Kummer condition with a FIXED mask, `\binom{m-r}{j-r}` odd `\iff \mathrm{bits}(j-r)\cap\mathrm{bits}(m-j)=∅`, which is why a clean `j \bmod 4` dichotomy can exist at all; and three things fall out in a line each — **416-A** (even `j`: the `r=0` term is `h_0=1` and everything else lies in `(u)`, so `\bar E_j ≡ 1 \bmod u ≠ 0`), **torsion-is-free** (odd `j` forces odd `r`, and `H = αβ^2` makes odd `r` require an odd-size subset of the SINGLES, so `A = ∅ ⟹ \bar E_j = 0` — the cell-closed locus derived digitally rather than by peeling), and **the address calculus** (`\mathrm{ord}_u(x^c-1) = \mathrm{lowbit}(c)`, verified, so the `u`-digits literally read the addresses: digit `1` is `N_0\binom{m-1}{j-1}` and digit `2` is `N_1\binom{m-1}{j-1}`, whence **`j ≡ 1 \bmod 4` forces the singles' bit-0 and bit-1 counts both even**); finally the converse is relocated, not solved: over `ℤ[ζ_n]` the entire odd-`j` family is `[w^i](VG) = 0` with `U^2-wV^2 = \prod_{z∈Z}(1-z^2w)` and `V ≡ 0 \iff A = ∅`, so "the family is exactly the torsion locus" is precisely "one coefficient of `VG` vanishing forces `V ≡ 0`"** — **(418-A, the closed form)**; **(418-B, the Kummer criterion)**; **(418-C, 416-A in one line)**; **(418-D, parity selection and the torsion locus)**; **(418-E, the address calculus)**; **(418-F, the char-`0` form and the degree count)**; **(418-G, honest state)**

**2026-08-20.** Analytic; two identity checks (`15000/15000` closed form, `20000/20000` digit-1
formula, `ord_u` exact). Continues 416. Scripts: `experiments/closed_form_20260820.py`,
`experiments/address_digit_20260820.py`.

---

## 0. Setting

`n = 2^k`, `d = n/2`, `R/2R = 𝔽_2[x]/(x^d+1) = 𝔽_2[u]/(u^d)` with `u = 1+x` and `x` of order `d`.
Rate `1/2`: `κ = n/2`, `s = κ+2`, `m = n-s = 2^{k-1}-2`. A configuration `T ⊂ μ_n`, `|T| = m`, has
cell multiplicities `μ_c ∈ \{0,1,2\}` (`A` = singles, `B` = doubles, `a+2b = m`), and
`\bar E_j := e_j(T) \bmod 2` — the **horizon** value, sign-blind by the Flip Lemma.

## 1. 418-A — the closed form [proved; verified 15000/15000]

Over `𝔽_2`, with `θ := z/(1+z)` and `φ_c := x^c - 1`:

> `1 + x^cz = (1+z)\bigl(1 + θφ_c\bigr)`, and a **doubled** cell gives
> `(1+θφ_c)^2 = 1 + θ^2φ_c^2 = 1 + θ^2φ_{2c}`.

The second identity is the Frobenius: squaring the single *is* the double. Hence

> ### `\;F(z) = \prod_c (1+x^cz)^{μ_c} = (1+z)^m\prod_c\bigl(1+θφ_c\bigr)^{μ_c}\;`

and, extracting `[z^j]` from `θ^r = z^r(1+z)^{-r}`,

> ### `\;\bar E_j \;=\; \sum_{r\ge0}\binom{m-r}{j-r}\,h_r,\qquad h_r = e_r\bigl(\{φ_c\}^{μ_c}\bigr).`

**The configuration enters only through the multiset `\{φ_c\}`; the pencil enters only through a
row of binomial coefficients.** Everything below is a corollary.

## 2. 418-B — the weights are one Kummer condition with a fixed mask [proved]

By Kummer, `\binom{N}{K}` is odd iff `K + (N-K)` carries nowhere. With `N = m-r`, `K = j-r`, the
complement `N-K = m-j` is **independent of `r`**:

> ### `\;\binom{m-r}{j-r}\ \text{odd}\iff \mathrm{bits}(j-r)\cap\mathrm{bits}(m-j) = ∅.`

The pencil index acts as a single fixed mask rather than a moving target — which is why a clean
`j \bmod 4` dichotomy exists at all (418-E).

## 3. 418-C — 416-A in one line [proved]

At rate `1/2`, `m` is even and `\binom mj` is odd for every even `j` (Lucas; `m = 1\cdots10`).
So for even `j` the `r=0` term is `h_0 = 1` while every `r\ge1` term lies in `(u)`:

> ### `\bar E_j ≡ 1 \pmod u`, hence `\bar E_j ≠ 0`: **the even pencils die because `h_0` survives.**

## 4. 418-D — parity selection, and the torsion locus derived [proved]

For **odd `j`**, `m-j` is odd, so `\mathrm{bit}\,0 ∈ \mathrm{bits}(m-j)`, so by 418-B `j-r` must be
even: **only odd `r` contribute.** Splitting the multiset,

> `H(θ) = \prod_A(1+θφ_c)\cdot\prod_B(1+θφ_c)^2 = α(θ)\,β(θ)^2`, so `h_r = \sum_i a_{r-2i}b_i^{\,2}`,

and `β^2` carries only even powers of `θ`. Hence an **odd** `r` requires an odd-size subset of the
**singles**. Therefore

> ### `A = ∅ \Longrightarrow h_{\rm odd} = 0 \Longrightarrow \bar E_j = 0` for every odd `j`.

The cell-closed (torsion) locus lies in the family automatically — derived from the digit
structure, not from the peeling identity. **One calculation gives both halves of the trichotomy:
even `j` dies because `h_0` survives; odd `j` is free on torsion because only the singles reach
odd `r`.**

## 5. 418-E — the address calculus [proved; verified]

> ### `\;\mathrm{ord}_u\bigl(x^c-1\bigr) = \mathrm{lowbit}(c)\;` — the `u`-order of a cell's contribution is its address's lowest set bit.

(This is `v_𝔮(ζ^c-1) = \gcd(c,n)` reduced mod `2`.) With 418-A/B the digits read the addresses:

| digit | value | why |
|---|---|---|
| `[u^0]` | `\binom mj` | `h_0 = 1` |
| `[u^1]` | `N_0\,\binom{m-1}{j-1}` | only `h_1 = a_1` reaches `u^1` |
| `[u^2]` | `N_1\,\binom{m-1}{j-1}` | `h_3` starts at `u^3`; and `\binom{m-2}{j-2}` is **even** for odd `j` |

where `N_i = \#\{c ∈ A : \text{bit } i \text{ of } c\}`. Since `m-1 = 2^{k-1}-3` has bit `1`
clear, `\binom{m-1}{j-1}` is odd exactly for `j ≡ 1 \bmod 4`:

> ### `\;j ≡ 1 \pmod 4 \Longrightarrow N_0` and `N_1` are **both even** — the singles' bit-`0` and bit-`1` counts are constrained; for `j ≡ 3 \pmod 4` both digits are vacuous.

The clean run stops at `u^2`: from `u^4` on, `h_3 = a_3 + a_1b_1^2` contributes and
`\binom{m-3}{j-3}` is not uniformly even.

**This matches the exhaustive data exactly.** `|ℱ_j| = \binom{n/2}{n/4-1}` (the crystal — torsion
and nothing else) precisely for `j ≡ 1 \bmod 4`: `j = 1,5` at `n = 16` and `j = 1,5,9,13` at
`n = 32`; strictly larger for `j ≡ 3 \bmod 4` (`392` at `n=16`; `28048, 723280, 28048` at `n=32`).

## 6. 418-F — the char-`0` form: where the converse must come from [proved]

Over `ℤ[ζ_n]`, split the singles' generating function by parity,
`\prod_{z∈Z}(1+zt) = U(t^2) + t\,V(t^2)`, and let `G(w) = \prod_{y∈Y}(1-yw)` for the doubles'
squares. Then the **entire odd-`j` family is one statement**:

> ### `\;e_{2i+1}(T) = 0 \iff [w^i]\bigl(V(w)G(w)\bigr) = 0,\qquad U^2 - wV^2 = \prod_{z∈Z}(1-z^2w)`

— the norm identity (402-A) in generating-function form. Since `Z` is pair-free,
`V ≡ 0 \iff Z` is closed under negation `\iff A = ∅`. Hence:

> ### "the family is exactly the torsion locus" `\;\equiv\;` "**one coefficient of `VG` vanishing forces `V ≡ 0`**".

A degree count gets partway: `\deg(VG) = \deg V + b`, so at `j = m-1` the tested coefficient sits
at the **top** degree, where the leading coefficients multiply — so `e_{m-1}(T) = 0` with `A ≠ ∅`
forces `e_{a-1}(Z) = 0`, a nontrivial rigidity condition on the singles. (At `n = 32` that is
`j = 13`, and the run gives `|ℱ_{13}| = 11440` — torsion only.)

## 7. 418-G — status

```
418-A  PROVED (+15000/15000): Ebar_j = sum_r C(m-r, j-r) h_r,  h_r = e_r({x^c - 1}^{mu_c}).
       Config enters as a multiset; pencil enters as a row of binomials.
418-B  PROVED: C(m-r, j-r) odd  <=>  bits(j-r) ^ bits(m-j) = empty.  The mask m-j is FIXED.
418-C  PROVED: 416-A in one line -- even j keeps h_0 = 1, so Ebar_j = 1 mod u.
418-D  PROVED: odd j => only odd r; H = alpha*beta^2 => odd r needs odd-size subsets of the
       SINGLES; hence A = empty => Ebar_j = 0.  Torsion-is-free, derived digitally.
418-E  PROVED (+verified): ord_u(x^c - 1) = lowbit(c).  Digit 1 = N_0*C(m-1,j-1), digit 2 =
       N_1*C(m-1,j-1).  j = 1 mod 4 forces N_0, N_1 even.  Matches n=16 and n=32 exactly.
418-F  PROVED (reformulation): odd-j family  <=>  [w^i](V*G) = 0 with U^2 - wV^2 = prod(1-z^2 w);
       V = 0 <=> A = empty.  Degree count pins j = m-1 to the top coefficient.
OPEN   The converse for j = 1 mod 4 (measured true at n = 16, 32): digits u^1, u^2 give two
       parities only, and h_3 enters from u^4.  The finish is 418-F's rigidity, not more digits.
```

## Fences

418-A is an identity in `𝔽_2[u]/(u^d)[[z]]` (`1+z` is a unit as a power series); it is verified
exhaustively over random configurations at `n = 16` for every `j`, `15000` checks, zero
mismatches. 418-B is Kummer. 418-C/D are corollaries of 418-A and are complete as displayed.
418-E's valuation identity is verified for every `c`; the digit-1 formula was verified
`20000/20000` in round 416; the digit-2 formula is derived here and follows from 418-A/B but has
not been checked independently. 418-F is a reformulation, not a bound — the degree count settles
only `j = m-1`, and only conditionally on `e_{a-1}(Z) ≠ 0`. **The `j ≡ 1 \bmod 4` converse is
open**, and with it the exact census for a quarter of the pencils. All statements are at rate
`1/2` on a `2`-power domain; nothing here transfers to non-`2`-power orders (R1).

**The prize is not proved.** But the digital half of the program now runs on one identity: the
configuration is a multiset, the pencil is a row of binomial coefficients, and the digits of the
certificate are the bits of the addresses.
