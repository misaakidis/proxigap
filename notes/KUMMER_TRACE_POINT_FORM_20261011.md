# The certificate as a quartic Kummer trace, and dually as a sum over the points `[P]` with a `[P]` harness

*2026-10-11. My own note for this session, written symbolically: every statement tagged `[P]` is proved here by hand. The harness
`experiments/o026kx_kummer_trace_point_form.py` re-checks every identity exactly. The polynomial identities are proved by evaluation on a grid
larger than the degree in each variable; the configuration identities are checked in `Z[ζ_{2n}]` at level `32` (`N = 5, 7`) and level `64` (`N = 5, 7, 9`), about 5 s.
Conventions are those of `o026gi` and the framework note (`RADIX2_DFT_FRAMEWORK_20261009.md`). **The prize is not proved.***

---

## 0. Summary

The certificate `G = Φ_N(x_1, …, x_N)` of (Core₂) has three exact forms. The two new ones each have a fixed number of terms, and they are dual to
each other by the residue theorem on `ℙ¹`:

| form | number of terms | where it lives |
|---|---|---|
| committee expansion (framework §58) | `C(N, 5)` committees plus a remainder | every term at its own depth `4N + n + E(S)` |
| **hole form** (Theorem 1) | **4**, one per hole `h⁴ = −1`, for every `N` | the trace of the cyclic quartic Kummer extension `Q(ζ_{2n}) / Q(ζ_{n/2})` |
| **point form** (Theorem 3) | **N**, one per point | Cauchy weights `∏(x_l + x_j)/(x_l − x_j)`, i.e. `O(x_j)/(x_j F′(x_j))` (the fold butterfly) |

The two new forms compute the same number:

> **`G = −((−i)^N/2) · Π · X^{−2} · y₀`**, where `Π = ∏(x_j⁴ + 1)` (depth exactly `4N`) and `X = ∏x_j`, and
> `y₀ = ¼ Σ_{h⁴=−1} m_h T_h = Σ_j ω_j m_j`.

Here:
- `T_h = ∏_j (x_j − h)/(x_j + h)` is a product of Cayley transforms, which is a cyclotomic unit for chiral points.
- `m_h` is a window polynomial of degree `4` in the four odd power sums `P_{±1}, P_{±3}` only. In the hole frame its coefficients are rational
  (Theorem 2).
- `ω_j` is an explicit `2`-adic unit, with `ω_j ≡ 1 mod π^{n − ν_j}`.
- `m_j` is the same window, read in the frame of the point `x_j` (Theorem 3).

Together with the earlier facts, this proves:
- `y₀` is the `ζ⁰` component of `y = m_{ζ_8} T_{ζ_8}` in the Kummer basis `1, ζ, ζ², ζ³` of `Q(ζ_{2n})` over `Q(ζ_{n/2})`.
- **(Core₂) is equivalent to `y₀ ≠ 0`, i.e. to one DFT bin of length 4 over the Galois orbit `y, σy, σ²y, σ³y` being nonzero.**
- The depth bound is equivalent to `v(y₀) ≤ 2n + 20 + E_min + (excess bound)`.
- Antipodal pairs are invisible to both `m` and `T`. This re-derives the factorisation of §116 in two lines.
- The part of the window that does not see the holes has trace exactly `16(P_1P_{−1} − 1)`.

What it does not do is remove the cancellation. In both new forms the individual terms are much shallower than their sum. The
four Galois conjugates in the hole form, and the `N` point terms in the point form, agree to about `2n + 20 + E_min − O(1)` digits beyond their
own size. Section 5 states exactly what would still have to be shown.

## 1. Setup `[D]`

