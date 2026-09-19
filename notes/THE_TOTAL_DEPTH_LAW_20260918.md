# The total-depth law — an upper bound on valuations, attached to an exact identity

*2026-09-18. Harness `experiments/ns1006b_total_depth_law.py` (`PASS L0–L10`, ~50 s, stdlib, exact).
Status tags as in `AGENTS.md`. **This note states a conjecture that implies `(K1)`; it does not prove
it. The prize is not proved.***

## 1. The identity `[P]` (classical)

For any `x_1,…,x_n`, with `e_j = e_j(x)` and `δ = (n−1, n−2, …, 1)`:

> **`∏_{a<b}(x_a + x_b) = s_δ(x) = \det\big[e_{δ_i − i + j}\big]_{1≤i,j≤n−1}`**

— the staircase Schur function, by dual Jacobi–Trudi. This is **Orlando's formula**: the determinant is
the `(n−1)`-st Hurwitz determinant of `E(Y) = Σe_jY^j`, and its **main diagonal is `e_1e_2⋯e_{n−1}`**, the
product of all interior records. At `n = 4`: `∏(x_a+x_b) = e_1e_2e_3 − e_3^2 − e_1^2e_4`.

Grep before writing: `Orlando`, `Hurwitz matrix`, `Hurwitz det`, `Routh`, `Sylvester equation` — no
relevant file in the repo.

For `x_t = ζ^t`, `T ⊂ ℤ/2h`: the left side is the **strong antichain**, nonzero iff `T` is pair-free
(equivalently: the Sylvester operator `X ↦ DX + XD`, `D = \mathrm{diag}(x_t)`, is invertible), and its
valuation is known in closed form and is **section-free**:

> `v\big(∏_{a<b}(x_a+x_b)\big) = Ω(T) := Σ_{a<b} 2^{v_2(t_a − t_b)}`, which depends only on the fold `V`.

All Hurwitz minors are staircase Schur functions `= ` Schur `P`-functions, so the whole Routh–Hurwitz
data of `E_T` lies in the ring blind to antipodal pairs (it depends only on the odd windings of `T`).

## 2. The law `[C]`, measured `[T]`/`[M]`

> ### (TD) For every pair-free `T ⊂ ℤ/2^m` with `|T| = n ≥ 2`: `D(T) := Σ_{0<j<n} v(e_j(T)) ≤ Ω(T)`.
> Equivalently: `e_1e_2⋯e_{n−1} \not≡ 0 \pmod{π^{Ω(T)+1}}` — the diagonal of the Hurwitz determinant is
> never deeper than the determinant.

**(TD) implies `(K1)`** (a vanishing record makes `D = ∞`), and it bounds every record of every
section over a fold by one section-free number: `v(e_j(T_ε)) ≤ Ω(V)`.

| range | sets | violations | equalities |
|---|---|---|---|
| `h = 4`, exhaustive (all folds, all sections) | 72 | 0 | 40 |
| `h = 8`, exhaustive | 6 544 | 0 | 592 |
| `h = 16`, all 4-subsets × sections + 3 000 random | 17 560 | 0 | 4 721 |
| `h = 16`: 4 000 random 8-sets; 3 000 sections of the full half-system (scratch) | 7 000 | 0 | 1 |
| `h = 32`: 40 000 4-sets, 4 000 8-sets (scratch) | 44 000 | 0 | 10 238 |
| wall `[0,h)∖\{0,h/2\}`, `h = 32, 64`, incl. the deep sections | — | 0 | `D/Ω = 0.36, 0.29` |

The valuation routine reproduces the banked depths `v(e_{15}) = 64` (`h = 32`) and
`v(e_{31}) = 154 = 5h/2 − 6` (`h = 64`) — L0. Equality holds for every 2-set, for about a third of
4-sets, and is approached at `n = 8` (`0.92–0.95`) and on the full half-system (`0.92, 0.81, 0.71, 0.63`
at `h = 8…64`): the law is tight where `\binom nj` is even for every interior `j`, and loose
(`≈ 0.3`) on the deep wall family that broke `(DEPTH2)` and `(K1^{++})`.

## 3. Why this is the right kind of statement

`notes/BRIEFING_FOR_A_NEW_AGENT_20260917.md` §4(a): every tool in the Stickelberger family bounds a
valuation **from below**; `(K1)` needs a bound **from above**. (TD) is an upper bound, and it comes
with a reason to exist: an exact polynomial identity whose value is a product of `1 + ζ^d`, so its
valuation is known exactly, and whose expansion contains the product of the records as one term. It
is not place-based on a single record (which `CM_BLINDNESS` rules out): it constrains the **sum** over
all layers, where the palindrome `v(e_j) = v(e_{n−j})` is a symmetry rather than an obstruction.

## 3½. The inductive form: the law is subadditive along the FFT butterfly `[C]`, measured `[T]`/`[M]`

One-point induction fails (§4), but the radix-2 split `T = S ⊔ U` (even / odd exponents — the
Cooley–Tukey butterfly `E_T = E_S·E_U`, which preserves pair-freeness, `THE_COMPLETE_CHAIN` §5½) does not:

> ### (BF) `D(S ⊔ U) ≤ D(S) + D(U) + |S|·|U|`.
> **`[X]` 2026-09-19: (BF) is FALSE.** `T = \{4,7,8,12,18,26,28,34,47,54\} ⊂ ℤ/64`: `D(T) = 74 > 48 + 8 + 16`; first failure at conductor `64` (`n = 32`, `|U| = 2` exhaustively clean); (TD) itself is not violated. See `notes/THE_ORTHOCENTRE_THEOREM_20260918.md` §91 and `experiments/ns1006bp_bf_refuted.py`. Theorems 1 and 2 below remain true.

`|S||U| = v\big(∏_{s,u}(x_s+x_u)\big) = v(\mathrm{Res}(E_S(Y), E_U(−Y)))`, every cross pair being at `2`-adic
distance `1`. Since `Ω(S⊔U) = Ω(S) + Ω(U) + |S||U|` and everything rescales by `2^ℓ` when the first
split happens at bit `ℓ`, **(BF) at every node of the binary tree of `T` gives (TD) by induction from
the leaves** (`D = Ω = 0` on singletons), and (TD) gives `(K1)`. Measured: `0` violations in `64` and
`6 400` splits (exhaustive, `h = 4, 8`; L4), `2 361` and `2 432` random splits at `h = 16, 32` (scratch
`bf.py`); equality in `32`, `1 024`, `222`, `101` of them.

So the open statement is now local to one butterfly: *the total depth of a product of two record
polynomials, one in `ℚ(ξ)[Y]` and one in `ℚ(ξ)[ζY]`, exceeds the sum of the factors' depths by at most
the valuation of their cross-resultant.* At `n = 4`, split `2+2` with inner distances `a, b`: `a = b`
gives `(α,β) = (a+1, 2)` and equality; `a ≠ b` gives `α = \min(a,b)` and `β ≤ 4 + |a−b|`, attained
(scratch `n4tree.py`, `h = 16`, all sections).

## 3¾. What is proved about (BF) `[P]`

Notation: `O = ℤ_2[ζ]`, `π = 1−ζ`, `O' = ℤ_2[ξ]`, `ξ = ζ^2`. Every element of `O'` has **even** valuation, and
`O = O' ⊕ πO'`, so for `a, b ∈ O'`

> **(NT) `v(a + πb) = \min\big(v(a),\ 1 + v(b)\big)` — no tie is possible.**

Write the butterfly as `T = A ⊔ ζB` with `A, B ⊂ μ_h` (both pair-free, otherwise independent),
`a_i = e_i(A)`, `b_i = e_i(B) ∈ O'`. Then `e_j(T) = P_j + ζQ_j = (P_j + Q_j) − πQ_j` with
`P_j = Σ_{i\ \mathrm{even}}ξ^{i/2}a_{j−i}b_i`, `Q_j = Σ_{i\ \mathrm{odd}}ξ^{(i−1)/2}a_{j−i}b_i`, and by (NT), **exactly**,

> **`v(e_j(T)) = \min\big(v(P_j + Q_j),\ 1 + v(Q_j)\big)`.**  *(checked on every row of scratch `bf2.py`.)*

Both branches are **upper bounds** — this is the source of upper bounds the campaign lacked, and it
costs nothing: it is the parity dichotomy read as an inequality instead of an evaluation.

**Theorem 1 (leaf case).** *If `|B| = 1` (or `|A| = 1`) then `D(A ⊔ ζB) ≤ D(A) + D(B) + |A||B|`.*
*Proof.* `B = \{y\}`: `Q_j = y\,a_{j−1}`, so `v(e_j(T)) ≤ 1 + v(a_{j−1})` for `1 ≤ j ≤ |A|`, and summing,
`D(T) ≤ |A| + Σ_{i<|A|}v(a_i) = |A| + D(A)`. For `|A| = 1` rotate `T` by `ζ^{−1}`. ∎
No hypothesis on `A` is used beyond its records being nonzero; in particular **adjoining one point
of the opposite parity class never creates a vanishing record, and deepens the total by at most
`|A|`** — the quantitative form of `THE_COMPLETE_CHAIN` §5½'s "`\min(a,b) ≤ 1` is free".

**Corollary.** (TD), hence `(K1)` with the explicit bound `v(e_j(T)) ≤ Ω(T)`, holds for every `T` whose
binary tree is a **caterpillar** (at every split one side is a single point).

**Theorem 2 (`2+2`).** *(BF) holds for `|A| = |B| = 2`.* Let `v(a_1) = a = 2^{c_A+1}`, `v(b_1) = b = 2^{c_B+1}`
(`c` the `2`-adic distance inside each pair, read in `μ_h`), `a_2, b_2` units. Then
`e_1 = (a_1 + b_1) − πb_1`, `e_2 = (a_2 + ξb_2 + a_1b_1) − πa_1b_1`, `v(e_3) = v(e_1)`.
*If `a = b`:* `v(a_1+b_1) ≥ a+2`, so `v(e_1) = a+1`; and `a_2 + ξb_2` is a sum of two elements of `μ_h`
whose exponents differ by an **odd** number (both pair-sums have the parity of `c`, and `ξ` shifts by
one), so `v(a_2+ξb_2) = 2 < v(a_1b_1)` and `v(e_2) = 2`: `D = 2a + 4 = D(A)+D(B)+4`, **equality**.
*If `a < b`:* `v(e_1) = a`; need `v(e_2) ≤ 4 + b − a`. If `c_A ≥ 1` the exponent difference is again odd and
`v(e_2) = 2`. If `c_A = 0` (`a = 2`): `w := v(a_2+ξb_2) ∈ \{4, 8, …, ∞\}` and `v(a_1b_1) = 2 + b`; a tie
`w = 2+b` would need `2^{r} = 2 + 2^{c_B+1}` with `c_B ≥ 1`, impossible, so
`v(e_2) ≤ v(P_2+Q_2) = \min(w, 2+b) ≤ 2 + b`. ∎ *(The tie is excluded by a parity of exponent sums —
the same bit as the free lemma (CPG).)*

**Corollary.** (TD) — and `(K1)` with explicit depth bounds — for every pair-free `T` with `|T| ≤ 4`, at
every conductor, by induction over the tree (`2+1`, `3+1`, `1+3` are leaves, `2+2` is Theorem 2, and an
unsplit node rescales). This recovers known non-vanishing (`|T| ≤ 4`) by a new route and adds the
bound `D ≤ Ω`, sharp at `a = b`.