- `n = 2^M ≥ 16`, `ζ = ζ_{2n}`, `x_j = ζ^{k_j}`, with `N` odd.
- The cosine alphabet is `η = x + 1/x`. The sine alphabet is `iξ = η(ix)`.
- `P(t) = ∏(t − η_j)`. The Pell recursion gives `P(√2) = b + a√2`.
- The Pell coordinates are `q₁ = e₁a + b` and `q₂ = e₃a + e₂b`, with `e_k = e_k(η)`. The shifted coordinate is `q̃₂ = q₂ + (N − 1)q₁`.
- `p` is the same Pell data for the sine alphabet, and `G = q̃₂p₁ + p̃₂q₁` (this is `Cyc.G`).
- The holes are `h_a = ζ_8^a` for odd `a`, and `s = √2 = h_1 + h_7`.
- `Π = ∏_j(x_j⁴ + 1) = ∏_j ∏_a (x_j − h_a)`, `X = ∏x_j`, and `P_m = Σ_j x_j^m`.

For a chiral configuration (all `k_j ≡ 1 mod 4`), `σ = σ_{1+n/2}` sends `ζ ↦ iζ`, and so acts on the points as the quarter turn `x_j ↦ ix_j`.
It fixes `k := Q(ζ_{n/2}) = Q(ζ⁴)`, which contains `i` and `ζ_8` because `16 | n`. Since `[Q(ζ_{2n}) : k] = 4`, the extension `K = Q(ζ_{2n}) = k(ζ)` is
the cyclic Kummer extension with `ζ⁴ = ζ_{n/2}`, and `σ` generates its Galois group. Every identity below is a polynomial identity in free variables
`x_j`, with `σ` read as `X ↦ iX`. Chirality is used only to read `X ↦ iX` as a Galois automorphism.

## 2. Theorem 1: the hole form `[P]`

**Theorem 1.** Put `T_h(X) = ∏_j (x_j − h)/(x_j + h)` and
`m = (s + e₁)(s ẽ₂′ − ẽ₃′) + (s ẽ₂ + ẽ₃)(s − e₁′)`,
with `ẽ₂ = e₂ + N − 1`, `ẽ₃ = e₃ + (N − 1)e₁`, and primes denoting the sine alphabet. Then

> `8G = −(−i)^N X^{−2} Π · Σ_{r=0}^{3} m(i^rX) T_{ζ_8}(i^rX)`,   with `T_{ζ_8}(i^rX) = T_{ζ_8^{1−2r}}(X)`,

so the four terms are the four holes. For chiral `X` the bracket is `Tr_{K/k}(m T_{ζ_8})`.

*Proof.*
1. *Secant line.* Write `u = P(s)` and `w = P(−s)`. Then `b = (u + w)/2` and `a = (u − w)/(2s)`. Hence
   `2s q₁ = u α₊ + w α₋` and `2s q̃₂ = u β₊ + w β₋`, where `α_± = s ± e₁` and `β_± = s ẽ₂ ± ẽ₃`. This is the secant-line form of `o026ks`, claim 1.
   The same holds on the sine side with primes.
2. *Expand.* Using `s² = 2`,
   `8G = uu′(α₊β′₊ + β₊α′₊) + ww′(α₋β′₋ + β₋α′₋) + uw′(α₊β′₋ + β₊α′₋) + wu′(α₋β′₊ + β₋α′₊)`.
3. *Hole factorisation.* Use `s − η = −x^{−1}(x − h_1)(x − h_7)` and `−s − η = −x^{−1}(x − h_3)(x − h_5)`. Write `D_a = ∏_j(x_j − h_a)`. With `N` odd:
   - `u = −X^{−1}D_1D_7` and `w = −X^{−1}D_3D_5`;
   - the same computation at `iX` (using `h_1/i = h_7`, `h_7/i = h_5`, `h_3/i = h_1`, `h_5/i = h_3`) gives `u′ = (−i)^N X^{−1}D_5D_7` and `w′ = (−i)^N X^{−1}D_1D_3`.