**What stops the general case.** Point-by-point induction inside one class is impossible — adding
`ζy` acts on `(P,Q)` by the twist `\begin{pmatrix}1 & ξyY\\ yY & 1\end{pmatrix}` (the spinor of
`THE_SECTION_FREE_FRAME` §5¾), but `D(B)` is not additive in the points of `B` (L3). Wholesale, the
first branch is `P + Q = E_A·\tilde E_B` with `\tilde E_B = Σ_i b_iξ^{⌊i/2⌋}Y^i`, and
`\tilde E_B ≡ E_B`, so `P + Q = E_{A⊎B} − π'(\dots)`: **the record of the multiset union `A ⊎ B` one
conductor down**, which may contain repeated points and antipodal pairs even though `A` and `B` do
not. The general step therefore needs (TD) for *multisets with pairs, corrected at order `π'`* — a
statement one level down and one order deeper. That is the precise shape of the remaining lemma.

## 3⅞. The law by resolution: octaves, and a characteristic-2 core `[C]`, measured `[T]`/`[M]`

Write both sides as integrals over the scale `s`: `D = Σ_{s≥1}Z_s`, `Z_s = \#\{j : π^s \mid e_j\}`, and
`Ω = Σ_{s≥1}W_s`, `W_s = \#\{a<b : x_a ≡ x_b \bmod π^s\}` — `W_s` is constant on each octave `2^{r−1} < s ≤ 2^r`,
where it counts pairs congruent mod `2^r`. So the two sides are spectra over the **octaves** of the
`2`-adic filter bank, and the cases of §3¾ (leaf, `2+2`, general) differ by how many tones each
sub-band carries.

- `[X]` **The law is not octave-local:** `Z_s ≤ W_s` is false (`T = \{0,1,2,3\}`: `v = (3,2,3)` against
  pair depths `(1,1,1,1,2,2)`; `Z_2 = 3 > W_2 = 2`). Depth leaks upward by less than one octave.
- **It is cumulative in resolution.** For every `s ≥ 1`:
  > **(TD_s)** `Σ_{0<j<n}\min\big(v(e_j(T)), s\big) ≤ Σ_{a<b}\min\big(v(x_a+x_b), s\big)`.
  `0` violations, every `s`: exhaustive at `h = 4, 8` (L5), `3001` sets each at `h = 16, 32` incl. the wall
  (scratch `trunc.py`). (TD_s) is a statement in the quotient `O/π^s`; `s = 1` is `\#\{j : \binom nj\ \text{even}\} ≤ \binom n2`;
  `s = ∞` is (TD).
- **For `s ≤ h` it has no signs and no cyclotomy.** `O/π^s = 𝔽_2[w]/(w^s)`, `ζ ↦ 1+w`, `−1 ↦ 1`. Untruncated:
  > ### (TD₂) For distinct integers `v_1,…,v_n`, over `𝔽_2[q]`: `Σ_{0<j<n}\mathrm{ord}_{q=1}\,e_j(q^{v_1},…,q^{v_n}) ≤ \mathrm{ord}_{q=1}∏_{a<b}(q^{v_a}+q^{v_b}) = Σ_{a<b}2^{v_2(v_a−v_b)}`.
  In characteristic `2` the right side **is the Vandermonde**, Orlando reads *Vandermonde `=` Hurwitz
  determinant of the `e_j`*, `E' = B(Y^2)` is the odd part, and `V^2 = \mathrm{disc}\,E = \mathrm{Res}(E, E')`: the law
  says the product of all coefficients of the even and odd parts of `E` has order at most that of their
  resultant. `0` violations on **all `65 519` subsets of `[0,16)`** (L6) and `7 000` random sets below `64`
  and `1024`; equality in about a quarter. `\mathrm{ord}_{q=1}e_j(q^V) = \min\{m : Σ_S\binom{σ(S)}{m}\ \text{odd}\}` — the Hasse
  digit of NS1003 §54 — so (TD₂) is a statement about binomial parities of subset sums.

(TD₂) is the first octave of the general law and is elementary enough to hand to anyone. The octaves
above `h` are where `2 ≠ 0` and the section enters; (TD_s) says they obey the same cumulative budget.

## 3¹⁵⁄₁₆. An attempt at `(K1)` itself: what closed and what did not `[P]` for the identity

Asked to prove `(K1)` symbolically. **Not proved.** One exact recursion came out of the attempt.

**The characteristic-2 square recursion `[P]`.** For integers `V = 2A ⊔ (2B+1)`, with `a_i = e_i(q^A)`,
`b_i = e_i(q^B)` over `𝔽_2[q]`, Frobenius is additive, so both branches of the no-tie formula are
**perfect squares of objects at half the size**:

> `\mathrm{ord}_{q=1}\,e_j(q^V) = \min\big(2\,\mathrm{ord}\,R_j,\ 1 + 2\,\mathrm{ord}\,S_j\big)`,
> `R_j = [Y^j]\,E_A(Y)·Σ_i b_i\,q^{⌊i/2⌋}Y^i`, `S_j = [Y^j]\,E_A(Y)·Σ_{i\ \mathrm{odd}} b_i\,q^{(i−1)/2}Y^i`.

`0` mismatches on `12 015` layers (scratch `sqrec.py`). `[X]` *Corrected the same day:* this is **not** a
descent. It is Frobenius rescaling `e_j(q^V) = e_j(q^{V/2})^2` with `V/2 = A ⊔ (B+½) ⊂ ½ℤ`, followed by the
no-tie formula in `𝔽_2[[w^{1/2}]]`; the half-twist is `E_{B+½}` up to the unit `q^{−1/2}` on its odd part. It
shows (TD₂) is scale-invariant on dyadic rationals and nothing more. It is closed only on the class of **half-twisted** products
`E_A·(B_e(qY^2) + YB_o(qY^2))`, not on record polynomials, which is the same obstruction as §3¾'s
`A ⊎ B` seen from characteristic `2`.

**Why this cannot reach `(K1)`.** If `Φ_{2h} \mid e_j(z^T)` then `(q+1)^h \mid e_j(q^T)` over `𝔽_2`, so
`\mathrm{ord}_{q=1} < h` certifies `e_j ≠ 0` — but that is the shallow (corner-free) regime already banked,
and it is independent of the section and of the integer lift (`q^h = 1 + w^h`). Inside the corner the
statement lives in `O/π^s` with `s > h`, where `2 ≠ 0`, Frobenius is no longer additive, and the
square structure is lost. (TD₂) bounds the **sum** of the orders, not each one below `h`. So a
characteristic-2 proof, even a complete one, proves the first octave of (TD) and not `(K1)`.

**What a proof of `(K1)` still needs,** stated once: an inequality of (BF) type in the octaves above
`h`, i.e. control of `v(P_j + uQ_j)` for the multiset `A ⊎ uB` one conductor down *including its
antipodal pairs*, to first order in `π'`. Everything proved here (Theorems 1–2, caterpillars,
`|T| ≤ 4`) avoids that term; nothing here supplies it.

## 3³¹⁄₃₂. Position, momentum, and the right side as a winding energy `[P]`

Three conjugate pairs appear, and they should not be confused. **(i)** the point `t` on the circle
against the winding number `k`: `p_k(T) = Σ_tζ^{kt}` is the Fourier transform of `1_T`. **(ii)** the
sample point `c` against the coefficient index `j`: `e_j` is the inverse DFT of the samples
`E_T(ω_c)`, which vanish exactly on `−T^{−1}`; `(K1)` is the equality case `|\mathrm{supp}| + |\widehat{\mathrm{supp}}| = 2h+1`
of Tao's bound for this one function (banked, NS1003 §50; false for general functions at `2`-power
order). **(iii)** the element of `𝔽_p` against the additive frequency `a ∈ 𝔽_p` — the circle the size
of the prime, which is where the mod-`p` accidents live: `\#\{T : Λ(e(T)) ≡ 0\} = p^{−1}Σ_aΣ_Tψ(aΛ(e(T)))`, and for
`Λ = e_1` the inner sum is a coefficient of `∏_{x∈μ}(1 + Yψ(ax))` — a record of **`p`-th** roots of unity
indexed by the coset `aμ`. NS1003 §59 already priced this: absolute values lose `2^{24}`; it is the
stage for `(K2)`, not for `(K1)`.

Support-size uncertainty is blind to `2`-adic depth. (TD) is the same principle with **depth as the
measure of size**: total depth on the coefficient side `≤` half the total depth of the samples at the
set's own points (§1). And the right side is a genuine spectral quantity:

> **`Ω(T) = \binom n2 + Σ_{r=1}^{k−1}2^{r−2}\,(c_r − n)`, `c_r = 2^{−r}Σ_{m<2^r}\big|p_{m·2h/2^r}(T)\big|^2 = Σ_{\text{classes mod }2^r}m_i^2`**

(scratch `omega_ft.py`, PASS on `500` random sets, `k = 3…6`). So `Ω` is the energy of `T` at the
**subgroup frequencies** `k ∈ (2h/2^r)ℤ` only — the centres of mass of the folds `T \bmod 2^r`, octave
`r` weighted by `2^{r−2}` — and is blind to every odd winding. (TD) reads: *the total depth of the
records, which lives at the odd (top-octave) frequencies, is bounded by the energy of the set at the
even (subgroup) frequencies.* That is the position–momentum statement of the law.

## 3⁶³⁄₆₄. The cyclotomic shadow, and a quantitative `(K1)` closed under all subsets `[C]`, measured `[T]`

**Characteristic 2: the right side is a resultant `[P]`.** With `E = A(Y^2) + YB(Y^2)`, `E' = B(Y^2)` and
`\mathrm{disc}\,E = \mathrm{Res}(E,E')`, Frobenius gives **`∏_{a<b}(x_a+x_b) = \mathrm{Res}(A(Z), B(Z))`** over `𝔽_2`: (TD₂) says the
product of the interior coefficients of the even and odd parts of `E` has order at most that of their
resultant.

**The shadow over `ℤ` `[P]`.** For integers `V`, `Φ_{2^s}` divides `∏_{a<b}(q^{v_a}+q^{v_b})` exactly
`w_s := \#\{a<b : v_2(v_a−v_b) = s−1\}` times — the number of **antipodal pairs of `V \bmod 2^s`** — and divides
`∏_je_j(q^V)` at least `z_s := \#\{j : e_j(ζ_{2^s}^V) = 0\}` times — the number of **vanishing records of
`V \bmod 2^s`**. Since `Φ_{2^s} ≡ (q+1)^{2^{s−1}}`, (TD₂) implies
`Σ_s2^{s−1}z_s ≤ Σ_s2^{s−1}w_s`: vanishing records, summed over all conductors, are paid for by antipodal
pairs, summed over all conductors (equality on `V = [0,2^k)`, both sides `h^2 − h − kh/2`).

**Level by level this suggests a statement with no valuations in it:**

> ### (QK1) For every subset (measured also: multiset) `X` of `μ_{2^s}`, with `w(X)` antipodal pairs and `z(X)` vanishing interior records: **`z(X) ≤ \max(0,\ 2w(X) − 1)`.**

`w = 0` is `(K1)`. `0` violations on **all** subsets of `ℤ/8` and `ℤ/16` (L7), `6 000` coset-biased sets each
at `2h = 32, 64`, and all multisets of size `≤ 6` at `2h = 8, 16` (`w = Σm_tm_{t+h}`; scratch `zw2.py`). It is
tight exactly on cosets and their unions: `z = 2w − 1` on `μ_{2^r}` and on `\{x,−x\}`.