4. *Collect.* Put `κ = −(−i)^N X^{−2}`. The four products are
   - `uu′ = κΠ·D_7/D_3`,
   - `ww′ = κΠ·D_3/D_7`,
   - `uw′ = κΠ·D_1/D_5`,
   - `wu′ = κΠ·D_5/D_1`.

   Since `h_{a+4} = −h_a`, each ratio `D_a/D_{a+4}` is `T_{h_a}`.
5. *The `σ`-orbit.* Under `X ↦ iX`:
   - `T_{h_1} ↦ T_{h_7} ↦ T_{h_5} ↦ T_{h_3} ↦ T_{h_1}`;
   - `σ²` swaps `α_± ↔ α_∓` and `β_± ↔ β_∓`, because `η ↦ −η` and `e_k ↦ (−1)^k e_k`.

   So the four coefficients in step 2 are `m, σm, σ²m, σ³m`, in the order `T_1, T_7, T_5, T_3`. ∎

*Kummer reading.* `O_K = O_k[ζ]` is free on `1, ζ, ζ², ζ³`, and `Tr_{K/k}(Σ y_jζ^j) = 4y₀`. So with `y = m T_{ζ_8}`:

> `G = −((−i)^N/2) Π X^{−2} y₀`,   `v(G) = 4N − n + v(y₀)`.

**`G = 0` if and only if `y₀ = 0`.** Equivalently, by additive Hilbert 90, `y = σz − z` for some `z`. Equivalently again, the function
`t ↦ y(tX)` has mean zero on `μ_4`.

*Reading* `[D]`. The trace is one DC bin of a length-4 DFT over the Galois orbit. It factors as two radix-2 butterflies,
`Tr = (1 + σ)(1 + σ²)`:
- `1 + σ²` is the fold-plane involution `ζ ↦ −ζ`;
- `1 + σ` is the quarter turn.

The certificate is therefore literally the output of a two-stage radix-2 FFT taken over the hole square.

## 3. Theorem 2: the window sees only `P_{±1}, P_{±3}` and has rational coefficients in the hole frame `[P]`

**Theorem 2.** With `h = ζ_8`, `u = P_1/h`, `v = hP_{−1}`, `U = P_3/h³` and `V = h³P_{−3}`:

> `m = (2/3)[(v + 1)(u³ − U) + (u + 1)(v³ − V) + 3(uv − 1)(u + v + 2)]`.

In particular, `m` does not depend on `N` or on `P_{±2}`.

*Proof.*
1. Newton's identities write `e₁, e₂, e₃` of `η` through the power sums of `η`:
   - `p₁(η) = P_1 + P_{−1}`,
   - `p₂(η) = P_2 + P_{−2} + 2N`,
   - `p₃(η) = P_3 + P_{−3} + 3p₁(η)`.
2. The sine alphabet `iξ = i(x − 1/x)` gives:
   - `p₁ = i(P_1 − P_{−1})`,
   - `p₂ = −(P_2 + P_{−2}) + 2N`,
   - `p₃ = −i(P_3 − P_{−3} − 3(P_1 − P_{−1}))`.
3. Substitute into the definition of `m`. The result is a polynomial over `Q(i, √2)` of degree at most `4` in `P_{±1}, P_{±3}`, and at most `1` in
   `P_2 + P_{−2}` and in `N`.
4. A polynomial that vanishes on a product grid with more points in each variable than its degree there is identically zero. The harness evaluates
   both sides exactly on a `5⁴ × 2 × 2` grid. ∎

*Structural reason for the blindness* `[P]`. Add an antipodal pair `{x, −x}` to the configuration. Then:
- `e₁` is unchanged;
- `ẽ₂ ↦ ẽ₂ + δ` and `ẽ₃ ↦ ẽ₃ + δe₁`, with `δ = 2 − η(x)²`, so `β_± ↦ β_± + δα_±`;
- on the sine side `β′_± ↦ β′_± − δα′_±`, because `2 + ξ² = −δ`.

So `m = α₊β′₋ + β₊α′₋` is unchanged. The pair also leaves the odd power sums unchanged, and these are the only data that survive.

**Corollary 2.1 (antipodal factorisation, §116, re-derived)** `[P]`. The Cayley factors of a pair multiply to `1`:
`[(x − h)/(x + h)]·[(−x − h)/(−x + h)] = 1`. So `m` and `T_h` are both blind to the pair, and only the prefactor moves:
- `Π` gains `(x⁴ + 1)²`;
- `X^{−2}` gains `x^{−4}`;
- `(−i)^N` gains `−1`.

Hence `G(X ∪ {x, −x}) = −(x² + x^{−2})² G(X)`. The exact zeros (two antipodal pairs among seven points) are the configurations whose
`(m, T)` data is that of three points, where `G_3 ≡ 0`.

**Corollary 2.2 (the hole-blind trace)** `[P]`.

> `Σ_{r=0}^{3} m(i^rX) = 16(P_1P_{−1} − 1)`.

*Proof.* Write the `σ`-orbits as `a_r = σ^r(α₊)` and `b_r = σ^r(β₊)`, so that `a_{r+2} = σ²a_r` gives `α₋`, and likewise for `b`. Then:
1. `m = a₀b₃ + b₀a₃`, so `Tr(m) = Σ_r a_r(b_{r−1} + b_{r+1})`.
2. `b_{r−1} + b_{r+1}` is `2sẽ₂′` for even `r` and `2sẽ₂` for odd `r`, while `a₀ + a₂ = a₁ + a₃ = 2s`.
3. So `Tr(m) = 8(ẽ₂ + ẽ₂′)`.
4. Since `η² − ξ² = 4`, `ẽ₂ + ẽ₂′ = (e₁² + e₁′²)/2 − 2 = 2P_1P_{−1} − 2`. ∎

Setting every Cayley factor `T_h` to `1` therefore leaves `−2(−i)^N Π X^{−2}(P_1P_{−1} − 1)`. Its depth is about `4N + n + 2ν_min`, which is shallower
than the floor. The holes do real work.

## 4. Theorem 3: the point form, by residues `[P]`

**Theorem 3.** Write `C_j = ∏_{l≠j}(x_l + x_j)/(x_l − x_j)` and `m_j = m(−P_1/x_j, −x_jP_{−1}, −P_3/x_j³, −x_j³P_{−3})`. Then

> `G = −((−i)^N/2) X^{−2} Σ_j (x_j⁴ − 1) ∏_{l≠j}(x_l⁴ + 1) · C_j · m_j`.

The hole has disappeared from `m_j`. In relative power sums `a = Σ_{l≠j} x_l/x_j`, `b = Σ_{l≠j} x_j/x_l`, `A = Σ (x_l/x_j)³` and `B = Σ (x_j/x_l)³`:

> `m_j = (2/3)[(a² + b²)(ab − 3) − (bA + aB)]`.

*Proof.*
1. *The function.* Let `f(t) = m(tX)·R(t)`, with `R(t) = T_{ζ_8}(tX) = ∏_l (tx_l − h)/(tx_l + h)`. As a Laurent polynomial, `m(tX)` has `t`-exponents in
   `[−3, 3]`, because `u, v, U, V` scale as `t, t^{−1}, t³, t^{−3}`. `R` is regular at `0` and `∞`.
2. *The kernel.* Let `g(t) = 2(t⁴ + 1)/(t(t⁴ − 1))`. It has a simple pole with residue `1` at each `ω ∈ μ_4`, and further poles only at `0` and `∞`.
   The residue theorem on `ℙ¹` gives `Σ_ω f(ω) = −Res_0 − Res_∞ − Σ_j Res_{p_j}`. The `p_j = −h/x_j` are the poles of `R`; they are distinct,
   and none lies on `μ_4`.