Why it matters: **(QK1) is closed under every operation the campaign uses** — deletion, fold,
butterfly, union — where `(K1)` is closed under none of them; that is what an induction needs.
One step already closes `[P]`: if `X = ±P` is fully paired then `E_X = F_P(Y^2)`, the `|P|` odd records
vanish, the even ones are the records of `P` one conductor down, and
`z(X) = |P| + z(P) ≤ |P| + 2w(P) − 1 ≤ 2|P| − 1` because `w(P) ≤ |P|/2` — **the constant `2` and the `−1` are
exactly what the fold reproduces.** Also `[P]`: records vanish in pairs `j ↔ |X|−j`, so `z` odd forces the
middle record to vanish; at `w = 1` the claim is "at most the middle one".
The general step — `X = A ⊔ ±P` with `A ≠ ∅`, i.e. zeros of `E_A(Y)F_P(Y^2)` — is open and contains `(K1)`.

## 3¹²⁷⁄₁₂₈. Conjecture the closed statement and backtrack: the law mod 4, for every subset `[C]`, measured `[T]`

Asked to conjecture the solution and backtrack. The statement an induction needs must hold for **all**
subsets (every operation — fold, butterfly, the `A ⊎ B` of §3¾ — leaves the pair-free class). Setting
`v(0) = ∞` and truncating both sides:

> ### (TD₄) For **every** `X ⊂ μ_{2h}` and every `s ≤ 2h = v(4)`: `Σ_{0<j<|X|}\min(v(e_j(X)), s) ≤ Σ_{a<b}\min(v(x_a+x_b), s)`.

`0` violations over **all** subsets of `ℤ/8` and `ℤ/16`, every `s ≤ 2h`; and it is **sharp in `s`**: it first
fails at `s = 2h+1`, on the coset `μ_4` (`3s ≤ 2s + 2h`) — L8. So (TD₄) is a statement in
`O/π^{2h} = (ℤ/4)[ζ]`: exactly two Witt digits, exactly the ring in which `−1 ≠ 1` first holds, and
exactly `CRYSTALLINE.md`'s two-digit layer. At `s = 2h` it reads
`D^*_{≤2h}(X) + 2h·z(X) ≤ Ω^{na}_{≤2h}(X) + 2h·w(X)`: **a vanishing record and an antipodal pair are both worth `v(4)`.**

**Backtrack.** (TD₄) ⟸ (BF) mod 4 at each butterfly, for arbitrary `A, B ⊂ μ_h` (pairs allowed) — the
class is now closed, which was the obstruction in §3¾. What (TD₄) does **not** give is `(K1)`: mod 4 a
zero record and a record of depth `≥ 2h` are the same thing. The chain is therefore

> (TD₄) `[C]`, closed, all subsets, two digits  →  (TD) on the pair-free locus `[C]`, all digits  →  `(K1)`,

and the second arrow is where pair-freeness must enter: beyond `s = 2h` the law is false without it.
`[D]` Every pair of distinct points is **antipodal at exactly one level** `s = v_2(t_a−t_b)+1` of the tower
(they coincide mod `2^{s−1}` and are antipodes mod `2^s`), with price `2^{s−1}`; pair-free at conductor `2h`
means no pair is antipodal at the **top** level, and `Ω = Σ_s2^{s−1}w_s` is the rung-weighted count of all
the lower-level antipodal pairs. The law says depth at the top is paid for by antipodes below.

## 3²⁵⁵⁄₂₅₆. Theorem 3 — a proved upper bound with `Ω` in it `[P]`; and the law at conductor 128 `[M]`

**Theorem 3 (windowed bound).** *Let `T = A ⊔ ζB` be a butterfly, `A, B ⊂ μ_h` pair-free, `q = |B|`,
`a_j = e_j(A)`. For every `j` with `a_j ≠ 0`,*
> **`\min_{\,j−q < m ≤ j} v\big(e_m(T)\big) ≤ 1 + v(a_j) + Ω(B)`.**

*Proof.* Write `E_B(W) = B_e(W^2) + WB_o(W^2)` with `B_e, B_o ∈ O'[Z]`. Their Sylvester matrix is the Hurwitz
matrix of `E_B`, so by Orlando `c := \mathrm{Res}_Z(B_e, ZB_o)` has `v(c) = Ω(B)`, and there are
`α, β ∈ O'[Z]` (integral cofactors), `\deg α ≤ ⌊(q−1)/2⌋`, `\deg β ≤ ⌊q/2⌋−1`, with `αB_e + βZB_o = c`.
Put `Z = ξY^2` and multiply by `E_A(Y)`; since `P = E_A·B_e(ξY^2)` and `Q = Y·E_A·B_o(ξY^2)`,
`α(ξY^2)P + ξY\,β(ξY^2)Q = c·E_A`. The coefficient of `Y^j` expresses `c\,a_j` as an `O'`-combination of
`P_{j−2i}` and `Q_{j−1−2i}`, whose indices are exactly `j−q < m ≤ j`. By (NT),
`v(P_m), v(Q_m) ≥ v(e_m(T)) − 1`. ∎  *(`0` violations on `5 233 + 8 116 + 14 361` windows at
`h = 8, 16, 32`, tight on about `350` each; L9.)*

**Consequences.** (i) With `A` and `B` exchanged (rotate by `ζ^{−1}`) and the duality `e_m ↔ e_{n−m}`: **a run
of vanishing records of `T` is shorter than `\min(|A|,|B|)` at every split of its tree** where the smaller
side's records are nonzero. (ii) Unconditionally (`a_{|A|}` is a unit): some record `e_m(T)` with
`|A|−|B| < m ≤ |A|` is nonzero of depth `≤ 1 + Ω(B)` — an interior record as soon as `|A| ≥ |B| ≥ 2`. (iii) `q = 1`
gives `v(e_j) ≤ 1 + \min(v(a_j), v(a_{j−1}))`, sharpening Theorem 1. This is the first *proved* statement in
which the antichain energy bounds a depth from above; it controls one record per window rather than
all of them, which is exactly the gap between it and (BF).