3. *Boundary cancellation.* Near `0`, `g = −2/t − 4t³ − …`, and `f` has a pole of order at most `3`. So `Res_0(fg) = −2[t⁰]_0 f`, and likewise
   `Res_∞(fg) = −2[t⁰]_∞ f`.
   - Near `0`, `R(t) = −exp(−2Σ_{k odd} U_k t^k/k)` with `U_k = Σ(x/h)^k`, the sign `(−1)^N = −1` coming from the factors.
   - Near `∞`, `R = exp(−2Σ_{k odd} V_k t^{−k}/k)` with `V_k = Σ(h/x)^k`.
   - Theorem 2's `m` is symmetric under `(u, U, t) ↔ (v, V, 1/t)`.

   So the two constant terms are equal up to that one sign, and the boundary residues cancel. The harness computes the common value as
   `(4/9)[(u³ − U)(v³ − V) − 9(uv − 1)²]` (scratch `bnd.py`); the proof does not need it.
4. *Residues at the poles.*
   - At `t = p_j`, the `j`-th factor of `R` has residue `−2h/x_j`.
   - The other factors take the values `(x_l + x_j)/(x_l − x_j)`.
   - `g(p_j) = 2x_j(x_j⁴ − 1)/(h(x_j⁴ + 1))`, since `p_j⁴ = −x_j^{−4}`.
   - At `t = p_j`, `m(tX)` is `m` in the frame where `x_j` sits on the hole `−h`. Its `u` is `Σ_l p_jx_l/h = −P_1/x_j`, and the factor `h` cancels.

   So `Σ_ω f(ω) = 4Σ_j m_j C_j (x_j⁴ − 1)/(x_j⁴ + 1)`.
5. *Assemble.* Insert this into Theorem 1.
6. *The relative form of `m_j`.* Put `u = −1 − a` and the analogous expressions for `v, U, V`. The point `j` contributes `−1` to each. Then
   `3m/2 = −b(A − 3a − 3a² − a³) − a(B − 3b − 3b² − b³) − 3(a + b + ab)(a + b)`, which equals `(a² + b²)(ab − 3) − bA − aB`. ∎

**Corollary 3.1 (one number, two readings)** `[P]`. Comparing with Theorem 1's Kummer reading,
`y₀ = Σ_j ω_j m_j`, with `ω_j = C_j(x_j⁴ − 1)/(x_j⁴ + 1)`.
So the `ζ⁰` Kummer component of `m T` is a sum over the points.

**Corollary 3.2 (the Cauchy weight is the fold butterfly)** `[P]`. Split the characteristic polynomial by the parity of the elementary symmetric
functions, `F(z) = ∏(z − x_l) = E(z) − O(z)`, with `O(z) = Σ_{k odd} e_k z^{N−k}`. Because `N` is odd, `O` is an even polynomial: it is a function of
`z²`, the folded point. Then:
- `∏_l(z + x_l) = E + O`;
- at a node, `E(x_j) = O(x_j)`.

Hence `∏_{l≠j}(x_l + x_j) = O(x_j)/x_j`, and

> `C_j = O(x_j) / (x_j F′(x_j))`.

So the point form is a divided difference of order `N − 1`, `y₀ = Σ_j φ(x_j)/F′(x_j)`, of a function `φ` built from the odd half of the
butterfly. Its residue dual is the hole form: the hole sum and the point sum are the two halves of one contour integral of `φ/F` on `ℙ¹`.

**Corollary 3.3 (the 2-adic size of every weight)** `[P]`. For admissible chiral configurations (no two points equal or antipodal mod `2n`):
- `v(x_l + x_j) = v(x_l − x_j) = 2^{v₂(k_l − k_j)} =: ν_{jl}`, since `v₂(Δ + n) = v₂(Δ)` whenever `v₂(Δ) < M`. So `C_j` is a unit.
- `v(x_j⁴ ± 1) = 4`.
- So every weight `(x_j⁴ − 1)∏_{l≠j}(x_l⁴ + 1)C_j` has depth exactly `4N`.
- `C_j = ∏(1 + 2x_j/(x_l − x_j))` and `(x⁴ − 1)/(x⁴ + 1) = 1 − 2/(x⁴ + 1)` give `ω_j ≡ 1 mod π^{n − max(4, ν_j)}`, where `ν_j` is the largest chord at `x_j`.