**The law at conductor 128 `[M]`.** (TD) and every truncation (TD_s): `0` violations on `6 000` random
4-sets (`1 413` equalities), `2 500 + 2 500` random and coset-structured 8-sets (max ratio `0.917`, `0.985`),
`500 + 500` 16-sets (`0.459`, `0.925`) and `25` sections of the full half-system (`0.625`) at `h = 64` (scratch
`break64.py`). The structured small sets are where it is tight; they did not break it.

## 3⁵¹¹⁄₅₁₂. Moving things: the dangerous points, the relative rotation, and the rigidity of `D` `[P]` / `[T]` / `[M]`

**Moving one point `[P]`.** `e_j(T' ∪ \{x\}) = e_j(T') + x\,e_{j−1}(T')` is linear in `x`, with its one zero at the
*dangerous point* `x^*_j(T') = −e_j(T')/e_{j−1}(T')` (`THE_UNIQUE_DANGEROUS_POINT`). Hence, exactly,
> `v\big(e_j(T'∪x)\big) = v\big(e_{j−1}(T')\big) + v(x − x^*_j)`,  and  **`D(T'∪x) − D(T') = Σ_{j} v(x − x^*_j(T'))`**,
while the law's increment is `Ω(T'∪x) − Ω(T') = Σ_{t∈T'} v(x − (−x_t))`. *Depth is `2`-adic proximity to the
`n−1` dangerous points; energy is `2`-adic proximity to the `n−1` antipodes.* (TD) says the dangerous
points are, cumulatively, no closer to the admissible circle than the antipodes are; pointwise this is
false (L3), so the comparison is between two configurations, not term by term.

**Moving one half-circle against the other `[T]`.** With `F_j(u) = [Y^j]E_A(Y)E_B(uY) ∈ O'[u]`, the records of
`A ⊔ uB` are the values `F_j(u)`; `F_j = F_j^e(u^2) + uF_j^o(u^2)` and `(P_j, Q_j) = (F_j^e(ξ), F_j^o(ξ))`, so **the depth of a
record is how close `F_j` is, `2`-adically, to being divisible by `u^2 − ξ`**, and a root of `F_j` lying in the
lower field contributes at most `1` (NT). Measured: over the `h` relative rotations `u = ζ^c`, `c` odd,
`D(A ⊔ ζ^cB)` is **constant** in `12` of `13` random butterflies at `h = 8, 16` (the exception alternates
`8, 10` and is Theorem 2's `w`-dependence).

**Rigidity `[T]`/`[M]`.** Exhaustively at `h = 8`, `D(T)` is a function of the **binary tree shape** of `T` on
`18` of `19` shapes (the exception takes two values, `8` and `10`) — independent of the section *and* of
where the tree sits. For random folds the entire depth profile `(v(e_j))_j` is section-independent on
`296/300` folds at `h = 16` and `120/120` at `h = 32`: generic records are shallow, and shallow records are
sign-free (the characteristic-2 regime). The merge cost `\big(D(S⊔U) − D(S) − D(U)\big)/2^ℓ` depends mostly
on `(|S|,|U|)`: e.g. `1, 3, 7` for `(1,1),(1,3),(1,7)`; `5, 17` for `(3,3),(7,7)`; `17` for `(3,7)`; `32` for `(8,8)` at `h = 16`;
and it is **negative** whenever `|S|+|U|` has many odd binomials (`−88` for `(7,8)`: all records of a 15-set
are units). In characteristic 2 its first digit is explicit: `v(e_j) = 1 ⟺ \binom nj` even and
`|U|\binom{n−1}{j−1}` odd.

`[D]` So in the generic regime both sides of (TD₂) are functionals of a binary tree, and the law is an
inequality between two tree recursions — `Ω` adds `2^ℓ|S||U|` at a node, `D` adds a Lucas-type cost
bounded by it. The section, the deep corner and `(K1)` live in the exceptions to that rigidity.

## 3¹⁰²³⁄₁₀₂₄. The law at resolution `2^ℓ` is a statement about class sizes; a trivial regime; the first digit `[P]`

**Locality of the digits `[P]`.** In characteristic 2, `\mathrm{ord}\,e_j(q^V) = \min\{m : Σ_{|S|=j}\binom{σ(S)}{m}\ \text{odd}\}` and by Lucas
`\binom σm \bmod 2` depends on `σ \bmod 2^{ℓ}` as soon as `2^ℓ > m`. So **the digits of every record below `2^ℓ`
depend on `V` only through its class sizes `n_c = \#\{v ≡ c \bmod 2^ℓ\}`**: `E_V(Y) ≡ ∏_{c<2^ℓ}(1+q^cY)^{n_c} \pmod{w^{2^ℓ}}`.
The law at resolution `s = 2^ℓ` is therefore a statement about an integer-labelled binary tree of depth
`ℓ` — the fold of `V` as a multiset — which is why §3⁵¹¹⁄₅₁₂ found `D` to be a function of the tree.

**Theorem 4 (trivial regime).** *For `s = 2^ℓ` and any set (pairs allowed, `v(0) = ∞`) with `n ≥ 3s` points,
(TD_s) holds.* The left side is at most `s(n−1)`; the right side is at least `s` times the number of pairs
congruent mod `s`, which by convexity is at least `s·n(n−s)/2s`; and `n(n−s) ≥ 2s(n−1)` once `n ≥ 3s`. ∎
So the law has content only at **fine resolution, `s > n/3`** — depth comparable to the size of the set —
and `(K1)` is its `s → ∞` end at fixed `n`.

**The first digit `[P]`.** For `V = 2A ⊔ (2B+1)`, `n = |V|`, `r = |B|`: `\mathrm{ord}\,e_j = 0` iff `\binom nj` is odd; otherwise
`\mathrm{ord}\,e_j = 1` iff `r\binom{n−1}{j−1}` is odd; otherwise `≥ 2`, and the next digit involves the same two
binomial parities one level down (the class sizes of `A` and of `B`) together with `Σ_i⌊i/2⌋\binom{|A|}{j−i}\binom ri`. This
reproduces the measured merge costs `1, 3, 7` for `(1,1),(1,3),(1,7)` outright, and `5 = 1+0+3+0+1` for
`(3,3)`, `17 = 4·1 + (3+7+3)` for `(7,7)`, where the digits beyond the first are `2^k − 1`.

`[D]` **What the finished 2-adic technique would be:** a *Kummer theorem for sets*. For an interval,
`e_j` is a `q`-binomial and its depth is a weighted count of the carries in `j + (n−j)` (that is
`v(e_l(H)) = h − 2^{v_2l}`). For a general set the digits are the same carry calculus run on the size tree
instead of on the binary expansion of `n`, and the law `D ≤ Ω` is the statement that **the carries,
weighted by level, never outnumber the pairs that meet at that level.** It would deliver `(K1)` with the
explicit bound `v(e_j) ≤ Ω(T)`, hence binding of a Crystalline record in `⌈Ω/h⌉ + 1` digits, and nothing
about general lines or the named prime.

## 3²⁰⁴⁷⁄₂₀₄₈. Limits, potentials and an integral: the law holds on average over the added point `[P]`

**The slack is a stored energy `[P]`.** With `σ(T) := Ω(T) − D(T)` and the dangerous points `x^*_j = −e_j(T')/e_{j−1}(T')`,
§3⁵¹¹⁄₅₁₂ reads `σ(T'∪x) = σ(T') + U^-(x) − U^*(x)`, where `U^*(x) = Σ_jv(x − x^*_j)` and `U^-(x) = Σ_tv(x + x_t)` are the potentials of
the `n−1` dangerous points and of the `n−1` antipodes. `v\big(∏_j(x−x^*_j)/∏_t(x+x_t)\big)` is a harmonic function on the `2`-adic tree with
sources at the dangerous points and sinks at the antipodes, and (TD) is `σ ≥ 0`: *the budget never goes
negative.* Pointwise `U^* ≤ U^-` is false (L3: at `T' = \{0,1,2\}`, `x = ζ^3`, `U^* − U^- = 4 = σ(T')`, the whole budget spent at once).

**Theorem 7 (the averaged increment).** *For every `T'` with nonzero records and every truncation `s ≥ 1`,*
> `Σ_{x∈μ_{2h}}Σ_j\min\big(v(x − x^*_j), s\big) ≤ Σ_{x∈μ_{2h}}Σ_t\min\big(v(x + x_t), s\big)`.

*Proof.* For any `y` and `r ≥ 1` let `N_r(y) = \#\{x ∈ μ_{2h} : v(x−y) ≥ r\}`. If the ball is non-empty pick `x_0` in it; by the
ultrametric inequality `v(x−y) ≥ r ⟺ v(x−x_0) ≥ r`, so `N_r(y) = N_r(x_0) = N_r(1)`; otherwise `N_r(y) = 0`. Hence
`Σ_x\min(v(x−y),s) ≤ Σ_{r≤s}N_r(1)`, with equality iff `y` is `s`-close to a root of unity — and every antipode **is** one.
There are `n−1` points on each side. ∎  `0` violations in `2 100` cases at `h = 8, 16` (scratch `avg7.py`), equality in `319`.

*A root of unity is the point of the `2`-adic disc that is closest, on average, to the circle.* So the
antipodes maximise the averaged potential among all configurations of `n−1` points, and the dangerous
points can match them only by lying on the grid at every scale. This is the "integral over the window"
form of the law: on average over where the new point lands, depth grows no faster than energy; the
content of (TD) is that the fluctuation around that average never exceeds the stored slack.

**The two ends of every window, for reference.** Window `=` whole circle: recovery is unique, the problem
is trivial, all difficulty is truncation. Resolution `s ≤ n/3`: (TD_s) is pigeonhole (Theorem 4). `s ≤ h`:
characteristic 2, sign-free, digits local to class sizes. `s ≤ 2h`: closed under all subsets, mod 4.
`s → ∞`: pair-freeness is needed and the statement is `(K1)`. Exponents `→ ℤ_2`: `Ω = Σ1/|v_a−v_b|_2`, the Riesz energy of a
configuration on the boundary of the tree, and (TD₂) extends by continuity.

## 3⁴⁰⁹⁵⁄₄₀₉₆. The Iwasawa–Weierstrass form: count zeros in the `2`-adic disc `[P]` / `[C]`

Technique: Weierstrass preparation and Jensen's formula in the open unit disc of `ℂ_2` — the method of
Iwasawa's `λ`-invariant. For integers `V` put `f_j(w) := e_j\big((1+w)^V\big) = Σ_{|S|=j}(1+w)^{σ(S)} ∈ ℤ[w]`: monic, constant term `\binom nj`, and
`f_j(ω − 1) = e_j(ω^V)`. Its `μ`-invariant is `0` and its **`λ`-invariant — the number of zeros in the open unit disc — is the
characteristic-2 depth `\mathrm{ord}_{q=1}e_j(q^V)`.** The Vandermonde `\mathcal V(w) = ∏_{a<b}\big((1+w)^{v_b} − (1+w)^{v_a}\big)` has `λ = Ω(V)`, and **all** its disc zeros are
torsion: `w = ω − 1`, `ω ∈ μ_{2^∞}`, `ω^{v_b−v_a} = 1`. So (TD₂) reads: *`∏_jf_j` has no more zeros in the open unit disc than `\mathcal V`.*

**Kummer mass `[P]`.** Since `f_j` is monic integral with `f_j(0) = \binom nj`: **`Σ_{α:\ f_j(α)=0} v_2(α) = v_2\binom nj`** — the number of carries in
`j + (n−j)`. For an interval the mass sits as `2^{s−1}` zeros on the sphere of `μ_{2^s}` for each carry at bit `s−1` (the
`q`-binomial); for a general set the same mass is redistributed, and a **deep record is mass spread thin
near the boundary**: a zero of valuation `ν` costs `ν`, so at most `v_2\binom nj/ν` zeros have valuation `≥ ν`.

**The law by radius `[C]`.** For every `s ≥ 1`,
> **(DISC_s)** `\#\{`zeros of `∏_jf_j` with `v_2(w) ≥ 2^{−(s−1)}\} ≤ \#\{`zeros of `\mathcal V` there`\} = Σ_{a<b}2^{\min(s,\,v_2(v_a−v_b))}`,
the closed disc whose boundary sphere carries the primitive `2^s`-th roots of unity; `s → ∞` is (TD₂). `0`
violations on `9 114` cases (all subsets of `[0,10)` of size `≤ 8`, `300` random sets below `40`), equality in `731`
(scratch `disc.py`; L10). It is a characteristic-**zero** statement (it sees `v_2\binom nj`), not a restatement of
(TD_s). `[X]` With the antichain product `∏\big((1+w)^{v_a}+(1+w)^{v_b}\big)` in place of `\mathcal V` it is false (`V = \{0,1,3,8\}`, `s = 3`: `8 > 6`):
the comparison object is *collisions* mod `2^s`, cumulatively, not antipodes.

**Proved cases `[P]`.** By Kummer mass the left side is at most `2^{s−1}Σ_jv_2\binom nj ≤ 2^{s−1}(n−1)\log_2n`, while the right side is
at least `\binom n2 + (2^s−1)·\#\{`pairs congruent mod `2^s\}`. Hence **(DISC_1) holds for every set** (`n ≥ 2\log_2n` from `n = 4`,
and `n = 2, 3` by hand), and (DISC_s) holds whenever `n ≳ 2^s\log_2n`.

`[D]` So the finished technique is a **divisor-valued Kummer theorem**: each record has a zero divisor in the
disc of total mass `\#\text{carries}(j, n−j)`; the interval puts it on torsion spheres; a general set moves it
outward; and the law says that, disc by disc, it never overtakes the torsion divisor of the Vandermonde.
`(K1)` is the statement that on the pair-free locus none of that mass lands exactly on the primitive
`2h`-th roots of unity.

## 4. What is and is not known

- `[X]` **No induction on `|T|`.** The one-point form `D(T ∪ s) − D(T) ≤ Φ_T(s) = Ω(T∪s) − Ω(T)` is
  false: `T = \{0,1,2\}`, `s = 3`, `h = 4` jumps `8 > 4` (L3; `5504/34976` at `h = 8`).
- `[P]` (superseded by §3¾: all of `n ≤ 4` is proved.) `n = 2`: equality, trivially. `n = 3`: `∏(x_a+x_b) = e_1e_2 − e_3` with `e_3` a unit and `Ω ≥ 3`, so
  `D = 0`.
- `[D]` `n = 4`: with `α = v(e_1) = v(e_3)`, `β = v(e_2)`, the law is
  `v\big(e_1^2 + e_4\bar e_1^{\,2}\big) ≥ 2α + β`, and Newton turns the left side into
  `p_2 + e_4\bar p_2 + 4e_2`, so it suffices that **`v(e_2(T)) ≤ v(p_2(T) + e_4\bar p_2(T))`** — the signed
  record against a quantity built from the fold's centre of mass. Not proved.
- The general mechanism would be: *in the Hurwitz determinant of a pair-free set the diagonal term
  attains the minimum valuation among the permutation terms (or the terms below it cancel to at
  least its depth).* `e_δ = s_δ + Σ_{μ◁δ}K_{μ'δ}s_μ`, so equivalently the lower Schur functions never
  pull `e_δ` deeper than `s_δ`.
- `[X]` **(QK1) has no point-by-point form either** (scratch `mono.py`, all subsets of `ℤ/8`, `ℤ/16`):
  adjoining an **unpaired** point can create vanishing records (`\{1,2,5\} → \{0,1,2,5\}`: `z = 0 → 1`;
  `2 944` cases at `2h = 16`, increase up to `3`), and completing a pair can create up to `15`. (QK1) is a
  global count, like (TD).
- `[D]` **What (QK1) looks like:** records vanish in pairs `j ↔ |X|−j`, so modulo that symmetry
  `z ≤ 2w−1` says *the number of independent vanishing conditions is at most the number of antipodal
  pairs* — each pair `±x` contributes one free parameter `y = x^2` to `E_X = E_A(Y)∏(1−y_iY^2)` and can pay
  for one condition. It is a transversality statement for the map `y ↦ (e_j)_{j∈J}`, whose Jacobian
  entries `−e_{j−2}(X ∖ \{±x_i\})` are records of smaller sets with one pair fewer.
- **Risk, stated plainly:** three laws in this campaign were exhaustively true at `h ≤ 16` and false
  later. (TD) has been pushed to `h = 64` only on named families and `h = 32` on small sets. The
  natural attack is the tight locus — `n` a power of two, and folds near the full half-system — at
  `h = 64, 128`, with the packed-ring tool.

## Fence

§1 is classical. §2 is exhaustive only where the table says so; the scratch rows are not in the
harness. §3 is a judgement. (TD) is at least as strong as `(K1)` and is a conjecture. Nothing here
touches `(K2)`, (B) or `δ^*`.

**The prize is not proved.**