## 5. What this proves, what it does not, and the gap in the new language `[D]` with `[P]` items

**Proved.**
- Theorems 1–3 and their corollaries.
- The certificate is a single DFT bin of length 4 over the Galois orbit of one element, `y = m·T`. It has four terms for every `N`.
- Its window `m` is a fixed polynomial in four power sums.
- Its Cayley factor `T` is a cyclotomic unit, multiplicative over the points.
- Dually, the certificate is an `N`-term sum with explicit unit weights `ω_j ≡ 1` to nearly a turn.
- The antipodal factorisation and the exact zeros come out with no computation (Corollary 2.1).

**Not proved: the prize, and (Core₂).** The depth bookkeeping is
`v(G) = 4N − n + v(y₀)`, so the frontier `v(G) = 4N + n + 20 + E_min + excess` reads

> `v(y₀) = 2n + 20 + E_min + excess`,   `y₀ = ¼ Σ_{h⁴=−1} m_h T_h = Σ_j ω_j m_j`.

In both readings the terms are shallow:
- In the hole form, `v(m_h T_h) = v(m_h)` is a few ticks (`v(e₁) = 2` and `v(ẽ₂) = 4`, `o026ks` claim 5).
- In the point form, the leading surviving part of `m_j` is quartic or higher in the chord deviations, of depth about `6ν`–`8ν` (a reading from the expansion in scratch `mj.py`, not a bound).

So the sum must cancel to a depth of about two turns plus the cheapest committee's energy. The committee expansion remains the only known form
whose terms already sit at their own depth. That is why the earlier lemmas (S) and (U) were phrased there.

What the new forms change is the shape of the obligation:
- **Uniformity in `N`.** The hole form has four terms for every `N`. `N` enters only through the multiplicative Cayley unit `T = ∏ Cayley(x_j/h)`
  and through four additive power sums. A uniform bound would follow from a bound on `v(Tr_{K/k}(mT))` that uses only:
  - the window's degree (`4`);
  - the 2-adic Newton polygon of `T` as a cyclotomic unit.

  This is an obligation about one element of one cyclic quartic extension, not about `C(N, 5)` committees. `[C]` A natural target is a
  ramification-break bound for `Tr_{K/k}` on units of the form `m·T`.
- **Nonvanishing.** `G = 0` iff `mT ∈ (σ − 1)K`. Equivalently, the 4-periodic sequence `σ^r(mT)` has zero mean. In the point form, it says that a
  divided difference of order `N − 1` of an explicit function vanishes at `N` distinct roots of unity.
- **The fold.** `Tr = (1 + σ)(1 + σ²)`, where the first stage is the fold-plane involution. The octave rule of §§130, 151, `2G(x²) ≈ ωG(x)²`,
  compares one quartic Kummer trace at level `n` with one at level `n/2`. The eighth turn `ρ: ζ ↦ ζ^{1+n/4}` satisfies `ρ² = σ` for `n ≥ 32` and generates the
  octic Kummer extension `Q(ζ_{2n})/Q(ζ_{n/4})`. So the octave rule is a statement relating the quartic trace to the octic one. `[C]`
  That is where a proof of the octave rule should live.

**Status.** Three exact forms of the certificate are now on the table. The two new ones have bounded term count (four), or terms linear in the
points (`N`), with explicit 2-adic units as weights. None of them proves (Core₂), lemma (S), lemma (U), uniformity in `N`, or the octave rule. The
other open items of the scoreboard (O2–O6, (IB), the transfer to the prize prime) are untouched. **The prize is not proved.**
