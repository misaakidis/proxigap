# The certificate as a quartic Kummer trace, and dually as a sum over the points `[P]` with a `[P]` harness

*2026-10-11. My own note for this session, written symbolically: every statement tagged `[P]` is proved here by hand. The harness
`experiments/o026qa_kummer_trace_point_form.py` re-checks every identity exactly. The polynomial identities are proved by evaluation on a grid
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

---

# Addendum (same day): committees inside the point form, a closed form and a binary proof of the five-point lemma, the certificate as one integer polynomial

*Harness `experiments/o026qb_five_point_binary.py` (about 10 s). Notation: in the frame of the hole `h = ζ_8` every chiral point is
`x_j = h·t·s^{a_j}`, with `t = ζ`, `s = t⁴ = ζ_{n/2}`, `k_j = n/4 + 1 + 4a_j`, and `A = Σa_j`. Admissible means the `a_j` are distinct mod `n/4`.
**The prize is not proved.***

## 6. The point window is an exact sum over committees `[P]`

**Proposition 6.1 (subset expansion).** Let `K = N − 1`. Then

> `m_j(X) = Σ_{|S|=4} m_j(j ∪ S) + (5 − N) Σ_{|T|=3} m_j(j ∪ T) + c_N Σ_{l≠j} m_j({j, l})`,  with `c_N = 1 − (N−2) + C(N−2, 2) − C(N−2, 3)`.

Here `m_j(R)` denotes the window of the sub-configuration `R`, read at `x_j`.

*Proof.* `3m_j/2 = (a² + b²)(ab − 3) − (bA + aB)` is a polynomial of degree at most 4 in the power sums of the relative points. So every monomial
involves at most four of them, and the Möbius components `f(T)` vanish for `|T| ≥ 5`. Möbius inversion then gives
`m_j(R) = Σ_{U ⊆ R, |U| ≤ 4} c_{K,|U|}·m_j(j ∪ U)`, with `c_{K,u} = Σ_{t=u}^{4} (−1)^{t−u} C(K − u, t − u)`. The terms with `|U| = 0` and `|U| = 2`
drop out by the closed forms below. ∎

**Closed forms** (grid identities; `r_l = x_l/x_j`):
- one relative point: `3m/2 = −3(r⁴ + 1)/r²`;
- two relative points: **`m ≡ 0`**, so `G_3 ≡ 0` already holds point by point;
- four relative points (a five-point committee):

  > `3m/2 = 3·∏_{l<l′}(r_l + r_{l′})·(r_1r_2r_3r_4 + 1)/(r_1r_2r_3r_4)²`.

  This is a product of the six sum-chords among the other four points.
- For seven points the window does not factor (its numerator is irreducible). The committee structure is additive, as in Proposition 6.1.

## 7. Five points: a closed form, and a binary proof of the five-point lemma `[P]`

**Theorem 7.1.** With `V = ∏_{a<b}(x_a + x_b)` and `F(z) = ∏(z − x_j)`:

> `2G_5 = −i·V·X^{−4}·Σ_{h⁴=−1}(X − h)∏_{h′≠h}F(h′)`   and   **`G_5 = −2i·V·X^{−4}·N_a(ζ_{n/2})`**,

where `N_a(s) = Σ s^{(A+1)e_0 + Σ_j e_ja_j + (e_0 + Σe_j)/4}`. The sum runs over `e_0 ∈ {0, 1}` and `e_1, …, e_5 ∈ {0, 1, 2, 3}` with
`e_0 + Σe_j ≡ 0 (mod 4)`. That is 512 monomials, each with coefficient 1.

*Proof.*
1. *Point form.* Theorem 3 with the product window gives
   `ω_jm_j = 2V·(x_j⁴ − 1)(X + x_j⁵)/(x_j(x_j⁴ + 1)X²F′(x_j))`.
   So `y₀ = (2V/X²)·Σ_j φ(x_j)/F′(x_j)`, with `φ(z) = (z⁴ − 1)(X + z⁵)/(z(z⁴ + 1))`.
2. *Residues.* The residues of `φ/F` at `0` and `∞` are `+1` and `−1`, and cancel. At a hole `h` the residue is `(X − h)/(2F(h))`. Hence
   `y₀ = −(V/X²)Σ_h (X − h)/F(h)`. Insert this into `G = −((−i)^5/2)ΠX^{−2}y₀`, using `Π = ∏_h F(h)`.
3. *The trace.* The hole sum is `Tr_{K/k}(z)` for `z = (X − h)/F(h)`. In the hole frame,
   `z = (1 + ts^{A+1})/∏_j(1 − ts^{a_j})`.
4. *Clear the denominators.* `1/(1 − tβ) = (1 + tβ + t²β² + t³β³)/(1 − sβ⁴)`, and `1 − s^{4a_j+1} = 1 + x_j⁴`. So `Π·z` is the polynomial
   `(1 + ts^{A+1})∏_j(1 + tβ_j + t²β_j² + t³β_j³)`, with `β_j = s^{a_j}`. Its trace is `4` times its `t⁰`-part, which is `N_a(s)`. ∎

**Corollary 7.2 (the five-point lemma, binary proof).** `v(G_5) = n + 20 + E`, where `E = v(V) = Σ_{a<b} 2^{v₂(k_a − k_b)}`.

*Proof.* By Theorem 7.1, `v(G_5) = n + E + v(N_a(ζ_{n/2}))`, so we must show `v(N_a(ζ_{n/2})) = 20`.

*Step 1: pass to characteristic 2.* `N_a(ζ_{n/2}) ∈ O_k`, and `O_k/2 ≅ F_2[s]/(1 + s)^{n/4}`. Below one turn, `v_K = 4·ord_{s=1}`. So it suffices to show
that `N̄_a ∈ F_2[s]` vanishes to order exactly 5 at `s = 1`. This needs `n ≥ 32`.

*Step 2: reduce to one unit.* In characteristic 2, `N̄_a = Π̄·[z̄]_0` inside `F_2(t)` with `t⁴ = s`. The factor `Π̄ = ∏(1 + s^{4a_j+1})` has order
exactly 5, since each exponent is odd. So it suffices to show `ord_{s=1}[z̄]_0 = 0`.

*Step 3: digits.* Put `π = 1 + t`, so `1 + s = π⁴`. Then `w = π⁴z̄` is a unit of `F_2[[π]]`, and `[w]_0 = (1 + s)[z̄]_0`. To eight digits:
- `s^a = 1 + aπ⁴ + C(a, 2)π⁸`;
- so `1 + ts^a = π(1 + a(π³ + π⁴) + C(a, 2)π⁷)` mod `π⁹`;
- hence `w ≡ 1 + π³ + π⁴ + cπ⁶ + dπ⁷` mod `π⁸`, with `c = A + e₂(a)` and `d = C(A + 1, 2) + Σ_j C(a_j, 2)`.

*Step 4: the carry identity.* `C(A, 2) = Σ_j C(a_j, 2) + e₂(a)` (the carries of the binary addition `A = Σa_j`). So `d ≡ c (mod 2)`, and
`w ≡ 1 + π³ + π⁴ + c(π⁶ + π⁷)`.

*Step 5: read the component.* In the basis `1, t, t², t³` over `F_2[s]`:
- `[π^m]_0 = 1` for `m = 0, 3`;
- `[π^m]_0 = 1 + s` for `m = 4, 6, 7`;
- `[π^m]_0 ∈ (1 + s)²` for `m ≥ 8`.

So `[w]_0 ≡ 1 + 1 + (1 + s) + c·0 = 1 + s` mod `(1 + s)²`. Hence `[z̄]_0` is a unit at `s = 1`, and the order of `N̄_a` is 5. ∎

The repo already proves the five-point lemma (§38, §114) through the Pfaffian product. The new points are these:
- the depth `20` is a statement about eight binary digits;
- the configuration enters those digits only through the carry identity `C(A, 2) = ΣC(a_j, 2) + e₂(a)`, which holds identically;
- all of the energy `E` sits in the sum-chord Vandermonde `V`.

## 8. The certificate as one integer polynomial, and (Core₂) as cyclotomic non-divisibility `[P]`

**Theorem 8.1.** For odd `N`, the Cayley product times `Π` is a polynomial: `Π·T = −∏_j(1 − ts^{a_j})²(1 + t²s^{2a_j})`. Hence

> `G_N = ((−i)^N/2)·X^{−2}·Φ_a(ζ_{n/2})`,   `Φ_a(s) = [m(t)·∏_j(1 − ts^{a_j})²(1 + t²s^{2a_j})]_{t⁰}`.

Here `[·]_{t⁰}` keeps the exponents of `t` divisible by 4 and replaces `t⁴` by `s`. The window is
`m(t) = (2/3)[(v + 1)(u³ − U) + (u + 1)(v³ − V) + 3(uv − 1)(u + v + 2)]`, with `u = tα_1`, `v = t^{−1}α_{−1}`, `U = t³α_3`, `V = t^{−3}α_{−3}`, and
`α_m = Σ_j s^{ma_j}`.

*Proof.*
1. `(x − h)/(x + h) = −(1 − ts^a)/(1 + ts^a)`, and `1/(1 + tβ) = (1 − tβ + t²β² − t³β³)/(1 − sβ⁴) = (1 − tβ)(1 + t²β²)/(1 − sβ⁴)`.
2. `∏(1 − s^{4a_j+1}) = Π`.
3. Insert into Theorem 1, whose trace is `4[·]_{t⁰}`. ∎

**Corollary 8.2.** `(Core₂)` for a configuration `a` is equivalent to: the cyclotomic polynomial `s^{n/4} + 1` does not divide `Φ_a(s)` in
`Z[s, s^{−1}]`. This is one explicit integer polynomial per configuration, in the twice-folded variable `s = t⁴`.

**Proposition 8.3 (the turn expansion).** `(1 − tβ)²(1 + t²β²) = (1 + sβ⁴) − 2tβ(1 − tβ + t²β²)`. Hence

> `Φ_a = Σ_{S ⊆ [N]} (−2)^{|S|}·∏_{j∉S}(1 + s^{4a_j+1})·[m·∏_{j∈S}(tβ_j − t²β_j² + t³β_j³)]_{t⁰}`.

The `S = ∅` term is `Π·[m]_{t⁰} = 4Π(α_1α_{−1} − 1)` (Corollary 2.2).

Since `v(G_N) = −n + v(Φ_a(ζ_{n/2}))`, the frontier reads `v(Φ_a) = 4N + 2n + 20 + E_min + excess`. That is more than two turns, so a proof for
`N ≥ 7` must follow this expansion through the layers `|S| ≤ 2`, i.e. to Witt level 3. The five-point proof of §7 did not need this, because
`V` carried the energy and the rest lived in characteristic 2.

## 9. The committee expansion inside the point form `[P]` split / `[T]` depths

Proposition 6.1 splits `y₀ = Σ_j ω_j m_j` exactly as `A5 + A4 + A2`, the parts coming from committees of five, four and two points. Each
five-committee piece `Γ(Q; X) = Σ_{j∈Q} ω_j(X) m_j(Q)` has, by the residue theorem applied to `φ_Q·κ/F_Q`,

> `Γ(Q; X) = ∏_{pairs ⊂ Q}(x + x′)·X_Q^{−2}·[−Σ_h (X_Q − h)κ(h)/F_Q(h) + 4Σ_{k∉Q} x_k κ′_k φ_Q(x_k)/F_Q(x_k)]`,

with `κ(z) = ∏_{k∉Q}(x_k + z)/(x_k − z)` and `κ′_k` the same product without `k`. The first sum is the hole part and the second the outsider
residues.

**Measured `[T]`** (harness claim 6; four seven-point configurations at level 64):
- the hole parts equal `Σ_Q κ₀(Q)y₀(Q)` to relative depth at least `n + 56`, where `κ₀ = ∏_{k∉Q}(x_k⁴ − 1)/(x_k⁴ + 1)`;
- `y₀ = −Σ_Q κ₀(Q)y₀(Q)` to relative depth at least `n + 24`;
- the outsider residues together with `A4` and `A2` equal `−2y₀` to the same depth.

The second point is the committee expansion of framework §58, with its seven-point sign `(−1)^{(N−5)/2} = −1`, which in this form comes from
the even-size committees with their coefficients `5 − N` and `c_N`. What remains open is the same as before: a proof that the even-size and
outsider pieces combine to `−2y₀` (step (A) of §58), and then the even-tier bound (D), lemmas (S) and (U), and uniformity in `N`.

**Status.**
- *New `[P]`:*
  - the subset expansion with the vanishing three-point window and the product five-point window;
  - the five-point closed form `G_5 = −2iVX^{−4}N_a(ζ_{n/2})`;
  - a binary proof of the five-point lemma by one carry identity;
  - the certificate as one integer polynomial `Φ_a` in `s = ζ_{n/2}`, with (Core₂) as non-divisibility by `s^{n/4} + 1`, and its turn expansion;
  - the exact committee split and residue formula.
- *New `[T]`:* the depths in §9.
- *Unchanged:* (Core₂) for `N ≥ 7`, (S), (U), uniformity in `N`, the octave rule, and the scoreboard items O2–O6. **The prize is not proved.**

---

# Addendum 2: induction in characteristic 2 for lemma (S) — exact recursions, a tie law, and where the induction does not close

*Harness `experiments/o026qc_char2_induction.py` (about 25 s). The model is the carry-free one of framework §§154, 156 and 158. Over
`F₂[[π]]`, with `x = 1 + π`, `T = x + 1/x` and `y(j) = Box_{1+4j}(x)`, the committee sum is `S(J) = Σ_{|B|=5} ∏_{a<b∈B}(y_a + y_b)`, and
`S = s_{4321}(y)` for odd `|J|`. Chord orders are `c(a, b) = 2^{v₂(a−b)}` in `T`-units, and the skeleton is `ord_T S − e_min`.*

*The target is the peers' square-wave law, `skeleton ≤ W − 1` (§156; `W` is the largest order of a pair or complete quad on the 2-adic tree).
It is lemma (S) in its sharp form, because `W ≤ 3n/4` and the model is exact below `3n/4`. This addendum was asked for as a proof by
induction or recursion. **The induction does not close.** What follows is what is proved, what is checked, and exactly where it fails.
**The prize is not proved.***

## 10. Staircase committee sums in characteristic 2: vanishing and a Hankel form `[P]`

**Lemma A.** Let `n` points `y_a` lie in a field of characteristic 2, let `r ≤ n`, and put `d = n − r`. Then
`σ_r := Σ_{|B|=r} V(B)` vanishes if `d` is odd, and if `d` is even

> `σ_r = Vand(y)·det[q_{2(i+j)+1}]_{0 ≤ i,j < d/2}`,   `q_k = Σ_a y_a^k/F′(y_a)²`,   `F = ∏(Y + y_a)`.

*Proof.*
1. *Complements.* With `C = B^c` and `λ_a = 1/F′(y_a)`, `V(B) = Vand·V(C)∏_{c∈C}λ_c`.
2. *Expand.* In characteristic 2, `V(C) = Σ_{bijections C → {0, …, d−1}} ∏ y_c^{e(c)}`, a permanent. So `Σ_{|C|=d} V(C)∏λ_c` is a sum over injective
   assignments of exponents to points. Möbius inversion over coincidences rewrites it over set partitions of `{0, …, d−1}`, each block `Q`
   carrying `Σ_a λ_a^{|Q|} y_a^{Σ_Q e}` with coefficient `(−1)^{|Q|−1}(|Q| − 1)!`.
3. *Kill the blocks.* Blocks of size at least 3 have even coefficient. Singletons give `Σλ_a y_a^e = 0`, because `e ≤ n − 2` (Lagrange). A pair with
   even sum gives `Σ_a u_a^m/G′(u_a) = 0`, with `u = y²` and `m < n − 1`.
4. *What survives.* Only perfect matchings of `{0, …, d−1}` pairing an even exponent with an odd one remain. That needs `d` even, and the
   matchings assemble into the stated permanent, which in characteristic 2 is a determinant. ∎

For `n = 7, r = 5` this is the peers' `s_{4321} = Vand·q₁`, the "divided difference of the square root" (§154). The lemma is checked as a
polynomial identity in `GF(2³¹)` on 132 instances.

## 11. The points one level down: every configuration is a butterfly `[P]`

**Lemma B.** Every class `j` has a parent `c`, with `j = 2c` (even branch) or `j = −1 − 2c` (odd branch, through the mirror `Box_k = Box_{−k}`), and

> `T·y(j) = T·y(c)² + D_j²`,   `D_j = x^j + x^{−j}`.

*Proof.* Split `Box_{2k−1} = Σ_{|i|≤k−1} x^i` by the parity of `i`. The even part is `Box_k(x²) = Box_k²`. The odd part is
`x^{−(k−2)}(x^{k−1} + 1)²/(x + 1)²`. Write `k = 1 + 4c` in the even branch and `k = −1 − 4c` in the odd one. ∎

The even branch is the peers' doubled pulse (§158); the odd branch is new. Consequences:
- `y(j) = α² + Tβ²`, with `α = y(c)` and `β = D_j/T`, is the unique square-plus-`T`-square decomposition.
- So for **every** configuration `S(J) = S(Ŷ)²`, with `Ŷ = y(C) + √T·β`. The dilation butterfly of §158 is the case of even classes.
- The perturbation `√T·β` is non-perturbative exactly on odd classes, where `β` is a unit: cross-parity chords have `T`-order 1 whatever the
  parents are.

**Two-cluster leading form** `[T]`. Split `J` by parity into halves with parents `C₀` (odd size) and `C₁`. Lemma A kills the wrong-parity `σ`s, so
the square half of `S` is led by

> `Φ = σ₅(C₀) + T²σ₄(C₁) + T³σ₃(C₀)σ₂(C₁)`.

This is a recursion on the family of staircase sums `{σ_r}` one level down. It predicts `ord S = 2·ord Φ` on about 80% of mixed-parity samples at
levels 64 and 128. On the rest, the `T`-half (from `(α_a + α_b)²/T` in the cross chords) or square corrections lead, or ties cancel.

## 12. The pair recursion and a tie law `[P]`

**Lemma C (twin identity).** For any pair `(p, p′)` of an odd configuration, the committees containing exactly one of `p, p′` sum to 0.

*Proof.* Let `R` be the other points. Those committees contribute `g(y_p) + g(y_{p′})`, where `g(Y) = σ₅(R ∪ {Y}) + σ₅(R)`. By Lemma A, `σ₅(R ∪ {Y})`
vanishes, since `R ∪ {Y}` has an even number of points. So `g` is constant and the two terms cancel. ∎

Hence `S = V(R) + δ·h`, with `δ = y_p + y_{p′}` and `R` the other `N − 2` points: the committees avoiding both, plus those containing both. For
`N = 7`, with `F_R(Y) = ∏_{c∈R}(Y + y_c)` and `Ψ(Y) = σ₄(R ∪ {Y})`:
- `S = [F_R(y_{p′})Ψ(y_p) + F_R(y_p)Ψ(y_{p′})]/δ`;
- `(F_RΨ)′ ≡ V(R)` (the restriction rule), so `F_RΨ = V(R)Y + Q²` and `h = F_R[Y, Y′]Ψ[Y, Y′] + Q[Y, Y′]²`;
- `h(Y, Y) = F_R^{[2]}Ψ + F_RΨ^{[2]}` (second Hasse derivatives).

**Corollary C′ (tie law).** If `R = J ∖ {p, p′}` is a cheapest committee, then either the skeleton is 0 or `ord(δh) = e_min`. So an accident forces
a tie between the cheapest committee and the committees through its complementary pair, for every cheapest committee at once.

*Proof.* `ord S ≥ e_min` (the floor), `S = V(R) + δh` and `ord V(R) = e_min`. ∎

## 13. Where the induction does not close `[T]` / `[X]`

The natural induction removes the deepest pair, `S = V(R) + δh`, and inherits `skeleton = e(R) − e_min` whenever `δh` is deeper.
- On the whole level-64 census, every class set with a unique deepest pair (2352 of 5005) has `ord δh > e(R)`. So the inheritance holds there.
- **It is false in general** `[X]`. At level 128, `J = (0, 64, 1, 33, 17, 49, 9)` has a unique deepest pair at depth 6, and `e(R) − e_min = 68` exceeds
  `2^B − 2 = 62`, the inequality this route needs. The true skeleton is 57: `δh` ties `V(R)`.
- The level-64 census is too shallow (tree depth at most 3) to test inductive steps.
- The two-pair analogue of the twin identity is false (0/40), and so is the reduction to three committees for three pairs plus a singleton.
- **The square-wave law itself survives.** There are no violations on 450 tree-structured configurations at levels 6, 7 and 8, with equality attained
  at each level, and the counterexample above satisfies `57 ≤ W − 1 = 63`.

**What a proof by induction has to control** `[D]`. In the pair recursion, it is the order of `δh`, through
`h(Y, Y) = F_R^{[2]}Ψ + F_RΨ^{[2]}` and its first `δ`-corrections. In the level recursion (Lemma B), it is the Hasse layers
`H_k = Σ_B` (committee products with `k` cross chords replaced by `β`-differences), for `k ≤ 6`. In both cases the inductive hypothesis has to
cover a larger family than `{σ_r}`: committee sums with chords at chosen tree levels replaced by units.

The equality cases (the top quads) say that this family must see the Klein group of the top quad, which is the peers' twin-involution idea (§156)
and which Lemma C proves for one pair but which fails, as an identity, for two.

**Status.**
- *New `[P]`:* Lemma A (vanishing and Hankel form); Lemma B (two-branch recursion, odd branch new, and the butterfly for every configuration);
  Lemma C (twin identity, pair formula, `(F_RΨ)′ = V(R)`); the tie law.
- *New `[X]`:* the deepest-pair inheritance.
- *`[T]`:* the square-wave law at levels 6–8 on tree-structured samples.
- *Not proved:* the square-wave law, lemma (S), lemma (U), uniformity in `N`. **The prize is not proved.**

---

# Addendum 3: the law behind all accidents

*Harness `experiments/o026qd_accident_law.py` (about 80 s). The scratch census used for the counts below covers 1100 tree-structured
seven-point configurations at levels 32, 64 and 128 (`data.py`, `corr.py`). The model is that of addendum 2. Every accident here is an accident
of the carry-free committee sum, i.e. of lemma (S). §15 gives the exact 2-adic lift, which also carries lemma (U). **The prize is not
proved.***

## 14. The atom law: a point is a submask sum of universal boxcars `[P]`

**Theorem 14.1.** For every class `j ≥ 0`,

> `Box_{1+4j} = Σ_{i ⊆ j} T^i·Box_{2i+1}`   (`i` running over the submasks of `j`).

*Proof.*
1. `Box_{1+4j} = (x^{−2j} + x^{2j+1})/(1 + x)` in characteristic 2.
2. `x^{−2j} = ∏_{b∈bits(j)}(x^{−2^{b+1}})`, so its Möbius transform over the Boolean lattice of bits is `∏_{b∈i}(1 + x^{−2^{b+1}}) = (1 + x^{−2})^i`.
   Likewise the transform of `x^{2j+1}` is `x(1 + x²)^i`.
3. Hence the Möbius coefficient at `i` is `(1 + x)^{2i−1}(x^{−2i} + x)`.
4. Since `T = (1 + x)²/x`, this equals `T^i(x^{−i} + x^{i+1})/(1 + x) = T^i·Box_{2i+1}`. ∎

So the atoms `a_i = T^i·Box_{2i+1}` are universal, independent of the configuration, and `ord_T a_i = i` exactly. The peers' expansion (§154,
claim 3) now has its atoms in closed form: every boxcar point is the submask sum of the boxcars of all odd widths, the `i`-th shifted by `T^i`.

## 15. The exact 2-adic lift: no carries in the expansion `[P]`

**Theorem 15.1.** In `Z[ζ_{2n}]`, for every class `j`,

> `η_{1+4j} = ζ^{1+4j} + ζ^{−1−4j} = Σ_{i ⊆ j} A_i`,   `A_i = ζ·∏_{b∈i} g_b + ζ^{−1}·∏_{b∈i} ḡ_b`,

where `g_b = ζ^{2^{b+2}} − 1` and `ḡ_b = ζ^{−2^{b+2}} − 1`. Moreover `v(A_i) = 4i + 2` (in ticks, for `4i + 2 < n`).

*Proof.*
1. `ζ^{1+4j} = ζ·∏_{b∈bits(j)}(1 + g_b)`, and each bit enters with exponent 0 or 1. So the Möbius transform is exactly `ζ·∏_{b∈i}g_b`, over `Z`,
   with no carries. The same holds for the inverse.
2. *Valuation.* `ḡ_b = −ζ^{−2^{b+2}}g_b`, so `A_i = ∏_{b∈i}g_b·(ζ + (−1)^{|i|}ζ^{−1−4i})`.
3. The first factor has valuation `Σ_{b∈i}2^{b+2} = 4i`. The second has valuation `v(1 ± ζ^{−2−4i}) = 2`, because the exponent is `2 mod 4`. ∎

**Consequence.** Every chord is a signed sum of universal atoms over the symmetric difference of the two submask lattices:

> `η_a − η_b = Σ_{i ∈ Sub(j_a)△Sub(j_b)} ±A_i`.

So the committee sum, and through the committee expansion the certificate itself, is a universal integer polynomial in the atoms. Its
coefficients are signed Reed–Muller counts of the binary words. The sine points are the classes `j + n/8` (`σ` is the quarter turn), so the sine
side has the same form.

The carries of the true problem live in exactly two places:
- the universal relation `g_{b+1} = g_b² + 2g_b`, which is Frobenius plus one carry;
- the integer, rather than mod-2, values of the counts.

## 16. The valuated code of a configuration `[P]` / `[T]`

For an even subset `A` of the points let `w(A) = ord_T Σ_{a∈A} y_a`.

**Proposition 16.1** `[P]`. `w(A) = min{ i : #{a ∈ A : i ⊆ j_a} is odd }`, the first nonzero Reed–Muller (Möbius) coefficient of the multiset of
words.

*Proof.* `Σ_A y_a = Σ_i N_A(i)·a_i`, where `N_A(i)` is that count mod 2, and the atoms have pairwise distinct orders `i`. ∎

Pairs give the chords `2^{v₂(Δj)}`, and quads give the cross terms. Checked against direct orders on every even subset of the harness samples.

**Facts `[T]`.**
- *The square-wave `W` is a code quantity.* `W` of §156 equals the largest `w(A)` over 2- and 4-subsets (1100/1100).
- *The skeleton is a function of the code.* Among the 1100 configurations, no two with isomorphic codes (the order function on all even
  subsets, up to relabelling) have different skeletons; 59 candidate pairs were tested.
- *It is not a function of the filtration alone.* The `GL₆(F₂)`-invariant data (orders of an adapted basis) does not determine the skeleton
  (121 conflicts). Which sums are pairs and which are quads matters.

**Moore expansion `[P]`.** With `d_a = y_a + y_7`,
`a_E = s_{4321}·Vand = det[d, d², d⁴, d⁸, d²d⁴, d²d⁸]` (6 × 6). The first four columns are additive, so their 4 × 4 minors are Moore determinants,
i.e. products of all `F₂`-combinations. Laplace expansion along the last two columns gives

> `a_E = Σ_{a<b≤6} d_a⁶ d_b⁶ (d_a + d_b)⁴·Mo(J ∖ {a, b})`,   `Mo(Q) = ∏_{A ⊆ Q even} Σ_A y`,

where `Mo(Q)` is the full code of the 5-set `Q` (10 chords and 5 quad sums). This is an exact 15-term expansion of the committee sum in code
linear forms. Its minimal term is never unique, so it still needs the tie analysis of §17.

## 17. The law of all accidents `[P]` reduction / `[T]` classification

By §§14–16:

> `S(J) = Σ_B ∏_{pairs ⊂ B} Σ_{i ∈ Sub(j_a)△Sub(j_b)} T^i·Box_{2i+1}`.

Expand formally in the atoms, giving `a_i` weight `i`. Then `S` is a universal polynomial whose coefficients are `F₂`-counts of (committee,
atom choice) configurations, i.e. Boolean functions of the binary words. The depth of `S` is the first level `ℓ` at which

`Σ (formal count at weight m) × [T^{ℓ−m}](∏ Box_{2i+1})`

is odd. Accidents are of exactly two kinds.

1. **Combinatorial accidents.** The depth is the first level at which the *formal* count is odd. This is a Reed–Muller parity statement about
   the submask lattices of the words. The lowest instance is the parity law: skeleton 0 iff the number of cheapest committees is odd (exact on
   all 1100). In the census: 1027 of 1100, **all strictly below `W − 1`**.
2. **Universal accidents.** Lower formal layers have even size and cancel at their leading digit. The depth is then set by the atoms' own digits,
   the `T`-expansion of `Box_{2i+1}`, which is the same for every configuration. In the census: 73 of 1100. Of these, **71 sit exactly at
   `W − 1 = 2^a + 2^b − 1`**:
   - the formal polynomial cancels to the deep-pair order `2^b` of a complete quad;
   - the atom digits then add `2^a − 1`.

   The other two (`(0, 16, 26, 28, 40, 43, 58)` and `(0, 24, 26, 36, 48, 53, 58)`) have skeleton `25 < W − 1 = 31`.

**The law** `[T]`. Every accident is a parity accident in the submask expansion of the words. Equality in the square-wave law (§156) happens
exactly through universal accidents, namely the cross term of a complete quad read through the atom units. No purely combinatorial accident
reaches `W − 1` in the census.

So lemma (S) splits into two statements:
- *(S-comb)*, a Boolean statement: the first odd formal level is below `e_min + W − 1`;
- *(S-univ)*, a statement about the fixed polynomials `Box_{2i+1}(T)`: the atom digits resolve an even formal layer within `2^a − 1` of the
  quad's deep-pair order.

Neither is proved here. (S-univ) involves only universal objects and is the natural next target.

**Status.**
- *New `[P]`:* the atom law `a_i = T^i·Box_{2i+1}`; its exact lift `η = Σ A_i` over `Z[ζ]` with `v(A_i) = 4i + 2`; the code formula `w(A)`; the
  15-term Moore expansion.
- *New `[T]`:* `W` as the maximal 2- or 4-sum order; the skeleton as a function of the code; the classification of accidents into combinatorial
  ones (below `W − 1`) and universal ones (equality).
- *Not proved:* the square-wave law, (S), (U), uniformity in `N`. **The prize is not proved.**

# Addendum 4: the fold in Frobenius halves, and the square-wave law for seven points

*Harnesses `experiments/o026qe_fold_halves.py` (about 2 min; sections 18–24), `experiments/o026qf_seven_point_law.py` (4 to 6 min;
section 25), `experiments/o026qg_square_root_jets.py` (about 2 min; section 26), `experiments/o026qh_nine_point_fold.py` (about 3 min;
section 27), `experiments/o026qi_dilation_every_odd_n.py` (about 4 min; sections 27.5e and 27.5g), `experiments/o026qj_two_tree_cap.py`
(about 2 min; section 27.5f), `experiments/o026qk_even_ties.py` (about 50 s; section 27.5f), `experiments/o026ql_general_trie.py` (about 90 s;
section 27.5f) and `experiments/o026qm_direction_twist.py` (about 120 s; sections 27.5g–27.5j) and `experiments/o026qn_bridge_excess.py` (about 70 s; section 27.8) and `experiments/o026qo_lift_depth.py` (about 40 s; section 27.8) and `experiments/o026qp_no_carry.py` (about 13 s; section 27.9). The model is that of addenda 2–3: `x = 1 + π` over `F₂[[π]]`, `T = x + 1/x`, all
orders are `T`-orders, `y(j) = Box_{1+4j}`, `S = s_{4321}(y)`, skeleton `= ord S − e_min`, `W` = the largest 2- or 4-sum order (§16). New notation:
`C_m = Box_{2m+1}` (with `C_{−1−m} = C_m`), `D_m = x^m + x^{−m}`, `S_m = D_m/T` (the sine), `parent(j) = j/2` for even `j` and `(−1−j)/2` for odd `j`,
`φ(m) = x^m/(1 + x^m)`, and `θ = x·d/dx`. The results come from three lines of attack run in parallel on a scratch workbench: the generic order
of the code, twin products, and fold certificates. Each one is restated here with its proof, and the harness checks it. **The prize is not
proved.***

## 18. One fold in closed form `[P]`

**Theorem 18.1.**
1. *(A point is its parent squared plus a sine.)* `y(j) = C_j² + T·S_j²` and `C_j = y(parent j)`. So `√y(j) = y(parent j) + √T·S_j`.
2. *(Chord law.)* `y_a + y_b = D_{a−b}·y(parent(a + b))`.
3. *(Addition laws.)* For all integers `j₁, j₂`: `C_{j₁}D_{j₂} + C_{j₂}D_{j₁} = D_{j₁−j₂}` and `C_{j₁}C_{j₂} + D_{j₁}D_{j₂}/T = C_{j₁+j₂}`.
4. *(Product law.)* `y(j₁)·y(j₂) = C_{j₁+j₂}² + T·S_{j₁−j₂}²`. The even half is the boxcar at the **sum**; the odd half is the sine of the
   **difference**.

*Proof.*
1. `T·C_j(x)² = (x + x^{−1})Σ_{|i|≤j}x^{2i}` telescopes to `D_{2j+1}`. Also `T·y(j) = (x + x^{−1})Σ_{|i|≤2j}x^i = D_{2j+1} + D_{2j}`. Since
   `D_{2j} = D_j²`, this gives `T·y(j) = T·C_j² + D_j²`. If `j = 2c`, then `C_j = Box_{4c+1} = y(c)`. If `j = −1 − 2c`, then `C_j = C_{2c} = y(c)` by
   the mirror `C_{−1−m} = C_m`.
2. `(1 + x)(y_a + y_b) = x^{2a+1} + x^{−2a} + x^{2b+1} + x^{−2b} = (x^{a−b} + x^{b−a})(x^{a+b+1} + x^{−a−b}) = D_{a−b}·(1 + x)·C_{a+b}`, and by
   item 1, `C_{a+b} = y(parent(a + b))`.
3. Multiply by `1 + x`, respectively `(1 + x)² = xT`, and expand. The terms in `x^{±(j₁+j₂)}`, respectively `x^{±(j₁−j₂)}`, cancel in pairs.
4. `(A₁² + TB₁²)(A₂² + TB₂²) = (A₁A₂ + TB₁B₂)² + T(A₁B₂ + A₂B₁)²`. Apply item 1 and then item 3. ∎

So a committee's Vandermonde is a type-`BC` Weyl denominator:

> `V(B) = ∏_{a<b} D_{a−b} · ∏_{a<b} y(parent(a + b))`.

The differences carry the orders; the folded sums carry the units. In the `√T`-world, `√y(j) = C_j + √T·S_j` behaves like a cosine plus `i`
times a sine. The cosine `C` is the Dirichlet kernel, which is the parent point.

## 19. The Frobenius halves and the θ-calculus: the cascade `def = 2·def + 1` `[P]`

On `F₂((T))` we have `θ = x·d/dx = T·d/dT`, so `θT^k = k·T^k`. Hence `θ` kills squares, and for `f = A² + T·B²` it returns `θf = T·B²`, the
**odd half**. Put `def f = ord θf` (the Frobenius defect). Then `ord f = min(2 ord A, def f)`: the two halves never cancel. Also `θ log` is
additive, so the defect of a product of units is the order of a sum of `θ`-logs.

**Lemma 19.1 (chord angles).** `θ log(y_a + y_b) = φ(2(a + b) + 1) + φ(1)`.

*Proof.* By Theorem 18.1(2), the chord is `D_{a−b}·C_{a+b}`.
- `θ log D_m = m mod 2`.
- `(1 + x)C_m = x^{m+1} + x^{−m}`, so `θ log C_m = φ(2m + 1) + φ(1) + (m mod 2)`.
- Since `a − b ≡ a + b (mod 2)`, the two parity terms cancel. ∎

**Lemma 19.2 (pair rule; the cascade).** For odd `m ≠ m'`, `φ(m) + φ(m') = x^{m'}(1 + x^{m−m'})/((1 + x^m)(1 + x^{m'}))` has order
`o(k) = 2^k − 1`, where `k = v₂((m − m')/2)`. Hence `o(k + 1) = 2·o(k) + 1`.

*Proof.* `ord_π(1 + x^e) = 2^{v₂ e}` by Lucas. The numerator contributes `2^{k+1}` and the two denominators `1` each, all in `π`-units, so the
`T`-order is `(2^{k+1} − 2)/2`. ∎

The same law, read along the fold, is the **fold cascade**. For `v₂ f = a ≥ 1`:
- `C_{m+f} = C_m + D_{f/2}·C_{m+f/2}` (multiply by `1 + x`).
- So `R(f) = C_{m+f}/C_m` satisfies `R(f) = 1 + D_{f/2}·R(f/2)`.
- For `a ≥ 2`, `D_{f/2} = D_{f/4}²` is a square of order `2^{a−1}`, so `def R(f) = 2^{a−1} + def R(f/2)`.
- For `a = 1`, `def R(f) = ord D_{f/2} = 1`.
- Hence `def R(f) = 2^{a−1} + 2^{a−2} + … + 1 = 2^a − 1`.

**Each fold doubles the defect (Frobenius) and adds one (the new `√T`).** This is the binary all-ones string behind every "`−1`" of the
square-wave law.

**Lemma 19.3 (parallelogram rule).** For `f(X) = X/(1 + X)`:

`f(X) + f(Xu) + f(Xv) + f(Xuv) = X(1 + u)(1 + v)(1 + X²uv)/[(1 + X)(1 + Xu)(1 + Xv)(1 + Xuv)]`,

checked by expanding in characteristic 2. Hence, for classes `x, y, z₁, z`, the four-angle sum
`φ(2(x+z₁)+1) + φ(2(y+z₁)+1) + φ(2(x+z)+1) + φ(2(y+z)+1)` has order exactly

`c(x, y) + c(z₁, z) + 2^{v₂(x+y+z₁+z+1)} − 2`.

When `x + y + z₁ + z` is even, this is `c(x, y) + c(z₁, z) − 1`. ∎

## 20. Where the "−1" comes from: the quad lemma and the five-point law `[P]`

**Lemma 20.1 (quad lemma).** Take a complete quad `p, p' = p + e, q = p + ε, q' = p + ε + e + f` with `v₂ e = b > v₂ ε = a ≥ 1` and
`v₂ f ≥ b + 1`. Then `Ω = V(y_{p'}, y_q, y_{q'})/σ_Q`, with `σ_Q` the quad sum, has order `2^a`, and its odd half starts **exactly** at
`2^{a+1} − 1`.

*Proof.* Take `f = 0` first.
- By the chord law, `σ_Q = D_ε D_e·C_{2p+e+ε}`.
- After cancelling, `Ω = D_{e−ε}·y(j₁)y(j₂)` with `j₁ = p + ε + e/2` and `j₂ = p + e + ε/2`.
- `D_{e−ε}` is a square. By the product law, the odd half of `y(j₁)y(j₂)` is `T·S_{j₁−j₂}²`, with `v₂(j₁ − j₂) = a − 1`, so its order is
  `1 + 2(2^{a−1} − 1)`.
- So `Odd(Ω) = D_{(e−ε)/2}⁴/T`, of order `2^{a+1} − 1`.

For `f ≠ 0`, `y_{q'}` moves by an element of order `≥ 2^{b+1}`, which changes `Ω` only at orders `≥ 2^b > 2^{a+1} − 1`. ∎

**Theorem 20.2 (five-point facet law, exact).** For five classes `K`, set `sk₅ = ord σ₃(K) − min_{|B|=3} e(B)`.
- *One deepest pair `P` (`W = 2^b`):* `sk₅ = e(K∖P) − min ≤ 2^b − 2`.
- *A complete quad `(a, b)` plus a single `r` at depth `s = max_z v₂(r − z)`:*
  - `sk₅ = 2^b` if `s ≤ a − 2`;
  - `sk₅ = W − 1` if `s = a − 1`;
  - `sk₅ = 2^b − 2^s` if `a + 1 ≤ s ≤ b − 1`.

So `sk₅ ≤ W − 1`, with equality iff `K` is a complete quad plus a single at the midpoint depth `a − 1`.

*Proof.*
1. *Five-point identity.* For any split `{u, v} ∪ W₃`, `σ₃ = V(W₃) + V(u, v, ŵ)`, where `ŵ` is the fourth point of the affine plane of `W₃`. This
   follows from `σ₃ = e₁e₂ + e₃` in characteristic 2.
2. With base point `p ∈ Q`, it reads `σ₃ = σ_Q·(Ω + Z² + σ_Q·Z)`, with `Z = y_r + y_p`.
3. *Far single.* `Z²` is the unique minimum.
4. *Inside single.* `Ω` is the unique minimum.
5. *Midpoint single.* By the addition laws, the even halves of `Ω` and `Z²` cancel to order `≥ 2^a`. The odd half of `Ω` stands alone at
   `2^{a+1} − 1` (Lemma 20.1), because `Z²` is a square and `σ_Q·Z` sits higher. The two halves cannot cancel. ∎

This is the whole mechanism of equality, in five points. A single at the midpoint depth cancels the quad's even half. It can never touch the
odd half, because a square has none, and the odd half is the cascade `2^{a+1} − 1` of the crossing.

## 21. The generic order: the code alone gives `≤ W − 1` unless its leading face cancels `[P]`

Let `u₁, …, u₆` be an orthogonal basis of the `F₂`-span of the differences `y_a − y_0`, with distinct orders `t₁ < … < t₆`. Such a basis exists
because the residue field is `F₂`. Write `y_a − y_0 = Σ M_{ai}u_i` and `P_M(X) = s_{4321}(0, MX) ∈ F₂[X₁, …, X₆]`. Let `g = min ⟨α, t⟩` over the
support of `P_M`, and let the minimal face be the set of support monomials attaining `g`.

**Lemma 21.1 (generic order).** `ord S ≥ g`, with equality iff the minimal face has odd size (call this GP). `g` and the face depend only on the
valuated code.

*Proof.* `S = Σ_α T^{⟨α,t⟩}v^α` with units `v_i ≡ 1`. A change of orthogonal basis is weight-unipotent, so it fixes the initial form. ∎

**Lemma 21.2 (collapse a pair).** For every pair `{p, q}`:

`g ≤ B_{pq} = Σ_{ab ⊂ J∖{p,q}} max(w(ab), w(abpq))`.

*Proof.* Substitute so that `σ = y_p + y_q` is a basis vector. The initial form is unchanged. Setting that coordinate to `0` only deletes
monomials, and it turns `s_{4321}` into the single Vandermonde `V(J∖{p, q})` of the quotient code, by the restriction rule. `trop` of a product
is the sum of the `trop`s, and the order of `y_a + y_b` in `V/⟨σ⟩` is `max(w(ab), w(abpq))`. ∎

**Lemma 21.3 (tree lemmas).**
- (i) A balanced quad, i.e. two pairs at depth `s` splitting at `s' < s` (not necessarily complete), has `w = 2^s + 2^{s'}`.
- (ii) A leaf of maximal degree `E_x = Σ_y c(x, y)` has a single leaf as its sibling (it sits in a cherry `u`).
- (iii) Every other node at the depth of `u` is a cherry.
- (iv) `B_u ≤ e_min + W − 1`.

*Proof.*
- (i) Use the code formula of §16 with `i = 2^s + 2^{s'}`.
- (ii) Moving `x` to the smaller side of a larger sibling subtree raises the degree.
- (iii) A finite comparison of degrees.
- (iv) Write `B_u − e_min = (κ_max − κ_u) + Σ` beats with same-depth cherries, where `κ_max − κ_u ≤ ω(u) − 1`. Then cases on the 0, 1 or 2
  depth-mates, using (i).
- The harness checks (ii) and (iv) on every 7-leaf trie with node depths `< 7`; the scratch run covers depths `< 10` (37,374 tries). ∎

**Theorem 21.4.** On every GP configuration, skeleton `= g − e_min ≤ B_u − e_min ≤ W − 1`. This holds for every `F₂[[T]]`-realization of
the code.

**Measured `[T]`.**
- GP holds on about 93% of deep configurations, and every equality case found is non-GP.
- The bare realization `(1 + T)^j` has the same code and the same face, yet it **violates** the law on 12 of 19 non-GP test configurations.

So the code cannot prove the law: the boxcar digits, i.e. the odd halves of §§19–20, are what stop the cancellation at `W − 1`.

## 22. Twin products and two certificates `[P]`

**Lemma 22.1 (twin products, N = 7).** For all `x ≠ y`:

`S·V(J∖{x, y}) = Σ_{z ∉ {x,y}} V(J∖{x, z})·V(J∖{y, z})`.

Equivalently `M² = S·M` for `M_{ab} = V(J∖{a, b})`.

*Proof.* Both sides have degree `≤ 4` in `y_x`, and they agree at the six other nodes:
- at `y_y`, by the restriction rule and `σ₅(J∖x) = 0` (Lemma A);
- at `y_z`, every other term has a double point. ∎

The `z`-term has order `2e(J) − κ(x, z) − κ(y, z)`, where `κ(a, b) = deg a + deg b − c(a, b)`. Set
`Ψ(z) = 2 deg z + c(x, y) − c(x, z) − c(y, z)`.

**C1.** If `Ψ` has an odd number of maximisers, then `ord S = e(J) − Ψ_max` exactly.

**C\*r.** Otherwise normalise by a maximiser `z₁`.
- The ratio of term `z` to term `z₁` is a square times `chord(x, z₁)chord(y, z₁)/(chord(x, z)chord(y, z))`. All other chords appear twice.
- Its relative order `n_z` is even (committee energies are even: `k(5 − k)` cross-parity chords).
- By Lemmas 19.1 and 19.3, its odd half starts at `n_z + c(x, y) + c(z₁, z) − 1`, exactly when `x + y + z₁ + z` is even, and at
  `n_z + c(x, y) + c(z₁, z) + 2^{v₂(x+y+z₁+z+1)} − 2` otherwise.
- If the minimum over `z` is attained an odd number of times, then `ord S ≤ e(J) − Ψ_max + min`.

**Theorem 22.2 (non-accidental configurations).** Suppose `x, y` lie in a cheapest committee and `Ψ` has a unique maximiser. Then the
skeleton is `κ_max − Ψ_max ≤ 2^{b_max} − 1 ≤ W − 1`.

*Proof.* Use the four-point property of 2-adic chords: among the three pairing sums of four classes, the two smallest are equal. ∎

This covers 86% of deep configurations.

## 23. Two halves, and what `N ≥ 9` needs `[P]` / `[M]`

By Lemma A and Frobenius, `S_N = V(J)·g_N²` for every odd `N`, where `g_N` is the divided difference of `√Y` at the nodes. With
`√y_a = C_{j_a} + √T·S_{j_a}` (Theorem 18.1), the fold splits it into a parent half and a sine half. For `N = 7`:

> `S·V(J) = H₀² + T·H₁²`,  `H₀ = Σ_a C_{j_a}·V(J∖a)`,  `H₁ = Σ_a S_{j_a}·V(J∖a)`,

so `ord S = min(2 ord H₀, 1 + 2 ord H₁) − e(J)`. Write `sk₀ = 2 ord H₀ − e(J) − e_min` (the parent half) and `sk₁ = sk₀`'s odd counterpart
`2 ord H₁ + 1 − e(J) − e_min`.

**Measured `[M]`** (300 deep configurations at `M = 5..7`, scratch `halves2.py`).
- `sk₀` is always even.
- When the skeleton is `< W − 1`, the parent half `sk₀` attains it, except on one configuration where the sine half does, still below `W − 1`.
- In all 24 equality cases, `sk₀ ≥ W` and `sk₁ = W − 1`.
- Neither half alone is bounded: `sk₁ < W − 1` on 80 of 300, and `sk₁ > W − 1` on many others.

So the measured law has **two halves**: either `sk₀ ≤ W − 2`, or `sk₁ = W − 1`. For `N ≥ 9` the facet ratios in §22 involve the halves `g⁰, g¹`
of the `(N − 2)`-point facets, not just chords. An induction on `N` therefore needs this two-half law, with exactness flags, and not just
`sk ≤ W − 1`. This is the open step toward uniformity in `N`.

## 24. Nine points: the square-wave law is a law of five and seven points `[T]` / `[P]` / `[C]`

**Counterexamples `[T]`.**
- `J = (0, 6, 28, 30, 32, 38, 52, 60, 62)` has four disjoint pairs at depth `5` and one single. Its skeleton is **`56`** against `W − 1 = 39`. The
  largest 6- or 8-sum order is `36`, so enlarging `W` to those does not rescue the law.
- `(5, 34, 52, 59, 69, 98, 116, 120, 123)` has skeleton `124` against `W − 1 = 65`.
- The dilation `j ↦ 2j` doubles both.
- On 950 scratch nine-point sets, 160 violate the law (126 of the 150 with four planted top pairs); at `N = 11`, 2 of 150 violate it. At `N = 5` and
  `N = 7` there are none.

So the square-wave law (§156) holds for five points (Theorem 20.2) and seven points, but not for nine. This agrees with framework §173: at nine
points the skeleton exceeds the seven-point form of (S) while the excess does not, and along dilations it grows like `19n/16` (§146). Where
the scratch brief and §§19–23 above say "every odd `N`", read "`N = 5, 7`". Lemma (S) has to be stated per `N`, or for the excess.

**Why seven is the last good case: the restriction ideal `[P]`.**

**Lemma 24.1.** Take `k` disjoint pairs `{p_i, p_i'}` with openings `δ_i = y_{p_i'} + y_{p_i}`, and let `t = max(0, k − (N−5)/2)`. Then `S_N`
lies in the ideal generated by the products of `t` distinct openings.

*Proof.*
1. In the coordinates `(y_{p_i}, δ_i, other points)`, closing a set `C` of pairs means setting `δ_i = 0` for `i ∈ C`.
2. By the restriction rule this leaves `s_{4321}` of `N − 2|C|` points. That vanishes once fewer than five points remain, i.e. for
   `|C| = (N−5)/2 + 1 = k − t + 1`.
3. So `S_N ∈ (δ_i : i ∈ C)` for every such `C`.
4. The intersection of these coordinate ideals is generated by the products `∏_{i∈A}δ_i` with `|A| = t`, since a monomial in the `δ`'s meets
   every `C` iff its support has at least `t` elements. ∎

A five-point committee, by contrast, has to contain only `max(0, k − (N−5))` whole pairs.
- *Seven points:* the forced excess is at most one opening, and `W ≥ 2^b` absorbs it.
- *Nine points, four pairs and a single:* `S` carries two openings, while a cheapest committee may contain no pair chord at all.

That is the counterexample.

**The cherry floor.** Call a pair a *cherry* when its smallest enclosing 2-adic ball holds no other point. Distinct cherries are disjoint, and a
point `w` outside cherry `i` has `c(w, p_i) = c(w, p_i')`.
- Let `κ` be the number of cherries and `t = κ − (|K| − r)/2`.
- For an `r`-subset `B`, a cherry is *full* if both its points are in `B`, and *half-open* if exactly one point `u_i` is. Let
  `γ_i(B) = max_{w∈B, w≠u_i} c(u_i, w)`, which is `< 2^{b_i}` by the cherry property.
- Define the two floors
  - `ẽ(K, r) = min_B [e(B) + Σ_{i half-open in B}(2^{b_i} − γ_i(B))]`;
  - `e*(K, r) = min{e(B) : B holds at least t full cherries}`.

**Theorem 24.2 (lower half, every `|K|` and `r` with `|K| − r` even) `[P]`.** `ord σ_r(K) ≥ ẽ(K, r) ≥ e*(K, r)`.

*Proof.*
1. *Types.* Group the `r`-subsets by type: the full cherries `F`, the half-open cherries `H`, and the remaining points. By the cherry property,
   all `2^{|H|}` subsets of one type have the same energy and the same `γ_i`.
2. *Finite differences.* Write `y_{p_i'} = y_{p_i} + δ_i`. The sum of `V(B)` over a type is `∏_F δ_i` times a multiple finite difference
   `Δ_H V(B)`. Expand every chord at `u_i` as (base chord) `+ ε_iδ_i` and sum over `ε ∈ {0,1}^H`. In characteristic 2 only the terms with at
   least one `δ_i` for every `i ∈ H` survive.
3. Each such term replaces a chord at `u_i`, of order `≤ γ_i`, by `δ_i`, of order `2^{b_i}`. A chord between two half-open points can supply
   only one of the two openings. So the type sum has order `≥ e(B) + Σ_H (2^{b_i} − γ_i)`, which gives the first inequality.
4. *Restriction ideal.* A subset leaves out `|K| − r` points, so `2|F| + |H| ≥ 2t`.
5. *Swap.*
   - If `|F| < t`, there are at least two half-open cherries.
   - Take a closest half-open pair `(u_i, u_j)`, oriented so that `deg_B u_i + γ_i ≤ deg_B u_j + γ_j`, and put `B' = B − u_j + p_i`, the partner of
     `u_i`.
   - Then `e(B') = e(B) + 2^{b_i} + deg u_i − deg u_j − c(u_i, u_j)`, and `γ_j ≤ 2^{b_j − 1}`, so `ẽ(B') − ẽ(B) ≤ −c(u_i, u_j) < 0`.
   - No other `γ_k` drops: by the isosceles property of the 2-adic distance, `u_j` is no other half-open point's unique closest point.
6. Each swap completes a cherry and keeps `2|F| + |H| ≥ 2t`. Iterating ends at a subset with `t` full cherries, whose `ẽ ≥ e ≥ e*`. ∎

This is the twin and Klein mechanism of §§20–22 made uniform. The committees that hold one point of a cherry cancel in finite differences, and
each cancellation costs the cherry's opening less the point's closest chord.

**Theorem 24.3 (the closed floor; every `|K|` and `r` with `|K| − r` even) `[P]`.** Let `e_C` be the least energy of an `r`-subset that holds
every cherry fully or not at all, and let `n₀` be the number of such subsets at `e_C`. Then

> `ord σ_r(K) ≥ e_C ≥ ẽ ≥ e*`, and `ord σ_r(K) = e_C` exactly when `n₀` is odd.

*Proof.*
1. *Q-identity.* For every `Q ⊆ K`, the `r`-subsets meeting `Q` in `|Q| − 1` points sum to `0`.
   - For each `R ⊆ K∖Q` with `|Q ∪ R| = r + 1`, Lemma A gives `σ_r(Q ∪ R) = 0`. So `Σ_{x∈Q} V(Q∖x ∪ R) = Σ_{z∈R} V(Q ∪ R∖z)`.
   - Sum over `R`. The left side is the claimed sum. The right side counts every `B ⊇ Q` exactly `|K| − r` times, which is even.
2. *Odd half-open count vanishes.* Take `Q` = each cherry and add: `Σ_B |H(B)|·V(B) = 0`. So
   `σ_r = Σ_{|H(B)| even} V(B)`.
3. *Pair closing.* Let `B` have an even number `≥ 2` of half-open cherries, and take a closest half-open pair `(u_i, u_j)`.
   - The two moves `B − u_j + u_i'` and `B − u_i + u_j'` each close two cherries.
   - The `ẽ`-values of the two moves sum to at most `2ẽ(B) − 2c(u_i, u_j) − (2^{b_i} − 2γ_i) − (2^{b_j} − 2γ_j)`. No other gain grows, because
     `c(u_k, u_i) = c(u_k, u_j)` for every other half-open `u_k`.
   - So one of the moves lowers `ẽ` by at least `c(u_i, u_j) ≥ 1`. Iterating ends at a closed subset.
   - Hence every type with an even number `≥ 2` of half-open cherries has `ẽ`-value `> e_C`. By step 3 of Theorem 24.2 its sum lies strictly
     above `e_C`.
4. The closed subsets at `e_C` contribute `n₀` leading coefficients `1`. ∎

This sharpens Theorem 24.2 (strictly on "sub-floor" configurations, about 0.1–0.2% of random sets). It turns the twin cancellation into a
parity statement on closed committees: the committees that split a cherry either cancel exactly (odd count) or sit strictly above the
closed floor (even count).

**The general-`N` recursion for `r = 5` `[D]`, with its proved steps.**
- *(0) Contraction.* Peeling a pair gives `σ₅(K) = σ₅(K∖c) + Σ_{B⊇c} V(B)` exactly `[P]`. Closing all cherries at once gives the even-`H` form.
- *(1) Level 0.* `n₀` odd gives `ord σ₅ = e_C` (Theorem 24.3).
- *(2) Level 1.* If `n₀` is even, group the committees into orbits under twin swaps.
  - Cherry swaps, with their quad blocks: `2^a`, or `2^{a+1} − 1` at a midpoint.
  - Single swaps: a pairing rule from the four-point lemma, `ord(y_s + y_{s'} + y_x + y_{x'}) = 2^a + 2^d` `[P]`.
  - Klein products, with an explicit cross factor.
  - The order is the least orbit value attained an odd number of times.
- *(3) Jets.* An open type enters only through its exact first-order jet. Every second-order term is at least one gain higher `[P]`; this is
  a Hasse–Leibniz bound over injective assignments of derivatives to chords.
- *(4) Next level.* If the minima tie evenly, recurse.

Coverage:
- With exact atoms (closed committees plus first-order jets), the leading level is certified on 960/960 sets.
- With closed forms for every orbit value, it is certified on 924 of 964 sets (95.9%, 0 wrong). These are the 160 nine-point violators and
  fresh deep `N = 9, 11` sets.
- What is not proved: closed forms for the remaining orbit types; cross-orbit cancellation (4 of 964); and a proof that the recursion
  always ends in an odd minimum below `ẽ + W − 1`. That is the whole remaining content of the upper half.

**Upper half `[T]`.** `ord σ_r ≤ ẽ + W − 1` (hence `≤ e* + W − 1`) on all scratch samples, with no failures:
- `σ₅` at `N = 7, 9, 11`;
- facet sums `σ_{n−2}` for `n = 5, …, 9`;
- every `σ_r` with `|K| − r` even for `|K| = 8, 9, 10`;
- planted four-cherry nine-point sets.

The floor `ẽ` is attained exactly on 344/400 seven-point and 724/950 nine-point sets, against 136 and 187 for `e_min`. Per-instance halves
certificates (type decomposition plus exact `θ`-logs) prove the upper half on 99 of the 160 nine-point violators of the plain law. The other 61
all have four cherries with tied cherry-closed committees; they need one more contraction level, a five-point problem on the cherry bases.

At seven points the plain law is the stronger statement: `e* > e_min` on 264 of 400 deep sets.

**What it gives in ticks `[T]`** (maxima over tree shapes at level `n`, confirmed on the engine; assuming, as in framework §94, that the
skeleton depends only on the shape).

| | `n = 64` | `n = 128` | `n = 256` | closed form |
|---|---|---|---|---|
| `N = 7`, true max skeleton | 44 | 92 | 188 | `3n/4 − 4` |
| `N = 9`, true max skeleton | 72 | 152 | 312 | `5n/4 − 8` |
| `N = 9`, cherry-law bound | 84 | 180 | 372 | `3n/2 − 12` |

- The nine-point maxima are two full octagons plus a single, e.g. `(0, 1, 3, 4, 7, 8, 11, 12, 15)`.
- At 64 this matches framework §173 (`72 = 9n/8`).
- At 256 the maximum, `312`, exceeds the `19n/16 = 304` of the §103 dilation family.
- All of these are below the excess target `2n − 16` of framework §§146–173.

**Tools proved for the `N − 2 → N` step `[P]`** (twins scratch, numerically checked).
- *Three-term identity* `σ_r(J)·σ_{r+2}(J∖xy) = σ_{r+2}(J)·σ_r(J∖xy) + (y_x + y_y)·σ_{r+1}(J∖x)·σ_{r+1}(J∖y)`. Proof: Desnanot–Jacobi on the
  Hankel form of Lemma A.
- *Facet twin products* `M² = X(K)·M` for facet sums of every size, hence Theorem 22.2 for every facet sum.

The two-half shape of §23 holds at `N = 5` (1500/1500) and `N = 7` (1000/1000) and fails at `N = 9` together with the law.

## 25. Seven points: Theorem U, the square-wave law `[P]` (computer-assisted)

*Harness `experiments/o026qf_seven_point_law.py` (4 to 6 minutes on one core). Model as in §§18–22: characteristic 2, carry-free. The
certificates C1 and C\*r are those of §22, the five-point law is Theorem 20.2, and the quad lemma is Lemma 20.1. The proof was assembled from
the fold-certificate line of attack and then re-implemented and audited independently. The audit added the second parity case of the
stabilisation audit and a proof of Theorem A for every depth. The prize is not proved.*

### Setting and statement

- **Variables.** `x = 1 + π` over `F₂[[π]]` and `T = x + 1/x`. All orders are `T`-orders.
- **Points.** A configuration is a set `J` of seven distinct classes (integers `≥ 0`). Class `j` gives the point `y(j) = Box_{1+4j}(x)`, a polynomial in `T` that is `≡ 1 mod T`.
- **Committee sum.** `S(J) = Σ_{|B|=5} V(B)`, where `V(B) = ∏_{a<b∈B}(y_a + y_b)`.
- **Chords.** `c(u,v) = 2^{v₂(u−v)}`. A committee's energy `e(B)` is its chord sum, and `e_min` is the least energy.
- **Trie.** The 2-adic trie of `J` splits the classes by their binary digits. A pair at depth `s` has chord `2^s`.
- **Square-wave order.** `W` is the largest order of a sum of 2 or 4 points:
  - one deepest pair, at depth `b`: `W = 2^b`;
  - two or three deepest pairs: `W = 2^b + 2^{a*}`, where `a*` is the largest depth at which two of them meet (Lemma 4.1).

> **Theorem U.** For every seven-point configuration, `ord S(J) ≤ e_min(J) + W(J) − 1`. Equivalently, skeleton ≤ `W − 1`.

The proof is computer-assisted.
1. Three certificates (§3) and Theorem A (§5: by hand, plus two tree inequalities checked on a finite set) handle every trie except two two-parameter families and one three-parameter family. Those are proved by hand for all parameters (§§6–7).
2. A stabilisation lemma (§8) reduces the infinitely many tries to the finite set `C₅`. `C₅` is enumerated exhaustively (§9).

Every certificate uses only data that the trie fixes, so each one holds for every digit filling of its trie.

### 25.1 Tools `[P]`

1. **Halves (L0).**
   - `θ = x d/dx` satisfies `θT = T`, hence `θ(Tᵏ) = k·Tᵏ`. So on `F₂((T))`, `θ` is the projection onto odd powers ("odd half").
   - Write `f = Tⁿu` with `u` a unit, and note `θ log u = θu/u`.
     - If `n` is odd: the odd half starts exactly at `n`, and the even half at `≥ n+1`.
     - If `n` is even: the even half starts exactly at `n`, and the odd half at `n + ord θ log u`.
   - In both cases `ord f ≤` the order of either half.
   - **Halves certificate.** Let `F = Σ A_i` and normalise by `A_0`. Suppose that in one half the least order `m` is attained by an odd number of terms whose half-order is known exactly, and lies strictly below every lower bound of the other terms. Then `ord F ≤ ord A_0 + m`. (The projection is `F₂((T²))`-linear, and every leading coefficient is 1.)
2. **Chord rule (L1).** For `u > v`:
   - `y_u + y_v = D_{u−v}·Box_{2(u+v)+1} = x^{−2u}(1 + x^{2(u−v)})(1 + x^{2(u+v)+1})/π`, where `D_e = x^e + x^{−e}`;
   - hence `ord(y_u + y_v) = c(u,v)`;
   - and `θ log(y_u + y_v) = φ(2(u+v)+1) + φ(1)`, where `φ(m) = x^m/(1 + x^m)`.
3. **Pair rule (L2).** For odd `m, m′`, `φ(m) + φ(m′) = (x^m + x^{m′})/((1+x^m)(1+x^{m′}))` has order `2^{v₂((m−m′)/2)} − 1`.
4. **Parallelogram rule (L3).**
   - For `f(X) = X/(1+X)`: `f(X) + f(Xu) + f(Xv) + f(Xuv) = X(1+u)(1+v)(1+X²uv) / ∏(1 + ·)`.
   - With exponents `m`, `m+2h₁`, `m+2h₂`, `m+2h₁+2h₂` the order is `2^{v₂h₁} + 2^{v₂h₂} + 2^{ν} − 2`, with `ν = v₂(σ_j + σ_k + 1)` and `σ = (m′−1)/2` for the two middle exponents `m′`.
   - A near-parallelogram, whose fourth exponent is off by `2δ`, adds one pair of order `2^{v₂δ} − 1`.
5. **Forced valuations (L4).**
   - A filling of a trie is the canonical filling (all free digits 0) plus free terms: the common bits below the root, the orientation bit of every node (`+1` on one child, `−1` on the other), the bits shared along each edge, and each leaf's tail.
   - For an integer form `L = Σ mᵢjᵢ + c`, let `K` be its canonical value and `d_free = min (d + v₂ C)` over the free terms with coefficient `C ≠ 0`.
   - If `v₂K < d_free` then `v₂L = v₂K` for every filling. Otherwise `v₂L ≥ d_free`.
6. **Even energies (L5).** A five-point committee has `k(5−k) ∈ {0, 4, 6}` chords of order 1, and every other chord is even. So every committee energy is even.

### 25.2 Identities `[P]`

1. **Twin product (I1).** For `x ≠ y`: `S·V(J∖{x,y}) = Σ_{z∉{x,y}} V(J∖{x,z})·V(J∖{y,z})`.
   - Proof: both sides have degree `≤ 4` in `y_x` and agree at the six other nodes (restriction rule, and Lemma A on six points).
2. **Lagrange expansion with `|Z| = 4`.** `S·V(Z)/V(J) = Σ_{w∉Z} λ′_w²·σ₃(Z+w)/ω_Z(y_w)`, where `λ′_w = 1/ω′_{J∖Z}(y_w)`.
   - Proof: Newton remainder of `√Y` on the nodes `Z`.
3. **Nine committees (N).** For any two disjoint pairs `P_a, P_b`, with `R₃` the other three points and `Q = P_a ∪ P_b`:
   `S = V_a + V_b + X₄ + Σ_{s∈R₃} V(Q+s)`.
   - Here `V_a = V(R₃+P_a)`, `V_b = V(R₃+P_b)`, and `X₄` is the sum of the four cross committees `R₃ + {x,z}`.
   - Proof: for each pair `{s₁, s₂} ⊂ R₃`, `σ₅` of the six points `{s₁, s₂} ∪ Q` vanishes (Lemma A). Summing over the three pairs cancels the twelve committees that contain two singles.
   - The harness verifies (N) symbolically over GF(2).
4. **Closed form (G).** With `y_p = 0`, `h = y_{p′}`, `C = y_q`, `k = y_q + y_{q′}`, `E = h + k`, and `e_i` the elementary symmetric functions of the three singles:
   `X₄ = V(R₃)·h·k·Γ`, where
   `Γ = C(C+k)[V(R₃) + k F[0,h] + e₁h(h+e₁)] + E[F[0,h] F[C,C+k] + e₃(E+e₁)]`,
   `F[0,h] = h² + e₁h + e₂` and `F[C,C+k] = C² + Ck + k² + e₁k + e₂`. Verified symbolically over GF(2).
   - The termwise orders give a lower bound `lb_X4` that uses only trie data.
5. **Grouped pair.** `V(Q+s) + V(Q+s′) = V(Q)(y_s + y_{s′})·L_Q[y_s, y_{s′}]`, where `L_Q(Y) = ∏_{z∈Q}(Y + y_z)`. Its divided difference is `Σ_{k≥1} δ^{k−1} e_{4−k}(y_s + y_z)`.
6. **Five-point identity.** For points `{u,v} ∪ W₃`, write `ŵ` for the sum of `W₃`. Then `σ₃ = V(W₃) + V(u, v, ŵ)`.

### 25.3 The three certificates `[P]`

Write `κ(a,b) = deg a + deg b − c(a,b)`. Then `e(J∖{a,b}) = e(J) − κ(a,b)` and `e_min = e(J) − κ_max`.

**C1.** In (I1), the term `z` has order `2e(J) − κ(x,z) − κ(y,z)`, with leading coefficient 1.
- If `Ψ(z) = κ(x,z) + κ(y,z)` has an odd number of maximisers, the order is exact: `ord S = e(J) + κ(x,y) − max Ψ`.
- This uses chord orders only.

**C\*r.** Divide (I1) by the term of any reference `z₁`.
1. The ratio for `z` is
   `R_z = [∏_{w ∉ {x,y,z,z₁}} (y_w + y_{z₁})/(y_w + y_z)]² · (y_x + y_{z₁})(y_y + y_{z₁}) / ((y_x + y_z)(y_y + y_z))`.
2. Its order `n_z` is even (L5). By L1, `θ log R_z` is the four-term parallelogram of the exponents `2(x+z₁)+1, 2(y+z₁)+1, 2(x+z)+1, 2(y+z)+1`.
3. By L3 its order is `c(x,y) + c(z₁,z) + 2^{v₂(x+y+z₁+z+1)} − 2`.
4. By L0, the odd half of `R_z` starts:
   - exactly at `n_z + c(x,y) + c(z₁,z) − 1` when `x+y+z₁+z` is even;
   - at `≥ n_z + c(x,y) + c(z₁,z)` otherwise.
5. **The trie fixes that parity.**
   - If the root depth is 0, the parity is the number of the four points on the odd side of the root split. A global swap of sides does not change it, because there are four points.
   - Otherwise all classes share bit 0, and the sum is even.
6. The halves certificate on the odd half (the reference term has no odd half) gives an upper bound on `ord S`.

**Z4.** Use the Lagrange expansion with `|Z| = 4`. Each of its three terms has an order fixed by the trie: chord orders together with `ord σ₃(Z+w)`, which the exact 5-point law below supplies. An odd number of minimal terms makes the order exact.

**Five-point law (exact) `[P]`.** For five classes `K`, let `φ` be the least triple energy and `sk₅ = ord σ₃(K) − φ`.

- **Unique deepest pair `P`.** Take the five-point identity with `{u,v} = P`.
  - `ord V(R) = e(R) ≤ 2^b`.
  - The other term has order `≥ 2^b + 2`.
  - So `sk₅ = e(K∖P) − φ`.
- **Two deepest pairs forming a quad.** Pairs at depth `b`, crossing at `a`, and the single `r` at depth `s` from `Q` (`s ≠ a`, `s ≤ b−1`). Then
  `σ₃ = σ_Q(Ω + Z² + σ_Q Z)`, with `Z = y_r + y_p` and `Ω = V(p′,q,q′)/σ_Q`.
  - **Quad lemma.** `ord Ω = 2^a`, and the odd half of `Ω` starts exactly at `2^{a+1} − 1`.
    - For an exact parallelogram, `Ω = D_{e−ε}·y(j₁)y(j₂)`, and `y(j₁)y(j₂) = Box_{2(j₁+j₂)+1}² + T(D_{j₁−j₂}/T)²`.
    - Other complete quads move `Ω` only at order `≥ 2^b`.
  - The three cases:

    | Position of the single | Which term decides | `sk₅` |
    |---|---|---|
    | far, `s ≤ a−2` | `Z²` alone | `2^b` |
    | inside, `s ≥ a+1` | `Ω` alone | `2^b − 2^s` |
    | midpoint, `s = a−1` | odd half, exactly `2^{a+1} − 1` (quad lemma); the even half is `≥ 2^{a+1}` (below) | `W − 1` |

    For the midpoint case: `Even(Ω) = E′²` with `E′ = D_{(e−ε)/2}·Box_{4p+3(e+ε)+1}`, and `Z = D_{r−p}·Box_{2(r+p)+1}`.
    - The two `D` factors have order `2^{a−1}` and agree modulo `T^{2^{a−1}+2^a}`.
    - The two boxes differ by a shift `f` with `v₂f ≥ a`, so by the box-ratio formula of §6 their difference has order `≥ 2^{a−1}`.
    - Hence `ord(E′ + Z) ≥ 2^a`, so `Even(B) = (E′+Z)² + Even(σ_Q Z)` has order `≥ 2^{a+1}`.

The harness checks the exact law on 1,500 five-point sets with random orientations. Scratch runs added 8,633 more, all exact.

### 25.4 Case split `[P]`

1. **Lemma 4.1.**
   - The deepest pairs are disjoint cherries at depth `b`, so there are 1, 2 or 3 of them. Any two meet at some depth `a < b`.
   - A quad of two pairs at the same depth `s`, split at different nodes that meet at depth `s′`, has `w = 2^s + 2^{s′}`. (Exactly one of the four classes contains both bits `s` and `s′`.)
   - Every other 2- or 4-sum has order `≤ 2^b`. This gives the formula for `W`.
2. **Where the leftover classes sit.**
   - One deepest pair: R1, R2.
   - Two deepest pairs: Theorem A, shape O.
   - Three deepest pairs: Theorem A, shape O, and X2.

### 25.5 Theorem A, shape O `[P]`

**Hypotheses.**
- `P_a = {p,p′}` and `P_b = {q,q′}` are deepest pairs at depth `b`, meeting at depth `a ≥ 1`.
- The three other points `s` lie outside the quad: `v₂(s − p) ≤ a − 1`.
- Sub-case X is excluded: the three singles at one depth, two of them a depth-`b` pair, the third meeting that pair at depth `≥ a`.

**Claim.** `ord S ≤ e_min + 2^a + 2^b − 1 ≤ e_min + W − 1`.

**Proof.**
1. Apply (N) and normalise by `V_a`. Outside singles see all four quad points at one chord `c(s,p)`. Hence `e(V_a) = e(V_b)`, and every cross committee has energy `e(V_a) − 2^b + 2^a`.
2. **(D)** `θ log(V_b/V_a)` has order exactly `2^{a+1} − 1`. The 14 chords that `V_a` and `V_b` do not share split into blocks:
   - `{(p,p′),(q,q′)}`: the σ-difference is `2(q−p) + (q′−q) − (p′−p)`. The last two terms differ by a multiple of `2^{b+1}`, so `v₂ = a+1` is forced. By L2 the block order is `2^{a+1} − 1`.
   - For each single `s`, `{(s,p),(s,p′) | (s,q),(s,q′)}` is a near-parallelogram with `h₁ = q−p` and `h₂ = p′−p`. Here `ν = 0`, because `a ≥ 1` puts all quad points at one parity. The correction has `v₂ ≥ b+1`. So the block order is `≥ 2^a + 2^b − 1 > 2^{a+1} − 1`.
3. **(E)** `e_min` equals the cross energy, so `e(V_a) = e_min + 2^b − 2^a`.
4. **(R)** `e(Q+s) ≥ e(V_a) + 2^{a+1}` for every single, and `lb_X4 ≥ e(V_a) + 2^{a+1}`.
5. **Conclusion.** In the odd half of `S/V_a`:
   - `V_a` contributes nothing;
   - `V_b` contributes exactly `2^{a+1} − 1`, by (D);
   - the rest contribute `≥ 2^{a+1}`, by (R).

   So `ord S ≤ e(V_a) + 2^{a+1} − 1 = e_min + 2^a + 2^b − 1`. The quad's pairs are deepest pairs, so `W ≥ 2^b + 2^a`. ∎
6. **How (E) and (R) are proved.** They are linear inequalities in the node depths, and their stabilisation audit (§8) has largest low mass 12, so they are stable for gaps `≥ 4`. They hold on all 14,080 shape-O instances in `C₄` (17 order types), hence at every depth. Sub-case X is exactly where (E) fails.

### 25.6 X2, the face law and the residues `[P]`

**X2.** The trie is `((r ·a· P₁) ·d₀· (P₂ ·a· P₃))` with `0 ≤ d₀ < a < b`: `P₂` and `P₃` form the quad `Q`, and `R₃ = P₁ + r` lies at depth `d₀` from `Q`.

**Lemma F (face law).** Let `Q` be a complete quad (pairs at depth `b`, crossing at `a ≥ 1`) whose three other points lie outside it, at depths `d_s ≤ a−1`. Let `R = V(R₃+P_b)/V(R₃+P_a)`. Then
`Even(1+R) ≡ (η + Σ_s ζ_s)²  mod T^{2^{a+1}}`, where `η² = Even(E/h)` (`ord η = 2^{a−1}`) and `ζ_s = C/σ_s` (`ord = 2^a − 2^{d_s}`).

*Proof.*
1. With `y_p = 0`: `R = (1 + E/h)·∏_s(1 + u_s)`, where `u_s = E/(σ_s+h) + C(C+k)/(σ_s(σ_s+h))`.
2. Orders: `E/h` has order `2^a`, and `E/(σ_s+h)` has order `≥ 2^{a+1}`.
3. `C(C+k)/(σ_s(σ_s+h)) = ζ_s²(1+k/C)/(1+h/σ_s)`. Since `ord(k/C) = 2^b − 2^a ≥ 2^a` and `ord ζ_s² ≥ 2^a`, this is `≡ ζ_s² mod T^{2^{a+1}}`.
4. All products of two small terms have order `≥ 2^{a+1}`. So `1 + R ≡ E/h + Σ ζ_s²`.
5. Take even halves. Squares are even, and `(η + Σζ)² = η² + Σζ²`. ∎

**Residue lemmas.**
- **Same depth.** If `d_s = d_{s′}`, then `ζ_s + ζ_{s′} = C(σ_s + σ_{s′})/(σ_sσ_{s′})` has order `≥ 2^a`.
- **Midpoint.** If `d_r = a − 1`, then `ord(η + ζ_r) ≥ 2^a`. The proof, for an exact parallelogram `e₁ = q−p`, `e₂ = p′−p` (other complete quads move `η²` only at order `≥ 2^b ≥ 2^{a+1}`):
  1. `D_{e₁}` is a square of order `2^a`, so `Even(E/h) = D_{e₁}·X²` with `X = Box_{4p+e₁+2e₂+1}/Box_{4p+2e₂+1}`. This uses `Box_{1+4j} = Box_{2j+1}² + T(D_j/T)²` and `Box_{2j₁+1}Box_{2j₂+1} + D_{j₁}D_{j₂}/T = Box_{2(j₁+j₂)+1}`.
  2. `ζ_r² = D_{e₁}·(D_{e₁}/D_{2(r−p)})·Y²`, with `Y = Box_{4p+2e₁+1}/Box_{2(r+p)+1}` and `D_{e₁}/D_{2(r−p)} ≡ 1 mod T^{2^{a+1}}`.
  3. `Box_{m+2f}/Box_m − 1 = (x^{−f} − 1) + x^{m−f}(1 + x^{2f})/(1 + x^m)`. `X` and `Y` have shifts `f = e₁/2` and `f′ = p − r + e₁`, both with `v₂ = a−1`, and `v₂(f−f′) ≥ a`.
  4. So `x^{−f} + x^{−f′}` has π-order `≥ 2^a`, and the two π-order-`(2^a − 1)` terms cancel. Hence `ord(X+Y) ≥ 2^{a−1}`, and `ord(η² + ζ_r²) ≥ 2^a + 2^a = 2^{a+1}`. ∎

**X2 theorem.** `skeleton ≤ 2^b ≤ W − 1`.

*Proof.*
1. Apply (N) to `Q` and normalise by `V_a = V(R₃+P₂)`. In closed form:
   - `e_min = 2^b + 3·2^a + 6·2^{d₀}`;
   - `e(V_a) − e_min = 2^b − 2^a`;
   - each `V(Q+s)` sits at relative order `2^{a+1} − 2^{d₀+1}`;
   - `lb_X4` sits at relative order `2^{b+1} + 2^a − 2^{d₀+1}`.
2. **If `d₀ < a−1`.** There is no midpoint. `Z = η + Σζ` has order `2^{a−1}`, so `Even(1+R)` has order exactly `2^a`, and every other even contribution is larger.
3. **If `d₀ = a−1`.** All three singles are midpoints. The two residue lemmas give `Z ≥ 2^a`, hence `Even(1+R) ≥ 2^{a+1}`. The three `V(Q+s)` terms sit at exactly `2^a`, and three is odd.
4. Either way the even half of `S/V_a` has order `2^a`, so `ord S ≤ e_min + 2^b`. ∎

The engine gives `sk = 2^b` for every `b ≤ 6`.

### 25.7 The residual families R1, R2 `[P]`

These are condensed from the hand proof in the fold work, re-derived step by step. `R1` and `R2` have one deepest pair `P = {p,p′}` at depth `b`, so `W = B := 2^b`. `Q′ = {q,q̄} ∪ {t,t̄}` is a complete quad: pairs at `b−1`, crossing at `b−2`. Write `D = 2^{d₀}`, `A = 2^{d₁}`, and `d₁ = d₀ + g`.

**R1 = `r | (P | Q′)`**, with `b = d₁ + 4`.
1. `κ_max = 2D + 2B + 5A`, attained exactly on the 8 pairs `P × Q′`. So `e_min = 4D + B + 3A`.
2. Apply (N) with `P_a = P`, `P_b = {q,q̄}` and `R₃ = {r,t,t̄}`. Energies: `e(V_a) = e_min + B/2 + A`, and `e(V_b) = e(V_a) + B/4`.
3. The odd half of `V_b/V_a`:
   - block `{(p,p′),(q,q̄)}`: `v₂ = d₁+1`, order `2A − 1`;
   - every other block has order `≥ B/2 − 1`;
   - so the odd half starts exactly at `B/4 + 2A − 1 = 3B/8 − 1`.
4. The other terms:
   - `V(Q+r)` starts at `B/2 − 1`;
   - `V(Q+t)` and `V(Q+t̄)` are at `≥ B/2`;
   - `lb_X4 = e(V_a) + 7B/8`.
5. Unique minimum, so `skeleton ≤ B − A − 1`.
6. The engine finds `2^b − 2^{d₁} − 1` for `g = 1` and `7B/8` for `g ≥ 2`.

**R2 = `P | (r | Q′)`**, with `b = d₁ + 3`.
1. `κ_max = 2B + 6D + A` on `P × Q′`. So `e_min = B + 4D + 3A`.
2. **Case `g ≥ 2`.** Same `I2` setup as R1.
   - `V(Q+r)` has relative order 0, and its odd half starts exactly at `B/2 − 1`:
     - pair block `{(q,q̄),(t,t̄)}` of order `B/2 − 1`;
     - three near-parallelogram blocks of order `≥ 3B/4 − 1`.
   - `V_b` is at `B/2 + 2A − 6D`, `V(Q+t)` at `≥ 3B/4 − 1`, and `X₄` at `≥ B − 2D`.
   - Result: `skeleton ≤ B − 1 − A + 2D`.
3. **Case `g = 1`.** Apply (N) on `Q′` itself, with `R₃ = {p,p′,r}`.
   - `r` is a midpoint of `Q′`, and `p, p′` sit at equal depth.
   - The face law and both residue lemmas give `Even(1 + V_b/V_a) ≥ B/2`.
   - `V(Q′+r)` sits at exactly `3B/8` (even).
   - The grouped pair `{p,p′}` is at `≥ B + D`, and `X₄` at `≥ B`.
   - Result: `skeleton ≤ B − 2D`.
4. The engine finds equality with these bounds.

Every numbered quantity is asserted for `d₀, g ≤ 16`, with block valuations computed by L4. The engine confirms the skeletons for `b ≤ 10`. Scratch FFT runs confirmed all `d₀ + g ≤ 12`, plus six cases with `b = 17, 18`.

### 25.8 Stabilisation `[P]` lemma, `[T]` audit

**The objects.** Let `D₀ < D₁ < …` be the distinct node depths of a trie. Every quantity the certificates compare has the form `Σ_r m_r 2^{D_r} + c`: chord sums, `κ`, `Ψ`, the C\*r entries, the Z4 terms, `e_min`, and the target `e(B) + W − 1`.

**Lemma.** Suppose the gap `g = D_i − D_{i−1}` (or the root depth `D₀`, for `i = 0`) is stretched. The comparison keeps its sign and its (non)equality if the high part `H = Σ_{r≥i} m_r 2^{D_r}` is nonzero and the low mass `Σ_{r<i}|m_r| + |c|` is `< 2^g`. If `H = 0`, the value does not change at all.

*Proof.* `|H| ≥ 2^{D_i}`, while the low part has size at most (low mass)`·2^{D_{i−1}} < 2^{D_i}`. ∎

**The audit.** It covers all 163 packed order types and every comparison made by C1, C\*r (every reference `z₁`), Z4 (every 5-point branch), `e_min` and the target. It is run in **both parity cases**:
- root depth 0, where the C\*r parities come from the root split;
- root depth `≥ 1`, where every class has the same parity.

The largest low mass is 20 in each case, so **`G = 5`**. The 5-point-law branches depend on gaps of exactly 1 or 2, which are never stretched.

**Consequence.** Every trie arises by stretching gaps `≥ 5` from a trie in `C₅` (root depth `≤ 5`, every gap `≤ 5`). The stretch keeps:
- the C1, C\*r and Z4 verdicts;
- the Theorem-A shape-O hypotheses, which are order relations together with `a ≥ 1`;
- membership in X2, R1 and R2, whose remaining gaps are fixed small values: 4, 2, 1, 1 for R1 and 1, 1, 1 for R2.

### 25.9 Enumeration `[T]` and conclusion

| Set | Tries | C1 | C\*r | Z4 | none | none = O + X2 + R1 + R2 |
|---|---|---|---|---|---|---|
| depths `< 10` | 37,374 | 32,039 | 4,284 | 713 | 338 | 182 + 120 + 15 + 21 |
| depths `< 14` | 361,725 | 328,658 | 28,226 | 3,442 | 1,399 | 935 + 364 + 45 + 55 |
| `C₅` | 1,450,650 | 1,404,630 | 42,380 | 2,560 | 1,080 | 870 + 150 + 30 + 30 |

**Conclusion.**
1. Take any trie and compress it to `C₅` (§8).
2. Its representative is certified by C1, C\*r or Z4, or it lies in one of the classes Theorem-A shape O, X2, R1 or R2. Stretching back preserves both facts.
3. §§5–7 prove those four classes at every depth. ∎

**Engine corroboration.** Deep fillings with random orientation at every node:
- 600 seven-point fillings: C1 exact 514/514, Z4 exact 571/571, C\*r bound 590/590, law 600/600;
- 1,500 five-point sets.

### Status

- **Theorem U (`N = 7`) `[P]`, computer-assisted.**
- **Proved by hand, for every depth.**
  - The tools L0–L5 and the identities (I1, the `|Z| = 4` expansion, (N), (G), the grouped pair). (N) and (G) are also verified symbolically.
  - The validity of C1, C\*r and Z4 for every digit filling, and the 5-point law.
  - Theorem A's steps (N), (D) and its conclusion.
  - The face law and the two residue lemmas, and X2.
  - R1 and R2 for every `d₀ ≥ 0, g ≥ 1`.
  - The stabilisation lemma.
- **Resting on finite enumeration.**
  - The stabilisation audit: 163 order types, both parity cases, giving `G = 5`; Theorem A's (E) and (R) give `G_A = 4`.
  - The coverage of `C₅`: 1,450,650 tries.
  - Theorem A's (E) and (R) on the 14,080 shape-O instances in `C₄` (root depth `≤ 4`, every gap `≤ 4`).
- **Not covered.**
  - Odd `N ≥ 9`. §24 shows that the square-wave law fails at nine points, so Theorem U is specific to `N = 7`.
  - Lemma (U) and the carry part of the certificate.
- **The prize is not proved.**

## 26. Seven points by hand: square-root jets on the 2-adic tree `[P]`

*Harness `experiments/o026qg_square_root_jets.py` (about 2 min). This is the hand proof of Theorem U (§25), with no enumeration. It came
from one line of attack in the scratch workflow. A second line refereed it: every step was re-derived and checked on an independent engine,
and the result was cross-checked against the certificate pipeline of §25, which agrees on every trie with depths < 12 and on the compressed
set. Scope: the characteristic-2 model, N = 7. The prize is not proved.*

**Theorem.** For every set J of 7 distinct integer classes, skeleton(J) = ord_T S(J) − e_min(J) ≤ W(J) − 1.

**Notation.**
- Points: y_j = Box_{1+4j}. Chords: c(u,v) = 2^{v2(u−v)} = ord_T(y_u + y_v). Degree: E_x = Σ_{k≠x} c(x,k).
- κ(x,y) = E_x + E_y − c(x,y) = e(J) − e(J∖{x,y}), so e_min = e(J) − κ_max.
- A cherry is a pair u = {x,x'} of sibling leaves of the 2-adic trie, at depth s. Then κ(u) = 2E_x − 2^s. κ_c = max over cherries of κ(u).
- t = √T. λ_j = 1/ω'(y_j). For a set R of points, Λ(R) = Σ_{j∈R} λ_j.
- D_m = x^m + x^{−m}. The orders used are T-orders, or t-orders where stated.

### 26.1 The fold: the square root is one level up the tree

Theorem 18.1(1) gives y_j = y(c_j)^2 + T(D_j/T)^2, where c_j is the parent class. So √y_j = y(c_j) + t·D_j/T: the square root of a point is its parent plus t times a sine.

**L0.** S = V(J)·Δ^2, with Δ = Σ_j √y_j·λ_j. Hence skeleton = κ_max + ord_t Δ.
*Proof.* S·V = det[1, y, y^2, y^4, y^6, y^8, y^10] (bialternant). Every column except y is a square, and y = (√y)^2. Frobenius turns the determinant into det[1, √y, y, …, y^5]^2 = (V·Δ)^2. ∎

### 26.2 Jets: the square root telescopes along the trie

**L1 (jets).** At each internal node v (depth d_v), choose a centre child L_v; the other child is R_v. Centres propagate up: c_leaf = y_leaf and c_v = c_{L_v}. Put δ_v = c_{R_v} − c_{L_v}.
Telescoping √y_j from the root down gives Δ = Σ_v τ_v, with τ_v = √δ_v·Λ(R_v). The root term drops because Σ_j λ_j = 0.

**L2 (orders).**
- (a) For a cherry u, the jet √(y_{x'} − y_x)·λ_{x'} has t-order exactly 2^s − 2E_{x'} = −κ(u).
- (b) In general, ord_t τ_v ≥ 2^{d} − 2E_ext(R) − (|R|−1)·2^{d+1}, where R = R_v and E_ext(R) = Σ_{k∉R} c(R,k).
  - Λ(R) = DD_R[g] with g = 1/∏_{k∉R}(Y − y_k).
  - Expand g at c ∈ R. Its m-th coefficient has order ≥ −E_ext − m·2^d.
  - DD_R[(Y−c)^m] = h_{m−|R|+1}(y_j − c) has order ≥ (m−|R|+1)·2^{d+1}.

**L3 (cherries dominate).** Every non-cherry jet lies strictly above some cherry jet below it. Hence the jets of minimal order are exactly the cherries with κ(u) = κ_c.
- Case |R_v| = r ≥ 2. A cherry u ⊂ R_v at depth s ≥ d+1 has κ(u) ≥ 2E_ext + 2^s + (r−2)·2^{d+2}. With (b), κ(u) + ord τ_v ≥ 2^s + (2r−5)·2^d ≥ (2r−3)·2^d > 0.
- Case r = 1, |L_v| = l ≥ 2. Here τ_v is exact, with order 2^d − 2(l·2^d + E_ext(v)). A cherry of L_v gives κ(u) + ord τ_v ≥ 2^s + (2l−5)·2^d > 0.

### 26.3 No tie: the skeleton is the cheapest cherry removal

**Theorem A.** If an odd number (1 or 3) of cherries attain κ_c, then
skeleton = κ_max − κ_c ≤ 2^{s*} − 1 ≤ W − 1,
where s* is the depth of a cherry containing a point of maximal degree. Such a cherry exists by Lemma 21.3(ii).

*Proof.*
1. An odd number of leading coefficients 1 at t-order −κ_c survive, so ord_t Δ = −κ_c; apply L0.
2. κ_max ≤ 2E_max − 1 and κ_c ≥ 2E_max − 2^{s*}.
3. W ≥ 2^{s*}. ∎

(The same value appears in the twin product at a cheapest committee J∖{x,z}: the term of x's twin x' has excess e(J∖u) − e_min = κ_max − κ(u). On all 117,181 Theorem-A tries with depths < 12, the C1 certificates of §25 return exactly this value.)

### 26.4 Ties: exactly two cherries, three shapes

**Lemma T.** If the count is even, it is 2, since three cherries need six points and four would need eight. Let the tied cherries be u1 = {p,p'} at depth b1 ≤ b2 and u2 = {q,q'} at depth b2, and a = v2(p − q).

Then κ(u1) = κ(u2) ⇔ 2^{b1} + 2X_p = 2^{b2} + 2X_q, with X_x = Σ_{r∉u1∪u2} c(x,r). Each other point r of u1's half of lca(u1,u2) contributes 2^{d_r} − 2^a ≡ 2^a (mod 2^{a+1}) to X_p − X_q; points of u2's half contribute the negative; points outside contribute 0. The cases:
- **b1 = b2 = b.** The two sides balance, so n1 ≡ n2 (mod 2). This gives:
  - **T1:** Q = u1 ∪ u2 is a 4-point subtree with three points R0 above it;
  - **T2:** ((u1,r1)_d, (u2,r2)_d)_a with a < d < b, plus one outside point z.
- **b1 < b2.**
  - Each u1-side term is < 2^{b1−1}, and X_p − X_q = 2^{b2−1} − 2^{b1−1}. So n1 ≥ 2, which needs a depth strictly between a and b1, so b1 ≥ a+2.
  - Then the congruence leaves (n1, n2) = (2, 0), b2 = b1 + 1, and 2^{d1} + 2^{d2} = 2^{b1−1} + 2^{a+1}.
  - If d1 = d2, the two points form a third cherry with κ − κ_c = 2^s − 2^{b1} ≥ 0, which is excluded.
  - So {d1, d2} = {a+1, b1−1} and b1 ≥ a+3. This is **T3:** (((u1,r2)_{b1−1}, r1)_{a+1} | u2), plus one outside point z.

In every shape a ≥ 1, because some point lies above lca(u1,u2).

### 26.5 The −1 is an angle defect

**L4 (frame lemma).** For a class c and classes j, k with v2(k − j) ≥ 1:
√((y_k − y_j)/y_c) = Ev + t·Od,
- Ev = D_{(k−j)/2}·Box_{k+j+2c+1}/y_c,
- Od = D_{(k−j)/2}·D_{(k+j)/2−c}/(T·y_c).

So the odd half lies exactly 2^{v2(k+j−2c)} − 1 deeper than the chord (∞ if k + j = 2c). This angle defect is measured by a *sum* of classes, not a difference.

*Proof.* Combine y_k − y_j = D_{k−j}·Box_{2(k+j)+1} and D_{2m} = D_m^2 with the split Box_{4i+1} = Box_{2i+1}^2 + T(D_i/T)^2. The identities used are:
- Box_{2u+1}D_w + Box_{2w+1}D_u = D_{u−w};
- Box_{2u+1}Box_{2w+1} + D_uD_w/T = Box_{2(u+w)+1}.

Each reduces to four monomials after multiplying by (1+x)^2. ∎

**L5.** Δ/√y_c = E + t·O with E, O ∈ F2((T)), and ord_t Δ = min(2 ord E, 1 + 2 ord O). An odd part of exact order k therefore bounds skeleton ≤ κ_max + k.

**L6 (pair lemma).** In a tie, use the frame c = p and centre u1 at p and u2 at q.
- The odd parts of the two tied cherry jets sit at −κ_c + 2^{b1} − 1 and −κ_c + 2^{v2(q+q'−2p)} − 1.
- (q − p) + (q' − p) has v2 = a+1 when b2 ≥ a+2. When b2 = a+1 it has v2 ≥ a+2 (or the odd part vanishes).
- So in T1, T2 and T3 exactly one of them is at −κ_c + 2^{a+1} − 1 and the other is strictly higher.

The two tied cherries cancel in the even half. Their angles in any frame inside the ball differ by one 2-adic level; that is the −1.

### 26.6 The three tie shapes

**T1, the quad block (L7).** Here d(r) = v2(r − p) ≤ a − 1 for r ∈ R0. Write κ_c = 2^b + 2^{a+2} + 2Σ_r 2^{d(r)}, μ = #{r : d(r) = a−1}, and ε = Σ_{d(r)≤a−2} 1/(y_r − y_p).

Let Φ_Q = Σ_{j∈Q} √(y_j − y_p)·λ_j (the three Q-jets, centred at p). Its order relative to −κ_c is:
- L_Q = 2^a if μ is even;
- L_Q = 2^{a+1} − 1 if μ is odd and ord ε ≥ 0;
- L_Q = 2^{a+1} + 2·ord ε if μ is odd and ord ε < 0.

Its odd part in the frame p is at 2^{a+1} − 1 (L6).

*Proof.* Expand 1/ω_{R0} at y_p. Then Φ_Q·√(V(Q)) ≡ φ_0·√N, modulo terms of relative order ≥ 2^{a+1}, with N = σ_Q + s_1^2·e_3. Here σ_Q is the quad sum (order 2^a + 2^b), s_1 = Σ_r 1/(y_p − y_r), and e_3 is the product of the three chords from p.
- μ even: ord s_1 ≥ −2^{a−2}, so ord N = 2^a + 2^b.
- μ odd: one midpoint term r0 of s_1 is left. **Midpoint lemma:** Even(N) has order ≥ 2^{b−1} + 2^a. The even half of the quad block is the square of a quantity one fold up (the parent quad), and r0 ≡ (its far corner) mod 2^a kills it. Hence the odd part 2^{a+1} − 1 decides, unless ε shifts the order to 2^{a+1} + 2·ord ε.

*Referee's independent derivation (no Galois move):* this is the face law with its residues. Write V_b/V_a = (k/h)·∏_{r∈R0}(1 + ζ_r)(1 + ζ'_r) with ζ_r = C/σ_r and ζ'_r = ζ_r + O(T^{2^b}). Then Even(1 + V_b/V_a) ≡ (η' + Σ_r ζ_r)^2 mod T^{2^{a+1}}, where η' = √Even(E/h). Two residues apply:
- same-depth residue: ζ_r + ζ_{r'} ≥ 2^a;
- midpoint residue: η' ≡ ζ_{r0} mod T^{2^a}, from √Even(y(j_A)/y(j_B)) = y((j_A+j_B)/2)/y(j_B) (Theorem 18.1(3)) and y(p+u)^2 ≡ y(p)^2 mod T^{2^{a−1}} for u ≡ 2^{a−2} mod 2^{a−1}.

**T1, the remaining pieces (L8).** Centre Q at p and each R0-subtree at its own point. All orders are relative to −κ_c, with B = 2^b and A4 = 2^{a+2}:

| shape of R0 | cherry jet T | other pieces |
|---|---|---|
| S1: singletons at d1 > d2 > d3 | none | B + A4 − 5·2^{d1}; B + A4 + 2^{d1+1} − 7·2^{d2}; B + A4 + 2^{d1+1} + 2^{d2+1} − 9·2^{d3} |
| S2a: cherry H (depth s) at d_c, singleton at d_s < d_c | B + A4 − 2^s − 2^{d_c+2} | A_H = B + A4 − 3·2^{d_c} − 2^{d_s+1}; A_r = B + A4 + 2^{d_c+2} − 9·2^{d_s} |
| S2b: d_c < d_s | B + A4 + 2^{d_s+1} − 2^s − 6·2^{d_c} | A_H = B + A4 + 2^{d_s+1} − 7·2^{d_c}; A_r = B + A4 − 5·2^{d_s} |
| S3: ((r,r')_s, r'')_e at d | B + A4 − 2^s − 2^{e+1} − 2^{d+1} | N_e = B + A4 − 3·2^e − 2^{d+1}; A_H ≥ B + A4 − 5·2^d |

How each entry is obtained:
- T = κ_c − κ(H) (L2a). Leaf pieces are exact: 2^{d_r} − 2E_r + κ_c.
- A_H is exact because Λ(H) is dominated by its first Hasse term. In S2a, Q contributes h/(σ_pσ_{p'}) + k/(σ_qσ_{q'}), of order ≥ 2^b − 2^{d_c+1} > 0, so the singleton's −2^{d_s} wins. In S2b there are five equidistant points, and 5 ≡ 1.
- Every A-piece and N_e is > 2^{a+1}, and N_e − T = 2^s − 2^e > 0.
- L_Q = T never occurs, except in the family b = a+1, s = a+2, d_c = a−2 with μ even, where T = 2^a. There the frame-p odd half has the unique minimum T + 2^{d_c+1} − 1 = 3·2^{a−1} − 1.

Hence skeleton = κ_max − κ_c + min(L_Q, T) exactly (≤ κ_max − κ_c + 3·2^{a−1} − 1 in that family). Here κ_max − κ_c is the largest of:
- S1: 2^b − 2^a;
- S2a: also 2^s + 2^{d_c} − 2^{a+1} and 2^s + 2^{d_s+2} − B − A4;
- S2b: also 2^s + 2^{d_c+1} − 2^{a+1} − 2^{d_s} and 2^s + 2^{d_c+1} + 2^{d_s+1} − B − A4;
- S3: also 2^s + 2^e − 2^{a+1}, 2^{e+1} − 2^{a+1} and 2^s + 2^{e+1} + 2^{d+1} − B − A4.

Each total is ≤ max(2^b + 2^a, 2^s) − 1 ≤ W − 1.

**T2 (L9).** Relative to −κ_c, the jets are:
- u1, u2: 0;
- (u1,r1)_d, (u2,r2)_d: 2^b − 2^d ≥ 2^{a+1};
- w: ≥ 2^b + 2^{d+1} − 3·2^a;
- z: 2^b + 2^{d+1} + 6·2^a − 9·2^{δ}.

In the frame p, the unique odd minimum is u2's, at 2^{a+1} − 1. Since κ_max − κ_c = 2^b − 2^a, skeleton ≤ 2^b + 2^a − 1 ≤ W − 1 (W ≥ w(u1 ∪ u2) = 2^a + 2^b).

**T3 (L10).** Here κ_c = 2^{b1+1} + 2^{a+3} + 2^{δ+1}. Relative to −κ_c, the jets are:
- (u1,r2): 2^{b1−1};
- ((u1,r2),r1): 2^{b1+1} − 2^{a+3} + 2^{a+1};
- w: ≥ 2^{b1+1} − 2^a;
- z: 2^{b1+1} + 2^{a+3} − 9·2^δ.

In the frame p, u2's odd part, at 2^{a+1} − 1, is the unique minimum. Since κ_max − κ_c = 2^{b1} + 2^{b1−1} − 2^a,
skeleton ≤ 2^{b1} + 2^{b1−1} + 2^a − 1 < W − 1 = 2^{b1+1} − 1.

### 26.7 Reading

The square root folds each point one level up. Splitting it along the trie makes Δ a sum of six jets, one per internal node. The deepest jets are the cherry jets, each sitting at minus the energy saved by deleting that cherry. A unique (or triple) cheapest cherry deletion fixes the skeleton. Ties come in three shapes. In a tie, the even halves cancel to the square of a parent-level quantity. Only a midpoint point can kill that parent-level quantity too. Then the odd halves, separated by one angle level, stop the cancellation at 2^{a+1} − 1. This is the −1 of W − 1 = 2^b + 2^a − 1. Equality occurs only in T1 with a midpoint (S2b or S3) and in T2.

### 26.8 Referee notes
1. **Lemma T, step 3** needs b1 ≥ a+2. The case b1 = a+1 is excluded earlier, because n1 ≥ 2 needs a depth strictly between a and b1.
2. **L6** when b2 = a+1: (q − p) + (q' − p) can vanish, as in the frame p' of [0, 32, 64, 72, 76, 96, 121]. Then u2's odd part is identically 0, which is consistent with "strictly higher".
3. **L7, step 7** uses a 2-adic Galois automorphism x ↦ x^α with α = (1 + 4p)^{−1} ∈ Z_2^×. It preserves T-orders and halves because σ(T) = T·Box_α^2 and σ(t) = t·Box_α. The face-law derivation above avoids this map.
4. **L8, S2a:** the bound "ord ω'_Q ≥ 2^b" is best replaced by the pairing h/(σ_pσ_{p'}) + k/(σ_qσ_{q'}), of order ≥ 2^b − 2^{d_c+1}. It is positive since d_c ≤ a − 1 < b − 1.
5. The R1 family of §25 is exactly the S2a sub-family with T = 2^a. Its bound 2^b − 2^{d1} − 1 coincides with 3·2^{a−1} − 1 + κ_max − κ_c.

**What the harness asserts `[T]`.**
- *L0:* on 100 configurations.
- *Deep configurations:* 1,200 with a random orientation at every node (7,200 jets: 3,015 cherry jets, 4,185 non-cherry jets).
- *Ties:* 604 checked against the engine (L6–L10).
- *L4:* 200 random triples.
- *Formula level, every trie with depths < 10 (37,374):*
  - the number of max-`κ` cherries is 1 (32,873), 2 (4,480) or 3 (21);
  - every two-way tie is T1, T2 or T3;
  - the predicted value is `≤ W − 1` throughout;
  - it reaches `W − 1` only in T1 S2b (504), T1 S3 (210) and T2 (210).

## 27. Nine points and the fold: dipoles, areas, and a tie lemma on the 2-adic tree `[P]` / `[T]`

*Harness `experiments/o026qh_nine_point_fold.py` (about 3 min). This section works toward the upper half of the cherry floor (§24) at
`N ≥ 9`. It leads with the geometric and binary picture; the numerics are sanity checks. The prize is not proved.*

### 27.0 The picture

- **Points on a circle.** The points are traces `y = x + 1/x` of points `x_j = ζ^{1+4j}` on the 2-adic unit circle. A chord factors as
  `y_a + y_b = D_{a−b}·y(parent(a+b))` (Theorem 18.1), the 2-adic form of `cos α − cos β = −2 sin((α+β)/2) sin((α−β)/2)`:
  - the half-difference sets the size, which is the depth at which the two binary words split;
  - the half-sum sets the unit, which is the angle.
- **One fold is one square root.** Squaring on the circle doubles the angle and moves every class to its parent. Since `√y = (parent point)
  + √T·(sine)`, the square root of a committee sum is a committee sum over the parent configuration whose chords carry additive sines.
- **A cherry is a dipole.** Its two words agree down to a deep digit `b`, and its moment `δ` has order `2^b`. Summing the committee sum
  over the two ends is a finite difference, i.e. a derivative along the dipole. Since `√` is additive, the half-derivative across a dipole
  is exactly `√δ`, the jet of §26.
- **The committee sum is an area.** For nine points it is `V·h²`, with `h` the 2×2 Gram determinant of the `√`-measure. That measure has
  no monopole, so every term of `h` is an area: dipole × dipole × (distance)².
- **Why the floor rises.** A committee leaves out only `N − 5` words. With many cherries some dipoles must be complete, and each one costs
  its full moment `2^b`; this is the closed floor `e_C` of Theorem 24.3. This already happens in the binary words alone (§27.5): the
  nine-point failures of the plain law are code-level.
- **Why ties stop at one angle level.** Tied terms differ by ratios of half-sum units. The first odd digit of a sum of such units is set by
  the shallowest node of the half-sums' own 2-adic tree that splits them into two odd groups (the tie lemma, §27.2). For two twin
  cherries that node sits at `a + 1`, which gives the cascade `2^{a+1} − 1 = 1 + 2 + … + 2^a`: one unit per fold below the crossing.
- **In binary.** `W − 1 = 2^b + 2^a − 1` is one top digit at the deepest chord `b` plus a run of ones at levels `0, …, a − 1`. The digits
  `a, …, b − 1` stay zero; they are the carry of the half-sum's `+1`.

### 27.1 The fold of a committee sum `[P]`

**Lemma 27.1 (fold).** For every configuration `K` and every `r`, in `F₂((t))` with `t² = T`:

> `√σ_r(K) = Σ_{|B|=r} ∏_{a<b∈B} [ (y(pa) + y(pb)) + t·(D_a + D_b)/T ]`,  where `p` is the parent map.

*Proof.* By Theorem 18.1(1), `y_a = (y(pa) + t·D_a/T)²`. So `V(B)` is the square of the product shown. Frobenius is additive. ∎

**Ball factorisation `[P]`.** For `a ≡ b (mod 2)`:

`(D_a + D_b)/T = (y(pa) + y(pb))·D_{(a+b)/2}/(T·C_{pa+pb})`,

by `D_a + D_b = D_{(a+b)/2}D_{(a−b)/2}` and the chord law. So inside a ball, one fold multiplies each chord by
`1 + t·(relative twist)`. The twist depends only on the half-sum, and its relative `t`-order is the angle defect `2^{v₂(a+b)} − 1` (Lemma
L4 of §26).

**Dilation `[T]`.** For `R = c + 2^d R′`, on 600 sets:
- `skeleton(R) = 2^d·skeleton(R′)` when the even half decides (578);
- `skeleton(R) = 2^d·skeleton(R′) + 2^d − 1` when the odd half decides (22).

Over `d` folds at once the twist's even half also varies, at `2^{d−1}(2^{v−d+1} − 1)`. So the induction unit is the **single** fold.

### 27.2 The tie lemma: the residue mass of points on the unit circle `[P]`

**Lemma 27.2.** Let `s₁, …, s_k ≥ 0` be distinct with `k` even, and `m_i = 2s_i + 1`. Let `D*` be the shallowest split bit of the 2-adic
tree of `{s_i}` at which a node splits its points into two **odd** groups. Then `Σ_i φ(m_i)` has `T`-order `≥ 2^{D*} − 1`, and its
coefficient there is the number of such nodes at `D*`, mod 2.

*Proof.*
1. `φ(m) = x^m/(1 + x^m) = 1 + 1/Y` with `Y = 1 + x^m = π·u`, and `k` is even. So `Σφ(m_i) = Σ 1/Y_i`: the residue mass of `k` points.
2. By Lucas, `ord_π(Y_i + Y_j) = 2^{1+v₂(s_i−s_j)}`.
3. Recurse on the tree, using the isosceles property.
   - At an odd/odd node the subtree sum is `1/Y_a + 1/Y_b + (higher) = (Y_a + Y_b)/(Y_aY_b) + …`, with leading coefficient 1 at `T`-order
     `2^{d_v} − 1`.
   - At an even/even node the subtree sum is the sum of the two children's, with nothing at the node's own level. ∎

**Corollaries.**
- `k = 2` is the pair rule (Lemma 19.2).
- For two twin cherries the half-sums differ at `v₂ = a + 1`, which gives the cascade `2^{a+1} − 1`. This is the odd half of every tie in §§20,
  25 and 26.

**`[X]`.** "Distinct half-sums give a unique minimal defect" is false as stated. In `((s₁s₂)(s₃s₄))` with equal inner depths, the two minimal
nodes cancel, and the parallelogram rule (Lemma 19.3) gives the next order. The right hypothesis is an odd number of minimal odd/odd splits.

### 27.3 Nine points as areas `[P]`

**Area form.** Lemma A gives `σ₅ = V(J)·(q₁q₅ + q₃²)` with `q_{2m+1} = Δ_m²` and `Δ_m = Σ_j y_j^m √y_j λ_j`. So `σ₅ = V·h²`, where
`h = Δ₀Δ₂ + Δ₁²`. Expanding over ordered pairs gives

> `h = Σ_{i<j} λ_iλ_j √(y_iy_j)·(y_i + y_j)²`

because the diagonal and the `y_iy_j` cross terms cancel in characteristic 2.

**Jets (dipole hierarchy).** Telescope `√y` down the trie: at each node `v`, the centres of its two children differ by `δ_v`. Since
`Σ_j y_j^kλ_j = 0` for `k ≤ N − 2`,

`Δ_m = Σ_v √δ_v·Λ_m(R_v)`, with `Λ_m(R) = Σ_{j∈R} y_j^m λ_j`.

So `h = Σ_{v,w} A_{vw}`, with `A_{vw} = √(δ_vδ_w)·H(R_v, R_w)` and `H(R, R′) = Σ_{i∈R, j∈R′} λ_iλ_j(y_i − y_j)²`:

> dipole × dipole × squared distance.

A single dipole enters squared, as its full moment.

**Lemma 27.3 (area bound).** `ord_t A_{vw} ≥ β_v + β_w + 4·2^{d(v∧w)}`, where:
- `β_v = −2X_v − (2n_v − 3)·2^{d_v}`;
- `n_v = |ball(v)|`, and `X_v` is the chord sum from `ball(v)` to the outside;
- `v∧w` is the meeting node.

*Proof.*
1. `H = Λ₀(R)Λ₂^c(R′) + Λ₂^c(R)Λ₀(R′)` for any shift `c`.
2. `Λ_m^c(R) = DD_R[(Y − c)^m/ω_{J∖R}]`.
3. Expanding at `c ∈ R` gives `ord_T Λ_m^c ≥ −E_ext(R) − (r − 1 − m)·2^d`. This is the screened charge of L2(b) in §26: a ball of `r` points
   seen from outside sits `(r − 1)·2^d` above any one of its points.
4. Then use `chord(R, R′) ≤ 2^{min d}`. ∎

**Lemma 27.4 (phantom dipoles; the floor).**
- For every pair `P` inside `ball(v)`, `κ(P) + β_v ≥ 0`, with equality only when `v` is the cherry `P`. (The sum is explicit:
  `Σ_{k∈ball(v)∖P}(c(x,k) + c(y,k) − 2^{d_v+1}) + (c(x,y) − 2^{d_v})`.)
- Hence `β_v + β_w + 4·2^{d(v∧w)} ≥ −κ_C`, where `κ_C = e(J) − e_C`. Equality holds only in two cases:
  - **E1:** two cherries `u, u′` with `κ(u ∪ u′) = κ_C`;
  - **E2:** a caterpillar clade `(y | (x | u))` with `κ = κ_C`, in which closing the cherry `u` creates the new cherry `{x, y}`.

*Proof.* For each configuration of `v, w`, choose a closed 4-set `D` and compare `κ(D)` with the bound:
- `v, w` apart;
- `w` below `v` with `n_v ≥ 4`;
- `ball(v) = (a | w)`;
- `v = w`.

In each case the difference is a sum of non-negative chord excesses. It vanishes only in E1 or E2. ∎

**Theorem 27.5 (the leading term at nine points).**
1. Every area term is `≥ e_C`, so `ord σ₅ ≥ e_C`. This is a jet proof of the lower half of Theorem 24.3, independent of it.
2. The terms at `e_C` are exactly the products of two cherry jets taken one fold up (E1), or a cherry jet times the cherry it creates (E2).
3. Their number `N′` satisfies `N′ ≡ n₀ (mod 2)`.
4. When it is odd, `ord σ₅ = e_C` exactly, and the skeleton is `e_C − e_min`, a tree formula:
   - `κ(u ∪ u′) = κ(u) + κ(u′) − 4·2^{d(u∧u′)}`;
   - `κ((y | (x | u))) = 4X_Q + 3·2^d + 2·2^{d₁} + 2^s`. ∎

**Sanity checks `[T]`.**
- 25,217 area terms on 800 sets: the bound holds, and it is exact at E1/E2.
- 20,000 trees: E1/E2 are the only equality cases, and `N′ ≡ n₀`.
- `ẽ = e_C` on all 1,280 sets checked.

### 27.4 Induction on `N` by peeling a pair `[P]` / `[T]`

**Lemma 27.6.** For any pair `c` and `L = K∖c`,

`σ₅(K) = σ₅(L) + δ_c·σ₃^{ω_c}(L)`,

where `σ₃^{ω_c}` is the weighted three-point committee sum with weights `ω_c(y) = (y + y_t)(y + y_{t′})`. The two terms cancel exactly when
their orders are equal.
- If they do not cancel, and `c` is *admissible* (the law bound of `L` is at most `e*(K) + W(K) − 1`), then the law for `L` gives the law
  for `K`.
- For `N = 9` the law for `L` is Theorem U, and every pair disjoint from an `e*`-minimiser is admissible.

A non-cancelling admissible pair exists `[T]`:

| Sets | With a non-cancelling admissible pair |
|---|---|
| deep | 250 of 250 |
| random trees | 600 of 600 |
| planted (3–4 cherries) | 586 of 600 |
| violators | 153 of 160 |

Every exception is a **Klein square**: four cherries plus a single, where the cheapest closed committees form a square under two cherry
swaps.
- `[P]` The two quads are complete and the single lies outside both.
- `[P]` The product term has value `e_C + rel₁ + rel₂ ≤ e* + W − 1`, by a tree argument.
- `[T]` `ord σ₅` is the least of the product term and the two diagonal committees, when that least is attained an odd number of times.

The naive lower bound for the peeled term, which sums cherries that meet `c`, is **false** `[X]`. Only cherries disjoint from `c` can be
summed over their two ends.

### 27.5 The binary words alone: the generic order at nine points `[P]` / `[T]`

- **Iterated collapse `[P]`.** For disjoint pairs `P₁, …, P_m`, `m = (N − r)/2`, and the rest `B`, Lemma 21.2 iterated gives
  `g ≤ Σ_{ab⊂B} max_S w(ab ∪ P_S)`. Collapsing a pair forgets its deepest digit. A chord gains only if the collapsed span contains an element
  of exactly its order, and then it gains one crossing digit.
- **The floor is a code statement `[P]`.** `g ≥ e_C`.
- **Theorem 27.9 (code level at nine points) `[P]`.** `g ≤ e_C + W − 1` for every nine-point configuration.
  - *Picture.* Collapsing a pair `P` of depth `β` identifies its two words, i.e. it forgets their digit `β`.
    - A committee chord at the same depth `β`, in a different node, forms with `P` a balanced quad (Lemma 21.3(i)). It then gains exactly
      one crossing digit `2^γ`, below its own digit.
    - Cheapness of the committee forbids three committee points in a node at the excluded cherry's depth: two of them could be traded for
      the cherry at lower energy. So at most two chords gain.
    - The digits they gain fit inside one crossing pattern `2^β + 2^γ − 1 ≤ W − 1`.
  - *Proof outline.* `B` is a cheapest closed committee and `C = K∖B`; the natural pairing of `C` takes its cherries, else the two
    leftover points.
    1. **Tree recursion.** For an even set split at the root into `A₀, A₁`:
       - `w = 2^d` if both parts are odd;
       - otherwise `w = min(w(A₀), w(A₁))` when these differ, and `ω < w ≤ ω + 2^d` when they are equal (`= ω`).
    2. **Single-pair gains.** A parallel pair gains `2^γ`, inside a balanced quad of value `≤ W`. An interleaved pair gains at most the
       nearest chord. Cherries never interleave.
    3. **No joint gains for two pairs.** A cherry is never split at the root of `ab ∪ P₁ ∪ P₂`.
    4. **Exchange lemma** (every `N`). A node at the depth of a cherry of `C` holds at most two points of `B`. Otherwise swapping two of
       them for the cherry changes the energy by `≤ −4`.
    5. **Complement structure.** `C` contains a cherry. The other two points form a cherry (case A), or are lone points of three
       comb-like types (S1, S2, S3).
       - In case A, the total gain is `2^{γ₁} + 2^{γ₂} ≤ (W − 2^{β₁}) + 2^{β₁−1}`.
       - In S1–S3, swap inequalities put the lone points at least 2, 3 or 5 levels above the cherry, so their gains stay below `2^{b_u}`.
  - All 123,296 cheapest closed committees of the nine-leaf tries with depths `< 8` satisfy every step (case A 119,125, S1 2,875, S2
    1,290, S3 6), and the harness re-checks the bound on random sets.
  - From `N = 11` on, three collapsed pairs can gain jointly. The joint gain is a product of crossing patterns, e.g. chord `{0, 32}` with
    cherries `{4,36}, {1,33}, {5,37}` gains `4 + 1`. So the all-`N` statement needs a multi-digit (tensor) bound `[C]`.
- **The Klein product law `[P]` / `[M]`.** Let a Klein square have quads `Q₁, Q₂` (crossings `a₁, a₂`) and tying committees `V_{ij}`. Then
  `ΣV_{ij} = V_{ac}·[s₁s₂ + r₁r₂(1 + χ)]`:
  - `s_i` is the quad unit of `Q_i`, whose first odd digit is `2^{a_i+1} − 1` (the quad defect);
  - `χ` is the cross-ratio of the four cherries.
  - Since `θ(fg) = Even(f)θ(g) + θ(f)Even(g)`, the first odd digit of the product is the smaller of `ε₁ + 2^{a₂+1} − 1` and
    `ε₂ + 2^{a₁+1} − 1`, where the `ε_i` are the even digits. When the two are equal they cancel.
  - With `ε_i = 2^{a_i}` and `a₁ < a₂` this is `2^{a₂} + 2^{a₁+1} − 1`, again a crossing pattern. `[P]`
  - That the cross-ratio stays above, `ord(1 + χ) ≥ 2^{a₁+1} + 2^{a₂+1}`, is `[M]`: 400 of 400 fillings.
- **The nine-point failures are generic `[T]`.** Both counterexamples of §24 have an odd minimal face, so `ord σ₅ = g`. The plain law fails
  already in the code.
- **Quad defect `[P]`.** For a complete quad crossing at `a`, `θ log(V_b/V_a)` has order exactly `2^{a+1} − 1`. The two pairs' half-sums
  differ by twice the crossing vector, so `v₂ = a + 1`. This is Lemma 27.2 with `k = 2`.
- **Inside-pair lemma `[P]`.** Two points at one depth `δ ∈ (a, b)` from the two pairs of a complete quad contribute a factor
  `≡ 1 mod T^{2^{a+1}}` to `V_b/V_a`. Their order-`2^a` terms cancel each other, not the quad's term.

### 27.5b Condensation: the recursion on `N` `[P]` / `[T]`

**Lemma 27.7 (condensation).** Let `Δ(S) = Σ_{j∈S} √y_j/ω′_S(y_j)` be the facet root of a point set `S`; then `σ_{|S|−2}(S) = V(S)·Δ(S)²`.
For nine points and every pair `x ≠ y`:

> `h(J) = Δ(J)·Δ(J∖xy) + Δ(J∖x)·Δ(J∖y)`.

*Proof.*
1. `h` is shift-invariant, so `h = Δ₀^cΔ₂^c + (Δ₁^c)²` with `c = y_y`.
2. `Δ₁^c = DD_J[(Y − y_y)√Y] = Δ(J∖y)`.
3. `Δ₂^c = DD_{J∖y}[(Y − y_y)√Y] = Δ(J∖xy) + (y_x + y_y)Δ(J∖y)`.
4. `(y_x + y_y)Δ(J) = Δ(J∖x) + Δ(J∖y)`. Substitute. ∎

This is the Desnanot–Jacobi (Lewis Carroll) condensation of the Gram determinant, i.e. the square root of the three-term identity of §24.
One level up it reads `H(J)Δ(J∖xy) = h(J)h(J∖xy) + h(J∖x)h(J∖y)` for eleven points, with `σ₅ = V·H²` (checked exactly). So the committee
sum for `N` points is assembled, determinant by determinant, from **facet roots** of subsets.

**Near-square.** Take `x, y` to be the two points `p₀, z₀` of a cherry `u₀`. The two factors of the second product differ only by `δ₀·Δ(J)`,
so `Δ(J∖p₀)Δ(J∖z₀) = Δ(J∖z₀)² + δ₀·Δ(J)·Δ(J∖z₀)`. The square has no odd half, so

`Od h = Od[Δ(J)·(Δ(J∖u₀) + δ₀Δ(J∖z₀))]`.

In words: the nine-point area is the nine-point facet root times the seven-point root of `J` with `u₀` closed, which is one fold up, plus a
self-area of the twins.

**Theorem 27.8 (recursive floor).**
- Let `e_R` be the least energy left by a **two-step cherry deletion**: a cherry `u` of `J`, then a cherry of `J∖u`.
- Every area term is `≥ e_R`, so `ord σ₅ ≥ e_R ≥ e_C`.
- The terms at `e_R` are exactly the two-step deletions there, so `ord σ₅ = e_R` iff their number `N_R` is odd.

*Proof.* Lemma 27.3 is unchanged. In Lemma 27.4 every closed set `D` can be chosen as a two-step deletion: two cherries of `J` when `v, w`
lie apart, and a cherry of `J∖P′` inside `ball(v)∖P′` otherwise. Equality again forces E1 or E2. ∎

`e_R > e_C` occurs exactly when the cheapest closed committees are twins one fold up, across the cherry that closing `u` creates. Their sum
is then a finite difference and sits higher. This is the case in 8 of 800 samples, all with `n₀ = 2` and `e_R − e_C ≤ W − 1`.

**Excess adds `[P]`.**
- Put `P₁ = ord Δ(J) + ord Δ(J∖u)` and `P₂ = ord Δ(J∖p) + ord Δ(J∖z)`. If `P₁ < P₂`, then `ord σ₅(J) = ord σ₇(J) + ord σ₅(J∖u) − e(J∖u)`.
- So with `u` a top cherry, the order is the cheapest two-step deletion through `u`, plus the tie value of the nine-point facet root, plus the
  tie value of the seven-point configuration `J∖u` (Theorem U).
- Some pair separates (`P₁ ≠ P₂`) in 799 of 800 samples `[T]`.

**Spectator ties `[P]`.** Suppose the two-step deletions at `e_R` are `u₀ ∪ w₁` and `u₀ ∪ w₂`, with `u₀` the unique top cherry. Then:
- `J∖u₀` has a seven-point tie crossing at `a`, and `s₀ > a`.
- When that tie is odd-decided (T2, T3, or T1 at a midpoint), `ord σ₅ ≤ e_R + 2^{a+1} − 1 ≤ e_R + W − 1`.
  - Proof: in the frame of `w₁`, the even half of `Δ(J)` is exact (Theorem A at nine points), and the odd half of `Δ(J∖u₀)` is exact at
    `2^{a+1} − 1` (§26).
  - The cross term and the `δ₀` correction sit higher, because `2^{s₀} > 2^{a+1} − 1`.
- The even-decided case holds except for one angle coincidence, which is never observed and is not yet excluded by proof.

**Condensation for every `N` `[P]`.** Let `G_k(S)` be the `k × k` Gram (Hankel) determinant of the `√`-measure on `S`, so that `σ₅ = V·G_k²`
for `N = 2k + 5` (with `G₁ = Δ`, `G₂ = h`). The Desnanot–Jacobi identity for Hankel determinants gives

> `G_k(J)·G_{k−2}(J∖xy) = G_{k−1}(J)·G_{k−1}(J∖xy) + G_{k−1}(J∖x)·G_{k−1}(J∖y)`,

which is §24's three-term identity square-rooted. It was checked exactly at `N = 9` and `N = 11`. Unrolled along a chain `J₀ = J`,
`J_{i+1} = J_i` minus a top cherry, and assuming the product term wins at every level, it gives

`ord σ₅ = e(J_k) + Σ_{i<k} g(J_i)`.

So the floor is the iterated cherry deletion, and the excess is the sum of the facet tie values `g` over the levels.
- `[T]` At nine points this is exact on all 119 sets where the product term provably wins.
- `[T]` At eleven points `ord σ₅ ≥` the three-step deletion floor holds on 190 of 190 sets, with equality whenever the count is odd.
- At seventeen points the level sum overshoots (57 against the true excess 24). There the near-square term wins, and it counts each digit of
  the cube only once.
- The one nine-point set with no separating pair, `(0, 2, 11, 22, 24, 32, 50, 54, 56)`, is a Klein square. Its `h` is odd-decided while every
  facet root involved is even-decided, so no pair can separate.

**Facet law in tensor form `[C]`.** Let `κ_c` be the largest cherry `κ` of `S`, and `U` the union of the cherries attaining it, an even
set. The conjecture is

`g(S) := ord Δ(S) + κ_c ≤ w(U) − 1`.

What is proved for every `N`:
- `g = 0` for an odd number of top cherries (Theorem A).
- A **certificate lemma**: in any frame, an odd count of minimal odd (or even) jet halves bounds `ord Δ`.
- `g ≤ 2^{a+1} − 1` for a two-cherry tie whenever no other jet's odd half reaches the pair-lemma level.

`[T]` It holds on every two-cherry tie at `N = 9` to `17` (733 sets) and on planted cherry cubes at `N = 15, 17`. The odd certificate is
cancelled in 36 of the 717 two-cherry ties at `N = 9`–`13`: in 35 by a third cherry whose odd half lands on the same level, and in one by a
secondary quad. In each of these cases the even half then decides, below `2^{a+1} − 1`.

### 27.5c The characteristic-2 circle and the variation of angle functions `[P]` / `[T]`

**The circle `[P]`.** Put `θ = x/(1 + x)`, so `θ² + θ = 1/T`. Then `F₂((π)) = F₂((T))(θ)` is an Artin–Schreier quadratic extension, the
characteristic-2 analogue of `ℂ = ℝ(i)`, with conjugation `θ ↦ θ + 1`, i.e. `x ↦ 1/x`.
- *Points.* `x^{−m} = C_m + θ·D_m`, so `C` is the real part and `D` the imaginary part.
- *The circle.* The norm is `C² + CD + D²/T = 1`.
- *Rotation* is multiplication: `(C, D)·(c, δ) = (Cc + Dδ/T, cD + δ(C + D))`.
- *Doubling.* The doubled point has real part `y = C(2P) = C² + D²/T`; this is Theorem 18.1(1).
- *Tangent.* With `τ = D/C`:
  - `τ(h) + τ(h′) = D_{h−h′}/(C_hC_{h′})`;
  - `τ(j + l) = (τ_j + τ_l + τ_jτ_l)/(1 + τ_jτ_l/T)`.
- *The only derivative* is `∂ = z·d/dz`. It fixes `C` and `D` and kills every function of the doubled angle.

**Node form `[P]`.** For any function `F` of the class, `S[F] := Σ_j λ_jF_j = Σ_v ΔF_v·Λ(R_v)`. The node weights `Λ(R_v)` are shared by
all `F`, and at every node the sine moment is the cosine moment times the half-sum tangent: `ΔD_v = ΔC_v·τ(h_v)`.

**Mean value lemma `[P]`.** A node is a chord with midpoint `h` and half-width `d`. For `F` in the ideal `(C − 1, D, D²/T)`:

`ΔF_v = ΔC_v·g_v`, with `g_v = ∂F(h)/C_h + O(D_d)`.

**Variation lemma `[P]`.**
- `∂F/C` is a function of the doubled angle, so it varies at most as much as the tangent: `ord(G(h) − G(h′)) ≥ 2^{v₂(h−h′)}`. The
  inequality is strict for `Dε²`, `D³/T` and `D(1 + y)/y` (`ε = C − 1`).
- Hence `ord(g_v − g_{v′}) ≥ ord(τ_v − τ_{v′})` for node pairs whose midpoints are no closer than the chords are wide. This always holds
  for equal-depth or nested nodes.
- The termwise statement for arbitrary node pairs is **false** `[X]` (3,415 of 7,168 pairs). It is not needed, because below the trivial
  floor only equal-depth nodes cancel.

**Pair-tie theorem `[P]`.** Suppose the nodes below `min(ord A, ord B)` form disjoint equal-depth pairs. Then:
- every angle-function sum `S[F]` stays at or above that level;
- the three functions above (`Dε²`, `D³/T`, `D(1 + y)/y`) stay one higher.

With the exact decomposition of the second-order fold condition, this gives the second-order fold step K1 and its first tail term under the
same hypothesis.

**Cluster law `[P]`.** `Λ(R_v)` has leading term `binom(|L_v| + |R_v| − 2, |R_v| − 1)·T^{−(|R_v|−1)2^k}`. So its order is `−E_out − (|R_v| − 1)·2^k`
exactly when that binomial is odd (Lucas). When it is even, the next digit is set by the deepest outside level with an odd count, by one
more term of the screened-charge expansion. Checked 1,794 of 1,794.

The pairing hypothesis holds on 1,429 of 1,430 census sets. The exception is a four-cherry cube, `{9, 10, 11, 12, 13, 15, 25, 27, 29, 30, 31}`.
There the half-sums form an affine `F₂`-plane, so the first surviving order should be a Reed–Muller (Möbius) count, as in §16.

### 27.5d Independent ties add: the tensor law, and the failure of `W − 1` at seventeen points `[P]` / `[T]` / `[X]`

**The Klein cross-ratio `[P]`.** Take two separated complete quads (crossings `a₁, a₂`) and the cross-ratio `χ` of their four cherries. Then
`ord(1 + χ) ≥ 2^{a₁+1} + 2^{a₂+1}`.

*Proof.*
1. The chord law splits `χ` exactly into a half-sum cube cross-ratio and a half-difference one. The latter is a `2^{κ+1}`-th Frobenius power.
2. For a cube cross-ratio with step valuations `α_i < β_i`, write `1 + CR = N₂/(H(ZU₁)H(ZU₂))`, where `H` is the fourfold product over the
   long steps.
3. Grouping the sixteen terms of `N₂` by the elementary symmetric functions of the long steps puts every group at order
   `≥ 2^{α₁+1} + 2^{α₂+1}`.

This completes the Klein product law of §27.5 at every depth: the Klein sum has order exactly `e + ord s₁ + ord s₂`.

**The tensor-tie law `[P]` (separated quads).** Let a minimal face be made of `k` independent binary choices, each choosing one cherry from
one of `k` quads. The committee ratios are then multiplicative, `V(c)/V(0) = ∏ r_i^{c_i}·∏ χ_{ij}^{c_ic_j}`, with no triple terms. Let
`ε_i` and `o_i = 2^{a_i+1} − 1` be the even and odd digits of the factors.
- *(Excess adds.)* `ord(face) = e + Σ_i min(ε_i, o_i)`.
- *(Parity.)* The face is odd-led iff `#{i : o_i < ε_i}` is odd.
- *(First odd digit.)* It is `e + Σ ε_i + min_{|I| odd} Σ_{i∈I}(o_i − ε_i)`, present iff the minimum is attained an odd number of times.

In binary, generic faces (`ε_i = 2^{a_i}`) give the sum of the crossing digits, plus a run of ones under the smallest. This is the fold
agent's "excess adds" (§27.5b) in its general form.

**`[X]` The cherry-floor law with `W − 1` fails at `N = 17`.**
- `J = {0, 2, 4, …, 30} ∪ {1}` is two double quads plus a single, with `e_C = ẽ = 44`, `n₀ = 16` and `W = 24`.
- Its face is a tensor of crossing digits `(3, 2, 3, 2)`, so the excess is `2^4 + 2^3 = 24`. Indeed `ord σ₅ = 68 = e_C + W`, one above the
  bound. This was confirmed on two independent engines and on 20 fillings.
- The upper half `[T]` of §24 is therefore refuted from seventeen points on. It held on every sample with `N ≤ 13`.
- Independent ties add their crossing digits, so with enough of them the excess passes any single crossing pattern.

**`[C]` Candidate repair.** Replace `W` by `W_even`, the largest code weight of an even sub-configuration: independent quads should add
their crossing patterns inside the code weight of their union. In the example `W_even = w(the sixteen even classes) = 30`, and
`68 ≤ 44 + 30 − 1`. This is being tested.

### 27.5e The dilation theorem: one fold doubles the skeleton `[P]` (five and seven points; every odd `N` for facet sums)

**Theorem 27.10.** Let `N ∈ {5, 7}`, let `J` be `N` distinct classes, and let `skeleton(J) = ord σ_{N−2}(J) − e_min(J)`, the facet sum of
Lemma 27.7. Then

> `skeleton(2J) = 2·skeleton(J) + (skeleton(J) mod 2)`.

One fold doubles the skeleton, and adds one exactly when the sine half decides. This is framework §158, claim 3, which was `[T]` on 715
orbits there. The proof does not use `W`, so it is untouched by the seventeen-point failure.

*Picture.* Write the facet root as `Δ = A + uB`, with `u = 1/t`, `A` the cosine (parent) part and `B` the sine part. The fold is the
semilinear Frobenius `φ(A + uB) = A² + uB²`. Its two halves have `t`-orders of opposite parity (`4·ord A` against `4·ord B − 1`), so they
cannot cancel: this is the butterfly. What remains is a tail, and the tail is made of tangents.

*Proof outline.*
1. **Exact one-fold expansion.** `Δ(2J) = φ(Δ(J)) + Σ_{m≥1}[u^{2m}(A_m + B_{m−1})² + u^{2m+1}B_m²]`. Here `A_m, B_m` are jet sums weighted by
   `h_m` of the chord tangents, and a chord tangent is `ρ_{jl} = D_{j+l}/C_{j+l}`.
   - This comes from `√y_{2j} = y_j + uD_j²` and expanding `∏(1 + uρ)^{−1}`.
   - The first tail coefficient is exactly `B²`.
2. **The tail is tangents.** The tangent addition law turns `h_m(τ(j + l))` into monomials `τ_j^pτ_l^qT^{−n}` of weight `≥ 1`.
   - The `τ_l` factors are plain sums.
   - The `τ_j` factors are jet sums `S[Cτ^P]`, which gain `P − 1` orders, or `P` when `A` decides (the graded floor).
   - So the `m`-th tail term gains about `m`, while the fold needs only about `m/2`.
   - The one delicate term is `A₁ + B` when `B` decides. It is exactly `Σ_{j<l}(λ_jD_l + λ_lD_j)·(1 + C_{j+l})/C_{j+l}`, and this reduces to sums
     of angle functions (§27.5c).
3. **Angle-function sums do not cancel further than the tangent.**
   - Every jet sum is a node sum `Σ_v ΔF_v·Λ(R_v)`, and the node weights obey the **cluster law**: the leading order of `Λ(R_v)` is decided
     by the Lucas parity of `binom(|L_v| + |R_v| − 2, |R_v| − 1)`, and when that parity is even, by the deepest outside level with an odd
     count.
   - Across the cancelling (low) nodes, an angle function moves by its value at a base node, times `A`, plus differences no smaller than
     the tangent's (the mean value and variation lemmas). Its Möbius coefficients on a cube of half-sums are never smaller than the
     tangent's, because `popcount(m) ≤ ⌈m/2⌉`.
   - The identity `B − τ₀A = Σ(τ differences)·(block sums)` then forbids any extra cancellation (the star lemma).
4. **The low nodes at five and seven points.**
   - At `N = 5` the cluster law leaves only a pair.
   - At `N = 7` §26 gives them: the tied pair, plus one satellite cherry in a single exceptional family.
   - In both cases the star hypotheses hold. ∎

Numerically, `ord_t Δ` dilates on 600 sets with `N = 5, 7`, on 1,500 deep tries, and on 400 tie-prone sets. The harness re-checks the
skeleton law directly from `σ_{N−2}`.

**Theorem 27.11 (dilation of facet sums at every odd `N`, under one tangent condition) `[P]`.** (The condition is proved below, so the
theorem is unconditional.)
- *Setting.* Let `L` be the nodes whose jets lie below `mn = min(ord A, ord B)`.
- *Condition (OC\*).* `L` is empty, or the 2-adic tree of `L`'s half-sums admits a choice of bases such that:
  - (i) the lowest tangent moment `2^k + ord M_child` is attained an odd number of times;
  - (ii) it lies below the root term;
  - (iii) the two bases at each node are no closer than their chords are wide.
- *Conclusion.* `skeleton(2J) = 2·skeleton(J) + (skeleton(J) mod 2)` for the facet sum `σ_{N−2}(J)`.

*Proof.*
1. Telescoping `τ` over `L` gives the exact identity `B − τ_x·A = Σ_nodes (τ_{b′} − τ_b)·M_child + (higher terms)`. A tangent difference is
   exactly `D_{h−h′}`, so each tangent moment has leading coefficient 1.
2. An odd lowest moment cannot hide below `mn`. So every block varies no faster than the tangent.
3. The same telescoping with an arbitrary angle function's node slope bounds every angle-function sum. This is all the fold needs
   (§27.5e above).
4. The root is a pure-sine chord, and it sits at least half a cherry chord above every cherry jet. ∎

`[T]` On 1,500 sets with `N = 5` to `13`, (OC\*) held on all 569 that have low nodes, and the facet sums dilated on all of them. What is
left is to exclude an even coincidence of tangent moments. The only risky shape is a 2-cube of tied cherries with a deep odd outside level,
which has never been observed.

**Progress on (OC\*).**
- **Pair-sum law, both branches `[P]`.** Take two cherries tied at the floor, with crossing bit `a`, and not at the depth edge. Let `c` be the
  parity of 1 + the inside points + the points at depth `a − 1`. Then:
  - if `c = 1`, the pair cancels by exactly `2^{a−1}`;
  - if `c = 0` and some outside level below `a − 1` holds an odd count, it cancels by exactly `2^a − 2^{e*}` (a run of ones from digit `e*`
    to `a − 1`), where `e*` is the deepest such level;
  - otherwise it cancels by at least `2^a`.

  The key is the product-to-sum identity `T·C_mC_l = D_{m+l+1} + D_{m−l}`. With it, every term of the bracket is congruent to the same
  cosine, so the bracket is (number of terms) × that cosine.
- **Base-choice lemma `[P]`.** (OC\*)(i) can fail only if every node at the global minimum is *balanced* (its two blocks have equal
  order) and their number is even.
- **Local parity rules `[P]`.** A cherry's jet has the parity of the opposite half-ball as its digit at the parent's bit. Two balanced
  siblings then either drag their parent into the tie (a count of three) or leave it unbalanced (a free flip). So an even count never
  survives locally.
- **(OC\*) proved `[P]`** for low sets of at most three cherries and for the balanced four-cherry shape `((xx)(xx))`. This assumes the low
  nodes are cherries, no depth edge, and a non-degenerate root, all of which held in every sample.
- **Global parity: the gain is a carry `[P]`** (with the block gain law C1 below, now proved).
  - *Picture.* Read the parities of the nested balls around a balanced node at bit `k`, from level `k − 1` downward. If the first even ball
    sits at level `e₀`, the gain is `2^k − 2^{e₀}`: a run of ones on digits `e₀, …, k − 1`, i.e. a carry chain.
  - *The tie climbs.* The tie of a balanced node passes through its odd balls and lands at the first even ball, where its parent in the tie
    set sits.
  - *The tie set has odd size.* Two carries reaching the same even ball from the two sides merge there. A carry cannot arrive from one side
    only (an energy-exclusion inequality). So the set of balanced nodes at the minimum is a full binary tree, and its size `2·leaves − 1` is
    odd.
  - *The three assumptions follow.* A domination lemma (from the cluster law), a depth-edge bound, and the root bound
    `b_root ≥ 2 − N` against the cherry jets give that low nodes are cherries, that there is no depth edge, and that the root never sits at
    the minimum.
  - *Consequence.* (OC\*) holds at every odd `N`, and with it Theorem 27.11: **`skeleton(2J) = 2·skeleton(J) + (skeleton(J) mod 2)` for
    facet sums at every odd `N`**.
- **The block gain law C1 `[P]`** (harness `experiments/o026qi_dilation_every_odd_n.py`, claims 1–3).
  - *Statement.* Let `ξ` be a balanced node of the low trie at bit `k ≥ 1`, with child blocks `X₀, X₁` of common order `m < W₀`, where `W₀`
    is the least option `2^k + ord σ(X_i)` of the trie. Then for any cherries `w_i ∈ X_i`,
    `σ(X₁)/σ(X₀) ≡ unit(a_{w₁}/a_{w₀}) (mod T^{2^k})`, and the gain is `2^k − 2^{e₀(ξ)}` whenever that stays below `W₀`. A block behaves
    like any one of its cherries, to `2^k` digits.
  - *Picture.* To `2^k` digits a cherry only sees which balls around `ξ` are odd. Inside a block the cancellations below `ξ` either carry at
    levels `> k`, which leaves the unit untouched to `2^k` digits, or carry at level exactly `k`, one on each side, and those two cancel each
    other. A carry *through* `ξ` (level `< k`) would put an option below the minimum. So the block keeps the unit of its terminal cherry.
  - *Lemma 1 (pair units).* For low cherries `u, v` whose lca has bit `k`,
    `unit(a_v/a_u) ≡ 1 + c·P_k + Σ_{e ≤ k−2, n_e odd} ℓ_e (mod T^{2^k})`. Here `P_k = D_{2^{k−1}}C_{2^{k−1}}`,
    `c ≡ 1 + |B^{(k−1)}|`, `n_e` is the number of points at level `e` from `z_v`, and `ℓ_e` has order `2^k − 2^e`.
    - Every factor of `a_v/a_u` is `1 +` a correction of order `≥ 2^{k−1}`, so products of corrections drop out mod `T^{2^k}`.
    - Each point of the ball and each point at level `k − 1` contributes the same cosine `P_k`, by the rotation law
      `C_{n+g} = C_nC_g + D_nD_g/T` and `C_{2^j o} ≡ C_{2^j} (mod T^{2^j})`. So `P_k` appears `1 + |B^{(k−1)}|` times.
    - The points at one level `e ≤ k − 2` all give the same `ℓ_e`.
    - The lowest surviving term is at the first even ball, so `ord(unit − 1) = 2^k − 2^{e₀}`. **This is the carry chain.**
  - *Lemma 2 (residues).* Mod `2^{k+1}`, the energies of the cherries in a ball agree up to `|H_{1−i}|·2^k` and a fill bit. The gain of a
    node inside the ball reduces to `0`, `2^k` or `−2^{e₀}`. The last case forces `|B_ξ|` odd and `e₀(κ) = e₀(ξ)`.
  - *Proof,* by induction on height among balanced nodes below `W₀`.
    1. Descend from each `X_i` to a terminal cherry, going down the cheaper side at unbalanced nodes and into `S₀` at cancellations.
    2. Two nested low carries on one descent would give an option `≤ m < W₀`, which is impossible.
    3. By Lemma 2, a carry through `ξ` on both sides would force `|B_ξ|` even and odd at once. Carries at level exactly `k` come in matched
       pairs, one on each side.
    4. A filling cherry on one side forces a single cherry on the other.
    5. Hanging blocks sit at least `2^k` above the descent.
    6. The descent factors have unit `≡ 1` (carries above `k`) or matched units `≡ C_{2^k}` (the pair at level `k`, adjacent or not).
    7. Dividing the two normal forms leaves `unit(a_{w₁}/a_{w₀})`, and Lemma 1 gives the gain. ∎
  - The only use of `W₀` is as a lower bound on options and as a truncation. So C1 covers every balanced node used by the Z-tree theorem.
    At the `2^k` scale a mixed merge (children at different bits) behaves like an equal one.
  - `[T]` Each step is asserted node by node on the step checker's census: 26,530 pair units, 3,827 balanced nodes, 1,077 matched carry
    pairs, and 40 mixed-level merges. The harness re-asserts Lemma 1, C1, the Z-tree, (OC\*) and the dilation law for `N = 5` to `21`. Its
    named sets include the `W_even` family, the 4-cube and two 3-cubes at `N = 17`–`19`, which have tie sets of size 7.
  - `[X]` correction to the harness: the first banked version of the node form took each subtree's minimum as its representative. That
    does not telescope consistently, so its node sum was not exactly `Σλ_jC_j`. Every order it asserted was unaffected: on 200 audited
    sets the deciding half, `mn` and the low set always agreed, and only the non-deciding half's order differed, in 4 sets. The harness now
    takes the representative of the bit-0 child, and claim 0 asserts the telescoping exactly.
- **Theorem 27.11, unconditional `[P]`.** For every odd `N` and every `N` distinct classes,
  **`ord_t Δ(2J) = 2·ord_t Δ(J) + (ord_t Δ(J) mod 2)`**, that is, `skeleton(2J) = 2·skeleton(J) + (skeleton(J) mod 2)` for the facet
  sum `σ_{N−2}`.
  - *Reading.* One fold doubles the facet root's skeleton digit by digit and adds the sine bit. The ties that could break the doubling form
    a carry tree of odd size, so they never cancel completely.
  - *Not covered.* This is the depth half of the fold induction for **facet** sums. It does not give the uniform law for `σ₅` at `N ≥ 9`
    (§27.5f) or the eight-facet conditions (§27.6).
  - *Unexercised case.* Mixed adjacency inside a matched pair is covered by the proof but was never observed (0 of 1,077). Tie sets of size
    5 were not produced.

**The square law of the fold `[P]`** (harness `experiments/o026qi_dilation_every_odd_n.py`, claim 9). Let
`G_k(J) = Σ_{|S|=k} W_S·Π_{j∈S}(1 + uτ_j)` be the Gram minor of the square-root measure, with `W_S = V(S)²·Π_{j∈S} λ_jC_j`. So `G_1 = Δ`, and
at `N = 2k + 5` we have `σ₅ = V·G_k²` (§27.5b). Put `ω = u + √u`, so that `ω² = u² + u`.

> `G_k(2J) = Φ_k(J)²`,  `Φ_k(J) = Σ_{|S|=k} W_S·Π_{j∈S}(1 + ωτ_j)·Π_{j∈S, l∉S}(1 + uτ_{j+l})^{−1}`.

- *Proof.* There are two identities.
  - `√y_{2j} = y_j + uD_j² = C_j² + (u² + u)D_j² = (C_j + ωD_j)²`.
  - `y_{2a} + y_{2b} = D_{a−b}²·y_{a+b} = (D_{a−b}·√y_{a+b})²`, since `y_m = C_m²(1 + uτ_m)²`.

  So every factor of the committee sum at `2J` is a square, and characteristic 2 lets the sum of squares be the square of the sum. The
  chords inside `S` cancel between `V(S)²` and the `λ`'s, so only the **boundary chords** `S → J∖S` remain. ∎
- *Picture.* One fold turns each boundary chord's cosine `C_{j+l}` into its full root `√y_{j+l}`, shifts the sine parameter `u` by half a digit
  to `u + √u`, and squares.
- *Reading.* `ord_t G_k(2J) = 2·ord_t Φ_k(J)`. So the dilation law is the statement `ord_t Φ_k(J) = L + (L mod 2)/2`, with
  `L = ord_t G_k(J)`.
  - **(E)** If `L` is even, the integer part of `Φ` must lead at `L`. The half part, which carries an odd power of `√u`, sits at `L + 1/2` or
    above automatically.
  - **(O)** If `L` is odd, the `u`-part must cancel, and then `√u·X₁` leads at `L + 1/2`. The cancelling coefficient is
    `Σ_S W_S(e₁(S) + β(S) + e₂(S))`, where `β(S)` is the sum of the boundary tangents. At `k = 1` it is the term `B + A₁` of Theorem 27.10.
  - An `n`-sine leader `uⁿX_n` folds to `(u² + u)ⁿX_n²`, which already has the law's order. So no "one-sine rule" is needed.
- *The law for `σ₅` at `N ≥ 9`.* `[T]`
  - It held on 168 sets with `N = 9, 11, 13`.
  - (E) held in 26 of 26 cases and (O) in 4 of 4. The 4 include both odd `σ₅` skeletons seen: `{−30,−21,−16,−6,3,10,12,17,25}` and
    `{1,8,9,12,13,16,17,20,24,25,28}`.
  - `Φ` satisfies the condensation identity exactly, being the Frobenius root of the identity at `2J`.
- **The parity rule, and an induction on `k` `[P]` / `[C]`.** Put `θ(K) = ord_t Φ_k(K) − ord_t G_k(K)`.

  > **R(k):** `θ(K) = [|K| odd]·(L mod 2)/2`.

  Odd sets dilate exactly: one fold doubles the order and adds the sine bit. Even sets dilate flat: one fold doubles the order and the sine
  bit is lost.
  - `[T]` R(k) held in every case tested for `k = 1, 2, 3` and `|K| = 5` to `11`. In the 50+ cases with odd `L`, every even set had `θ = 0` and
    every odd set had `θ = 1/2`.
  - *Twist identity `[P]`, every `N`.* `B + A₁ = (N + 1)·B + R`, where `R = Σ_{j<l}(λ_jD_l + λ_lD_j)(1 + C_{j+l})/C_{j+l}` and each term
    of `R` carries a factor `C − 1` of positive order. Proof: the addition law `C_jD_{j+l} = D_l + C_{j+l}D_j` and `Σλ = 0`.
    - So a point's own sine and its `N − 1` boundary twists give `N` copies of `B`, and `N + 1` copies in all.
    - For odd `N` these cancel and the `√u` half leads. For even `N` one copy survives and the order stays flat.
    - This is the only place in the proof of Theorem 27.11 where the parity of `N` decides exact against flat.
  - *Flat law for even sets `[P]`.* `ord_t Φ₁(K) = ord_t Δ(K)` for `|K|` even. (OC\*) at even `N` is proved by the bit-0 lemma below.
    - Every other step of Theorem 27.11 is parity-free. That includes the root bound, whose class-size argument works for `N ≥ 6`.
    - The one exception is the Z-tree: at even `N` a carry can reach bit 0, and the tie tree can top out at a bit-0 merge of pure-sine
      chords. Lemma 1 and C1 are stated for `k ≥ 1`, so this case is open.
    - `[T]` The flat law held on 60 of 60 eight-point sets. (OC\*) held on 8 of 8 even sets, with `|Z|` odd, including 2 whose tie tree
      has a bit-0 node.
    - **Bit-0 lemma `[P]`.** At odd `N` a carry stops above bit 0. At even `N` both parity classes `E` and `O` are non-empty, so the bit-0
      node is the root of the trie, and when it ties it is the top of the Z-tree. Four facts are needed at bit 0, and C1 at bit 0 is never
      used:
      - the residue law, with the parity class in place of the ball: `ε_u ≡ |other class| + [d_u = 1] (mod 2)`;
      - the exclusion of nested low carries, by the same computation with `R = 0`;
      - the Z-even condition, automatic since `|B^{(0)}| = N` is even, and likewise the lca lemma;
      - the parity formula, which gives `f_E = f_O` since `|E| ≡ |O|`, so each class carries one Z-child.

      Hence `|Z|` is odd and (OC\*) holds at even `N`. `[T]` (OC\*) held in 97 of 97 cases and Z-even in 103 of 103. There were 81 cases with
      `|Z| = 1`, 13 with `|Z| = 1` and a bit-0 top, and 3 with `|Z| = 3` and a bit-0 top.
  - *Newton identity `[P]`.* `Δ(J∖p) + Δ(J∖z) = (y_p + y_z)·Δ(J)`, because the facet root is the divided difference of `√y`. So in
    condensation at a cherry `{p, z}`, the second product is `Δ(J∖z)² + (y_p + y_z)·Δ(J)·Δ(J∖z)`.
  - *Induction `[P]`, conditional.* Suppose `R(k − 1)` and `R(k − 2)` hold on the subsets of `K`, and `K` has a **clean pair** `xy`. Then `R(k)`
    holds at `K`, for either parity of `|K|`. A pair is clean when one condensation product leads strictly (by `≥ 1`, or by `≥ 2` if the
    `θ`-sum of its factors is 1), and that product's `θ` minus `θ(K∖xy)` is what R(k) predicts.
    - *Proof.* Condensation of `Φ` is exact. The leading product sits at `ℓ + θ(lead)`, and the other strictly above it, since `θ ≥ 0`.
      Dividing by `Φ_{k−2}(K∖xy)`, whose order `R(k − 2)` gives exactly, yields `θ(K) = θ(lead) − θ(K∖xy)`. ∎
    - The weak bound `θ ≥ 0` is not inductive by itself. The denominator needs the exact order, so the two-sided rule (exact for odd,
      flat for even) is what carries.
  - *Base cases.* `k = 0` is trivial. `k = 1` on odd sets is Theorem 27.11. `k = 1` on even sets is the flat law.
  - **Theorem 27.15 (dilation of `σ₅`, conditional) `[P]`.** Let `N` be odd and `k = (N − 5)/2`. Assume that at every level `j ≤ k`, every set
    has a clean pair (condition (C-a)). Then `R(j)` holds at every level, so `σ₅ = V·G_k²` dilates:
    `skeleton(2J) = 2·skeleton(J) + (skeleton(J) mod 2)`. Every other input is proved: the square law, `R(1)` for both parities
    (Theorem 27.11 and the flat law), the condensation identity and the induction step.
  - **The one open input, (C-a).** `[T]` A clean pair existed in 60 of 60 sets (`N = 8` to `11`, `k = 2, 3`). Some cherry was clean in all
      60, and the highest-energy cherry in 59 of 60. A floor-level inequality `[P]` makes the top cherry's first product lead whenever no new
      cherry appears in `J∖z`.
      - `[P]` If the top cherry is tied (two cherries of equal top energy), its two products meet exactly at the floor `−4ε + 4c`. Only
        skeleton digits break the tie: removing one point flips the parities of the balls below its level, and removing two does not.
        This is the one horizon case where the top cherry fails; the next cherry is clean there.
      - `[P]` If removing `z` creates a new cherry `{p, w}`, that cherry has energy `ε_u − 2^{d−1} − 2^{d′−1}`, and the second product can lead.
        At `k = 2` and odd `N` a leading second product is admissible, since its order is even.
      - Candidate rule `[C]`: take the top cherry, unless its products tie; otherwise take the next cherry whose products do not tie and
        carry R. `[T]` With a unique top, the top cherry was clean in 22 of 22 sets. With a tied top it was clean in 17 of 18, and some
        cherry was clean in 18 of 18.

**Nine points `[P]`, under checkable conditions.**
- Take a cherry `u₀ = {p₀, z₀}`. The near-square form writes `h = Δ(J)Δ(J∖u₀) + Δ(K)² + δ₀Δ(J)Δ(K)`, with `K = J∖z₀`.
- Its fold is `φ(h) + (u² + u⁴)X² + R`, where `X` is the **sine area**: `h` with every cosine part replaced by its sine part.
- *Sine-area lemma.* The sine area lies strictly above `φ(h)` when one piece dominates and is not a product of two sine-decided facets. The
  reason is that each sine factor sits half an order above its facet, and a whole order above when that facet is cosine-decided.
- *Conclusion.* `ord σ₅(2J) = 2·ord σ₅(J) + (ord_t h mod 2)`, provided that:
  - (OC\*) holds for `J`;
  - the sine-area condition holds;
  - the eight-point facet tail stays one order above.
- `[T]` Some cherry and orientation meets all three conditions in 300 of 300 sets, and the cheapest cherry does so in 297. The eight-point
  facets have no dilation law of their own, so these conditions are statements about eight-point facets that remain to be proved.

**Theorem 27.12 (cube ties of facet roots, every `N`) `[P]`.**

*Setting.* `S` contains a cube `U = {c + Σ_{i≤m} ε_iδ_i}` with `v₂δ_i = d_i`, `1 ≤ d₁ < … < d_m`. Every other point lies outside `U`'s ball,
and the max-`κ` cherries are exactly the `2^{m−1}` cherries along `δ_m`.

*Conclusion.* Barring two rare coincidences (below),
- `g(S) = Σ_{i<m} 2^{d_i}` when no outside point sits at the midpoint depth `d₁ − 1`;
- `Σ_{i<m} 2^{d_i} < g(S) ≤ Σ_{i<m} 2^{d_i} + 2^{d₁} − 1` when an odd number of outside points sit there;
- in both cases `g(S) < w(U) − 1`.

*Picture.*
- A cherry jet factors as a half-difference size, times the square root of the point at the half-sum, times a residue:
  `√(y_z + y_p) = D_{(z−p)/2}·√y_{(z+p)/2}`.
- By the product law `√y_a√y_b = y_{(a+b)/2} + t·D_{a−b}/T`, one cube direction moves the even half by half a step (`2^{d_i}`) and the odd
  half by a full step (`2^{d_i+1} − 1`). Two directions cross only through `D_{δ_i}D_{δ_j}`, a product, so their costs add.
- The flip of a direction pairs the cube's inside points with their mirror images, so a cube has no midpoints of its own. Only outside
  points, which act as poles, can create one, and only in the first direction.

*Proof.*
1. **Direction orders.** These are exact. The angle factor's even and odd deviations are exactly `2^{d_i}` and `2^{d_i+1} − 1`. The
   residue ratio, paired by the flip, deviates only above `2^{d_i}`, except for outside points at depth `d₁ − 1`, whose leading
   coefficients add up to their count mod 2.
2. **Cross terms.** `ord(M_{ij} − 1) ≥ 2^{d_i+1} + 2^{d_j}`, which exceeds `f_i + f_j`. It is assembled from three factors:
   - the angle factor contributes exactly `2^{d_i+1} + 2^{d_j+1} − 1`, from `D_{u+w} + D_{u−w} = D_uD_w`;
   - the cube factor contributes at least `2^{d_i+1} + 2^{d_j+1}`;
   - the outside factor contributes at least `2^{d_i+1} + 2^{d_j+1} − 2^{d₁+1}`, a second difference of `y` against poles.
   The same holds for three or more directions; written out for two, sketched beyond and checked on 40 four-cubes.
3. **Screening inside the cube.** A balanced cube node has the even binomial `binom(2n − 2, n − 1)` (Lucas, bit 0). One more term of the
   screened-charge expansion puts its jet at least `2^{d_m}` above the cherry floor, and `2^{d_m}` exceeds the tie sum.
4. **Satellites.** Jets outside `U`'s ball are even-led, so they cannot cancel an odd-led tie. ∎

*The two rare coincidences, never observed.*
- An outside jet combination landing exactly on both the even and the odd digit of the tie.
- A depth-0 root jet meeting an odd-led tie.

`[T]` 103 cubes for the direction orders and pairwise cross terms, 40 four-cubes for three-direction cross terms, and 115 cubes for the
screening.

**Theorem 27.13 (tied subsets of a cube, every `N`) `[P]`.**

*Setting.*
- The cherry bases span an affine cube with digits `d₁ < … < d_{m−1}`.
- The tied cherries sit at the positions of a subset `B` of the cube.
- Every other base carries a demoted cherry, whose partner sits shallower, so that no `κ` changes.
- Every other point lies outside the cube's ball.

*Conclusion.* The tie value is a **weighted code weight**:

> `g_B = min{ Σ_{i∈J} f_i : J ⊆ directions, #{ε ∈ B : ε ⊇ J} odd }`,

- with `f_i` the direction orders of Theorem 27.12;
- the minimum is attained once;
- `g_B ≤ w(U) − 1`;
- `g_B = 0` whenever `|B|` is odd.

*Proof.*
1. *Regularise.* Restore the demoted partners. The jet function is then that of the full cube, up to a factor of order `≥ 2^{d_{m−1}+1}`.
2. *Expand in Möbius coefficients.* The sum over `B` is `Σ_J ρ^J·#{ε ∈ B : ε ⊇ J}`, with `ρ_i` the one-step ratios of orders `f_i`. Distinct
   submasks give distinct values of `Σ f_i`, and the cross terms stay above by the cross-term bound of Theorem 27.12.
3. *Code weight.* `U = B ⊕ {0, 2^s}`, so `w(U) = w_B + 2^s` by sumset additivity. ∎

*In tree terms.*
- An odd/odd split pays its cascade at its own level.
- An even/even split pays nothing at its own level and passes the cost to its children.
- Twin children add their costs.

Twisted cubes (the same tree shape with independent steps on each branch) obey the same law: a twist moves a corner's cross-ratio only at
an order above the product. This is a sketch. Checks: 80 subsets of cubes and 110 twisted cubes, at `N = 9`–`11` and `17`–`18`.

**The double count at seventeen points, in digits `[D]`.**
- Along the top-cherry chain of `{0, 2, …, 30} ∪ {1}`, every level's tie is a subcube of one base cube. The level tie values are
  `15, 12, 11, 8, 7, 4`, summing to 57, which pays the digits 8, 4 and 2 three or four times each.
- The true excess, `24 = 16 + 8`, pays the digits `{3, 4}` once each.
- Condensation is inclusion–exclusion on excesses: `E_k(J) = E_{k−1}(J) + E_{k−1}(J∖u) − E_{k−2}(J∖u)` when the product term wins.
- When consecutive levels share digits, the product term pays a shared digit in both factors. The near-square term pays it once, so it
  wins, and the excess becomes the code weight of a single even set.
- This is the mechanism behind `W_even`. A cancellation lemma making it exact would prove the uniform law for `σ₅`.

### 27.5f The uniform law: one crossing digit per binary choice `[P]` / `[T]` / `[C]`

**Picture.** A committee slot that can hold any one of `2^j` equivalent cherries sits in a perfect binary tree of cherries, with levels
`d₁ < … < d_j` under the cherry depth `β`. Each level is one independent binary choice, and each contributes one crossing digit `2^{d_i}`
to the face's excess (the tensor law). The tree's own code weight is `2^β + Σ 2^{d_i}`, so it already contains all those digits. A second
slot's digits all lie below its own cherry digit, which is at most the deepest slot's. So they fit in the room left under `2^β`. `W` sees
only one quad, `2^β + 2^{d₁}`, and two slots with two levels each fill it exactly; that is the seventeen-point failure.

**Code weights `[P]`.**
- **Sumsets add.** `w(S₁ + ⋯ + S_k) = Σ w(S_i)` for even multisets counted mod 2, because the generating series factors.
- **Unions do not add.** If two separated sets have different weights, their union has the smaller one. (Example: `{0, 8, 16, 24}` has
  weight 24, `{2, 6, 34, 38}` has 36, and their union has 24.)
- **Perfect trees of cherries**, twists allowed, have `w = 2^β + Σ_i 2^{d_i}`.

**Tensor excess lemma `[P]`.** For a pure tensor face with generic factors, the excess is `Σ_v Σ_{a∈D_v} 2^a ≤ w(C_{v*}) − 1 ≤ W_even − 1`. Here
`C_{v*}` is the deepest slot's tree, and `W_even` is the largest code weight of an even sub-configuration.

**Code level `[P]`, when the complement of a cheapest closed committee is a union of cherries, for every `N`.**
- *Path lemma.* Along the path up from a chord's meeting node, its weight can only stay, drop to a minimum, or tie and add a crossing digit.
  A drop below the chord's own digit never recovers.
- *Exchange lemma.* At most two chords gain.
- *Conclusion.* `g ≤ e_C + w(A*) − 1 ≤ e_C + W_even − 1`, where `A*` is the deepest gaining chord together with the cherries that realise its
  gain. Complements with lone points are only tested beyond nine points.

**Where `W − 1` first fails `[T]`.**
- It holds on every try with node depths `≤ 5` at `N = 11` (21,631), `13` (81,756) and `15` (264,895). At `N = 17` with depths `≤ 4`, exactly
  two of 2,546 tries fail.
- `[P]` A pure two-slot face needs at least eight cherries plus a point to reach `W`, so `N ≥ 17` for faces of that kind.
- The second seventeen-point failure is `{0, 4, …, 28} ∪ {3, 7, …, 31} ∪ {1}`, with `ord σ₅ − e_C = 26 = W + 2` and `W_even = 29` (harness).

**`[C]` The uniform law.**

> `ord σ₅ ≤ ẽ + W_even − 1 ≤ e_C + W_even − 1`.

- `[T]` It held on about 2,900 adversarial configurations up to `N = 21`, with smallest slack 2: lone-point sweeps over cube templates,
  4-cubes, two 3-cubes, cubes with quads and cherries, and compact random tries. Over the same configurations the `W` law fails 462 times.
- At `N ≤ 9` the proved `W` law (Theorems U and 27.9) is the stronger one.
- The proofs use a smaller set than `W_even`: one chord plus a perfect tree of cherries. A sharper candidate is therefore
  `W ≤ W_cube ≤ W_even`.
- Not proved in general:
  - the `σ₅` level when odd-led factors (a lone point at a midpoint depth) leave the face. This is now proved in the basic model of two
    perfect trees and one lone point (Theorem 27.14 below);
  - faces built from lone-point swap pairs;
  - code-level complements with lone points.

**`W_even` is a tree recursion `[P]`.**
- Put `E_leaf = ∅`, and at a node splitting at bit `d`, `E_v = E_L ∪ E_R ∪ {2^d} ∪ {ω + 2^d : ω ∈ E_L ∩ E_R}`. Then `W_even = max E_root`.
- So the heaviest even set is always a perfect tree of equal-depth pairs (a cube), and `W_cube = W_even`.
- Consequence: `W_even ≤ n/4 − 1` in `T`-units.

**Odd-led faces and the cap `[T]` / `[C]`.**
- An outside point one level above a slot's top crossing makes that factor odd-led, which adds `2^t − 1` to the face.
- With two odd-led slots the face can exceed `W_even − 1`. For example `cube(32,16,8) ∪ (2 + cube(32,16,8,4)) ∪ {4}`, at `N = 25`, has face
  excess 62 against `W_even − 1 = 59`.
- Yet `ord σ₅` stays within the law: true excess 52. What caps it is an excited family of closed committees: two cherries of the slot's tree
  straddling its top level, plus the outside point. Their tensor sum carries the tree's lower digits twice without the odd-led extra, so it
  lands lower: `52 = 4 + (8 + 16)·2`.
- In all 192 tested cases where the face exceeded the true excess, the cap came from closed committees, never from committees that split
  a cherry.
- **Cap lemma, closed part `[P]`, in the basic model** (two perfect cherry trees `C₁, C₂` and one lone point `x`).
  - *The families.* Every closed committee is `x` plus two cherries. The *face* takes one cherry from each tree. A *diagonal* takes two
    cherries of one tree crossing at a level `d`.
  - *Energy costs (exact).* The face's excess is `f = Σ_v Σ_{ℓ∈D_v} g_ℓ`. Here `g_ℓ = 2^ℓ`, except that at the top level `ℓ = t_v`, when `x`
    sits at depth `t_v − 1`, it is `2^{t_v+1} − 1`. The top diagonal of slot `v` costs
    `Δ_v = 2^{β_v} − 2^{β_w} + 4(2^{t_v} − 2^κ) + 2(2^{m_v} − 2^{m_w})`. Its excess is `δ_v = Δ_v + 2·Σ_{ℓ∈D_v, ℓ>t_v} 2^ℓ`: the lower digits
    twice, and no odd-led extra, because inside each half of the tree the only point at a midpoint depth is the other half's cherry,
    which counts twice.
  - *Deeper diagonals sit higher:* `δ_v(d) − δ_v(t_v) ≥ 2(2^d − 2^{t_v}) > 0`.
  - *No cancellation.* With `E` the total odd-led extra, `δ₁ + δ₂ − 2f = 2(2^{t₁} + 2^{t₂} − 4·2^κ − E)`. A comparison of 2-adic valuations
    shows that the minimum of `f, δ₁, δ₂` is attained by one family, by three, or by two of opposite parity. So it survives.
  - *The bound.* `min(f, δ₁, δ₂) ≤ W_even − 1`, by cases on which slots are odd-led and on the cherry depths.
  - *Not proved at the time:* split committees and the transfer of Theorem 27.12 to committee ratios. Both are now proved; see
    Theorem 27.14 below. Configurations beyond the basic model remain open.

**Theorem 27.14 (the uniform law in the basic model) `[P]`.** Take two perfect cherry trees `C₁, C₂` and one lone point `x` (the basic
model). Then

> `ord σ₅ = e_face + min(f, δ₁, δ₂) ≤ e_face + W_even − 1`.

When a diagonal is cheaper than the face (`Δ_v < 0`), the closed floor is `e_C = e_face + Δ_v`, and the bound measured from `e_C` follows
from `δ_v − Δ_v = 2·Σ_{ℓ∈D_v, ℓ>t_v} 2^ℓ ≤ w(C_v) − 2` (`[D]`). The harness `experiments/o026qj_two_tree_cap.py` asserts the row identity, G2 on 476 exact type sums and a digit sweep of
302,064 placements, G3 on 244 directions and 327 cross terms, the exact order on 30 configurations, and the pair near-square. `[T]` The law `ord σ₅ ≤ ẽ + W_even − 1` holds on 210 of 210 configurations,
38 of them with `e_C < e_face`, and `ẽ = e_C` on all 210.

*Picture.*
- **A half-open cherry is a derivative row one fold up.** A committee that keeps only one point of a cherry `{p, p′}` enters the sum
  through the sum of the two Vandermonde rows. In characteristic 2 this is exactly `ε·[0, 1, ε, ε² + pp′, ε³]`, with `ε = y_p + y_{p′}`:
  the finite difference across the dipole. To first order it is the derivative row `[0, 1, 0, p², 0]`. That row lives in the odd columns
  and is a Frobenius square, so it costs one fold more than a closed cherry.
- **A direction move is a product of chord ratios in pole form.** Each chord ratio is `1 + c_δ(a)/(y_a + y_z)`, with
  `c_δ(a) = D_δ·C_{2a+δ} = T^{2^ℓ}·y(a + δ/2)`.
  - The cherry's own chord moves by exactly `T^{2^ℓ}`.
  - An outside point at depth `μ` moves the ratio by `T^{2^{ℓ+1} − 2^{μ+1}}`. That equals `T^{2^ℓ}` only at the midpoint depth
    `μ = ℓ − 1`, and outside cherries pair off, so only the lone point can sit there. When it does, the `T^{2^ℓ}` digit cancels
    (`1 + 1`).
  - The product law `y_a·y_b = C_{a+b}² + D_{a−b}²/T` then leaves exactly `T^{2^{ℓ+1} − 1}`. This is the odd-led extra `2^t − 1`.
- **The cap is a Frobenius square.** A diagonal committee `{x} ∪ a ∪ a′` has weight `δ_aδ_{a′}·Q(Q + δ_aδ_{a′})·χ_aχ_{a′}`, with
  `Q = c² + c(δ_a + δ_{a′})` and `c = y_{p_a} + y_{p_{a′}}`.
  - Its leading part is the square of `φ_aφ_{a′}c²`, with `φ_a = √δ_a·(y_{p_a} + y_x)`. So the family sum is `A_d²`, where `A_d` is the
    `2×2` Gram area (Lemma 27.3) of the point-mass measure `Σ_a φ_a·δ_{Y_a}`, restricted to pairs that straddle level `d`.
  - Inside `A_d` every digit except the split one is carried by both cherries of the pair. Lower digits are carried by the two halves of the
    split; upper digits enter through `(1 + r)² = 1 + r²`. That is the `2×` in `δ_v`.
  - In the face the two cherries come from different slots, so each slot's digits are paid once.

*Proof.*
1. **G2: committees that split a cherry sit strictly above the minimum.**
   - An odd number of half-open cherries cancels exactly (Theorem 24.3). An even number forces `x` into the committee, which leaves two
     types: `x` with one full cherry and two half-open ones, or `x` with four half-open ones.
   - The row identity factors `Π ε_h` out of each type sum.
   - Laplace expansion along the half-open rows bounds all six terms of the first type. Each term beats one of the closed ceilings
     `f ≤ b₁ + b₂ − 2` or `e_face + δ_v ≤ 4b_v + 4μ_v`, by a margin of at least 2. The tightest margin is one `x`-digit, `2μ_v`: the derivative
     costs one digit more than the closed diagonal.
   - The four-half-open type is at least `8b_v`, which beats `4b_v + 4μ_v`.
2. **G3: the direction orders and cross terms transfer to committee ratios.**
   - (DO) Each one-direction ratio satisfies `ρ − 1 ≡ T^{2^ℓ}`, or `T^{2^{ℓ+1} − 1}` at the odd-led top. Also `θ(ρ − 1)` has order exactly
     `2^{ℓ+1} − 1`.
   - (CT) The Möbius cross term `M_T` of a set `T` of at least two directions satisfies `ord(M_T − 1) > Σ_{i∈T} g_i`.
   - Proof of (CT), the linear-loss lemma: in the variables `α_i = (U_i − 1)/pole`, the cross term vanishes on every hyperplane
     `α_i = 0`, so it is divisible by `Π α_i`. Cherry pairing turns the losses into squares and fourth powers.
   - Hence the face has order exactly `e_face + f`, and the top diagonal of slot `v` exactly `e_face + δ_v`.
   - A deeper diagonal splits by its common lower bits into `2^{#levels below}` top diagonals of subtrees, all of the same order. Their
     number is even, so they cancel and the deeper diagonal never reaches the minimum.
3. **The minimum survives.** The minimum of `f, δ₁, δ₂` is attained by one family, by three, or by two of opposite parity (§27.5f above).
4. **The bound.** By the case proof of the cap lemma above. When both slots are odd-led it is a single inequality on binary words:
   - *Binary-word lemma.* If `D ⊆ [κ+1, β)` contains `κ+1`, then `ΣD + 2^{κ+1} ≤ 2^β`, since `Σ_{ℓ=κ+1}^{β−1} 2^ℓ + 2^{κ+1} = 2^β`.
   - If `β_w ≤ β_v`, the cap at the far slot's top satisfies `cap_w ≤ w(C_w) − 1`.
   - If `β_w > β_v`, the face satisfies `F ≤ w(C_w) − 1`.
   - The cap drops `x`'s slot together with its odd-led extra and pays the far slot twice. The far slot's digits plus one `2^{κ+1}` still fit
     under `2^{β_w}`. ∎

**Many trees `[P]` / `[T]`.** Take `r` perfect cherry trees and one lone point `x` outside every tree's top ball.
- *Families are intrinsic `[P]`.* Every five-point committee is `x` plus two cherries, so every family involves at most two trees. The family's
  sum is then the same as in the two-tree configuration `C_v ∪ C_w ∪ {x}`. So Theorem 27.14 gives each family's order exactly.
- *Least-family bound `[P]`.* `m* − e_C ≤ W_even − 1`, where `m*` is the least family order. If the cheapest family is a diagonal of `C_v`, it is
  `e_C + 2(ΣD_v − 2^{t_v}) ≤ e_C + w(C_v) − 1`. If it is a face, apply Theorem 27.14 to the two-tree sub-configuration, and use that
  `W_even` is monotone under sub-configurations.
- *Exact order `[P]`.* If `m*` is attained by an odd number of families, then `ord σ₅ = m*`. Split committees stay above the minimum by G2 for
  `r` trees (next block).
- *Even ties* are treated in the next block. Twin trees can tie at the minimum and cancel. Merging two twin trees into one perfect tree with one more level turns
  the recursion's common-digit term `ω + 2^d` into a family; this is sketched, not proved. `[T]` After merging, 168 of 170 sets have an odd
  minimum. The two that remain are two-way diagonal–face ties, which resolve at the least family plus 3 or plus 4. `ord σ₅ − e_C ≤ W_even − 1`
  held on all 210 configurations.

**G2 beyond the basic model `[P]` / `[T]` / `[X]`** (harness `experiments/o026qj_two_tree_cap.py`, claims 8–12).
- *Picture.* A half-open cherry is a derivative row one fold up, wherever it sits. Every Laplace term of a split type with one lone point
  carries four cherry chords of the trees it touches. The cheapest touched tree has a top diagonal of at most four of its chords plus four
  `x`-chords.
- *G2 for `r` perfect trees and one lone point `[P]`.* Every type with an even number of half-open cherries has order
  `> min over touched trees v of (4b_v + 4μ_v) ≥ top_v ≥ m*`.
  - If the touched cherry chords are unequal, each term is `≥ 5B > 4B + 4μ_s`.
  - If they are equal, each term is `≥ 4B + 4μ_a + 2`, which beats the full cherry's own tree.
  - The proof uses neither faces nor separations, and the smallest margin is 2.
- *Several lone points (`s` odd) `[P]`.* A family with one lone point keeps its two-tree value. The family of three lone points plus a cherry of
  `C_v` has order `e(X₃) + b_v + 2Σμ_v(x) + Σ_{ℓ>t} 2^ℓ + g_t`.
  - Here `ρ − 1 ≡ T^{2^ℓ}Q₁ + T^{2^{ℓ+1}}·y(a+δ/2)²·R²`, where `R = Σ_{x∈X₃} 1/(y_a + y_x)` is the residue mass.
  - So `g_t = 2^t` when an even number of lone points sit at depth `t − 1`. Otherwise `g_t = min(2^{t+1} − 1, 2^{t+1} + 2·ord R_rest)`.
  - Hence the odd-led extra is `2^t − 2^{e₂+1}`, not `2^t − 1`, when another lone point sits at depth `e₂ < t − 1`.
- *Per-type G2 fails with three lone points `[X]`.* Take trees `(0,6,[4,5])` and `(1,6,[4,5])` with lone points `{4,8,9}`, so `N = 19`. The type
  `{4,8,9} + {0|64} + {1|65}` has order 142, below `m* = 152 = ord σ₅`. Its split family has order 238.
- *Family-level G2 with three lone points `[P]`.* By bilinearity a cross-tree split family is `V(X₃)·det[[A₀(b), A₁(b)], [A₀(c), A₁(c)]]`, with
  `A_k(v) = Σ_{C_v} F(y_p)·y_p^k`. Expanding in the tree power sums `P_j` leaves only `P₁` and `P₃`.
  - The cube sum of points is exact: `Σ_{C_v} y = T^{W_v}·y(centre)`, with `W_v = 2^{β_v} + Σ_{D_v} 2^ℓ`. Each level contributes exactly `T^{2^ℓ}`,
    which is the `Π(1 + ρ_ℓ)` picture made exact.
  - `ord P₃ = W_v + 2^{t_v}`, from `y_a³ = (y_{−3a−1} + y_a)/T`.
  - The resulting digit bound beats `C₃(s) = e(X₃) + 2b_s + 2Σμ_s(x) − 1`, which is at least the three-lone family of tree `s`. Same-tree
    types beat `C₃` type by type.
  - The literal law "family = type + Σ_D 2^ℓ" fails, by −4 to +21 `[X]`. Only the lower bound is needed.
- *Consequence `[P]`.* For `r` perfect trees and any odd number of lone points outside the top balls, the split part sits strictly above `m*`.
  So `ord σ₅ = m*` whenever the minimum is attained an odd number of times.
- *General tries, one lone point `[T]`.* Every split type's digit bound beats the least refined family through one of its cherries, on 2.4
  million sweep types and the exact samples. The digit inequality itself is not proved.
  - `[X]` The `r`-tree ceiling `m* ≤ min_z(4b_z + 4μ_z)` fails in 57 of 160 tries, because a cherry's class may have no diagonal partner.
  - Named set `F` (`N = 15`): the families through touched pairs sit at 40, above the type's digit bound of 38. The minimum `m* = 36` comes
    from a diagonal of the full cherry's class.

**Split families of a general trie, one lone point `[P]` / `[T]`** (harness `experiments/o026qj_two_tree_cap.py`, claims 13–16).
- *Picture.* A split family is a product of class sets, so by multilinearity it is a 4-form `e_x ∧ Ω(B_K) ∧ Π(B_u) ∧ Π(B_w)`.
  - The full cherries enter as a bivector `Ω_lm = Σ_K V(x,K)·g_lm(K)`.
  - The half-open ones enter as power-sum rows `(0, P₁, P₁², P₃, P₁⁴)`.
  - Every class set brings its mass, a cherry chord plus its code weight. So the per-type "four cherry chords" becomes "four class masses".
- *Code-weight lemma `[P]`.* `ord_T Σ_{m∈M} y(m) = w(M)` for any finite set `M`.
  - Proof: `y(m) = (x^{2m+1} + x^{−2m})/(1 + x)` and `Σ_m (1 + Z)^m = Z^{w(M)}·(1 + …)` with `Z = π²`.
  - The cube sum `Σ_{C_v} y = T^W·y(centre)` is the case of a cube.
  - Hence `ord P₁(B) = b + w(B)`. Also `P₃(B) = Σ ε³ + Σ V(x, a, a′)`, so `ord P₃ = ε + w_f(B)` by Theorem 27.16's subset-sum formula.
- *Plücker factorisation `[P]`.* `family = Σ_{{l,m} ⊔ {i,j}} Ω_lm(B_K)·M_ij(Π_u, Π_w)`, where `M_ij` are the `2×2` minors of the two power-sum rows.
- *Bivector moments `[T]`.* `ord Ω_lm ≥ ε + ord g_lm + w(B)`, and `Ω₁₂ = Σ V(x, K)` is exactly the subset sum of Theorem 27.16. The other moments
  can lose the odd-led extra, so the bound uses the plain `w`.
- *Digit lemma `[T]`.* The resulting split-family bound beats the least of five refined families on the family's own class sets: the lower pair's
  family, the two top-pair families, and the three class sets' top diagonals.
  - It held on 171,540 of 171,540 families, with smallest margin 1.
  - No smaller set of these ceilings suffices `[X]`.
  - In named set `F`, the full cherry's class has four cherries with code weight 6. Its split family has order 49 and digit bound 44, against
    `m* = 36`.
- *Bivector bound `[P]`* (claim 17).
  - Over the cube of a class set's varying levels, `Σ_B V(x,K)·g(K) = Σ_J c_J ν_J`.
  - For `g` a product of chord factors, each direction costs at least `2^ℓ`. The cube factor costs exactly that, and the `x`-pole pair costs
    at least `2^{ℓ+1} − 2^{m+1} ≥ 2^ℓ`.
  - Cross terms cost at least `Σ 2^ℓ`, by linear loss. So `ord Ω_lm ≥ ε + ord g + w(B)`.
  - Only `g = 1` keeps the odd-led extra: a factor with its own `T^{2^ℓ}` digit turns `1 + 1` into `1 + 1 + 1`.
- *Digit lemma `[P]` / `[T]`* (claim 18).
  - Every family term is at least `Σb + B + 2μ_K + 2μ_min + min(2μ_K, 2B)`.
  - A class set with at least two cherries has top diagonal at most `4b + 4μ`, and its halves are never odd-led.
  - The *designated class* is `K` when all chords are equal, and otherwise the class with the smallest chord. If it has a diagonal, the
    family is beaten as in the `r`-tree proof `[P]`.
  - A designated single cherry with equal chords is beaten by its lower-pair or top-pair family, by cases on where `x` sits `[P]`.
  - **Open:** a designated single cherry with unequal chords. It held on 172,428 of 172,428 families `[T]`.
    - When the designated cherry is in the lower pair, bounds that ignore code weights suffice, so this sub-case is a finite case table that
      has not been written out.
    - When it is on top, those bounds fail in 0.13% of cases, so the weight of the larger class set at the upper node must be coupled to
      `w(B_u)` and `w(B_w)`.
    - The smallest margin, 1, occurs in this case, with `x` adjacent to a cherry and an odd-led top-pair weight `2^{ℓ+1} − 1`.
- With the digit lemma's open case closed, `ord σ₅ = m*` for every trie with one lone point and an odd minimum.

**Case (d) closed: G2 for every trie with one lone point `[P]`** (harness `experiments/o026qj_two_tree_cap.py`, claim 19).
- *Picture.* The split family pays four class masses. A ceiling pays two masses, the cross chords and the code weight of a class set.
  - When the designated cherry sits below, the ceilings use only the family's own class sets.
  - When it sits alone at the upper node `N₁`, the ceiling needs a larger class set. The union rule climbs from `N₂` to `N₁` one split level
    at a time, each level costing at most its weight `f_t`. The odd-led level is where the margin shrinks to 1.
- *Union rule.* At a split of a class set at level `t`, `w_f(U) ≤ min(w_f(U′), w_f(U″)) + f_t`. Take a minimising `J` for either half, and add `t`
  when the other half spoils the parity. This is the digit lemma's recursion, written as an upper bound.
- *Family bound.* Every term of a split family is at least `(sum of the three masses) + λ + 2μ_K + 2μ′ + min(2μ_K, 2λ)`, with `λ ≥ B`.
- *Designated cherry below* (paired at `N₂`). Five placements of `x`:
  - outside `N₁`, or inside `N₂`: the top pair `(ζ, s)` beats the family;
  - on `ζ`'s side: the lower pair;
  - on the pair side outside `N₂`: the lower pair if `K` is in it, else the top pair.

  Every margin is positive, using `w_f ≤ w + o` with `o ≤ 2μ − 1`.
- *Designated cherry on top.* Bound the class set of a pair member at `N₁` by the union rule. With `x` inside `N₂`, it is the family's own set.
  The margin is 1 exactly at an odd-led union step, where `f_t = 2^{t+1} − 1`.
- *Four half-open cherries.* `5B + 3b_c + 2 > 3B + 3b_c`, which bounds the pair family of the two smallest chords.
- *Consequence `[P]`.* For one lone point and any trie, the split part sits strictly above `m*`. So `ord σ₅ = m*` whenever the minimum is
  attained by an odd number of families. Abstract digit checks cover 111 M and 33 M configurations up to depth 7.

**Several lone points (`s` odd `≥ 3`, cherries in any trie) `[P]` / `[T]` / `[X]`** (harness `experiments/o026qj_two_tree_cap.py`, claims 20–22).

*Picture.*
- The lone points form their own small trie, and a cherry class sees it through a depth profile `(m_x)`. A three-lone family is a cherry seen
  from the lone trie: `e(X₃) + ε_c + w_c(B)`.
- "Odd-led" is now a statement about the residue mass `R(a) = Σ_x 1/(y_a + y_x)`. Two lone points at the same depth from `a` agree on one more bit,
  so their poles cancel to order `≥ 0`. The survivor sits at depth `e*`, and a direction is odd-led exactly when `e* = t − 1`.
- Three points of a binary tree are never equidistant. The odd one out `x₁` sees the other two as a cherry `K* = {x₂, x₃}`. So `X₃ + p + q` is
  `x₁ + K* + p + q`: a one-lone split committee with a virtual full cherry.

*Statements.*
1. *Families.*
   - One lone point `[P]`: the family is intrinsic to `J_x` = the cherries plus `x`, so Theorem 27.16 applies unchanged.
   - Three lone points `[T]`: order `e(X₃) + ε_c + w_c(B)` with `ε_c = 2^β + 2Σ_x 2^{m_x}` (338 + 642 exact checks). The direction orders and cross
     terms are `[T]`, and given them the formula follows by Möbius expansion `[P]`.
   - Five lone points `[P]`: `e(X₅)`.
2. `[P]` *Odd-led, generalised.* `ord R_X(a) = −2^{e*}`. For depths `m₁ ≤ m₂ ≤ m₃`, `e* = m₁` if `m₂ = m₃ > m₁`, and `e* = m₃` otherwise. A direction is
   odd-led iff an odd number of lone points sit at depth `t − 1`. Let `e₂` be the depth of the deeper remaining lone point when the other two sit
   at distinct depths. Then the weight is `f_t = 2^{t+1} − 2^{e₂+1}`, strictly between `2^t` and `2^{t+1} − 1`.
   Named set `G`: cherries `{0,32}, {8,40}` and lone points `{1,2,4}`, so `N = 7`. There `ord σ₅ = 62 = 4 + 46 + 12`, with `f₃ = 2⁴ − 2²`.
3. `[P]` *Uniform bound, modulo the three-lone formula.* `m* − e_C ≤ W_even − 1`. Argue by cases on a least-energy committee:
   - one lone point: Theorem 27.16 on `J_x`;
   - three lone points: `m* − e_C ≤ w_c(B) ≤ b + w(B) − 1 = w(S_B) − 1 ≤ W_even − 1`, using `(1+Z)^a + (1+Z)^{a+b} = Z^b(1+Z)^a`;
   - five lone points: `m* ≤ e(X₅) = e_C`.

   `W_even` is the tree recursion on all of `J`, with lone points as leaves.
4. *G2 at family level.*
   - `[P]` for one-lone kinds, by reduction to `J_x`.
   - For three-lone split families, the factorisation `V(X₃)·det[[A₀(su), A₁(su)], [A₀(sw), A₁(sw)]]` and the virtual-cherry reduction to a
     one-lone trie `T′ = su ∪ sw ∪ K* ∪ {x₁}` are `[P]`.
   - The digit lemma is `[T]` (459 exact families plus sweeps).
   - `[X]` The centre `x₁` alone fails when a class side lies in `K*`'s ball (43 cases, margin down to −4); there the centre must move to the
     nearest point of `K*`.

*Gaps.* The three-lone family formula's direction orders and cross terms, and a hand proof of the three-lone split digit lemma. The prize is not
proved.

**Three lone points: DO, CT and the split digit lemma `[P]`** (harness `experiments/o026qj_two_tree_cap.py`, claims 23–25). This makes the
three-lone family formula `[P]`, and the uniform bound with several lone points `[P]` with no proviso.

*Picture.*
- *DO.* A direction moves `φ_K` by `ρ_V·Π_x π_x`, where `π_x` is the pole factor. Frobenius turns the sum of squared poles into `c c′ R(a)²`, with
  `R` the residue mass. So `ρ_l − 1 = β + c c′ R² + E`, where:
  - `β` has order exactly `2^l`;
  - `c c′ R²` has order `2^{l+1} − 2^{e*+1}`;
  - `E` has order at least `2^{l+1}`.

  The region table is exactly the case split of `ord R` and `ord R_rest`.
- *Digit lemma.* A short integer argument, with no virtual trie. Every term carries the side masses `M_S = b_S + w(S)`, plus `2μ_z` through `P₃`.
  Each term then beats the ceiling of one chosen side (its route), decided by where that side sits on the lone trie.

*Statements `[P]`.*
1. *DO, for any odd set `X` of lone points.*
   - With an even count at depth `l − 1`, `f_l = 2^l`.
   - With an odd count, `β + c c′/(y_a + y_top)²` is the one-lone ratio of `x_top` (order `2^{l+1} − 1` by Theorem 27.14's DO).
     `c c′ R_rest²` has even order `2^{l+1} + 2·ord R_rest`, so the two cannot cancel, and `f_l = min(2^{l+1} − 1, 2^{l+1} + 2·ord R_rest)`.
   - The region table `[P]`:

     | Region | `2Σ2^m` | `f_{h+1}` |
     |---|---|---|
     | above the root | `6·2^h` | `2^{h+2} − 1` |
     | on `x₁`'s branch | `2^{h+1} + 2^{α+2}` | `2^{h+2} − 1` |
     | on the stem | `2^{h+2} + 2^{α+1}` | `2^{h+1}` |
     | on a branch of `K*` | `2^{h+1} + 2^{κ+1} + 2^{α+1}` | `2^{h+2} − 2^{κ+1}` |

2. *CT.* Cross terms are multiplicative over the factors of `φ_K`.
   - Linear loss gives `ord(M_T − 1) ≥ Σ_T(2^l − 2^{m_x})` per chord, and cherry pairing doubles this.
   - The cherry's own chord has no pole: `ord ≥ Σ_T 2^{l+1} − |T|/2`.
   - Hence `ord(M_T(φ) − 1) ≥ Σ_T(2^{l+1} − 2^{m_max+1}) > Σ_T f_l`. The margin is at least 1, reached at `T = {t, t+1}` with `t` odd-led.
   - With the Möbius lemma, `ord ν_J = ord φ + Σ_J f`.
3. *Split digit lemma.*
   - Centre `x₁`, or the point of `K*` nearest a side that lies in `K*`'s ball.
   - Lower bound `ord P₃(S) ≥ M_S + 2μ_z(S)`.
   - Ceiling `C3(S) ≤ e(X₃) + M_S + 2Σμ_x(S) + o_S + path_S`, with `path_S` from the union rule.
   - The routes:
     - no side in the ball: the lighter side;
     - one side in the ball: the other side, except on `x₁`'s branch when `M_R ≥ M_in + b*`, where it is the inner side;
     - both sides in the ball: the lighter side.

     All six terms are strictly above the route's ceiling.
4. *Consequence.* G2 holds for every trie of cherries with any odd number of lone points. So `ord σ₅ = m* ≤ e_C + W_even − 1` whenever the least
   family is attained an odd number of times.

*Retraction.* `[X]` Re-centring at the nearest point of `K*` does not give a one-lone trie: the far point of `K*` is nearer to it than `x₁` (2,467
checks). The inside cases are closed directly by the case table.

*Gap.* Even ties with several lone points: mirror classes on `K*`'s branches, and mixed one-lone/three-lone ties.

**The cherry floor against the closed floor `[P]` / `[T]` / `[C]`** (harness `experiments/o026qj_two_tree_cap.py`, claim 26).
- *Reduction `[P]`.* Theorem 24.3's pair closing works for any `|H| ≥ 2`, so a minimiser for `ẽ` can be taken with a single half-open point `u`.
  If a nearest point `ℓ` of `u` in `B` is lone, then `e(B − ℓ + u′) = ẽ(B) + deg_B u − deg_B ℓ ≤ ẽ(B)`. So `ẽ < e_C` needs `u` to sit next to a
  full cherry (a quad), together with two lone points that are close to each other. These must stay lone, which takes a deeper protector
  cherry; hence `N ≥ 9`.
- *`N ≤ 7` `[P]`.* `ẽ = e_C`, by cases on the numbers of cherries and lone points. `[T]` It also held on all 6,195 seven-point trees with
  depths `≤ 7`.
- *First failure `[P]`.* `H = {0,1,2,3,4,6,9,17,33}`: cherries `{0,4}, {2,6}, {1,33}` and lone points `3, 9, 17`.
  - `ẽ = 18`, attained at `{0,2,3,4,9}`, while `e_C = 20 = ord σ₅` (three least families) and `W_even = 32`.
  - The `ẽ`-form of the law holds there easily: `20 ≤ 18 + 31`.
- *Census `[T]`.* `H` is the only nine-point shape with depths `≤ 5`. Among the 107,964 nine-point trees with depths `≤ 7` there are 87
  sub-floor shapes, all with three cherries and three lone points. Their gaps `e_C − ẽ` run from 2 to 14, and the `ẽ`-form's slack is `≥ 29`
  throughout.
- *Status.* The proved law was first the `e_C` form, and the `ẽ`-form `ord σ₅ ≤ ẽ + W_even − 1` was `[C]`. It is now `[P]` for odd least counts
  (Theorem 27.21, next block). (The sampled remark "`ẽ = e_C` on every shape
  checked" in the recomputed (S) table missed `H`, which needs depth 5. The table's maxima for `e_C` are exhaustive and unaffected.)

**The `ẽ`-form of the uniform law `[P]`** (harness `experiments/o026qm_direction_twist.py`, claim 19). This settles the `[C]` in the status line of
the block above for odd least counts.

*Picture.*
- A half-open point `u` pays its own cherry chord `2^β` and gets back its nearest chord `2^g`. To get below every closed committee, the
  `ẽ`-minimiser spends that refund on a quad: `u` next to a full cherry `K` at the node `N_g`, plus two lone points `x, y` hanging off the quad's
  path above `N_g`.
- Every closed committee that swaps `u` for a third lone point `z` must cost more. That forces `z` to within the quad's depth of `x` or `y`.
- Two lone points that close cannot form a cherry. So a cherry sits strictly inside their ball: the protector, deeper than both cherries of the
  quad.
- In binary digits, the one-lone family over the quad overshoots `ẽ` by the gap (less than three quad chords) plus two class weights, whose bits
  lie in `[g+1, κ)` and `[g+1, β)`. That is less than `2^κ + 2^β ≤ 2^π`, and the protector's chord alone is an even set of weight `2^π`. **The
  protector pays.**

*Setting.* `B` is an `ẽ`-minimiser with a single half-open point `u`. `u′` is the partner of `u`, and `β` is the depth of their cherry. `N_g` is the
node where `u` meets its nearest point in `B`, `K` is the full cherry there (depth `κ`), and `Q = K ∪ {u, u′}`. So `ẽ = e(B) + 2^β − 2^g`.

*Statements `[P]`.*
1. *Shape.* `B = K + u + x + y`, with `x` and `y` lone. A cherry in place of `x, y` never lies below the closed floor.
2. *Geometry.*
   - `x`, `y` and every other lone point hang off the path above `N_g`.
   - Every other lone point `z` has `c(z,x) + c(z,y) > 2^{max(κ,β)}`.
   - Hence there is a protector cherry of depth `π > max(κ, β)` inside the ball of `z` and its nearer point.
3. *Bound.* `m* − ẽ ≤ F_x − ẽ ≤ 2^κ + 2^β − 2^{g−1} − 4 ≤ 2^π − 2^{g−1} − 4 ≤ W_even − 5`. Here `F_x` is the refined one-lone family over the quad at
   `x`, and `W_even ≥ 2^π` because the protector is an even set.
4. *Gap.* `e_C − ẽ < 3·2^g < 2^π`. The quad alone does not pay for the gap `[X]`: in `H₂ = {0,1,3,4,8,20,35,99,227}` the gap is 8, which equals
   the quad's weight.
5. **Theorem 27.21.** For every trie of cherries with any odd number of lone points, if the least family is attained an odd number of times,
   then
   > `ẽ ≤ e_C ≤ ord σ₅ = m* ≤ ẽ + W_even − 1`.

   This is the uniform law in its originally conjectured form. When `ẽ < e_C` it holds with slack at least `3 + 2^{g−1}`.

*Proof sketch.*
- Shape: compare `B` with the three closed committees `K+X+z`, `Q+z` and `U+X+z`. Every placement of a cherry `X` makes one of them cheaper.
- Geometry: the excesses of `Q+x` and `K/U + x + y + z` over `ẽ` push the lone points off `N_g` and close together.
- Bound: `F_x = e(Q + x) + w_K + w_U` (Theorem 27.16). There is no odd-led bit, because `x` hangs off above `N_g`. The digit lemma then puts the
  bits of the class weights in `[g+1, κ)` and `[g+1, β)`.
- Theorem: if `ẽ = e_C`, use the `e_C`-form; otherwise use statement 3. With an odd least count, `ord σ₅ = m*`, and `ord σ₅ ≥ e_C` by Theorem 24.3. ∎

*Checks `[T]`.* All 29,182 nine-point trees with depths `≤ 6` (in the harness), and all 107,964 with depths `≤ 7` (87 sub-floor shapes, 696
minimisers). All 30,127 eleven-point trees with depths `≤ 5`.

**Even ties with several lone points `[P]` / `[T]`** (claim 27).
- *Mirror classes `[P]`.* A class set on `x₂`'s branch at depth `h` and its translate across `K*`'s ball (by `d`, with `v₂ d = κ`) have mirrored
  profiles, so their values are equal.
- *Mirror depth.* A mirror pair cancels by exactly `g_κ(x₁)`: `2^{κ+1} − 1` if `x₁` sits next to `K*` (`α = κ − 1`), and `2^κ` otherwise.
  - Picture: translating across `K*`'s ball swaps the two `K*` poles, and their combined factor deviates only at `2^{κ+1}` over a cherry
    (Frobenius). So only `x₁` is left as a pole, and the one-lone DO at level `κ` decides.
  - This is `[P]` for one cherry, and `[T]` for class sets: 25 in the harness, and 99 + 46 mirror ties in scratch.
- *Other two-way ties `[T]`.* Each is a single move between the two families, with a depth law for each kind of move:
  - a cherry move inside one lone frame: `g_λ`;
  - a lone point moved `p → q` at level `λ`: `min(2^λ + ord R_lone(p), 2^{λ+1} + 2·ord R_cherry(p))`;
    `[X]` (o026qm claim 20) The cherry term is mis-stated: a cherry at the move's level is a parallelogram (`2^{λ+1} − 2^μ`), not a square. The law
    agreed on its census only because the lone term always won there. The corrected single-move law is in the next block.
  - three-lone against five-lone: mostly `g`-form.

  Ties between one-lone families with different `x` are open. Ties with the same `x` reduce to `J_x` and the one-lone shape theorem `[P]`.
- *Law with an even count `[T]`.* On 120 tries with `N ≤ 13`, `ord σ₅ ≤ e_C + W_even − 1` and `≤ ẽ + W_even − 1`, with slack `≥ 12`.

**Two-way ties with several lone points: one move, read from the poles `[P]` / `[T]`** (harness `experiments/o026qm_direction_twist.py`, claim 20).

*Picture.*
- *A tie is one move.* Two least families that tie are the same committee pattern with one object relocated by `d`, `v₂ d = λ`.
  - The object is either a lone point (a single move) or a cherry (a pair move). The cherry may be real, or virtual: a pair of lone points in
    the cherry's class.
  - The depth is the order of the relocation ratio, read from the poles of the points that stay.
- *Single move.* Pair up the staying points. Each pair contributes `ε z_a z_b P_ab`, where `ε` is the moved chord and `P_ab` is a parallelogram. The
  parallelogram records where the pair sits against the move, in three cases:
  - separated (`v < λ`): the residue mass;
  - at the move's level (`v = λ`): carried onto itself, `2^{λ+1} − 2^μ`;
  - deeper (`v > λ`): a square.
- *Pair move.* A moved pair sees every far pole twice, so far poles enter only squared (Frobenius), against the pair's own chord at `2^λ`. The
  only odd digit is the odd-led `2^{λ+1} − 1`. Poles near the moved pair are swapped, not moved, and drop out.
- *What follows.* No odd bit enters a single move, and a pair move carries at most the odd-led bit. So every depth doubles plus its own odd bit.

*Statements.*
1. `[P]` *Pair identity:* `(y_q+y_a)(y_q+y_b) + (y_p+y_a)(y_p+y_b) = ε·P_ab`, with `ε = y_p + y_q` and `P_ab = y_p + y_q + y_a + y_b`.
   *Parallelogram lemma:* `ord P_ab = 2^v` if `v < λ`, `2^λ` if `v > λ`, and `2^λ + 2^μ` if `v = λ > μ`.
2. `[P]` *Single-move law.* With every staying point at depth `μ < λ`, the depth is the smaller of the two pair terms of a pairing with distinct
   terms. It is even, `< 2^{λ+1}`, and doubles exactly under `J ↦ 2J`. This settles the one-lone families with different `x`: depths 8, 14 and 16
   arise as `x = 28 → 52` over `{2,6}, {1,9}` (depth 8), and `x = 33 → 81` over `{4,12}, {11,27}` (depth 22).
3. `[P]` *Pair-move law.* A cherry translated by `d` (`μ < λ < β`) with every staying pole far has depth `2^λ`, or
   `min(2^{λ+1} − 1, 2^{λ+1} + 2·ord R_rest)` when an odd number of far poles sit at depth `λ − 1` (the DO law). A virtual cherry with the same chord
   is the exact translate up to `1 + O(2^β)`. This proves "three against five", where `X₅ = X₃` plus a virtual cherry in the class of `K`, and "one
   against three".
4. `[T]` *Shape.* Every two-way tie is one move: 2,530 of 2,530 ties with `N ≤ 13` (732 single moves, 1,798 pair moves). The depth follows the law
   of its kind:
   - single moves `[P]` (731 of 731 non-degenerate);
   - all-far pair moves `[P]`;
   - mirrors of one cherry `[P]`;
   - pair moves across near poles (region changes) `[T]` (199).

   There are two exceptions: a class set of three cherries against one virtual cherry (its odd class sum sets the depth), and one tie where every
   pairing is degenerate.
5. *Dilation at even counts.* `[P]` given the laws: the depth doubles plus its odd bit. `[T]` It held on all 2,530 ties.
6. *Uniform law at even counts.* `[P]` `δ < 2^{λ+1}`. `[T]` The slack before the tie is at least `2^{λ+1} + 1`, so `m* + δ ≤ ẽ + W_even − 3`.
   - On the 1,697 ties with `N ≤ 11`, `ord σ₅ ≤ ẽ + W_even − 1` held throughout, with least slack 4.
   - But `ord σ₅ = m* + δ` only on 1,173 of them. On 411 other pieces lie below the tie, and on 113 the rest cancels the tie's leading term.
   - So the tie bound is not yet a bound on `ord σ₅`. The missing step is the split part at a tie.
7. `[T]` *Multi-way ties are not products of moves.* Four-way ties are frequent (1,066 against 2,530 two-way ties). A lone square has edges of
   depth 2 but total depth 12, not 4. This is open.

*Gaps.*
- The class-set versions of the laws.
- The near-pole block in region changes.
- Multi-way ties.
- The slack before a tie.
- The split part at a tie with several lone points.

**Even ties at the least family `[P]` / `[T]`** (harness `experiments/o026qk_even_ties.py`, about 50 s). Take `r` perfect cherry trees, whose
steps may be `2^ℓ` times any odd number, and one lone point `x`. Merge them canonically: join sibling twins into one tree until none are left.
- Write `A_v = 2^{β_v} + 2^{m_v+1} + Σ_{ℓ∈D_v} g_ℓ`. Then `face(v,w) = A_v + A_w + 2^{κ+2}`, and the top diagonal of `v` is the face of its two
  halves.
- Put `g_a = 2^a`, or `2^{a+1} − 1` when `x` sits at depth `a − 1`.

*Picture.*
- A two-way tie at the least family is either two twin faces or a near-twin pair.
- Twins merge, and the merged face is one digit `g_a` higher. The merged tree's code weight `w(u) + 2^a` is the recursion's term `ω + 2^a`.
- A near-twin pair differs by one cherry moved across a meeting node at level `κ`. It cancels like a single cube direction at level `κ`, with
  `x` as the pole, so the sum lands `g_κ` above the tie. The partner tree's code weight is at least `2^{κ+2}` larger, which pays for it.
- The two residues left after merging (`+3`, `+4`) are `g_1` (with `x` forced to depth 0) and `g_2`. They are near-twins, not failed merges.
- A near-twin pair already occurs at nine points: `{0,1,2,8,18,32,34,40,50}` has `ord σ₅ = L + 3`.

*Statements.*
1. `[P]` `A_v` determines `(β_v, D_v, m_v)`. So equal `A` means twins, and `x` then lies outside the merged ball.
2. `[P]` `face(v,u) + face(v,w) = face(v, u∪w)`, and `face(u,w)` is the top diagonal of `u∪w`. If another tree sits inside the merged node,
   this is computed in the sub-configuration. The merged face has order `L + g_a`; `[T]` this also holds for twisted twins.
3. `[P]` A two-way tie is one of three kinds:
   - (T) twin faces;
   - (DF) `diag(v), face(v,w)`, with `x` above the `vw` node, no odd-led top, `t_v ≥ κ + 2` and `w_w = w_v + 2^{t_v+1} − 2^{κ+2}`;
   - (FF) `face(v,u), face(v,w)`, with `κ_vu < κ_vw`, `x` above both meeting nodes and `w_u = w_w + 2^{κ_vw+2} − 2^{κ_vu+2}`.
4. `[P]` *Odd-half certificate.* `ord(F₁ + F₂) ≤ L + ord θ log(F₁/F₂)`. So a near-twin pair cancels by at most `2^{κ+1} − 1`. `[T]` It cancels by
   exactly `g_κ`.
5. `[P]` *Cross-term margin.* For a set `T` of directions with no odd-led top, `ord(M_T − 1) − Σ_T g ≥ 2^{ℓ_max(T)}`.
   - The bound is tight for the top paired with another level of the same cherry, when `x` sits at depth `t − 2`.
   - At an odd-led top the margin is `2^{ℓ_j} − 2^{t+1} + 1`, which is 1 when `ℓ_j = t + 1`. So Theorem 27.12's margin does not carry over
     there, although CT still holds strictly.
6. `[P]` After one round of resolution, the least value is `≤ e_C + W_even − 1`. So `ord σ₅ ≤ e_C + W_even − 1` whenever one round leaves an
   odd minimum.

*Proof.*
1. A non-odd-led `A` has binary digits `{m+1} ∪ D ∪ {β}`. An odd-led `A` is odd, with `A + 1 = 2^β + Σ_{ℓ>t} 2^ℓ + 3·2^t`.
2. Theorem 27.14's formulas hold for affine steps, because every input to their proof is a 2-adic valuation of a difference. Angle sums,
   which see more than valuations, enter only above `2^β + 2^ℓ − 1`.
3. Reduce the tie equation mod `2^{κ+2}`. Every placement of `x` inside a meeting node leaves a stray `2^{κ+1}`, or an odd extra `2^t − 1`
   against an even side. Two diagonals force a three-way tie, and two disjoint faces force a third tied face (four-point ultrametric).
4. `F₁ + F₂ = F₂(R − 1)` with `R = F₁/F₂`, and `ord(R − 1) ≤ ord θ(R − 1) = ord θ log R`.
   - The moved cherry's own chord shifts its angle by a step of valuation `κ + 1`, so the pair rule gives exactly `2^{κ+1} − 1`.
   - Partner chords pair into parallelograms of order `≥ 2^β + 2^κ − 1`.
   - Direction units give `2^ℓ − 1` with `ℓ ≥ κ + 2`, and cross terms sit higher by statement 5.
5. A cherry's second point is one more Möbius direction: `M_T(f_p f_{p+s}) = M_T(f_p)²·M_{T+s}(f)`, and two cherries give a fourth power.
   - Linear loss bounds each factor; the square doubles the loss, and the fourth power quadruples it.
   - The exact pair values come from `y(a+δ_i+δ_j)·y(a) + y(a+δ_i)·y(a+δ_j) = (D_{δ_i}D_{δ_j})²/T`.
6. Case on where the least-energy family lies.
   - If it is in the pair, the slack is `≥ 2^{t_v} − 1`, because `β_v ≤ β_w` is forced.
   - If its two-tree triple misses the pair, the triple's minimum bounds the result.
   - Corner case `face(z,v)`: `L − e_C + 2^{κ+1} < w_w`. When `β_z > β_v` this follows by counting energies; when `β_z ≤ β_v`, from
     `L ≤ face(z,v)`. ∎

*Gaps.*
- The exact cancellation `g_κ` (the even half) is `[T]`.
- Second-round ties are unproved. They occurred in 1 of 541 ties here and 2 of 2,653 in a larger run, and both stayed within the law.
- Disjoint diagonal–face ties with `x` inside a node are excluded only by sampling.
- Committees that split a cherry, beyond the basic model.

**Theorem 27.16 (one lone point, every trie) `[P]` / `[T]`** (harness `experiments/o026ql_general_trie.py`, about 70 s). Let `N` be odd, let
`x` be the lone point, and let the other points form cherries in any trie.
- A cherry `a` has level `β_a` and `x`-depth `m_a = v₂(x − p_a)`. Its class is `c = (β, m)`, and `φ_a = V(x, p_a, p_a + s_a)` has order
  `ε_c = 2^β + 2^{m+1}`.
- The refined family `F(N, c₀, c₁)` collects the committees whose two cherries meet at the node `N` (level `d`), with class `c₀` on one side
  and `c₁` on the other. `B₀, B₁` are their positions.

*Picture.*
- A general trie is a perfect tree with leaves missing. A family is a product of two subset sums times a chord to the fourth power.
- A one-class subset sum is a weighted code weight of its positions (Theorem 27.13). Each bit `b` is a cube direction of order `2^b`, except
  the odd-led bit `m + 1`, which has order `2^{m+2} − 1`.
- A face can outgrow the weights only through that odd-led cascade. The cascade is paid only when the two halves at a side's top split have
  minimal subset sums of equal weight `ω`. That is the recursion's term `ω ∈ E_L ∩ E_R`, and the side's weight is then `ω + 2^t`.
- Twin ties disappear. A refined family already sums every cherry of its class on each side, so canonical merging is built in. What remains
  are nested near-twins.

*Statements.*
1. `[P]` For a class-`c` set `B`, `ord Σ_{a∈B} φ_a = ε_c + w_c(B)`, where `w_c(B) = min{Σ_{b∈J} f_b : #{a ∈ B : bits(a − min B) ⊇ J} odd}`.
2. `[P]` `ord F(N, c₀, c₁) = ε_{c₀} + ε_{c₁} + 2^{d+2} + w_{c₀}(B₀) + w_{c₁}(B₁)`.
3. `[P]` *Digit lemma.* `w(B)` has its bits in `[t_B, β)`, so `w(B) < 2^β` and `W_even ≥ 2^β + w(B)`. If the odd-led direction enters
   `w_c(B)`, then `t_B = m + 1`, the halves have equal weight `ω`, `w(B) = ω + 2^t`, and `w(B) + 2^t ≤ 2^β`.
4. `[P]` *Uniform bound.* The least refined family `m*` satisfies `m* − e_C ≤ W_even − 1`.
5. `[P]` If `m*` is attained an odd number of times, then `ord σ₅ = m*`. Committees splitting a cherry stay above `m*` by G2 for every trie
   (case (d) closed, below).
6. `[P]` (shape theorem below) A two-way tie at `m*` is a nested pair with `x` above both, and the inner family carries the near side's class
   (case S). `[X]` for even ties in general: perfect sub-cubes give 4- and 8-way ties (see "Later rounds" below). `[P]` In case S,
   the far side's cherries have `β ≥ κ + 2`, and `θ log(F_out/F_in)` has order exactly `2^{κ+1} − 1`. So the pair cancels by at most
   `2^{κ+1} − 1` (`[T]`: by exactly `g_κ`).

*Proof.*
1. Expand over the binary cube of positions: `Σ_B φ = Σ_J c_J ν_J`. By DO and CT (Theorem 27.14, with affine steps), `ord ν_J = Σ_J f_b`. Distinct
   `J` give distinct sums, because the odd-led `f` is odd and all other `f` are even.
2. The second-moment and near-square corrections sit at least `6·2^d` higher, and the minimal pair `(J₀*, J₁*)` is unique.
3. The polynomials `(1+t)^a` with `a < 2^β` are independent mod `t^{2^β}`, and the points of `B` form the sumset `B + {0, s}`. At the top split,
   `w(B) = min(w₀, w₁)` when `w₀ ≠ w₁` ("unions take the smaller weight"), and `w(B) = min(w_sym, ω + 2^t)` when `w₀ = w₁ = ω` (the `∩` term).
4. Let `F*` be the least-energy family. The bound uses only three nodes: `F*`'s node and the tops of its two sides.
   - Off `x`'s path, its sides have no odd-led direction, and `w(B₀) + w(B₁) ≤ max_i(2^{β_i} + w(B_i)) − 1`.
   - On `x`'s path with one side used, that side has `w_c ≤ 2^β − 1`, and the same bound follows.
   - With both sides used, run Theorem 27.14's case proof with `ΣD ↦ w(B)` and `Σ_{ℓ>t} 2^ℓ ↦ ω`. Either the cap at the far side's top
     (when `β_far ≤ β_near`) or the face is `≤ e_C + 2^{β_far} + w_far − 1`.
5. The families at `m*` each have leading coefficient 1. An odd number of them sums to a nonzero leading term, and the split part lies above.
6. Reduce the tie mod `2^{κ+2}`: `bit_{κ+1}(w_far) + bit_{κ+1}(w_near) + [β_far = κ+1] + [β_near = κ+1] ≡ 0`. In case S, `β_far = κ + 1`
   contradicts the minimality of the face at the outer node. So the moved cherry's own chord is the only term of order `2^{κ+1} − 1`: partner
   steps differ in valuation `≥ κ + 2`, the `κ + 1` direction units come in even number, and cross terms sit higher by the cross-term margin. ∎

*Checks `[T]`* (in the harness). Refined families matched the formula on 792 families. The bound held on 20,000 tries with least slack 2; in 245
of them both sides are used, and there the cap rescues 196 and the face 49. With an odd minimum, `ord σ₅ = m*` on all 80 series tries. Named
sets:
- `{1,11,33,38,43,49,51,81,83}` with `x = 38`: a nested near-twin at nine points, `ord σ₅ = m* + 3`;
- `{2,3,4,7,8,9,11,14,15,16,26,28,38}` with `x = 9`: the root face, which uses both sides, overshoots, and three least families rescue it;
- `{0,5,9,10,17,18,29,30,38}` with `x = 0`: slack 2.

*Gaps.*
- Committees that split a cherry, for general tries, are `[T]`. The many-tree ceiling does not carry over (`[X]`, G2 block above), and the digit
  inequality through a touched cherry is open.
- The shape of an even tie (nested, case S) is `[T]`, on 228 of 228 and 38 of 38. The exact depth `g_κ` is also `[T]`.
- The bound after one round is `[P]` when `F*` is in the pair or its rescue family lies outside the pair, and `[T]` otherwise.
- Second rounds are open, and so are configurations with several lone points.

**Ties with one lone point `[P]` / `[T]`** (harness `experiments/o026ql_general_trie.py`, claims 8–10). Write `a(S) = min_c (ε_c + w_c)` for a
side `S`. The least family at a node of level `d` is then `2^{d+2} + a(S₀) + a(S₁)`.

*Picture.*
- Masses only fall, or rise by one digit, at a split. So two families can tie only when one sits inside a side of the other and the near
  side's cheapest class reaches both. This is a near-twin.
- The pair differs by one cherry moved across level `κ`. Its parent point gives `T^{2^κ}`, and the lone point's pair deviation gives
  `T^{2^{κ+1} − 2^{m+1}}`. These cancel exactly when `m = κ − 1`, leaving the odd `T^{2^{κ+1} − 1}`. So the depth is `g_κ`.
- A resolved group can only meet a family higher up the same path. So the levels fall from round to round, and the depths are distinct binary
  digits: a carry chain.

*Statements.*
1. `[P]` On one side, different classes have different masses. So two tied families never share a node.
2. `[P]` If `x` lies above `N` and `N′` is inside its side `S`, then `a(S) ≤ V(N′)/2 − 2^{d+1}`. So a disjoint tie with `x` above the meeting node is
   impossible. `[T]` Every even tie is nested, with `x` above, and the inner family carries the near side's class (case S).
3. `[P]` At a two-way tie, bit `κ + 1` is absent from both outer code weights.
4. `[P]` *Two-term identity:* `y(P)(y(P)+y(X))² + y(Q)(y(Q)+y(X))² = c·[(c + y(R) + y(X))² + D_{P−Q}²/T]`, with `c = y(P) + y(Q) = D_{P−Q}·y(R)` and
   `R = parent(P+Q)`. Hence, in case S, a near-twin pair cancels by exactly `g_κ`.
5. `[T]` A second round is a near-twin at a strictly smaller level (`[X]` as stated: rounds form a tournament, see "Later rounds" below).
   `[P]` If every round is such, the total depth is
   `Σ g_{κ_j} ≤ 2^{κ₁+1} − 1`, which lies within the slack of the one-round bound. So the law survives any number of rounds.

*Proof.*
1. An `x`-free side has a single `m`, and `ε + w_c ∈ [2^β + 2^{m+1}, 2^{β+1} + 2^{m+1})`. On `x`'s side the lowest bit of the mass is `m + 1`,
   or the mass is odd.
2. At a split, `a(U) ≤ a(U′) + f_ℓ`, and the terms `f_ℓ = 2^ℓ` along the path sum to less than `2^{d′+1} − 2^{d+1}`.
3. The tie equation mod `2^{κ+2}` makes the two bits equal. If both were set, the two families at the sides' tops would average to `F_out` and
   tie it, giving a third tied family.
4. The left side is `c(c² + y(P)y(Q) + y(X)²)` in characteristic 2. The product law `y(P)y(Q) = y(R)² + D²/T` gives the right side.
   - The moved cherry's factor in `F_out/F_in` is `(u/v)·((u+w)/(v+w))²`.
   - Below the midpoint (`v₂(Q − X) ≤ l − 2`) its even part has order exactly `2^l`.
   - At the midpoint its odd part has order exactly `2^{l+1} − 1`.
   - Every other factor starts at `2^{κ+1}`, by 3 and the cross-term margin. ∎

*Example.* `{0,1,7,9,33,39,71,73,103,129,135,137,161,167,199,201,231}` with `x = 0` has a two-round chain with `κ = 3`, then `1`:
`ord σ₅ = 388 + 8 + 3 = 399`, against `e_C + W_even − 1 = 491`.

*Gaps.* Disjoint ties with `x` below the meeting node, nested ties with `x` below the outer node, and case S are now proved by the shape
theorem below. The structure of later rounds is `[T]`, on about 900 ties and 196 two-round chains.

**The shape of even ties with one lone point `[P]`** (harness `experiments/o026ql_general_trie.py`, claims 11–13).
- Group the cherries by `x`-depth `m` into slots `T_m`, the subtrees hanging off `x`'s path.
- Let `α_m` be a slot's least mass and `h_m` its least inner family.
- The family at `x`'s branch node of level `m` is `P_m = 2^{m+2} + α_m + μ`, where `μ` is the least `α` among the slots below.

*Picture.* An inner family of a slot is `0 mod 2^{m+2}`. A path family reads like a binary word, in three cases:
- with no cascade, its lowest bit is `m + 1`;
- with one cascade, it is odd;
- with two cascades, it is never least, because a used cascade makes the slot's top family cheaper.

So an odd-led extra can only flip a parity or move one digit at `m + 1`. Every mixed tie leaves a stray digit, or forces a smaller family.

*Statements.*
1. `[P]` A class's masses fill `[2^β + 2^{m+1}, 2^{β+1} + 2^{m+1})`. Also `h_m ≥ 2α_m + 2`, with equality at the slot's top when `α_m` uses the
   cascade.
2. `[P]` Every two-way tie at `m*` is nested, with `x` above the outer node, and the inner family carries the near side's least class (case S).
3. `[P]` The resolved pair's partner at `L + g_κ` is not a path family above or beside the outer node. `[T]` It sits above that node with `x`
   above it, and the families strictly between `L` and `L + g_κ` sit above it too.

*Proof.*
1. `w_c < 2^β` by the binary-word lemma. Descent inside a slot adds `f_ℓ` along the path, with an extra `≤ 2^t − 1` only at `t = m + 1`.
2. Path against path: the residues mod `2^{m_i+2}` differ: `2^{m_i+1}` against `0`, or `2^{m_i+1} − 1` against `−1`. A one-cherry exception would
   need `μ ≤ 0`.
   Path against slot: the signatures differ, or `P_k ≤ 2^{m_k+2} + (h_k − 2)/2 + (P_i − 2^{m_i+2})/2 < m*`.
   Slot against slot: `h_j ≡ 0 mod 2^{m_j+3}` forces `T_j`'s top family with an odd number of digits `2^{m_j+2}`, which equal halves of one
   class cannot give. Otherwise `P_j ≤ m* − 1`.
   Case S: within an `x`-free subtree the least class is the lighter half's, by the range in 1, and descent puts the inner node on the light
   path.
3. Residues, the size of a one-cherry slot, and parity. Beside the node, the slot's own path family is `< L + g_κ`. ∎

*Gaps.* The structure of later rounds is `[T]` (196 two-round chains, none with three rounds). The shape theorem for the second minimum needs
comparisons that avoid the resolved pair.

**Later rounds with one lone point: a tournament on `x`'s path `[P]` / `[T]` / `[X]`** (harness `experiments/o026ql_general_trie.py`, claims 14–16).

*Picture.*
- A resolved pair is the tied family with its moved cherry carried to the 2-adic midpoint of its two positions, times one chord direction at
  the meeting level `κ`. So a group is a family of a virtual configuration `K′`, with one extra digit `g_κ` at the virtual level `κ`.
- `K′` is not a configuration of cherries, but it keeps the three things the shape theorem uses:
  - the side masses are unchanged;
  - descent holds, with `V(O) = V′(O) − g`;
  - the signature gains exactly `g_κ`.

*Statements.*
1. `[P]` *Virtual cherry.* Let `P − Q = 2^ℓ·odd`, with `x` at depth `μ ≤ ℓ − 2` from `Q`. Then
   `u(u+w)² + v(v+w)² = D_{P−Q}·y(R)(y(R)+w)²·(1+δ)`, where `R = parent(P+Q) = Q + 2^{ℓ−1}·odd`, `v₂(R − X) = μ` and
   `ord δ = 2^{ℓ+1} − 1 − 2^{μ+1} ≥ 2^ℓ`.
   - With the near-twin factorisation this gives `G = T^{2^κ}F′(1 + O(T^{2^κ}))`.
   - `[T]` Against `T^{2^λ}` times its outer family, a group's factor has odd part of order `2^λ − 1` and even part of order `2^{λ−1}`: one point
     moved by `2^{λ−1}`.
2. `[P]` *Signatures.* In slot `T_m`, a family at level `λ` is `≡ 2^{m+2} mod 2^{λ+1}`, and a group sitting at level `λ` is `≡ 2^{m+2} + g_λ`.
   - So when items at nested path nodes tie, the outer item is a fresh least family, and two items at one node never tie.
   - Each group climbs `x`'s path with strictly decreasing levels and stays below its first tie value plus `2^{λ+1} − 1`: a binary word.
3. `[P]` *Dead families* never reach the minimum:
   - families inside `O₁` (`≡ L mod 2^{κ₁+1}`);
   - second families at a path node;
   - families off the path below `Q_i` (`V ≥ 2V_i − L` by descent);
   - path nodes a group skipped.
4. `[T]` *Later depths.* Every merge has depth `g_λ` and certificate exactly `2^{λ+1} − 1`, on 61 series merges, 31 of them with a group. At
   consecutive levels the group's relocation factor supplies the unit the new moved chord cancels.
5. `[P]` *Law reduction.* If `F*` is off `x`'s path at level `λ`, its slack is `≥ 2^{λ+1} − 1`, and once absorbed its group grows by at most
   `2^{λ+1} − 1`. So `ord σ₅ ≤ e_C + W_even − 1` whenever the process ends odd. This assumes the later depths and that no tie crosses slots
   (`[T]`: none in 4,165 merges). An `F*` on `x`'s path is never absorbed.
6. *Retractions.*
   - `[X]` "A second round is a near-twin at a strictly smaller level" (the Ties block above) is too strong. A later tie need not contain the
     last group (case B).
     - Example: in `CB27` (`N = 27`, `x = 0`) the first pair ties at 516 and would resolve at 532. A fresh pair above it ties at 524 and
       resolves at `527 = ord σ₅`.
     - The rounds form a tournament on `x`'s path, and each group is a carry chain.
   - `[X]` "An even tie at `m*` is a nested pair" (Theorem 27.16, statement 6) holds for two-way ties only. A perfect sub-cube gives 4-way and
     8-way ties: in `MW17` (`N = 17`) the face at `(2,2)` ties with three families inside the sub-cube `14 + {16, 32}`. `[T]` Split into nested
     pairs, deepest outer node first, they resolve consistently (15 of 15 by series).

*Gaps.* Group-merge depths, ties across slots, multi-way ties, and an absorbed cap.

**Ties with one lone point, completed: merge depths, slots, multi-way ties `[P]`** (harness `experiments/o026ql_general_trie.py`, claims 17–19).

*Picture.*
- To relative order `2^{d+1}`, a family is a product of:
  - two virtual-cherry factors `Φ(C) = y(C)(y(C)+y(x))²`, at the centres of its sides' least cubes;
  - a chord to the fourth power;
  - pure `T`-powers.
- A merge compares two such products. Their centres agree mod `2^{λ+1}` except for one point moved by `2^λ`, and the tie equation fixes that
  parity.
- So every merge is a first-round near-twin, and the group is again such a product, with the moved point at the 2-adic midpoint. This makes the
  virtual configuration `K′` exact.

*Statements `[P]`.*
1. *Factor lemma.* With `x` above the node and cherry levels `≥ d + 2`: `F = T^k·Φ(C₀)Φ(C₁)·(y(P₀)+y(P₁))⁴·(1 + O(T^{2^{d+1}}))`.
   - The cube sums are exact: `Σy = ΠD_δ·y(C)`, and `Σy³ = ΠD_δ·[y(C)³ + (ρ−1)·y(−3C−1)/T]`, from `y_a³ = (y_{−3a−1} + y_a)/T`.
2. *Relocation lemma.* For `v₂(a−b) = v ≥ 1`, `y(a)/y(b) − 1` has odd part of order `2^{v+1} − 1` and even part of order `2^v`. The proof is by
   induction, using `D_{2^v n} = D_n^{2^v}`.
3. *Merges.* Let an item at level `ι` meet the fresh family at level `λ`.
   - The outer family has `β ≥ λ + 2`, by descent.
   - Mod `2^{λ+1}`, a centre is its side's prefix `+ 2^λ·[λ+1 ∈ J*]`, and a group's relocated point adds `2^λ` exactly when `ι = λ + 1`.
   - The tie mod `2^{λ+2}` gives `bit_{λ+1}(w_far) + bit_{λ+1}(w_near) ≡ [ι = λ+1, group]`.
   - So exactly one centre moves, and `F/I = M(C_F, C_I)·(1 + O(T^{2^{λ+1}}))`. The depth is `g_λ`, the certificate is `2^{λ+1} − 1`, and the new
     group is `T^{2^λ}·F·Φ(R′)/Φ(C_F)·(1 + O(T^{2^λ}))`, with `R′ = parent(C_F + C_I)`.
   - Case S is not used anywhere, including in round 1.
4. *No tie across slots.* `h_s ≥ 2a₀ + 2^{s+3}` and `α_s ≤ a₀ + c_s(2^{s+2} − 1)`. A cascaded slot is inert: its minimum is attained by a full
   binary tree of `2^{r+1} − 1` families, an odd number.
   - Two slots `k < k′`: `P_k ≥ max(h_k, h_{k′})` forces both slots to be cascaded, and their two inert minima differ mod `2^{k+3}`.
   - Against `P_l` with `l > k`: `P_k ≤ P_l − 2^{l+1} + 2^{k+2} − 1`.
   - Against `P_l` with `l ≤ k`: the signatures differ. A two-cascade `P₀` lies above two inert minima, and the one-cherry exception fails by size.
5. *Multi-way ties.* Tied nodes are closed under meets, so the deepest-first split always finds a nested pair, and each pair is a merge as in 3.
   - In `MW17` the twin diagonals sum to 1192, the merged tree's deeper diagonal, which leaves the pair `(2,2), (4,14)`.
   - Taking deepest pairs first gives a different pairing, and both reach `1167 = ord σ₅`.

*Consequence.* With one lone point the resolution is a tournament on `x`'s path inside one slot, and every merge is exact. So
`ord σ₅ ≤ e_C + W_even − 1`, except in two cases, both `[T]`:
- split committees lying between `m*` and the final value: none in 80 tie sets, least margin 97;
- an absorbed cap of the both-sides-used case.

*Checks `[T]`.* The factor lemma held on 327 families, the merge statements on 2,944 series merges, the slot statements on 8,000 runs, and 16
multi-way ties were found, 8 of them checked by series.

**The cap and the split part at a tie `[P]` / `[T]` / `[X]`** (harness `experiments/o026ql_general_trie.py`, claims 20–21).
- *The cap is never absorbed `[P]`.* In the both-sides-used case, the least-energy family's far class has the least `β` in the far slot, because
  swapping in any other far cherry costs energy. So it is the slot's least class, and it uses the odd-led direction. The far slot is therefore
  cascaded and inert, and the cap is its minimum `2α + 2`. It stays an item to the end, so the process ends at or below it after any number of
  rounds.
- *The split part at a tie.*
  - `[X]` The G2 digit bound need not exceed a tie's final value. In `SP17`
    (`J = {0, 2, 8, 10, 14, 18, 22, 24, 26, 30, 50, 86, 98, 152, 392, 398, 414}`, `x = 0`), the tie at `m* = 104` resolves at 111. The split families
    on three cherries of the inner node have digit bound 108, though their exact order is 136.
  - `[P]` Theorem 24.2 applied per type, with its matching (a chord between the two half-open points is paid only once), gives these types
    120, 112 and 120.
  - `[P]` A split family touching no absorbed cherry lies above the final value, because its comparison family is still live.
  - `[T]` For split families touching the tie: outside the inner node the digit bound suffices; inside it, the larger of the two bounds does.
    There were no failures in about 60,000 families.
- *Consequence.* With one lone point, `ord σ₅ ≤ e_C + W_even − 1` holds at every tie, given that the split part lies above the final value. That
  condition is `[P]` away from the tie and `[T]` at it.

**The split part inside a tie's inner node `[P]` / `[T]`** (harness `experiments/o026qj_two_tree_cap.py`, claims 28–29).

*Picture.* Seen from inside the inner node `N₂`, the lone point `x` is at infinity: all four committee points sit at the same depth from it.
- Their chords to `x` give one common factor `G⁴`, with `G = y_x + y_c`. What remains is a four-point problem on `N₂`'s cherries with no lone point.
- In `x`-centred coordinates each cherry norm is `N_c = G² + G·ε_c + n_c`. The digit bound charged these at `2μ` term by term, but the `G²` parts
  cancel exactly; they are the Plücker pair `Ω₁₄M₂₃` / `Ω₃₄M₁₂`.
- One level down, the `x`-free split family is one fold up against the closed pairs through its classes, so it gains a full chord `2^{f+1}`.

*Statements.*
1. `[P]` *Per type.* With `K` full, `u` and `w` half-open, and `G = y_x + y_k`: the `G²` parts cancel exactly, leaving `G⁴·ε_K ε_u ε_w·det₃`, where
   `det₃ = V(ε_K, ε_u, ε_w) + n_u(ε_K + ε_w) + n_w(ε_K + ε_u)`.
2. `[P]` *Class sets.* The `x`-free family is `Φ₀ = det[[P₁, P₁², P₃]]` over the three class sets, for any centre. `[T]` If `x` lies outside the trio's
   upper node, then `ord(family) = 4μ + ord Φ₀`.
3. `[P]` *Margin, for a single-cherry full class.* Expand along `x`'s row: `family = G⁴Φ₀ + G³·Moore + G²·D134 + G·D234 + R₀`, with `R₀ = 0` for a
   single cherry centred on it.
   - A four-term case table, using the class masses, the bivector bound with the centre as pole, and the union rule, puts each term of `Φ₀` at
     least `2^{f+1}` above the closed `x`-free families at the upper node.
   - Every lost power of `G` pays `≥ 2^{f+1} > μ`.
   - Hence `ord(family) ≥ m* + 2^{f+1} ≥ m* + 2^{d₂+1}`.
   - The tie's final value is `≤ m* + 2^{κ₁+1} − 1 < m* + 2^{d₂+1}`, so the split part inside `N₂` lies above it.
   - This replaces the `[T]` dichotomy above, inside `N₂`.
4. *Named set `SP17`.* `Ω₁₄M₂₃ = Ω₃₄M₁₂ = 108`, and their sum has order 138. The family is `136 = 4·2 + 128`, with `128 = ord Φ₀`, against
   `ord σ₅ = 111`.

*Gaps.*
- The remainder `R₀` when the full class has several cherries `[T]`.
- Split families touching the tie outside `N₂` (the digit bound suffices there, `[T]`).

**The split part at a tie, completed within one slot `[P]` / `[T]` / `[X]`** (harness `experiments/o026qj_two_tree_cap.py`, claims 30–31).
1. *`R₀` for a full class of several cherries `[P]`.*
   - The full class's own row `R₀` is the split family seen from the centre `z`. In the `5×5` determinant, the row `x + k` splits into a `G`-row and a
     `d_k`-row, so `R₀ = Σ V(z, K, p, q)`.
   - Put `z` on a cherry of the class across the full class's node. Then the full class is a single `z`-class at depth `s`, and the bivector bound
     keeps its code weight. The one-lone digit bound with `z` as the lone point gives `R₀ ≥ min(CL₁₃, CL₂₃) + 2^{f+1} + 4μ`.
   - So the margin of claim 29 holds for every full class.
   - `[X]` Centring on a cherry of the full class itself loses that class's code weight. Example: `B = {1,3}` with `z = 1` gives order 8, against
     10.
2. *Families touching a tie, all three classes in one slot `[P]`.* Here `x` lies outside the trio's upper node, so it is at infinity for the trio,
   and the family is at least `F + 2^{f+1}` for a family `F` at that node.
   - If `F` is still live, then `F ≥` the final value.
   - If `F` was absorbed, it merged at some level `λ ≤ f`, so the final value is at most `F + 2^{λ+1} − 1`.
   - Either way the split family lies above the final value. This covers `N₂`, `N₁` and the rest of the tie's slot.
3. *Trios across two slots `[T]`.* A route through the outside class is live, because no tie crosses slots. The open case is a route through an
   absorbed family inside the slot. There the digit bound beat the final value in all 7,119 scratch families.

*Consequence.* With one lone point, the law at ties is `[P]` except for two-slot trios whose route goes through an absorbed family.

*What carries over beyond the basic model:* the row identity, the pole form, the product law, linear loss with pairing, and the parity of
deeper diagonals. *What does not yet:* the case tables, which use the basic model's slot facts (one lone point, two perfect trees,
`t ≥ κ + 1`, `β ≥ t + 2`). Open: several lone points (a parity version of the odd-led residue), demoted (non-perfect) cherries, more than two
trees, and a recursion-level form of the cap. The top step of the condensation recursion does not track the families one to one `[T]`.

**What the uniform law would give for lemma (S) `[T]`.**
- Read as a skeleton bound, the law says `skeleton ≤ (ẽ − e_min) + W_even − 1`. Exhaustive maxima over tree shapes (ticks, ×4):

  | level `n` | max of `(ẽ − e_min) + W_even − 1` | true max skeleton, `N = 7 … 21` | excess target `2n − 16` |
  |---|---|---|---|
  | 64 | 92 (`= 2n − 36`) | 44 … 80 | 112 |
  | 128 | 220 (`= 2n − 36`) | 92 … 200 | 240 |
  | 256 | `≥ 452` for `N ≤ 21` (`2n − 36` needs `N ≥ 33`) | 188 … `≥ 400` | 496 |

- `max(ẽ − e_min) = n/4 − 6` at all three levels.
- So the conjectured law bounds the skeleton by `2n − 36` ticks, uniformly in `N`, 20 below the excess target. This is a two-turn bound,
  however.
- The framework's route to `2n − 16` splits the excess as (S) `skeleton ≤ n − 20` (seven-point seeds) plus (U) `u ≤ n + 4`. For `N ≥ 9` even
  the true skeleton exceeds `n − 20`: `5n/4 − 8` at nine points, and 200 ticks at seventeen points and level 128. A skeleton near `2n`
  leaves almost no room for the lift part `u`.
- So for `N ≥ 9` the accounting must use the excess directly (framework §173: at nine points `u = 0` except on three-pair seeds), not the
  seven-point split. The model is exact only below `3n/4`, so values above that are model values.

**What the proved law gives for lemma (S), recomputed with `e_C` `[T]`** (harness `experiments/o026ql_general_trie.py`, claim 22). The table
above used `ẽ`, while the proved law uses `e_C ≥ ẽ`.
- Conventions: at level `n` the points lie in `[0, n/4)`, and 1 tick = 4 `T`-units.
- Method: exhaustive over tree shapes, by a dynamic programme on the trie, checked against brute force.

| level `n` | max of `(e_C − e_min) + W_even − 1` | true max skeleton, `N = 7 … 21` | excess target `2n − 16` |
|---|---|---|---|
| 64 | 92 (`= 2n − 36`), 230 shapes | 44 … 80 | 112 |
| 128 | 220 (`= 2n − 36`), 26,795 shapes | 92 … 200 | 240 |
| 256 | 468 for `N ≤ 21` (6.76 million shapes); `2n − 36` needs more points | 188 … `≥ 400` | 496 |

- `max(e_C − e_min) = n/4 − 6` `T`-units.
- `ẽ = e_C` on every shape checked: all of level 64, and 1,500 sampled shapes at level 128. So the proved floor reproduces the old table exactly.
- Hence the proved law bounds the skeleton by `2n − 36` ticks at levels 64 and 128, 20 below the excess target.
- It is still a two-turn bound. For `N ≥ 9` the accounting must use the excess directly, so lemma (S) in the framework's split is not obtained.

### 27.5g The Artin–Schreier coordinate `[P]` / `[T]` / `[C]`

**Picture.** Put every configuration on one line, `z_j(v) = C_j + v·D_j`. At `v = u` the points are the roots `√y_j`, and at `v = ω` the
folded roots. The line meets the two roots of `v² + v = 1/T`, which are `1/π` and `1 + 1/π`. There it passes through the geometric points
`x^j` and their reflections `x^{−j}`. Measure from the first root, `ε = v + 1/π`. The fold points are `ε = π^{−1/2}, π^{−1/4}, π^{−1/8}, …`,
so each fold appends one binary digit to the exponent of `ε`. At `ε = 0` sits the geometric minor, which folds by pure Frobenius. So a fold
is Frobenius plus one sine bit.

**Statements** (harness `experiments/o026qi_dilation_every_odd_n.py`, claim 11). Let `m = |K| − 2k`.
- `[P]` *Coordinates.* `C_j + D_j/π = x^j`, `u + 1/π = π^{−1/2}` and `ω + 1/π = π^{−1/4}`. The `m`-th fold point is `1/π + π^{−2^{−m−1}}`.
- `[P]` *One series.* `G_k(K) = M_K(π^{−1/2})` and `Φ_k(K) = M_K(π^{−1/4})`, where `E_n = 1 + x^{−n}` and
  `M_K(ε) = Σ_S Π_{j∈S} x^j(1 + εE_{2j}) / Π_{j∈S, l∉S} (x^j + x^l)²(1 + εE_{j+l})²`.
- `[P]` *Geometric minor.* `Γ_k(K) := M_K(0) = s_{δ_m}(x^K)/V(x^K)`, with `δ_m` the staircase. For `σ₅` this is `δ₅ = (4,3,2,1,0)`, the
  `s_{4321}` of §9. It folds by Frobenius: `Γ_k(2K) = Γ_k(K)²`.
- `[P]` *Staircase polynomial.* `S_K(ρ) = s_{δ_m}(x^K + ρx^{−K})` has degree `C(m,2)`, which is 10 for `σ₅` at every `N`. Its committee
  form is `Σ_B Π_{a<b∈B}(x^a + x^b)(1 + ρx^{−(a+b)})`, and each committee's zeros `x^{a+b}` sit at `ord(1 + ρ) = 2^{v₂(a+b)}`.
- `[C]` **(Γ).** `ord G_k(K) = ord Γ_k(K)`, except when `|K|` is odd and `L = ord G_k(K)` is odd; then `ord Γ_k(K) ≥ L + 1`. Also **(Γ-par)**:
  `ord Γ_k(K)` is even whenever `|K|` is odd.
  - `[X]` (Γ-par) is false: `K = {−18,−15,−9,−5,3,5,6,10,13}` with `k = 1` has `ord Γ₁ = −27`, which is odd, while `L = −31` and `θ = 1/2`.
    Two more counterexamples, at `N = 13` and `N = 15`, have `ord Γ − L = 4`. No reduction used (Γ-par).
- `[C]` **(Z), zero picture.** Every zero of `S_K` has `ord(1 + ρ) ≥ 1`, except for an odd sine-led set, where exactly one Galois pair
  escapes to `ρ ~ π^{±2^j}` with `j ≥ 1`.
  - `[X]` The power-of-2 form is false: the escaped order `h` can be 0, 2, 3, 8, 10 or 14 (19 sets), always with `ord Γ − L = 1 + h`. The four sets
    first checked happened to have `h = 2^j`.

**Proofs.**
- *Coordinates.* `t = π/q` with `q = √x = 1 + π^{1/2}`, so `u = q/π`. Also `√u = r/π^{1/2}` with `r = √q`, and `C_j = (x^{j+1} + x^{−j})/π`.
- *One series.* At `v = 1/π + ε` we have `z_j = x^j(1 + εE_{2j})` and `z_j + z_l = (x^j + x^l)(1 + εE_{j+l})`. Substitute these into
  `G_k = Σ_S Π_S z_j / Π_∂(z_j + z_l)²`; the same sum at the folded roots is `Φ_k`.
- *Geometric minor.* Laplace-expand along the `k` columns `√Z·Z^b`. With `W = √Z`, the alternant has exponents `{0,2,…} ∪ {1,3,…,2k−1}`,
  which is `s_{δ_m}(W)·V(W)`, and `V(Z) = V(W)²`.
- *Reductions.*
  - (i) (Γ) on even sets gives the flat law at every `k`: `L(2K) = ord Γ(2K) = 2·ord Γ(K) = 2L`.
  - (ii) (Γ) together with `0 ≤ θ ≤ 1/2` gives R(k) on odd sets. A cosine-led `K` cannot have a sine-led `2K`. For a sine-led `K`,
    `ord Γ(2K) ≥ 2L + 2`, so `L(2K) = 2L + 1`.
  - (iii) (Z) gives `θ = e/4`, where `e` is the number of escaped zeros, and `ord Γ − L = 1 + 2^j`. This is because no zero lies in the
    annulus `0 < ord(1+ρ) < 1`, so on both circles the order is `v(lc) + Σ min(ord β, ord β_i)`.
  - (iv) If `G_k` does not cancel, then `L` is the even committee floor and `θ = 0`.

**Checks `[T]`** (claim 11 and twins23). R(k) for all `k ≤ ⌊N/2⌋`, `N = 6`–`13`: 144 of 144. (Γ) 213 of 213, (Γ-par) 258 of 258, (Z) 92
of 92; on the four sine-led sets `ord Γ − L = 1 + 2^j` with `j ∈ {1, 3}`. The horizon tie of (C-a) survives at `ε = 0`, as a tie of
geometric minors: `−52 − 48` against `−50 − 50`.

**Gaps.** (Γ) at `k ≥ 2` is open; at `k = 1` it is the twist identity together with the floor of Theorem 27.11. (Γ-par) and (Z) are open at
every `k`, and the bounds `0 ≤ θ ≤ 1/2` at `k ≥ 2`. Route 3 does not need (C-a). The prize is not proved.

**The direction twist: where the `−1` and the parity of `N` come from `[P]` / `[C]`** (harness `experiments/o026qm_direction_twist.py`,
about 30 s).

*Picture.*
- The Box points `y_j` and the geometric points `x^{2j}` have the same chords up to a unit twist: `y_a + y_z = (x^{2a} + x^{2z})·ρ_{a+z}`, with
  `ρ_n = C_n/x^n = 1 + E_n²/π`.
- Move a cherry `{p, p+s}` by `δ`, with `ℓ = v₂δ < β = v₂s`. Each chord from a moving point to a fixed point gains a factor `1 + η`, where
  `η = E_δ²/(π x^n C_n)`. Its order is `2^ℓ − 1/2`: the tangent order minus one half.
- The cherry's two points pair off the linear terms: `η + η′` has order `2^ℓ + 2^β − 1`.
- The square survives: `ηη′` has order `2^{ℓ+1} − 1`, which is odd.
- So every direction is corrected by `1 + r·u`, with `ord u = 2^{ℓ+1} − 1` and `r` the number of fixed points. For `σ_m`, `r = m − 2 ≡ N (mod 2)`.
  **This is where the parity of `N` enters.**
- The correction matters only where the geometric digit has cancelled below `2^{ℓ+1} − 1`.
  - An ordinary direction has its digit at `2^ℓ`, so it is untouched.
  - At an odd-led direction (lone point at depth `ℓ − 1`), the geometric `2^ℓ` digits cancel. For odd `N` the twist then lands at exactly
    `2^{ℓ+1} − 1`. **That is the odd-led extra of Theorem 27.14, and it is the sine bit.** For even `N` it is invisible.

*Statements `[P]`.*
1. Chord twist: `ρ_n = 1 + E_n²/π`.
2. One move: the factor is `1 + η` with `η = E_δ²/(π x^n C_n)`.
3. Cherry pairing: `ord(η + η′) = 2^ℓ + 2^β − 1` and `ord(ηη′) = 2^{ℓ+1} − 1`.
4. Direction twist lemma: `ρ_box/ρ_geo = 1 + r·u + h`, with `ord h > 2^{ℓ+1} − 1`.
5. Jet midpoint lemma: for the jet `V(x, p, p+s)` with `v₂(x − p) = ℓ − 1`, `ord(ρ_geo − 1) ≥ 2^{ℓ+1}`, because the order-`2^ℓ` terms
   `x^δ + x^{2(p−x)}` cancel (`v₂(2(p−x) − δ) ≥ ℓ + 1`). Hence `ord(ρ_box − 1) = 2^{ℓ+1} − 1` exactly. This is a direct proof of the odd-led extra:
   it is the paired twist `ηη′`.
6. Direction transfer: Box and geometric directions have the same order below `2^{ℓ+1} − 1`. At an odd-led direction of `σ₅` (`r = 3`), the
   geometric order is strictly above the Box order.
7. Conditional (Γ): in the models of Theorems 27.13–27.16, assume two things: the code-weight formula holds for the geometric configuration,
   and the minimal word is unique. Then `L ≡` (the number of odd-led directions used) `mod 2`. Moreover the geometric weight is `≥` the Box
   weight, with equality iff no odd-led direction is used. So (Γ) holds in those models.

*Gaps.* Statement 7's inputs are `[C]`: the geometric copy of the cross-term bound and of the code-weight formula, and the case of two odd-led
directions in one minimal word. Also open: (Γ) outside those models (several lone points, general tries, split committees), even `N` beyond
the direction level, the escaped Galois pair, and (Γ-par).

**The geometric side is Lucas, and `σ₅` dilates with one lone point `[P]` / `[T]` / `[X]`** (harness `experiments/o026qm_direction_twist.py`,
claim 12).

*Picture.*
- Mod 2 a Vandermonde is a permanent. So the geometric minor is a 0/1 polynomial in `x`, and its order at `x = 1` is a Lucas code weight, for
  every `K`.
- In the geometric configuration a class set of cherries is exactly three Lucas sums of its positions, with multipliers 1, 2 and 3. At the
  odd-led top the `ζ^w` and `ζ^{w+1}` terms cancel, which is the midpoint cancellation made exact. The Box order then sits exactly one below the
  geometric one: `2^{t+1} − 1` against at least `2^{t+1}`.
- The family formula doubles everything except the odd-led digit, which becomes `2(2^{m+2} − 1) + 1`. So `value(2F) = 2·value(F) + u(F)`, where
  `u(F)` is the number of odd-led sides.
- A least family never has two odd-led sides, so `u ∈ {0, 1}`, and `u` is the parity of the value. **That is the sine bit, and it gives the
  dilation law directly.**

*Statements.*
1. `[P]` *Lucas formula.* `ord_π Γ_k(K) = w(E) − e(K)` for every `K`.
   - `E` is the multiset `{Σ_{i<m} i·g(i) : g : [0, m) ↪ K}`, taken mod 2.
   - `w(E) = min{n : #{e ∈ E : n ⊆ e} odd}`, where `⊆` is binary submask.
   - For an arithmetic progression `K = c + d·[0, N)` the hook-content formula gives
     `ord Γ_k = 2^{v₂d}·[Σ_{(i,j)∈δ_m} 2^{v₂(N+j−i)} − C(m,2) − Σ_{a<b<N} 2^{v₂(b−a)}]`. Every staircase hook is odd, and only progressions give
     a product formula.
2. `[P]` *Geometric subset sums.* For a class set with top split `t`, x-depth `m` and code weight `w` of `pos/2^t`:
   - geometric = Box if `t > m + 1`, or if `t = m + 1` and `w` is even;
   - geometric `≥` Box + 1 if `t = m + 1` and `w` is odd, which is exactly when Box uses the odd-led direction. Equality holds iff
     `C(o,2) + (w−1)/2 + c_{w+1}` is odd.
3. `[P]` *Double odd-led lemma.* A family with odd-led directions on both sides satisfies `2F = cap_far + cap_near + 2^{κ+3} − 4`, so it is
   never least.
4. `[P]` *Doubling.* `value(2F) = 2·value(F) + u(F)`, hence `m*(2K) = 2m*(K) + u(F*)`.
5. **Theorem 27.17 (`σ₅` dilates with one lone point) `[P]`, under (H1)–(H2).** Let `N` be odd and let `K` consist of one lone point and
   `(N − 1)/2` cherries in any trie (Theorem 27.16's model). Assume:
   - (H1) the least family value `m*` is attained an odd number of times;
   - (H2) committees that split a cherry lie above the least family, in both `K` and `2K`. This is now `[P]` for every trie with one lone
     point (G2, case (d) closed, §27.5f), and `2K` is again such a configuration. So the theorem needs only (H1).

   Then `skeleton(2K) = 2·skeleton(K) + (skeleton(K) mod 2)`, and the sine bit is `u(F*)`. The proof uses neither (Γ) nor clean pairs:
   - Theorem 27.16's exact order holds at `K`.
   - The least families double with the same odd count, so the exact order holds at `2K` as well.
   - `u* ≤ 1` by statement 3, and `m* ≡ u* (mod 2)`, because every other contribution is even.
6. `[T]` *(Γ) in the one-lone-point model.* Geometric equals Box iff the least family uses no odd-led direction; otherwise geometric `>` Box and
   `L` is odd. It held on 14 of 14 sets each way. The geometric family formula held on 3,233 + 450 families, and the geometric split part lay
   above `m*` on 420 of 420.

*Checks `[T]`.* The doubling law held on 10 of 10 series sets in the harness and 78 of 78 in scratch; the family formula doubled on 3,683 of
3,683.

*Gaps.*
- Theorem 27.17 needs (H1), an odd number of least families. Even ties resolve by the near-twin picture, with later rounds `[T]`.
- Several lone points and demoted cherries are open.
- The even-tie case rests on the round structure, which is `[T]`.

**Theorem 27.19 (`σ₅` dilates for every odd `N`, given an odd least count) `[P]`** (harness `experiments/o026qm_direction_twist.py`, claim 16).
Let `N` be odd and `J` = cherries plus a set `X` of lone points, `|X|` odd, in any trie. Assume:
- **(H1)** the least closed family value `m*` is attained an odd number of times.

Then `ord σ₅(2J) = 2·ord σ₅(J) + (ord σ₅(J) mod 2)`; equivalently `skeleton(2J) = 2·skeleton(J) + (skeleton(J) mod 2)`.

Two further inputs were open when the harness claim was written, and both are now proved:
- (H0) every closed family's order equals its formula value, at `J` and at `2J`: §27.5f, claims 20–25 of o026qj, all kinds;
- (H2) split committees lie above the least family, at `J` and at `2J`: G2 for every trie and any odd number of lone points.

*Picture.*
- Every `J` splits into cherries (mutual-nearest pairs) and `s` lone points, `s` odd. Doubling shifts every 2-adic depth by one, so it keeps cherries,
  lone points, classes and families.
- A family value is a sum of binary weights:
  - `2^l` at an ordinary level;
  - the residue-cut weight `2^{t+1} − 2^{e₂+1}`;
  - the genuine odd-led weight `2^{t+1} − 1`;
  - the even energies `e(X₃)`, `e(X₅)`, `ε_c` and `2^{d+2}`.
- Under `J ↦ 2J` everything doubles exactly except the genuine odd-led digit, which becomes `2(2^{t+1} − 1) + 1`.

*Proof.*
1. `[P]` *Doubling:* `value(2F) = 2·value(F) + u(F)` for every kind, where `u` counts the genuine odd-led weights.
   - For one-lone kinds this is Theorem 27.17's doubling in `J_x`.
   - For three-lone kinds the residue-cut weight is even and doubles exactly, while the odd-led weight gains `+1`. The minimising level set is
     unique, so `w_c(2B) = 2·w_c(B) + u`.
   - `e(2X) = 2·e(X)`.
2. `[P]` *Parity:* when `u ≤ 1`, `u ≡ value (mod 2)`. Every other ingredient is even: `β ≥ 1`, every level is `≥ 1`, and `e(X)` is even for `|X|` odd.
3. `[P]` *Least families have `u ≤ 1`.*
   - A one-lone family with two odd-led sides is beaten by its caps (the double odd-led lemma).
   - A three-lone family has one cube, so at most one odd-led level `t = m_max + 1`.
   - Five-lone families have `u = 0`.

   Hence `m*(2J) = 2m* + u*`, and the least families of `2J` are exactly the doubles of those of `J`, with the same odd count.
4. By (H0)–(H2), `ord σ₅(J) = m*` and `ord σ₅(2J) = 2m* + u*`. ∎

*Checks `[T]`.*
- On 583 tries with 3 or 5 lone points, exact orders equalled the formula at `J` and `2J` for 3,167 one-lone, 2,951 three-lone and 99 five-lone
  families.
- `u = 2` occurred 3 times, never on a least family.
- Dilation held on all 556 tries with an odd least count, and also on all 10 even-tie tries checked, which the theorem does not cover.
- The proof needs neither (Γ) nor clean pairs.

**Theorem 27.20 (`σ₅` dilates with even ties, one lone point) `[P]` / `[T]`** (harness `experiments/o026qm_direction_twist.py`, claim 17).
Let `J` be a one-lone trie with `N` odd. Let `V` be the final value of the resolution process (§27.5f), with multi-way ties split deepest
first, and assume `ord σ₅ = V` at `J` and at `2J`. Then the process of `2J` is the double of the process of `J`, and
`V(2J) = 2V + (V mod 2)`. Together with Theorem 27.19, `σ₅` dilates for every one-lone trie, whatever the least count.

*Picture.*
- A merge at level `λ` adds `g_λ`. Under `J ↦ 2J` this becomes `2g + [odd-led]`, so a merge depth doubles plus its own odd bit, just like a family
  value.
- All odd bits of a slot `T_m` live at one level, `m + 1`. Ties happen strictly below that level, among in-slot items, and those are even.
- So no odd bit ever enters a tie. The only odd bit comes from the last merge, at the slot's top node, and nothing merges after it.

*Proof.*
1. `[P]` *Depths double.* `value(2F) = 2·value(F) + u(F)`, and `g_{λ+1}(m+1) = 2·g_λ(m) + [m = λ − 1]`. Carry `u` through the process: for a
   group, `u = u(inner) + [odd-led merge]`. Then `value(2I) = 2·value(I) + u(I)` for every item.
2. *No odd bit in a tie.*
   - `[P]` An in-slot family sits at a node of level `λ ≥ m + 1` off `x`'s path. Its sides vary only at levels above `λ`, never at `m + 1`, so it
     has `u = 0` and an even value.
   - `[P]` Ties stay inside one slot, and path families never tie.
   - `[P]` A group with an odd-led merge sits at the slot's top node. There it can be neither the inner item nor the outer one.
   - Path families at the minimum have `u ≤ 1`. This is `[P]` at the first step, and `[P]` in later rounds by the cap lemma (claim 18a): a slot
     holding a cascaded class set resolves at or below its cap `2A + 2`, while a two-cascade path family costs `2^{d+2} + A₀ + A₁`, more than
     either cap.
3. `[P]` *The process doubles,* by induction on the steps:
   - the minimum at `2J` is `2·lo`, reached exactly by the doubles of the tied items;
   - the deepest-first order is preserved;
   - each merge corresponds to one at `J`, with the level and the slot both shifted by one;
   - `u(final) = V mod 2 ≤ 1`. ∎

*Checks `[T]`.*
- 99,348 formula-level process runs, all doubling exactly.
- Exact `σ₅` at `J` and `2J` on 11 tie cases: `R17` `399 → 799`, `MW17` `1167 → 2335`, `NT9` `103 → 207`.
- With several lone points, on 2,194 even-tie tries with exact `σ₅`, every tied family had `u = m* mod 2`, and `σ₅` dilated.
- `δ(2J) = 2δ + (δ mod 2)` for the resolution depth `δ`. Depth 1 occurs there, which the one-lone theory cannot produce. `[C]` for several lone
  points.

### 27.5h The Box side is Lucas, and (Γ) at `m ≤ 3` for every `K` `[P]` / `[T]` / `[C]` / `[X]`

*Harness `experiments/o026qm_direction_twist.py`, claim 13. Units: `box` and `geo` are the `π`-orders of `σ_m(y)` and `σ_m(x^{2K})`, and
`T`-orders are half of these. `α = w(E) = ord_{x=1} σ_m(x^K)`, so `geo = 2α`.*

**Picture.**
- *A Box node is a mirror pair.* `πy_v = Y_v = x^{−2v} + x^{2v+1}`, the chord between the exponents `−2v` and `2v + 1`, which `s ↦ 1 − s` swaps.
  In `√x` it is a cosine node, and the mirror tree hangs half a level above the whole tree of `K`.
- *Dickson injection form `[P]`.* Write `Y = u + x/u` with `u = x^{−2v}`. Then `u^i + (x/u)^i` is monic of degree `i` in `Y`, so mod 2
  `σ_m(Y) = Σ_g Π_{i≥1} Y_{g(i)}(x^i)`. Each rank `i` picks one of its node's two mirror points, at scale `i`.
  - The Box Lucas word is `E_Box = {Σ_i i·p_i : p_i ∈ {−2g(i), 2g(i)+1}}`, and `box + C(m,2) = w(E_Box)`.
  - The geometric word is the case where every rank picks the same point.
- *Twist count `[P]`.* Let `R_j = Σ_C V(x^C)·e_j(E_{a+b})` be the injection sum with `j` twisted chords. Then `σ_m(Y) = Σ_j π^{D−j}R_j(x²)`.
  - Even `j` gives `π^D U²` and odd `j` gives `π^{D−1}W²`, and these cannot cancel. So **`box = 2·ord U`**, with `U = R_0 + R_2/π + R_4/π² + …`.
  - An odd number of twists never sets the order. This is "the linear terms pair off", in binary.
  - The paired twist is a rank flip: `R_2 = C(D,2)·G + (D−1)·Λ_1 + Λ_2`, where `Λ_r` is the injection sum with rank `r` negated.
- *Galois acts as the binary superset sum `[P]`.* `σ(R_j) = Σ_{i ⊇ j} R_i`, where `σ` is `x ↦ 1/x`.

**Theorem 27.18 ((Γ) at `m = 2` and `m = 3`, every `K`) `[P]`.**
- Setup: `P = Σ_{v∈K} x^v`, `G = P³ + P(x³)`, `α = ord G`, `H = 1 + P·P̄` (a `T`-function of even order `h ≥ 4`), and `Z = xG + HP̄`.
- Statement: `box = geo` iff `h = α`; otherwise `box = 2·min(h, α) − 2`. Hence `box = geo` iff `box ≡ 0 (mod 4)` iff `L` is even, and
  `ord Γ − L = 1 + max(0, α − h)`, which is never 2.
- *Proof.*
  1. `σ₃(Y) = Ḡ(x²) + x³G(x²) + xH(x²)(P̄(x²) + xP(x²))`.
  2. The Galois parity test (`σf/f ≡ 1 + ord(f)·π mod π²`) gives `box = 2·ord Z − 2`.
  3. Norm identity: with `δ = G/P³` and `N = PP̄`, `δ + σδ + δσδ = (N³ + N(x³))/N³`.
  4. Since `x ↦ x³` sends `T` to `T + T³`, `ord(N³ + N(x³)) ≥ min(h + 4, 2h)`. So `α` odd forces `h ≤ α − 3`, and `h = α` forces `ord Z = α + 1`.
  5. At `m = 2` it is one line: `P + σP` sits two digits above `P`. ∎
- The invariant that works is Galois, not submask-minimality: the parity of the geometric cube defect against the norm defect.
- `[T]` Every step held on 20,000 random `K`.

**General `m` `[T]` / `[C]` / `[X]`.**
- `[T]` The same trichotomy holds with `HP̄` replaced by `R_2 + G`: `box = 2α` if `ord(R_2 + G) = α`, else `2·min − 2`. For odd `m`, `α` odd forces
  `ord(R_2 + G) < α`, and then that order is even. For even `m`, `ord(R_2 + G) = α`. Data: `m = 4, 5, 6, 7` on 4,475, 1,348, 326 and 2,664 sets.
  The census `box ≤ geo`, with equality iff `m` is even or `box ≡ 0 (mod 4)`, held on 90,359 of 90,359.
- `[X]` "`R_2 + G` is a unit times a `T`-function" is false for `m ≥ 5`: its order can be odd above `α`.
- `[C]` The general proof needs an `m`-analogue of the norm identity that controls `R_2 + G` below `α`.

**The uniform law as a binary statement `[T]` / `[X]`.**
- Everything is a Lucas weight: `e(B) = Σ_{pairs} w({a,b})` and `W_even = max_{|A| even} w(A)`.
- `[T]` The law `ord_T σ₅ ≤ e_C + W_even − 1` held on every horizon set:
  - the `W_even` set at `N = 17`: `68 ≤ 73`;
  - the plain-law counterexamples `J1` and `J2` of §24: `92 ≤ 123` and `140 ≤ 204`;
  - `2·J1`: `184 ≤ 247`;
  - the two-cube set: `68 ≤ 70`;
  - the near-twin and slack sets.

  It also held on 49,224 + 30,565 random sets.
- `[X]` The plain binary form `U(K)`: `w(E₅) ≤ e_C + W_even − 1` is false on sine-led sets. Example: `K = {9,12,21,29,33,38,39}` has `w(E₅) = 36`, while
  `e_C + W_even − 1 = 31` and `ord_T σ₅ = 27`.
- `[T]` **Binary core.**
  - On cosine-led sets, `w(E₅) ≤ e_C + W_even − 1`.
  - On sine-led sets, `ord_T σ₅ = min(w(E₅), w(F₅)) − 1 ≤ e_C + W_even − 1`. The flip word is `F₅ = {±(2g₂ − g₁) + 3g₃ + 4g₄}`: the injection
    energies with rank 1 or rank 2 negated, i.e. `R₂ + G`.
  - So the prize lemma's binary core is a statement about the minimal submask word over injections and their rank flips.

### 27.5i Five points of pairs: σ₅ as a squared-chord Hankel, and what (Γ) at `m = 5` needs `[P]` / `[T]` / `[C]` / `[X]`

*Harness `experiments/o026qm_direction_twist.py`, claim 14.*

**Picture `[P]`.** For `N` odd and any nodes `z`, `σ₅` is a `2×2` Hankel determinant over pairs:
- `σ₃ = A₁` and `σ₅ = A₁A₃ + A₂² = Σ_{p<r} c_p c_r (q_p + q_r)²`. The pair `{a, b}` has weight `c_ab = z_a z_b (z_a + z_b)` and is placed at
  `q_ab = z_a² + z_a z_b + z_b²`.
- In power sums: `A₁ = S12`, `A₂ = S14` and `A₃ = S16 + S25 + S34`, where `S_uw = Σ_{a≠b} z_a^u z_b^w`.
- So `m = 5` is "`σ₂` with squared chords" on the configuration whose points are the pairs of `K`.
- At the Box nodes, `A₁` is exactly the `m = 3` Box of Theorem 27.18.
- Every `A_k(Y)` has odd order (twisted Galois), so `A₂²` sits at `2 mod 4`. Hence (Γ) at `m = 5` reads: `box = geo` iff `ord σ₅(Y) ≡ 2 (mod 4)`.
  `[T]` This held on 90 of 90 Box sets.

**Statements.**
1. `[P]` *Pair-moment form.* `σ₅ = S12·(S34 + P·S15) + S14²` is the matching expansion of `s_{4321}` mod 2, with `P·S15 = S16 + S25`. `[X]` The
   `3×3` pair Hankel is not `σ₇`.
2. `[P]` *Flip words.* `R₁ = L1` (rank 1 negated) and `R₂ = G + L1 + L2`, with
   - `G = S12(S34 + P·S15) + S14²`;
   - `L1 = S12·S14 + P·H·S25 + Q·P₃·S12²`;
   - `P·L2 = N·Q·S12·S14 + H·S34 + H²·S25`.

   So the flip word `F₅` is an `m = 3`-word part (`S12 = G₃`) plus a norm part (`H`).
3. *The `m = 5` norm identity.*
   - `[X]` The middle coefficients of `Φ₅(ρ)` are not norm defects alone: they are nonzero at unit norms.
   - `[P]` Modulo the norm relations `N_s = 1` (`s = 1, 3, 5, 7`), they all vanish at `G₃ = P³ + P₃ = 0`; killing `e₅` or `e₇` instead does not
     suffice. So `σ₅(Y) = Ḡ₅(x²) + x¹⁰G₅(x²) + (norm-defect terms) + (multiples of G₃)`.
   - `[P]` Every two-point defect satisfies the `m = 3` bound `ord ≥ min(h + 4, 2h)`.
4. `[P]` *Reduction at every odd `m`.* Write `ψ_j = ord R_j`. Then `box = 2·ord U` with `U = Σ_i R_{2i}π^{−i}`, and (Γ) follows from three
   statements:
   - (A) `ψ₂ ≠ ψ₀ + 1`;
   - (B) `min(ψ₀, ψ₂)` is even;
   - (C) `ψ_{2i} − i > min(ψ₀, ψ₂ − 1)` for `i ≥ 2`.

   Given them, `box = 2·min(ψ₀, ψ₂ − 1)`, and `box = geo` iff `ψ₂ ≥ ψ₀ + 2`. `[T]` (A), (B) and (C) held on 2,258 sets at `m = 5` and 1,277 at
   `m = 7`. Superset parity `[P]`: in the cluster regime, `ψ₀` is odd iff `ψ₁ = ψ₀ + 1`.

**What resists `[C]`.**
- (B) is equivalent to "the rank-1 flip word `L1` is never exactly one digit above `G`", and (A) says the same for `R₂`.
- At `m = 3` both held because `L1 = P·H` and `R₂ = G + Q·H` are norm defects times units. At `m = 5`, `L1` carries `S12 = G₃`, and
  `α₅ ≫ α₃`. The `G₃` part cancels against the `H` part, since `e₃ ≈ H`. In Hankel terms, `A₁A₃` ties `A₂²` in 235 of 284 normal sets.
- The missing input is a relation among the two-point defects `d₁₂, d₁₄, d₃₄, d₁₅`, coming from the Adams operations `x ↦ x^s` (`s` odd), which
  are valuation-preserving automorphisms of `F₂[[π]]`:
  - `x⁵ = x·x⁴`, `x³ = x⁻¹·x⁴` and `x⁷ = x⁻¹·x⁸`;
  - concretely, `d₃₄ ≈ d₁₅` and `d₁₂·t ≈ d₁₄²`.

  This is a relation among the dilated measures `δ_{sK}`, not a norm relation.
- So (Γ) at `m = 5`, and with it the `σ₅` dilation law at every odd `N`, remains `[C]`. It rests on (A) and (B).

### 27.5j The θ-calculus on the Adams operations `[P]` / `[T]` / `[X]` / `[C]`

*Harness `experiments/o026qm_direction_twist.py`, claim 15.*

**Picture.**
- On `F₂[x^{±1}]` the Hasse operators are projections onto binary digits of the exponent:
  - `θ = x d/dx` keeps the odd exponents;
  - `θ_j` keeps the exponents that contain `j` as a binary submask;
  - `θ_i θ_j = θ_{i|j}`.
- So an Adams operation expands digit by digit, `ψ₅f = Σ_j θ_j f·π^{4j}`, and `θ` commutes with every `ψ_s`, `s` odd.
- The log-derivative `ℓ = θ log P` linearizes every defect: `θ log ε_s = (ψ_s + 1)ℓ` and `θ log N = ℓ + σℓ`. It is itself Artin–Schreier:
  `ℓ + θℓ = ℓ²`.
- Parity in `θ` form: `ord f` is odd iff `ord θf = ord f − 1`. In binary, `α` is odd iff the odd energies have Lucas weight `α − 1`. At `m = 5`
  these are the injections with `g(1) + g(3)` odd.

**Statements.**
1. `[P]` *Digit projections and Hasse–Taylor.* `ord θf` is always even, and the parity test above holds.
2. `[P]` *Linearization.* `θ log ε_s = (ψ_s + 1)ℓ`, `θ log N = ℓ + σℓ` and `ℓ + θℓ = ℓ²`.
3. `[P]` *Binary parity form.* `α` is odd iff `w(E_odd) = α − 1`.
4. *The second Hasse term.* `[X]` Its order need not be even: `θ₂(π³) = x²π` has order 1. This refutes a step proposed for (A)/(B). `[P]` On
   odd-exponent series `θ₂ = θ₃`, which does have even order.
5. *Where the parity of `α₅` is decided.*
   - `[P]` `θG′ = Nm + Sh`, where `G′ = σ₅/P¹⁰`, `Nm` is a norm part and `Sh` is a Hasse-shift part.
   - `[T]` Odd `α₅` is rare: 10 of 26,205 random sets, against 496 of 26,205 for `m = 3` and 56 of 21,002 for `m = 7`.
   - `[T]` Odd `α₅` is always deeply sine-led: `ψ₂ = α₅ − 11` on all 12 sets found, so `ord Γ − L = 12`.
   - `[T]` On those sets `Nm` and `Sh` both sit at `α₅ − 3` and cancel to `α₅ − 1`.

**What resists `[C]`.**
- "The first-order term leads, hence even" pins parity only when `θf` is not cancelled. At `m = 5` the shift part contains a term that is not a
  trace: `λ₃ + λ₅ + λ₇ = π⁴·Tr(θℓ) + π⁸·[Tr(θ₂ℓ) + σθℓ] + O(π¹²)`.
- To close (B), one would show that `Nm + Sh` equals trace terms (norm defects) plus terms of order `≥ α₅`, to depth `α₅`. That needs the
  `π⁸σθℓ` term to combine with `e₃` and `t` into a trace.
- (A) needs the same analysis for `R₂ = G + L1 + L2`.
- So (Γ) at `m = 5` and the general `σ₅` dilation law remain `[C]`. With one lone point the dilation law is proved without (Γ) (Theorem 27.17).

### 27.6 What remains for `N ≥ 9`

The recursion is now: **facet law (jets) → condensation → excess adds → floors as iterated cherry deletions.** Since independent ties add
(§27.5d), the target for large `N` has to measure the excess by a code weight of an even set (`W_even`), not by a single crossing
pattern. What it still needs:
1. **A facet law for every `N`.** The tie value of the facet root `Δ(J)` of `N` points must be `≤ 2^{a+1} − 1`.
   - The seven-point jet proof is the case `N = 7`. All its ingredients except the tie classification are independent of `N`.
   - The general tie lemma (Lemma 27.2) should replace the three tie shapes.
   - Measured on 257 of 257 nine-point facets; in 17 of them the even half decides.
2. **Near-square ties.** Show that some admissible pair always separates (`P₁ ≠ P₂`). One sample set has `P₁ = P₂` for all 36 pairs.
3. **The fold induction (depth).** It is proved for facet sums at five and seven points (Theorem 27.10) and at every odd `N`
   (Theorem 27.11, `[P]` with the block gain law C1): the tie set is a full binary tree, its gains are carries, and its size is odd.
   The eight-point facet bounds of the nine-point step are still needed. The dilation law for `σ₅` itself (not a facet sum) at `N ≥ 9`
   is not covered.
4. **The code level for `N ≥ 11`.** A multi-digit (tensor) version of Theorem 27.9; and the cross-ratio bound of the Klein law.
5. **The uniform law beyond the basic model.** With one lone point it is proved for every trie of cherries (Theorem 27.16, with G2 for every
   trie): `ord σ₅ = m* ≤ e_C + W_even − 1` whenever the minimum is odd. Two-way ties have the near-twin shape `[P]` and depth `[P]`. Later rounds
   form a tournament on `x`'s path (signatures and dead families `[P]`). Group-merge depths, no tie across slots and multi-way ties are `[P]`
   ("Ties with one lone point, completed"). Two narrow cases remain `[T]`: split committees between `m*` and the final value of a tie, and an
   absorbed cap.
   With several lone points (any odd number): the family formulas, the uniform bound and G2 are all `[P]` (§27.5f, claims 20–25). So
   `ord σ₅ = m* ≤ e_C + W_even − 1` whenever the least family is attained an odd number of times. Even ties with several lone points are
   partly done: the mirror depth is `[P]` for one cherry, and the other move laws are `[T]`. The cherry-floor form (with `ẽ`) is also `[P]` for
   odd least counts (Theorem 27.21), although `ẽ < e_C` first happens at `N = 9`: a protector cherry pays for the gap. Beyond one lone point
   it is open, and committee types with three lone points can sit below the minimum individually.
6. **The dilation law for `σ₅` at `N ≥ 9`.** `[T]` It holds on 168 sets with `N = 9, 11, 13` and has no counterexample. The facet case is
   Theorem 27.11. By the square law, the parity rule R(k) and the bit-0 lemma (§27.5e), it reduces to a single input, a clean
   condensation pair at every level (Theorem 27.15).
   It is proved for every odd `N` and every trie, given only an odd least-family count (Theorem 27.19, §27.5g). The proof uses
   `value(2F) = 2·value(F) + u(F)`. Even least counts are covered with one lone point by Theorem 27.20 (its tie bookkeeping is `[P]` with
   claim 18a; it assumes `ord σ₅ = V`, whose split part at a tie is `[T]`). With several lone points they are `[T]`, holding on 2,194 tries. In general,
   in the Artin–Schreier coordinate (§27.5g) it reduces instead to (Γ): the minor has the order of the geometric Schur minor
   `s_{δ_m}(x^K)/V(x^K)`, except for odd sine-led sets. This needs no clean pairs. The direction twist proves (Γ) one direction at a time,
   and in the code-weight models given two inputs. (Γ) is proved at `m = 2, 3` for every `K` (Theorem 27.18). At every odd `m` it reduces to the
   statements (A)–(C) of §27.5i, which hold in all data. At `m = 5` the open step is a relation among the Adams-dilated two-point defects.

**Status.** New `[P]`:
- the fold lemma and ball factorisation;
- the tie lemma;
- the area form;
- Theorem 27.5 (the leading term at nine points);
- the peeling step;
- the iterated-collapse floor;
- the quad defect and the inside-pair lemma;
- the Klein-square shape and value bound;
- the condensation identity, the recursive floor (Theorem 27.8), excess-adds and the odd-decided spectator ties;
- the code-level bound `g ≤ e_C + W − 1` at nine points (Theorem 27.9) and the Klein product digit rule;
- the characteristic-2 circle `x^{−m} = C_m + θD_m`, the node form, the mean value and variation lemmas, and the pair-tie theorem (§27.5c);
- the Klein cross-ratio bound and the tensor-tie law (§27.5d);
- tied subsets of a cube: the tie value is a weighted code weight (Theorem 27.13);
- **the dilation theorem for five and seven points (Theorem 27.10)**: one fold doubles the skeleton, plus one when the sine half decides;
- **the block gain law C1 and the dilation theorem for facet sums at every odd `N` (Theorem 27.11)**: a balanced block keeps the unit of
  any one of its cherries to `2^k` digits, the gain is the carry `2^k − 2^{e₀}`, and the tie set is a full binary tree of odd size;
- **the uniform law in the basic model (Theorem 27.14)**: for two perfect cherry trees and one lone point,
  `ord σ₅ = e_face + min(f, δ₁, δ₂) ≤ e_face + W_even − 1`. Committees that split a cherry are derivative rows and sit above the minimum,
  the direction orders transfer to committee ratios, and the cap is a Frobenius square.

New `[X]`: the cherry-floor law with `W − 1` fails at seventeen points (§27.5d), and seventeen is the first size where it fails `[T]`.
New `[C]`: the uniform law `ord σ₅ ≤ ẽ + W_even − 1` (§27.5f), with `W_even` given by a tree recursion `[P]`. Read as a skeleton bound it
gives `≤ 2n − 36` ticks uniformly in `N` `[T]`, a two-turn bound, so lemma (S) for `N ≥ 9` must be accounted together with the lift part. It is proved at the code level for complements made of cherries and for
pure tensor faces, and tested on about 2,900 adversarial configurations up to twenty-one points.

The nine-point upper half, uniformity in `N`, lemma (U) and the carries are open. **The prize is not proved.**

### 27.7 The binary picture, end to end

This section reads §§18–27.5j as one argument. The prize is not proved. Every step is tagged `[P]` (proved) or `[T]` (computed only) and
names the result behind it.

**The picture.** A point is a binary word on the 2-adic circle; a chord's size is the depth where two words split, its unit the angle of
their half-sum. One fold (a square root) moves every point one level up the trie and adds one sine bit. σ₅ is a sum of binary weights,
one per varying level, read off cherries and lone points. Its order is the cheapest family unless families tie; a tie is a carry, and the
carries chain into a tournament. Doubling the configuration doubles every weight and adds the odd bits; there is at most one, the sine.

**1. The fold.**
- `[P]` Chord law: `y_a + y_b = D_{a−b}·y(parent(a+b))` (Theorem 18.1(2)). The half-difference sets the depth and the half-sum sets the unit.
- `[P]` One fold is one square root: `√y = parent point + √T·sine` (§18, §26.1). The square root of a committee sum is a committee sum
  over the parent configuration, and its chords carry additive sines.
- `[P]` Artin–Schreier line (§27.5g): `z_j(v) = C_j + vD_j` meets the roots of `v² + v = 1/T` at the geometric points `x^j`; the Gram
  minor is `M_K(π^{−1/2})`, the geometric minor `Γ_k = M_K(0) = s_{δ_m}(x^K)/V(x^K)` folds by Frobenius: a fold is Frobenius plus one sine bit.
- (Γ), Box order = geometric order except on odd sine-led sets: `[P]` at m = 2, 3 for every K (Theorem 27.18); at odd m `[P]` reduced to
  (A)–(C) (§27.5i), which are `[T]`.
- `[P]` Both sides are Lucas words. The Box minor is a Dickson injection sum (§27.5h). The Hasse operators are binary-digit projections
  (§27.5j).

**2. Cherries, lone points, and families as binary weights.**
- `[P]` Every J is its mutual-nearest pairs (cherries) plus an odd number of lone points. A closed committee is one of: x + two cherries,
  X₃ + one cherry, or X₅ (o026qj (20)).
- `[P]` Family values are sums of binary digits: ε₀ + ε₁ + 2^{d+2} + w₀ + w₁ with one lone point (Theorem 27.16, intrinsic to J_x),
  e(X₃) + ε_c + w_c(B) with three (o026qj claims 20, 23), e(X₅) with five.
- `[P]` Every varying level l costs 2^l. The one odd digit is the odd-led cascade 2^{t+1} − 1 = 1 + 2 + … + 2^t, at the level just below a
  lone point. The residue mass of the other lone points can cut it to the even 2^{t+1} − 2^{e₂+1} (o026qj (20d)).

**3. Code weights, W_even, and the uniform law.**
- `[P]` The code weight w(A) is a Lucas weight: the least d with an odd number of words containing d as a submask.
- `[P]` W_even is the largest code weight of an even subset, and it is computed by the tree recursion (o026qh (14)).
- `[P]` Whenever the least family is attained an odd number of times, ord σ₅ = m* ≤ e_C + W_even − 1. This holds for every trie and any odd
  number of lone points: Theorem 27.16 and o026qj claims 21 and 25.
- `[T]` Binary core (§27.5h, claim 13f; it rests on (Γ) at m = 5): cosine-led K satisfy w(E₅) ≤ e_C + W_even − 1; sine-led K need
  the flip word.
- `[X]` The square-wave law skeleton ≤ W − 1 fails at nine points (§24), and the cherry-floor law with W − 1 fails at seventeen
  (§27.5d). `[T]` Both kinds of counterexample satisfy the uniform law (claim 13f).

**4. G2: derivative rows are one fold up.**
- A committee that splits a cherry is a derivative along the dipole. Since √ is additive, its jet sits one fold up, and so above the least
  closed family.
- `[P]` One lone point, every trie (o026qj claims 13–19 and (22a)).
- `[P]` Three-lone split families (o026qj (24)).
- At a tie's final value: `[X]` the plain digit bound is not enough (SP17); `[P]` away from the tie; `[T]` for split families touching
  the tie (about 60,000 families, §27.5f).

**5. Ties are carry chains and tournaments.**
- `[P]` A two-way tie is a nested near-twin pair. A merge at level λ adds g_λ: 2^λ, or 2^{λ+1} − 1 when x sits at depth λ − 1
  (o026ql (16)–(17), the relocation lemma).
- `[P]` The rounds form a tournament on x's path inside one slot. No tie crosses slots, and multi-way ties split into nested pairs
  (o026ql (14), (18), (19)).
- `[P]` The cap is never absorbed (§27.5f).
- `[P]` The cap lemma: a slot holding a cascaded class set resolves at or below its cap 2A + 2 (claim 18a).
- With one lone point, ord σ₅ equals the tournament's final value given the split part at the tie, which is `[T]`.
- Several lone points: a two-way tie is one mirror move (o026qj (27)). Its depth g_κ(x₁) is `[P]` for one cherry and `[T]` otherwise.

**6. Doubling and the sine bit.**
- `[P]` value(2F) = 2·value(F) + u(F). Every depth shifts by one, every digit 2^l doubles, and the odd-led digit becomes
  2(2^{t+1} − 1) + 1 (claims 12f, 16a).
- `[P]` A least family uses at most one odd digit (the double odd-led lemma 12e, claim 16c).
- `[P]` A merge depth doubles plus its own odd bit (claim 17a).
- `[P]` No odd bit ever enters a tie: all odd digits of a slot sit at the level m + 1, and ties happen below it (claim 17b).
- `[P]` A two-cascade path family never reaches the running minimum (claim 18a). This closes the last `[T]` of Theorem 27.20's tie
  bookkeeping.
- So the sine bit is the parity of the final value, and one fold appends it: ord σ₅(2J) = 2·ord σ₅(J) + (ord σ₅(J) mod 2).
  `[P]` with an odd least count, every odd N and every trie (Theorem 27.19); `[P]` with even ties and one lone point (Theorem 27.20 with
  claim 18a), given the split part at the tie (`[T]`, §4); `[T]` with even ties and several lone points (2,194 tries).

**7. What stands between this and the prize.**
1. **ẽ against e_C.** `[P]` ẽ = e_C for N ≤ 7. `[P]` ẽ < e_C first happens at N = 9 (set H). `[P]` The ẽ-form of the law nevertheless holds
   for odd least counts (Theorem 27.21): a protector cherry pays for the gap.
2. **The ticks the law gives.**
   - `[T]` Read as a skeleton bound, (e_C − e_min) + W_even − 1 has maximum 2n − 36 ticks at levels 64 and 128, exhaustive over tree
     shapes. That is 20 below the excess target 2n − 16.
   - At level 256 only N ≤ 21 has been computed exhaustively (468 ticks). Reaching 2n − 36 there needs more points.
   - It is a two-turn bound.
3. **The lift part u in the framework's accounting (S) + (U).**
   - The route to excess ≤ 2n − 16 splits it as (S), skeleton ≤ n − 20 on seven-point seeds, plus (U), u ≤ n + 4.
   - For N ≥ 9 the true skeleton already reaches 5n/4 − 8 at nine points, so that split cannot close. The excess must be accounted
     directly (framework §173: at nine points u = 0 except on three-pair seeds).
   - So the law does not yet give lemma (S) in the framework's form.
4. **The remaining `[T]` links of this chain:** the split part at a tie's final value; even ties with several lone points (mirror-pair
   depths); (Γ) at m = 5 through (A)/(B) (§27.5i–j), which the dilation route for σ₅ no longer needs but the Artin–Schreier route does.
5. **From orders to the prize.**
   - These are orders of σ₅ and of facet sums. What turns them into the certificate's excess at the prize level is the framework's
     content/turn/lift accounting at n = 128. That accounting is not closed.

**The prize is not proved.**

### 27.8 The bridge, measured: the skeleton half closes at `2n − 36`, the lift half does not close at `2n − 16` `[P]` / `[T]` / `[X]` / `[C]`

*Harness `experiments/o026qn_bridge_excess.py` (about 40 s).*

**Picture.**
- The uniform law bounds the skeleton, which is the depth of the committee sum: in characteristic 2, `σ₅` of the boxcar points. The excess adds
  the lift part `u`.
- `u` is invisible to `σ₅` in every characteristic. It lives in the certificate's committee weights, and it moves with the lift bits, one `F₂`
  condition at a time.
- On byte-aligned skeletons `u = 0`, and the proved law alone gives `excess ≤ 2n − 36`. On half-byte skeletons, each lift condition that is met
  deepens the excess by a byte or more.
- Dense seeds have many lift bits. From eleven points on, the excess at the birth level passes `2n − 16`.
- The bridge to CORE2 still stands, but it needs a birth bound linear in `n`, not `2n − 16`.

**Units and the identity `[D]`.**
- One tick is `v(ζ_{2n} − 1)`. `n` ticks are `v(2)`, one turn; 8 ticks are a byte; 4 ticks are a `T`-unit.
- `excess := v(G) − (4N + n + E_min)`.
- `skeleton := v(S₁) − 20 − E_min`, with `S₁ = Σ_{|S|=5} Vand(η_S)` (framework §115). In characteristic 2 this is `4(ord_T σ₅ − e_min)`.
- `u := excess − skeleton`.
- The uniform law gives `skeleton ≤ B := 4[(e_C − e_min) + W_even − 1] ≤ 2n − 36`.

**The rows `[T]`** (claim 1). At level 64 they are exhaustive over Galois orbits and every lift.

| level | `N` | largest excess | where | skeleton | `u` | `B` |
|---|---|---|---|---|---|---|
| 64 | 7 | `112 = 2n − 16` | `(1,9,17,49,69,97,101)` | 44 | 68 | 60 |
| 64 | 9 | `72` | `(1,5,17,21,25,33,37,49,53)` | 72 | 0 | 80 |
| 64 | 11 | `184 = 2n + 56` | `(65,5,73,13,17,85,25,37,113,117,57)` | 44 | 140 | 60 |
| 64 | 13 | `176 = 2n + 48` | `(1,5,9,77,17,21,25,33,37,105,109,49,57)` | 68 | 108 | `92 = 2n − 36` |
| 64 | 15 | `80` | all classes but one | 80 | 0 | 92 |
| 128 | 27 | `≥ 344 = 2n + 88` | harness row | 196 | 148 | `220 = 2n − 36` |

- No certificate vanishes in any run.
- Every row satisfies CORE2's hypotheses, and each row is a seed at its birth level.

**Alignment law and complement `[T]`** (claim 2; framework §113 for seven points).
- The excess is `≡ 0 mod 8`.
- If the skeleton is `≡ 0 mod 8`, then `u = 0`, so `excess = skeleton ≤ B ≤ 2n − 36`.
- If the skeleton is `≡ 4 mod 8`, then `u ≡ 4 mod 8`, and the skeleton is `≤ B − 16`.
- So `u` lives only where the proved bound has 16 ticks of slack.

**Symmetric sets carry no lift part `[T]`** (claim 3).
- Near-cubes (a digit cube plus or minus one point) have aligned skeletons and `u = 0`. They also carry the largest nine-point skeletons.
- But the anti-correlation is not a bound. The largest seven-point skeleton carries the largest seven-point `u`, and the `B`-extremal
  thirteen-point orbit has `u = 108`.

**The lift flag law `[T]`** (claim 4). Over the lift cube `F₂^N` of one class set, the superlevel sets `{excess ≥ e}` form a chain of affine
subspaces:
- seven points: `48 → 80 → 96 → 104 → 112` on dimensions `7 → 3`;
- eleven points: `48 → … → 184` on dimensions `11 → 1`.

Each step is one linear condition on the lift bits and costs 8 to 40 ticks. At 128 the chain is affine up to 280; beyond that each set's span
stays inside the previous level. So `u` is a depth in a flag of `F₂` conditions on the lift bits.

**`[X]` `u` is not a carry of `σ₅`** (claim 5). Three characteristic-0 lifts (`S₁`, the all-plus sum, and `s_{4321}(η)`) sit at depth
`floor + skeleton` on every lift, while the excess varies from 48 to 184.

**`[X]` The target `2n − 16` for every `N`, and link (U) `u ≤ n + 4`** (claim 6). Both were seven-point values, and both fail for `N ≥ 11`, at
`(64, 11)`, `(64, 13)` and `(128, 27)`. The framework note carries the matching `[X]` annotations (§§166, 178, and its "Fold angles" claim 5).

**The alignment law through the quarter turn `[P]` / `[T]` / `[X]`** (harness `experiments/o026qn_bridge_excess.py`, claims 8–10).

*Picture.*
- The quarter turn `σ : x ↦ x^{1+n/2}` (multiplication by `i`) swaps the cosine and sine alphabets.
- On the real field `L⁺` that holds `S₁`, `σ` is an involution with two rungs: the `σ`-even line at valuations `≡ 0 mod 8`, and the `σ`-odd
  (twisted) line at valuations `≡ 4 mod 8`.
- Every Vandermonde leads on the twisted line, and the certificate always does (`v(G) ≡ 4 mod 8`, framework §66).
- A skeleton is misaligned exactly when the twisted channel of `S₁` cancels past the even channel. Then the certificate cannot follow `S₁`'s
  leading digit, and pays at least the half byte.

*Statements.*
1. `[P]` *Channel lemma.*
   - `S₁` is fixed by `x ↦ −x` and by complex conjugation, so it lies in `L⁺`.
   - On `L⁺`, `σ` has a fixed field `F` of index 2, totally ramified. So `F`-elements have valuation `≡ 0 mod 8`, and `σ`-odd elements
     `θ·F` (`θ = x^{2k} + x^{−2k}`) have valuation `≡ 4 mod 8`.
   - Hence `S₁ = A + B` with no cancellation between the parts, and `v(S₁) = min(v(A), v(B))`.
2. `[P]` *`u ≡ skeleton (mod 8)`.* `v(G) ≡ 4`, `E_min ≡ 0` (chords of 4 number `a(5−a) ∈ {0, 4, 6}`), and `n` and `4(N − 5)` are both `≡ 0 mod 8`. So a
   half-byte skeleton forces `u ≡ 4 mod 8` with `u ≠ 0`, and an aligned skeleton forces `u ≡ 0 mod 8`.
3. `[T]` *The rest of the alignment law:* `u ≥ 0` (the lower squeeze, framework §87), and `u = 0` on aligned skeletons. Checked on 10,801 aligned and
   596 half-byte configurations.
4. `[T]` *First flag step.* On a half-byte skeleton, `u = 4` iff the twisted channel sits exactly half a byte below `S₁`; otherwise `u ≥ 12`. After
   that step the channel gap is fixed (28 and 12 on the named sets) while `u` climbs to 68 and 140. So the later steps are not read from `S₁`;
   they live in the certificate's committee units (framework §94).
5. `[X]` *Not a quadratic form.* The Gauss-sum / Arf (`Z₈`) reading is false. Third differences of `excess(L)` are nonzero, and the byte bit has
   `F₂`-degree 4 and 10, equal to the numbers of flag steps. A Gauss sum would have constant modulus, not a staircase.
6. `[P]` *Given the flag law, at most `N − 1` steps.* Lifting all points at once (`x ↦ −x`) fixes `G`, since `G` is even (framework §67). `[T]` The
   stabiliser of the excess has dimension 3 and 1 on the two named sets, and the number of steps is `N` minus that dimension.

**The lift flag: window lemma, pair orientations, and what it cannot do `[P]` / `[T]` / `[X]` / `[C]`** (harness
`experiments/o026qo_lift_depth.py`, about 40 s).
- `[P]` *At most `N − 1` steps.* `G(L + 1) = G(L)` under the global flip, so every superlevel set is a union of `⟨1⟩`-cosets.
- `[P]` *Window lemma.* Let `V` be an affine set of lifts on which every lift has excess `≥ e`. If all second differences of `G` over `V` are deeper
  than `floor + e`, then digit `e` of `G` is an affine function on `V` (the residue field is `F₂`). So the next level is `V`, empty, or a hyperplane
  of `V`. Each step's cost is then the depth of a first difference of `G` between lifts.
- `[P]` *Lift twist.* Lifting point `a` turns `η_a − η_b` into `−(η_a − η_b)(1 + t_ab)`, and the twist has order `n − E_ab ≥ n/2`: one turn minus the
  chord, the counterpart of the direction twist. A pair's linear twists cancel over `F₂` and its orientation bit survives, as in cherry pairing.
  That is why every flag form is an XOR of 2 or 4 lift bits: a pair's orientation, or a quad's sign.
- `[T]` *Named flags at 64.*
  - The seven-point set: `48 → 80 → 96 → 104 → 112`, on the top quad's sign and then three pair orientations.
  - The eleven-point set: a full flag of `N − 1 = 10` steps, `48 → … → 184`.
  - On both, every level's second-difference depth exceeds the level by at least `n/2`. At 128, nine named lift-dependent seeds have one step each
    (8–48 ticks), with margin `≥ 80`.
- `[X]` *Plücker for `u`.* The Vandermonde minors satisfy the Plücker relations exactly, but the weighted committee terms do not. The defect is
  lift-independent and sits at `3n/4`, and at `N = 11` the committee expansion's remainder (112) is shallower than the excess (184). So the
  weights behave like a Slater state only up to `3n/4`, and `u` lives above that.
- `[X]` *Exact block-spin recursion for `u`.* Under dilation the flag collapses: `u(2J) ∈ {4, 12}`. The deep flag is a birth-level transient, and
  `v(G_dil) = 2v(G) − 4N` (framework §113) fails on these lifts.
- *What the flag cannot do.* It turns "`G ≠ 0` on every lift" into "`G ≠ 0` on the deepest level `V_max`". When `V_max` has dimension 1 (`N = 11`), that
  is the original statement again. `S₁` is the same on every lift, so it cannot see `V_max`.
- `[C]` *Two statements would bound `u`.*
  - (W): the second differences inside every level stay deeper than the level (margin `≥ n/2`);
  - (S): each step costs at most `s`.

  With both, `u ≤ 4 + (N − 1)·s`. Nonvanishing on `V_max` still needs its own argument.

**The deepest level is a near-root of the pair polynomial `[T]` / `[X]` / `[D]`** (harness `experiments/o026qo_lift_depth.py`, claims 10–13).
- `[T]` *`V_max` explicitly.* For the seven-point set, `V_max` has dimension 3: all four octagon bits are equal, the two bits of the pair `(5,37)` are
  equal, and the single point is free. For the eleven-point set it is one lift, up to the global flip.
- `[X]` *"On `V_max`, `G` is a pair factor times `G_{N−2}` times a unit."* Every one-pair and two-pair fold value is shallower than `G` there, by at
  least 40 ticks at seven points and 120 at eleven. Every lift of these class sets is a cancelling seed, so the cancelling set is the whole class
  set, and `V_max` is its deepest stratum.
- `[T]` *What `G(V_max)` is.* Along a quarter-turn pair, `G = w⁻⁴·Σ_{j≤8} u^j h_j`, with `u = w − 1` and `v(u) = n/2`. This is the degree-8 pair polynomial
  of framework §117.
  - The term depths of `u^j h_j` do not depend on the lift.
  - The excess counts how many Taylor orders cancel: at eleven points, 184 lies past orders 0–6. So the flag levels are successive cancelled
    orders, and `v(G(u₀)) = v(h₈) + Σ_r v(u₀ − r)` over the roots `r`.
- `[D]` *Reading.* `G ≠ 0` on `V_max` holds iff the physical point `u₀` is not a root of the pair polynomial. So CORE2 is localised on one pair and one
  rotation zero (framework §§150, 163), and no induction on `N` can come from pair factors. What remains is a root-closeness bound: lemma (U) in its
  mechanism form, `[C]`.

**One root decides `[P]` / `[T]` / `[X]`** (harness `experiments/o026qo_lift_depth.py`, claims 14–15). This sharpens the reading above: one root
decides, not a count of cancelled orders.
- `[P]` (given the term depths of claim 12) *Newton polygon.* Write `v(h_j) = d_j − 32j`.
  - Both named sets have the same lower polygon: vertices `(0,16), (1,−16), (2,−24), (4,−32), (8,−40)`, slopes `−32, −8, −4, −2`, lengths `1, 1, 2, 4`.
  - So `P` has exactly one root `r₁` with `v(r₁) = n/2 = v(u₀)`. It is simple, so it lies in `K` (Hensel).
  - The other seven roots have valuations `8, 4, 4, 2, 2, 2, 2`.
  - Hence **`excess = v(u₀ − r₁) − 16`** on every lift.
- *The orientation dichotomy.* `[P]` The two orientations of a pair differ by `v(u₀ − u₀′) = v(2i) = n`. So at most one of them is closer than `n` to `r₁`,
  and the other has excess exactly `n − 16 = 48`. `[T]` For each octagon point, `min(excess(L), excess(L with that bit flipped)) = 48` on all 128 lifts of
  the seven-point set, and on 64 lifts of the eleven-point set.
- `[D]` So `G ≠ 0` on `V_max` holds iff `r₁ ≠ u₀`: one element of `K` against one root of unity minus 1. A degree or minimal-polynomial argument cannot
  separate them, since `r₁ ∈ K`. To first order, `r₁ ≈ −h₀/h₁`, which is the §117 tie between the zeroth and first orders.
- `[T]` / `[X]` *Gram (Coulomb-gas) test.*
  - The cheapest tiers have 4 committees (seven points) and 84 (eleven points). Both counts are even, so the initial `F₂` Gram matrix is singular,
    for every lift.
  - Two natural Gram determinants were tested: the I/Q moment determinant `Σ_S Vand(η_S)·Vand(ξ_S)`, and the `β = 2` gas `Σ_S Vand(η_S)²·Π_{k∉S} w_k`. Both
    have excess exactly `88 = 2 × skeleton` on every lift tested.
  - So the Gram side carries the skeleton and none of `u`. `G` is not such a determinant with weights that ignore the lift.
- `[C]` *Open.* The window margin (W), the step bound (S), and a bound on `v(u₀ − r₁)`. Together they give `u ≤ 4 + (N − 1)·s` and `G ≠ 0`.

**No selection rule separates `u₀` from `r₁` `[P]` / `[T]` / `[X]`** (harness claim 16). Notation: `σ` is the quarter turn `x ↦ ix`, `τ = σ²` is the global flip,
and `κ` is complex conjugation.
- `[P]` *How the symmetries act.* `σ(G) = −G`, `τ(G) = G` and `κ(G) = G`. Hence `σ(h_j) = −h_j` and `τ(h_j) = h_j`, and `σ` permutes the roots of `P`. Since `r₁` is the
  only root of valuation `n/2`, `σ(r₁) = r₁`. Also `u₀ = ζ^{m₀} − 1` with `m₀ ≡ 0 mod 4` is fixed by `σ` and `τ`, and `κ` combined with `u ↦ −u/(1+u)` fixes both.
- So `u₀` and `r₁` sit in the same eigen-channel of every available symmetry. Symmetry gives only `v(u₀ − r₁) ≡ 0 mod 4` (fixed field of index 4,
  totally ramified); the data show `excess + 16 ≡ 0 mod 8`.
- `[X]` *Two coordinator proposals.*
  - "Resonance is excluded by a quarter-turn selection rule."
  - "`σ` maps `u₀` to the other orientation." In fact `σ` fixes `u₀`; the other orientation is `κ(u₀)`. The orientation dichotomy is the ultrametric fact
    `v(u₀ − κ(u₀)) = v(2i) = n`.
- `[T]` *First order does not see the excess.* `v(u₀ + h₀/h₁) = 56` on both lifts tested, and the next Newton term also sits at 56. So locating `r₁` to
  depth `excess + 16` (up to 200) needs all nine coefficients of `P`.
- `[D]` *Reading.* Excluding exact resonance needs arithmetic input about `r₁` beyond first order. Symmetry fixes `v(u₀ − r₁)` only modulo 4.

**The five-point units on the two channels `[P]` / `[T]`** (harness `experiments/o026qn_bridge_excess.py`, claims 11–12).
- *Picture.* Write each committee term as a unit times its Vandermonde, `T_S = λ_S·Vand(η_S)`. The units are uniform to a byte on the even line
  and carry a half-byte twist on the odd line. So `G` is `c·S₁` plus two correction sums. On an aligned skeleton the corrections sit at least
  half a byte below `c·S₁` and cannot touch its twisted leading digit, so `u = 0`. On a half-byte skeleton the twisted unit parts are forced to
  cancel the even leading digit of `S₁`, and that cancellation is `u`.
- `[P]` (11a) `G`, every `T_S` and every `Vand(η_S)` lie in `L⁺`: they are real, and even (`G` by framework §67; `T_S` because its spectator
  weight has `N − 5` factors `w_k`, an even number, each odd under conjugation and under `σ`). So the channel lemma (8a) applies to the units.
- `[P]` (11b), given the five-point lemma `v(G₅) = n + 20 + E`. `v(λ_S) = 4N + n − 20 ≡ 0 mod 8`, so `λ_S` leads on the even line and its `σ`-odd
  part `o_S` lies at least 4 deeper. Leading coefficients lie in `F₂` and even-line valuations step by 8, so two units differ on the even line by
  at least a byte. Hence `λ_S = c + ε_S + o_S`, with `v(ε_S) ≥ v(c) + 8` (even) and `v(o_S) ≥ v(c) + 4` (twisted).
- `[P]` (11c) *Reduction.* `G = −(c·S₁ + X_even + X_odd) + rem`, with `X_even = Σ ε_S·Vand_S`, `X_odd = Σ o_S·Vand_S` and `rem` more than a turn
  below the floor. Then `u ≥ 0` iff the corrections are no shallower than `c·S₁`; on an aligned skeleton `u = 0` iff their twisted channel lies
  below `c·B(S₁)` (by (8a) the even channel cannot cancel `B`).
- `[T]` (12) `X_even` sits 28 to 40 below `c·S₁` on the named sets (at least 8 everywhere checked): the even deviations cancel along with `S₁`.
  `X_odd` sits at least 4 below `c·S₁` on every aligned skeleton (exactly 4 on 477 of 477 random sets at level 32 and on 150 of 167 at level 64,
  otherwise 12, 16 or 20), so `u = 0` there. On every half-byte skeleton checked (29 at level 64, and the named set) `X_odd` sits at the depth of
  `c·S₁`, and its even part cancels `c·A(S₁)` exactly; the cancellation is `[P]` (framework §66: `G` never leads on the even line), its depth `[T]`.
  Named set `(1, 9, 17, 49, 69, 97, 101)`: skeleton 44, `u = 68`.
- `[D]` *The squares-mod-8 lever does not reach this scale.* Every unit's leading digit is 1 in `F₂`, and a count of squares mod 8 shows only at
  depth `3n`, not at the 4–8 ticks of the channels. The parity fact the alignment law uses is (8a) with §66.
- *Open.* The lower squeeze `u ≥ 0`: a proof that `X_even` and `X_odd` inherit the cancellation of `S₁`. Uniform units alone do not give it,
  since the skeleton reaches 72 while the unit deviations are only 4–8 deep. After the first flag step `u` is no longer read from `S₁`, so the
  later steps, and (U_lin), live in the twisted sum `Σ o_S·Vand_S`.

**The lower squeeze, attacked locally `[X]` / `[T]` / `[P]`** (harness `experiments/o026qn_bridge_excess.py`, claims 13–14).
- *Picture.* A committee's unit is the symmetric five-point certificate divided by the alternating Vandermonde: a rational function with poles
  on the diagonals (the cherries' `0/0` gluing), not a polynomial in the points. To first order it follows the configuration: one move changes
  the unit no faster than the Vandermonde, so two committees one move apart cancel in `G` at least as much as in `S₁`. At second order this
  breaks: a square of two independent moves can lose a byte. The squeeze `u ≥ 0` survives only for the whole committee sum.
- `[X]` *The units are not Schur sums* (claim 13). `G₅` is symmetric and nonzero on the diagonals (depths 132–156 at level 32), while `Vand(η)`
  alternates, so `λ_S − c` is not `Σ a_μ s_μ(η_S)`, and the shifted-bialternant route does not start.
- `[T]` *One move.* `depth(λ′/λ ∓ 1) ≥ depth(V′/V ∓ 1)` on 84 single moves at level 32 (equality in about a fifth).
- `[P]`, given that: a pair of committees one move apart contributes to `G` no more shallowly than `c` times its contribution to `S₁`, because
  `λV + λ′V′ = λ(V + V′) + (λ′ − λ)V′`.
- `[X]` *The squeeze is not local* (claim 14). A square of four committees can be 8 shallower in `G` than `c` times its Vandermonde sum (2 of 60 at
  level 32; named: base `(25, 17, 9)`, moves `5 → 45`, `61 → 21`), while the full seven-point set on those points has `u = 0`.
- *Open.* A proof of `u ≥ 0` must go through an identity for the whole sum: the Cauchy–Binet determinant `D₅ = Σ Vand(η_S)·Vand(ξ_S)` of framework
  §87, whose relation `v(G) ≥ n + 4(N − 5) + ½v(D₅)` is exactly the squeeze (`[T]` there), or the Pell determinant of §60. The prize is not proved.

**The whole-sum route to the squeeze: amplitude against power `[P]` / `[T]` / `[X]`** (harness `experiments/o026qn_bridge_excess.py`,
claims 15–16).
- *Picture.* There are two Gram determinants of the points, the cos–sin Gram `D₅` and the Hermitian Toeplitz Gram `det H`. Each is a sum of
  squared five-volumes (in the real world neither could cancel), and both carry exactly twice the skeleton. The certificate `G` is not a Gram
  but an amplitude: single volumes weighted by units. The squeeze `u ≥ 0` says the amplitude is never shallower than the square root of the
  power. Cauchy–Binet would prove it if the units sat in a matrix factor; they almost do (Plücker to three quarters of a turn), not exactly.
- `[P]` `D₅ = det[Σ_k η_k^i ξ_k^j] = Σ_S Vand(η_S)·Vand(ξ_S)`; `det H = det[Σ_k x_k^{i−j}] = Σ_S Vand(x_S)·Vand(1/x_S)`; Euler:
  `Vand(η_S)·Vand(ξ_S) = Vand(x_S)²·Π_{i<j}(1 − x_i^{−2}x_j^{−2})` (exact at level 32).
- `[X]` *"`G` is a Gram determinant, a sum of squared volumes."* Its committee terms have depth `E + const` (one Vandermonde times a unit),
  Gram terms have depth `2E`.
- `[T]` `v(D₅) = 2v(S₁)` on 1,806 random seven-point sets at level 64 (24 in the harness), so the framework §87 squeeze
  `v(G) ≥ n + 4(N − 5) + ½v(D₅)` is exactly `u ≥ 0`. `v(det H) = 2E_min + 2·skeleton` on aligned skeletons; on half-byte skeletons it sits at
  least 8 deeper and moves with the lift.
- `[T]` *Approximate Plücker.* With `p_ij = T` of the complement of `{i, j}`, every three-term relation `p_ij p_kl − p_ik p_jl + p_il p_jk` holds to
  relative depth at least `3n/4` (24–40 at level 32, 48–104 at level 64), never exactly; for the Vandermondes it is exact `[P]`.
- *Obstruction.* No exact `G = Σ_S Δ_S(M)` with `M` a `5 × N` matrix: the units are not polynomial (claim 13) and the terms are not decomposable
  (claim 16). Unit-weighted Grams such as `G² ≡ Σ_S T_S² mod` one turn bring the locality obstruction of claim 14 back. *Open lead:* a 5-plane
  whose minors match the `T_S` to `3n/4`, which with Cauchy–Binet against `S₁`'s all-ones side would control `u` below about `3n/4`. The prize is
  not proved.

**The approximate 5-plane: the certificate is the square root of a self-Gram `[P]` / `[T]`** (harness `experiments/o026qn_bridge_excess.py`,
claim 17).
- *Picture.* To three quarters of a turn the committee terms are the Plücker coordinates of one 5-plane. A sum of all maximal minors is never a
  determinant, because no plane has all its minors odd, so the plane cannot enter linearly. It enters quadratically: squaring is Frobenius modulo
  one turn, so the certificate is the square root of the plane's self-Gram, while the skeleton is the square root of the cosine–sine cross-Gram
  (claim 15). The lower squeeze is a 2-adic Cauchy–Schwarz between a self-Gram and a cross-Gram.
- `[P]` No `5 × N` matrix (`N ≥ 7`) has all maximal minors `≡ ±1 mod π`: a three-term Plücker relation of units is a sum of three units, a unit.
  Hence no linear Cauchy–Binet identity exists for `S₁` or `G` at any depth.
- `[P]` `G² − Σ_S T_S² = (G + ΣT)(G − ΣT) + 2Σ_{S<S′} T_S T_{S′}` has depth `≥ n + 2·floor`, so `v(G) = ½v(Σ_S T_S²)` when `2·excess < n` (`[T]` up to
  excess `n/2`, 30 sets at levels 32 and 64).
- `[P]`, given claim 16: the chart plane `M` (`p̂_ij = (p₁ᵢ p₂ⱼ − p₁ⱼ p₂ᵢ)/p₁₂`, complements of 2-sets) matches the `T_S` to `3n/4`, and
  `Σ_S Δ_S(M)² = det(M Mᵀ)`; so for excess `< 3n/8`, `v(G) = ½v(det(M Mᵀ))`.
- `[T]` `M` is not a left multiple of the cosine plane: the units vary at relative depth 4.
- *Open:* the 2-adic Cauchy–Schwarz `v(det(M Mᵀ)) ≥ v(D₅) + 2(4N + n − 20)`, which is `u ≥ 0` for excess `< 3n/8` (in the real world the inequality
  runs the other way). Above `3n/8` the Frobenius step loses the cross terms, above `3n/4` the plane defect enters. The prize is not proved.

**The Cauchy–Schwarz form is the squeeze squared `[P]`** (harness `experiments/o026qn_bridge_excess.py`, claim 18).
- *Picture.* The cosine–sine cross-Gram `D₅` pairs each Vandermonde with its quarter turn, which negates only the twisted channel; each pair is
  a square up to twice a product, one turn deeper. So modulo one turn `D₅` is minus the square of the Vandermonde sum, as the certificate's
  self-Gram is the square of the certificate. Frobenius turns every sum of squares into the square of the sum, so 2-adically squares give no
  protection against cancellation: the quadratic inequality is the linear squeeze, squared.
- `[P]` `V(ξ_S) = −σV(η_S)`; `V_S·σV_S = V_S² − 2B_S V_S`; `D₅ + S₁² ≡ 0` to depth `n + 2(20 + E_min)`. Hence `v(D₅) = 2v(S₁)` whenever
  `2·skeleton < n`: the Vandermonde-sum law of framework §115, proved in this window (identities asserted on 16 sets at levels 32 and 64).
- `[P]` For `2·excess < n` and `2·skeleton < n`, the target `v(det(M Mᵀ)) ≥ v(D₅) + 2(4N + n − 20)` is exactly `2u ≥ 0`; the quadratic route adds no
  information.
- *Residual:* the linear squeeze `v(G) ≥ v(c·S₁)`, a whole-sum comparison of `Σ λ_S V_S` with `Σ V_S` (the correction sums of claim 12 must
  inherit the cancellation of `S₁`). The prize is not proved.

**The Padé reading: the skeleton is a Coulomb gas, the certificate is not `[P]` / `[T]` / `[D]` / `[X]`** (harness
`experiments/o026qn_bridge_excess.py`, claims 19–20).
- *Picture.* A Hankel of a point measure is a Coulomb gas: every committee term is a product of point weights and squared pair distances
  (Heine). The skeleton objects are of this kind (σ₅ through the square-root measure, the mixed cos–sin moment matrix, the Toeplitz Gram), and
  their accidents are Padé blocks; in the mixed matrix the drop comes in equal pairs, cos paired with sin by the quarter turn. The certificate
  is not of this kind: its five-point terms break the point-times-pair factorisation one byte down, so the lift part `u` is not a Padé block of
  any point measure. The fold is APWW's 2-decimation, on the skeleton side only.
- `[P]` *Heine:* `det[Σ_k w_k y_k^{a+b}]_{5×5} = Σ_S Π_{k∈S} w_k·Vand(y_S)²`, so the committee terms of a point-measure Hankel have square ratios
  `T(R+ac)T(R+bd)/(T(R+bc)T(R+ad))` independent of `R`.
- `[T]` / `[X]` *"`G` is a Hankel/Padé determinant of a point measure":* the five-point certificates break the square-ratio law at relative depth
  `≥ 8` (27 checks at level 64, depths 8 to 72; 16 on the harness set), and a spectator weight (one factor per point) cannot repair it; no
  measure, weights (`1, η, x^{−4}, w_k`) or points (`√x`) reproduce the committee terms. (`G` as a single number is many determinants; there is no
  natural point-measure Hankel behind it.)
- `[T]` *The skeleton is a paired rank drop.* The mixed moment matrix `[Σ_k η_k^i ξ_k^j]` has elementary divisors `(0, a, a, b, b)` on 5 sets at
  level 64 (3 in the harness); skeleton 0, 8, 16 give `(0, 22, 22, 62, 62)`, `(0, 30, 30, 62, 62)`, `(0, 38, 38, 62, 62)`.
- `[P]` *The fold is APWW's 2-decimation.* With rows and columns sorted by parity, the Toeplitz Gram `[Σ_k x_k^{i−j}]` is a `2 × 2` block Toeplitz
  matrix in the folded points `x_k²` with the rank-one weight `(1, x_k; x_k^{−1}, 1)` (block identity checked exactly).
- `[D]` A Han/APWW fold recursion is available for the skeleton objects (not derived here) and not for `G`: that route can reach the skeleton
  half by induction on the level, not `u`. The prize is not proved.

**The 2-decimation of the skeleton objects `[P]` / `[T]` / `[X]`** (harness `experiments/o026qn_bridge_excess.py`, claim 21).
- *Picture.* Sorting a moment matrix by parity splits the signal into its folded even part, its folded odd part, and the carries between them
  (the odd moments). APWW's proof works where the carries vanish, on couple-closed sets. Admissibility removes every couple, and with `N` odd each
  odd moment is a sum of an odd number of units, itself a unit: the two halves of the fold are maximally coupled, and the skeleton lives in the
  coupling. The fold that respects the skeleton acts on exponents (`J ↦ 2J`), not on moments.
- `[P]` Parity sort `T = [[A, B], [C, D]]` of the Toeplitz Gram, `A, D` the Toeplitz Grams of the folded points; Schur:
  `det T·det A = det(det A·D − C·adj(A)·B)` (6 sets at level 64). On couple-closed sets `B = C = 0` and `det T = det A·det D` (checked on
  `{1, 9, 17, 65, 73, 81}`); on admissible sets every odd moment is `≡ N ≡ 1 mod π`.
- `[T]` `v(det A)`, `v(det D)` do not track the skeleton (skeleton 16 occurs with `v(det A) = 64` and 128); `v(det T) − v(det A) − v(det D)` runs
  from −32 to +64.
- `[X]` *An APWW-type valuation recursion on admissible configurations:* none comes out, so it gives neither the skeleton bound nor link (C) at
  ties; the same unit-carry argument applies to the √-measure Hankel and the cos–sin moment matrix. A level induction has to go through the
  dilation `J ↦ 2J` (Theorems 27.19–27.20). The prize is not proved.

**The squeeze as a Newton-polygon comparison `[P]` / `[T]`** (harness `experiments/o026qn_bridge_excess.py`, claim 22).
- *Picture.* For a fixed integer exponent set the certificate and the Vandermonde sum are two fixed Laurent polynomials, each read off its Newton
  polygon at slope `1/n` except at kinks. High enough up both polygons sit on one vertex each (the first odd Taylor coefficient of `S`, the first
  coefficient of `B` that is twice an odd number), `u` stops depending on the level, and the squeeze becomes a characteristic-2 statement. Below
  that level kinks of `B` can only help; kinks of `S` are the only place the squeeze could break.
- `[P]` `v(P at level n) ≥ φ_P(n) = min_j(n·v₂c_j + j)`, with equality off kinks; so `u(n) ≥ φ_B(n) − φ_S(n) − (4N + n − 20)` minus the cancellation of
  `S` beyond its polygon.
- `[P]` For `n > j_B` (`j_B` the first index with `v₂c_j(B) = 1`, `j_S` the first odd coefficient of `S`): `u(n) = d(J) = j_B − j_S − (4N − 20)`
  `= ord_{x=1}(B/2 mod 2) − ord_{x=1}(S mod 2) − (4N − 20)`. Named `(1, 9, 17, 49, 69, 97, 101)`: `j_B = 196` (the `λ` of claim 26), `j_S = 152`,
  `d = 36` (checked at level 256; at the native level 64, a kink of `B`, `u = 68`).
- `[T]` `d(J) ≥ 0` and `≡ 0 or 4 mod 8` on 324 random exponent sets (maximum 12); polygon domination
  `φ_B(t) − φ_S(t) − 1 − (4N − 20)t ≥ 0` for every slope `t ≤ 2/n₀`.
- *Open:* `d(J) ≥ 0` as a theorem in `F₂[x]` (now that `B/2 mod 2` is the Wronskian of claims 27–28 and `S mod 2` is `σ₅`-type, a comparison of two
  explicit char-2 polynomials); the levels between birth and `j_B`. The prize is not proved.

**The stable squeeze in characteristic 2 `[P]` / `[T]`** (harness `experiments/o026qn_bridge_excess.py`, claim 23).
- *Picture.* Above level `j_B` the lift part `u` is a characteristic-2 constant, and in characteristic 2 the certificate is `e_N²` times a derivative of
  one symmetric form `Q` in the directions `1/y_j`. For `N` odd the uniform part of that derivative (the same shift for every point) kills `Q`
  identically by Frobenius, so what survives moves the points relative to one another, along chords. Term by term the derivative is far too
  shallow; the order the squeeze needs appears only after cancellation across points, as at finite level (claim 14).
- `[T]` `B/2 ≡ e_N²·D(Q)` (o026qo claims 27–28), written `Σ_j y_j^{−1}F_j` with `F_j = e_N²∂Q/∂η_j` (using `e_N²ε² = e_{N−1}²`, `e_N²ε = e_N e_{N−1}`,
  `e_N²∂ε/∂η_j = (Π_{i≠j}η_i)²`), reproduces `j_B` on 29 sets.
- `[P]` *Translation kills `Q`.* With `D₀ = Σ_j ∂/∂η_j` and `N` odd, in characteristic 2 `D₀e_k = (N − k + 1)e_{k−1}` (so `D₀e₁ = 1`, `D₀e₂ = 0`,
  `D₀e₃ = e₂`) and `D₀ε = ε²` (Frobenius), whence `D₀(e₃ + e₁e₂) = 0` and `D₀Q = 2(e₃ + e₁e₂)ε² = 0`. Hence `B/2 ≡ e_N²·Σ_j θ_j ∂Q/∂η_j` with
  `θ_j = 1 + 1/y_j` (order 1, `θ_j² = η_j/y_j`), or with chord directions `1/y_j + 1/y_r` for any reference point `r`: the analogue of the exact
  translation invariance of `S`.
- `[T]` *No local bound.* Single terms `θ_j F_j` lie 17 to 117 below the target `ord(S mod 2) + 4N − 20` (10 to 86 with the best reference point);
  `d(J) = 0` on 35 of 40 random sets (named set: 36). The certificate form is not divisible by the chords as a polynomial in the `y`'s (on
  `y_a = y_b` the `a` and `b` terms cancel, the rest need not vanish), so the diagonal-restriction induction of Theorem C2 does not start.
- *Open:* `d(J) ≥ 0` and its half-byte residues in `F₂[x]`; an identity tying `Σ_j θ_j ∂_jQ` to the committee sum `σ₅`. The prize is not proved.

**The certificate's characteristic-2 form against `σ₅` `[P]` / `[T]` / `[X]`** (harness `experiments/o026qn_bridge_excess.py`, claim 24).
- *Picture.* In characteristic 2 the certificate keeps its committee expansion exactly (each spectator contributes `η_k²`), and each five-point
  certificate splits off the Vandermonde of the `y`'s with a unit-like rest `R5`. The Vandermonde of the `η`'s splits off the same `y`-Vandermonde and
  keeps the ten quarter-turn chords `1 + y_a y_b`, each of order 2: that is the 20 in `4N − 20`. So certificate and `σ₅` are two weightings of one
  `y`-committee sum, by the units and by the quarter-turn chords, and they share no factor once `N ≥ 7`.
- `[T]` `B/2(J) = Σ_S B/2(S)·Π_{k∉S} η_k²` exactly over `F₂` (random points of `GF(2^31)`, `N = 7, 9`).
- `[T]` `B/2(S) = Vand(y_S)·R5(S)` with `ord R5 = 20` (the five-point lemma in characteristic 2); `B/2(S)` vanishes on the `y`-diagonals, not on the
  quarter-turn diagonals `y_a y_b = 1`.
- `[P]` `Vand(η_S) = Vand(y_S)·Π_{a<b}(1 + y_a y_b)/(y_a y_b)`; at `x = 1 + T` each `1 + x^{k_a+k_b}` has order 2 since `k ≡ 1 mod 4`.
- `[T]` / `[X]` For `N ≥ 7`, `B/2` and `S mod 2` are coprime in one-variable restrictions: no identity `B/2 = σ₅·R`.
- `[P]` *Reduction.* `d(J) ≥ 0` iff the `w`-weighted `y`-committee sum (`w_S = R5(S)·Π_{k∉S} η_k²`, order `4N`) cancels as far as the `s`-weighted one
  (`s_S = Π(1 + y_a y_b)/(y_a y_b)`, order 20); `[T]` `w_S/s_S` is neither a product over points nor of Coulomb form. The prize is not proved.

**The 2-adic logarithm against the twists `[P]` / `[T]`** (harness `experiments/o026qn_bridge_excess.py`, claim 25).
- *Picture.* The 2-adic logarithm turns products into sums faithfully only beyond one turn. At exactly one turn the plain expansion already
  linearises a product of twists `1 + 2δ` modulo two turns (log adds only the Artin–Schreier square, absorbed by Frobenius), so the tangent twist
  (Tw) becomes a pair-pinned committee sum, linear and Coulomb-type. The units behind the squeeze differ by half a byte to a few bytes, far below a
  turn, where log's terms explode and only Frobenius combinatorics remains: the squeeze `u ≥ 0` lives entirely there.
- `[P]` `Π(1 + 2δ_i) − 1 − 2Σδ_i ∈ 4·Z[ζ]`; log adds `2(Σδ_i)² mod 4`. (Tw) linearises to `2·Σ_{a<b} δ′_ab·Σ_{B⊇{a,b}} Vand(w_B)` plus terms two turns deep.
- `[P]` For `v(z) = t < n` the terms of `log(1 + z)` sit at `2^r·t − r·n` (−192 for `t = 4` at level 64): no isometry. The units' part beyond a turn moves
  `G` only at depth `≥ floor + n`, invisible below excess `n`.
- `[T]` The unit deviations `λ_S/c − 1` of the named seven-point set sit at relative depths 4, 8, 16, 32, 36: all 20 below a turn.
- *Payoff.* (Tw) is a linear statement at one turn; `u ≥ 0` is not linearisable, and its residual is the below-turn cancellation of claims 12–14 and
  24. The prize is not proved.

**Newton above Hodge, tested: the stable squeeze is a Lucas-weight inequality `[P]` / `[D]`** (harness `experiments/o026qn_bridge_excess.py`,
claim 26).
- *Picture.* The certificate and the Vandermonde sum are fixed polynomials evaluated at one root of unity; read 2-adically each is the Amice
  transform of a point measure on the integers, whose Mahler coefficients mod 2 are Lucas subset counts. So the stable depths are exact Lucas
  weights of the two mod-2 exponent supports. Dwork-style Hodge bounds belong to families of sums over varying finite fields and bound one depth
  from below; the squeeze compares two polynomials, so a one-sided bound for one of them cannot decide it.
- `[P]` `c_j = Σ_i a_i C(i, j) ≡ #{i : a_i odd, j ⊆ i bitwise} mod 2`. With the Lucas weight `w(A) = min{ j : #{i ∈ A : j ⊆ i} odd }`: `j_S = w(A_S)`,
  `A_S = {i : a_i(S) odd}`, and `j_B = w(A_B)`, `A_B = {i : a_i(B)/2 odd}`; hence `d(J) = w(A_B) − w(A_S) − (4N − 20)` exactly (3 sets, the named one
  included).
- `[P]` Kummer's carries give `v(P(ζ_{2n})) ≥ min_{i,j}[n·(v₂a_i + carries) + j]`: Theorem A's polygon, nothing new.
- `[D]` No native exponential-sum form (no family over varying finite fields, no polynomial phase); Hodge bounds are one-sided.
- *Residual:* `w(A_B) ≥ w(A_S) + 4N − 20` for the two mod-2 supports. The prize is not proved.

**The stable squeeze committee by committee: odd least tier settles it `[P]` / `[T]` / `[C]`** (harness `experiments/o026qn_bridge_excess.py`,
claim 27).
- *Picture.* In characteristic 2 the certificate and `σ₅` are the same `y`-committee sum under two weightings, and committee by committee the
  weightings have the same floor, offset by the spectators' `4N − 20`. Over `F₂` every leading coefficient is 1, so the two sums have identical tiers:
  an odd least tier settles the squeeze outright with `d = 0`. An even least tier sends both sums into deeper cancellation, where the certificate
  follows `σ₅` to the bit in nearly every case although its units are not smooth move by move; the agreement is global, not local.
- `[T]` `ord B/2(S) = ord Vand(η_S)` for every five-point committee (the five-point lemma in characteristic 2; 126 scratch committees, 4 harness
  sets), so each `w`-term sits exactly `4N − 20` above its `s`-term (spectators `η_k²` of order 4).
- `[P]`, given that: an odd least tier gives `d(J) = 0` exactly (9 of 9 random sets; 1 in the harness).
- `[T]` With an even least tier the `s`-sum cancels 16 to 80 beyond it and the `w`-sum follows to the bit in 30 of 31 random sets (`d = 4` once); the
  named set `(1, 9, 17, 49, 69, 97, 101)` has an even least tier (108, attained by 4 committees) and `d = 36` (`j_B = 196`, `j_S = 152`), consistent
  with claims 22–23. The normalised units fail single-move smoothness on 9 of 630 moves (at finite level, claim 13: 84 of 84) (`[X]` claim 28: with one common Laurent offset the count is 1 of 630; the per-committee monomials `x^s` had been mixed), so the uniform law's
  tie-pairing does not transfer verbatim.
- *Open:* the even-tier case (the characteristic-2 lower squeeze) and the residues `d ≡ 0, 4 mod 8`. The prize is not proved.

**Even least tiers, tier by tier `[X]` / `[T]` / `[C]`** (harness `experiments/o026qn_bridge_excess.py`, claim 28).
- *Picture.* With an even least tier both committee sums cancel in stages, tier group by tier group, but not in step: the unit weights let the
  certificate's sum lag behind `σ₅` at one stage and overtake it at the next. Its final depth is set at the tier group where `σ₅`'s own final order
  first appears, and `d` is the extra cancellation the units buy there. The tie-pairing of the uniform law does not transfer stage by stage.
- `[X]` *On claim 27:* with one common Laurent offset the normalised units fail single-move smoothness on 1 of 630 moves, not 9.
- `[T]` Named set: the least tier (108, four committees) cancels to 188 in both sums; tier 124 (ten committees) decides, `σ₅` at 152 and the certificate
  at 180 (`d = 36`). Set `(9, 33, 41, 77, 149, 193, 197)` (tiers 84 ×4, 100 ×8, 108 ×6): both cancel the least tier to 164; after tier 100 the
  certificate's partial is 16 shallower (164 against 180); tier 108 decides with `d = 4`. Both decisive gaps (28, 4) are `≡ 4 mod 8`.
- *Open:* mapping the deciding tier groups onto the family and tournament theory of §27.5f; the half-byte residues. The prize is not proved.

**The deciding tier group is a cherry swap: the pair law `[P]` / `[T]` / `[X]` / `[D]` / `[C]`** (harness `experiments/o026qn_bridge_excess.py`, claim 29).
- `[P]` *Frobenius* (29a): `Y_k = x^{−(k−1)/2}(1 + x^k) = (1 + x)y_k` satisfies `Y_k² = x·η_k` in characteristic 2, so `Vand(η_S) = x^{−10}Vand(Y_S)²`,
  `S mod 2 = x^{−10}(1 + x)^{20}σ₅(y)²` and `ord S = 20 + 4·ord_T σ₅` (here, as in 29f, `T` is the char-2 model's `T = x + 1/x`; with `T = x − 1`, as in claims 41–43, this reads
  `ord S = 20 + 2·ord σ₅ = 20 + 4·ord_u σ₅`) (asserted exactly, committee by committee and for the sum, on three sets).
- `[T]` *σ₅ side* (29b): the even least committee tier is resolved inside one family, a cherry swap `U + Q₁ ↔ U + Q₂`: named set, least family unique
  (`m* = 33`, next 40), `U = (2, 17, 25)`, swap `(0, 24) ↔ (4, 12)`, `λ = 2`, code weight 7; `d = 4` set, `m* = 25` (next 28), `U = (19, 37, 49)`, swap
  `(2, 10) ↔ (8, 48)`, `λ = 1`, code weight 3. Cross differences between the two cherries all have `v₂ = λ`; the code weight is `2^{λ+1} − 1`. The genuine
  two-way ties at `m*` are the same object (three lone points, 3 of 150 random seven-point sets).
- `[P]` *Reflected chords under a double move* (29c): with `Vand(η_S) = a_S·s_S`, `a_S = Vand(x^k)`, `s_S = Π(1 + x^{−(k_a+k_b)})`, moving a cherry by steps of
  `v₂ = L = λ + 2 < v₂(q − q′)` with `|U| = 3` changes `s_S` by exactly `2^{L+1} − 4` ticks (first-order terms cancel to `≥ 2^{L+1} − 2`; the cross term has
  order `2^{L+1} − 4` with coefficient 1 and three `u`'s leave it standing), i.e. `2^{λ+1} − 1` in `T`-units (124 of 124 in scratch, 6 in the harness).
- `[T]` *Pair law* (29d): s-pair depth `min(δ_a, δ_s)`, w-pair depth `min(δ_a, δ_r)` (deeper when `δ_a = δ_r`), `r_S = R5(S)/Π_S η_k²`; `δ_r ≥ 2^{L+1} = δ_s + 4` on
  every swap seen (both sets, 14 odd-weight sets, 50 deciding pairs at `N = 7, 9`, 124 double moves). So `d_pair = 0` when the Vandermonde resolves
  first, and `d_pair = min(δ_a, δ_r) − δ_s ≥ 4` when the reflected chords resolve first (named: 32, 28, 32, `d_pair` 28, the pair cancelling on to 56, `d = 36`;
  `d = 4` set: 16, 12, 32, 4; tie set `(5,9,149,165,173,221,253)`: 16, 12, 16, 12).
- `[X]` (29e) "`d` = the depth by which the `ν_S` agree beyond the resolution point": they agree exactly down to the resolution depth, never beyond.
- `[D]` (29f) `d ≡ 4·ord_T σ₅ mod 8` (claim 8b with the Frobenius form); with one least family `d ≡ 4 mod 8` exactly when the s-pair stops at the
  reflected-chord depth (94 sets). `[T]` Limits: at `N = 9`, `d − d_pair ∈ {−16, 0, 8}`, and 2 of 12 deciding pairs are single-point moves (`|U| = 4`).
- `[C]` *Open:* `δ_r ≥ 2^{L+1}` (the pair form of R2; `R5` has `m`-adic order only 13 at the all-ones point, so its order 20 is 2-adic and no local Taylor
  argument reaches it); the cancellation after the pair. The prize is not proved.

**The pair law's open half is proved: `R5` is a byte rigid `[P]` / `[T]` / `[C]`** (harness `experiments/o026qn_bridge_excess.py`, claim 30).
- `[P]` *`R5` in closed form* (30a, exact computation). In characteristic 2 `∂(e₅²) = 0`, so `B/2(S) = Σ_j y_j^{−1}∂P/∂η_j` with `P = e₅²Q = e₁e₃e₄² + (e₃ + e₁e₂)e₄e₅ + e₂e₅²`
  (60 terms); substituting `η = y + 1/y` and dividing by `Vand(y)` is exact (this proves the diagonal vanishing of claim 24b). `R5` is a symmetric polynomial in
  `u_j = 1/y_j` with 392 terms, degree `≤ 4` in each variable, total degrees `0, 4, …, 20`, palindromic under `u → 1/u`, with `R5(u, …, u) = (1 + u)^{20}`, the
  diagonal of the reflected-chord product `Π(1 + u_a u_b)`; cross-checked as `R5·Vand(y) = B/2(S)` on three sets.
- `[P]` *One chord to the 20th power, to within a byte* (30b). With `u_j = 1 + p + δ_j` (`p = 1 + u_ref` of order 1, `δ_j` of order `≥ 4`; weights `p : 1`, `δ : 4`):
  `R5 = p^{20} + (weight ≥ 28)`. Hence `ord R5 = 20` on every five-point set of exponents `≡ 1 mod 4`: claim 24's `ord R5 = 20` and claim 27a's
  characteristic-2 five-point lemma become `[P]`. By contrast each reflected chord `1 + u_a u_b = p² + (δ_a + δ_b)(1 + p) + δ_aδ_b` sits only 2 ticks above its
  position terms, which is where (29c) loses its 4.
- `[P]` *Taylor weights in the moved points* (30c): first order `≥ 24`; order `m ≥ 2`: `≥ 20 − 4(m − 2)`; `(D_q + D_{q′})R5 = (δ_q + δ_{q′})H` with `H` of weight `≥ 20`.
- **Theorem `[P]`** (30d): `δ_r ≥ 2^{L+1}` for every double move (`v₂h = v₂h′ = L ≥ 2 < v₂(q − q′)`, any `U`). The move shifts `δ_q, δ_{q′}` by `A, B` of order `2^L`
  with `A + B` of order `≥ 2^{L+1}`; the first-order part `A(D_q + D_{q′})R5 + (A + B)D_{q′}R5` is at depth `≥ 2^{L+1} + 20`, order `m ≥ 2` at
  `≥ m·2^L + 20 − 4(m − 2) ≥ 2^{L+1} + 20`, and `Π_S η_k²` moves at `≥ min(4(2^{L+1} − 2), 2^{L+2})`. So `r_S` agrees to `≥ 2^{L+1} = δ_s + 4`.
- `[P]` given `[T]` `δ_a ≠ δ_s` (30e): on every cherry-swap pair `d_pair = min(δ_a, δ_r) − min(δ_a, δ_s) ≥ 0`, and `≥ 4` when the reflected chords resolve it. The
  gap `δ_a = δ_s = 2^{L+1} − 4` never occurred (2,727 random double moves in scratch, 200 in the harness); it is a statement about the pure Vandermonde
  `Vand(x^j)`, presumably the σ₅ move law of o026ql.
- `[C]` *Open for R2:* `δ_a ≠ δ_s`; the cancellation after the pair (`d − d_pair = −16` seen at `N = 9`); deciding single-point moves (`|U| = 4`) at `N = 9`.
  The prize is not proved.

**`δ_a ≠ δ_s`: the pure Vandermonde avoids the reflected-chord depth `[P]` / `[T]` / `[C]`** (harness `experiments/o026qn_bridge_excess.py`, claim 31).
- `[P]` *Reduction.* `x^{k_a} + x^{k_b} = x(x^{j_a} + x^{j_b})^4` (`k = 1 + 4j`), so `a_S = x^{10}V(x^j)^4` and `δ_a = 4·ord(R − 1)` with `R = V(S₂)/V(S₁)`; `δ_s = 4(2^{λ+1} − 1)`.
  So `δ_a ≠ δ_s` is `ord(R − 1) ≠ 2^{λ+1} − 1` (no mod-4 argument can work: `δ_a ≡ 0 mod 4` always).
- `[P]` *Lemma (halving / Frobenius).* For a cherry `{q, q′}` (`v₂(q − q′) = λ′ > λ`) moved by steps of `v₂ = λ` (`κ = v₂(g′ − g)`), any finite `U`, `R` a unit: `ord(R − 1) ≠ 2^{λ+1} − 1`
  when `λ ≥ 1`, and when `λ = 0`, `κ = 1`. Proof: for `λ ≥ 1`, `R = G²·N` exactly (`G` the same ratio for the halved class, with `λ, λ′, κ` lowered by 1; `N` the
  odd-difference chords); mod `π^{2^{λ+1}}`, `R − 1 = [(G − 1)² + C] + O` with the bracket of even orders only (`C` at `2^{λ+1} − 2`) and `O = (a + b)Σ A/(1 + A)` the only
  odd-order term, reaching `2^{λ+1} − 1` only when `κ = λ + 1` and the count of opposite-parity `u` is odd; so the bad depth forces `ord(G − 1) = 2^λ − 1`, the same bad
  depth one level down. Base `λ = 0, κ = 1`: the `π`-coefficient `φ` of the unit part is a homomorphism (`φ(1 + xⁿ) = [n ≡ 3 mod 4]` for odd `n`, 0 for even;
  `φ(x^m) = m mod 2`), `φ(R) = 1 +` (a parity count of `U`), and equal energy read mod 4 makes that count odd, so `ord(R − 1) ≥ 2`. `[T]` 651 random unit moves with
  `λ = 0…3`; `R = G²N` asserted exactly; the `λ = 0, κ ≥ 2` exceptions exist (154).
- `[T]` *Where the hypotheses stand:* `λ = 0, κ ≥ 2` really gives `ord(R − 1) = 1` (`δ_a = δ_s = 4`), but no deciding swap has `λ = 0` (4,029 deciding cherry swaps at
  `N = 7, 9, 11`, `λ ∈ {1, 2, 3, 4}`). **Consequence** `[P]` given that: `d_pair ≥ 0` on every cherry-swap-decided pair, `≥ 4` when the reflected chords resolve it.
- `[T]` The 24 single-point deciding moves (`|U| = 4`) at `N = 9` have `L = 5` and are resolved by the Vandermonde first (`δ_a ∈ {16, 32, 56} < δ_s`), `d_pair = 0`,
  `d − d_pair ∈ {0, 4, 12}`.
- `[C]` *Open for R2:* why deciding swaps have `λ ≥ 1`; why single moves resolve by the Vandermonde; the cancellation after the pair (`d − d_pair = −16` on swaps
  at `N = 9`). The prize is not proved.

**The pair law's hypotheses `[P]` / `[T]` / `[C]`** (harness `experiments/o026qn_bridge_excess.py`, claim 32).
- `[P]` *Cherry-swap energy* (32a). Cherries are mutually unique nearest pairs, so every other point is equidistant from both points of a cherry
  (`μ_u < c₁`, `ν_u < c₂`), and in class units `E(U + Q₁) − E(U + Q₂) = 2Σ_u(2^{μ_u} − 2^{ν_u}) + 2^{c₁} − 2^{c₂}`. At `λ = 0` the cherries have opposite parity: every
  `u`-term is `≡ 2 mod 4`, the sum over `|U| = 3` is `≡ 2 mod 4`, and with `c₁, c₂ ≥ 2` the difference is `≡ 2 mod 4`; if `c₁ = 1` no `u` shares `Q₁`'s parity and the
  difference is negative. So a `λ = 0` swap changes the tier, **deciding swaps have `λ ≥ 1`**, and with claims 29c, 30, 31 **`d_pair ≥ 0` on every
  cherry-swap-decided pair** (`≥ 4` when the reflected chords resolve), with no `[T]` input left (identity and `E₁ ≠ E₂` asserted on 19,612 `λ = 0` swaps).
- `[P]` *Single-point moves* (32b). For `C₁ = U + p`, `C₂ = U + p′`, `|U| = 4`, `v₂(p′ − p) = λ`, `L = λ + 2`, all `μ_u = v₂(u − p) < λ`, and the top level `μ* = max μ_u` held by an odd
  number of `u`: `δ_a = 2^L − 2^{μ*+2}` exactly, `δ_s ≥ 2^L` (`σ = τ²`, the four order-`−1` terms of `τ` cancel), `δ_r ≥ 2^L + 4` (claim 30c), so the Vandermonde resolves
  and `d_pair = 0` (60 random moves in the harness).
- `[T]` Random single moves without the odd top count can have `δ_a ≥ δ_s` (183 of 3,000); of the 117 deciding single moves at `N = 9, 11` (all `μ_u < λ`,
  `λ ∈ {3, 4}`), 90 have an odd top count, and 27 have `μ = (0, 0, 1, 1)`, where `δ_a < δ_s` holds numerically (32 < 44, 56 < 64) but is not proved.
- `[C]` (32c) *What remains for R2 at an even least tier:* the deciding pair attains the s-sum's final order, so `d ≥ 0` is exactly
  `ord(Σ_{other committees} w_S) ≥ ord S + 4N − 20`; the rest can sit below the pair's `w`-term (at `N = 9`, `d − d_pair = −16` with `d = 12`), a whole-sum statement on
  the remaining committees; plus the `μ = (0, 0, 1, 1)` single moves. The prize is not proved.

**(33) The `μ = (0, 0, 1, 1)` single moves and the group structure after the pair `[P]` / `[T]` / `[D]`** (harness `experiments/o026qn_bridge_excess.py`, claim 33).

- `[P]` (33a) *Pair identity.* For two points `u₁` and `u₂ = u₁ + D`, with `y = x^{p−u₁}`, a move `p → p + h` multiplies the pair's chords by
  `1 + (1 + x^h)·[(1 + x^{−D}) + (1 + x^h) + (y·x^{−D} − 1)(1 + x^h)]·y / ((1 + y)(1 + y·x^{−D}))`.
- `[P]` (33a) *The `μ = (0, 0, 1, 1)` single moves when the `μ = 0` pair sits at distance `A₁ = λ`* (`λ ≥ 2`; the `μ = 1` pair at distance `A₂`). The class-level
  Vandermonde ratio splits as `R₀·R₁`. `ord(R₀ − 1) = 2^{λ+1} − 1`: the expected tie at `2^{λ+1} − 2` cancels by itself, because `v₂(D + h) > λ` and the bracket has
  order `2^λ + 1`. The reflected chords are `Q²`, with `Q` the same product at the odd points `(k_u + k_p)/2` and step `2h`. With `δ_a = 4·ord(R − 1)` and
  `δ_s = 2·ord(Q − 1)`:
  `A₂ < λ`: `δ_a = 4(2^λ + 2^{A₂} − 4)`, `δ_s − δ_a = 12`; `A₂ = λ`: `δ_a = 4(2^{λ+1} − 2)`, `δ_s − δ_a ≥ 6`; `A₂ > λ`: `δ_a = 4(2^{λ+1} − 4)`, `δ_s − δ_a = 12`.
  So `δ_a < δ_s`, the Vandermonde resolves and `d_pair = 0` (exact `δ_a`, the `δ_s` bound and `δ_a < δ_s` asserted on 45 random configurations covering the three cases).
- `[T]` The proof assumes `A₁ = λ`. All 17 deciding `(0, 0, 1, 1)` moves at `N = 9` have it; without it `δ_a ≥ δ_s` occurs in 845 of 5,009 random moves.
- `[T]` (33b) *After the pair the cancelling unit is a tie group, not a second pair.* Components are the `σ₅` families (the tied least pair merged into one) and the
  split-cherry cubes (flip every split cherry: 2 or 4 committees). Grouped by `s`-order (the levels of the tournament), on 87 sets (`N = 7`: 62, `N = 9`: 25)
  every group below `ord S` cancels to `≥ ord S` in the `s`-sum, and every group's `w`-sum lies at `≥ ord S + 4N − 20`, hence `d ≥ 0`. On the tie set
  `(5, 9, 149, 165, 173, 221, 253)` (`ord S = 136`, `d = 12`) the deciding pair sits at level 124 with `d_pair = 12`; a second group at level 132 (one family and
  three cubes) cancels to 212 in `s` but only to 196 in `w` — that is the `d − d_pair = −16` of (32c), a four-component tie group. Families never fall below their
  own `s`-order (single committees by 27a/30b, swap pairs by 29–32, `[P]`); cubes (11 of 193) and tie groups can, but stay `≥ ord S`.
- `[D]` / `[T]` (33c) *Parity link.* `d ≡ 4·ord_T σ₅ mod 8` (from 29f); on 60 random seven-point sets `d > 0` exactly when `ord_T σ₅` is odd (58 even with `d = 0`,
  2 odd with `d > 0`), consistent with `o026qo` claim 43.
- `[C]` *Residual of R2 is now a group bound:* every tie group of the tournament, and every split-cherry cube, keeps its `w`-sum at or above the least level's final
  `s`-order; plus the `μ = (0, 0, 1, 1)` moves with `A₁ ≠ λ`. The prize is not proved.

**(34) The `(0, 0, 1, 1)` table for every `A₁`, split-cherry cubes, and the level-132 square `[P]` / `[T]` / `[C]`** (harness `experiments/o026qn_bridge_excess.py`, claim 34).

- `[P]` (34a) *The `(0, 0, 1, 1)` table for every `A₁`* (`λ ≥ 2`, (33a)'s pair identity). With `R = R₀R₁`, `r₀ = ord(R₀ − 1)`, `r₁ = ord(R₁ − 1)`:
  `r₀ = 2^λ + 2^{A₁} − 2`, `2^{λ+1} − 1`, `2^{λ+1} − 2` for `A₁ <, =, > λ`; `r₁ = 2^λ + 2^{A₂} − 4`, `2^{λ+1} − 2`, `2^{λ+1} − 4` for `A₂ <, =, > λ`.
  For `Q = Q₀Q₁`: `q₀ = 2r₀ + 2` (`A₁ ≠ λ`) or `2r₀ + 1` (`A₁ = λ`); `q₁ = 2r₁ + 6` (`A₂ ≠ λ`) or `≥ 2r₁ + 3` (`A₂ = λ`). Hence `δ_s ≥ 4·min(r₀, r₁) + 2`
  and `δ_a = 4·min(r₀, r₁)` when `r₀ ≠ r₁`: the Vandermonde resolves off the *danger set* `r₀ = r₁`, which is `(A₁, A₂) = (1, 2)` with `λ ≥ 3`,
  `A₁ > λ = A₂`, and `λ = 2`, `A₁ = 1`, `A₂ > 2`. There the two pairs cancel each other and `δ_a ≥ δ_s` occurs (10 of 10 sampled). Table asserted on 60 configurations.
- `[T]` All 17 deciding `(0, 0, 1, 1)` moves at `N = 9` have `A₁ = λ`, so they avoid the danger set; the family-tie reason is `[C]`.
- `[P]` (34b) *One-split cubes.* A one-split cube is a single move of a cherry point to its partner: `λ = c` (the inner cherry distance), `|U| = 4`,
  `μ_u < c` (cherries are unique nearest pairs). So `s_cube = T_c + min(δ_a, δ_s)` and `w_cube = T_c + min(δ_a, δ_r)`, and with `δ_r ≥ 2^L + 4` (30c),
  `w_cube ≥ min(s_cube, T_c + 2^L + 4)`. `[T]` The tier inequality `T_c + Σ 2^{L_i} + 4 ≥ ord S` holds on all 559 cubes of 52 sets (42 at `N = 7`, 10 at `N = 9`),
  so a one-split cube with `s_cube ≥ ord S` has `w_cube ≥ ord S`. `[P]` A multi-split cube is a sum of one-split pairs along any split cherry `i`, so
  `w_cube ≥ min_pairs min(s(pair), T_c + 2^{L_i} + 4)`; `[T]` for some `i` this is `≥ ord S` on 208 of 216 multi-split cubes, the other 8 need pairs of pairs.
- `[T]` (34c) *The level-132 group of the tie set is a square.* On `(5, 9, 149, 165, 173, 221, 253)` (`ord S = 136`) its four components are a family, a
  two-split cube and two one-split cubes. Every proper sub-sum has equal `s`- and `w`-orders (pairs at 148 or 172, triples at 132); only the full
  four-term sum differs, 212 against 196: claim 14's square, the units losing bytes across a square rather than along an edge. Split as
  {family + two-split cube} + {two one-split cubes}, both halves sit at 172 in both sums, so the group's `w`-sum is `≥ 172 = ord S + 36`.
- `[C]` *Residual of R2, restated:* a pairs-of-pairs bound for multi-split cubes and squares — a second-difference form of (30c) for the `w`-units
  (the mixed Hasse coefficient of a cube's `w`-sum against the `a`- and `ŝ`-cubes) — plus the family-tie reason that deciding `(0, 0, 1, 1)` moves avoid
  `r₀ = r₁`. The prize is not proved.

**The committee sum is a moment: `σ₅ = P₃P₇ + P₅²` in the centre-of-mass frame `[P]` / `[T]` / `[D]`** (harness `experiments/o026qr_moment_collapse.py`).

- *Picture.* Over `F₂` the five-body committee sum is a two-body quantity. Put the `N` points `y_a` in their centre-of-mass frame,
  `w_a = y_a + ȳ = Σ_{c≠a}(y_a + y_c)` (the spring force on `a`), and take the odd multipole moments `P_m = Σ_a w_a^m`. Then `σ₅` is the `2 × 2`
  Hankel determinant of `P₃, P₅, P₇`: the defect of Cauchy–Schwarz for the moment sequence, zero for a single atom. Its depth is the cost of
  a second centring.
- `[P]` (1) *Frobenius–Andreief collapse.* Over `Z`, `Σ_{|B|=5} Vand(z_B)² = det[p_{i+j}(z)]_{0≤i,j≤4}`. Mod 2 the left side is the Frobenius image of
  `Σ_B Vand(z_B)`, and `p_0 = N`, `p_{2m} = p_m²`, so the determinant is a polynomial in `p₁, p₃, p₅, p₇`. With `p₀ = 1` it equals `Φ²` with
  `Φ = p₁^{10} + p₁⁷p₃ + p₁⁵p₅ + p₁³p₇ + p₁²p₃p₅ + p₁p₃³ + p₃p₇ + p₅²`; with `p₀ = 0` it is `0`. Squaring is injective on `F₂[u]`, so
  **`σ₅ = Φ(q₁, q₃, q₅, q₇)`, `q_m = Σ_a y_a^m`, for odd `N`**, and `σ₅ = 0` for even `N` (Theorem C2's first half, re-derived in one line).
- `[P]` (2) `Φ` is the odd Newton relation `R₃` of `notes/THE_IMAGE_AND_THE_INDUCTION_20260920.md` §13.2 reduced mod 2: the committee sum is the obstruction to
  the `N` points' odd moments being those of three points.
- `[P]` (3) *Centred form.* `Σ_B Vand(y_B)` is translation-invariant and translating by `ȳ` kills `p₁`, so
  `σ₅ = P₃P₇ + P₅² = Σ_{a<b}(w_aw_b)³(w_a + w_b)⁴ = P₃²·Var_ν`, with `ν = Σ_a w_a³ δ_{w_a²}` (mass `P₃`, mean `P₅/P₃`). Checked against the direct
  committee sum on 46 sets, `N = 5` to `11`.
- `[P]` (4) *Dilation form.* In characteristic 2, `y_{ea} = y_a·Box_e(x^a)`, so the power sums are one-body sums over dilated sets `Y_e = Σ_{a∈K} y_{ea}`:
  `q₁ = Y₁`, `q₃ = (Y₁ + Y₃)/u`, `q₅ = (Y₃ + Y₅)/u²`, `q₇ = (Y₁ + Y₃ + Y₅ + Y₇)/u³`. `σ₅` is a fixed polynomial in four one-body sums over `K, 3K, 5K, 7K`.
  `[D]` At `x = ζ_{2n}` dilation by odd `e` is the Galois element `ζ ↦ ζ^e`, so the four are conjugates of the one trace
  `α = Σ_{a∈K}(ζ^a + ζ^{−a})`. These are the odd harmonics, the square-wave part; the even harmonics are folded (level `n/2`) data. This is the shape of the
  Kronecker argument of that note's §13.3.
- `[P]` (5) *Mod 4.* With `p_{2m} = p_m² − 2E_m` exactly (`E_m = e₂(z^m)`), `det[p_{i+j}] ≡ N·Φ² (mod 4)` identically. The pair corrections `E_m` drop out,
  and `N ≡ 1 − 2c_N (mod 4)` is the factor of the Witt split (o026qp claims 7–8).
- `[P]` / `[T]` (6) *Ties.* Every leading coefficient over `F₂` is 1, so `2 ord P₅ = ord P₃ + ord P₇` forces cancellation and `ord σ₅ > 2 ord P₅`.
  `[T]` This tie is the common case (40 of 46 sets; typically `ord P₃, P₅, P₇ = r + 3, r + 5, r + 7`, `r ∈ {1, 3}`).
- `[D]` *What it changes.* The `s`-side of the squeeze, `S mod 2 = u^{10}σ₅²`, is now a two-body sum over at most `N(N−1)/2` pairs (against `C(N, 5)`
  committees), with explicit one-body weights `w_a³`. The `w`-side (`B/2 = e_N²D(Q)`) needs the same treatment. `Q` is only infinitesimally
  translation-invariant (`D₀Q = 0`; finite translations change it, checked), so its centred form is not automatic. The prize is not proved.

**(35) The certificate is a square in Box coordinates: R2 is `ord Λ ≥ ord σ₅ − 1` `[P]` / `[T]` / `[D]`** (harness `experiments/o026qn_bridge_excess.py`, claim 35).

- *Picture.* The certificate side of the squeeze is not a committee sum at all once it is written in moments. It is a derivation of
  one symmetric function, weighted by a one-body algebraic weight. Its order is the order of a single derivative `Λ`, and the `4N − 20` of
  the squeeze is Frobenius bookkeeping: the degree of homogeneity, not cancellation.
- `[P]` (35a) *Leave-one-out form and moment form.* From `B/2 = e_N²·D(Q)` (claim 23; o026qo claims 27–28), using `D(e_N²) = 0` in
  characteristic 2, `∂_jε² = 0` and `∂_jε = 1/η_j²`, with `P = e_N²Q`:
  - `∂P/∂η_j = η_j²·e^{(j)}_{N−2}·[s·e^{(j)}_{N−2} + g·e^{(j)}_1]`, where `s = e₃ + e₁e₂`, `g = e_N + e₁e_{N−1}`, and `e^{(j)}` omits point `j`.
  - Hence `B/2 = Σ_j y_j^{−1}·∂P/∂η_j`.
  - Equivalently, with `M_i = Σ_j η_j^i/y_j`: `B/2 = s(e_{N−1}²M₀ + e_N²M₋₂) + g(e₁e_N M₀ + gM₁ + e_{N−1}M₂)`.
  - The weights `1/y_j` may be shifted by `c + c′η_j`, because `Σ_j∂_jQ = 0` and `Σ_jη_j∂_jQ = 2Q = 0`. In particular `B/2` is invariant
    under `y → 1/y`.
  - Asserted on 8 sets, `N = 5` to `11`.
- `[P]` (35b) *Box square root.*
  - `P` is homogeneous of degree `2N + 2` over `F₂`, so at `η = u·b²` (with `b_j = Box_{k_j}`) we get
    `∂P/∂η_j = u^{2N+1}·(∂P/∂η_j)(b)²`. Also `1/y_j = x·z_j²` with `z_j = x^{−(k_j+1)/2}`.
  - Hence **`B/2 = x·u^{2N+1}·Λ²`**, with `Λ = Σ_j z_j·(∂P/∂η_j)(b)`. With `S mod 2 = u^{10}σ₅(b)²`, this gives
    **`d = 2(ord Λ − ord σ₅(b) + 1)`**.
  - So R2 at stable levels is exactly `ord Λ ≥ ord σ₅(b) − 1`, with no `N`-dependent constant.
  - `s = p₃ + p₁³ = P₃` is the centred moment of o026qr claim 3, and is translation invariant; `g` is not.
  - `z_j` solves `x z² + (1 + x)b_j z + 1 = 0`.
  - Asserted on the same sets: `d = 36, 12, 4, 0, 0, 0, 0, 0`.
- `[T]` (35c) *Which terms set `ord Λ`.*
  - In Box variables the five moment-form terms sit 7 to 99 below `ord Λ` (30 random sets): with plain weights four of them tie and
    cancel; with centred weights (`z + Σz`) two tie, `s·e_N²M₋₂` and `g·e_{N−1}M₂`.
  - The pole moment `M₋₂` does not carry the `4N − 20`; (35b) does. No centring tried aligns the `B`-side with `P₃, P₅, P₇` beyond
    `s = P₃`.
  - Named set: `ord Λ = 83`, plain term orders `(20, 20, 20, 40, 20)`, centred `(–, 40, –, 59, 40)`.
- `[T]` (35d) *Tropical FRI probe* (o026qr claim 11).
  - The excess at `n = 64, 128, 256, 512` is `68, 36, 36, 36` (named set) and `12, 12, 12, 12` (tie set).
  - At stable levels the minimal `B`-leaf is 1 (`×24, ×72` named; `×32, ×60` tie set) and the minimal `S₁`-leaf is 0.
  - The tie-set structure (`d − d_pair = −16`, the level-132 square) has no signature in the leaves: they are totals of the committee
    sums.
- `[D]` (35e) The diameter tournament is a lossless re-encoding (`v = n·cont₂ + ord_{x+1}` of the primitive part). At stable levels it is
  claim 26's Lucas weight, on the same layer as `B/2 mod 2`. R2's pair, cube and square cancellations happen among the leaves of the
  committee summands, upstream of the tie rule.
- `[C]` *R2, restated:* `ord Λ ≥ ord σ₅(b) − 1`.
  - `Λ` is a derivation (one-body algebraic weight `z`) of `P = e_N²(e₁e₃ε² + P₃ε + e₂)`, with `ε = Σ1/η`.
  - `σ₅(b) = P₃P₇ + P₅²`.
  - `P₃` is shared by the two sides.
  - Next: expand `Λ` in centred moments and test `Λ ≡ π^{−1}σ₅(b)·unit` on aligned skeletons. The obstruction is the non-invariant part
    `g`, together with the `e^{(j)}_{N−2}` weights.
  - The prize is not proved.

**(36) `Λ` is not a derivative of `σ₅`; R2 lives in the odd part of `Λ` `[T]` / `[X]` / `[D]`** (harness `experiments/o026qn_bridge_excess.py`, claim 36).

- `[T]` `ord D_zσ₅ ≥ ord σ₅(b) + 1` on 33 sets (excess 1, 3, 7, 11, 23); on aligned sets `ord Λ = ord σ₅ − 1`.
- `[X]` Hence no decomposition `P = σ₅·A + C` routes R2 through `D_zσ₅`: `D_z(σ₅A)` has order `≥ ord σ₅`, so the leading tick of `Λ` comes from
  the non-`σ₅` part of `P` (`g` and the leave-one-out factors `e^{(j)}_{N−2}`). Termwise, `D_zσ₅ = P₇D_zP₃ + P₃D_zP₇` with
  `ord D_zP_m = ord P_m`, but `σ₅` sits far below the moments (named set: `20, 24, 28` against `66`).
- `[T]` `ord Λ` is odd, so the Frobenius odd part leads: `ord Λ = 1 + ord Λ′` with `Λ′ = dΛ/dx = B_Λ²`, and **R2 ⟺ `ord(dΛ/dx) ≥ ord σ₅(b) − 2`**.
- `[T]` For the twist `τ = x dσ₅/dx`, `ord τ − ord σ₅` is even, and `Λ + τ` is never deeper than both.
- Asserted rows: named `(ord σ₅, ord Λ, ord D_zσ₅, ord τ, d) = (66, 83, 67, 66, 36)`, tie set `(58, 63, 59, 58, 12)`, `d = 4` set
  `(50, 51, 51, 50, 4)`.
- `[D]` *Next (scratch, to be banked):* expanding `P` in the mean, `P(w + b̄) = Σ_m b̄^{2m}H_{2m}(w)` (odd pieces vanish by `D₀P = 0`). The top
  pieces are `e₃²`, `e₃e₅` and `σ₅` itself in the `e`-form `e₃X + e₅²` (`e₃ = P₃`). R2 then reduces to the Wronskian bound
  `ord(e₅D_ζe₃ + e₃D_ζe₅) ≥ ord(e₃X + e₅²) − 1`: the same pair `(e₃, e₅)` as a Hankel on one side and a Wronskian on the other.
  The prize is not proved.

**(37) The certificate expanded in the mean: the committee Hankel reappears as a Wronskian `[P]` / `[T]` / `[D]`** (harness `experiments/o026qn_bridge_excess.py`, claim 37).

- `[P]` (37a) *Only even pieces.* With `H_k = Δ^{[k]}P` the Hasse pieces along the diagonal `Δ = Σ_j∂_j`: `D₀P = ΔP = 0` and
  `Δ^{[2m+1]} = Δ^{[1]}Δ^{[2m]}` in characteristic 2, so every odd piece vanishes. Hence `P(w + b̄) = Σ_m b̄^{2m}H_{2m}(w)` and
  `Λ = Σ_m b̄^{2m}D_ζH_{2m}(w)`, with centred weights `ζ` and `b̄` a unit (asserted on 7 sets).
- `[T]` (37b) *Universal pieces* (Schwartz–Zippel over `GF(2^31)`, `N = 7, 9, 11`).
  - `H_{2N−4} = e₃²` (when `N ≡ 1 mod 4`).
  - `H_{2N−6} = e₃e₅`.
  - `H_{2N−8} = e₃X + e₅² = σ₅`, with `X = e₇ + e₂e₅ + e₃e₄` and `e₃ = P₃`; when `N ≡ 1 mod 4` it is `σ₅ + e₅²`. This is the `e`-form of
    `σ₅ = P₃P₇ + P₅²`.
  - For `N = 7`: `H₄ = e₇e₃e₂ + e₆e₃² + e₅²e₂ + e₅e₄e₃`, `H₂ = e₇² + e₇e₄e₃ + e₆e₅e₃`, `H₀ = e₇²e₂ + e₇e₆e₃`.
- `[T]` (37c) `ord D_ζH_{2m} ≥ ord σ₅ − 1` for every `m` on 33 sets. On the 29 aligned sets the top term `D_ζ(e₃e₅)` sits at exactly
  `ord σ₅ − 1`.
- `[D]` (37d) *Reduction.* R2 follows from the termwise bound. Its hardest case is the Wronskian bound
  `ord(e₅D_ζe₃ + e₃D_ζe₅) ≥ ord(e₃X + e₅²) − 1`: the pair `(e₃, e₅)` appears as a Hankel on the committee side and as a Wronskian on the
  certificate side.
- `[T]` / `[D]` *Next (scratch, to be banked).*
  - Interpolate the centred weight as `ζ_j = a(w_j)`. The power-weight Wronskians are `W₁ = W₂ = W₄ = 0`, `W₀ = e₅e₂ + e₄e₃`,
    `W₃ = e₇e₃ + e₅²`, `W₆ = e₃W₃`. So `σ₅ = W₃ + e₃W₀`: the weight `w³` produces the Hankel.
  - For `N = 7` exactly: `W_ζ = (a₃ + a₅e₂ + a₆e₃)σ₅ + a₅(e₇P₅ + e₆e₃²)`, with `ord a₃ = −1`. The single lost tick is the Jacobian
    `(1 + x)b` of the weight's quadratic `xζ² + (1 + x)bζ + 1 = 0`.
  - R2 at `N = 7` then rests on two order facts: `ord a₃ = −1` (with `ord a₅, ord a₆ ≥ −3`), and `ord(e₇P₅ + e₆e₃²) ≥ ord σ₅ + 2`.
  - The prize is not proved.

**(38)–(39) The Wronskian by weight degree; the one lost tick is the weight's Jacobian `[P]` / `[T]` / `[C]`** (harness `experiments/o026qn_bridge_excess.py`, claims 38–39).

- *Picture.* Interpolate the certificate's weight `ζ` at the centred points. The Wronskian splits by weight degree, and the cubic component
  produces exactly the committee Hankel `σ₅`. Its coefficient `a₃` has order `−1`, which is the single tick R2 allows. It is the pole of
  `ρ = x/(1 + x)`, i.e. of the Jacobian `(1 + x)b` of the weight's quadratic. Everything else must sit deeper.
- `[T]` (38) *Power-weight Wronskians* (Schwartz–Zippel, `N = 7, 9`):
  - `W₁ = W₂ = W₄ = 0`; `W₀ = e₅e₂ + e₄e₃`; `W₃ = e₇e₃ + e₅²`; `W₆ = e₃W₃`;
  - `W₅ = e₇e₅ + e₆e₃² + e₅e₄e₃` (`+ e₉e₃` at `N = 9`).
  - Hence `σ₅ = W₃ + e₃W₀`.
  - `[P]` Centring forces `a₀ = Σ_{m≥1}a_mP_m`. So `W_ζ = Σ_m a_mU_m` with `U_m = W_m + P_mW₀`, `U₃ = σ₅` and `U₆ = e₃σ₅`.
  - At `N = 7`, exactly: `W_ζ = (a₃ + a₅e₂ + a₆e₃)σ₅ + a₅(e₇P₅ + e₆e₃²)`.
- `[P]` (39) **`ord a₃ = −1` exactly, for every `N ≥ 5`.**
  - *Box chords:* `ord(Box_a + Box_b) = 2^{v₂(a−b)−1} ≥ 2`, so every centred point has order `≥ 2`.
  - *Hensel:* `F(z) = xz² + (1 + x)(b̄ + w)z + 1` has `ord F′ = 1` and `ord F(x⁻¹) ≥ 3`. So the weight is a single power series
    `Z(w) = Σc_nw^n`, with `c_n = (c_{n−1} + ρ[n even]c_{n/2}²)/b̄` and `ord c_n ≥ −(2^{⌊log₂n⌋} − 1)`; in particular `ord c₃ = −1`.
  - *Interpolation keeps orders:* the remainder coefficients of `T^n mod Π(T − w_j)` have order `≥ 2(n − m)`.
  - Hence `ord a₃ = −1` exactly for every `N ≥ 5`, and `ord a_m ≥ −(2^{⌊log₂m⌋} − 1)` for all `m < N` when `N = 7, 9`. For larger `N` the
    `n = 2^K` corrections can beat this; the first case is `N = 15`, `m = 14`.
- `[T]` *`N = 9`.*
  - `U₁ = U₂ = U₄ = 0`, `U₃ = σ₅`, `U₆ = e₃σ₅`; `W₇` and `W₈` are explicit; `P₇ = X + e₂²e₃`.
  - Every `a_mU_m` has order `≥ ord σ₅ − 1`, with only `m = 3` attaining it.
  - Margins above the needed depths: `m = 5` needs `+2` and sits at `+4/+8`; `m = 7` needs `+2`, at `+8`; `m = 8` needs `+6`, at `+16..+28`.
- `[C]` *The depth family:* `ord U_m ≥ ord σ₅ + 2^{⌊log₂m⌋} − 2` for odd `m ≥ 5` and for `m = 2^k ≥ 8`. With (39) this gives the Wronskian bound.
  - At `N = 7` the only open member is `ord(e₇P₅ + e₆e₃²) ≥ ord σ₅ + 2`. It is tight: equality holds on the named, tie and `d = 4` sets.
  - The prize is not proved.

**(40) R2 at `N = 7` is one Hankel-minor inequality `[P]` / `[T]` / `[C]`** (harness `experiments/o026qn_bridge_excess.py`, claim 40).

- *Picture.* After the expansion in the mean and the split by weight degree, every piece of the certificate at `N = 7` lies in the ideal
  generated by three objects:
  - the committee Hankel `σ₅ = det[[P₃, P₅], [P₅, P₇]]`;
  - its raised minor `Y`;
  - one more element `H₂`, which `Y` controls.
  
  R2 asks only that raising the second row of the Hankel costs at least two more orders.
- `[T]` (40a) *Ideal membership* (Schwartz–Zippel over `GF(2^31)`).
  - `D_ζH_k = Σ_{n≥1} a_nU_n(H_k)`, with `U_n(H) = D_{w^n}H + P_nD₁H` and `U₁ = U₂ = 0`.
  - At `N = 7`, every `U_n(H_k)` is an explicit `e`-polynomial combination of `σ₅`, `Y = e₇P₅ + e₆e₃²` and
    `H₂ = e₇² + e₇e₄e₃ + e₆e₅e₃`.
  - Also `e₃H₂ = e₇σ₅ + e₅Y`.
- `[P]` (40b) *Reduction.*
  - Given (40a), claim 39 (`ord a₃ = −1`; `ord a₄, a₅, a₆ ≥ −3`) and `ord e_k ≥ 2k`, every term of `Λ` has order `≥ ord σ₅ − 1`, provided
    `ord Y ≥ ord σ₅ + 2` and `ord H₂ ≥ ord σ₅ + 2`.
  - The binding entries are `a₃σ₅`, `a₅Y` and `a₅H₂`.
  - `[T]` On 33 sets, `ord e₅ ≥ ord e₃` and `ord e₇ ≥ ord e₃ + 2`. With `e₃H₂ = e₇σ₅ + e₅Y` these turn the `Y` fact into the `H₂` fact.
  - Hence **R2 at `N = 7` ⟸ `ord Y ≥ ord σ₅ + 2`**, with equality on the named, tie and `d = 4` sets.
- `[T]` (40c) *Hankel form* (`N = 7, 9, 11`).
  - `U₅(top) = P₃P₉ + P₅P₇ + P₃⁴ = det[[P₃, P₅], [P₇, P₉ + P₃³]]` and `U₇(top) = P₃P₁₁ + P₅P₉`.
  - At `N = 7`, `Y = U₅ + e₂σ₅` with `ord e₂ ≥ 4`.
  - So **R2 at `N = 7` reads `ord det[[P₃, P₅], [P₇, P₉ + P₃³]] ≥ ord det[[P₃, P₅], [P₅, P₇]] + 2`**: the same first row, with the second row
    raised by one Hankel step.
  - The `P₃³` correction is essential. The plain minor `P₃P₉ + P₅P₇` often sits up to 70 below `σ₅`, where it ties with `P₃⁴` and cancels.
- `[C]` The raised-minor inequality above, and its family for larger `N` (claim 39's depth family). The prize is not proved.

**(41) The raised-minor family; R2 at `N = 7` stress-tested `[T]` / `[P]` / `[C]`** (harness `experiments/o026qn_bridge_excess.py`, claim 41).
- `[T]` `ord Y ≥ ord σ₅ + 2` (π-ticks) holds on 9,500 seven-point class sets: random, wide-random, cherry-heavy, near-cube, and the Galois orbit of
  `{1,5,9,17,33,37,49}` with dilations and lifts. The minimum gap is 2, and every orbit set sits exactly at 2, so the orbit is the extremal family.
- `[T]` The top piece's raised minors in centred moments (`N = 9, 11, 13`):
  - `U₃ = σ₅`;
  - `U₅ = P₃P₉ + P₅P₇ + P₃⁴`;
  - `U₇ = P₃P₁₁ + P₅P₉`;
  - `U₉ = P₃P₁₃ + P₅P₁₁ + P₃²P₅²`;
  - `U₆ = P₃U₃`, `U₈ = P₃U₅ + P₅U₃`.
  
  Each odd member is `det[[P₃, P₅], [P_{2k+3}, P_{2k+5} + (square)]]`. The minimum gaps observed over `σ₅` are 2, 6 and 10 (needed 2, 2, 6).
- `[C]` `ord U_{2k+1} ≥ ord σ₅ + 2^{⌊log₂(2k+1)⌋} − 2` for every odd `N`. At `N = 9` only the top piece is tight; the full `N = 9` ideal
  membership is not computed. The prize is not proved.

**The committee sum and its raised minor are Prony residuals; a 2-adic Stieltjes property `[P]` / `[T]` / `[C]`** (harness `experiments/o026qr_moment_collapse.py`, claim 12).
- *Picture.*
  - A five-point committee cannot be built from three atoms, so every object in R2 vanishes on configurations that look like three
    centred atoms (pigeonhole).
  - Fit the three atoms (Prony): `f(T) = T³ + (P₅/P₃)T + P₃` reproduces `P₃` and `P₅`, and `ρ_a = f(w_a)` is point `a`'s residual from the
    fitted atoms.
  - Then the committee sum is quadratic in residuals and the raised minor is cubic:
    **`σ₅ = P₃·Σ_a w_aρ_a²`**, **`U₅ = P₃·Σ_a ρ_a³`**.
  - R2 at `N = 7` (`ord U₅ ≥ ord σ₅ + 1` in `u`) says that a cube of residuals is deeper than a square of residuals times a position.
- `[P]` *Proof.* `ρ` is orthogonal to `1, w, w², w³, w⁵`. Expand `w·f(w)²` and `f(w)³`, and use `p_{2m} = p_m²`. Asserted on 25 sets
  (`N = 5..11`), and `U₅ = σ₅ = 0` on 200 centred triples.
- `[P]` *Padé form* (fold, scratch):
  - With `ρ(s) = f_odd/(z f_even) = Σr_is^i`, `r = (P₃, P₅, P₇, P₉ + P₃³, …)`, we have `σ₅ = r₁r₃ + r₂²` and `U₅ = r₁r₄ + r₂r₃`.
  - With `ρ/s = r₁/(1 + g₁s/(1 + g₂s/(1 + …)))`, **`U₅/σ₅ = g₁ + g₂ + g₃`**.
  - For three centred atoms, `Y = U₅ + e₂σ₅` is divisible by `s⁵`, against `s¹` for `σ₅`.
- `[C]` **2-adic Stieltjes property:** for centred Box points, every S-fraction coefficient `g_i` has `u`-order `≥ 1`.
  - Scratch censuses (fold/jetR2): all 11,440 seven-subsets of classes `0..15`, plus 3,000 random at `N = 7`, about 2,350 at `N = 5, 9, 11`,
    and arbitrary odd `k` — no failure.
  - It fails for linear digit models, so it is specific to Box (Dickson/Chebyshev) points: the 2-adic counterpart of positivity of
    Stieltjes coefficients for real nodes.
  - It implies R2 at `N = 7`. The prize is not proved.

**(42) The raised minor over the committee sum is a mean of the Prony derivative `[P]` / `[T]`** (harness `experiments/o026qn_bridge_excess.py`, claim 42).
- `[P]` In char 2, with `f(T) = T³ + e₂T + P₃` (`e₂ = P₅/P₃`) and `ρ_a = f(w_a)`: `Σρ² = 0` and `ρ³ = wρ²f′(w) + P₃ρ²`. Hence
  **`U₅/σ₅ = Σ_a w_aρ_a²f′(w_a) / Σ_a w_aρ_a²`**: the mean of `f′(T) = (T + √e₂)²` under the signed measure `wρ²`. Equivalently,
  `U₅/σ₅ = ⟨w²⟩_{wρ²} + ⟨w²⟩_{w³}`, a difference of two mean-square positions; `f′(θ_i) = θ_jθ_k`. Asserted on 60 sets.
- `[T]` Both means have order `≥ 1` (`u`) on 300 random sets, so R2 at `N = 7` follows from these two bounds.
  - Each bound says that a denominator cancels at most one `u`-unit deeper than its numerator.
  - The equality cases (the Galois orbit `{1,5,9,17,33,37,49}`, the named set, the tie set) have residual levels `4 + 2 + 1`. The
    shallowest four lie on a 2-adic parallelogram (the quad of the exact five-point law): 56 of the 59 tight sets out of 1,500. The prize is
    not proved.

**R2 at `N = 7` reduced to the 2-adic Stieltjes property; the S-fraction is built from committee sums `[P]` / `[T]` / `[C]`** (harnesses `experiments/o026qp_no_carry.py` claims 93–98, `experiments/o026qr_moment_collapse.py` claim 13).
- `[P]` (o026qp 93–96) *Monomial forms, Hankel shift, Padé identity, three atoms.*
  - `Q = e₇P₅ + e₆e₃² = m_{(7,1⁵)} = e₂σ₅ + U₅`.
  - `ρ(S) = f_odd/(z f_even) = Σr_iS^i` with `r = (P₃, P₅, P₇, P₉ + P₃³, …)`.
  - `σ₅ = r₁r₃ + r₂²` and `U₅ = r₁r₄ + r₂r₃`.
  - With the S-fraction `ρ/S = r₁/(1 + g₁S/(1 + g₂S/…))`: **`U₅/σ₅ = g₁ + g₂ + g₃`**.
  - For three atoms, `Y = U₅ + e₂σ₅ = s⁵(…)`.
- `[T]` (o026qp 97) *Shoelace node law.* `ord B_node ≥ ord A_node + 1` at every node. The 1,500-set split is 574 unique-minimum / 912
  diagonal–node ties / 14 other; the diagonal–node cancellation is the obstruction to a node-by-node proof.
- `[T]` (o026qp 98) The S-fraction of `ρ` is `u`-integral on every seeded set, and on the large scratch census of o026qr claim 12. It fails
  for digit models. The gap is 1 exactly when `g₃` alone has order 1.
- `[P]` / `[T]` (o026qr 13) **Every Hankel determinant of `ρ` is a committee sum.**
  - `H_k^{(0)}(ρ) = σ_{2k+1} = Σ_{|B|=2k+1}Vand(w_B)`.
  - `H_k^{(1)}(ρ) = τ_{2k+1} = Σ_{|B|=2k+1}Vand(w_B)·e_{2k}(w_B)`, the committee sum weighted by how nearly the committee contains the centre
    of mass.
  - These are `[P]` for `k ≤ 2` and `[T]` for `k ≤ 4`.
  - So `g_{2k−1} = τ_{2k+1}σ_{2k−1}/(σ_{2k+1}τ_{2k−1})` and `g_{2k} = σ_{2k+3}τ_{2k−1}/(σ_{2k+1}τ_{2k+1})`.
  - The 2-adic Stieltjes property is therefore a convexity statement about committee sums of all odd sizes: growing a committee by two
    costs strictly more depth each time. At `N = 7` the largest committee sums are single products, `σ₇ = Vand(all)` and
    `τ₇ = Vand(all)·e₆`, so the chain is anchored by sums with no cancellation.
- `[T]` *Circle side* (scratch, fold `schur.py`). The Verblunsky coefficients of the circle points `t^{k_a}` are `ε`-integral; random units
  are not. The Szegő–Geronimus bridge is undefined in characteristic 2 (the symmetric measure has mass `2N = 0`), so it gives no transfer.
- `[C]` The 2-adic Stieltjes property (o026qr claim 12). The prize is not proved.

**(43) The Stieltjes ladder at `N = 7`: committee log-convexity, residue sums, and one tight rung `[P]` / `[T]` / `[D]`** (harness `experiments/o026qn_bridge_excess.py`, claim 43).
- `[P]` (43a) *Dictionary.* `σ₁ = τ₁ = 1`, `σ₃ = P₃`, `τ₃ = P₅`, `σ₅ = P₃P₇ + P₅²`, `τ₅ = P₅(P₉ + P₃³) + P₇²`, `σ₇ = V`, `τ₇ = Ve₆`. Hence:
  - `g₁ = P₅/P₃`
  - `g₂ = σ₅/(P₃P₅)`
  - `g₃ = P₃τ₅/(σ₅P₅)`
  - `g₄ = VP₅/(σ₅τ₅)`
  - `g₅ = e₆σ₅/τ₅`
- `[P]` (43b) *Residue forms* (complementation). With `F(T) = Π(T + w_a)`:
  - `σ₅/σ₇ = X = Σ_iw_i/F′(w_i)²`;
  - `τ₅/σ₇ = e₆Y + 1/e₇`, where `Y = Σ_i1/(w_iF′(w_i)²)`.
- `[P]` (43c) *Ladder.* Each product of neighbours is a committee log-convexity:
  - `g₁g₂ = σ₅/σ₃²`
  - `g₂g₃ = τ₅/τ₃²`
  - `g₃g₄ = σ₃σ₇/σ₅² = P₃/(VX²)`
  - `g₄g₅ = τ₃τ₇/τ₅²`
- `[T]` (43d) On 401 sets every `g_i ≥ 1` and every rung `≥ 2` (`u`). Tightness always comes as an adjacent pair split `1 + 1`, never single,
  never three. The Galois orbit has `g = (2, 11, 1, 1, 7)`.
- `[D]` (43e) A tight rung (1,2) or (2,3) cancels inside `g₁ + g₂ + g₃`. So **R2 at `N = 7` is tight exactly when the rung (3,4) is tight**,
  i.e. when `2·ord X = ord P₃ − ord V − 2`.
- `[T]` *The rung needs a cluster-level parity.* The point terms `X_i = w_i/F′(w_i)²` always reach their minimal order an even number of times:
  cherries and parallelograms pair up (twice on 353 of 403 sets, four times on 50). So `X` cancels beyond its smallest term.
  - On the orbit and the tie set, `X` sits at the first merge level of the cluster tree with an odd cluster count. At the tight sets the
    four-point minimum is the 2-adic parallelogram again.
  - The target is the cherry/fold calculus of §27.5f applied to the residue mass `X`. The prize is not proved.

**Fold-time: the R2 slack doubles forward in time, and the tight sets are fixed points `[T]` / `[D]`** (harness `experiments/o026qr_moment_collapse.py`, claim 14).
- *Picture.* Read successive folds as time. Under the configuration fold `k → 2k − 1`, every chord's Dickson part is squared by the chord law
  (`Box_{2a−1} + Box_{2b−1} = Box_{2m−1}D_{(a−b)/4}²`) and leading coefficients stay 1. So orders double, while inequality constants do not.
- `[T]` The R2 gap `g = ord U₅ − ord σ₅` (`u`) maps to `2g` when `g ≥ 2`, and stays exactly 1 when `g = 1`. Over three folds the sequences
  are `(2,4,8)`, `(3,6,12)`, `(4,8,16)`, and `(1,1,1)` on the 12 tight sets of 250. This is the configuration-level twin of the tropical FRI
  rule: double, or double minus one on a tie.
- `[D]` *Inverse fold.* Inverting the fold (recovering `e^{ikθ}` from `cos kθ`) divides by `sin kθ`, the Jacobian of the Joukowski map. That
  is the single tick of R2 (o026qn claim 39's `ord a₃ = −1`).
  - Forward in fold-time the slack can only grow, so an induction must start from configurations that are not folds of coarser ones.
  - On the 2-adic tree, every subtree is such a fold; only the top split is new. The prize is not proved.

**(44) The residue mass is a sum over tree nodes `[P]` / `[T]`** (harness `experiments/o026qn_bridge_excess.py`, claim 44).
- `[P]` *Node-sum identity.*
  - With `λ_i = 1/F′(w_i)`, `X = σ₅/σ₇ = Σ_iw_iλ_i²` (claim 43) and `Σλ_i = 0`.
  - On the 2-adic tree, give each node its least class as representative. Let `δ_ν = w_rep(B) + w_rep(A)` (order = the node's chord) and
    `Λ(B) = Σ_{j∈B}λ_j`, the partial residue mass of the child not holding the representative.
  - Telescoping, plus additivity of squaring in characteristic 2, gives **`X = Σ_{internal ν} δ_ν·Λ(B_ν)²`**: each node contributes its
    dipole times the square of one child's partial residue mass. This is the weighted form of tie lemma 27.2's recursion.
  - Asserted on 302 scratch sets and 15 harness sets.
- `[T]` *Leading structure.*
  - The minimal node terms always sit at odd|odd splits.
  - A unique minimal node sets `ord X` (263 of 302).
  - Two tied minimal nodes cancel (39 of 302); this is the parallelogram exception of 27.2.
  - On the Galois orbit, the quad `{0,4,8,12}` supplies two cherry terms at −64 (π-ticks) that cancel, and `X` lands at −50.
  - A cherry gives two equal point terms but only one node term, which is why the point-level parity fails.
- *Open.* The closed order of `Λ(B)` (a divided difference of `Π_{i∉B}1/(T + w_i)` over `B`) and the rung comparison with `P₃`'s least
  family. The prize is not proved.

**Integrality needs the whole torus structure: ablations of the chord law `[T]`** (scratch, fold `jetR2/ablate.py`, `chordmodels*.py`).
- Exact S-fraction orders were recomputed from the Hankel/committee-sum dictionary (o026qr claim 13). The Box census still stands (500 sets
  at `N = 7`, 200 at `N = 9`, 60 at `N = 11`, all integral), and so does the deletion table (Box 432/432).
- Writing `y_a = y_{k₀} + M_aD_{(k_a−k₀)/4}(u)` and replacing one factor breaks integrality in every case:
  - the midpoint unit `M_a`: 5/40;
  - the Dickson unit part: 3–6/40;
  - the whole Dickson factor: 7/40.
- Perturbing Box points by `u^L·(random)` breaks integrality for `L ≤ 8`.
- Geometric circle points `q^k`, for any base `q`, are integral, since `u ↦ (q + 1/q)²` transfers it.
- `[D]` Integrality is carried by the exact torus structure: the points `t^{k_a}` form a subset of one cyclic group. The chord law has to be
  used as a cocycle across all pairs at once. This is also where fold-time acts linearly (`q ↦ q²`, `k ↦ 2k − 1`). The prize is not proved.

**The configuration's tangent: tangent addition glues halves; the fold law; no single odd modulus certifies `G ≠ 0` `[P]` / `[T]` / `[X]`** (harness `experiments/o026qp_no_carry.py`, claims 99–102; scratch `me/gmodall.py`, `me/twounit.py`).
- `[P]` (99) **Tangent gluing.** For any split `K = A ⊔ B`, `ρ_K = (ρ_A + ρ_B)/(1 + Sρ_Aρ_B)`, and a single point has `ρ = w_a`.
  - So `ρ_K` is the tangent of the configuration's total angle: the characteristic-2 form of `tan(Σθ_a) = e_odd/e_even`.
  - Equivalently `z f′/f` is additive.
  - The gluing is linear in the log-derivative, but the S-fraction of a glued set is not.
- `[P]` (100) **Fold law.** For odd `k`: `y_{2k−1} = 1 + D_{(k−1)/2}(u)·y_k`, i.e. `y_{2k−1}(u) = y_k(u²) + u^{−1}D_{(k−1)/2}(u²)` (characteristic-2
  Cassini). Every chiral set is a fold `K = 2K♭ − 1`, and the top split of `K` is the residue split of `K♭` mod 4.
- `[T]` (101) Both halves of the fold law are needed: perturbing either the even (parent) part or the odd (Dickson) part breaks
  integrality, from `u¹` up to `u⁸`. There is no termwise fold recursion: `ord g_i(K) = 2·ord g_i(K♭)` on only a minority of sets.
- `[D]` (102) The fold and the gluing are exact. Integrality needs the torus structure on both halves at once. The missing step is an order
  statement for the S-fraction of the tangent sum `(ρ₀ + ρ₁)/(1 + Sρ₀ρ₁)` of the two folded halves: a 2-adic Lambert addition theorem.
- `[T]` / `[X]` *Odd moduli* (the triangular fold, `D_3 ≡ u³ mod 3`).
  - The committee sum `S₁` is never `≡ 0` mod 3 or mod 5 at levels 32 and 64 (120 sets each); it always vanishes at level 16, below birth.
  - The certificate's genuine zeros (configurations with antipodal pairs, e.g. classes 9, 73 and 61, 125) vanish modulo every prime 3–23.
  - Nonzero certificates are occasionally divisible by 3: 2 of 31 at level 32, for example `ks = (65,69,221,105,109,241,253)`. So `G` is
    not a 2-unit, and no single odd modulus certifies `G ≠ 0`.
  - `[X]` The "depth = archimedean average of `log|B_J|`" route, which needs `G` to be a 2-unit. The prize is not proved.

**(45) The partial residue mass is a Hasse derivative of the outsiders; its order is tree data `[P]` / `[T]`** (harness `experiments/o026qn_bridge_excess.py`, claim 45).
- `[P]` (45a) *Setup.* `Λ(B) = Σ_{j∈B}G_B(w_j)/F_B′(w_j)` is the divided difference `G_B[w_B]` of `G_B(T) = Π_{i∉B}1/(T + w_i)`. Expanding at a
  centre `c ∈ B`, with `t_j = w_j + c` and `R_i = 1/(c + w_i)`:
  **`Λ(B) = G_B(c)·Σ_{n≥m−1}h_n(R)h_{n−m+1}(t_B)`**.
  - `B`'s own residue mass (the `n < m − 1` part) vanishes.
  - The first surviving term is the `(m−1)`-th Hasse derivative of the outsider product.
- `[P]` (45b) *Leading order.* By the isosceles property, `ord Λ(B) ≥ −S_B − (m−1)d_ν`, with equality when `C(a + m − 2, m − 1)` is odd. Here:
  - `m = |B|` and `a = |A|` (the sibling);
  - `S_B` is the sum of chords from `B` to the outside;
  - `d_ν` is the node's chord.
  
  The node term of claim 44 then has order exactly `d_ν − 2S_B − 2(m−1)d_ν`. Lemma 27.2's parity rule is the case `m = 1`.
  `[T]` All 742 odd-binomial nodes on 150 sets attain this order exactly; even-binomial nodes sit deeper. Asserted on 78 nodes.
- `[T]` (45c) *The rung (3,4).* The trivial bound `ord P₃ ≥` (minimal triple energy) already gives `2·ord X ≤ ord P₃ − ord V − 4` (π) on 142 of
  150 sets. The remaining 8 need `σ₃ = P₃`'s own cancellation (its least family) in the same tree terms, and the parallelogram tie rule
  for node terms. Then the rung is a combinatorial inequality on the 2-adic tree. The prize is not proved.

**Γ, ζ and Gauss sums: the depths share Kummer's digit arithmetic, but no Gauss-sum bridge explains them `[P]` / `[D]`** (harness `experiments/o026qp_no_carry.py`, claims 103–104).
- `[P]` (103) **Box coefficients over `Z`.** With `T = x + 1/x − 2`: `Box_{2s+1}(x) = Σ_c ((2s+1)/(2c+1))·C(s+c, 2c)·T^c`.
  - The 2-adic valuation of each coefficient is the number of carries in the binary sum `(s − c) + 2c` (Kummer).
  - Each unit part is a product of Morita `Γ₂` values (Legendre–Morita factorisation of `n!`).
  - Mod 2 the coefficient is `C(s+c, 2c)`, the carry-free Lucas case of claim 87.
  - So the binary digit sums in the frozen depths (o026qn claim 26) come from the same digit arithmetic as Legendre's `v_p(n!)`,
    Stickelberger and Gross–Koblitz. `Γ₂` unit parts first appear at the second digit, binomials mod 4, which is the band-law layer.
  - Checked for `s < 40` (identity) and `s < 300` (carry count).
- `[D]` (104) *Why there is no deeper bridge.*
  - Committee terms are products of cyclotomic units in a field where 2 is totally ramified (a single prime). Stickelberger describes how a
    Gauss sum spreads over several primes, so it says nothing here. 2-power Gauss sums are 2-adic units.
  - Hasse–Davenport and Γ duplication are distribution (norm) relations. In characteristic 2 they reduce to Frobenius, a relabelling.
  - The fold law (claim 100) and the gluing (claim 99) are *addition* laws of the torus (cosine and tangent addition). Γ has no addition law,
    and the obstruction lives exactly in those addition laws.
  - Gross–Koblitz's leading coefficients for `p = 2` are all 1, so first-order cancellation is the same F₂ parity count. There is no general
    depth bound for sums.
  - `[X]` A Gauss-sum or `Γ₂` explanation of the accidents. The prize is not proved.

**The Stieltjes property covers the whole raised-minor family at every odd `N` `[P]` / `[T]`** (harness `experiments/o026qp_no_carry.py`, claims 105–109).
- `[P]` (105) For the top Taylor piece, `U_m = P₅P_{m+2} + P₃P_{m+4} + P₃²P_{m+1}` for every `m`. This reproduces `U₃ = σ₅`, `U₅`, `U₇`, `U₉`.
- `[P]` (106) With `M_j = det[[r₁, r₂], [r_j, r_{j+1}]]` and `W` the S-fraction tail from `g₃`:
  - `Σ_jM_js^j = σ₅s²W/(1 + (g₁ + g₂W)s)`;
  - `Σ_kU_{2k+1}s^{k+1}(1 + sρ²) = Σ_jM_js^j`;
  - hence **`U_{2k+1}/σ₅ = [s^{k−1}] W/((1 + g₁s + g₂sW)(1 + sρ²))`**;
  - even members satisfy `U_{2k} = Σ_{i≥1}r_iU_{2(k−1−i)+1}`.
- `[P]` (107) *Integrality is enough.* If every `g_i` has `u`-order `≥ 1`, then `ord U_{2k+1} − ord σ₅ ≥ k − 1` and `ord U_{2k} − ord σ₅ ≥ k`. This
  covers the depth family `2^{⌊log₂m⌋−1} − 1` needed by o026qn claim 41, at every odd `N`; equality is possible only at `m = 2^L + 1`.
- `[T]` (108) Checked on 36 sets (`N = 7, 9, 11`): every gap is `≥ k − 1`, with equality only at `m = 3, 5`.
- `[D]` (109) So the 2-adic Stieltjes property implies R2 at `N = 7` (via o026qn claim 40's ideal membership, `[T]`), and implies the top-piece
  depth facts at every odd `N`. The lower Taylor pieces at `N ≥ 9` remain. The prize is not proved.

**The lower Taylor pieces close: the 2-adic Stieltjes property implies R2 at `N = 7` and `N = 9` `[P]` / `[D]`** (harness `experiments/o026qp_no_carry.py`, claims 110–113).
- `[P]` (110) *Exact Taylor pieces.* Substitute `e_k(w + t) = Σ_iC(N−i, k−i)t^{k−i}e_i(w)` into
  `P = e_N²Q = e₁e₃e_{N−1}² + (e₃ + e₁e₂)e_{N−1}e_N + e₂e_N²` and read `H_k = [t^k]P(w + t)`.
  - Only even `k` occur, and `H_{2N−6} = e₃e₅`.
  - At `N = 7` this reproduces claim 37's list, so that `[T]` becomes `[P]`.
  - `U_n = D_{w^n} + P_nD₁` acts as `U_ne_k = Σ_{i<k}e_{k−1−i}P_{n+i} + [k odd]P_ne_{k−1}`.
- `[P]` (111) *Continuants.* If the S-fraction `ρ/s = e₃/(1 + g₁s/(1 + … + g_Ms))` exists (`M = N − 2`), then every `e_k`, every power sum and
  every `U_n(H_k)` is a polynomial over F₂ in `(e₃, g₁, …, g_M)`.
- `[P]` (112) *Exact computer algebra* at `N = 7, 9, 11` (17, 38 and 67 nonzero `(piece, n)` pairs). Every monomial `e₃^aΠg_i^{b_i}` of every
  `U_n(H_{2m})` is divisible by `σ₅ = e₃²g₁g₂`, with weight `3(a−2) + (b₁−1) + (b₂−1) + Σ_{i≥3}b_i ≥ 2^{⌊log₂n⌋−1} − 1`. The slack is 0 only
  at `U₃`, `U₅` of the top piece.
- `[D]` (113) *Consequence.*
  - With claims 37–39 (`Λ = Σ_mb̄^{2m}Σ_na_nU_n(H_{2m})`, and `ord a_n ≥ −(2^{⌊log₂n⌋} − 1)`, `[P]` at `N = 7, 9`), the Stieltjes property gives
    every term of `Λ` order `≥ ord σ₅ − 1`.
  - **So R2 at `N = 7` and `N = 9` follows from the single conjecture o026qr claim 12**, with no Schwartz–Zippel step left in the chain.
  - At `N ≥ 11` the piece side holds (`N = 11` exact; `N = 13` passes in scratch). The only missing input is a bound on the interpolation
    coefficients `a_n` valid for all `N`; claim 39's bound fails from `N = 15`.
  - The prize is not proved.

**(46) The rung is a variance on the tree; one separation lemma left `[P]` / `[T]` / `[C]`** (harness `experiments/o026qn_bridge_excess.py`, claim 46).
- `[P]` (46a) *The rung is a variance.*
  - Cauchy–Binet with additive squaring gives `σ₃/σ₇ = μ₁μ₅ + μ₃²`, where `μ_k = Σw^kλ²` and the even moments vanish.
  - With `ρ_i = w_iλ_i²/X` (so `Σρ = 1`): **`Q = σ₃σ₇/σ₅² = ⟨w⁴⟩ + ⟨w²⟩² = Σ_{i<j}ρ_iρ_j(w_i + w_j)⁴ = Σ_νδ_ν⁴ρ(B_ν)ρ(B_ν^c)`**.
  - The rung is `ord Q ≥ 4` (π). Only a lower bound is needed, so no cancellation in `Q` has to be controlled.
- `[P]` (46b) `σ₃ = P₃ = Σ_νδ_ν²W(B_ν)`, with `W(B) = Σ_Bw`. `[T]` On the 8 exceptional sets of (45c) this node form has no cancellation.
- `[P]` (46c) The leading node terms of `X` are always cherries.
- `[P]` (46d) `ord M(B_ν) ≥ t* + 2 − d_ν`. An odd number of leading cherries forces `ord Q ≥ 8`. Seven points carry at most three cherries, so the
  only open case is exactly two tied cherries.
- `[P]` (46e) At their lowest common ancestor `κ` (chord `e`), the node term of `Q` has order exactly `4e − 2r`, with `r = ord X − t*`. So at `κ` the
  rung is the tie rule `r ≤ 2e − 2`, tight exactly at equality.
- `[C]` (46f) **Separation lemma:** `ord X ≤ ord M(B_ν) + 2d_ν − 2` at every node; equivalently every node term of `Q` is `≥ 4`.
  - `[T]` Every node term is `≥ 4` on 300 sets, and `r ≤ 2e − 2` on all 127 two-cherry ties (54 equalities).
  - Symbolically over all 9,842 labelled seven-leaf trees (bits `≤ 7`), all but 20 are closed by (46d) and the tie rule. The 20 have shape
    `1+(2+(2+2))`, tight at a chord-4 node.
  - The tight sets (97 of 2,500) all have two tied leading cherries separating as deeply as allowed: shapes `(2+1)+4`, `2+(1+4)`,
    `1+((1+2)+(1+2))`, `1+(2+(1+(1+2)))`. The prize is not proved.

**Stieltjes ⟹ R2 without interpolation; induction on `N` by a tropical convolution `[P]` / `[T]` / `[D]`** (harnesses `experiments/o026qp_no_carry.py` claims 114–117, `experiments/o026qr_moment_collapse.py` claim 15).
- `[P]` (o026qp 114) *Recurrence.* For `n ≥ N`, `U_n(H) = Σ_{j=2}^Ne_jU_{n−j}(H)`. This holds because `w_i^n` and `P_n` both satisfy the
  characteristic-2 Newton recursion. It propagates the parity-refined weight law `L(n) = (n−3)/2` (odd `n`) and `n/2` (even `n`) from the base
  window `n < N` to all `n`.
- `[P]` (115) *No interpolation.* Use the Hensel series `Z(w) = Σc_nw^n` directly (`ord c_n ≥ −(2^{⌊log₂n⌋} − 1)`, o026qn claim 39). Then
  `Λ = Σ_mb̄^{2m}Σ_{n≥1}c_nU_n(H_{2m})`. Since `2L(n) ≥ 2^{⌊log₂n⌋} − 2`, every term has order `≥ ord σ₅ − 1`.
- `[P]` (116) The base windows hold exactly at `N = 7, 9, 11`, and at `N = 13` in scratch.
- `[D]` (117) **The 2-adic Stieltjes property implies R2 at `N = 7, 9, 11`** with no interpolation bound. For every odd `N`, R2 follows from it plus
  one finite base-window check, whose binding term is the top piece already proved for all `N`.
- `[T]` / `[D]` (o026qr 15) *Induction on `N` along the tree.*
  - At the top split `K = K₀ ⊔ K₁`, every cross chord has the node's order `d`, so
    `ord σ_m(K) ≈ min_j[ord σ_j(K₀) + ord σ_{m−j}(K₁) + j(m−j)d]`.
  - `[T]` On 60 sets this is never shallower than the true order, and exact on 175 of 180 cases.
  - `[D]` Writing `j(m−j) = (m² − j² − (m−j)²)/2`, the right side is `m²d/2` plus an infimal convolution. So strong convexity of the
    committee-sum profile (second differences `≥ d`) passes from the halves to the whole and climbs the tree. Its step-2 form is the Stieltjes
    ladder.
  - The prize is not proved.

**The squeeze for every odd `N` rests on one conjecture: a generating function for all certificate pieces `[P]` / `[D]`** (harness `experiments/o026qp_no_carry.py`, claims 118–122).
- `[P]` (118) *Closed Taylor expansion.* With `η = w + t`:
  - `e_N(η) = F(t)`, `e_{N−1}(η) = F′(t)`, `e₁(η) = t`;
  - `e₂(η) = e₂ + ct²` and `e₃(η) = e₃ + te₂ + ct³`, where `c = [N ≡ 3 mod 4]` (Lucas);
  - with `s = t^{−2}`, `tF′(t) = t^NB(s)` and `F(t) = t^{N−1}(tB + A)`.
  
  Then **`P(w + t) = t^{2N−2}B²(e₃ρ + e₂ρ²) + c·t^{2N}A²`**. The square term is killed by every `U_n`. In particular `H_{2N−4} = (1+c)e₃²` and
  `H_{2N−6} = e₃e₅`.
- `[P]` (119) *All `n` at once.* With `D_y = Σ_ny^nU_n`, `v = y²` and `T(v, s) = ρ(v)ρ(s) + e₃vs(ρ(v) + ρ(s))/(v + s)`:
  **`Σ_ny^nΣ_mt^{2m}U_n(H_{2m}) = t^{2N−2}B(s)²(1 + yρ(s))T(v, s)/(y(1 + yρ(v)))`**. Checked coefficient by coefficient at `N = 7, 9, 11` (13 in
  scratch).
- `[P]` (120) *Kernel.* `T = σ₅·v²s²·Ω`, where every `v^as^b` coefficient of `Ω` is a polynomial in the S-fraction coefficients `g_i`, homogeneous
  of degree `a + b`.
- `[P]` (121) *Consequence.*
  - Every `U_n(H_{2m})` is `σ₅` times monomials of weight `≥ ⌈(n−3)/2⌉ + (j − 2)`, uniformly in `N`.
  - With claim 115, **the 2-adic Stieltjes property (o026qr claim 12) implies R2 for every odd `N`**.
  - Inputs: o026qn claims 35, 37 and 39, and existence of the S-fraction (it fails only in degenerate cases such as `P₅ = 0`).
- `[D]` (122) The Stieltjes property itself is not reached by the tropical gluing (o026qr claim 15). That gluing gives lower bounds on the
  committee-sum orders, and strong convexity controls only products of neighbouring `g`'s. A proof needs a matching `τ`-profile convolution and
  exactness of both. **The whole squeeze now rests on o026qr claim 12.** The prize is not proved.

**The Stieltjes property as one interleaved profile; the top-split gluing excess is at most one tick `[P]` / `[T]` / `[C]`** (harness `experiments/o026qp_no_carry.py`, claims 123–125).
- `[P]` (123) *The target as one interleaved profile.* With `s_k = ord σ_{2k+1}` and `t_k = ord τ_{2k+1}`, interleave `u = (s₀, t₀, s₁, t₁, …)` and
  write `Δ_i = u_i − u_{i−1}`. Then **`ord g_i = Δ_{i+2} − Δ_i`**: the Stieltjes property says that both increment sequences `t_k − s_k` and
  `s_{k+1} − t_k` increase by at least 1 at every step. σ-convexity alone is the sum of two consecutive conditions (the rungs of o026qn
  claim 43).
- `[T]` (124) *Top-split gluing of `σ`* (`N = 7`, 40 harness sets and 150 scratch sets).
  - The true order is never shallower than the tropical value.
  - When it is deeper, it is deeper by exactly 1, and only at a unique minimiser `j`; two-way ties in `j` are always exact.
  - So the excess is not a parity cancellation between different `j`. It sits inside one inner sum, and the exact gluing is the full
    `e_i`-weighted bilinear pairing of the halves.
  - `τ` glues through the same hierarchy, since `e_{m−1}(B) = Σ_ie_i(B₀)e_{m−1−i}(B₁)`.
- `[C]` (125) *Minimal remaining hypothesis.* The excess law (0 or 1, and 1 only at a unique minimiser) for both the `σ`- and the `τ`-profile,
  plus an interleaving of the two profiles' minimisers at adjacent `j`, would give the Stieltjes property. The prize is not proved.

**The one-tick gluing excess is a fold-critical tie of one cluster `[P]` / `[T]` / `[D]`** (harness `experiments/o026qp_no_carry.py`, claims 126–129).
- `[T]` (126) At the top split, `τ`'s minimiser is at `σ`'s `j`, or two steps toward the even-sized half. It is never adjacent (160 sets).
- `[P]` (127) *The `m = 3`, `j = 1` inner sum.*
  - For fixed `b, c`, the map `x ↦ (x + w_b)(x + w_c)` is additive up to a constant in characteristic 2. So the odd half collapses to its sum
    `w₀`:
    **`S₁ = Σ_{b<c∈K₁}V(w₀, w_b, w_c) = Q(c₁) + s₂η² + s₂²η`**, with `η = w₀ + c₁` (order `d`), `s₂ = e₁(K₁ − c₁)` and
    `Q(c₁) = (e₃ + e₁e₂)(K₁ − c₁)`.
  - `s₂η²` is the tropical term. `Q(c₁)` is the second-order cross term: the odd half folded onto the even half's reference point.
- `[T]` (128) *The tie law at `m = 3`.* `ord Q(c₁) ≥ ord s₂ + 2d` always, with equality exactly when there is an excess (120 harness cases and
  300 scratch sets).
  - This is a single-cluster inequality for an even cluster `K₁` and parent chord `d`: `ord(e₃ + e₁e₂)(K₁ − c₁) ≥ ord e₁(K₁) + 2d`. In effect
    it says `e₃` must cancel along with `e₁`.
  - The individual inner sum can be deeper by 3, but `σ₃` as a whole is deeper by exactly 1.
- `[D]` (129) *Not done:* general `(m, j)`, where the polynomials have degree `> 2` and the additive collapse does not generalise directly; the
  `τ`-profile; the induction up the tree. At `m = 3` the Stieltjes property now lives in the single-cluster inequality above. The prize is not
  proved.

**(47) The pair tie rule: two tied cherries rise by at most `2e − 2`, the log-derivative gap of two dipoles `[P]` / `[T]`** (harness `experiments/o026qn_bridge_excess.py`, claim 47).
- `[P]` (47a) *Difference times sum.* With `z² = x`: `b_J + b_K = D_{K−J}(x)·E(J+K)`, where `E(s) = D_{2s+1}(z)/D_1(z)` is a unit. Every chord is a
  Dickson factor of the class difference times a unit of the class sum: the sum-to-product formula.
- `[P]` (47b) *Derivative lemma.* On `F₂((u))` the odd-in-`u` part of `f` is `x·f′`, so `ord f ≤ ord f′` and squares have zero derivative.
  Below the root, `dlog δ = dlog E(s)`, and `ord(dlog E(s) + dlog E(s′)) = 2^{v₂(s−s′)+1} − 2`.
- `[P]` (47c) *Normalised derivative bound.* For any node term `T_c`, `ord X ≤ t_c + ord(X/T_c)′`, with term orders
  `(t_μ − t_c) + 2^{v₂(s_μ − s_c)+1} − 2`. **The `2d − 2` of the separation lemma is exactly the log-derivative gap of two dipoles splitting
  at chord `d`.**
- `[P]` (47d) *Pair tie rule.* For two tied cherries, `T₁/T₂ = (E(s₂)/E(s₁))·(square)`. The pair rises by at most `2^{v₂(s₁−s₂)+1} − 2`, and a
  tie forces this to equal `2e − 2`.
- `[P]` (47e) At a four-point `κ` the pair rises by exactly `e` iff an even number of outsiders sit at chord `e/2`. Otherwise the rise is
  governed by `ord ψ`, and `[T]` `ord ψ = e − 1` (rise `2e − 2`) on 600 sets.
- `[T]` (47f) Of 63 two-cherry ties in 600 sets, 62 are closed by proved criteria. The set `[1, 3, 10, 11, 23, 26, 31]` needs
  `ord ψ = e − 1`. The 20 trees of shape `1+(2+(2+2))` are closed whenever the least derivative term is unique.
- `[D]` (47g) The tropical route is not shorter: it needs the same tie rule, plus a "never shallower" lemma that is non-trivial.
- *Remaining for R2 at `N = 7`:* prove `ord ψ = e − 1`, and a "unique least derivative term" lemma at the other nodes. The prize is not proved.

**The single-cluster law by recentring down the cluster tree `[P]` / `[T]` / `[D]`** (harness `experiments/o026qp_no_carry.py`, claims 130–133).
- *Target.* For an even cluster `K` with top chord `δ`, **`ord Q ≥ ord P₁ + δ`**, where `Q(K) = P₃(x) + P₁(x)³`. Since `δ ≥ 2d`, this gives
  claim 128's `ord Q ≥ ord P₁ + 2d`. The stronger "`+2δ`" is false: equality at `δ` occurs at 180 of 453 even|even nodes.
- `[P]` (130) *Odd|odd node.* `P₁ = c + (order ≥ 2δ)`, so `ord P₁ = δ`, and every term of the recentred `Q` has order `≥ 4δ`. So
  `ord Q − ord P₁ ≥ 3δ`.
- `[P]` (131) *Even|even node.*
  - Exact recursion: `Q(K) = Q(K′) + Q(K″) + P₁″(P₁′ + c)(P₁ + c)`, and the cross term has order `ord P₁″ + 2δ`.
  - By induction, the law holds as soon as the two halves' sums cancel at most one chord deep:
    `k := ord(P₁′ + P₁″) − min(ord P₁′, ord P₁″) ≤ δ`.
  - Equality is the fold-critical case.
- `[T]` (132) `k ≤ δ` holds at every even|even node tested: 453 nodes in the harness (180 at equality) and 1,437 in scratch (505 at equality).
  Odd|odd nodes are always strict.
  - It fails for generic points, so this is where the Box structure enters.
  - By claim 87 it is a Lucas-digit statement about the two halves' class sets.
- `[D]` (133) `m = 3` is proved modulo (132). Not done: `m = 5` (the degree-4 maps no longer collapse), the `τ`-profile, and the parent induction
  toward claim 123. The prize is not proved.

**(48) The exact pair-rise law at a four-point tie; the direct route at `N = 7` turns into cases `[P]` / `[T]` / `[X]`** (harness `experiments/o026qn_bridge_excess.py`, claim 48).
- `[P]` (48a) *The pair-rise law.*
  - The points are a Joukowski image, `b_J = (Y_J + x/Y_J)/(1 + x)` with `Y_J = x^{−2J}`.
  - At an odd-parity tie with a four-point `κ`, `ψ = τH`, where `τ = 1 + x^{q₁−q₂}` has order `e/2`.
  - `H = H_GP + (#outsiders)·π^{e/2−1} + O(π^{e/2})`. The Joukowski parts sit at the odd order `e/2 − 1`, so they cannot meet `H_GP`, which has
    only even orders. By Frobenius, `H_GP ≡ 1 + Σ_ow^{M−n_o}`.
  - Hence the pair rises by:
    - `e` for an even number of outsiders at chord `e/2`;
    - `2e − 2` for an odd number whose far outsiders pair up level by level;
    - `2e − 2d*` otherwise, with `d*` the largest far level taken an odd number of times.
  - `[T]` Exact on 127 four-point ties.
- `[X]` (47e)'s "`ord ψ = e − 1`" is not general: the caterpillar `4+1+1+1` (outsider chords 2, 4, 8, `e = 16`) rises by 24.
- `[X]` "A unique least derivative term" at every node is false: in 24 of 63 ties two terms cancel at `2e − 2`.
- `[T]` Separation at `κ` holds in every sampled case: `r = min(exact pair rise, the uniquely least remaining term)`. The six-point `κ` has a
  uniquely least term on 11 of 11.
- *Open for the direct route:* the six-point pair law (shape `1+(3+3)`), and a case-free reason that one of the proved rules always applies.
  The general route (the Stieltjes property, o026qp 105–133) is now the main line for R2. The prize is not proved.

**The cancellation lemma: an even Box sum's order is a root multiplicity of its class polynomial `[P]` / `[T]`** (harness `experiments/o026qp_no_carry.py`, claims 134–137).
- `[P]` (134) For an even class set `X`, with `g_X(x) = Σ_{j∈X}x^j` over F₂: **`ord_u Σ_{j∈X}Box_{1+4j}(u) = mult_{x=1}g_X(x)`**.
  - With `x = 1 + ε`, `Σ_XBox = (xG² + Ĝ²)/ε = ((G + Ĝ)² + εG²)/ε`, where `G = g_X(x)` and `Ĝ = g_X(1/x)`.
  - That is an even square plus an odd term, so they cannot cancel. Since the sum lies in `F₂[[u]]`, the odd term decides.
  - So the order is read off the class set as divisibility by powers of `x + 1`, with no case analysis.
- `[P]` (135) *Cancellation lemma.* At a cluster node at bit `b` (`δ = 2^b`), with half indicators `x^rA(x^{2^{b+1}})` and `x^{r+2^b}B(x^{2^{b+1}})`:
  `μ(K) = 2^b·min(2μ(A+B), 1 + 2β)`, again an even-plus-odd split in `η = x^{2^b} − 1`. So two even halves' sums cancel by **0 or exactly `δ`**,
  never in between. At an odd|odd node, `μ(K) = δ`.
- `[P]` (136) Hence the single-cluster law (claims 130–131) holds for every even cluster of chiral Box points. With claim 127, at `m = 3` the
  inner sum is never shallower than tropical, and is deeper exactly at the fold-critical tie. **Claim 128 is now `[P]`: the `m = 3` rung of the
  gluing is closed.**
- `[T]` 3,000 scratch sets and 1,500 in the harness give `k ∈ {0, δ}` (326 / 174), never anything else.
- `[D]` (137) Open: `m ≥ 5` (degree-4 maps), the `τ`-profile, and the induction to claim 123's increments. The new handle for these: orders of
  class-set sums are multiplicities at `x = 1`, so ties become divisibility by powers of `x + 1`.
- *Harness repair.* Banking claims 130–133 (commit 2c4e992f) reused the function name `cluster_claims`. That silently shadowed claims 31–34,
  which then did not run. The function is now `single_cluster_claims`, and claims 31–34 run and pass again. The prize is not proved.

**(49) The `τ`-profile at `m = 3`: no one-tick excess `[P]` / `[T]`** (harness `experiments/o026qn_bridge_excess.py`, claim 49).
- `[P]` *The inner sum.* For a pair `b, c` (`σ = b + c`, `π = bc`), `V(a,b,c)·e₂(a,b,c) = σ(σa³ + (σ² + π)a² + π²)`. The additive collapse of
  o026qp claim 127 therefore survives except for the `a³` term.
  - With `η = w₀ + c₁`: **`T₁ = Q₅(K₁ − c₁) + s₂η⁴ + s₂⁴η + Q₃(K₀)s₂²`**, where `Q₅ = P₅ + P₁⁵`. This is the twin of
    `S₁ = Q(c₁) + s₂η² + s₂²η`.
  - `T₂ = 0`.
  - The odd half's extra term is harmless: `Q₃(K₀) = σ₃(K₀)` is translation-invariant and at least `6d` deep.
- `[P]` *`τ`'s single-cluster law:* `ord Q₅(K) ≥ ord P₁(K) + 3δ`, by the same recentring recursion.
  - Odd|odd nodes have margin `≥ 5δ`.
  - At even|even nodes, `Q₅ = Q₅′ + Q₅″ + P₁″A(A³ + P₁″³)` with `A = P₁′ + c`. The cross term has order exactly `ord P₁″ + 4δ`.
  - The law needs the cancellation bound `k ≤ δ`, which is o026qp claim 135, now `[P]`.
- `[P]` (via o026qp 135) **`ord T₁ = ord P₁(K₁) + 4d` always: at `m = 3` the `τ`-profile has no one-tick excess**, unlike `σ`'s `S₁`.
  `[T]` Checked on 150 sets and 1,500 clusters (`k ≤ δ` at all 718 even|even nodes).
- So both profiles' `m = 3` gluing laws are now proved. Open: `m ≥ 5` for both (the collapse fails), and the induction to o026qp claim 123's
  increments. The prize is not proved.

**One weighted single-cluster law for every committee size `[P]` / `[T]` / `[D]`** (harness `experiments/o026qp_no_carry.py`, claims 138–141).
- `[P]` (138) *The `m = 5`, `j = 1` inner sum.* For `|B| = 4`, `Σ_{a∈K′}F_B(w_a) = F_B(w₀) + e₁(B)σ₃(K′)`. So
  **`S₁ = Σ_{i=0..4}η^iW_{4,4−i}(K″) + σ₃(K′)W_{4,1}(K″)`**, with `W_{m,k}(X) = Σ_{|B|=m}V(B)e_k(B)` in relative coordinates. At `m = 3` this
  reduces to claim 127.
  - `[T]` `S₁` is never below tropical. It is deeper exactly when `K″` is fold-critical: chord `2d` and `ord W_{4,2} = ord W_{4,0} + 2d`.
  - The critical competitor is again an `e₂`-weight times the square of one fold.
- `[T]` (139) **Weighted single-cluster law.** For a cluster `K` with top chord `δ`, `m ≡ |K| mod 2`, and any monomial `e_λ`:
  `ord Σ_{|B|=m}V(B)e_λ(B) ≥ ord Σ_{|B|=m}V(B) + |λ|·δ/2`, with equality only for `λ = (2)`.
  - At `m = 2`, `λ = (2)` this is the single-cluster law of claims 130–136, which is proved.
  - Checked: 40 harness clusters (`|λ| ≤ 3`), 150 scratch clusters (`m ≤ 6`), 80 scratch clusters (`|λ| ≤ 4`).
  - `[X]` False in general (o026qn claim 55): the cluster `{0, 4, 6, 8, 12}` (`δ = 2`, `m = 3`) has `ord W_{(2)} = ord σ₃ + 1`.
- `[P]` (140) *Given (139), for every `m` and `j`.*
  - The cross product is homogeneous of degree `j(m−j)` and symmetric in each block, so
    `S_j = Σc_{λ,λ′}η^{j(m−j)−|λ|−|λ′|}W_λ(K₀)W_{λ′}(K₁)`.
  - Every inner sum is never shallower than tropical, and an excess needs a fold-critical `e₂` weight on one half.
  - The `m = 3` and `m = 5` laws are one statement.
- `[D]` (141) *What remains.* (139) for `m ≥ 3`. It is self-similar: weighted sums glue from the halves by (140), so the induction up the tree
  needs an analogue of the root-multiplicity dichotomy (claim 135) for glued unweighted sums. Also the `τ` gluing for `m ≥ 5` and claim 123's
  increments. o026qr claim 12 remains `[C]`. The prize is not proved.

**Committee sums as root multiplicities; the top-split excess is `2d − 1` `[P]` / `[T]` / `[D]`** (harness `experiments/o026qp_no_carry.py`, claims 142–145).
- `[P]` (142) *The chord in even/odd form.* Put `x = 1 + ε` and `s = a + b`. From `x^{2s+1} + 1 = (1 + x^s)² + εx^{2s}`:
  **`y_a + y_b = (x^a + x^b)²(1 + κ_ab)`, with `κ_ab = (1 + x^s)²/(εx^{2s})`.**
  - The first factor is an even square carrying the difference class, of `ε`-order `2^{v₂(a−b)+1}`.
  - `κ_ab` is `ε⁻¹` times a square carrying the sum class, of odd `ε`-order `2^{v₂(s)+1} − 1`.
  - So `V(B) = Vand(x^{j_B})²·Π_{a<b}(1 + κ_ab)`.
- `[P]` (143) **Every committee sum's order is a root multiplicity.** Expanding `Π(1 + κ)` over sets `S` of pairs, even `|S|` gives squares
  and odd `|S|` gives `ε⁻¹`-squares, so `σ_m = E_m² + ε⁻¹O_m²`. Even and odd `ε`-orders cannot cancel, and `σ_m ∈ F₂[[u]]`, so
  `ord_u σ_m = ord_ε E_m = mult_{x=1}(ε^M x^L E_m) − M` with `M = ⌊C(m,2)/2⌋`. This is the multiplicity of `x = 1` in a Laurent polynomial
  built from the class set alone; at `m = 2` it is claim 134.
  - `[T]` Checked on 108 sums in the harness (`m ≤ 4`) and 518 in scratch (`m ≤ 5`).
  - The pure term `S = ∅` (the Vandermonde committee sum of the monomials `x^j`) alone gives the order in about 98% of cases; the
    sum-class corrections are needed for the rest.
  - Claim 135's `0 or δ` dichotomy does not carry over directly. It used the even/odd split in `η = x^{2^b} − 1` at the top bit, and the
    `κ` factors depend on `j_a + j_b`, whose low bits lie below the fold.
- `[T]` (144) **The top-split excess is `0` or exactly `2d − 1`.** The true `ord σ_m` exceeds the tropical value of o026qr claim 15 by `0` or
  exactly `2d − 1`, `d` the top chord. The excess appears only at a unique minimiser; two-way ties are always exact.
  - Seen: `d = 1 → 1`, `d = 2 → 3`, `d = 4 → 7`, `d = 8 → 15` (scratch). 180 committee sizes in the harness, 374 in scratch, `d ≤ 16`.
  - So the one tick of claims 124–129 is the `d = 1` case of a run of `2d − 1` binary ones, the same run as the cherry tie of o026qn claim 29.
    For plain sums (`m = 2`) the dichotomy is `(0, d)` (claim 135).
  - `[X]` The `2d − 1` is not `κ`'s order `2^{v₂(s)+1} − 1`: they disagree when the shared low bits `r ≠ 0`.
- `[D]` (145) *What remains.* A proof of (144), meaning why the multiplicity of `E_m(K₀ ⊔ K₁)` is the tropical minimum or exactly `2d − 1`
  above it. Also the `τ` analogue and the induction to claim 123's increments. The natural move is claim 135's `η`-parity argument applied
  to `E_m`, with the low-bit `κ` terms treated separately. o026qr claim 12 remains `[C]`. The prize is not proved.

**(50) The `τ`-profile glues for `m = 3, 5, 7`; its excess sits at ties of `j`, not at the fold-critical `e₂` tie `[P]` / `[T]` / `[D]`** (harness `experiments/o026qn_bridge_excess.py`, claim 50).
- *Setting.* Seven centred points, top split `K = K₀ (odd) ⊔ K₁ (even)` with chord `d`. `T_j` is the inner sum of `τ_m` over committees with
  `j` points in `K₀`.
- `[P]` (50a) *The structure of each inner sum.*
  - `e_{m−1}(B) = e_{j−1}(B₀)e_{m−j}(B₁) + e_j(B₀)e_{m−j−1}(B₁)`.
  - In global coordinates the odd half holds the centre: its reference `c₀` has order `≥ 2d`, and the even half sits at `c₁ = c₀ + η`, of
    order `d`.
  - For the `n = m − j` points of `B₁`, the cross product and `e_{m−j}(B₁)` lead with `Π_b(c₁ + y_b)^{j+1}`. For odd `j` this is a function of
    squares, so its `y`-weights are `e_i(y)²`, never `e₂(y)`. The first is `e₁(y)²`, weight `λ = (1,1)`, strictly deeper by o026qp 139.
  - So the fold-critical `e₂` tie that gives `σ` its excess cannot reach `τ`'s leading term. The second piece, `e_{n−1}(c₁ + y)` with `n` even,
    carries only odd `e_i(y)` and one more `K₀` degree.
  - Hence **`T_j ≈ τ̃_j(K₀)·c₁^{(j+1)(m−j)}·σ_{m−j}(K₁)`**, where `τ̃_j(K₀) = Σ_{|B₀|=j}V(B₀)e_{j−1}(w_{B₀})` in global coordinates. The odd
    half carries the `τ` weight seen from the centre; the even half gives only its `σ`.
- `[T]` (50b) *Census* (`m = 3, 5, 7`, 300 sets, 1,452 inner sums).
  - Every inner sum sits exactly at `ord τ̃_j(K₀) + ord σ_{m−j}(K₁) + (j+1)(m−j)d`, including the 109 with fold-critical `K₁`.
  - `T_j = 0` for even `j`, and `σ_k(X) = 0` when `k` and `|X|` differ in parity.
  - `τ_m` equals the least candidate when it is unique (866 cases) and is exactly one tick deeper at each two-way tie (34 cases). No three-way
    tie appeared.
  - The harness repeats this on 40 sets: 196 exact inner sums, 116 unique minima, 4 ties.
- `[D]` (50c) *The `τ` convolution, conditional on o026qp 139:*
  `ord τ_m(K) = min_{j odd}[ord τ̃_j(K₀) + ord σ_{m−j}(K₁) + (j+1)(m−j)d]`, plus one tick at a two-way tie.
  - This mirrors `σ` (o026qr claim 15, o026qp 144) in reverse. `σ` has exact ties and its excess inside a unique minimiser. `τ` has exact
    inner sums and its excess only at ties. Claim 135's `0 or δ` does not enter `τ`'s top-split gluing.
- *Open.* `[C]` a step law for `τ̃` (the odd half's `τ` seen from the global centre), needed to recurse down the tree. A proof that a two-way tie
  gives exactly one tick. The induction to o026qp claim 123's increments. The prize is not proved.

**The `2d − 1` excess at `m = 3` is the odd part of the fold vector `[P]` / `[T]` / `[D]`** (harness `experiments/o026qp_no_carry.py`, claims 146–149).
- `[P]` (146) *The lead pair and its cancelling coefficient.* At a fold-critical node, claims 127 and 131 give
  `S₁ = Q′ + Q″ + P₁″(P₁′ + c)(P₁ + c) + s₂η² + s₂²η`.
  - Each even Box sum is `G² + H²/ε` with `G = g_X(x)`, `H = G + g_X(1/x)` (claim 134). For the lead pair `L = P₁″c² + s₂η²` this gives
    `ord_u L = ord_ε R`, with `R = G″C + SΘ`, `S = G′ + G″`, `C = G_c² + H_c²/ε`, `Θ = G_η² + H_η²/ε`.
  - `η = w₀ + c₁` is the even Box sum over `K₀ ∪ {c₁}`: the **fold vector**.
  - The coefficient that vanishes is the `F₂` sum `1 + 1` of the leading coefficients of `G″G_c²` and `S·G_η²`. The fold-critical
    condition is claim 135's multiplicity condition (`α = β`, `μ(A + B) > α`).
  - For classes with no common low bits (`r = 0`), with `t = x^{2^b}`: **`ord_ε G_η = d` and `ord_ε H_η = 2d` exactly.** `G_η` has an odd
    number of even `t`-exponents plus one odd exponent, so multiplicity 1 in `t`. `H_η = Σ D_m(t + 1/t)` has one odd `m`, and every even `m`
    has order `≥ 4` in `t − 1`.
- `[T]` (147) **Why the jump is `2d − 1`.** On 30 fold-critical excess cases (`d = 1, 2`, `r = 0`), `L` alone carries the order of `S₁`.
  Inside `R` the even parts `G″G_c² + S·G_η²` cancel at least 2 further, and `G″H_c²/ε` is deeper. The final order sits in `S·H_η²/ε`, so
  the excess is `2·ord H_η − 1 − 2d = 2d − 1`.
  - Once the even (difference-class) parts tie and cancel, the odd (sum-class) part of the fold vector takes over: one `ε⁻¹` step at twice
    the fold order. The two exact orders are proved; the ordering of the terms is measured.
- `[P]` (148) *Not in `σ` itself.* By claim 143, `σ_m = E² + ε⁻¹O²` with the odd part strictly deeper, so `ord σ = 2·ord E` always. The `ε⁻¹`
  step of (147) is the odd part of the factor `η`, not `O` taking over in `σ`.
- `[D]` (149) *The `τ` mirror.* In the dictionary `H_k^{(0)} = σ_{2k+1}`, `H_k^{(1)} = τ_{2k+1}`, the `σ` and `τ` excesses move the
  interleaved profile of claim 123 in opposite slots. That is consistent with one mechanism seen from two profiles, but neither that nor
  `Δ_{i+2} − Δ_i ≥ 1` is shown.
- *Open.* (147) for `r ≠ 0` (claim 144 still shows `2d − 1` at `r = 1`, but the carrier may differ) and `m ≥ 5`, and the induction to claim
  123. o026qr claim 12 remains `[C]`. The prize is not proved.

**(51) `τ`'s tie excess is the chord `d`; `τ_3` is a power sum that telescopes down the odd spine `[P]` / `[T]` / `[D]`** (harness `experiments/o026qn_bridge_excess.py`, claim 51).
- `[T]` *The tie excess is `d`.* Claim 50's census used random class sets, which split at bit 0 almost always, so `d = 1` throughout. With the
  top chord forced to `d = 1, 2, 4, 8`, every two-way tie (`j = 1` against `j = 3`) exceeds the least candidate by exactly `d`: 48 ties in
  1,200 committee sizes over `m = 3, 5, 7`. Inner sums stay exact at every `d`; this was rechecked untruncated, because the `u^600`
  truncation gave spurious zeros at `d = 8`.
  - `[X]` Claim 50's "exactly one tick at a two-way tie" is the `d = 1` case only. **`τ`'s dichotomy is `(0, d)`**, as in the cancellation
    lemma (o026qp 135), while `σ`'s is `(0, 2d − 1)` (o026qp 144). The `τ` convolution of (50c) carries `+d` at a tie, not `+1`.
- `[P]` *The step law at `m = 3`.*
  - For any `n` points, **`τ₃(X) = n·(P₅ + P₁²P₃)`**. So `τ₃ = 0` on even sets and `τ₃ = P₅` on a centred set.
  - Recentred at the top split, `P₅(K) = s₂η⁴ + s₂⁴η + Q₅(K₁ − c₁) + P₅^own(K₀)`. Claim 49's `Q₃(K₀)s₂²` term cancels against
    `τ̃₃(K₀) = P₅^own(K₀) + s₂²σ₃(K₀)`, since `Q₃ = σ₃` on odd sets.
  - Iterating down the odd spine gives an exact identity in the Box points alone:
    **`P₅(K) = Σ_ν [s_ν η_ν⁴ + s_ν⁴ η_ν + Q₅(E_ν − c_ν)]`**, where `s_ν` is the even half's Box sum and `η_ν` the odd half's sum plus one even
    reference. Exact on 150 sets (`N = 5, 7, 9`); the harness asserts it on 30.
- *The tie lemma, reduced.*
  - `[P]` By o026qp claim 134, `s·η⁴ = (G_s η²)² + ε⁻¹(H_s η²)²`, so its even part (o026qp 143) is `G_s η²`, and a tie between spine terms is
    decided by `ord_ε(G_s η² + G_{s′} η′²)`.
  - `[T]` At `m = 3` ties occur only between consecutive spine nodes (bits `b`, `b + 1`). The excess is exactly `2^b`, the chord of the
    shallower node, and the two even parts alone carry it (13 ties in scratch).
  - `[D]` Mechanism: `b` Frobenius square roots reduce the excess to one tick, which is an odd-order term seen by the derivative lemma
    (claim 47b). The derivative alone explains only `d = 1`, because for `d ≥ 2` the excess has even order.
- *Open.* The tie lemma (it needs the Lucas-digit form of `G_s η²`), the `τ̃_j` step law for `j ≥ 5`, and the induction to o026qp claim 123.
  The prize is not proved.

**(52) The tied pair at `m = 3` exceeds by exactly `d`; `τ` and `σ` are square roots of power-sum Hankel determinants `[P]` / `[T]`** (harness `experiments/o026qn_bridge_excess.py`, claim 52).
- `[P]` (52a) **The tied pair exceeds by exactly `d`, for every `r` and `b`.** Take spine nodes with bits `b < b′` whose leads `s·η⁴` tie at
  order `M`; let `N = 2^{b+1}`. (No need for `b′ = b + 1`.)
  - The even half's class polynomial is `G_s = x^{r_E}α(x)^N`, `r_E` its least class. The fold vector's is `g = x^r β(x)^{2^b}` with
    `mult β = 1`.
  - By o026qp claim 134, `η = W_r β^N + x^{−2r}(β + β̂)^N/ε` with `W_r = Box_{4r+1}`. The second term has odd `ε`-order, so parity puts it at
    least `2N − 1` deep, and the even part is `x^{r_E}W_r²(αβ²)^N(1 + O(ε^{4d−2}))`. The same holds at the deeper node.
  - `W_{r′}/W_r` has depth `≥ d`, so `E + E′ = W_r² x^{r_E}[(Π + Π′) + (1 + x^{r_{E′} − r_E})Π′]` + deeper terms. `Π + Π′` is an `N`-th power
    that cancels at `M`, so it is at least `M + 2d` deep. `v₂(r_{E′} − r_E) = b`, since the two even halves lie on opposite sides of bit `b`, so
    the second term sits exactly at `M + d`.
  - In o026qp claim 150's language, `Z = G + H/√ε` is `s(√x)`: walking back a fold is the substitution `x → x^{1/2}`. The factor
    `1 + x^{2^b·odd}` isolates the excess directly, with no derivative needed.
- (52b) *The remaining terms.*
  - `[P]` Deeper spine leads differ from `M` by multiples of `2d`.
  - `[P]` The `s⁴η` and `Q₅` terms sit at least `2d_ν` deeper than their node's lead (`Q₅` by o026qp 135).
  - `[T]` No shallower spine lead lies within `d` of a tied minimum (126 ties, 3,000 sets, `N ≤ 13`). This is genuinely needed: at unique
    minima a shallower lead 2 above does occur, harmlessly.
  - So the `m = 3` excess is `0` at a unique minimum and exactly `d` at a two-way tie; only the `[T]` line above is not proved.
- `[P]` (52c) **Hankel form.** `V(B)e_{m−1}(B) = det[b^{c_k}]` with `c = (0, 2, 3, …, m)`. By Cauchy–Binet and additive squaring, over the
  centred power sums, **`τ_m = √det[P_{c_i + c_k}]` and `σ_m = √det[P_{i+k}]`**. With `P₁ = 0` and `P_{2k} = P_k²`:
  - `τ₃ = P₅`, `τ₅ = P₅P₉ + P₇² + P₃³P₅`, `σ₅ = P₃P₇ + P₅²`. Exact on 8 sets (`N = 5, 7, 9`); asserted on 12.
  - So the odd spine does not telescope additively at `j = 5`. Over a split with half power sums `A`, `B`:
    `τ₅ = F(A) + F(B) + A₅B₉ + A₉B₅ + (A₃²B₃ + A₃B₃²)(A₅ + B₅) + A₃³B₅ + B₃³A₅`, with `F(X) = X₅X₉ + X₇² + X₃³X₅`.
    The `P₇²` term splits with no cross term, by Frobenius. This polarisation is the `τ̃₅` step law; its orders are not worked out.
- *Open.* The shallow-lead gap of (52b), the orders in the `τ₅` polarisation, and the induction to o026qp claim 123. The prize is not proved.

**The half-fold root: every even Box sum is a square `Z²` in `F₂((ε^{1/2}))` `[P]` / `[T]` / `[D]`** (harness `experiments/o026qp_no_carry.py`, claims 150–153).
- `[P]` (150) **The half-fold root.** In characteristic 2, `Σ_X Box = G² + H²/ε = Z_X²` with **`Z_X = G + H·ε^{−1/2}`**. Taking the root reads
  the sum one fold back (Frobenius). The lead pair of claim 146 is `L = P₁″c² + s₂η² = Z_L²` with
  `Z_L = Z″Z_c² + Z_S Z_η² = R + ε^{−1/2}(H″C + H_S Θ)`, so `ord_u L = ord_ε Z_L`, carried by the integer-order part `R = G″C + SΘ`.
  - Claims 146–147 in this language: the even parts `G″G_c²` and `S·G_η²` tie (`1 + 1 = 0`). Then `S·H_η²/ε`, the half-fold part of
    `Z_η` squared, takes over. At `r = 0`, `Z_η` has its even part at `d` and its half-fold part at `2d − ½`, giving the excess `2d − 1`.
- `[P]` (151) **The shift identity.** For classes sharing low bits `r`: `G(r) = x^r G₀` and `H(r) = x^r g₀ + x^{−r} ĝ₀`.
  - `[X]` So `ord H_η = 2d` (claim 146) holds only at `r = 0`; at `r ≠ 0` it can drop to `d + 2^{v₂(r)+1}`.
  - The lead pair's root nevertheless transforms by units: **`R(r) = x^{−r}Odd₀ + x^r(x^{2r} + D_r²/ε)Tie₀`**, with `D_r = x^r + x^{−r}`,
    `Odd₀ = (G″₀H_{c0}² + S₀H_{η0}²)/ε`, `Tie₀ = G″₀G_{c0}² + S₀G_{η0}²`, and a unit coefficient on `Tie₀`. The order structure of the
    `r = 0` case survives. Checked as series identities on 20 shifted configurations.
- `[T]` (152) *Shift invariance and `m = 5`.*
  - A common class shift preserves every `σ_m` and `τ_m` order (8 sets in the harness; 320 pairs in scratch, `m = 1..7`) and every top-split
    excess (359 committee sizes in scratch, excesses `0, 3, 7, 15`).
  - At `m = 5`, `j = 1` (claim 138), on 12 fold-critical excess cases (`d = 1, 2`): the lead pair `η⁴W_{4,0} + η²W_{4,2}` carries the order,
    the excess is `2d − 1`, and replacing `η` by its even part `G_η²` moves the order. The half-fold part of `Z_η` is again the carrier.
- `[D]` (153) *The induction step, stated on `Z`.* At every top node, each inner sum's root `Z_{S_j}` is the tropical term plus fold-vector
  terms. Its even parts tie only at a fold-critical `e₂` configuration (claim 140), and after such a tie the half-fold part of a single `Z_η`
  takes over at relative order `2d − 1`. With twins' `τ` mirror (o026qn claims 50–51, excess `d` at a two-way tie), this would give the
  `(0, 2d − 1)` and `(0, d)` dichotomies.
  - Left: the general-`(m, j)` form of (150); the `r = 0` ordering facts of (147) by hand; the weighted law (139); the step from the two
    excess laws to claim 123's increments. o026qr claim 12 remains `[C]`. The prize is not proved.

**Committee sums are squares of committee sums at the half-fold points; the `m = 3` excess law is proved for two-point halves `[P]` / `[T]` / `[D]`** (harness `experiments/o026qp_no_carry.py`, claims 154–157).
- `[P]` (154) **General form.** Frobenius is additive, and `√y_j = ((1 + ε^{1/2})x^j + x^{−j})ε^{−1/2}` is linear in the points, so
  `Z_ab = √y_a + √y_b` is claim 142's chord. Hence every committee sum, weighted or not, is a square:
  **`σ_m(K) = Z_σ²` with `Z_σ = Σ_{|B|=m}Π_{a<b∈B}Z_ab`**, which is `σ_m` evaluated at the half-fold points `√y`. The integer-order part of
  `Z_σ` is claim 143's `E_m` and the half-integer part is `ε^{−1/2}O_m`. Checked as series identities in `ε^{1/2}` on 21 nonzero sums (`m ≤ 5`).
- `[P]` (155) *The cross factor at the top node* (`j = 1`, `|A|` odd). Summing the cross factor over `a ∈ A` gives `Σ_k e_{|B₁|−k}(B₁)p_k(A)`,
  with `p_{2i} = p_i²` and `p₃(A) = w₀³ + σ₃(A)`.
  - `m = 3`: **it factors through `Z_η` exactly.** `Σ_a V(a,b,c) = V(b,c)(w₀ + y_b)(w₀ + y_c)`, so `Z = Z_bc(Z_η + Z_{c₁b})(Z_η + Z_{c₁c})`.
  - `m = 5`: it fails only by the `p₃` term. `S₁ = Σ_k η^k W_{4,4−k} + σ₃(A)W_{4,1}`, i.e.
    `Z_{S₁} = Σ_B Z(B)[Π_b(Z_η + Z_{c₁b}) + Z_{σ₃(A)}e₁(Z_{c₁B})]`. The extra term is independent of `c₁` and zero when `|A| = 1`. For general
    `m` the extra terms are `p_k(A) + w₀^k` for odd `k ≥ 3`.
  - Checked exactly in `F₂[u]` on 308 (`m = 3`) and 194 (`m = 5`) split sets at `N = 7, 9`.
- `[P]` (156) **The `r = 0` ordering facts of claim 147, by hand.** Put `t = x^d`, so `t + 1 = ε^d`.
  - `G′ = tA(t²)²` and `G″ = t(tB(t²))²`, so `Tie₀ = t[tB(t²)(G_c + G_η) + A(t²)G_η]²` has even `(t+1)`-order. `trop = 4β + 4` is even, and the
    leading terms cancel (`1 + 1`), so `Tie₀` is at least `2d` deeper in `ε`.
  - `H_η = Σ D_m` has exactly one odd `m`, so `ord H_η = 2` (in `t + 1`) and the carrier sits at `trop + 2d − 1` exactly.
    `H_c = (t^{ma} + t^{mb})(1 + t^{−(ma+mb)})` has order `≥ 6`, so `G″H_c²/ε` is at least `6d` below the carrier.
  - The other `S₁` terms are deeper, and `Q′`, `Q″` vanish for two-point halves (all of `N = 7`). Every factor is an even Box sum whose order is
    a multiplicity of `g_X`, unchanged by `g → x^r g`, and claim 151 moves the carrier and the tie by units.
  - **So the fold-critical excess is exactly `2d − 1` for every `r` when `K₁`'s halves have two points.** For larger halves the bound
    `Q′ ≥ P₁′ + 6d` is still needed; it is not done when `K₁′` is itself fold-critical with `δ′ = 4d`. Checked on 24 seeded cases (`d = 1, 2`).
- `[T]` / `[D]` (157) *`m = 5`.* The extra term lies more than `3d` below `trop` (`ord σ₃(A) ≥ 6d` is `[P]`; the rest uses claim 139 for
  `λ = (1)`, `[T]`). At `N = 7` every `m = 5` excess case has `|A| = 1`, so the extra term vanishes (8 cases here, 60 in scratch). At `N = 9`
  it is nonzero and at least `4d + 1` below `ord S₁` (4 here, 58 in scratch). So at the horizon the `m = 5` cross factor is the `m = 3` one.
  - *Open.* Claim 156's count for the `m = 5` lead pair `η⁴W_{4,0} + η²W_{4,2}`, bounds on the odd terms (they need claim 139), and the
    induction to claim 123's increments. o026qr claim 12 remains `[C]`. The prize is not proved.

**(53) The Hankel parity fold is a tautology; the fold that closes is `ρ`; odd committee sums are Hurwitz determinants `[P]` / `[T]` / `[X]`** (harness `experiments/o026qn_bridge_excess.py`, claim 53).
- `[P]` *The parity blocks.* Permuting `H_m = [P_{i+k}]` by parity gives `A = Frob(H_a)`, `C = Frob(H_b^{(1)})`, and `B` of odd moments only; when
  `A` is invertible, `σ_m² = σ_a⁴·det S`.
  - `[X]` As a recursion this is a tautology: `√det S = σ_m/σ_a²` (at `m = 5`, `a = 3`, `det C = 0`, `S` is `P₃⁻⁴σ₅²`). And `A` is singular for
    even `a` (`σ_even = 0` on odd sets), i.e. for `m = 3, 7, 11, …`. The Frobenius blocks alone carry no recursion.
- `[P]` *The closed form is `ρ`.* With `f(z) = Π(1 + wz) = F_e(z²) + zF_o(z²)`, in characteristic 2 `zf′/f = N + M`, and
  **`1/M(t) = 1 + tρ(t²)` with `ρ = F_o/F_e`**, o026qr claim 13's `ρ`. Also `M + M² = O`, the odd part of `M` (an Artin–Schreier relation), so
  `M = 1 + O + O² + O⁴ + …`. The dictionary `H_k^{(0)} = σ_{2k+1}`, `H_k^{(1)} = τ_{2k+1}` is claim 13 applied to `ρ`, whose coefficients are
  `r = (P₃, P₅, P₇, P₉ + P₃³, P₁₁ + P₃²P₅, …)`.
  - `[T]` `σ_{2k+1} = det[r_{1+i+j}]_k` now holds to `k = 5` (`σ₁₁` at `N = 11, 13`); claim 13 had `k ≤ 4`.
- *Odd committee sums are Hurwitz determinants.* The Hurwitz minors `Δ_k` of `f` are staircase Schur functions `s_{(k, …, 1)}` (dual
  Jacobi–Trudi).
  - `[T]` `Δ_{2k}(f) = σ_{2k+1}` for `k ≤ 3` at `N = 7, 9`, also for uncentred points. At `2k + 1 = N` this is Orlando's formula
    `Π(w_i + w_j)` = Vandermonde.
  - `[D]` By the classical Hurwitz–Markov correspondence, `Δ_{2k}` is the Hankel determinant of the Markov parameters of `F_o/F_e = ρ`. So
    claim 13's `H^{(0)}` identity becomes `[P]` for all `k` once **`s_{(2k, …, 1)}(w) ≡ σ_{2k+1}(w)` mod 2** is proved. The odd minors
    `Δ_{2k+1}` are not `τ`.
- *Open.* The staircase–committee identity for all `k`, the `τ` analogue (`H^{(1)}` as Hurwitz-type minors), the Stieltjes increments through
  `ρ`, and the shallow-lead gap of (52b). The prize is not proved.

**`σ₃`'s top-split law is proved at every node; the first Stieltjes coefficient `g₁ ≥ 1` `[P]` (given o026qn 51–52) / `[T]` / `[X]`** (harness `experiments/o026qp_no_carry.py`, claims 158–162).
- *Engine.* By claim 154, `σ_m(y) = σ_m(v)²` at the half-fold points `v_j = x^j + D_jε^{−1/2}`. Taking the integer-`ε` part of the power sums
  turns each order into the multiplicity at `x = 1` of one Laurent polynomial in `g = Σ_K x^j` and `ĝ(x) = g(1/x)`.
- `[P]` (158) *Closed forms.* For `n` odd, `σ₃ = P₃ + P₁³` and (Cauchy–Binet)
  `σ₅ = P₅² + P₃P₇ + P₁P₃³ + P₁²P₃P₅ + P₁³P₇ + P₁⁵P₅ + P₁⁷P₃ + P₁¹⁰`; both vanish for `n` even.
  **`ord σ₃ = mult M₃ − 1`** with `M₃ = x(g(x³) + g³) + ĝ(1 + gĝ)`, and **`ord τ₃ = mult M_τ − 2`** (centred) with
  `M_τ = x²(g(x⁵) + g⁵) + ĝ(x³) + gĝ⁴`. Brute-force checked on 60 sets.
- `[P]` (159) **The `m = 3`, `j = 1` inner sum for every split and every `r`.** `ord S₁ = mult(εC₀ + C₂) − 1`, with
  `C₀ = g₀²g₁ + g₀g₁² + g₁(x³) + g₁³` and `C₂ = g₁H₀² + g₀H₁² + g₁(x³) + ĝ₁ + g₁H₁²`.
  - Shift identity: `x^r M(r) = C₂ + (x^{4r+1} + 1)C₀`, and `x^{4r+1} + 1` is `ε` times a unit, so `r` changes nothing (a cleaner form of
    claim 151).
  - At `r = 0` put `t = x^d`, `s = t²`, `g₀ = A(s)`, `g₁ = tB(s)`, `β = mult_s B`. With claim 135's parity split and `z = s + 1`, by hand:
    `mult_t C₂ = 2β + 4` always (the `z²` coefficient is `C(β,2) + C(β+2,2) = 2β + 1 ≡ 1`), and `mult_t C₀ = 2β + 2` when `β` is even or
    `β = 1`, `≥ 2β + 4` when `β` is odd `≥ 3`.
  - **So the excess is `0`, or exactly `2d − 1` precisely when `K₁` is even|even and fold-critical at chord `2d` (`β` odd `≥ 3`).** No
    hypothesis on `K₁`'s subtree is needed.
  - `[X]` The caveat bound `Q′ ≥ P₁′ + 6d` of claim 156 is false: when both halves of `K₁` are fold-critical at `4d`, `Q(K₁′) = P₁′ + 4d`
    exactly, yet the excess is still `2d − 1` (3 cases here, 13 of 13 in scratch). It is not needed.
- `[P]` (160) **`σ₃` at every node.** At the top node `σ₃(K) = σ₃(K₀) + S₁` exactly (terms with two points in the odd half cancel, and
  `σ₃` of the even half is 0). Strong induction on depth, with hypothesis `ord σ₃ ≡ 0 or −1 mod 2δ_K`: the odd half has chord `≥ 2d`, so its
  `σ₃` order is `0` or `−1` mod `4d`; against it, `T ≡ 2d` mod `4d` (`β` even), `T = 4d < 6d` (`β = 1`), and `T + 2d − 1 ≡ 2d − 1` mod `4d`
  (`β` odd `≥ 3`). So `σ₃(K₀)` and `S₁` never cancel, and `σ₃(K₀)` never falls strictly between `T` and `T + 2d − 1`.
  - **`σ₃`'s top-split excess is `0` or `2d − 1` at every node**: `2d − 1` exactly when `K₁` is fold-critical at `2d` and `ord σ₃(K₀) > T`;
    ties are exact. Unrolled, `ord σ₃` is the minimum of `ord S₁` over the odd spine. Checked on 362 spine nodes of 150 sets.
- `[T]` / `[D]` (161) *`m = 5`.* The fold-critical half is different: `K₁` is odd|odd at `2d` (`β = 1`). The gaps `W_{4,k} − W_{4,0}` are
  `2d, 2d, 4d, ≥ 8d` for `k = 1..4`. `η³W_{4,1}` and `ηW_{4,3}` both sit at `trop + d`, above the final `trop + 2d − 1` for `d ≥ 2`, and cancel
  as a pair to `≥ trop + 2d`. A term-by-term argument would need claim 139 with gaps `≥ kd + 2d − 1`; claim 139 gives only `> kd`, and the
  measured gaps for `k = 1, 3` are `kd + d`. So no instance of 139 suffices; the route is (158)'s closed `σ₅` with the same `t`-count.
- `[P]` given o026qn claims 51–52 (162) **`g₁ ≥ 1`.** `ord g₁ = ord τ₃ − ord σ₃ = mult M_τ − mult M₃ − 1`. By (160),
  `ord σ₃ ≤ min_ν(ord s_ν + 4d_ν) − 1` over the spine, and twins' spine expansion of `τ₃ = P₅` gives `ord τ₃ ≥` the same minimum. What remains
  for `g₁` is only the depth bound on `s⁴η` and `Q₅` in o026qn 52 (its `[T]` shallow-lead line); in closed form, `mult M_τ ≥ mult M₃ + 2`.
  Measured on 150 sets: `g₁ = 1` (14), `2` (125), `4` (6), `5` (5).
  - *Open for claim 123:* `g₂` (`σ₅` against `τ₃`) and the `τ` side beyond `m = 3`. o026qr claim 12 remains `[C]`. The prize is not proved.

**(54) Committee sums mod 2 are monomial symmetric functions; the staircase identity; the spine carry law replaces (52b) `[P]` / `[T]` / `[X]`** (harness `experiments/o026qn_bridge_excess.py`, claim 54).
- `[P]` (54a) *For any `N` points.* Over `F₂` a Vandermonde is a permanent, a sum over bijections `B → {0, …, m − 1}`. Summing over `m`-subsets,
  each monomial on `m − 1` points arises once per choice of the point carrying exponent 0, so
  **`σ_m ≡ (N − m + 1)·m_{(m−1,…,1)}` and `τ_m ≡ (N − m + 1)·m_{(m,…,2)}` mod 2.** Hence `σ_m = τ_m = 0` whenever `m` and `N` differ in parity:
  the parity vanishing used in claim 50 is now proved.
- `[P]` (54b) *The staircase–committee identity for odd `N`.* For strict `λ`, `P_λ = Σ_w w(x^λ Π(x_i + x_j)/(x_i − x_j))`, and each ratio is 1
  in `F₂(x)`, so `P_λ ≡ m_λ` mod 2. With `P_δ = s_δ` (Macdonald III.8, Ex. 3; the harness checks the consequence `s_δ ≡ m_δ` for `N ≤ 7`):
  **`s_{(2k,…,1)}(w) ≡ σ_{2k+1}(w)` mod 2 for odd `N`** (it fails for even `N`, where `σ = 0` but `m_δ ≠ 0`).
  - So the Hurwitz minor `Δ_{2k}(f) = σ_{2k+1}` for every `k`, and via the classical Hurwitz–Markov correspondence o026qr claim 13's
    `H^{(0)}(ρ) = σ_{2k+1}` holds for every `k`, given those two classical citations. `[T]` `s_δ ≡ m_δ` checked by Jacobi–Trudi for `r ≤ 5`,
    `N ≤ 8`.
- (54c) *The `τ` side.* `τ_{2k+1} ≡ P_{(2k+1,…,2)} ≡ m_{(2k+1,…,2)}` mod 2, but `[T]` `s_{(m,…,2)} ≠ m_{(m,…,2)}`: not a single Schur function, and
  no Hurwitz-type minor for `H^{(1)}` was found.
- `[X]` *The (52b) shallow-lead line is false.* `J = (1, 65, 4, 20, 36, 52, 0, 32, 8)`: spine leads 68 (bit 0), 64 (bit 2), 64 (bit 3), a tie at
  `M = 64` with `d = 4` and a shallow lead at exactly `M + d = 68`, and `ord τ₃ = ord P₅ = 69`. The earlier check was weak (only 6 random ties
  sat below a shallower node at all).
- `[P]` (54d) **The carry law, replacing it.** Order the spine leads. A unique least lead is `ord τ₃`. A tied pair merges into one term at the
  lead plus the shallower node's chord, attached to the shallower node; repeat. Claim 52a's computation applies verbatim to a merged term
  (`x^r W²·`(an `N`-th power), with `v₂` of the class difference the shallower bit); leftovers sit at least `2d_shallow` deeper; successive
  excesses halve, so the total stays below `2d` of the first merge and the `s⁴η`, `Q₅` terms stay below it. On the counterexample:
  `64 + 4 = 68`, then `68 + 1 = 69`. `[T]` Exact on 6,002 sets (331 with merges).
- `[P]` (54e) *No Jacobi–Trudi in `g(x^k)`; a Hankel instead.* For Box points `εw_j = x^{2j+1} + x^{−2j}` and
  `Σ_j(x^{2j+1})^a(x^{−2j})^b = x^a g(x^{a−b})²`, so every `ε^nP_n(w)` is explicit in `x`, `g(x^k)`, `ĝ(x^k)`, and by (52c) every committee
  sum is a Hankel determinant in them. At `m = 3`: `ε³σ₃ = xF² + x²F̂²` with `F = x(g(x³) + g³) + ĝ(1 + gĝ)`, o026qp claim 158's `M₃`
  (200 sets in scratch, 20 in the harness).
- *Open.* A Hurwitz-type description of `H^{(1)}` (`τ`). The prize is not proved.

**The first two Stieltjes coefficients are `u`-integral: `g₁ ≥ 1` and `g₂ ≥ 1` `[P]` / `[T]` / `[D]`** (harness `experiments/o026qp_no_carry.py`, claims 163–167).
- *Mechanism.* Write `F_k` for the power sums of the centred points (`F₃ = σ₃`, `F₅ = τ₃`). Down the odd spine they telescope,
  `F_k(K) = F_k(K₀) + S_k`. Two lower bounds give `g₁`, and an induction gives `g₂`.
- `[P]` (163) *Power-sum single-cluster law.* For an even cluster `E` with top chord `δ` and any reference `c ∈ E`:
  `ord P_m(E − c) ≥ ord P₁(E) + (m − 1)δ/2`. Induction down the tree with claim 135 (0 or exactly `δ`). Checked for `m ≤ 9` on 200 clusters.
- `[P]` (164) *The spine inner sums.* `S_k = Σ_{i≥1}C(k,i)F_{k−i}(K₀)s^i + Σ_{i<k}C(k,i)P_{k−i}(x)η′^i`, so **`ord S_k ≥ ord s + (k − 1)d`** for
  every odd `k`, with `s·η′^{k−1}` exactly there.
  - **`S₅` is exact at `ord s + 4d`.** In closed form `M_τ(K) + M_τ(K₀) = x²U + V`, and the `t`-count gives `mult_t U = 2β + 4` exactly and
    `mult_t(U + V) ≥ 2β + 8`, because `(1+z)²(1+z³+z⁴)^β + (1+z)^{−2}((1+z³)(1+z)^{−4})^β = O(z⁴)`. Shift identity
    `x^{3r}(x²U(r) + V(r)) = (U + V) + (x^{8r+2} + 1)U` carries this to every `r`.
  - `[T]` `S₇` is `6d` or `7d` above `ord s`, `S₉` is `8d`, `S₁₁` is `10d` or `11d`.
- `[P]` (165) **`g₁ ≥ 1`.** By (164), `ord τ₃ ≥ min_ν(ord s_ν + 4d_ν)`; by claim 160, `ord σ₃ = min_ν ord S₁(ν) ≤` that minimum `− 1`.
  Equivalently `mult M_τ ≥ mult M₃ + 2` for every odd class set. It uses neither o026qn's false (52b) line nor the carry law 54d. On twins'
  counterexample `J = (1, 65, 4, 20, 36, 52, 0, 32, 8)`: `ord τ₃ = mult M_τ − 2 = 69`, `ord σ₃ = 48`, `g₁ = 21`.
- `[P]` given o026qn claim 54d (166) **`g₂ ≥ 1`.** `ord g₂ = ord σ₅ − ord σ₃ − ord τ₃`, and on centred points `σ₅ = F₅² + F₃F₇`. So `g₂ ≥ 1`
  follows from `g₁ ≥ 1` and `ord F₇ > ord F₅`; no `M₅` count is needed.
  - Spine induction for `H′(K)`: `ord F₇(K) ≥ ord F₅(K) + δ_K`, using `S₅` exact at `ℓ`, `S₇ ≥ ℓ + 2d`, and `H′(K₀)`. With no tie, `F₅(K)` is
    the minimum and `F₇(K)` is at least `2d` above. At a tie, the carry law (only its "carry `≤ d`" part) puts `F₅(K)` at `ℓ + d` and
    `F₇(K) ≥ ℓ + 2d`.
  - `[T]` Every spine node of 301 sets, including `J` (tight there: `F₅ = 69`, `F₇ = 70` at `d = 1`; 68 and 72 at `d = 4`). All 18 ties carried by
    exactly `d`. `σ₅ = F₅² + F₃F₇` agrees with brute force for `N ≤ 9`.
- `[T]` / `[D]` (167) *General `g_k`.* With `r = (F₃, F₅, F₇, F₉ + F₃³, …)`, `σ_{2k+1} = det[r_{1+i+j}]` and `τ_{2k+1} = det[r_{2+i+j}]`. For `k ≤ 2`,
  `g₁, g₂ ≥ 1` follow from the chain `ord r₁ < ord r₂ < ord r₃`. From `g₃` on, products of different `r`'s can tie, so the chain alone does
  not decide. `[T]` `g₃ ≥ 1` and `ord r₄ > ord F₇` on 301 sets.
  - The lower bound for every `F_k` holds for all `k` by (164). The step `F_{k+2} ≥ F_k + δ_K` needs `ord S_k ≤ ord s + kd` (`[T]` for `k ≤ 11`)
    and a carry `≤ d` for `F_k`.
  - *Open.* The `t`-count for `S_k` (`k ≥ 7`), the carry law for `F_k` (`k ≥ 7`), and the Hankel ties from `g₃` on. o026qr claim 12 remains `[C]`
    beyond `g₂`. The prize is not proved.

**(55) Committee sums are matching polynomials; the coproduct puts the tropical term and both excesses in place; o026qp claim 139 is false `[P]` / `[T]` / `[X]`** (harness `experiments/o026qn_bridge_excess.py`, claim 55).
- `[P]` (55a) *Matching formula.* Let `I_E(X)` be the sum over injections `E → X` of `Π x^e`. Möbius inversion over set partitions has
  coefficients `(−1)^{|B|−1}(|B| − 1)!`, odd only for blocks of size 1 or 2, so
  `I_E(X) ≡ Σ_{partial matchings of E} Π_pairs p_{e+e′}·Π_singles p_e` with `p₀ = |X|`. Since `σ_m = I_{0..m−1}` and `τ_m = I_{0,2,…,m}`, both are
  matching polynomials in power sums, exact in `F₂[[u]]`; on centred points `σ₅ = P₃P₇ + P₅²`.
- `[P]` (55b) **Coproduct gluing.** Splitting injections by where they land gives, for any common origin,
  **`S_j = Σ_{|S|=j} I_S(K₀)·I_{E∖S}(K₁)`** exactly. Seen from the global centre (held by the odd, near half), the tropical term `S*` puts the `j`
  lowest exponents on the near half: its near factor is exactly `σ_j(near)`, and its far factor is `F_j(far) = Σ_B V(B)Π_B w^j`, with leading part
  `c^{j(m−j)}σ_{m−j}(far)`. **So the `j(m−j)d` cross term of o026qr claim 15 is the exponent shift `Π w^j`.** For `τ`, `S* = {0, 2, …, j}` on the
  near half with far factor `F_{j+1}`, matching (50).
- `[P]` (55c) **Where the excesses live.** The degree-2 part of `Π_b(c + y_b)^j` is `c^{jn−2}[C(j,2)p₂(y) + j²e₂(y)]`.
  - `σ`: `j` is odd, so the `e₂` weight has coefficient 1 and the fold-critical tie sits inside the far factor `F_j(far)`, a single-cluster event
    on the far even half.
  - `τ`: the shift `j + 1` is even, so `F_{j+1}` is a function of the squares `(c + y_b)²`; `e₂(y)` never appears and there is no inner excess.
    `τ`'s only excess is the cancellation of two tied `j`, which is `d` (claims 51, 54).
  - `[T]` On 400 inner sums (`m = 3, 5`; `d = 1, 2, 4`): at the tropical value `S*` is the only term there, apart from rare cancelling pairs below
    it; at an excess, `S*` itself is deeper by exactly `2d − 1` (1, 3, 7 observed) and no term sits at the tropical value.
- `[X]` **o026qp claim 139 (the weighted single-cluster law) is false in general.** On the cluster `{0, 4, 6, 8, 12}` (`δ = 2`, `m = 3`),
  `ord W_{(2)} = ord σ₃ + 1 = 20` while 139 requires `≥ σ₃ + δ = 21`; the same cluster gives equality at `λ = (3)` and `(2,1)`, against
  "equality only at `λ = (2)`". Rare: no violation in 400 random clusters. In the 7-point set `(7, 12, 15, 4, 0, 6, 8)`, which has it as near half,
  the two below-tropical coproduct terms `S = {0,1,4}` and `S = {0,2,3}` cancel each other, so `S_j` stays tropical there.
  - So o026qr claim 15 is not yet `[P]`: the lower bound for non-tropical coproduct terms needs a corrected weighted law or a pairing of the
    terms that go below it. o026qp claim 140 ("`[P]` given 139") and 157 (which used 139 at `λ = (1)`) lose that support. o026qp 160 and
    163–166 do not use 139. The prize is not proved.

**Claim 40's `N = 7` inequality is `g₃ ≥ 1`, reduced to three node lemmas; audit of claim 139 `[P]` / `[T]` / `[X]`** (harness `experiments/o026qp_no_carry.py`, claims 168–172).
- `[X]` (168) *Audit of 139.* In twins' cluster `{0, 4, 6, 8, 12}`, `σ₃` is itself at a fold-critical excess (`β = 3`, `ord σ₃ = T + 3`), and that is what
  139 compares against. **Claim 140 is `[X]` as a proof; in (157) the "`[P]` part" (which used `λ = (1)`) is `[X]`**, its measurements stay `[T]`; the
  remarks on 139 in (141), (153), (161) are void. Not affected: 134–138, 142–152, 154–156, 158–166, 169–172.
  - `[X]` Claim 167: for `k ≡ 3` mod 4, `S_k`'s excess is `2d − 1`, not `d`, so "`S₇` is `6d` or `7d`" and "`ord S_k ≤ ord s + kd`" are false for
    `d ≥ 2`. (Claim 166's `S₇ ≥ ℓ + 2d` is the lower bound of 164 and stands.)
- `[P]` (169) *Normalisation.* o026qn's harness measures the order of the centred `x`-polynomial at `x = 1`, the `ε`-order, twice the `u`-order. So
  **claim 40's "+2" is `+1` in `u`**: the target is `ord U₅ ≥ ord σ₅ + 1` with `U₅ = F₃F₉ + F₅F₇ + F₃⁴ = det[[F₃, F₅], [F₇, F₉ + F₃³]]`. This `U₅`
  is not `τ₅ = F₅(F₉ + F₃³) + F₇²`. Both normalisations agree on 12 sets.
- `[P]` (170) **The target is `g₃`.** `F₃τ₅ + F₅U₅ = F₇σ₅` identically, so with `F₇ > F₅` (claim 166) **claim 40's inequality holds exactly when
  `g₃ ≥ 1`, at every odd `N`**. `[T]` Both hold on 240 sets.
- `[P]` (171) *Node decomposition, without 139.* Down the odd spine, `σ₅ = Σ_ν D(ν) + Σ_{ν<μ}X(ν, μ)` and `U₅ = Σ_ν DU(ν) + Σ_{ν<μ}XU(ν, μ)`, with
  `D(ν)`, `DU(ν)` each node's own `σ₅`, `U₅`; the `S₅·S₅` cross terms cancel and `F₃⁴ = Σ_ν S₃(ν)⁴`. Each node is a centred set `Y_ν`, a translate of
  `K₁ ∪ {ΣK₀}`, with `S_k(ν) = P_k(Y_ν)` for `k = 3, 5, 9`; `S₇` carries the correction `F₃(K₀)²s + F₅(K₀)s² + F₃(K₀)s⁴`.
  - *`S_k` law:* `S_k` sits at `s + (k − 1)d`, exactly for `k ≡ 1` mod 4; for `k ≡ 3` mod 4 it is `2d − 1` deeper exactly at a fold-critical node.
    `[P]` for `k = 3, 5`; `[T]` to `k = 15`.
  - Given that law the cross pieces are `[P]`: `X(ν, μ)` has the single leading term `S₃(μ)S₇(ν)`, and `XU(ν, μ) ≥ X(ν, μ) + 1`.
  - `[T]` (240 sets) `σ₅`'s least piece is unique, so pieces never cancel. `F₃F₇` ties `F₅²` in 207 of 240 sets, so "`σ₅` at `F₅²` or `F₃F₇`" is
    not an upper control: the moments are rank one at leading order. The node inequality `ord DU(ν) ≥ ord D(ν) + d_ν` holds, and `D(ν) = 0` forces
    `DU(ν) = 0`.
- (172) *What remains.* The target follows from (i) the `S₇` law `[T]`, (ii) uniqueness of `σ₅`'s least piece `[T]`, (iii) the node inequality `[T]`.
  (iii) is the `U₅`-against-`σ₅` question for one even cluster `K₁` seen from `ΣK₀`; its `σ₅` is claim 138's `Σ_iη^iW_{4,4−i}(K₁)`, so it needs
  `K₁`'s weighted sums, i.e. o026qn's corrected law and pairing (claims 55–56), the only place this route touches 139's territory.
  - *R2 at `N = 7` rests on:* (a) claim 40's reduction (Schwartz–Zippel ideal identities `[T]`, checkable exactly; claim 39's `a_n` bounds `[P]`;
    `ord e_k ≥ 2k` `[P]`; `ord e₅ ≥ ord e₃` and `ord e₇ ≥ ord e₃ + 2` `[T]`, 33 sets); (b) `Y = U₅ + e₂σ₅` with `ord e₂ ≥ 4` (`ε`-units); (c) the `U₅`
    inequality, i.e. `g₃ ≥ 1`, reduced to (i)–(iii). Claim 46's variance route is not used. o026qr claim 12 remains `[C]`. The prize is not proved.

**(56) The claim 139 violators, the binomial pairing `E(t)^n`, and a corrected weighted law `[P]` / `[T]` / `[D]`** (harness `experiments/o026qn_bridge_excess.py`, claim 56).
- `[T]` (1) *Which clusters violate 139.* Only odd clusters and only with bare weights: with bare `e₂` or `h₂`, 118 of 2,927 odd-cluster cases violate,
  0 of 2,635 even-cluster cases. The shape is not nested fold-criticality: every violator has a singleton at the top split (`1 + even`), e.g.
  `{0, 4, 6, 8, 12}`, `{8, 16, 20, 32, 56}`, and seven-point clusters `(1 + ((1+(1+1)) + (1+(1+1))))`. There the `e₂`-weighted sum is exactly 1 deeper
  than `σ_m`, for `δ = 2` or 4 and any reference point (`r = −(2δ − 2)` in 139's metric; `λ = (3)`, `(2,1)` fall to `r = −δ + 2`).
  - *Why "cost `≥ δ`" is the wrong law.* At `m = 3` on a centred odd cluster the `e₂`-weighted sum is `τ₃ = P₅` and `σ₃ = P₃`, so the `e₂` cost is
    `ord g₁`. Cost `≥ δ` would be a scaled Stieltjes property `g₁ ≥ δ`, which fails; the true floor is `g₁ ≥ 1` (o026qp 165).
- `[P]` (2) **The pairing is the binomial structure of the cross product.** With origin at a near reference and `c` the far reference, an inner sum's
  cross product is `Π_{b∈B₁}E_x(c + y_b)`, `E_x(T) = Π_{a∈B₀}(T + x_a)`. At leading far order the near weights are the coefficients of `E(t)^n`
  (`n = |B₁|`, even for the far half), and with `n = 2^v o`, `E(t)^n = (Σ_i e_i^{2^v}t^{i2^v})^o`: **only Frobenius powers `Q_k(e)^{2^v}` occur as
  near weights.** Bare weights such as `e₂`, `h₂` appear only with far differences: for two far points the `e₂` coefficient is
  `(c + y₁)^{j−2}(c + y₂)^{j−2}(y₁ + y₂)²`, a squared far chord costing `≥ 2δ_far`.
  - In o026qn 55's example `S = {0,1,4}` (weight `h₂`) and `S = {0,2,3}` (weight `e₂`) combine to `h₂ + e₂ = e₁² = [t²]E(t)²`: exponent pairs
    `{1,4}`, `{2,3}` with the same sum 5. The right object is `E(t)^n`, not an involution on single `S`.
- `[T]` **Corrected weighted law.** Even clusters obey claim 139 as stated. Odd clusters obey it for the weights that actually occur, the Frobenius
  squares `e₁²`, `e₁⁴`, `e₂²`, `(e₂ + e₁²)²`, `e₃²`: all 4,200 cases have cost `≥ Lδ/2` for weight degree `L`.
- `[D]` (3) *Status of o026qr claim 15.* The tropical lower bound follows at leading far order from the binomial grouping and the corrected law.
  Subleading far orders bring far weights (on the even half, where 139 holds) together with bare near weights paid for by squared far chords;
  sketched, not proved. The upper bound (`S*` attained unless the far half is fold-critical) is (55c) once every other term is at or above
  tropical. So claim 15 becomes `[P]` once the corrected law is proved and the subleading orders are handled. The prize is not proved.

**The `S_k` law for every odd `k`: Lucas on `C(k, 3)`; `σ₅`'s spine pieces `[P]` / `[T]` / `[D]`** (harness `experiments/o026qp_no_carry.py`, claims 173–176).
- `[P]` (173) **The `S_k` law.** Expand `S_k = (K₀ part) + Σ_m C(k, m)P_m(x)η′^{k−m}`. The term `s·η′^{k−1}` is exact at `ord s + (k − 1)d`; the `K₀` part
  and the `m = 2` term are deeper; for `m ≥ 3`, claim 163's proof gives `ord P_m ≥ ord s + (m − 1)δ₁` (or `(m − 2)δ₁` when `K₁`'s halves cancel), so
  every `m ≥ 3` term is at least `ord s + (k + 1)d` except the `m = 3` term at a fold-critical node (`δ₁ = 2d`, cancelling halves).
  - **`C(k, 3)` is odd exactly when `k ≡ 3` mod 4.** Then `S_k = η′^{k−3}L + R` with `L = P₃(x) + sη′²` and `R ≥ ord s + (k + 1)d`; claim 159 puts
    `S₃ = L +` (deeper) at `ord s + 4d − 1`, so `ord S_k = ord s + (k − 1)d + 2d − 1` at a fold-critical node. For `k ≡ 1` mod 4, `S_k` is exact
    at `ord s + (k − 1)d`. Every node, every `r`. Checked for `k = 3..15` on 300 splits (and the split `η′^{k−3}L + R` at all 32 fold-critical ones).
- `[P]` (174) *Consequences.* `S₇ = S₃ + 4d` at every node. The values `a_ν = ord S₃(ν)` along the spine are pairwise distinct (claim 160's residues).
  So claim 171's cross pieces are `[P]`: `X(ν, μ) = a_ν + a_μ + 4d_ν` exactly, and `XU ≥ X + 1`.
- `[P]` (175) *`σ₅`'s pieces.* Let `m` be `σ₃`'s node (least `a`).
  - The least cross piece is unique and contains `m` (replacing the partner with larger `a` by `m` lowers `X`; partner families are separated by
    residues mod `4d_p`, or by magnitude when `β = 1`).
  - At a critical node `D = S₅²` exactly, at `2a + 2`; these values are pairwise distinct (each `≡ 4d` mod `8d`). At a non-critical node
    `ord D ≥ 2a + 4d`, so for `ν ≠ m`, `D(ν)` lies above the least `X`.
  - If `m` is critical, `σ₅ = S₅(m)²` uniquely and `ord σ₅ = 2 ord σ₃ + 2`.
  - Left: when `m` is not critical, the least `X`, the non-critical `D(m)` and the critical `D(ν)` (`ν ≠ m`) must not tie; this needs the exact
    order of the non-critical `D(m)`. `[T]` Least piece unique on 200 sets; non-critical `D ≥ 2a + 8d` on 925 scratch nodes.
- `[D]` (176) *Status of `g₃ ≥ 1`* (claim 40's inequality): (i) `[P]`; (ii) `[P]` except that tie exclusion; (iii) with o026qn (claim 57). The prize
  is not proved.

**(57) `U₅` is the `e₂`-weighted committee sum; the node law is `gap ≥ 2d` off fold-critical nodes and only `≥ 1` at them `[P]` / `[T]` / `[X]`** (harness `experiments/o026qn_bridge_excess.py`, claim 57).
- `[X]` **o026qp claim 171's node inequality `ord DU(ν) ≥ ord D(ν) + d_ν` is false at fold-critical nodes with `d ≥ 2`.** `J = (1, 65, 25, 97, 57, 89, 61)`
  is a single spine node (`K₀ = {61}`, so `D = σ₅`, `DU = U₅`), with `d = 4` and `K₁` fold-critical (`δ₁ = 8 = 2d`): `ord U₅ − ord σ₅ = 1`. Claim 40's
  own target (gap `≥ 1`) still holds there.
- `[T]` (1) *Claim 139 on even clusters:* no violation in 300 even clusters (`|λ| ≤ 4`), 179 of them odd|odd nodes glued from violating
  singleton-topped odd children, so violations do not propagate into an even parent. Not proved: at even|even nodes the gluing gives
  `W_λ ≥ trop + |λ|δ`, but the comparison also needs an upper bound on `σ_m`, whose excess can be `2d − 1`; at odd|odd nodes the odd children's bare
  weights are cheap and `E(t)^n` has odd `n`.
- `[P]` (57a) **`U₅ = Σ_{|B|=5}V(B)e₂(B)`** on centred points: the injection sum over `{0,1,2,4,5}` has exactly three matchings, `(12)(45)`, `(14)(25)`,
  `(15)(24)`. Also `Σ V(B)e₁(B)² = 0`.
- `[P]` (57b) *Node formulas.* For `Y = {s} ⊔ K₁` (`K₁` even, `z = K₁ − s`): `σ₅(Y) = Σ_{|B|=4 ⊂ K₁}V(B)e₄(z_B)` and `U₅(Y) = Σ V(B)e₄(z_B)e₂(z_B)`
  (committees inside `K₁` vanish by parity; for four points `e₂(w) + s·e₁(w) = e₂(z)`). In `K₁`'s weighted sums with `z = c′ + y`:
  `U₅(Y) = c′⁵W_{e₁} + c′⁴W_{h₂} + c′²(W_{e₂²} + W_{e₁e₃}) + c′(W_{e₂e₃} + W_{e₁e₄}) + W_{e₂e₄}` (the two `c′³W_{e₁e₂}` terms cancel).
- `[P]` given claim 139 on even clusters (57c): every term of `U₅(Y)` is at least `ord σ₄(K₁) + 6d`, and `σ₅(Y)` is exactly at `ord σ₄(K₁) + 4d` unless
  `K₁` is fold-critical, so off fold-critical nodes the gap is `≥ 2d`. `[T]` At fold-critical nodes `σ₅` is exactly `2d − 1` deeper and the gap is
  exactly 1 (57 critical nodes, `d = 1, 2, 4`); all 801 non-critical nodes have gap `≥ 2d`.
- *Corrected node law:* gap `≥ 2d` off fold-critical nodes, `≥ 1` at them. "`D = 0` forces `DU = 0`" is trivial for `|K₁| = 2` (both sums empty),
  not claimed for fold's `S₇`-corrected `D` in general. The prize is not proved.

**The resonance route: the frequency-pulling series `[P]` / `[T]` / `[D]` / `[C]`** (harness `experiments/o026qo_lift_depth.py`, claim 17).
*Dictionary.* `P(u) = Σ_{j≤8} h_j u^j` is the response function, `u₀ = w₀ − 1` the commensurate driving frequency, `r₁` the natural frequency,
and `excess = v(u₀ − r₁) − 16` the small divisor. Nothing below uses Liouville, the product formula or norms.
- `[P]` *Pulling series.* Write `r₁ = A + Σ_{j≥2} B_j r₁^j`, with `A = −h₀/h₁` and `B_j = −h_j/h₁`. Lagrange inversion gives
  `r₁ = Σ_m c(m)·A^{M−k+1}·Π B_j^{m_j}`, with `M = Σ j·m_j`, `k = Σ m_j` and `c(m) = M!/((M − k + 1)!·Π m_j!)` (Catalan numbers for `h₂` alone).
  A term sits at depth `32 + Σ m_j(d_j − 16) + n·v₂(c(m))`, with `d_j` from claim 12.
- `[T]` *Depths on the seven-point octagon pair:* `h₀/h₁` at 32, `h₂` at 56, `h₃` at 88, `h₂³` (coefficient 5) at 104, `h₄` and `h₂h₃` at 112, the
  rest at 136 and deeper. An even Lagrange coefficient costs a full turn: `h₂²` would sit at 80, but its Catalan coefficient 2 moves it to 144.
- `[T]` *Each depth class of the series decides one flag step.* Adding terms in depth order, the agreement `v(u₀ − partial sum)` stops at
  `excess + 16` on every flag level. `h₂` splits excess 48 from the rest, `h₃` splits 80, `h₂³` splits 96, and the pair `{h₄, h₂h₃}` splits 104
  from 112. The flag levels `v(u₀ − r₁) = 64, 96, 112, 120` are `D + 8` for the series depths `D = 56, 88, 104, 112`. At the deepest level `u₀`
  minus the partial sum through 112 sits at 128, shallower than the next term at 136, so the series fixes `v(u₀ − r₁) = 128` there; resonance would need `u₀` to match every later term too.
- `[T]` *Resonance curve over the lifts* (seven points, all 128 lifts). `v(u₀ − r₁) = 64, 96, 112, 120, 128` on 64, 32, 16, 8, 8 lifts. `u₀`
  takes only two values (the pair's orientation); `r₁` moves with the other bits. The flag is an approach to resonance, one series class per step.
- `[P]` *Unitarity.* `κ(c_{−e}) = c_e` (claim 16) makes the roots of `P` closed under `w ↦ 1/κ(w)` on `1 + u`, which preserves `v(w − 1)`.
  `r₁` is the only root of valuation `n/2`, so `1 + r₁ = 1/κ(1 + r₁)`: the natural frequency lies on the norm-one torus, like an eigenvalue of a
  unitary operator. No operator with characteristic polynomial `P` was found.
- `[P]` *Commensurability adds nothing.* `1 + r₁ = w₀(1 + δ)` with `v(δ) = excess + 16`. Distinct roots of unity differ at valuation at most `n`,
  so for excess above 48, `w₀` is the only root of unity within `n` of `1 + r₁`, and `v((1 + r₁)^{2n} − 1) = excess + 16 + n·log₂(2n)`.
- `[P]` / `[D]` *Damping adds nothing.* `v(G) = v(P′(r₁)) + v(u₀ − r₁)` with `v(P′(r₁)) = v(h₈) + 24` fixed by the class set. The spacing of `r₁` from
  the other roots (all of valuation at most 8) sets the response scale but bounds nothing; Krasner's lemma imposes no constraint here.
- `[C]` *What would close it.* Exact resonance `r₁ = u₀` is excluded as soon as `u₀` fails one term of the pulling series. A lemma that the lift
  bits match at most one series class per flag step, so at most `N − 1` classes, would bound `v(u₀ − r₁)` by the depth of the `N`-th class. This
  is the step bound (S) in series form. Checked on the seven-point set only; the eleven-point set (agreement up to 200) was not run.

**The trigonometric dictionary, and zooming toward `x = 1` `[P]` / `[D]`.** With `x = e^{iφ}` every model object is a half-angle function
(exact identities in `Z[x^{±1/2}]`):
- `T = x + 1/x − 2 = −4 sin²(φ/2)`; `Box_k = sin(kφ/2)/sin(φ/2)` (Dirichlet kernel); `η_k = 2 + T·Box_k² = 2 cos kφ` (double angle).
- The Artin–Schreier coordinate `x/(x − 1) = ½ − (i/2)·cot(φ/2)`, and `θ² − θ = 1/T` is `1 + cot² = csc²`.
- The chord law is sum-to-product, `η_a − η_b = T·Box_{a+b}·Box_{a−b}` (`sin²A − sin²B = sin(A+B) sin(A−B)`); the product law is product-to-sum.
- The fold of the cotangent coordinate is Frobenius plus one carry: `θ(x²) = θ(x)² − 2θ²/(x + 1)`; the fold of the sine is `sin 2α = 2 sin α cos α`,
  whose `2` is the sine bit of `value(2F) = 2·value(F) + u(F)`.
- `[D]` *Reading.* At `x = 1` every chord is `0/0`; dividing by `T^{10}` and taking limits glues it to the integer Vandermonde `Π(a + b)(a − b)`,
  which is the floor `−20`. Cherries are second-order `0/0`s, and the class trie reads as the tree of successive blow-ups. 2-adically the arc
  length of a root of unity is zero, so the zoom stops at the chord coordinate, and `2 = π^n` identifies one arithmetic carry with one turn of
  geometric depth. An accident is the interference of the two. The lift bits reverse rotation senses: the cosine is blind to them, only the
  sines (the twisted channel) see them.

**Zoom cost per flag step `[T]` / `[X]` / `[C]`** (harness `experiments/o026qo_lift_depth.py`, claim 18). Eleven-point set
`(65, 5, 73, 13, 17, 85, 25, 37, 113, 117, 57)` at `n = 64`, octagon pair `(5, 37)`, every Lagrange term of depth `≤ 216`.
- `[T]` The coefficient depths `d_j = 16, 16, 40, 76, 96, 140, 164, 200, 216` are the same on one lift of every level. The series depth classes
  are 56 (`h₂`), 92 (`h₃`), 104 (`h₂³`), 112 (`h₄`), 116 (`h₂h₃`), 140, 144 (`h₂²`, pushed from 80 by its Catalan coefficient 2), 152, 156, 172,
  180, 192 (`h₂⁴`, pushed from 128 by Catalan 14), then 200–216. After all classes the agreement is `excess + 16` on every one of the 11 levels.
- `[X]` *"One series class per flag step"* (claim 17, seven points) is not a law: at eleven points class 56 decides two steps and class 116 three.
- `[T]` *Zoom cost.* The gaps per step are 24, 8, 16, 8, 8, 8, 8, 8, 8, 40 (seven points: 32, 16, 8, 8). The first is `d₂ − 16`. All are below
  `n`, and all but the last are `≤ n/2`; the last (40) is paid partly by the Catalan-pushed `h₂⁴` term, an even Lagrange coefficient moved a turn
  down. The data support gap `≤ n/2 + 8`.
- `[T]` *Tree levels.* The lift bits paying each step start on the deepest cherries (quarter- and eighth-turn pairs) and end on shallow levels,
  so zoom level roughly tracks blow-up level, but not monotonically (at eleven points the step to 104 returns to level 5 after level 4, and the
  step to 128 returns to levels 3–4 after level 2).
- `[X]` *"A step's cost is read from its tree level."* Seven points: costs 32, 16, 8, 8 at levels 5, 4, 5, 5. Eleven points: cost 8 at level 2 and
  at level 5.
- `[C]` *Reading.* `u ≤ pad + (N − 1)·(n/2 + 8)` on both sets (eleven points: `4 + 10·40`). It needs the window (W) and a per-step cost bound,
  both open. The bound is linear in `n` for fixed `N`, not uniform in `N`. The prize is not proved.

**The step bound attempted symbolically `[P]` / `[X]` / `[C]`** (harness `experiments/o026qo_lift_depth.py`, claim 19).
- `[P]` *Gap identity.* Let `t_i = e_i + 16` be level `i`'s agreement `v(u₀ − r₁)`. For `L ∈ V_{i+1} ∖ V_{i+2}` and `L* ∈ V_max` with the same pair
  orientation (so the same `u₀`), the ultrametric inequality gives `v(r₁(L) − r₁(L*)) = t_{i+1}`. So a step's cost is the depth by which the
  next-form flip moves the natural frequency, and by the window lemma that is the depth of the flip difference `G(L + h) − G(L)` on `V_{i+1}`.
- `[X]` *Route (i), the flip difference, as a proof.* A cost bound is an upper bound on the depth of a nonzero odd part, a nonvanishing statement
  of CORE2's own kind. The window lemma (affine structure) and the channel lemma (congruences mod 8) give only lower bounds and congruences.
- `[X]` *First-order induction on `N`.* `h₀ = −(2 − η_a²)²·G_{N−2}(rest)`, so a flip moves `r₁` at first order by `Δh₀/h₁`, an `(N − 2)`-point flip
  difference. It does not track the step: `v(Δh₀) − v(h₁) = 96` against agreement 160 (eleven points, excess 144), and 64 against 96 (seven
  points, excess 80). The shifts of `h₀, h₁, h₂, …` cancel among themselves before `r₁` moves.
- `[P]` *Kummer for the pulling series.* The pure-`h₂` term of order `m` has Catalan coefficient `C_m`, `v₂(C_m) = s₂(m + 1) − 1` (binary digit
  sum), so it sits at `32 + m(d₂ − 16) + n(s₂(m + 1) − 1)`; only `m = 2^k − 1` stays at its raw depth. Mixed terms were not carried through.
- `[X]` *Route (ii), the series form.* Flag gaps are not bounded by gaps of the series depth set: at eleven points the classes 172, 180, 192 lie
  inside the last flag gap (160, 200), whose length is 40 while class gaps there are at most 12; and the depth set itself has a gap of 36 > `n/2`
  (56 to 92). The series says where agreement can be gained, not which lift gains it.
- `[C]` **(S_flip).** For every level `V_i` other than `V_max` there is a flip `h` of the next form (2 or 4 bits) with
  `v(G(L + h) − G(L)) ≤ floor + e_i + n/2 + 8` for `L ∈ V_{i+1}`. For a pair-orientation step it reads `v(2b′_p) ≤ floor + e_i + n/2 + 8`, with `b′_p` the
  odd part in the hole-square identity of framework §117. With the window margin (W) it gives `u ≤ pad + (N − 1)(n/2 + 8)`. It holds on all data
  (every gap at most 40 at level 64).
- *Open:* (S_flip), (W), and `r₁ ≠ u₀` on `V_max`. The prize is not proved.

**The orientation flip of a quarter-turn pair is a smaller certificate `[P]` / `[T]` / `[X]` / `[C]`** (harness
`experiments/o026qo_lift_depth.py`, claims 20–21). Notation: `u₀, u₀′` are the pair's two orientations, `d_j = v(u₀^j·h_j)`.
- `[P]` *Orientation-flip lemma.* `u₀ − u₀′ = ±2i` (valuation `n`) and `v(u₀) = v(u₀′) = n/2`, so `G − G^flip = Σ_{j≥1} h_j(u₀^j − u₀′^j)` with
  `v(u₀^j − u₀′^j) ≥ n + (j − 1)n/2`, exactly `n` at `j = 1`.
  - *Gradient condition:* if `d₁ < d_j` for every `j ≥ 2`, then `v(G − G^flip) = d₁ + n/2`.
  - *Tie condition:* if also `d₀ = d₁` (the cancelling-seed tie of framework §117), then `h₀ = −(2 − η_a²)²·G_{N−2}(rest)` (§116) and
    `v((2 − η_a²)²) = 8` give `v(G − G^flip) = v(G_{N−2}(rest)) + n/2 + 8`. The flip lands at excess
    `λ_p = excess_{N−2}(rest) + (E_min(rest) − E_min) + n/2`.
- `[P]` *Half nonvanishing, by induction on `N`.* If `G_{N−2}(rest) ≠ 0` and both conditions hold, the two orientations are not both zero, and
  `min(excess(L), excess(L with the pair flipped)) ≤ λ_p`. The rest is admissible (removing a pair keeps chirality and no antipodes). The
  induction needs, one size down, `G_{N−2} ≠ 0` and its excess bound.
- `[T]` *Depth law.* Offset `40 = n/2 + 8` on every lift for the octagon pairs of both named sets and for `(17, 49)` at eleven points; the levels
  `λ = 48, 72` are flag levels, and `(5, 37)` at seven points gives `λ = 104` on its tied lifts (the step 104 → 112; offset 16 on untied lifts).
- `[T]` *Near-identity.* `u₀(G − G^flip) = ±(u₀ − u₀′)·(2 − η_a²)²·G_{N−2}(rest)·(1 + O(π^c))` with `c = 24` for the octagon pairs on every lift of
  both sets, 8 or 16 for `(17, 49)`. Not an exact identity.
- `[X]` *The `N − 1` reduction* (pair replaced by its eighth-turn midpoint): no single chord constant (offsets 140, 116, 172 or 196).
- `[T]` *(S_carry)*, with carry `= n − 2^{v₂(a − b)}` on the flipped class exponents mod `n` (shallowest chord for a 4-bit form): cost `≤` carry
  on all 14 steps of both sets (costs 32, 16, 8, 8 against 48, 48, 48, 32; and 24, 8, 16, 8, 8, 8, 8, 8, 8, 40 against 48, 56, 48, 32, 60, 60,
  56, 56, 60, 60). Every carry is at least `n/2`, so on these sets it does not sharpen the plain bound 40.
- `[P]` *Where the fold carry enters.* In the flip lemma the shift `n/2 = v(u₀ − u₀′) − v(u₀)` is the fold carry of the quarter-turn chord,
  `x_a + x_b = (x_a − x_b) + 2x_b`. This is the only place the carry is proved to enter.
- *Open:* the two Newton-polygon conditions as theorems; the deep orientation (`V_max`), since the lemma bounds only the shallower of the
  two; steps that are not a single pair orientation (quad parities, cross pairs `{1, 17}`, `{9, 13}`); (W). The prize is not proved.

**The Walsh–Fourier spectrum over the lift cube `[T]` / `[X]` / `[D]`** (harness `experiments/o026qo_lift_depth.py`, claim 22). Lift bits flip
sine signs, so `G(L) = Σ_A Ĝ(A)·χ_A(L)` is `G` expanded in products of sines with cosine-only coefficients (the base-2 trigonometry of the fold:
the sign of `sin(2^t α)` is the `t`-th binary digit). Depths relative to the floor.
- `[T]` *Support:* exactly the even-weight characters, all of them (64 of 64 at seven points, 1024 of 1024 at eleven); the global flip `τ` is
  the only selection rule. Seven points: weight 0 at 168; weight 2 at −48 (×8), 8 (×4), 80 (×4), 112 (×2), 120, 136 (×2); weight 4 from 0;
  weight 6 from 72. Eleven points, shallowest by weight: 2 from −24, 4 from 24, 6 from 88, 8 from 256, 10 from 344.
- `[X]` *Closed form by chord level or fold carry.* The eight shallowest pair coefficients are the level-2 pairs `{5 or 37} ×` octagon point,
  yet the level-2 pairs `{9, 5}`, `{9, 37}` sit at 112, and the quarter-turn pairs are the deepest pair coefficients (136, 136, 120; 152 at
  eleven points).
- `[X]` *Flag from the spectrum.* The shallowest pair coefficients lie 96 (seven points) and 72 (eleven) below the smallest excess, so `G` and
  every flip difference are large cancellations of characters (flipping 33: an odd character at 16, the flip difference at 48). (S_flip) does
  not reduce to one Walsh coefficient.
- `[T]` *`V_max` as a character sum* (seven points). On a top-level lift the eight characters at −48 already sum to the excess 48. At the deepest
  lift the partial sums over depth groups are 64, 80, 88, 112 after the groups at −48, 0, 8, 24, and stay at 112 through every deeper group
  (each cancels internally there). The excess is where the character sum stops cancelling; `[X]` there is no single surviving character to
  serve as a certificate. `v(u₀ − r₁) = 128 = excess + 16` is the same number through the pair polynomial.
- `[D]` The polygon conditions of the flip lemma concern Taylor coefficients in the continuous partner variable; the Walsh expansion sees only
  `w = ±i` (`G₊ ± G₋ = 2a, 2b′`), so they are not Walsh statements. The prize is not proved.

**The orientation-flip lemma assembled: a trichotomy for quarter-turn pairs `[P]` / `[T]` / `[D]` / `[C]`** (harness
`experiments/o026qo_lift_depth.py`, claim 23). `P(u₀) = Σ_j h_j u₀^j`, `d_j = v(u₀^j h_j)`, `v(u₀) = n/2`; both orientations have the same `d_j`.
- Only `h₀ = −(2 − η_a²)²·G_{N−2}(rest)` (§116) has a closed form; the `h_j` are Hasse derivatives of `F` at the antipode `w = 1`, and no
  `(N − 1)`- or `(N − 2)`-point formula for `j ≥ 1` was found. So the regime conditions are measured, not proved.
- `[P]` *Trichotomy.* (A) *one-pair value dominates* (`d₀ < d_j`, `j ≥ 1`): both orientations have `v(G) = v(G_{N−2}(rest)) + 8`, so `G ≠ 0` whenever
  `G_{N−2}(rest) ≠ 0`. (C) *gradient dominates* (`d₁ < d₀` and `d₁ < d_j`, `j ≥ 2`): both orientations have `v(G) = d₁`, so `G ≠ 0`. (B) *tie*
  (`d₀ = d₁ < d_j`, `j ≥ 2`): by claim 20 not both orientations vanish, and the shallower has excess `≤ λ_p`; the deeper is not controlled.
- `[T]` *Survey* (151 pairs, 60 random two- and three-pair seven-point seeds at level 64): (A) 43, (C) 60, (B) 48, nothing else; every tie also
  satisfied the gradient condition. On `(5, 37)` at seven points the tie fails exactly on the top flag level (regime (C), excess 48).
- `[T]` *Quad flip.* Eleven points, two octagon pairs flipped together: the second difference is `G_{N−4}(rest)` plus `80 = 2(n/2 + 8)` on every
  lift, the lemma applied twice; mixed pairs carry a defect of 24 to 40.
- `[D]` *Induction.* From `H(N − 2)` (every admissible `(N − 2)`-point configuration has `G ≠ 0` and excess `≤ B(N − 2)`): at `N`, every
  configuration with a quarter-turn pair has `G ≠ 0` in regimes (A) and (C), and at least one nonzero orientation in (B), with excess
  `≤ B(N − 2) + (E_min(rest) − E_min) (+ n/2 in (B))`. The deeper orientation in (B) is not covered, and every deep lift of both named sets is
  such an orientation.
- *Open:* the regime conditions as theorems; the deeper orientation in regime (B), where `V_max` lives; configurations with no quarter-turn pair
  (the octave rule of §166); (W). The prize is not proved.

**The excess freeze is Weierstrass preparation `[P]` / `[T]` / `[C]` / `[D]`** (harness `experiments/o026qo_lift_depth.py`, claim 24).
- `[P]` *One fixed polynomial.* In the Pell series of framework §60 the forms `F_j` (`j` odd) and `K_m` (`m` even, degree `m + 3`) have odd
  degree, so `G = i·B_J(x)` with `B_J ∈ Z[x, 1/x]` fixed by the integer exponent set `J` (lifts taken as integers, `k → k + n·bit`, not reduced).
  With `B_J(1 + π) = Σ c_j π^j`, `v(G) = min_j (n·v₂(c_j) + j)` at a unique minimiser (o026qp Theorem A; the corpus's horizon valuation formula
  is the same Newton form). `E_min` is fixed in ticks for fixed `J`.
- `[T]` *Iwasawa invariants.* The 2-content of `B_J` is exactly 2 (`μ = 1`) on every case tested (seven-point lifts sampled, the eleven- and
  nine-point sets): no Taylor coefficient is odd. With `λ` the least `j` with `v₂(c_j) = 1`, the **frozen excess is `λ − 4N − E_min`**, reached
  when `(s − 1)·n > λ − j_s` for every `s ≥ 2` (`j_s` the least `j` with `v₂(c_j) = s`).
- `[T]` *The first level.* Seven points (lift 0) and eleven points: `λ = 80`, and at `n = 64` the `v₂ = 2` term at `j₂ = 16` ties the `λ` term, so
  the true values 112 and 184 are cancellations; frozen from 128 (80, 80). Nine points: `λ = 72`, no tie, frozen from 64. Over all 128 integer
  lifts of the seven-point set the excess at 128 equals that at 256 (frozen values 48, 80, 96, 104, 128, 136, some above their level-64
  value 80).
- `[P]` *Nonvanishing above `n*`.* If `B_J/2 ≢ 0 mod 2` (a characteristic-2 statement, `λ` finite), then `G ≠ 0` at every level
  `n > n*(J) = max_{s≥2} (λ − j_s)/(s − 1)`, with excess `λ − 4N − E_min`.
- `[C]` *Freeze by the second level* (`n* < 2n₀`): it needs `λ − j₂ < 2n₀`, a bound on the frozen excess, so it is circular as it stands; the
  floor lemma with Proposition B proves it only when the frozen excess is below `n₀`.
- `[D]` *Relation to (O).* An integer exponent chain is one preimage chain of the fold. Above `n*` the freeze is the octave rule holding with
  equality along that chain, and with `λ` finite it gives (O)'s nonvanishing direction along it; below `n*`, at seed births, the fold can raise
  the excess (80 → 112), the exception (O) allows. It covers one preimage chain at a time, not all `2^N` preimages.
- *Open:* `B_J/2 mod 2 ≠ 0` with `λ` bounded for every admissible `J` (the char-2 statement that plays for `G` the role the `σ₅` theory plays for
  `S₁`); `n* < 2n₀`; the early levels at seed births. The prize is not proved.

**The characteristic-2 statement for `G`, and the Newton-polygon cluster criterion `[P]` / `[T]` / `[C]`** (harness
`experiments/o026qo_lift_depth.py`, claims 25–26). This is the 2-adic form of a two-sided Laplace transform's strips: the Newton polygon of
`B_J(1 + T)` places the roots of the certificate's polynomial on circles, and an accident needs a cluster on a roots-of-unity circle.
- `[P]` *Content 2 and the char-2 model* (claim 25). With `q_j` the real Pell coordinates (alphabet `x + 1/x`) and `p_j = i·P_j` the imaginary ones
  (alphabet `i(x − 1/x)`), `x − 1/x ≡ x + 1/x mod 2` gives `P_j = q_j + 2R_j`, so `B_J ≡ 0 mod 2` and, `N` being odd,
  `B_J/2 ≡ q₁q₂ + q₂R₁ + q₁R₂ mod 2`.
- `[T]` That model is itself a deep cancellation (its three terms sit at relative orders 28, 26, 26 while `λ` runs from 48 to 128), and it is not
  `σ₅`-type: on every integer lift of the seven-point set the char-2 skeleton of `S₁` is 44, while `λ − 4N − E_min` runs from 48 to 128, so `λ` is
  the skeleton plus a frozen orientation term (4, 36, 52, 60, 84) and the uniform law does not bound it by itself.
- `[T]` *Top-coefficient law.* With `k₁ < … < k_N`, the highest power of `x` in `B_J` is `x^D`, `D = 2Σk + 2k_N + k_{N−1} − 2k₁ − k₂`, with coefficient
  `2(−1)^{(N−5)/2}`, and the lowest is `x^{−D}` with coefficient `±2` (three named sets, 200 random sets with `N ∈ {5, 7, 9}` and exponents below
  1024, 20 random sets with `N = 5…15`; 12 sets in the harness). `[C]` Proof sketch: the heaviest monomial of `q₂p₁ + p₂q₁` carries
  `i^N(1 + i²) = 0`; the survivors at weight `D` carry `i^a(1 − i²) = 2i^a`.
- `[P]` *Given the top law:* `B_J/2 mod 2 ≠ 0` for every `J`, so `λ(J) ≤ 2D(J)`; for `n > λ(J)` the Newton minimum `n + λ` is unique, and `G ≠ 0`
  with excess `λ − 4N − E_min` at every level above `n*(J) ≤ λ(J) ≤ 2D(J)`. The bound `2D ≈ 4Σk` sits far above the level where `J` lives.
- `[P]` *Cluster criterion* (claim 26; standard over `Q₂`, `v(2) = 1`, `v(ζ_{2n} − 1) = 1/n`). A polygon segment of slope `−s` and length `L` is a
  degree-`L` factor whose roots all have valuation `s`, and `L` is a multiple of the denominator of `s`. `B_J(ζ_{2n}) = 0` iff `Φ_{2n} | B_J`, which
  needs a segment of slope exactly `−1/n` and length `≥ n`. The minimum of `n·v₂(c_j) + j` is unique (Theorem A, `v(G)` read off the polygon)
  exactly when there is no slope `−1/n` segment; at the kink levels, `v(G)` = polygon value `+ Σ_r (n·v(ζ − 1 − r) − 1)` ticks over the cluster's
  roots, and `v(Res(B_J, Φ_{2n})) = n·v(B_J(ζ_{2n}))`.
- `[T]` *Polygons* (segments `(j₀, j₁, −slope)`): seven points (lift 0) `(6,12,1/2) (12,20,3/8) (20,52,1/4) (52,68,1/16) (68,132,1/32)
  (132,196,1/64)`; eleven points `(12,68,1/4) (68,76,1/8) (76,92,1/16) (92,124,1/32) (124,188,1/64)`; nine points `(10,12,1/2) (12,60,1/4)
  (60,92,1/16) (92,116,1/24) (116,180,1/32)`; each ends at height `μ = 1` at `λ = 196, 188, 180`. Kink levels 2, 4, 16, 32, 64; 4, 8, 16, 32, 64;
  2, 4, 16, 32. At `n = 64` both named clusters have length exactly 64; polygon excess 80, true excess 112 (closeness 32) and 184 (closeness
  104); every other level from 2 to 256 behaves as the criterion says.
- `[P]` *Digits.* `λ = min{ j : #{m ∈ M : j ⊆ m bitwise} odd }`, `M` the support of `x^D·B_J/2 mod 2` (Lucas); 196 on the seven-point set. `[C]` The next
  layer (the `v₂ = 2` coefficient whose tie makes 64 a kink) is a mod-8 binomial statistic of the same exponents (Davis–Webb / Granville).
- *Open:* the top-coefficient law for general `N`; `n*(J) < 2n₀`; excluding `Φ_{2n} | B_J` at the kink levels (the seed births). The prize is not
  proved.

**The characteristic-2 model of `G` is a Wronskian, and the top law for `N ≤ 11` `[P]` / `[T]` / `[C]`** (harness
`experiments/o026qo_lift_depth.py`, claim 27).
- `[P]` *Mod-4 reduction.* Write `B = q₂(η)q₁⁻(η′) + q₂⁻(η′)q₁(η) + 2(N − 1)q₁(η)q₁⁻(η′)` with `η_j = x^k + x^{−k}`, `η′_j = x^k − x^{−k}`,
  `q⁻ = Σ_d (−1)^{(d−1)/2} q^{(d)}` over the odd-degree homogeneous parts, and (§60) `q₁^{(d)} = 2^{(N−d)/2} F_d`, `q₂^{(d)} = 2^{(N+2−d)/2} K_{d−3}`.
  Only the pair of parts `(N + 2, N)` carries `2⁰`, with `s_{N+2} = −s_N`; the `2¹` pairs `(N + 2, N − 2)`, `(N, N)` have equal signs and vanish
  mod 4 because `η − η′ = 2x^{−k}`; the last term vanishes because `N − 1` is even. Hence, over `F₂`,
  **`B_J/2 ≡ Σ_j x^{−k_j}·∂_{η_j}(K_{N−1}F_N)(η) mod 2`**: the Wronskian of the two leading Pell forms along the quarter-turn direction
  (`[T]` exact on 15 random sets with `N = 5, 7, 9`; 7 in the harness).
- `[P]` *`B_J/2 ≢ 0 mod 2` for every admissible `J`, `N = 5, 7, 9, 11`* (computer-assisted per `N`). Over `F₂`, `K_{N−1}F_N = Σ η^g` with
  `g = 2 + 1_T + 1_i − 1_l − 1_{l′}` (`|T| = 3`, `l ∉ T`, `i ≠ l′`). In independent variables `y_j = x^{k_j}` the support of
  `W = Σ_j y_j^{−1}∂_j(KF)(y + 1/y) mod 2` has 1,920 / 53,760 / 774,144 / 8,110,080 vectors for `N = 5 / 7 / 9 / 11`; each contains
  `e* = (0, 1, 2, …, 2, 3, 4)` with coefficient 1 (unique decomposition `T = {2, N−1, N}`, `l = l′ = 1`, `i = N`, `j = 2`), and every support
  vector has all tail sums `≤` those of `e*`. Since `w(f) = Σ_m (k_m − k_{m−1})·tail_m(f)`, `e*` is the unique heaviest monomial for `0 < k₁ < … < k_N`:
  the top power of `B_J/2 mod 2` is `x^D`, `D = 2Σk + 2k_N + k_{N−1} − 2k₁ − k₂`, with odd coefficient. The harness redoes `N = 5, 7, 9`; `N = 11`
  is the scratch run `topproof.py` (about 8 minutes). The naive top (the product of the leading Pell monomials) cancels because its two
  contributions carry opposite signs.
- `[C]` *General `N`:* heavier candidates must cancel in pairs (e.g. `(−1, 1, 2, …, 3, 3, 4)`, heavier than `e*` by `k_{N−2} − k₁`), verified through
  `N = 11` only. `[T]` the exact top coefficient `2(−1)^{(N−5)/2}`.
- *Consequence* (with claims 24–26): for `N ≤ 11`, `G ≠ 0` at every level above `n*(J) ≤ λ(J) ≤ 2D(J)`.
- `[T]` *Kinks at the birth level.* A kink is exactly two lattice points on the supporting line, `(j₂, 2)` and `(λ, 1)`; `[P]` the cluster then
  drops one height unit, so its length is exactly `n`. Seven points at `n = 64`: 48 of 64 lifts have no kink (true excess = polygon), 16 have a
  kink (true 96 / 104 / 112 against polygon 80, closeness 16 / 24 / 32); eleven points: closeness 16, 24, 40, 104. In 80 random two- and
  three-pair seeds of seven and nine points at level 64, none has a kink at its birth level.
- *Open:* the top law for general `N`; the distance of the degree-`n` cluster factor from `Φ_{2n}(1 + T)`; the mod-8 digit characterisation of when
  `(j₂, 2)` lies on the line. The prize is not proved.

**The top law for every odd `N` `[P]` / `[T]`** (harness `experiments/o026qo_lift_depth.py`, claim 28). Over `F₂`, with `y_j = x^{k_j}`,
`0 < k₁ < … < k_N`, `η_j = y_j + 1/y_j`, `ρ_j = 1/η_j`, `ε = Σ_j ρ_j`, `S = Σ_j y_j^{−1}` and the derivation `D = Σ_j y_j^{−1}∂/∂η_j` (so `Dη_j = y_j^{−1}`,
`Dρ_j = y_j^{−1}ρ_j²`, `D(ε²) = 0`), claim 27 gives `B_J/2 ≡ D(K_{N−1}F_N) mod 2`.
- *Reciprocal form.* `e_{N−1} = e_Nε`, so `K_{N−1} = e_N(e₃ε + e₂)` and `F_N = e_N(e₁ε + 1) mod 2` (consistent with claim 27's support `l ∉ T`, `i ≠ l′`:
  `e₃ε = (e₃ε)_{l∉T} + (N − 2)e₂` and `e₁ε = (e₁ε)_{i≠l′} + N`); `D(e_N²) ≡ 0`, so `B_J/2 = e_N²·D(Q)` with `Q = e₁e₃ε² + (e₃ + e₁e₂)ε + e₂`.
- *The pairing.* Writing `D(Q) = R + D(e₃ + e₁e₂)·ε + D(e₂)` and rewriting `R` through the deletions `e_k = e_k^{(a)} + η_a e_{k−1}^{(a)}`,
  `S + y_a^{−1} = S^{(a)}`, removes exactly the two equal naive tops `−3·1₁ + 1_{N−1} + 2·1_N` (the `j = a` terms): the involution that cancels the
  heavier candidates.
- *Dominance.* Order exponent vectors by tail sums; `w(f) = Σ_m (k_m − k_{m−1})·tail_m(f)` is strictly larger for the dominant vector, and tops
  multiply. With `f* = −2·1₁ − 1₂ + 1_{N−1} + 2·1_N`, the term `ρ₁²e₁y₂^{−1}e₂^{(2)}` has top `f*` with coefficient 1 and every other term of `D(Q)` a
  strictly dominated top. So `B_J/2 mod 2` has the unique heaviest monomial `y^{e*}`, `e* = 2·1 + f* = (0, 1, 2, …, 2, 3, 4)`, coefficient 1: top
  power `x^D`, `D = 2Σk + 2k_N + k_{N−1} − 2k₁ − k₂`.
- **Conclusion** `[P]` (given the §60 degree structure of the Pell forms, checked on 15 random sets in claim 27): for every admissible `J` with odd
  `N ≥ 5`, `B_J/2 ≢ 0 mod 2`, `λ(J) ≤ 2D(J)`, and by claim 24 `G ≠ 0` at every level `n > n*(J)`, with excess `λ − 4N − E_min` there. Since
  `n* ≤ λ ≤ 2D` and the exponents lie below `2n₀`, accidents of `J` are confined to the levels from its birth `n₀` up to `λ(J)`, a window of at most
  about `log₂(8N + 12)` octaves. `[T]` the top bit sits at `x^D` on random sets with `N = 13, …, 21`.
- *Open:* the levels below `n*(J)`, in particular the kink levels where a slope `−1/n` segment of length `n` sits on the supporting line (the seed
  births); the freeze by the second level. The prize is not proved.

**The negacyclic transfer matrix: three routes that reduce to `v(G)` `[P]` / `[T]` / `[X]`** (harness `experiments/o026qo_lift_depth.py`,
claim 29). `C` is the `n × n` negacyclic matrix of multiplication by `B_J mod (xⁿ + 1)` (the transfer matrix with antiperiodic boundary condition);
its eigenvalues are `B_J` at the primitive `2n`-th roots, so `v₂(det C) = v(G)` in ticks and `|det C| = |Res(B_J, Φ_{2n})|`, the order of the finite
group `Z[x]/(Φ_{2n}, B_J)` (Fox's homology of a cyclic cover).
- `[P]` *Smith form.* Over `Z₂`, `coker C = Z₂[ζ]/π^v` with `v = v(G)`, so its elementary divisors are `(Z/2^{q+1})^r ⊕ (Z/2^q)^{n−r}`, `v = qn + r`: spread
  as evenly as possible, no cluster, no Bockstein pairing (`[T]` exact SNF at 64: seven points lift 0, `v = 292`, `2⁵ ×36, 2⁴ ×28`; lifts 1 and 8,
  `v = 228`; eleven points, `v = 356`). `[X]` as a source of new information.
- `[P]` *Zone folding.* Every exponent of `B_J` is `≡ 2 mod 4` (σ-oddness), so `B_J = x²·h(x⁴)`, the polyphase coupling is exactly 0, and
  `v_n(G) = 4·v_{n/4}(h(ζ_{n/2}))`: the certificate is level-`n/4` data of `h`. The next split separates exponents `≡ 2` and `≡ 6 mod 8`, the two
  eigen-channels (`±i`) of the eighth turn; `[T]` both sit at exactly `v(G) − 4` on four cases and their sum gains the half byte, the channel
  lemma's 0 and 4 mod 8. `[X]` the Feshbach/Schur reduction gives no depth recursion: the coupling is as deep as the diagonal.
- `[P]` / `[X]` *Fox congruences.* The extension is totally ramified, so `Res(f, Φ_{2n})` has 2-adic valuation `v_π(f(ζ))`; a congruence mod `2^m`
  decides only whether `v(f(ζ)) < m`, and at a kink every congruence below the polygon value is also satisfied by `Res = 0`. No congruence mod 4
  or 8 can rule out `Φ_{2n} | B_J`; an obstruction must reach precision `v(G)`. The prize is not proved.

**The half byte is not a square-class phenomenon `[P]` / `[T]` / `[X]`** (harness `experiments/o026qo_lift_depth.py`, claim 30).
- `[P]` `G = i·ζ²·h(ζ⁴)` lies in `μ·L`, `L = Q₂(ζ_{n/2})` of index 4 in `K`, so its norms to `Q₂` are `±` fourth powers and every Hilbert symbol
  `(ε_G, a)_K` with `a ∈ Q₂^×` reduces to `(N ε_G, a)_{Q₂}`; `[T]` `N_K(ε_G) ≡ N_{K⁺}(ε_G) ≡ 1 mod 8` on 260 random seeds at levels 32 and 64.
- `[P]` / `[T]` Below `πⁿ` the square class of a unit is read from its odd-position digits (`u = A² + πB²`); these vanish for `ε_G` on every case
  (180 seeds; 32 seven-point lifts in the harness), as an element of `μ·L` must.
- `[T]` / `[X]` In the adapted field (`h` at `ζ_{n/2}`, `v(G) = 4v(h)`, `v(h)` odd) the first odd invariants `χ₁, χ₃, χ₅` vary freely and are not functions
  of the flag level (seven points: excess 96 shows `(1,0,0)` and `(1,1,1)`; eleven points: 72 and 96 each show two classes). On these data the
  half byte is not a reciprocity or square-class phenomenon at this precision (misaligned cases rest mostly on the two named sets). The symbols
  `(ε_G, i)_K`, `(ε_G, 1 + i)_K` with arguments outside `Q₂` were not computed. The prize is not proved.

**The accident predicate is regular for each `N` `[P]` / `[T]` / `[C]`** (harness `experiments/o026qo_lift_depth.py`, claim 31).
- `[P]` *Regularity.* `G = Σ_α w_α ζ^{α·k + s_α n/2}` over the finitely many monomials of `Φ_N` (exponents in `[−4, 4]`, o026gp (5); the unit `i` written as the
  shift `n/2`), and `G = 0` at level `n` iff the wound counts are antipodally balanced, `u_e = u_{e+n}` for all `e` (o026gp (2); `{ζ^e}_{e<n}` is a basis). The
  balance depends only on the collision pattern, i.e. for each difference `δ = α − α′` (entries in `[−8, 8]`) and shift `c`, whether
  `δ·k ≡ c·n/2 mod 2n`. Reading the digits of `k₁ … k_N` least-significant first, each `δ·k` is produced with a carry of absolute value at most `8N`,
  and at word length `M + 1` (level `n = 2^M`) the congruence is "all digits below `M − 1` vanish, then the two digits of `c`"; admissibility is regular
  too. So the admissible digit strings with an accident at their own level form a regular language, and for each fixed `N` the statement "some
  admissible configuration at some level has `G = 0`" is the emptiness of a regular language: decidable by one finite computation valid at every
  level, birth levels included. The automaton (cells of the arrangement `{δ·x ∈ Z}` on the torus, over all monomial differences of `Φ_N`; `Φ₅` alone
  has 8,602 monomials) is far too large to build here.
- `[P]` / `[T]` *The excess itself is not finite-state:* its range grows with the level (`N = 7`: maximum 16 at 32, all 1,024 configurations; 112 at
  64, §115; 144 at 128, §131). For `N = 5` it is 0 (five-point lemma; 440 configurations at 32 and 64), while `v(G₅) − n − 20 = E(S)` is 2-regular,
  its state the cherry tree. The carries are bounded; what grows is the Newton/Lucas data (`λ`, `j₂`).
- `[C]` Whether "excess `≥ e`" or "excess `≥ c·n`" is regular; Myhill–Nerode counts across levels were not measured. The prize is not proved.

**Deciding `N = 7` at every level: what blocks `[P]` / `[T]` / `[X]` / `[D]`** (harness `experiments/o026qo_lift_depth.py`, claim 32).
- `[P]` The accident levels form an ultimately periodic set for each `N` (word lengths of a regular language, claim 31), with threshold and period
  bounded by the automaton's state count, which has no usable bound (cells of the arrangement `{δ·x ∈ Z}` over all monomial differences of `Φ₇`).
- `[P]` The window of claims 24–28 concerns the same integers at higher levels; at its own level an accident needs `λ(J) ≥ n`, i.e.
  `(x + 1)ⁿ | B_J/2 mod 2`, which rules nothing out (`λ ≥ 4N + E_min`, `E_min` comparable to `n`). It gives a necessary filter: `B_J/2 mod 2` folded mod
  `xⁿ + 1` vanishes, equivalently `v(G) ≥ 2n`.
- `[X]` *A cherry-tree automaton.* `{1, 5, 9, 13}` and `{1, 5, 9, 29}` have the same tree (every pairwise `v₂` of differences agrees), but at level 32 the
  parallelogram `1 + 13 = 5 + 9` collides the difference `(1, −1, −1, 1)` in the first set and not in the second (`1 + 29 − 5 − 9 = 16 ≢ 0 mod 64`). The
  state must carry the linear relations among the exponents; the §164 octagon tie is a parallelogram of this kind.
- `[T]` *Direct coverage for `N = 7`:* level 32 all 1,024 configurations (excess 16 everywhere); level 64 all 11,440 class sets × 128 lifts (§115);
  level 128 every seed with all lifts and every non-seed with 5 lifts (§131): no accident.
- `[D]` *Cost:* level 128 with all lifts ≈ 6.7 M certificates (≈ 3.3 hours on 4 cores in the Python model); level 256 ≈ 10⁷ core-seconds.
- *Blocker:* no proved reduction from all levels to finitely many; the octave rule (O) of §166 would give one but is `[T]`. The prize is not proved.

**The octave rule (O) holds off kinks `[P]` / `[T]`** (harness `experiments/o026qo_lift_depth.py`, claim 33).
- *(O) in the language of `B_J`.* `X` at level `n` with integer exponents `J` (all `k < 2n`) folds to `X²` at level `n/2` with the same integers, so `G(X) = i·B_J(ζ_{2n})`
  and `G(X²) = i·B_J(ζ_n)`: one polynomial read at consecutive fold points. (O)'s safe form says that reading it one fold lower does not raise the
  excess, and that a nonzero value at `ζ_n` implies a nonzero value at `ζ_{2n}`.
- `[P]` *Off kinks.* `φ(m) = min_j(m·(v₂c_j − 1) + j)` is nondecreasing in `m` because `B_J` has 2-content exactly 2 (claim 25); `v_m(G) − m ≥ φ(m)` with
  equality unless `m` is a kink (claim 26). At a collision-free fold (no quarter-turn pair at level `n`; `E_min` the same in ticks at `n` and `n/2`),
  whenever `n/2` is not a kink, `excess_{n/2}(X²) = φ(n/2) − 4N − E_min ≤ φ(n) − 4N − E_min ≤ excess_n(X)`; and `G(X) ≠ 0` whenever `n` is not a kink
  (Theorem A). So (O), nonvanishing direction included, holds at every collision-free fold whose two levels are not kinks (with equality, the
  freeze, when `λ` is the minimiser at both). Framework §200 had "off ties the fold never gains"; this adds the nonvanishing direction and the
  explicit polygon form.
- *What remains of (O) is exactly the kinks:* a fold landing on a kink can raise the excess (seven points, 128 → 64: 80 → 112, at the seed birth), and
  nonvanishing at a kink is the cluster question of claim 26. So (O) reduces to: every kink of `B_J` along the chain is a seed birth or a bounded
  transient, and its cluster is not `Φ_{2n}` (the (B) and (D) obligations of §178; no new obligation).
- `[P]` *The `F₂` filter across a lift.* Lifting a point is `y_a → y_a xⁿ`, and `f(y_a xⁿ) = f + (xⁿ + 1)y_a∂_a f + (xⁿ + 1)²(…)` over `F₂`, so
  `B_{J′}/2 ≡ B_J/2 mod (2, xⁿ + 1)` and `B_{J′}/2 ≡ B_J/2 + (xⁿ + 1)·Σ_{a lifted} y_a∂_a(B_J/2) mod (2, (xⁿ + 1)²)`: the sign flips are invisible at
  the first digit and enter one turn later, as a derivative.
- `[T]` 17 collision-free off-kink folds among 60 random seven- and nine-point sets at level 64 are all non-increasing; nine points keeps 72
  through 128 → 64. *Running:* the complete `N = 7` level-128 census (scratch run `c128all`, about 6.7 M certificates); no zero certificate so far. *Finished* (later statement): 105,183 Galois-necklace representatives × 64 lift patterns = 6,731,712 certificates, **no zero certificate**; excess histogram from 0 to 144 in steps of 8, maximum 144.
- *For the record:* claims 26–27 overlap the framework's §194 and §200 (`v(G) = n + ord D(q₁q₂)`, zeros by radius), which were `[T]` there; the
  Wronskian identity (27) and the top law (28) prove that layer. The prize is not proved.

**The kink cluster against `Φ_{2n}`: the half-turn parity lemma `[P]` / `[T]` / `[C]`** (harness `experiments/o026qo_lift_depth.py`, claim 34).
*Setting.* `n = 2^M`, `τ = ζ_{2n} − 1` (`v(τ) = 1` tick), `c_j` the Taylor coefficients of `x^D·B_J` at `x = 1 + T`, `N(j) = n·v₂(c_j) + j`. At a kink the minimum
`N_tie` is attained exactly at `j₂` (`v₂ = 2`) and `λ = j₂ + n` (`v₂ = 1`); the offset of term `j` is `o_j = N(j) − N_tie`.
- `[P]` *The half turn is built into `τⁿ`.* From `Φ_{2n}(1 + τ) = 0`: `τⁿ = −2w`, `w = 1 + Σ_{0<i<n}(C(n, i)/2)τ^i`; by Kummer `C(n, n/2)/2` is the only odd
  coefficient, so `v(w − 1) = n/2` exactly.
- `[P]` *Equal-offset terms cancel by at least a half turn.* Two terms of equal offset have `j′ = j + dn` with heights differing by `d`, and their sum is
  `τ^j 2^h[(u_j ± u_{j′}) ∓ u_{j′}(w^d − 1)]`: the first part is even (a full turn deeper), the second at least `n/2` deeper, exactly `n/2` when `d` is odd. A
  group of equal-offset terms of odd size keeps its depth (residue field `F₂`). So the kink pair cancels by exactly `n/2`:
  `v(c_{j₂}τ^{j₂} + c_λτ^λ) = N_tie + n/2`. This is the precise form of the Eisenstein comparison with `Φ_{2n}`.
- `[P]` **Half-turn parity lemma.** Let `o*` be the least offset `o ≤ n/2` with odd count (at `o = n/2` the kink pair's residual counts once). If `o*`
  exists, `G ≠ 0` at the kink, `v(G) = N_tie + o*`, and the closeness (true minus polygon excess) is `o* ≤ n/2`. If every offset up to `n/2` has even
  count, the closeness exceeds `n/2` and the question repeats one layer down, on the pair residuals at `o + n/2`.
- `[T]` *Check at `n = 64` (integer lifts).* Seven points: all 16 kink lifts covered, closeness 16, 24, 32, each `= o*`. Eleven points (31 kink lifts,
  every fourth lift): 28 covered with closeness 16, 24, 32 `= o*`; 3 doubly cancelling (all offsets `≤ 32` of even count), with closeness 40, 48, 104
  (the 104 is the deepest lift).
- *What this gives.* A kink can be an accident only if every offset up to the half turn cancels in pairs (doubly cancelling kinks). On the covered
  class `G ≠ 0` with closeness `≤ n/2`, which proves the inequality of (W*) of §178 there.
- `[C]` *Open:* the doubly cancelling kinks, where `Φ_{2n} | B_J` would need the second layer (pair residuals plus offsets in `(n/2, n)`) to cancel as
  well, one half turn at a time; closing that recursion would complete (O) and CORE2's nonvanishing at every level. The prize is not proved.

**Iterating the half-turn lemma `[T]` / `[P]` / `[X]` / `[C]`** (harness `experiments/o026qo_lift_depth.py`, claim 35).
- `[T]` *Second layer.* Grouping the terms `c_jτ^j` by offset and summing each group exactly in `Z[ζ]`, the least odd residual offset gives the closeness
  on the doubly cancelling eleven-point kinks: lifts 172 and a second lift (closeness 40, predicted 40), lift 444 (48, predicted 48); the deepest lift
  0 (closeness 104) has residuals at equal offsets cancelling again (least odd residual 80), so a third layer is needed. In every case the kink pair's
  residual (offset 0, landing at 32) meets the residual of the three-term group at offset 32 (also landing at 32), and the two cancel: that is what
  "doubly cancelling" is.
- `[P]` / `[X]` *Why layer 1 has a horizon and later layers do not.* In layer 1 the summands are monomials and equal offsets force `j′ − j ≡ 0 mod n`, so a
  cancelling pair lands at least `n/2` deeper (claim 34). From layer 2 on the summands are group sums, general elements of `Z[ζ]`, which can cancel by
  one tick; "the least odd offset decides" has no protected window after layer 1 and is not a law.
- `[P]` / `[X]` *Termination is evaluation, not obstruction.* The layered grouping is exactly the evaluation of `B_J(ζ_{2n})`, ending at the reduced
  representative mod `Φ_{2n}(1 + T)`; `G = 0` is precisely every layer cancelling, nothing forces an odd count, and the multiset of summands does not
  shrink. The descent decides each given kink but cannot show that no kink is an accident; (O) is not completed by it.
- `[C]` *What would complete it:* a structural reason why some layer has an odd count, e.g. an explanation of the coincidence of the kink pair's
  residual with the offset-`n/2` group's residual. *Census:* the `N = 7` level-128 run `c128all` is about a fifth done with no zero certificate. The
  prize is not proved.

**Doubly cancelling kinks and the exact zeros below them `[T]` / `[P]` / `[X]` / `[C]`** (harness `experiments/o026qo_lift_depth.py`, claim 36).
- `[T]` *Seeds carry their lower-level exact zeros as cyclotomic factors of `B_J`* (exact division over `Z` checked modulo two primes near `2^26`):
  eleven points (every lift tested) `B_J = (x³² + 1)(x¹⁶ + 1)(x⁸ + 1)(x⁴ + 1)¹⁴(x² + 1)³(x + 1)³·Q`; seven points
  `B_J = (x³² + 1)²(x¹⁶ + 1)(x⁴ + 1)⁸(x² + 1)³(x + 1)³·Q`. These are the exact zeros of the folds (§116: antipodal pairs factor out, `G₃ = 0`): the seed is a
  square root of an exact zero inside `B_J`'s own factorisation. `[P]` `v(ζ_{2n}^m + 1) = m` ticks for `m < n`, so `v(G) = 121 + v(Q(ζ₁₂₈))` on both sets at
  level 64. (A reduction mod `2^20` had reported `x³² + 1 ∤ B_J`: a sign-recovery artefact, fixed by the large-prime check.)
- `[X]` *Factoring out the exact-zero shadow does not remove the double cancellation:* `Q` still has a kink at 64, the half-turn lemma decides the same
  lifts on `Q` as on `B_J` (eleven points 4, 80, 1, 12, 160, 276, 432; seven points 0, 5, 2, all matching), and leaves 172, 444, 0 doubly cancelling.
- `[T]` / `[D]` *The coincidence is a parity, not a pairing.* With `R₁` the kink pair's residual and `R₂` the offset-`n/2` group's sum: when that group has odd
  size both start exactly at the half turn and cancel at the first digit (residue field `F₂`), landing one more half turn down (64 above the tie) or
  beyond (80); with two terms `R₂` cancels internally and `R₁` decides. So doubly cancelling means: the offset-`n/2` group has odd size and every smaller
  offset even size. On 172 and 444 another second-layer residual (offset 40, 48) of odd count decides; on the deepest lift everything below 104
  cancels. No symmetry (`κ, σ, τ`, hole square) forcing the group size was found (the symmetries themselves were not tested).
- `[T]` Every lift examined is a seed (four quarter-turn pairs at eleven points, three at seven); covered and doubly cancelling kinks both occur among
  seeds, so seed is not sufficient; necessity untested.
- `[C]` *Open for (R1):* why the offset-`n/2` group cannot have odd size while all smaller offsets are even, or a bound on how deep `R₁ + R₂` cancels with the
  other second-layer residuals. The prize is not proved.

**The 2-power cyclotomic part of `B_J`: the antipodal-pair law `[P]` / `[T]` / `[D]`** (harness `experiments/o026qo_lift_depth.py`, claim 37).
*Reformulation.* `G` at level `m` is `i·B_J(ζ_{2m})`, so `G = 0` at level `m` iff `xᵐ + 1 = Φ_{2m}` divides `B_J`: the 2-power cyclotomic part `Π_m (xᵐ + 1)^{e_m}` of the one
polynomial `B_J` lists every level where the folded configuration vanishes exactly, and CORE2's nonvanishing at the configuration's own level `n` is
`e_n = 0`. Fold `J` to level `m` (no coincident points), with `p` antipodal pairs and `s = N − 2p` singles.
- `[P]` *"If" direction with multiplicity.* Iterating §116 on the antipodal locus, `G_N = ±Π_pairs(2 − η_a²)²·G_s(singles)` identically; `G₁ = G₃ = 0` gives
  `e_m ≥ 1` for `s ∈ {1, 3}`. For `s = 1`, breaking any single pair leaves 3 singles, so `G` vanishes on each of the `p` hypersurfaces with exactly one pair
  broken; moving along `x → x^k` breaks every pair to first order, the derivative is the sum of those partials, all zero, so `e_m ≥ 2`. In general
  `e_m ≥ (5 − s)/2` for `s ≤ 3`.
- `[T]` *Exact law* (120 random sets of 7, 9, 11 points, exponents below 256, half with quarter-turn pairs; every level `m = 1…256` without coincident
  points, 358 cases, no exception): `e_m = 2, 1, 0, 0` for `s = 1, 3, 5, > 5` (15, 21, 40, 282 cases). Named: seven points `e₃₂ = 2`, nine points
  `e₃₂ = 2`, eleven points `e₃₂ = 1`. At levels with coincident points further factors appear (`(x⁴ + 1)¹⁴`, `(x¹⁶ + 1)⁴`), not admissible levels. The
  harness re-checks 94 cases.
- `[D]` On the data (AP) holds as: `xᵐ + 1 | B_J` exactly when the fold to level `m` has at most three singles, with multiplicity `(5 − s)/2`. The
  "only if" at `s ≥ 5` is CORE2 for `s` points (`G` = explicit factor × `G_s(rest)`), and at the configuration's own level (`p = 0`, `s = N`) it is CORE2
  itself: `Q = B_J/(cyclotomic part)` has no factor `xⁿ + 1` at an admissible level.
- `[P]` *The `F₂` handle on `Q`, and why it does not close.* Each `xᵐ + 1 ≡ (1 + x)ᵐ mod 2` is monic, so `Q` keeps the top coefficient `±2` and
  `ord_{x=1}(Q/2 mod 2) = λ(J) − Σ_m m·e_m`; `xⁿ + 1 | Q` forces this `≥ n`, which is not restrictive (`196 − 121 = 75 ≥ 64` for the seven-point set).
  Kronecker / Mahler measure give nothing (cyclotomic factors have measure 1). *Census:* `c128all` about a fifth done, no zero certificate. The
  prize is not proved.

**Doubly cancelling kinks as an avoided crossing `[T]` / `[X]` / `[D]`** (harness `experiments/o026qo_lift_depth.py`, claim 38). *Physics reading:* two
residual modes at the same frequency (the half turn) are in antiphase at the first digit in characteristic 2; the non-crossing rule says modes with
equal symmetry labels do not cross without protection, and the antipodal-pair law (claim 37) is the protected case.
- `[T]` *Labels.* `R₁` (kink pair's residual) and `R₂` (offset-`n/2` group's sum) have no exact `σ, τ, κ` eigenvalues and identical approximate labels on
  lifts 172, 444, 0 (relative depths: `R − σR` 124, `R + σR` 64, `R − τR` 190, `R − κR` 4). No label separates them; the eighth-turn `±i` channels were
  not labelled.
- `[T]` / `[X]` *Splitting.* `R₁ + R₂` lands 64 above the tie (172, 444) and 80 (lift 0). The problem is a sum of residuals, not a matrix: no Schur complement,
  no "coupling²/gap" formula. What mediates is the half-turn partner structure: at layer 2 a residual at offset `o` comes from an odd group at `o` or from a
  cancelling pair at `o − n/2`; count(`o`) = [odd group at `o`] + #(cancelling pairs at `o − n/2` with odd height step), and a crossing needs every count
  even (a perfect partner matching). Lift 0: every odd group at `o ∈ {32, 40, 44, 52}` is matched at `o − 32`; lifts 172, 444: an unpartnered odd residual
  at 40, 48 decides.
- `[D]` A factor `x^{n/2} + 1` produces exactly such a matching (each cofactor term gives `(j, h + 1)` and `(j + n/2, h)`), which is why exact-zero factors
  look like crossings; but dividing them out leaves the same lifts doubly cancelling (claim 36), and the matching question is again of the kind
  `G ≠ 0`. No proof route for the only-if of claim 37 from this picture. The prize is not proved.

**Toward the exact multiplicities of the antipodal-pair law `[P]` / `[T]` / `[D]` / `[C]`** (harness `experiments/o026qo_lift_depth.py`, claim 39).
*Setting:* `J` folded to level `m` with `p` antipodal pairs `(a, a′)` and `s` singles; `Δ_a = k_{a′} − k_a = m × odd`, `f_b = 2 − η_b²`; along `x = ζ_{2m}(1 + ε)` each
pair's partner ratio is `w_a = (1 + ε)^{Δ_a}`.
- `[P]` *First derivative for `s = 3`.* `G` vanishes identically on the antipodal locus (§116 iterated, `G₃ = 0`), so its derivative along the curve is
  `Σ_a Δ_a ∂G/∂w_a = Σ_a Δ_a·Π_{b≠a}(−f_b²)·D_a`, `D_a = (d/dw)G₅(z_a, −z_a w, singles)` at `w = 1`, and `i·x·B_J′(x)` at `ζ_{2m}` equals this sum (`[T]` exact on a
  nine-point set at `m = 32`, valuation 276).
- `[P]` *Parity criterion.* If the least valuation among the `p` terms is attained an odd number of times, the derivative is nonzero and `e_m = 1` exactly.
- `[T]` 13 folds with `s = 3` (the eleven-point set and 12 random seven- and nine-point sets at `m = 32`): the least term is unique on 7 (the derivative
  equals it) and doubled on 6 (the derivative lands 16 to 32 deeper but is nonzero); `e_m = 1` on all 13.
- `[T]` / `[C]` `v(D_a) = 2E₄ + m + 4` (`E₄` the chord energy of `z_a` and the three singles) on most random four-point data at `m = 16, 32, 64`, and 8, 16 or 32
  lower on the rest: no closed form yet.
- *Sketch, unchecked:* for `s = 1` the first and pure second derivatives vanish (breaking one pair leaves three singles); the mixed second derivative
  `Σ_{a≠a′}Δ_aΔ_{a′}Π_{b≠a,a′}(−f_b²)D_{aa′}` survives, and the same parity criterion over pairs of pairs would give `e_m = 2`.
- `[D]` *Conditional consequence:* if tied terms never cancel completely, the 2-power cyclotomic part of `B_J` at levels without coincident points is
  exactly `Π_{folds with s ≤ 3}(xᵐ + 1)^{(5−s)/2}`, and CORE2 is precisely that the cofactor `Q` has no further factor `xᵐ + 1` at an admissible level.
- `[C]` *Open:* the tied case for `s = 3`; the `s = 1` computation; a closed form for `v(D_a)`. The prize is not proved.

**The five-point derivative lemma and the `s = 3` parity criterion in energies `[T]` / `[P]` / `[C]`** (harness `experiments/o026qo_lift_depth.py`, claim 40).
- `[T]` *Lemma.* For a point `z_a` and three singles at level `m` (distinct classes mod `m`), `D_a = (d/dw)G₅(z_a, −z_a w, s₁, s₂, s₃)` at `w = 1` has
  `v(D_a) = m + 20 + E_ss + 2E_as`, `E_ss` the chord energy among the singles and `E_as = Σ_s 2^{v₂(k_s − k_a)}` (exact on 45 random cases at `m = 16, 32, 64`; 8
  in the harness): the five-point value of `{z_a, −z_a, singles}` with the pair chord removed, the partner sharing `z_a`'s chords. The earlier fit
  `2E₄ + m + 4` differs by `16 − E_ss`, which is all the "exceptions" were.
- `[P]` (sketch) For `w = ζ^d`, `d ≡ 0 mod 4`, `v₂(d) = t` above every `v₂(k_s − k_a)`, the five-point lemma gives `v(G₅(w)) = m + 20 + E_ss + 2E_as + 2^t` and
  `v(w − 1) = 2^t`; since `G₅ = Σ_{j≥1} h_j(w − 1)^j` (`h₀ = 0`, §116), this is `v(h₁)` once the linear term dominates there (the dominance step is not proved).
- `[P]`, given the lemma: each pair term of claim 39 has valuation `v(Δ_a) + 8(p − 1) + m + 20 + E_ss + 2E_as(a)`, so **if the least `E_as(a)` over the
  antipodal pairs is attained an odd number of times, `e_m = 1` exactly** (predicted 292, 300, 276 match on the nine-point example).
- `[C]` In the 6 doubled cases two pairs tie in `E_as` and the tie is split at the next order (16 to 32 deeper), which nothing here controls; with the
  `s = 1` second derivative this is the remaining gap for the exact multiplicities. The prize is not proved.

**Kink clusters on the fold tree `[P]` / `[T]` / `[X]`** (harness `experiments/o026qo_lift_depth.py`, claim 42). *Fold tree:* the 2-adic tree of discs around 1
(the Berkovich line); the level-`n` circle is a vertex, the fold moves along the ray (depth `d ↦ min(2d, d + n)`), all primitive `2n`-th roots leave that vertex in
the single direction "1" (`(ζ^a − 1)/(ζ − 1) ≡ a ≡ 1`), and at a two-point kink the segment's residue polynomial is `X^{j₂}(1 + X)ⁿ`, so the cluster leaves in the
same direction.
- `[P]` *The cluster is one Galois orbit.* A segment of slope `−1/n` and length `n` has residual polynomial of degree 1, so the cluster factor is irreducible over
  `Q₂` and totally ramified of degree `n`, like `Φ_{2n}(1 + T)`; an accident is their equality.
- `[P]` *Recentring.* The Newton polygon of the Hasse derivatives `H_j = Σ_e C(e, j)b_eζ^{e−j}` of `x^D B_J` at `x = ζ` reads off the distances `v(β − ζ)` of the roots
  (slopes are distances in ticks, lengths multiplicities). The Galois tree seen from `ζ`: the other primitive roots at 2, 4, 8, …, `n` ticks with
  multiplicities `n/2, n/4, …, 1`.
- `[T]` (eleven points, `n = 64`) lift 0 (doubly cancelling): 32 cluster roots at 2 ticks, 32 at 13/4 (closeness 104); lift 172 (doubly cancelling): 64 at
  13/8 (closeness 40); lift 4 (covered): 64 at 11/8 (closeness 24); plus 124 roots at 1 tick from the cyclotomic factors of claim 36.
- `[P]` *Closeness is a sum of distances:* closeness `= Σ_{cluster roots}(distance − 1)` ticks (104 = 32·1 + 32·9/4; 40 = 64·5/8; 24 = 64·3/8).
- `[X]` "Doubly cancelling = the trees agree through the second branching": lift 172 is doubly cancelling and its cluster never reaches the first branching.
  `[P]` The fractional distances put those roots outside `Q₂(ζ_{2n})` (by Krasner a root within one turn of `ζ` would generate `Q₂(ζ_{2n})`).
- `[P]` `B_J(1/x) = −B_J(x)` (`G` is real), so `B_J/2 mod 2 ∈ F₂[u]`, `u = x + 1/x`, and `λ = 2·ord_u` is even (196, 188, 180).
- *Open:* a structural reason why the cluster's tree must leave the Galois tree at finite depth. The prize is not proved.

**The squeeze in `u`-orders: alignment is the parity of `ord_u σ₅` `[P]` / `[T]` / `[X]` / `[C]`** (harness `experiments/o026qo_lift_depth.py`, claim 43). Here
`T = x − 1`, `u = x + 1/x = T²/(1 + T)`.
- `[P]` `ord_T S = 20 + 2·ord_T σ₅ = 20 + 4·ord_u σ₅`, so `d(J) = ord_T D(Q) − 2·ord_T σ₅` and **`d ≥ 0 ⟺ ord_u D(Q) ≥ 2·ord_u σ₅`**. `[T]` `d` matches the frozen
  orientation term (seven and eleven points 36 = 80 − 44; nine points 0; ten random sets 0).
- `[T]` `D(Q) = R²` in `F₂[[T]]` on all 13 sets, so the squeeze reads `ord R ≥ ord σ₅`; aligned sets have `R ≡ σ₅` at the leading digit, the misaligned named sets
  `R` 18 deeper (`ord σ₅ = 66, 54`, `ord R = 84, 72`).
- `[P]` *The alignment law is the parity of `ord_u σ₅`.* With no carry, skeleton `= 2·ord_T σ₅ − E_min`, `E_min ≡ 0 mod 8` (in a five-point committee with `a` even
  and `5 − a` odd class indices the chords of energy exactly 4 number `a(5 − a) ∈ {0, 4, 6}`, all others `≡ 0 mod 8`); so skeleton `≡ 4 mod 8` `⟺ ord_T σ₅ ≡ 2 mod 4`
  `⟺ ord_u σ₅` odd `⟺` (Tw-formal) is sharp (claim 41). The §113 alignment law reads: `d = 0` exactly when `ord_u σ₅` is even (`[T]` `d > 0` exactly when
  `ord σ₅ ≡ 2 mod 4` on the data).
- `[X]` / `[D]` *The (Tw-formal) template does not transfer:* every element of `F₂[[u²]]` is a `u`-derivative, so "`D(Q) = dF/du`" is empty; `R` is not a unit multiple of
  `σ₅ + xσ₅′` (on the misaligned sets that itself cancels at leading order and `R` lies 4 and 12 deeper). *Open:* the squeeze. The prize is not proved.

**Why `D(Q)` is a square, and its root `[P]` / `[T]` / `[C]`** (harness `experiments/o026qo_lift_depth.py`, claim 44). Over `F₂`, `η_k = x^k + x^{−k}`, `y_k = Box_k`,
`Q(η) = (e₃ε + e₂)(e₁ε + 1)`, `B_J/2 = e_N²·D(Q)`, `D = Σ_j x^{−k_j}∂/∂η_j`.
- `[P]` `η_k = u·y_k²` with `u = x + 1/x = (x + 1)²/x` (since `Box_k²(x + 1)² = x^{1−k}(x^k + 1)²`). `Q` is homogeneous of degree 2, so `∂_jQ` is homogeneous of degree 1 and by
  Frobenius `(∂_jQ)(u·y²) = u·((∂_jQ)(y))²`. Hence `D(Q) = Σ_j u·x^{−k_j}(∂_jQ(y))²`, each summand a square (`u·x^{−k} = ((x + 1)x^{−(k+1)/2})²` for `k` odd), so
  **`D(Q) = R²` with `R = (x + 1)·Σ_j x^{−(k_j+1)/2}(∂_jQ)(y)`** exactly: the conjugate-root field of o026qp claim 36 applied to `Q` at the Box points.
- `[T]` `R² = D(Q)` through 700 bits on 13 sets, and **`R = (x + 1)²·Q(y)′`** exactly through 200 bits: the conjugate-root field acts on `Q(y)` as the curve derivative,
  as on `σ₅` in claim 41 (consistently, the translation field kills `Q(y)` on all 13 and the Euler field kills it by degree).
- *The squeeze, restated:* **`ord_T Q(y)′ ≥ ord_T σ₅ − 2`**, `Q(y)` palindromic (in `F₂((u))`); equality on all 11 aligned sets, `Q(y)′` 18 deeper on the two misaligned
  named sets.
- `[C]` `Q(y)` is not a committee sum and `R/σ₅` varies; the parity fact gives only `ord Q(y)′ ≥ ord Q(y)`, and `ord Q(y)` (16–56) sits far below `ord σ₅` (32–72). What
  remains is to relate `Q(y)′` to `σ₅`: the squeeze in its sharpest current form. The prize is not proved.

**`Q(y)′` against `σ₅`: the squeeze is (Γ) for the Wronskian quotient `[T]` / `[X]` / `[D]`** (harness `experiments/o026qo_lift_depth.py`, claim 45). Over `GF(2^31)` with
independent `ξ_k` and Box points `y_k = c(ξ_k + 1/ξ_k)`, `D_conj = Σ_k ξ_k^{−1}∂/∂y_k`, `R = (x + 1)x^{−1/2}D_conj Q` (claim 44).
- `[T]` *`R` carries geometric chords, not Box chords.* Both `ξ_a = ξ_b` and `ξ_a = 1/ξ_b` give `y_a = y_b` and kill `σ₅` at `N = 5`; `D_conj(KF)` vanishes on the geometric
  diagonal (8 of 8 random points) but not on the reflected branch (0 of 8): it carries `ξ_a + ξ_b`, not `y_a + y_b = c(ξ_a + ξ_b)(1 + 1/(ξ_aξ_b))`.
- `[X]` No fixed factor relates `R` to `σ₅` (the ratio varies, claims 43–44), and `R` is not a multiple of the geometric committee sum (the ratio changes under
  `ξ₀ → 1/ξ₀`, 0 of 8 invariant at `N = 5, 7, 9`).
- `[D]` *Reading.* `ord R ≥ ord σ₅` compares a geometric-side object with the Box-side `σ₅`; they differ by the chord twist `1 + 1/(ξ_aξ_b)`, the direction twist of
  o026qm. That is the shape of (Γ) of §27.5g (geometric order `≥` Box order, equality iff no odd-led direction is used), proved only in the one-lone-point model
  under (H1). The data fit: aligned sets (`ord_u σ₅` even) give equality, misaligned ones a strictly deeper `R` (claim 43). So the squeeze `d(J) ≥ 0` is (Γ) for
  the Wronskian quotient `Q`. The prize is not proved.

**Removing the reflected chords `[P]` / `[T]` / `[X]`** (harness `experiments/o026qo_lift_depth.py`, claim 46).
- `[P]` With `s = x^{1/2} = 1 + t` (`T = x − 1 = t²`) and `ξ_k = s^k`, each Box chord is `y_a + y_b = c(ξ_a + ξ_b)(1 + 1/(ξ_aξ_b))`, `c = s/(s² + 1)`, so
  `a_B = c^{10}V_ξ(B)·Π_{a<b∈B}(1 + s^{−(k_a+k_b)})`: the Box committee sum is the geometric committee sum `Σ_B V_ξ(B)` reweighted by reflected-chord products, each
  committee keeping its order (`ord_t c = −2`, `ord_t(1 + s^{−(k_a+k_b)}) = 2` since `k_a + k_b ≡ 2 mod 4`).
- `[T]` (orders in `t`, the 13 sets of claims 43–45) the 11 aligned sets have `ord σ₅^Box = ord σ₅^geo = ord R`; misaligned seven points 132 / 136 / 168, eleven points
  108 / 112 / 144: the geometric sum is 4 deeper (the odd-led extra of (Γ): the reflected chords kill the deciding pair once), `R` 36 deeper than the Box sum.
- `[X]` `R = Σ_B a_B Π(1 + 1/(ξ_aξ_b))^{−1}·w_B` with `w_B = 1` fails (`R` is 32 deeper than the geometric sum on the misaligned sets); no explicit per-committee weight
  found. So the squeeze is (Γ) for the Wronskian quotient `Q`, not the weaker (Γ) of the plain geometric committee sum; 32 of its 36 are unexplained by the
  reflected chords. The prize is not proved.

**R1 sharpened: a kink accident needs Kummer closeness exactly `3n/2` `[P]` / `[T]` / `[X]` / `[C]`** (harness `experiments/o026qo_lift_depth.py`, claims 47–52).

- *Picture.* The half turn is an Eisenstein phenomenon.
  - The palindromic minimal polynomial of `u₀ = ζ + ζ⁻¹ − 2` agrees with `ϖ^{n/2} = −2` to depth `3n/2`, while `Tⁿ + 2` agrees with
    `xⁿ + 1` only mod 2.
  - Comparing the certificate with its fold `F(ϖ)` therefore decides every kink up to `3n/2`. A kink can be an accident only when the
    Kummer closeness sits exactly on that boundary.
  - Perfect half-turn matchings do occur at seed births (eleven points). So R1 is not "matching impossible": it is a statement about the
    second-order term at that boundary.
- `[X]` (47) *R1 as first stated.* Eleven points at level 64 is a seed birth (`G = 0` at 32, `x^{32} + 1 | B_J`). Lifts 0, 172 and 444
  have every offset `≤ n/2` of even count, with closeness 104, 40 and 48. So the half-turn matching *is* perfect at a seed birth, at the first
  fold.
- `[P]` (48) *Palindromic Eisenstein lemma.* `ψ_n(u) = D_{n/2}(u + 2)`, the minimal polynomial of `u₀`, has:
  - `4 | a_k` for every middle coefficient;
  - `8 | a_k` for `k < n/4`;
  - `a_{n/4} ≡ 4 mod 8`.
  - The proof is induction on `ψ_{2n}(u) = ψ_n(u² + 4u)`. Hence `u₀^{n/2} = −2w₀` with `v(w₀ − 1) = 3n/2` exactly; equivalently
    `(x − 1)ⁿ + 2x^{n/2} ≡ xⁿ + 1 mod 4`.
- `[P]` (49) *Kummer comparison.* With `B_J = (x − 1/x)F(u)` and `ϖ^{n/2} = −2`:
  - `F(u₀) = Φ(F(ϖ)) + E`, with `v(E) ≥ N_min + 3n/2` and equality at every two-point kink. Here `F(ϖ)` is the explicit fold
    `ρ_r = Σ_t(−2)^t f_{r+tn/2}`.
  - Closeness `= κ` (the Kummer closeness) whenever `κ < 3n/2`. At a kink, closeness `= 3n/2` when `κ > 3n/2`, and `> 3n/2` exactly when
    `κ = 3n/2`. **So an accident at a kink needs `κ = 3n/2` exactly.**
  - Second order: `F(u₀) = Φ(F(ϖ) + W·F₁(ϖ)) + O(N_min + 3n)`.
  - The half-turn lemma (claim 34) is the same comparison against `Tⁿ + 2`, whose error sits at `n/2`.
  - `[T]` On the eleven-point class set (all 2048 words), there are 256 kinks, with closeness `16 + 8j` on `2^{7−j}` words and 104 on 2
    words. Closeness `= κ` everywhere except the top pair (`κ = 96 = 3n/2`, second order 104).
- `[X]` (50) *Routes via `(x^m + 1)²` and Galois.* Over `F₂`, `(x^m + 1)² = (x + 1)^{2m}` and `ord_u = λ/2`, so these routes see only `λ`,
  while the four words of (47) share `λ` and differ in outcome. Order-2 Galois elements preserve every count.
- `[T]` (51) *Census from the horizon* (Theorem A asserted on every non-kink word).
  - Seven points at `n = 32`, all class sets: 8 class sets, 1,024 words, no kinks.
  - Seven points at `n = 64`, every seed birth: 645,120 words, 512 kinks. All lie on the Galois orbit of `{1,5,9,17,33,37,49}`, with
    closeness 16, 24, 32 `= κ`; none is doubly cancelling and there is no zero.
  - Nine points at `n = 64` (`p = 4, s = 1` and `p = 3, s = 3`): 2,580,480 words, no kinks.
  - The first doubly cancelling kinks on record are therefore at eleven points. Their kink words form an affine subspace of codimension 3,
    and closeness is an affine flag inside it.
- `[P]` (52) *The tournament's leaves across levels.*
  - `B mod (xⁿ+1) = fold(B mod (x²ⁿ+1)) + 2·fold(B div (x²ⁿ+1))`, and `(xⁿ+1, x²ⁿ+1) = (xⁿ+1, 2)`. So leaves at `n` and `2n` share exactly
    one binary digit (claim 33's octave digit). There is no leaf recursion across the window.
  - With `x^D B_J = d + (xⁿ+1)q`: at a kink, closeness `= v(G) − n − Gauss(q)`. Kinks belong to the quotient `q`, not to the leaves.
  - At `e = 1` seeds (`B_J = (x^{n/2}+1)Q`), the minimal-leaf set is half-turn symmetric iff `τ_Q < n/2`: exactly the doubly cancelling
    words, where every diameter difference of `Q` is `≡ 0 mod 16`.
- `[C]` *R1, sharpened.* At a two-point kink of a seed birth, either `κ ≠ 3n/2`, or the second-order value is below `N_min + 3n`. The
  eleven-point top pair has `κ = 3n/2` and second order 104.
  - Most promising handle: at `e = 1` seeds use `Q = B_J/(x^{n/2}+1)`. Its value at the exact zero is `B_J′(ζ_n)`, which the five-point
    derivative lemma (claims 39–40) controls when the least `E_as` is attained an odd number of times.
  - The prize is not proved.

**R1: the derivative at the exact zero is blind to lifts, and kinks need even attainment `[T]` / `[X]` / `[C]`** (harness `experiments/o026qo_lift_depth.py`, claim 53).
- `[X]` *The derivative handle.*
  - At an `e = 1` seed birth, `Q(ζ_n) = B_J′(ζ_n)/((n/2)ζ_n^{n/2−1})`. That value is lift-blind: `v(xB_J′(ζ_64)) = 316` on eleven-point kink
    words of closeness 16, 24, 40, 64 and 104 alike, because `k → k + n` fixes `x^k` at `ζ_n`.
  - The closeness, including its second-order term at `κ = 3n/2`, depends on the lift word. So it cannot be expressed through `B_J′(ζ_n)` or
    the `E_as` data.
  - "`κ = 3n/2` ⇒ odd attainment" fails on its only instance: on the named eleven-point orbit the least `E_as` (16) is attained twice.
- `[T]` *Level-64 census of Galois-orbit representatives* (kink data identical across each orbit in every case checked).
  - Eleven points: 161 seed orbits, 4 kink orbits (all `p = 4`, `s = 3`, `e = 1`). The only `κ = 3n/2` case is the named orbit's top pair,
    whose second-order value 104 is below `N_min + 3n`.
  - Thirteen points: 35 orbits, 1 kink orbit (`e = 2`), with closeness 8–56, always equal to `κ`.
  - All `e = 2` kinks are decided at first Kummer order.
- `[T]` *Attainment dichotomy* (420 `s = 3` seed orbits at 64).
  - The 240 orbits where the least `E_as` is attained an odd number of times (176 nine-point, 64 eleven-point) have **no** kink.
  - All 4 kink orbits have even attainment.
- `[C]` **(DK)** At an `s = 3` seed birth where the least `E_as` is attained an odd number of times, level `n` is not a kink. Hence `G ≠ 0` on
  every lift word, by Theorem A.
  - R1 then lives only on even-attainment orbits, with two tiers: whether a kink exists (class-set level, odd versus even attainment), and
    how deep it goes (the lift-word level: `κ`, then second order, an affine flag of lift bits).
  - The prize is not proved.

**(DK) reduced: a kink is a root count, the derivative lemma a value, and a root-sum identity links them `[P]` / `[T]` / `[C]`** (harness `experiments/o026qo_lift_depth.py`, claim 54).
- *Picture.* At an `e = 1` seed birth, `B_J = (x^{n/2} + 1)Q`. The kink at level `n` and the derivative at level `n/2` are the roots of `Q` seen
  from two circles:
  - a kink is `n` roots on the circle `v(T) = 1/n`;
  - the derivative lemma gives `Q`'s value at the single point `ζ_n` on the circle `v(T) = 2/n`.
  Roots inside the larger circle lower that value (a deficit), and roots on it crowding `ζ_n` raise it (a surplus).
- `[P]` (54a) *Fold-down freeze.* If `Q` has no root with `0 < v(β) < 2/n`, then level `n` is not a kink and `v(G) = n + λ_B`. Conversely, a
  kink puts `n` roots of `Q` at `v = 1/n`.
- `[P]` (54b) *Root-sum identity.*
  - In level-`n/2` ticks, `v(Q(ζ_n)) = λ_B − Def + Sur`.
  - `Def = Σ_{v(β)<2/n} (n/2)(2/n − v(β))` and `Sur = Σ_{v(β)=2/n} (n/2)(v(ζ_n − 1 − β) − 2/n)`.
  - A kink contributes `Def = n/2` exactly.
- *Consequence.* Under odd attainment the derivative lemma gives `v(Q(ζ_n)) = D* = n/2 + 20 + 8(p−1) + E_ss + 2E_as(min)`, so
  `Def = (λ_B − D*) + Sur`. Hence **(DK) ⟸ (λ′) `λ_B ≤ D*` and (NR) `Sur < n/2`**:
  - (λ′) is a characteristic-2 statement, the char-2 shadow of the derivative lemma for the Wronskian (claim 27);
  - (NR) says there are no further roots crowding the exact zeros within a full turn.
- `[X]` "Odd attainment pins a vertex" as stated: the value cannot see a root cluster, since a deficit of `n/2` could be repaid by surplus.
  Nine points `{1,5,9,13,17,25,37,41,45}` (even attainment) show `Sur = 24` with no kink.
- `[T]` On every odd-attainment orbit at level 64 (176 nine-point and 64 eleven-point orbits, two lift words each):
  - `Def = Sur = 0` and `v(Q(ζ_n)) = D* = λ_B`;
  - in closed form, `v(G) = 3n/2 + 20 + 8(p−1) + E_ss + 2E_as(min)` (116, 124 and 132 at 64);
  - on the eleven-point kink words, `Def = n/2` and `Sur = 0`.
- `[C]` (λ′) and (NR). The prize is not proved.

**(λ′), the characteristic-2 derivative lemma: a Pauli count over broken pairs `[P]` / `[T]` / `[X]`** (harness `experiments/o026qo_lift_depth.py`, claim 55).
- *Picture.* In characteristic 2, "antipodal" and "coincident" are the same thing (`−X = X`). So the certificate at an `s = 3` seed birth is
  a sum over which quarter-turn pairs are broken:
  - no broken pair gives 0;
  - one broken pair `a` gives an explicit five-point term of order `D*(a)`;
  - two or more broken pairs cost at least a further `n/2` each.

  The leading term is the number of minimal pairs mod 2: Pauli again.
- `[P]` (55a) *Coincidence factorisation.* `W(y_b′ = y_b) = η_b⁴W_{N−2}`, so `W^∅ = 0`, and
  `W^{a} = Π_{b≠a}η_b⁴·Vand(y_{S_a})R5(S_a)`, with `S_a = {a, a′, s₁, s₂, s₃}`, has order exactly
  `D*(a) = n/2 + 20 + 8(p−1) + E_ss + 2E_as(a)`.
- `[P]` (55b) *Möbius inversion over the pairs.* `W = Σ_Ac_A` with `c_{a} = W^{a}`, and `ord c_A ≥ |A|n/2 + 8(p − |A|)`.
- `[P]` (55c) *Pauli count.* Given (M2), that `ord c_A > D*_min` for every `|A| ≥ 2`: odd attainment gives `λ_B = D*_min`, and even attainment
  gives `λ_B > D*_min`. (M2) follows from (55b) when `n/2 > 28 + E_ss + 2E_as(min)`, so **(λ′) is `[P]` in that regime**.
- `[T]` At `n = 64` that regime does not apply, but (M2) holds on all 240 odd-attainment orbits, with margin `≥ 16`, and `λ_B = D*_min` on all
  of them.
- `[X]` / `[D]` (NR) cannot be reached by a characteristic-2 count: the surplus is a mod-8 condition. So **(DK) ⟸ (M2) at the birth
  level + (NR) + the five-point derivative lemma** (claim 40, `[T]`). The prize is not proved.

**Fold-time for R1: (NR) runs backwards — it is R1 for the quotient one fold earlier `[P]` / `[T]` / `[X]` / `[C]`** (harness `experiments/o026qo_lift_depth.py`, claim 56).
- `[P]` (a) *Root-level gluing.* For a root `β` of `Q` with `t = v₂(β^{n/2} + 1)`, the identity `β^n + 1 = (β^{n/2}+1)² − 2β^{n/2}` gives:
  - `v₂(β^n+1) = 2t` if `t < 1/2`;
  - `v₂(β^n+1) = 1` (the carry alone) if `t > 1/2`;
  - `v₂(β^n+1) ≥ 1` if `t = 1/2`.
  
  Both levels' values are root sums of these quantities. Kink roots sit exactly at the tie `t = 1/2`, and surplus roots (`t > 1`) reach level
  `n` only through the carry digit.
- `[X]` So a surplus at level `n/2` is invisible one fold later, and (NR) does not follow forwards in fold-time.
  - Witnesses (even attainment): nine points `{1,5,9,13,21,33,41,53,61}` (surplus 64), and the named eleven-point class set on some lift
    words (surplus 48).
  - Both are frozen at level `n` (`v(G) = n + λ_B`).
- `[P]` (b) *Backwards.* By claim 54(b), `Gauss_{n/2}(Q) = λ_B − Def`. So `Sur = v(Q(ζ_n)) − Gauss_{n/2}(Q)` is `Q`'s own closeness at level
  `n/2`: **(NR) is R1 for `Q` one fold back.** The induction runs backwards in fold-time.
- `[T]` (EX) In 840 words, `Def` and `Sur` are never both positive. With `Def = Sur` (claims 54–55 and the derivative lemma), (EX) forces
  `Def = Sur = 0`, which is (DK).
- `[P]` (c) All `D*(a)` of one configuration agree mod 8, so any strict margin in (M2) is at least 8.
- `[T]` (d) *Decoupling of broken pairs* (240 odd-attainment orbits).
  - `|A| = 2`: `ord c_ab − max(D*(a), D*(b))` is in `{0, 8, 16, 24}` when the two `D*` differ, and in `{24, 48, 56, 64}` when they are equal.
  - `|A| = 3`: the margin is at least 48. `|A| = 4`: at least 136.
- `[C]` (M2″) `ord c_ab ≥ max(D*(a), D*(b))`, strictly when the two are equal. With (c) it gives (M2) at every level with margin `≥ 8`.
  **(DK) ⟸ (M2″) + (EX) + the five-point derivative lemma**, or with (EX) replaced by backward R1 for `Q`. The prize is not proved.

**R1 as an induction from infinity: one vertex tie per configuration, one lemma (F) `[P]` / `[T]` / `[X]` / `[C]`** (harness `experiments/o026qo_lift_depth.py`, claim 57).
- `[P]` (a) *Root sums at every exact zero.* With `B_J = Π_{m′≥m}(x^{m′}+1)^{e_{m′}}Q_m`,
  `v_m(Q_m(ζ_{2m})) = λ_B − Σ_{m′≥m}m′e_{m′} + m − Def_m + Sur_m`. A kink at level `n > m` contributes exactly `n − m` to `Def_m`.
- `[P]` (b) *One vertex tie per configuration.* A tie at the final vertex `(λ, 1)` at level `n` means the final Newton segment has slope
  `−1/n`. So for fixed exponents `J` at most one level ties at the final vertex. Every other level is one of:
  - decided by Theorem A;
  - decided by the freeze;
  - a tie only between points of height `≥ 2` (lower cyclotomic clusters).
- `[T]` Eleven points, three lift words, levels 32/16/8. On kink words `Def = 32/48/56` (exactly `n − m`) and `Sur = 0`. On the non-kink word
  the 32 surplus roots at level 32 reappear as deficit one fold back, and its final segment sits at the exact zero 32.
- `[X]` *Downward closure.* `Q` is not a certificate of a derived configuration, and the `e = 1` seed structure does not recur (the folds
  below are coincidence folds). There is no size base downward: `λ(Q_m)` drops only by `m·e_m`.
- `[C]` *The induction from infinity, for fixed `J`:*
  - `G ≠ 0` above `λ`, by the freeze;
  - `G ≠ 0` at every level without a vertex tie, by Theorem A and (b);
  - at the single vertex-tie level, when the fold below is an `e = 1` odd-attainment seed, `G ≠ 0` rests on one lemma: **(F)** the final
    Newton segment of `Q = B_J/(x^{n/2}+1)` is steeper than `−2/n`. Claims 54–56 reduce (F) to (M2″), (NR) and the five-point derivative
    lemma.
  
  Not covered: vertex ties over even-attainment, `e = 2` or coincidence folds, and the interior ties at exact zeros. The prize is not proved.

**Lemma (F) as a Pauli count on the Newton polygon: poles of one fold glued to holes of the next `[P]` / `[T]` / `[C]`** (harness `experiments/o026qo_lift_depth.py`, claim 58).
- *Picture.* A kink at level `n` (roots of `Q` at `v = 1/n`, the "poles") and a surplus at level `n/2` (roots crowding the exact zeros on
  `v = 2/n`, the "holes") are the same roots seen from two adjacent folds. The Gauss valuation of the circle `v(T) = 2/n` is multiplicative
  and ultrametric, so it cannot hide cancellation the way a single value can. (F) says that under odd attainment all of `Q`'s mass on that
  circle sits at the single final vertex `(λ_Q, 1)`, so nothing has moved to either side.
- `[P]` (a) *Integer Möbius inversion around the antipodal locus* (claim 37 over `Z`).
  - `W^∅ = 0` and `W^{a} = Π_{b≠a}(2 − η_b²)²·B₅(S_a)`.
  - `c_A = Σ_{B⊆A}(−1)^{|A−B|}W^B` is divisible by `(x^{n/2}+1)^{|A|}`.
  - Hence `Q = Σ_aΠ_{b≠a}(2 − η_b²)²Q₅(S_a) + Σ_{|A|≥2}(x^{n/2}+1)^{|A|−1}M_A`.
- `[P]` (c) *Pauli count.* Assume:
  - **(F₅):** `Q₅(S_a)` has Gauss value `n/2 + 20 + E_ss + 2E_as(a)`, attained only at its final vertex;
  - **(M2-G):** every `|A| ≥ 2` term has Gauss value `> D*_min`.
  
  Then the minimal terms share one monomial residual with coefficient 1. Odd attainment gives (F), and (λ′) is its height-1 shadow; even
  attainment cancels.
- `[P]` (d) *Late fold-time.* By content 2, (F₅) holds whenever `n/2 > 20 + E_ss + 2E_as(a)`, and (M2-G) whenever `n/2 > 28 + E_ss + 2E_as(min)`.
  So **(F) is proved outright in that regime**, with no evaluation at a point, i.e. without the five-point derivative lemma or (NR).
- `[T]` At the birth level 64:
  - (F₅) holds on all 4,480 five-point one-pair words (140 Galois orbits × 32 lift words);
  - (M2-G) holds on all 240 odd-attainment orbits, with margin `≥ 16`;
  - `Q`'s support is exactly `(λ_Q, 1)` on all of them.
- `[C]` R1 at the vertex-tie level of every `e = 1` odd-attainment seed now rests on (F₅) and (M2-G) at the birth level. The smallest
  instance of (M2-G) is `Gauss_{n/2}(c_ab/(x^{n/2}+1)) > D*_min`. The prize is not proved.

**R1's birth-level inputs come down to one five-point statement `[P]` / `[T]` / `[D]` / `[C]`** (harness `experiments/o026qo_lift_depth.py`, claim 59).
- `[P]` (a) *Pair-break expansion.*
  - Over `Z`, `B₅` vanishes on the antipodal locus (claim 37), so `B₅ = (X_{a′} + X_a)·K`.
  - On the circle `v(T) = 2/n`, with `ε = X_{a′} + X_a` (Gauss value `n/2`), `K = Σ_{r≥1}ε^{r−1}H_r`, where `H_r` is the `r`-th Hasse derivative in
    `X_{a′}` on the antipodal locus.
  - Mod 2, `H₁/2 = R5·Π_{chords≠pair}`, of order `λ_K = 20 + E_ss + 2E_as`. Every `H_r` has content at least 2.
  - So (F₅) holds whenever `λ_K < n/2`. In general it follows from two conditions:
    - `H₁` is supported only at its height-1 vertex;
    - `Gauss(H_r) > λ_K − (r−2)n/2` for every `r ≥ 2`, i.e. each higher Hasse term costs a full turn and the chord energy must beat it.
- `[T]` (b) At the levels tested the birth level is never in the easy regime (`λ_K > n/2` throughout). (F₅) holds with no exception on:
  - every orbit at 32 (4 orbits × 32 words);
  - all 4,480 words at 64;
  - 8,000 sampled words at 128.
- `[T]` (c) *Gauss-level decoupling* on all 240 odd-attainment orbits.
  - `|A| = 2`: the Gauss value minus `max D*(a)` is in `{0, 8, 16, 24}`, or in `{24, 48, 56}` on ties.
  - `|A| ≥ 3`: at least 48.
  - `[C]` (M2-G″) the Gauss value is `≥ max_{a∈A}D*(a)`, strictly on ties.
- `[D]` (d) There is no recursion in `|A|`. `M_ab` is the mixed Hasse coefficient of the seven-point certificate on its doubly antipodal locus,
  not a smaller certificate. Peeling one pair leads back to the same higher-Hasse condition as (F₅).
- `[C]` **The single remaining R1 statement.** On the antipodal locus, `B₅`'s first Hasse derivative is supported at its height-1 vertex, and
  `Gauss(H_r) > λ_K − (r−2)n/2` for every `r ≥ 2`.
  - A proof needs a two-digit chord structure of the five-point certificate over `Z`.
  - `B₅` does not vanish on the diagonals over `Z`, so `Vand·R5` exists only mod 2.
  - The prize is not proved.

**The five-point statement, first half: the antipodal derivative factors, and the −2 glue kills the antipodal value `[P]` / `[T]` / `[C]`** (harness `experiments/o026qo_lift_depth.py`, claim 60).
- `[P]` (a) *The Pell steps commute, and the glue.*
  - Each Pell step is `N − η` with `N² = 2`, so `Π_j(√2 − η_j) = P(√2)`, and a pair enters only through `σ = η_a + η_b` and `σ′ = η′_a + η′_b`.
    Hence `G₅` has degree `≤ 2` in each of `σ` and `σ′`.
  - On the antipodal locus, `G₅ = (2 − η_a²)(2 − ν²)·[G₃ + (4 − η_a² − ν²)q₁p₁]`. This vanishes because `G₃ = 0` and
    **`η² + ν² = (x + 1/x)² − (x − 1/x)² = 4`**, the glue `2cos 2θ = (2cos θ)² − 2` written as a vanishing identity.
- `[P]` (b) *Exact factorisation of the antipodal derivative* (computer algebra over `Z`; re-checked on six specialisations):
  **`H₁ = 2·Π_{i<j}(X_i + X_j)·Π_s(X_s² − X_a²)·(X_a⁴ + 1)·Ψ/(monomial)`**.
  - `Ψ` is a 50-term integer polynomial.
  - Mod 2, `H₁/2 = R5·Π_{chords≠pair}` and `ord Ψ = 16`.
- `[P]` (c) Every factor is supported at a single point of the circle `v(T) = 2/n` when `n ≥ 64`. So **`H₁` is vertex-supported with Gauss value
  `n/2 + λ_K` at every level `n ≥ 64`**: the first half of claim 59's statement.
- `[T]` *Second half.* On all 4,480 one-pair words at 64, the higher pair terms (`r = 2, 3, 4`) lie above the target, with margins 8–40. They do
  not factor into chords, and individual terms sit 32 below the target and cancel real side against imaginary side, through the glue
  `c₂ − c₁ = 2/(X_aX_b)`.
- `[C]` The higher pair terms stay above `n/2 + λ_K` at every level. With it, (F₅) holds at every `n ≥ 64`, and given (M2-G), claims 57–58 give (F).
  The prize is not proved.

**(F₅) proved at every level `n ≥ 64`: the five-point certificate is divisible by all ten chords `[P]` / `[T]` / `[D]`** (harness `experiments/o026qo_lift_depth.py`, claim 61).
- `[P]` (a) *Ten-chord divisibility.* `B₅` is symmetric and vanishes on every hyperplane `X_j = −X_i` (claim 37: there `G₅ = ±(2 − η_i²)²G₃`, and
  `G₃ = 0`). The ten chords are pairwise non-associate primes, so **`B₅ = Π_{i<j}(X_i + X_j)·2M₁/(X₀⋯X₄)⁸`**.
  - `M₁` is a primitive, symmetric integer polynomial with 452 terms (exact division over `Z`; content 2 by Gauss's lemma).
  - `M₁ ≡ R5` mod 2 up to a monomial, so `ord_{x=1}(M₁ mod 2) = 20`.
- `[P]` (b) *(F₅) at every `n ≥ 64`.* On the circle `v(T) = 2/n` every factor of `Q₅ = B₅/(x^{n/2}+1)` sits at a single point:
  - the pair quotient, a unit;
  - each non-pair chord at `(2^v, 0)`;
  - the factor 2 at `(0, 1)`;
  - `M₁` at `(20, 0)`, since `n/2 > 20`.
  
  So `Q₅` has Gauss value `n/2 + λ_K` at the single point `(λ_K, 1)`. This replaces the `ε`-expansion of claims 59–60: no higher Hasse
  analysis is needed. Re-checked on 5 one-pair seeds × 32 lift words at levels 64 and 128.
- `[T]` (c) At `n = 32`, `M₁`'s point is no longer the only minimum, so there (F₅) stays the computed statement of claim 59(b).
- `[D]` (e) Chord divisibility is special to five points: `(2 − η_i²)²G_{N−2}` vanishes only when `N − 2 = 3`. So (M2-G) does not follow the same
  way. **With (b) and claims 57–58, lemma (F) for every `e = 1` odd-attainment seed now depends only on (M2-G)** (claim 59(c), `[C]`).
  The prize is not proved.

**(62) (M2-G) is a cancellation, not a factorisation `[P]` / `[T]` / `[X]` / `[C]`** (harness `experiments/o026qo_lift_depth.py`, claim 62).
Notation: `m = n/2`, `tgt = D*_min − m = 28 + E_ss + 2·min E_as`, `K = c_ab/((x^{d_a} + 1)(x^{d_b} + 1))`. (M2-G) is `Gauss_m(K) > tgt`.
- `[P]` (a) *No factorisation.* On a single–single chord `X_t = −X_s`, both `W^{(a)}` and `W^{(b)}` vanish (claim 37 twice, `G₃ = 0`), so there
  `c_ab = ±(2 − η_s²)²·B₅(a, a′, b, b′, u)`, a two-pair five-point certificate. By claim 61 it is divisible by all ten chords; with the pair
  chords divided out it sits at a single point with Gauss `m + 28 + 4E_ab + 2E_au + 2E_bu`. Since that restriction is nonzero, `c_ab` is
  divisible by no single–single chord, and claim 61's route stops.
  - `[T]` Random-point tests over `F_p` find `c_ab` vanishing on no hypersurface `X_j = ±X_i^{±1}` or `±iX_i^{±1}` other than `ε_a = 0`,
    `ε_b = 0`. `H₁₁` vanishes on none of them.
- `[P]` (b) *Digit split.* `Gauss_m(K) = min_h(h·m + ord_h K)`. The `h = 1` condition is claim 55's (M2) for `|A| = 2` (mod 2, antipodal and
  coincident agree), and every `h ≥ 2` term is `≥ 2m`. **So (M2-G) ⟺ the char-2 (M2) whenever `tgt < 2m`.** With claims 55 and 58(d)
  (`[P]` for `tgt < m`), (M2-G) depends only on the char-2 (M2) in the window `m ≤ tgt < 2m`.
  - Every chord is `≥ 4`, so `tgt ≥ 64` and the window is empty at `n = 64`. At 128, 573 of 600 seeds fall in it; at 256, 24 of 150 do.
- `[P]` (c) *Leading Hasse term.* `c_ab = Σ ε_a^r ε_b^s H_rs` in `Z₂[[T]]`, and every `H_rs` has content 2. So `K = H₁₁ + R` with
  `Gauss(R) ≥ 2m`: the correction is pinned one turn above the content by the circle `v(T) = 2/n`. In the window, (M2-G) ⟺ `Gauss(H₁₁) > tgt`.
- `[T]` (d) *The glue.* `H₁₁` splits into four terms (`q₁₁p₀₀`, `q₀₀p₁₁`, `q₁₀p₀₁`, `q₀₁p₁₀`) by whether the real side `q` or the imaginary side
  `p` carries each derivative. On 150 seeds at 64 and 40 at 128, each real/imaginary pair has equal Gauss and agrees to depth `≥ m` beyond
  it (32–60 at 64, 64–100 at 128), so each pair gains at least a full turn. The lowest single term lies up to 20 (64) and 44 (128) below the
  target. `Gauss(H₁₁) = Gauss(K)` on every sample.
  - `[D]` Reading: `ν(X) = η(iX)`, the imaginary side of a point is the real side of its quarter turn. This is claim 60(d)'s `F₁₀/F₀₁` glue at
    second order.
- `[X]` (e) *Backward descent cannot give a lower bound.* `ζ_n` lies on the same circle, where `ε = 0`, so `K(ζ_n) = H₁₁` at the level-`n/2`
  configuration, and a value at a point bounds the Gauss valuation only from above. `[T]` `Sur(K) = 0` on 204 of 216 single-support words
  sampled at 64, and 8–48 on the 12 with two-point support.
- `[T]` (f) *Census* (all lift bits): (M2-G) and the char-2 (M2) hold on every seed. `n = 64`: 600 seeds, margin 16–56, first digit decides on
  530 (second digit on 70). `n = 128`: 600 seeds, margin `≥ 16`, first digit decides on 583. `n = 256`: 150 seeds, margin `≥ 32`.
- `[C]` *Open for `|A| = 2`:* the char-2 (M2) when `tgt ≥ m` (claim 55's open middle), and, when `tgt ≥ 2m` (all of `n = 64`), the digits
  above the first. The glue (d) controls them on the data but is not proved. A proof needs the pair congruence of (d) and a lower bound
  `tgt − m + 1` on each Pell-side term. `|A| ≥ 3` is untouched. Lemma (F) remains conditional on (M2-G). The prize is not proved.

**(63) The glue of 62(d) is the trace of the quarter turn `[P]` / `[T]` / `[X]`** (harness `experiments/o026qo_lift_depth.py`, claim 63).
- `[P]` (a) *Symmetries.* `ν(X) = i(X − 1/X) = η(iX)`: the imaginary root of a point is the real root of its quarter turn. So `G(X) = F(Q(X), Q(iX))`
  with `F` symmetric and `Q = (q₁, q₂)` built from the real roots.
  - For odd `N`, `Q(−Y) = −Q(Y)` (negating the roots gives `P̃(z) = −P(−z)`), hence `G(iX) = −G(X)`: `G` has total degree `≡ 2` mod 4. This is
    a formal proof of claim 29's `G = iζ²h(ζ⁴)`. Conjugating coefficients gives `Ḡ = −G`, so `G = iB` with `B` integral.
  - `Q₁₀`, `Q₀₁` are even and `Q₁₁` is odd.
- `[P]` (b) **The pairing.** With `σ: X → iX` at every point, `q₀₀p₁₁ = σ(q₁₁p₀₀)` and `q₀₁p₁₀ = σ(q₁₀p₀₁)`; all four are purely imaginary of
  even total degree. Put `ψ = Im(q₁₁p₀₀ + q₁₀p₀₁)`. Then **`H₁₁ = ψ + ψ^σ = 2π₀ψ`**: the class-2 parts cancel exactly, and on even-degree
  polynomials `1 + σ = 2π₀`, so the gain is exactly `v(2)`, one turn: `Gauss_m(H₁₁) = m + Gauss_m(π₀ψ)`.
  - Mod 2, since every `k_j ≡ 1` mod 4, `H₁₁/2 ≡ f₀(x)⁴`, so `ord(H₁₁/2 mod 2) ≡ 0` mod 4. Checked on three seeds (two at 64, one at 128).
- `[T]` (c) *Data* (40 seeds at 64, 40 at 128). `π₀ψ` is primitive. Relative to the single terms the gain is one turn plus
  `Gauss(π₀ψ) − Gauss(ψ) ∈ {4, 12, 28, 60}`, so the two degree classes never cancel each other. Each term has Gauss `≥ tgt − m + 12` at 64 and
  `≥ tgt − m + 20` at 128.
- `[P]` (d) *On a single chord.* On `X_t = −X_s`, `H₁₁ = ±(2 − η_s²)²·∂²B₅(a, a′, b, b′, u)`, and by claim 61 that mixed derivative is
  `2(X_a² − X_b²)²(X_u² − X_a²)(X_u² − X_b²)·M₁(X_a, −X_a, X_b, −X_b, X_u)` over a monomial, at a single point with Gauss
  `m + 20 + 4E_ab + 2E_au + 2E_bu`. Checked on two seeds.
- `[X]` (e) *Chord divisibility does not give the per-term bound.* `[T]` Over `F_p`, `q₁₀p₀₁` vanishes on no chord or quarter-turn hypersurface,
  and `q₁₁p₀₀` only on `X_s + X_t = 0` and `X_sX_t = 1`. Even with a per-term bound, the argument would need `Gauss(π₀ψ) ≥ Gauss(ψ)`, which
  holds on the data only.
- (f) *What remains of R1 for (F) at `e = 1` odd-attainment seed births.*
  - `[P]` In the window `m ≤ tgt < 2m`: (M2-G) ⟺ (M2) ⟺ **`D(J) := tgt − ord(H₁₁/2 mod 2) < n/2`**. `D(J)` is level-free: mod 2, `H₁₁`
    lives on the doubly coincident locus where only chord valuations enter. `[T]` `D ≤ 16` at 64 and `D ≤ 32` at 128 on the samples of (c).
  - `[C]` Open: (1) `D(J) < n/2` for `|A| = 2` in the window, a single statement in `F₂[x]` about one fourth power `f₀⁴`; (2) for `tgt ≥ 2m`,
    the digits of `K = H₁₁ + R` above the first (`n = 64` is covered by claim 58's exhaustive census; at 128 this regime held 27 of 600 seeds);
    (3) `|A| ≥ 3` at the Gauss level. Not yet addressed: even attainment, `e = 2` seeds, coincidence folds. The prize is not proved.

**(64) The char-2 interaction is a square over two cubes: (M2-G) for `|A| = 2` holds whenever `tgt < n` `[P]` / `[T]` / `[D]` / `[C]`** (harness `experiments/o026qo_lift_depth.py`, claim 64).
Notation: `Φ = H₁₁/2 mod 2`, `P_x = Π_s(y_x + y_s)` over the three singles, `E_min = min(E_as(a), E_as(b))`.
- `[P]` (a) *`Φ` formally.* `ψ mod 2` computed exactly over `Z[i]/2` in the five variables (dual numbers for the two derivatives); its class-0
  part has 800 terms. The harness recomputes it and matches the integer `H₁₁/2 mod 2` on one seed at 64 and one at 128.
- `[P]` (b) *Structure* (exact algebra over `F₂`, re-checked in the harness).
  - **`Φ = (1 + y_a)⁴(1 + y_b)⁴W²`**: the fourth powers divide `Φ` and the cofactor has only even exponents.
  - `W = (y_a + y_b)C`, with `C` of 320 terms, symmetric and palindromic, degree `≤ 4` in each variable, vanishing on no chord.
  - **`W ∈ (P_a, P_b)`**: dividing by `P_a` in `y_a` leaves a remainder exactly divisible by `P_b`; `C` alone is not in the ideal. So
    `W = P_aX + P_bY`.
- `[P]` (c) *Order bound.* Since every `k_j ≡ 1` mod 4, `y_j = xw_j` with `w_j ∈ 1 + T⁴F₂[[T]]` (`T = x + 1`). Then
  `X(xw) = Σ_i T^iX^{(i)}(w)` with `X^{(i)} = Σ_d C(d, i)X_d`, and `ord X^{(i)}(w) ≥ 4·mult_{(1,…,1)}X^{(i)}`. For both `X` and `Y`,
  `min_i(i + 4·mult) = 14`. **Hence `ord Φ ≥ 36 + 2E_min`.** `[T]` Attained: over 5,339 chord-valuation matrices `ord Φ` depends only on the
  matrix and its minimum is exactly `36 + 2E_min`.
- `[P]` (d) **Closing the window.** At a seed each single–single chord is `≤ n/4`, and ultrametrically two of the three are equal and at most
  half the third, so `E_ss ≤ n/2 = m`: `Φ` never pays the singles' chord energy, and the turn pays for it. So `m + ord Φ ≥ tgt + 8` at every
  level. `K/2 = Φ + R/2` with `ord(R/2 mod 2) ≥ m`, so **(M2) for `|A| = 2` holds whenever `tgt < n`, and by 62(b) so does (M2-G)**. With
  claims 55 and 58(d), (M2-G) for `|A| = 2` is proved at every level except the deep regime `tgt ≥ n`.
  - `[P]` `D(J) = tgt − ord Φ ≤ E_ss − 8 ≤ n/2 − 8`. No exact closed form for `ord f₀`, only this tight lower bound.
  - `[X]` `D ≤ n/4` is false: classes `(105, 233 | 117, 245 | 189, 157, 93)` at `n = 256` have `tgt = 180`, `ord Φ = 68`, `D = 112 > 64`; the
    full integer computation gives `Gauss(K) − tgt = 16 = m − D`. `[T]` Level-free, the maximum observed is `D = 2E_max − 16` (`E_max ≥ 32`).
- `[D]` (e) *`|A| ≥ 3`.* The quarter-turn pairing generalises: `σ(term_{α,β}) = (−1)^{|β|+1}i^{|β|−|α|}term_{β,α}` and the total has degree
  `≡ 2 − r` mod 4, so the `r`-fold coefficient is again twice one degree class of one half, and mod 2 it is `x^c` times a fourth power
  (derived, not harness-checked). `[C]` The analogue of (b)–(c) needs a six-variable `F₂` computation for `r = 3`.
- *What remains of R1 for `e = 1` odd-attainment seed births:* (M2-G) for `|A| = 2` when `tgt ≥ n` (the second digit of `H₁₁` and `R`; every
  seed at `n = 64` is here, covered there by claim 58's census); (M2-G) for `|A| ≥ 3`; outside (F), even attainment, `e = 2` seeds and
  coincidence folds. The prize is not proved.

**(65) The quarter-turn trace for every `r`; content 4 at `r = 3, 4`; (M2-G) for three or more pairs `[P]` / `[T]` / `[C]`** (harness `experiments/o026qo_lift_depth.py`, claim 65).
Notation: `r = |A|`, `H_{(1^r)}` the `r`-fold mixed Hasse coefficient at the `r`-fold antipodal locus, `K_r = c_A/Π ε_x = H_{(1^r)} + R_r`.
- `[P]` (a) *Pairing for every `r`.* `term(β, α) = −i^r·σ(term(α, β))`; every term is purely imaginary of total degree `≡ r` mod 2, so
  **`H_{(1^r)} = 2π_{(2−r) mod 4}(ψ_r)`**, `ψ_r` the imaginary part of one term per `σ`-orbit. Harness-checked (pairing, purity, degree classes,
  `H = 2π(ψ)`) for `r = 3` on two seeds and `r = 4` on one seed at 64.
- `[P]` (b) **Content 4.** The class-`(2 − r)` part of `ψ_r` is identically 0 mod 2 for `r = 3` (a formal `F₂` computation in six variables, re-run by
  the harness in about 3 s) and for `r = 4` (seven variables; scratch run `f2r.py`, 97 s, named in the harness docstring). So
  `H₁₁₁ ≡ H₁₁₁₁ ≡ 0` mod 4 (`Φ₃` is identically zero). The general routine reproduces claim 64's `Φ` at `r = 2`.
  `[T]` On sampled seeds at 64 the contents are 2, 4, 4, 8 for `r = 2, 3, 4, 5`.
- `[P]` (c) *The count.* `Gauss(R_r) ≥ 2m` and `Gauss(c_A/(x^m + 1)) = (r − 1)m + Gauss(K_r) + 8(p − r)`. At a seed `E_ss ≤ m` and `E_as(x) ≤ m` for every
  pair point (each chord `≤ n/4`, at most one single at `n/4` from `x`), so `D*_min ≤ 4m + 12 + 8p`. Hence (M2-G) holds:
  - for `|A| = 3` whenever `3m > 36 + E_ss + 2E_min`;
  - for `|A| = 4` when `m > 44`, i.e. every `n ≥ 128`;
  - for `|A| = 5` at `n ≥ 128` from content 2 alone;
  - for `|A| ≥ 6` at every level.
  - `n = 64` is covered for every `|A|` by claim 58's exhaustive census.
- `[C]` (d) *What remains of (M2-G).* `|A| = 2` in the deep regime `tgt ≥ n`, and `|A| = 3` when `3m ≤ 36 + E_ss + 2E_min`, both at `n ≥ 128`. The first
  digit already holds by 64(d), so a failure needs a layer one turn up (the second digit of `π₀ψ`, or the `εH₂₁` terms) to fall below the
  target. `[T]` Never on the 27 deep seeds of 600 at 128 (margins `≥ 40`). Those layers are mod-4 objects, which claims 64–65's mod-2
  method does not reach.
- *Status of (F)* for `e = 1` odd-attainment seed births: proved at `n ≥ 128` outside the two deep regimes, and at `n = 64` by census. Even
  attainment, `e = 2` seeds and coincidence folds are not addressed. The prize is not proved.

**(66) The second layer peels like the first: (M2-G) for every `|A|` at every `n ≥ 128` `[P]` / `[T]`** (harness `experiments/o026qo_lift_depth.py`, claim 66).
Notation: `Φ̃` the product lift of 64(b), `Ψ₂ = (H₁₁/2 − Φ̃)/2`, `P_x = Π_s(y_x + y_s)` over the three singles.
- `[P]` (a) *The lift.* `Φ̃ = y^{lo}(1 + y_a⁴)(1 + y_b⁴)(P_aX̃ + P_bỸ)²` over `Z` (0/1 lifts of claim 64's `X`, `Y`), so `Gauss(Φ̃) ≥ 36 + 2E_min`. `Ψ₂` is
  integral; `K − H₁₁ = ε_aH₂₁ + ε_bH₁₂ +` (Gauss `≥ 3m`), each `H_rs` of content 2. So `Gauss(K) ≥ min(m + 36 + 2E_min, 2m + ord L, 3m)` over
  `L ∈ {Ψ₂, H₂₁/2, H₁₂/2}`.
- `[P]` (b) *The layers* (Hasse coefficients computed formally in `Z/4`, `Z/8`, re-run by the harness). Each `L = (1 + y_a⁴)(1 + y_b⁴)U` with
  `(y_a + y_b)U ∈ (P_a, P_b)` and cofactors of order `≥ 40` (claim 64(c)'s bound), so `ord L ≥ 48 + E_min − E_ab`. `H₁₂` is `H₂₁` with the pairs
  exchanged.
- `[P]` (c) *Two chord sums at a seed.* Both are nondecreasing in the node values of the labelled 2-adic tree (at most four internal nodes); for
  `n ≥ 128` every tree is realised by five classes mod 64, enumerated exhaustively: **`E_ss + 2E_min ≤ 9m/4`** and **`E_ss + E_min + E_ab ≤ 15m/8`**,
  both attained. So `tgt ≤ 28 + 9m/4 < 3m`.
- `[P]` (d) **The count.** Three-turn terms clear the target; the first digit gives `m + 36 + 2E_min > tgt` (claim 64); the second gives
  `2m + 48 + E_min − E_ab > tgt` since `E_ss + E_min + E_ab ≤ 15m/8 < 2m + 20`. **So (M2-G) holds for `|A| = 2` at every `n ≥ 128`**, with no
  window/deep split. For `|A| = 3`, claim 65's condition follows from the `9m/4` bound once `m > 48`; `|A| ≥ 4` is claim 65. The bounds use
  `E_min` over `{a, b}`, at least the seed's global `E_min`. `[T]` The layer bounds hold on sampled deep seeds at 128 and 256.
- **With claims 57–58 and 61, lemma (F) for `e = 1` odd-attainment seed births is proved at `n ≥ 128`, and holds at `n = 64` by claim 58's census.**
  Open in R1: even attainment (equal residuals cancel; (F) must be replaced by a statement about the next residual), `e = 2` seeds (two births at
  once), coincidence folds (the pair structure collapses). The prize is not proved.

**What remains, in CORE2's terms.**
- CORE2 (framework §§166, 178) needs `G ≠ 0` and a seed birth bound `B(n)` linear in `n`. The data give `B(64) = 184` and `B(128) ≥ 344`.
- Skeleton half: `[P]` wherever the uniform law is proved (`≤ 2n − 36`). It transfers to the true skeleton below `3n/4` `[P]`, and above `3n/4` by
  link (C).
- Lift half, **(U_lin) `[C]`**: on half-byte seeds, `u ≤ c·n`.
  - By the flag law it would follow from two facts: at most `N − 1` steps, each costing at most `s` ticks.
  - Also, `u = v(G) − v(S₁) − (4N + n − 20)`. Given `S₁ ≠ 0`, which the `σ₅` theory supplies, `G ≠ 0` is exactly `u < ∞`. So a bound on `u` for every
    configuration would give CORE2's nonvanishing directly, without the octave rule.
- (O) and the nonvanishing of the cancelling seeds are untouched by this section.
- **The prize is not proved.**

### 27.9 Link (C) in Newton form: the committee sum meets no carry at its leading digit `[P]` / `[T]` / `[C]`

*Harness `experiments/o026qp_no_carry.py` (about 13 s).*

**Picture.** `S₁ = Σ_B Vand(η_B)` is an integer Laurent polynomial in `x`. Expand it at `x = 1`: `S₁(1 + π) = Σ_j c_j π^j`.
- Each `c_j` is a signed count of committee terms. Its parity is the characteristic-2 model (Lucas), and its 2-adic valuation is a carry count
  (Kummer).
- One carry costs one turn (`n` ticks). So the true depth is the least `N(j) = n·v₂(c_j) + j`, while the model reads only the first odd coefficient
  `m₂`. The two agree unless an even coefficient with few carries sits more than a turn below `m₂`.
- A committee's own carries sit at least `3n/4` above its floor; that is (T). Beyond `3n/4`, (C) asks that the mod-4 digit of the count vanish in a
  short window above the floor.
- A tie's carry lands one full turn deeper than the tie (framework §165), whatever `g_κ` is.

**Statements.**
1. `[P]` *Theorem A (Newton criterion).* For `f ∈ Z[x, 1/x]`: if `N(j) > m₂` for every `j < m₂`, then `v(f(ζ_{2n})) = m₂`. Sharpness: `π^{n+5} + 2π³` has
   `v = n + 3`.
2. `[P]` *Proposition B (one committee's carries).* `c_{ℓ_B}` is odd, and for `j < ℓ_B`, `N(j) ≥ ℓ_B + (ℓ_B − j)(n/2^{v_B−1} − 1)`. This follows from Kummer per
   chord (`v₂C(d, i) ≥ v − v₂(i)`, with `C(d, 2^v)` odd) and multiplying the bounds. At `j = ℓ_B − 2^{v_B−1}` it is the carry lemma of framework §154.
3. `[P]` *Corollary T.* `min_{j<m₂} N(j) ≥ floor + 3n/4`. So `v(S₁) = m₂` whenever the skeleton is below `3n/4`; this re-derives (T).
4. `[P]` *Reduction.* Beyond `3n/4`, (C) follows from the congruences `c_j(S₁) ≡ 0 mod 2^{t+1}` for `floor − sk/3 ≤ j ≤ m₂ − t·n`.
5. `[T]` *Census.* `v(S₁(ζ)) = m₂ = floor + 4(ord_T σ₅ − e_min)`, independent of the order of the points. Checked on:
   - 388 configurations at 64, every odd tree shape with `N = 5…15`;
   - 738 configurations at 128, including 376 beyond a turn and skeletons up to `13n/8`.

   There was no mismatch.
6. `[T]` *Carry margin* `μ = min_{j<m₂} N(j) − m₂`. In class order, `μ ≥ 20` throughout. Beyond `3n/4` the binding coefficient is a single carry, with
   `μ ≥ n/4 + 8`.
7. `[C]` **(C_lin).** Beyond `3n/4`, `r₁ ≥ sk − n + n/4 + 8` and `r₂ ≥ −8`. With Theorem A this gives (C) for every configuration, so the true skeleton
   is `≤ 2n − 36`, the skeleton half of CORE2's linear birth bound.

**What remains.** (C_lin) is the mod-4 digit of the least-family count: the least families must pair up modulo 4 just above the floor. This is
(iii) of link (C), "equal-sign carries cancel in pairs". The odd-count theory decides the count mod 2. The prize is not proved.

**(C_lin): the Witt split, and which carry binds `[P]` / `[T]` / `[C]` / `[X]`** (harness `experiments/o026qp_no_carry.py`, claims 7–11; about 20 s).
- *Picture.* Every cosine point is `2` plus `T` times a square, `η_k = 2 + T·Box_k²`, with `T = x + 1/x − 2` and `Box_k = Σ_{|i|≤(k−1)/2} x^i`, exactly
  in `Z[ζ_{2n}]`. So each committee term is `T^{10}·Vand(Box_B)·Π_{a<b}(Box_a + Box_b)`. In characteristic 2 the two factors coincide, which is
  why the model is a square. In characteristic 0 they differ by one carry per chord, `Box_a + Box_b = (Box_a − Box_b) + 2Box_b`, and squaring the
  sum adds a second source, the collisions.
- `[P]` *The Witt split* (claim 7). `S₁ = T^{10}(σ² + 2W)`, with `σ = Σ_B A_B`, `A_B = Vand(Box_B)`, `W = W_sign − e₂(A)` and
  `W_sign = Σ_B A_B D_B`, where `D_B = (Π(Box_a + Box_b) − A_B)/2`. `σ²` is the characteristic-2 model and `2W` the whole carry layer. So (C) holds
  once `σ²` is carry-free and `v(W) > v(σ²) − n`.
- `[P]` *Two carry sources* (claim 8).
  - *Collisions:* `e₂(A) = (σ² − Σ_B A_B²)/2`. By Cauchy–Binet `Σ_B A_B² = det H` with `H_{cd} = Σ_b Box_b^{c+d}`, a Hankel determinant of power
    sums, while `σ` is the de Bruijn Pfaffian. These are the equal-sign tied pairs.
  - *Sign carries:* modulo 2, `W_sign ≡ Σ_{a<b} Box_b·Q_ab/(Box_a − Box_b)`, where `Q_ab = Σ_{B⊇{a,b}} A_B²` is the pair-restricted sum of committee
    squares.
- `[T]` *Census* (all 320 configurations with `N ≥ 7` of the level-64 census; three named rows in the harness).
  - `v(S₁/T^{10}) = 2v(σ)` on all 320: the model leads.
  - `v(e₂) ≥ v(σ²)` on all 320: the collision carries lie a full turn below the window and never bind. "Equal-sign carries cancel in pairs"
    therefore holds in a much stronger form than (C) needs.
  - The Witt margin `n + v(W) − v(σ²)` is at least 20 on all 320, and `v(W) = v(W_sign) < v(e₂)` on 294 of them.
  - On the named rows the binding level of `W_sign` is the eighth-turn chord level (`d = 2`) for `N = 9, 13`; for seven points levels 0 and 3 tie.
- `[X]` *The reading of (C_lin) in "What remains" above.* The binding carry is not the equal-sign pairing of least families (the collisions,
  which are deep) but the sign carry inside chords.
- `[X]` *The Gram-square lever as stated.* "A 2-adic unit square is `≡ 1 mod 8`" holds in `Z₂` but not in the ramified ring: `(1 + π)² − 1` has
  valuation 2. What transfers is the square structure: `det H` differs from `σ²` only by the deep collisions `2e₂`. The non-square part of `S₁` is
  exactly `W_sign`, which a leading-unit argument on the Gram form does not control.
- `[C]` **(C_sign).** For every configuration `v(W_sign) > v(σ²) − n`; beyond `3n/4`, in class order, with margin `n/4 + 8`. Together with
  `v(e₂) ≥ v(σ²)` (also `[C]` in general; a Bugeaud–Han-type pairing, `det H ≡ Pf²` to one turn beyond `Pf²`, is the natural route) and a
  carry-free `σ` ((T) for the half object, which covers skeletons below about `3n/2`), this is (C_lin), and so (C).
- *What (C_sign) asks.* It is a statement about pair-restricted committee squares divided by their chord: the deepest chords must cancel among
  pairs. A sufficient form is that the pair sums `σ_ab = Σ_{B⊇{a,b}} A_B` are at most `3n/8 − 2^d` shallower than `σ` when weighted by the chord
  level `d`. The prize is not proved.

**The collision identity `[P]` / `[T]` / `[C]`** (harness `experiments/o026qp_no_carry.py`, claims 12–15; about 30 s).

**Theorem C2 `[P]`.** Let `y_1, …, y_N` lie in a commutative `F₂`-algebra, `a_B = Π_{a<b∈B}(y_a + y_b)` over 5-subsets `B`, `σ₅ = Σ_B a_B` and
`e₂ = Σ_{B<B′} a_B a_{B′}`. Then `σ₅ = 0` for even `N`, and for odd `N ≥ 5`, `e₂ = c_N·σ₅²` with `c_N = ((N − 5)/2) mod 2` (0 for `N = 5, 9, 13`,
1 for `N = 7, 11`).

*Proof.* Both sides are symmetric of degree at most 20. Put `y_{N−1} = y_N = t`. Committees holding both points vanish; those holding exactly one
come in equal pairs `x_Q, x_Q`, one pair for each 4-subset `Q` of the rest. So `σ₅` restricts to `σ₅` of the other `N − 2` points, and `e₂`
restricts to `e₂(N − 2) + (Σ_Q x_Q)²` (cross products between distinct pairs come four at a time), with `Σ_Q x_Q = σ₅(N − 2 ∪ {t}) + σ₅(N − 2)`.
*Even `N`:* by induction from `N = 4` the restriction of `σ₅` vanishes on every diagonal, so `σ₅` is divisible by `Π_{i<j}(y_i + y_j)`, of degree
`C(N, 2) ≥ 15 > 10`; hence `σ₅ = 0`. *Odd `N`:* by the even case `Σ_Q x_Q = σ₅(N − 2)`, and by induction from `N = 5` (where `e₂ = 0`) the
restriction of `e₂ − c_Nσ₅²` is `(c_{N−2} + 1 − c_N)·σ₅(N − 2)² = 0`. So it is divisible by `Π(y_i + y_j)`, of degree `≥ 21 > 20`, and vanishes. ∎

- `[P]` *In characteristic 0* (with `y = Box`, `A_B ≡ a_B mod 2`): `e₂(A) = c_Nσ² + 2F`, `F` an integer polynomial in the Box values, and exactly
  `S₁ = T^{10}·((1 − 2c_N)σ² + 2W_sign − 4F)`. The collision carry enters at first order only as `2c_Nσ²`, a full turn below the leading digit;
  for `N ≡ 3 mod 4` it flips the sign of the leading term. (1), `v(e₂) ≥ v(σ²)`, is equivalent to `v(F) ≥ v(σ²) − n`, and (C) follows from:
  `σ` carry-free, (C_sign) `v(W_sign) > v(σ²) − n`, and `v(F) > v(σ²) − 2n`.
- `[T]` *Data* (100 configurations of the level-64 census with `N ≥ 7`): `n + v(F) − v(σ²) ≥ 36` and `2n + v(F) − v(σ²) ≥ 100`.
- `[T]` *Obstruction for (1) at the second Witt level.* `F mod 2` is not a multiple of `σ₅²` (random points of the Galois ring `GR(16, 31)`,
  `N = 7, 9, 11`): Theorem C2 does not iterate, so `v(F) ≥ v(σ²) − n` in general needs the configuration (the tree).
- `[T]` *Obstruction for (C_sign).* The sign carry `W_sign mod 2`, its symmetric part `Σ_{a<b} y_a y_b ρ_ab²` and its square part
  `(Σ_{a<b} y_b ρ_ab)²` (with `σ_ab = (y_a + y_b)ρ_ab`) are not multiples of `σ₅²` (random points of `GF(2³¹)`). So (C_sign) is not a polynomial
  identity; it must use the 2-adic geometry of the class set, the Box values on the cherry tree.
- *Open:* (C_sign); (1) at the second Witt level, `v(F) ≥ v(σ²) − n`; `σ` carry-free beyond `3n/2`. The prize is not proved.

**The cherry restriction and the Witt-tie lemma `[P]` / `[T]` / `[C]`** (harness `experiments/o026qp_no_carry.py`, claims 16–18).
- *Picture.* A cherry `{a, b}` is the 2-adic approximate diagonal of Theorem C2, `e = Box_a − Box_b` at the chord depth. Gluing it flips the sign
  of the rest and adds the cherry block `eR` (committees holding both points) and a collision carry `2Y` (even point sets, zero mod 2 by
  Theorem C2). In characteristic 2 the cherry can tie with the rest; (C_sign) then needs the same coincidence one Witt level up.
- `[P]` *Cherry restriction.* With the cherry last and adjacent, exactly `σ = −σ₀ + eR + 2Y`, with `σ₀ = σ(rest)`, `eR = Σ_{B⊇{a,b}} A_B`,
  `2Y = σ(rest + a) + σ(rest + b)`; the same for `Z` with `z = Box²`; and
  `W = −W₀ + W_R − σ₀(σ₀ − eR) + Y_z + 2(σ₀Y − eRY − Y²)`, `W_R = (e_zR_z − (eR)²)/2` the Witt carry of the cherry block, `W₀ = W(rest)`.
- `[T]` *Depths below the window `v(σ²) − n`* (all 208 configurations with `N ≥ 9` of the level-64 census, deepest cherry last): `W ≥ 20`,
  `W_R − W₀ ≥ 20` (binds), tie term `≥ 50`, `Y_z ≥ 36`, `2(…) ≥ 100`; `W₀` and `W_R` alone as low as 8. On the 78 configurations where the cherry ties,
  only the difference clears the window. The binding interface is the quarter-turn cherry block against the rest, one level below the deepest
  cherry, matching the eighth-turn binding level of claim 9.
- `[C]` **Witt-tie lemma.** `v(W_R − W₀) > v(σ²) − n`, with margin `n/4 + 8` beyond `3n/4`. With the restriction and the deep terms it gives
  (C_sign) by peeling cherries up the trie.
- *Where the recursion breaks.* At a cherry tie the characteristic-2 theory decides `σ₀ = eR` to leading order, and the induction then needs
  `W₀ = W_R` to the tie depth, which that theory does not see; peeling also produces even-point sums outside the class. It does not close even in
  the model of two perfect cherry trees with a lone point. What remains is a characteristic-0 twin of the relocation lemma. The prize is not
  proved.

**The δ-ring reading, and the residual of link (C) `[P]` / `[T]` / `[C]` / `[X]`** (harness `experiments/o026qp_no_carry.py`, claims 19–22;
about 40 s).
- *Picture.* The `½` in `W = (Z − σ²)/2` is a 2-derivation. `Z[y]` with the Frobenius lift `φ(y_i) = y_i²` is a δ-ring and `Z = φ(σ)` at `y = Box`,
  so `W = δ(σ)`. Each committee is a Witt vector of length two and the committee sum is their Witt sum. A carry at the leading digit means `φ`
  fails to double the depth of `σ`; at a tie the leading digit is decided by `σ` itself, so no smaller object controls it.
- `[P]` *δ-ring form* (claim 19). `W = δ(σ) = (φ(σ) − σ²)/2`; `W = W_sign − e₂` is the sum rule `δ(a + b) = δ(a) + δ(b) − ab`; one chord's sign carry
  is `δ(y_a − y_b) = y_b(y_a − y_b)`; (C) is equivalent to depth doubling under the Frobenius lift, `v(σ(Box²)) = 2v(σ(Box))`. Link to the fold:
  `Box_k(x)² = u_k·Box_k(x²)` with the unit `u_k = Box_k(x)(x + 1)/(x^k + 1)`, which differs from point to point, so the lift is not simply the fold. `[X]` that formula for `u_k` misses the phase `x^{(k−1)/2}` of the centred Box; the correct twist is the tangent ratio
  `u_k = (x^k − 1)(x + 1)/((x^k + 1)(x − 1)) = tan(kα)/tan(α)` (claim 23 below).
- `[P]` *At a tie the recursion is circular* (claim 20). With `h = σ₀ − eR`, the sum rule gives `W_R − W₀ = eR·h − δ(h)`, and since
  `σ = −h + 2Y`, exactly `W_R − W₀ = W + hσ₀ − 4hY + 4Y² − δ(2Y) − 2σY`, every term after `W` below the window while the tie is shallower than a turn.
  `[X]` the Witt-tie lemma as a reduction: at a tie it is equivalent to (C_sign) for the whole configuration.
- `[T]` *Frobenius doubling at ties* (claim 21; all 208 configurations with `N ≥ 9` of the level-64 census, 78 ties): `v(φ(h)) = 2v(h)` and
  `v(h) = v(σ)` on all 208; `δ(h)` at least 20 below the window, `eR·h` at least 50.
- `[P]` *Away from ties the recursion reduces* (claim 22). With `R = Σ_C Vand(C)·Π_{c∈C}(y_c − y_a)(y_c − y_b)` (cherry block `eR`, `e = y_a − y_b`):
  `W_R = δ(eR) = e(e·δ(R) + y_b R² + 2y_b δ(R))`, and `e·y_b·R²` lies `n − v(e) − 2(v(σ) − v(eR))` below the window (at least `3n/4` when
  `v(eR) ≥ v(σ)`). So without a tie, (C_sign) at `N` follows from (C_sign) for the other `N − 2` points plus `[C]` `v(e²·δ(R)) > v(σ²) − n`.
- *Residual of link (C).* (1) at ties: Frobenius depth doubling for `σ` itself, `v(σ(Box²)) = 2v(σ(Box))`, which does not reduce under cherry
  peeling; (2) away from ties: δ-bounds for the weighted pair-restricted sums `R`. The prize is not proved.

**The tangent twist: squaring the points against folding them `[P]` / `[T]` / `[C]`** (harness `experiments/o026qp_no_carry.py`, claims 23–26).
- *Picture.* The Frobenius lift `φ` (squaring the points) and the fold differ by the tangent ratio `u_k = tan(kα)/tan(α)` (`α = φ/2`), which is
  `1 + 2τ`, one carry a turn deep. On a chord the twist depends only on the sum chord `x^{k_a+k_b}`, and its deviation from a constant is read off
  the dyadic tree of the pair sums. So (C) is fold doubling for the half object `σ` plus the statement that a committee sum weighted by the sum
  tree inherits `σ`'s cancellation.
- `[P]` *Point twist* (claim 23). With `X_k = x^k`, `w_k = Box_k(x²)` and `z_k = Box_k(x)² = φ(y_k)`: `z_k = u_k w_k`,
  `u_k = (X_k − 1)(x + 1)/((X_k + 1)(x − 1)) = 1 + 2τ(X_k)`, `τ(X) = (X − x)/((X + 1)(x − 1))`, and `v(u_k − 1) = n − 2 + 2^{v₂(k−1)}` (`k ≠ 1`; `u_1 = 1`).
- `[P]` *Chord twist.* `z_a − z_b = (w_a − w_b)(1 + 2G(X_aX_b))` with `G(Y) = (Y − x)/((x − 1)(Y + 1))`, `v(2G) = n − 2`; and `G(X_aX_b) = G₀ + δ_ab`,
  `G₀ = G(x²)`, `v(δ_ab) = 4·2^{v₂(j_a+j_b)} − 4` (the sum tree of the classes, framework §148). Hence exactly
  `φ(σ) = (1 + 2G₀)^{10}·Σ_B Vand(w_B)·Π_{a<b∈B}(1 + 2δ′_ab)`, `δ′ = δ/(1 + 2G₀)`.
- `[P]` *The chain* (claim 24). (C) `⟺ v(φ(σ)) = 2v(σ)`, which follows from **(F)** fold doubling `v(σ(w)) = 2v(σ)` and **(Tw)**
  `v(φ(σ)/(1 + 2G₀)^{10} − σ(w)) > 2v(σ)`. (F): `σ(w) = P(ζ_n)` for the integer polynomial `P(X) = σ(Box(X))`, so it holds when `P` meets the Newton
  condition (Theorem A) at turn `n/2` and at turn `n`. (Tw) is proved below a turn: each term lies at least `n` below the floor.
- `[T]` *Data* (claim 25; all 320 configurations with `N ≥ 7` of the level-64 census, ties included): `v(σ(w)) = v(φ(σ)) = 2v(σ)` everywhere;
  `v(φ(σ) − σ(w)) − 2v(σ) ≥ n`, attained; `P`'s Newton margin at least 42 at turn `n` and at least 10 at turn `n/2`.
- `[C]` *Residuals* (claim 26), both about the half object: **(F′)** `P = σ(Box(X))` meets the Newton condition at turn `n/2` (the fold of the Box
  committee sum is carry-free; a Box-chord version of Proposition B would give it); **(Tw′)** the sum-tree-weighted sum
  `Σ_B Vand(w_B)·Σ_{a<b∈B} δ′_ab` is no shallower than `σ(w)` (margin exactly `n` on the data). Together with claim 24 they give (C) for every
  configuration. Theorems 27.19/27.20 do not cover (F): they dilate `k ↦ 2k` in characteristic 2 at a fixed level, while (F) halves the level
  with the same integers in characteristic 0. The prize is not proved.

**Polygons of the folded committee sum: (F′) below `3n/4` `[P]` / `[T]` / `[C]`** (harness `experiments/o026qp_no_carry.py`, claims 27–30).
- *Picture.* The fold asks whether one fixed integer polynomial `P(X) = σ(Box(X))` stays carry-free when the turn halves. 2-adically the region of
  convergence is the Newton polygon: a carry reaches the leading digit at turn `m` only through a root cluster of `P(1 + T)` at the valuation of
  `ζ_{2m} − 1`. `P`'s clusters sit at the small 2-power roots of unity (slopes 1/2, 1/4, 1/8, 1/16) and at off-lattice slopes (1/22, 1/20, 1/18);
  none at the folded turn `2/n`.
- `[P]` *Theorem A as a polygon statement* (claim 27). With the lower hull of `(j, v₂c_j)`, `j ≤ m₂`, the Newton condition at turn `m` holds iff the
  hull segment ending at `(m₂, 0)` is steeper than `1/m`; a segment of slope exactly `1/m` is a root cluster at `v(ζ_{2m} − 1)`. So (F′) says `P` has
  no segment of slope `2/n` ending at `m₂`.
- `[P]` *Proposition B for Box chords* (claim 28). With `Δk = k_a − k_b = 4Δj`, `h = (k − 1)/2`, exactly
  `Box_a − Box_b = X^{−h_a}·((X^{Δk/2} − 1)/(X − 1))·(X^{(k_a+k_b)/2} + 1)`; the chord's leading index is `2^v`, `v = 1 + v₂(Δj)`. Kummer per factor:
  below the leading index `ℓ`, `N(i) ≥ ℓ + (ℓ − i)(m/2^{v−1} − 1)` at turn `m`; for a committee `N(j) ≥ ℓ_B + (ℓ_B − j)(m/2^{v_B−1} − 1)` with
  `2^{v_B−1} ≤ n/8`. Hence `P` meets the Newton condition at turn `m` when `sk/2 < m − n/8`: **(F′) holds whenever the skeleton is below `3n/4`**, and
  the turn-`n` condition below `7n/4`. So fold doubling (F) is proved in the same window as (T).
- `[T]` *Census* (claim 29; all 320 configurations with `N ≥ 7` at level 64): no segment of slope `1/32 = 2/n` anywhere, ties included; last slope
  at least `1/22`; slopes 1/2 and 1/4 on all 320, 1/8 and 1/16 often. (F′) holds on the whole census, skeletons up to 80 included.
- `[C]` *Residuals* (claim 30): (F′) above `3n/4` (no root cluster of the folded Box committee sum at the distance of the primitive `n`-th roots of
  unity); (Tw′), which is not a one-variable polygon problem because the weight `G(Y) = (Y − x)/((x − 1)(Y + 1))` involves the base point `x` as well
  as `Y = X_aX_b`. The prize is not proved.

**Clusters of the folded sum, and the twist polynomial `[P]` / `[T]` / `[C]`** (harness `experiments/o026qp_no_carry.py`, claims 31–34).
- `[P]` *One committee term* (claim 31). Each Box chord is a unit times `(X^{2Δj} − 1)/(X − 1)` times `(X^{odd} + 1)`, so the polygon of `Vand(Box_B)(1 + T)`
  left of `ℓ_B` is exactly: per chord slope 1 length 1, plus slopes `1/2^{r−1}` with lengths `2^{r−1}` for `r = 1, …, d + 1` (`d = v₂Δj`); all slopes
  `≥ 1/2^{d_B} ≥ 8/n` (exact integers, 40 random committees at levels 64 and 128).
- `[P]` *What summing does* (claim 32). Every slope of `P` strictly between 0 and `8/n` is created by cancellation in the committee sum; the last
  slope is `min_{j<m₂} v₂(c_j)/(m₂ − j)`, which is the Newton condition itself, so the polygon locates the clusters but gives no extra leverage.
- `[T]` / `[C]` *Census* (claim 33; level 64): with `(j₀, v₀)` the last vertex, `(m₂ − j₀)/v₀ ≤ 22` everywhere (22 at skeleton 44) and `≤ 20` for
  skeletons `≥ 3n/4`; weak conjecture: last slope `≥ min(2/sk, 1/(n/4 + 4))`.
- `[P]` / `[T]` *(Tw) as one polynomial* (claim 34). `T′(x) = (σ(Box(x)²) − σ(Box(x²)))/2 ∈ Z[x, 1/x]` (since `Box(x)² ≡ Box(x²) mod 2`), and (Tw) reads
  `v(T′(ζ_{2n})) > 2v(σ) − n`. On all 320 configurations the characteristic-2 order of `T′` is at least `2m₂(P)`, a full turn beyond what (Tw)
  needs; `T′`'s own Newton condition at turn `n` fails on some configurations by at most 8 ticks, absorbed by that turn.
- `[C]` *Residuals:* (F′) above `3n/4` (the committee cancellation builds no segment of slope `2/n` ending at `m₂`); **(Tw-formal)**
  `ord T′ ≥ 2·ord P` over `F₂`, possibly a characteristic-2 identity in the manner of Theorem C2. The prize is not proved.

**The twist as a square and as a derivation `[P]` / `[T]` / `[C]`** (harness `experiments/o026qp_no_carry.py`, claims 35–38).
- *Picture.* The tangent twist reduced mod 2 is a Frobenius square, `T′ = τ²`, so it doubles the order of `τ` as the Frobenius lift doubles that of
  `σ`. And `τ` is the committee sum differentiated along a vector field on the circle (the conjugate root `η = 1/ξ` of `Box = c(ξ + 1/ξ)`).
  Translations, the Euler field and the quadratic field act trivially; the twist is harmless exactly when the curvature of the conjugate root
  (cubic and higher in `y`) does not lower the order of `σ₅`.
- `[P]` *Square* (claim 35). Mod 2, `G(Y) = 1/(x + 1) + 1/(Y + 1)` and `Y + 1 = (x^{(k_a+k_b)/2} + 1)²`; the ten copies of `1/(x + 1)` cancel and
  `Vand(w_B) ≡ a_B(Box(x))²`, so `T′ ≡ τ² mod 2` with `τ = Σ_B a_B Σ_{a<b∈B} 1/(x^{(k_a+k_b)/2} + 1)`. Hence (Tw-formal) `⟺ ord τ ≥ ord σ₅`.
- `[P]` *Derivation* (claim 36). With `ξ_k = x^{k/2}`, `Box_k = c(ξ_k + 1/ξ_k)`, `η_k = 1/ξ_k`, the weight is the divided difference
  `1/(ξ_aξ_b + 1) = c(η_a + η_b)/(Box_a + Box_b)`, so `τ = c·Dσ₅` with `D = Σ_k η_k ∂/∂y_k`. With `D_m = Σ_k y_k^m ∂/∂y_k`: `D₀σ₅ = D₁σ₅ = D₂σ₅ = 0`
  (translation; Euler, degree 10 even; each point in four pairs) and `D₃σ₅ = Σ_B a_B e₂(y_B)` (random points of `GF(2^31)`, `N = 5, 7, 9, 11`).
- `[T]` / `[X]` (claim 37) (Tw-formal) holds on all 320 census configurations, but `D₃σ₅` is not `σ₅` times `e₁²`, `e₂` or `e₁² + e₂`: not an identity of
  Theorem C2's kind.
- `[C]` *What remains for link (C)* (claim 38): (F′) above `3n/4`; (Tw-formal) `ord(Dσ₅) ≥ ord σ₅` for the conjugate-root field; the Newton deficit of
  `T′` (at most 8 ticks on the census, absorbed by a turn). Below `3n/4` link (C) is proved (claims 3 and 28). The prize is not proved.

**The `sl₂` reading of the twist `[P]` / `[T]` / `[X]` / `[C]`** (harness `experiments/o026qp_no_carry.py`, claims 39–42).
- *Picture.* The fields `1, y, y²` (infinitesimal Möbius maps) kill `σ₅` mod 2, so `σ₅` is a projective invariant of the points and the twist acts only
  modulo `sl₂`. But the points sit at the branch point of `y = c(ξ + 1/ξ)` (`ξ = x^{k/2} → 1`), so the right coordinate is `ξ`, through the pair products
  `ξ_aξ_b = x^{(k_a+k_b)/2}`, and there the twist is a committee sum weighted by the tree of pair sums.
- `[P]` *`sl₂` up to carries* (claim 39): in characteristic 0, `D₀σ = 0`, `D₁σ = 10σ`, `D₂σ = 4Σ_B A_B e₁(y_B)` (exact rationals, `N = 7, 9`).
- `[P]` / `[X]` *No Schwarzian normalisation* (claim 40): `dy/dξ = c(1 + ξ)²/ξ²` vanishes at `ξ = 1`, so `η = 1/ξ` is not a power series in `y` at the cluster
  (a square root in characteristic 0, inseparable in characteristic 2), and no Möbius 2-jet correction exists.
- `[P]` *Pair-product form* (claim 40): with `m = (k_a + k_b)/2` odd, `1/(x^m + 1) = (1 + μ_m)/(x + 1)`, `μ_m = (x + ⋯ + x^{m−1})/(1 + ⋯ + x^{m−1})`,
  `ord μ_m = 2^{v₂(m−1)} − 1 = 2^{1+v₂(j_a+j_b)} − 1` (the sum tree); so (Tw-formal) `⟺ ord(Σ_B a_B Σ_{a<b∈B} μ_ab) ≥ ord σ₅ + 1`.
- `[T]` *Sharp* (claim 41): `ord τ − ord σ₅ ∈ {0, 2, 6, 10, 14}` on the 320 census configurations, 0 on 44: a proof must be sharp, so no "three times the
  cluster radius" margin exists.
- `[C]` (claim 42): (Tw-formal) in the pair-product form; (F′) above `3n/4`; the characteristic-0 `sl₂` relations are relations in `y`, not substitutions in
  `X`, and put no visible constraint on `P`'s root clusters. The prize is not proved.

**The involution principle for the twist: a pair recursion `[P]` / `[T]` / `[C]`** (harness `experiments/o026qp_no_carry.py`, claims 43–46).
- *Picture.* Over `F₂` a weighted committee sum is a count. The involution that swaps `a` and `b` in the committees holding exactly one of them
  cancels its non-fixed orbits only in total, because the committee sum of an even point set vanishes (Theorem C2), and so does every derivation of
  it, the twist included. So `σ₅` and the twisted sum peel any pair the same way, leaving the block of committees holding both points; the induction
  closes wherever peeling hits no tie, and the two-octagon near-cube is where every pair ties.
- `[P]` *Pair recursion* (claim 43). Over `F₂[[T]]`, `x = 1 + T`, with `τ′ = (x + 1)τ = Σ_B a_B M_B`, `M_B = Σ_{a<b∈B} μ_ab`, for any pair `{a, b}` and odd
  `N ≥ 7`: `σ₅(N) = σ₅(N − {a, b}) + C_ab`, `C_ab = Σ_{B⊇{a,b}} a_B`, and `τ′(N) = τ′(N − {a, b}) + C^τ_ab`, `C^τ_ab = Σ_{B⊇{a,b}} a_B M_B`. Proof: the
  committees holding exactly `a` give `σ₅(rest + a) + σ₅(rest)`, and `σ₅(rest + a)` is the sum of an even set, zero by Theorem C2, as is its
  derivation `τ′ = (x + 1)c·Dσ₅` (claim 36); the two one-point families give the same sum twice. `[T]` Orbit by orbit the involution does not
  cancel (208 of 320 census configurations have an orbit below the target).
- `[P]` *Induction* (claim 44). If some pair is tie-free (`ord σ₅ = min(ord σ₅(rest), ord C_ab)`) and satisfies the **block inequality**
  `ord C^τ_ab ≥ ord C_ab + 1`, then (Tw-formal) for the other `N − 2` points implies it for `N`. Base `N = 5`: `τ′ = a_B M_B`, every `μ` of order `≥ 1`.
- `[T]` *Census* (claim 45; 320 configurations): the recursion is exact everywhere; the deepest cherry ties on 144; a tie-free pair with the block
  inequality exists on 316. The other 4 are one shape, `N = 9`, `j = {0,4,8,12} ∪ {3,7,11,15} ∪ {1}` (two octagons plus a point, the nine-point
  maximum, skeleton 72, a near-cube), where every pair ties. The block inequality holds for the deepest cherry on all 320, with margin 0 on 46.
- `[C]` *Residual* (claim 46): the block inequality for a tie-free pair (a weighted three-point committee sum); the all-tie near-cubes, which need a
  symmetry argument; the induction must cover every `(N − 2)`-point configuration including lower near-cubes. Link (C) also needs (F′) above
  `3n/4`. The prize is not proved.

**Residuals of the twist `[P]` / `[T]` / `[C]` / `[X]`** (harness `experiments/o026qp_no_carry.py`, claims 47–50).
- *Picture.* Peeling a pair works because the committee sum of an even set vanishes, which needs an odd ambient set. Inside the block of
  committees holding the pair, a second pair meets an even ambient set, the exactly-one families no longer cancel, and the block is a weighted
  three-point committee sum whose weights break the C2 degree bound. So the induction is a reduction only when the rest dominates.
- `[P]` / `[X]` (claim 47) `C_ab = (y_a + y_b)·Σ_{|C|=3} a_C Π_{c∈C} f(y_c)`, `f(y) = (y_a + y)(y_b + y)`; such weighted sums do not vanish on even sets
  (random points of `GF(2^31)`, `M = 4…10`); the naive block recursion `C_ab(N) = C_ab(N − {c, d}) + Σ_{B⊇{a,b,c,d}} a_B` fails on the nine-point row.
- `[P]` (claim 48) When the block dominates (`ord C_ab < ord σ₅(rest)`), the block inequality is equivalent to (Tw-formal) for `N` given it for the rest;
  only when the rest dominates does the recursion reduce `N` to `N − 2`.
- `[T]` / `[C]` *Near-cubes* (claim 49; two cosets `j ≡ c mod 2^s` plus a lone point): (Tw-formal) holds on all 76 tested (level 64: all 48 two-octagon
  configurations, 32 with every pair tied; level 128: 24 sampled `N = 9`, 4 sampled `N = 17`), with `ord τ′ − ord σ₅ ∈ {3, 7, 15}` `= 2^r − 1`, the
  sum-tree orders; conjecture `τ′ = λσ₅ + (deeper)` there. The near-cube's tree symmetries preserve orders, not polynomials (the exact symmetry is
  Galois and conjugates the committee terms), so Burnside mod 2 does not apply as proposed.
- `[C]` (claim 50) (Tw-formal) for every `N` follows by induction from the block inequality in the block-dominant tie-free case and the near-cube
  statement where no tie-free pair exists; neither is smaller than the original. The prize is not proved.

**Near-cubes and the reach of the pair recursion `[P]` / `[T]` / `[C]` / `[X]`** (harness `experiments/o026qp_no_carry.py`, claims 51–54).
- *Picture.* On a near-cube (two `2^r`-gons plus a point) the twisted sum is a fixed multiple of the committee sum to leading order, with the multiplier's
  order set by the level where the two polygons meet, not by the lone point. The pair recursion is a genuine reduction only when the pair's block is
  dominated by the rest, which holds on most low-skeleton configurations and fails on 92 of 320, a set much larger than the near-cubes.
- `[T]` *Near-cube margin law* (claim 51; all 48 two-octagon near-cubes `j ≡ c₁, c₂ mod 4` plus a lone point at level 64):
  `ord τ′ − ord σ₅ = 2^{2+v₂(c₁−c₂)} − 1` (3 for octagons of opposite parity, 7 when `c₁ ≡ c₂ mod 2`). `[X]` `λ = τ′/σ₅` is not a single sum-tree weight `μ_m`
  (best agreement `ord(λ − μ_m) = 11`, or 19); the Galois-trace proof was not reached.
- `[T]` *Rest-dominant pairs* (claim 52): a pair with `ord σ₅(rest) < ord C_ab` exists on 228 of 320 census configurations, and on all of them
  `ord C^τ_ab ≥ ord C_ab`; the other 92 have none (only 4 are the all-tie near-cube; e.g. `N = 7`, `j = {0,1,3,7,9,11,15}`, skeleton 32), so
  `[X]` (Tw-formal) does not reduce to the near-cubes alone, and no selection rule exists. On the high-skeleton rows checked (skeletons 44, 72, 68)
  there is no rest-dominant pair.
- `[P]` *The genuine reduction* (claim 53): in the rest-dominant case (Tw-formal) for `N` follows from (Tw-formal) for the rest and
  `ord C^τ_ab ≥ ord σ₅(rest) + 1`, with slack `ord C_ab − ord σ₅(rest)` over the block inequality.
- `[C]` *Residual* (claim 54): twisting a block does not lower its order, `ord C^τ_ab ≥ ord C_ab` (all rest-dominant pairs; with `+1` for the deepest
  cherry on the whole census); the 92 block-dominant configurations; the near-cube margin law. Link (C) also needs (F′) above `3n/4`. The prize is
  not proved.

**Ties at the fold: the half-turn parity lemma for any polynomial `[P]` / `[T]` / `[C]`** (harness `experiments/o026qp_no_carry.py`, claims 55–58).
- `[P]` *Theorem A with ties* (claim 55; the lemma of o026qo claim 34 for any `f ∈ Z[X, 1/X]` at turn `m`). With `τ = ζ_{2m} − 1`, `τ^m = −2w`, `v(w − 1) = m/2`:
  each Taylor term `c_jτ^j` is an odd unit times `w^{−h}τ^{N(j)}`, `h = v₂(c_j)`, `N(j) = m·v₂(c_j) + j`; equal virtual indices differ by `d·m` and cancel by
  exactly `m/2` when `d` is odd, so `v(f(ζ_{2m})) = N_min + o*`, `o*` the least offset `≤ m/2` of odd count. For `P` at turn `n/2`, (F) holds iff this
  value equals `m₂(P)`; (F′) is the case `N_min = m₂` with count 1. Toy check: `2 + π^n` at turn `n` has `v = 3n/2`; adding `π^{n+3}` gives `n + 3`
  (exact in `Z[ζ_128]`).
- `[T]` *`P` has no kink at turn `n/2`* (claim 56): on all 320 census configurations its Newton minimum is attained only at `m₂` (next offset `≥ 10`),
  so (F′) above `3n/4` still needs a lower bound on `v₂(c_j)` for `j < m₂`, the committee-sum cancellation question.
- `[P]` / `[T]` *The twist polynomial* (claim 57): (Tw) needs `v(T′) > 2v(σ) − n` and `v(T′) ≥ N_min(T′)`; under (Tw-formal) the Newton deficit
  `m₂(T′) − N_min(T′)` matters only if it reaches `n`. On the census a deficit occurs on 2 of 320 configurations (8 ticks each), where the lemma
  predicts `v(T′(ζ_{2n}))` exactly, 108 ticks above the (Tw) threshold (scratch `tkink.py`).
- `[C]` *What remains for link (C)* (claim 58): (Tw-formal); `T′`'s deficit below `n`; (F′) above `3n/4` (no kink of `P` at turn `n/2` whose lemma value
  differs from `m₂(P)`). The prize is not proved.

**(F′) above `3n/4` is a mod-4 parity law `[P]` / `[T]` / `[D]` / `[C]`** (harness `experiments/o026qp_no_carry.py`, claims 59–62).
- *Picture.* Past `3n/4` the folded committee sum needs two digits of cancellation just above its floor: the first is the parity law of the least
  families (the odd-count theory), the second the least-family count and its carries mod 4. Below the floor each committee supplies that digit by
  itself; at and above the floor the committees must cooperate (the content-event carry of STATE.md checkpoint 4).
- `[P]` (claim 59) At turn `n/2` the Newton condition for `P` reads `v₂(c_j) > 2(m₂ − j)/n` for `j < m₂`. Below the floor Proposition B for Box chords gives
  `(n/2)v₂(c_j) + j ≥ floor_P + 3(floor_P − j)`, enough below `floor_P − sk/6`; from the floor up the `c_j` are even. So with `sk = 2(m₂ − floor_P)` and
  `3n/4 ≤ sk < 3n/2`: **(F′) `⟺ c_j(P) ≡ 0 mod 4` for every `j ∈ W = [floor_P − sk/6, floor_P + (sk − n)/2]`**. `W` is empty below `3n/4` (claim 28's window);
  from `3n/2` on, mod-8 conditions for `j ≤ m₂ − n` join in.
- `[T]` (claim 60; the 72 census configurations with skeleton `≥ 48`) the congruences hold at every position of `W`. Below the floor a single committee
  coefficient is already `≡ 0 mod 4` on 416 of 480 positions; at and above the floor cancellation across committees is needed almost everywhere
  (skeleton 64, `j = floor`: 16 least committees with residues 1 (×6) and 3 (×10) mod 4, plus 16 further committees `≡ 2 mod 4`, total `≡ 0 mod 4`).
- `[D]` (claim 61) One index below a committee's leading index its carries are its ten sum factors (constant term 2 each) and its `p(5 − p)` odd-chord
  difference factors (`p` the number of even `j`): even counts of terms `≡ 2 mod 4`.
- `[C]` (claim 62) The mod-4 parity law `Σ_B c_j(A_B) ≡ 0 mod 4` on `W` at and above the floor; Theorem C2 one Witt level up concerns `σ²`, not `σ`, so it does
  not give this digit. Link (C) needs it, (Tw-formal) and `T′`'s deficit below `n`. The prize is not proved.

**The fold's residue field `[P]` / `[T]` / `[C]`** (harness `experiments/o026qp_no_carry.py`, claims 63–66).
- *Picture.* The committee sum is a null that piston, tilt and defocus cannot fill (`1, y, y²` kill `σ₅`), but the points sit on the fold caustic of
  `y = c(ξ + 1/ξ)`. In the unfolded coordinate `ε = ξ + 1` two of the three invariant fields are regular and translation in `y` has a double pole; the tangent
  twist is not a coma-type aberration but the fold's own residue field, a simple pole. The remaining statement: the residue of the fold does not fill
  the null.
- `[P]` (claim 63) In `ξ` (characteristic 2, `c = 1`) the invariant fields become `ξ²/(1 + ξ)² ∂_ξ` (singular), `ξ ∂_ξ` and `(1 + ξ)² ∂_ξ` (regular); at random points
  of `GF(2^31)`, `N = 7, 9`, `D′_m = Σ ξ_k^m ∂/∂ξ_k` kills `σ₅` exactly for `m = 1` among `m ∈ [−2, 4]`, and `D′₀ + D′₂` kills it.
- `[P]` (claim 64) With `ε = ξ + 1` (`ε² = y(1 + ε)` on the fold), exactly `η = 1/ξ = 1 + y + ε`, so `D_η σ₅ = D_ε σ₅`, and `ε ∂/∂y = (1/ε + ε)∂/∂ε`, a simple
  pole at the caustic.
- `[T]` (claim 65) No extra order from the remainder: (Tw-formal) `⟺ ord(D_ε σ₅) ≥ ord σ₅`, the pair-product statement of claim 40 (sharp on 44 of 320).
- `[C]` (claim 66) (Tw-formal) as a fold statement: the residue field `ε ∂/∂y` (`ε² ∼ y` at the caustic) does not lower the order of the committee sum. A
  regular "only third-order aberrations fill the null" theorem does not exist here. The prize is not proved.

**(Tw-formal) is a theorem: the twist is the Euler derivative of `σ₅` `[P]` / `[T]`** (harness `experiments/o026qo_lift_depth.py`, claim 41). This settles the
`[C]` items "(Tw-formal)" of claims 26, 38, 42, 46, 50, 54, 58, 66 above (a later statement wins).
- *Picture.* The tangent twist is the logarithmic Euler derivative of each chord, so the twisted committee sum is the Euler derivative `x·dσ₅/dx` along the
  evaluation curve. The committee sum is palindromic, hence a series in `u = x + 1/x = T²/(1 + T)`, and in characteristic 2 a derivative never lowers the
  order of a series in `u` below its own: it keeps the order exactly when that order is odd (the sine bit of `f = A² + uB²`).
- `[P]` *Pair identity.* Over `F₂`, with `q = (k − 1)/2` (even): `x·y_k′ = x^{1−q}((x^q + 1)/(x + 1))²`;
  `y_p + y_r = (x^q + x^{q′})x^{−q−q′}(x^m + 1)/(x + 1)` with `m = (p + r)/2 = q + q′ + 1`; `x(y_p′ + y_r′) = x(x^q + x^{q′})(1 + x^{−q−q′})/(x + 1)²`. Hence
  `x(y_p′ + y_r′)/(y_p + y_r) = x(x^{m−1} + 1)/((x + 1)(x^m + 1)) = μ_m/(x + 1)`, and summing logarithmic derivatives over committees,
  `(x + 1)·x·dσ₅/dx = τ′`, i.e. **`τ = x·dσ₅/dx`**.
- `[P]` *Order.* Every `y_k = Box_k` is palindromic, so `σ₅ ∈ F₂[u]`, `u = x + 1/x = T²/(1 + T)`, `ord_T u = 2`; `df/dx = (df/du)(x + 1)²/x²`, so
  `ord_T f′ = 2·ord_u(df/du) + 2 ≥ ord_T f`, with equality iff `ord_u f` is odd. Hence `ord τ ≥ ord σ₅` for every configuration: **(Tw-formal) holds**, sharp
  exactly when `ord_T σ₅ ≡ 2 mod 4`; otherwise `ord τ − ord σ₅ = 2(i − r)`, `r = ord_u σ₅` even and `i` the least odd exponent of `u` in `σ₅` (the values 2, 6,
  10, … of claim 41 of o026qp). The "fold's residue field" of claim 66 is the Euler field along the curve.
- `[T]` `τ′ = T·x·σ₅′` exactly on 300 random configurations (`N = 5, 7, 9`): sharp on 9, all with `ord σ₅ ≡ 2 mod 4`, not sharp on 291, all `≡ 0 mod 4`; the pair
  identity on 50 random pairs (harness: 60 configurations, 20 pairs).
- *What remains for link (C):* (F′) above `3n/4` (the mod-4 parity law of claim 62) and `T′`'s Newton deficit below `n` (claim 57). The prize is not proved.

**(F′) in the palindromic coordinate `[P]` / `[T]` / `[C]`** (harness `experiments/o026qp_no_carry.py`, claims 67–70).
- `[T]` *Cherry swaps in the window* (claim 67): at 140 of the 148 window positions (at and above the floor, 72 configurations with skeleton `≥ 48`) a single
  uniform cherry swap `U + Q₁ ↔ U + Q₂` makes every orbit sum and the fixed part `≡ 0 mod 4`; at 8 no single swap does, so the window law is mostly, not
  always, a per-pair statement.
- `[P]` *The palindromic coordinate* (claim 68): every Box is palindromic, so `P(X) = R(u)`, `u = X + 1/X − 2 = T²/(1 + T)`, `R ∈ Z[u]` with coefficients `r_i`; at the
  folded level `v(u) = 2`, and Theorem A in `u` gives (F) when `(n/2)v₂(r_i) + 2i > 2i₀` for `i < i₀`, `i₀ = m₂/2` the first odd `r_i`: equivalently
  `r_{i₀−t} ≡ 0 mod 4` for `n/4 ≤ t < n/2`, `≡ 0 mod 8` for `n/2 ≤ t < 3n/4`, and so on.
- `[T]` *The `u`-profile* (claim 69; all 320 census configurations): `min v₂(r_{i₀−t}) = 1` for `t ≤ 11`, 2 for `t = 12…18`, 3 for 19–20, 4 for 21–22, `≥ 7` from 23; the
  `u`-window law (`v₂ ≥ 2` from `t = n/4 = 16`) holds with four steps of room, and the `u`-Newton condition at turn `n/2` holds on all 72 with skeleton `≥ 48`.
- `[C]` *(F′) in `u`-form* (claim 70): `v₂(r_{i₀−t}) ≥ 2` for `t ≥ n/4`, `≥ 3` for `t ≥ n/2`: the second 2-adic digit of `P` below its leading `u`-index; its natural proof
  would be the Witt (δ-ring) lift of the `u`-parity argument of o026qo claim 41. With (Tw-formal) proved, link (C) needs only this and `T′`'s deficit
  below `n`. The prize is not proved.

**The second digit of the folded sum `[P]` / `[T]` / `[C]`** (harness `experiments/o026qp_no_carry.py`, claims 71–74).
- *Picture.* At the antipode `X = −1` every chiral Box takes the value 1, so every chord of the folded committee sum vanishes there: in `u` a common factor
  `(u + 4)^{10}`, which is `u^{10}` to three binary digits. Below the leading `u`-index single carries are confined to a band of width about `3n/16`; (F′) needs
  that only from `n/4`, so the room grows with the level.
- `[P]` (claim 71) For `k ≡ 1 mod 4`, `Box_k(−1) = 1` (an alternating sum of `2q + 1` terms, `q` even), so `Box_a − Box_b = (u + 4)F_ab(u)` in `Z[u]`,
  `P = (u + 4)^{10}P₁(u)`, `P₁ = Σ_B Π_{a<b∈B} F_ab`, and mod 8 the `u`-coefficients of `P` are those of `P₁` shifted by 10.
- `[T]` (claim 72) `v₂(r_{i₀−t}) ≥ 2` from `t = 12` at level 64 (all 320 census configurations; needed from 16) and from `t = 23` at level 128 (40 nine- and
  eleven-point configurations with skeleton `≥ 96`, scratch `uprof128.py`; needed from 32): onset about `3n/16`, room 4 and 9; at 128 `v₂ ≥ 4` from `t = 39`.
- `[C]` (claims 73–74) *Band law:* `v₂(r_{i₀−t}) ≥ 2` for `t ≥ 3n/16`, which implies the window law with room `n/16`. The `Z/4` lift of the pair identity behind
  o026qo claim 41 was not derived. Link (C) needs (F′) in `u`-form and `T′`'s deficit below `n`. The prize is not proved.

**The pair identity in characteristic 0 `[P]` / `[T]` / `[X]` / `[C]`** (harness `experiments/o026qp_no_carry.py`, claims 75–78).
- `[P]` (claim 75) With `y_k` the centred Box (`k ≡ 1 mod 4`), `m = (p + r)/2` (odd), `d = (p − r)/2` (even):
  `x(y_p′ + y_r′)/(y_p + y_r) = ½[m(x^m + 1)/(x^m − 1) + d(x^d − 1)/(x^d + 1) − (x + 1)/(x − 1)]` and
  `x(y_p′ − y_r′)/(y_p − y_r) = ½[m(x^m − 1)/(x^m + 1) + d(x^d + 1)/(x^d − 1) − (x + 1)/(x − 1)]`. Proof: with `t² = x`, `y_k = (t^k − t^{−k})/(t − 1/t)`, `A = t^p`, `B = t^r`
  (`AB = x^m`, `A/B = x^d`), the numerators of `y_p ± y_r` factor as `(A ± B)(AB ∓ 1)/AB`, and `t·d/dt = 2x·d/dx` splits into the `m` part, the `d` part and the
  reflection term of `t − 1/t`. (Exact with rationals at 12 random points; re-checked by hand at three.) Over `F₂` it collapses to the sum-tree weight of
  o026qo claim 41.
- `[P]` (claim 76) `x·dA_B/dx = A_B(½Σ_{a<b∈B}[m_ab(x^{m_ab} − 1)/(x^{m_ab} + 1) + d_ab(x^{d_ab} + 1)/(x^{d_ab} − 1)] − 5(x + 1)/(x − 1))`.
- `[T]` / `[X]` (claim 77) *Derivative-parity does not reach the second digit:* below `i₀` the single carries (`v₂(r_i) = 1`) of `P`'s `u`-coefficients sit at both
  parities of `t = i₀ − i` on 250 of 320 census configurations (one parity on 28, none on 42); and `P mod 2` is not a square in `F₂[u]` in general (its `u`-order
  is sometimes odd, claim 41), so no `A² + 2B` route.
- `[C]` (claim 78) The band law (claim 73) is an order statement for the second digit, not a parity statement; link (C) needs it (or (F′) in `u`-form) and
  `T′`'s deficit below `n`. The prize is not proved.

**Bands of single carries: one committee's band is narrow, the sum's band is cross-committee `[P]` / `[T]` / `[C]`** (harness `experiments/o026qp_no_carry.py`, claims 79–82).
- *Picture.* Each committee carries its single carries (`v₂ = 1`) in a narrow band just below its own leading index, of width set by its deepest
  chord, at most `n/16` in `u`. The committee sum's leading index sits a skeleton above the committees' floors, so the sum's single carries out to
  `3n/16` (the band law, claim 73) cannot be the committees' bands: they are the second digit of a cross-committee count.
- `[P]` (79) *The band of one committee.* By Proposition B for Box chords (claim 28), a coefficient of `A_B` with `v₂ = 1` at `T`-index `j` satisfies
  `m + j ≥ ℓ_B + (ℓ_B − j)(m/2^{v_B−1} − 1)` at every turn `m`, so `ℓ_B − j ≤ 2^{v_B−1} = 2^{d_B}` (`d_B` the deepest chord level of `B`): single carries
  lie within `2^{d_B} ≤ n/8` `T`-steps, i.e. `2^{d_B−1} ≤ n/16` `u`-steps, of the leading index. `[T]` The deepest one sits exactly at `u`-depth `2^{d_B−1}`
  when present (150 random committees at levels 64 and 128); asserted on 12 level-64 committees, lifts included.
- `[P]` (80) *Reduction.* A single carry of `P` more than `n/16` `u`-steps below every committee's leading index comes only from a mod-4 sum of an even
  number of odd committee coefficients with residues summing to `2 mod 4`; so the band law is a statement about these cross-committee sums.
- `[T]` (81) *Cherry-swap pair sums* (six shapes with skeleton `≥ 48`, uniform swaps). Below the pair's first odd index, against the committees'
  leading `T`-index, the pair sum's single carries sit at depth `≤ 0` for cross level `λ = 2`, up to 16 for `λ = 1`, up to 28 for `λ = 0`, while one
  committee's band is at most 8 here. Only deep-cross swaps push carries out; the band law is not a per-pair statement. (`[X]` an earlier reading
  "single carries sit exactly at `2^{d_B−1}`" printed only the deepest one.)
- `[C]` (82) *Remaining for the band law:* the cross-committee mod-4 cancellation for shallow-cross swaps (`λ ≤ 1`) and the 8 window positions of
  claim 67, both needing several pairs at once; link (C) needs this and `T′`'s Newton deficit below `n`. The prize is not proved.

**Interference across folds has a no-tie tree formula; depth at `ζ_n` is decided by a few leaves `[P]` / `[T]` / `[D]` / `[X]`** (harness `experiments/o026qp_no_carry.py`, claims 83–92).
- *Picture.* The interference between adjacent folds, `E_m = (p_m² − p_{2m})/2`, reduces over `F₂` to one symbol, `e₂(Box)`. A Dickson
  identity splits that symbol into a sum class and a difference class that can never tie, so its order is a plain minimum over the levels of
  the 2-adic tree, written in binomials mod 2. The interference is rigid exactly when `C(N, 2)` is odd. Otherwise it follows the coset tree
  deterministically.
- `[P]` (83) `E_m = T^{2m}e₂(Box^{m′})^{2^s} mod 2`, where `2m = 2^s m′` with `m′` odd. This is checked coefficientwise for `m = 1..6` on 32 sets.
- `[P]` (84)–(85) *Dickson identity and no-tie rule.* With `t² = x`, `w = t + 1/t`, `Box_k = D_k(w)/w` and `k_a = 1 + 4j_a`:
  - `w²e₂(Box) = A² + Δ⁴`, where `A = Σ_{a<b}D_{1+2(j_a+j_b)}` is the sum class and `Δ = Σ_{a<b}D_{|j_a−j_b|}` is the difference class.
    This is the characteristic-2 shadow of claim 75's split.
  - `A` has only odd `w`-powers, so `ord_w e₂(Box) = min(2 ord A, 4 ord Δ) − 2`, with no tie possible.
- `[P]` (86) *Rigidity, elementary.* The constant term of `A/w` is `C(N, 2) mod 2`. So `ord E_m = 4m` for every `m` iff `C(N, 2)` is odd, which
  for odd `N` means `N ≡ 3 mod 4`, the `c_N = 1` case of Theorem C2. This proves o026qr claim 10.
- `[P]` (87)–(88) *Closed tree formula.*
  - `Box_{2s+1} ≡ Σ_c C(s+c, 2c)u^c mod 2`.
  - Hence `ord_w e₂(Box) = min(4c_A, 4 min_e 2^e(2c_e + 1) − 2)`, with `c_A` and `c_e` the least `c` making the counts of `C(·, 2c)`-odd pair sums
    (respectively pair differences at 2-adic level `e`) odd.
  - The levels never cancel. Equivalently, `Δ(J) = X(J₀, J₁) + (Δ(J₀′) + Δ(J₁′))²` on the coset tree.
  - Checked on 200 sets, `N = 3..13`.
- `[T]` (89) `ord_π(E_m mod 2) = 4m + 2^{1+v₂(m)}·ord_w e₂(Box)` for `m = 1..6` on 32 sets. `[X]` *(later statement)* For `m` with odd part `> 1` the step is false: at `N = 9`, `k = (173,153,229,205,169,33,13,197,17)` has `ord_π E₃ = 48` (formula 44) and `ord_π E₆ = 96` (formula 88); it fails on about 1.3% of sets for `m′ ≡ 3 mod 4`. It stands `[P]` for `m = 2^r`, by (83). This is `[P]` when `m` is a power of 2. For odd
  `m′ > 1`, the step `ord e₂(Box^{m′}) = ord e₂(Box)` is still `[T]`.
- `[P]` (90) *Tournament structure.* `v(f(ζ_R)) = (R/2)·ℓ_min + τ(Z)`, where `Z` is the set of leaves attaining `ℓ_min` and `τ(Z)` is the
  order at `X = 1` of `Σ_{r∈Z}X^r` over `F₂`. A subtree of depth `d` with least leaf `ℓ` has value in `[2^dℓ, 2^dℓ + 2^d)`. So the turn digit
  `ℓ_min` carries the 2-adic information, and the tie word `τ` is characteristic-2 data.
- `[T]` (91) *Hybrid census* at the deciding leaves of `P = σ(Box)` at `ζ_n` (17 rows):
  - There are 1 to 8 deciding leaves out of `n/2`.
  - They carry `(ℓ, Δ) = (1, 0)` at 64 and `(0, 0)` at 128, except the three deep rows, which carry `(ℓ_min, 1)` with values 72, 66 and 66.
  - Cross-committee cancellation occurs on 436 of the 751 finite leaves.
- `[D]` (92) *Reading.*
  - Claim 80's cancellation is not localised at the tie nodes, since leaf cancellation is everywhere. What localises is relevance:
    `v(P(ζ_n))` depends only on the deciding leaves and `ℓ_min`.
  - At the deciding leaves the cancellation is absent, or exactly one digit when it lifts `ℓ_min` by `n/2`.
  - A single cherry swap clears 67–86% of the sub-floor committees, never all of them.
  - This does not prove the band law (a whole-`u`-expansion statement).
- `[X]` A remark that `σ₅ = P₃P₇ + P₅²` fails in Box variables is retracted: it used uncentred power sums. With centring the identity holds on
  every trial, so o026qr claim 3 stands. The prize is not proved.

### 27.10 Theorem index for §§27.8–27.9 (at `8d33892d`) `[P]` / `[C]` / `[X]`

Harnesses: **qn** = `experiments/o026qn_bridge_excess.py`, **qo** = `experiments/o026qo_lift_depth.py`, **qp** = `experiments/o026qp_no_carry.py`;
"§27.9.k" is statement `k` of §27.9's opening list (harness qp). Notation: `G = i·B_J(ζ_{2n})`, `B_J(1 + T) = Σ c_j T^j`, `N(j) = n·v₂c_j + j`,
`λ = min{ j : v₂c_j = 1 }`, `u = x + 1/x = T²/(1 + T)`, `y_k = Box_k`, `σ₅ = Σ_B Π_{a<b∈B}(y_a + y_b)` over `F₂`. A later statement wins.

#### 1. The certificate polynomial `B_J`

- `[P]` *One polynomial* (qo 24). `G = i·B_J(ζ_{2n})` with `B_J ∈ Z[x^{±1}]` fixed by the integer lifts; `v(G) = min_j N(j)` at a unique minimiser.
- `[P]` *Content 2, char-2 model* (qo 25). `P_j = q_j + 2R_j`, so `B_J ≡ 0 mod 2` and `B_J/2 ≡ q₁q₂ + q₂R₁ + q₁R₂ mod 2`.
- `[P]` *Wronskian* (qo 27). `B_J/2 ≡ Σ_j x^{−k_j}∂_{η_j}(K_{N−1}F_N) mod 2`; `B_J/2 ≢ 0 mod 2` for `N = 5, 7, 9, 11` (computer-assisted per `N`).
- `[P]` *Top law, every odd `N ≥ 5`* (qo 28), given the §60 degree structure of the Pell forms (`[T]` 15 sets, qo 27). `B_J/2 = e_N²·D(Q)`,
  `Q = e₁e₃ε² + (e₃ + e₁e₂)ε + e₂`; the deletion pairing removes the naive tops and tail-sum dominance leaves one heaviest monomial, so
  `B_J/2 mod 2` has top power `x^D`, `D = 2Σk + 2k_N + k_{N−1} − 2k₁ − k₂`, coefficient 1; hence `λ(J) ≤ 2D(J)`. (Integer coefficient
  `2(−1)^{(N−5)/2}`: `[T]`, qo 25.)
- `[P]` *Freeze* (qo 24, 28). If `B_J/2 ≢ 0 mod 2`, then `G ≠ 0` at every `n > n*(J) = max_{s≥2}(λ − j_s)/(s − 1)` with frozen excess
  `λ − 4N − E_min` (`μ = 1`); with the top law `n* ≤ λ ≤ 2D`, so accidents of `J` lie in the window `[n₀, λ(J)]`.
- `[P]` *Cluster criterion* (qo 26; polygon form qp 27). A segment of slope `−s`, length `L` is a degree-`L` factor with all roots at valuation `s`,
  `L` a multiple of the denominator; an accident at level `n` needs a segment of slope `−1/n` (a kink). On the fold tree (qo 42): the cluster is one
  Galois orbit, totally ramified of degree `n`; Hasse recentring reads distances; closeness `= Σ_cluster(distance − 1)`; `B_J(1/x) = −B_J(x)`,
  so `B_J/2 mod 2 ∈ F₂[u]` and `λ = 2·ord_u` is even.
- `[P]` *(O) off kinks* (qo 33). `φ(m) = min_j(m(v₂c_j − 1) + j)` is nondecreasing (content 2); at a collision-free fold whose two levels are not kinks
  the excess does not rise and nonvanishing passes up a level.
- `[P]` *Half-turn lemma* (qo 34; for any `f ∈ Z[X^{±1}]` at turn `m`, qp 55). `τⁿ = −2w`, `v(w − 1) = n/2`; the kink pair cancels by exactly `n/2`;
  if `o*` (least offset `≤ n/2` of odd count) exists then `G ≠ 0`, `v(G) = N_tie + o*`. Exact zeros: `v(ζ_{2n}^m + 1) = m` ticks, `m < n` (qo 36).
- `[P]` *Antipodal-pair law, lower bound* (qo 37). On the antipodal locus `G_N = ±Π_pairs(2 − η_a²)²·G_s(singles)`, so `(xᵐ + 1)^{e_m} | B_J` with
  `e_m ≥ (5 − s)/2` for `s ∈ {1, 3}`. `F₂` handle: `ord_{x=1}(Q/2 mod 2) = λ − Σ m·e_m`. (Exact law `e_m = 2, 1, 0, 0`: `[T]`.)
- `[P]` *Derivative lemma, `s = 3`* (qo 39). `i·x·B_J′(ζ_{2m}) = Σ_a Δ_a·Π_{b≠a}(−f_b²)·D_a`; least term attained an odd number of times `⇒ e_m = 1`.
- `[P]` given the five-point derivative lemma `v(D_a) = m + 20 + E_ss + 2E_as` (`[T]`, qo 40): least `E_as` attained an odd number of times `⇒ e_m = 1`.
- `[P]` *Regularity* (qo 31–32). The accident predicate is regular for each `N`; accident levels are ultimately periodic. (Automaton astronomical.)

#### 2. Link (C)

- `[P]` *Theorem A* (§27.9.1; polygon form qp 27). If `N(j) > m₂` for all `j < m₂`, then `v(f(ζ_{2n})) = m₂`.
- `[P]` *Proposition B, Corollary T* (§27.9.2–4). One committee: `c_{ℓ_B}` odd, `N(j) ≥ ℓ_B + (ℓ_B − j)(n/2^{v_B−1} − 1)`;
  `min_{j<m₂} N(j) ≥ floor + 3n/4`, so `v(S₁) = m₂` below `3n/4` (re-derives (T)); beyond, (C) reduces to congruences on `c_j(S₁)`.
- `[P]` *Witt split* (qp 7–8). `S₁ = T^{10}(σ² + 2W)`, `W = W_sign − e₂(A)`; (C) holds once `σ²` is carry-free and `v(W) > v(σ²) − n`.
- `[P]` *Theorem C2* (qp 12). In any commutative `F₂`-algebra `σ₅ = 0` for even `N`, and `e₂ = c_N·σ₅²`, `c_N = ((N − 5)/2) mod 2`, for odd `N ≥ 5`;
  in characteristic 0 `e₂(A) = c_Nσ² + 2F`.
- `[P]` *Cherry restriction, δ-ring* (qp 16, 19–22). `σ = −σ₀ + eR + 2Y`; `W = δ(σ)`; away from ties (C_sign) at `N` reduces to `N − 2` plus `[C]` `v(e²δ(R)) > v(σ²) − n`.
- `[P]` *The twist chain* (qp 23–24, 34–36). Point and chord twists; (C) `⟺ v(φ(σ)) = 2v(σ)`, which follows from (F) and (Tw); (Tw) is one polynomial
  `T′ = (σ(Box(x)²) − σ(Box(x²)))/2`; mod 2 a square and a derivation.
- `[P]` *Box-chord Proposition B* (qp 28). `Box_a − Box_b = X^{−h_a}·((X^{Δk/2} − 1)/(X − 1))·(X^{(k_a+k_b)/2} + 1)`; hence **(F′) below `3n/4`**, and (F) in
  the same window as (T). At turn `n/2` the Newton condition reads `v₂c_j > 2(m₂ − j)/n` (qp 59).
- `[P]` *Pair recursion* (qp 43–44, 48, 53). `σ₅(N) = σ₅(N − {a, b}) + C_ab`, `τ′(N) = τ′(N − {a, b}) + C^τ_ab` (even sets vanish by C2); induction on
  tie-free pairs with the block inequality; rest-dominant reduction.
- `[P]` **(Tw-formal)** (qo 41). The twist is the Euler derivative `x·dσ₅/dx`; `σ₅ ∈ F₂[u]` and `f = A² + uB²` give `ord f′ ≥ ord f`, with equality
  iff `ord_u f` is odd. Settles the `[C]` (Tw-formal) items of qp 26, 38, 42, 46, 50, 54, 58, 66.
- `[P]` *Residue field, palindromic coordinate* (qp 63–64, 68). `η = 1 + y + ε`, `ε∂/∂y = (1/ε + ε)∂/∂ε`; `P(X) = R(u)`, `R ∈ Z[u]`.
- `[P]` *The `u = −4` factor* (qp 71). `Box_k(−1) = 1` for `k ≡ 1 mod 4`, so `Box_a − Box_b = (u + 4)F_ab(u)` and `P = (u + 4)^{10}P₁(u)`.
- `[P]` *Pair identities* (qp 75–76). `x(y_p′ ± y_r′)/(y_p ± y_r) = ½[m(…) + d(…) − (x + 1)/(x − 1)]`, `m = (p + r)/2`, `d = (p − r)/2`; and
  `x·dA_B/dx = A_B(½Σ_{a<b}[…] − 5(x + 1)/(x − 1))` in characteristic 0; over `F₂` the sum-tree weight of qo 41.

#### 3. The squeeze

- `[P]` *Units* (qn 11a–c). `G`, `T_S`, `Vand(η_S)` lie in `L⁺`; given the five-point lemma, `v(λ_S) = 4N + n − 20 ≡ 0 mod 8`;
  `G = −(c·S₁ + X_even + X_odd) + rem`. Also (qn 15–18): `D₅` Cauchy–Binet, `v(G) = ½v(ΣT_S²)` for `2·excess < n`, `v(D₅) = 2v(S₁)`.
- `[P]` *Newton squeeze* (qn 22). For `n > j_B`: `u(n) = d(J) = j_B − j_S − (4N − 20)`.
- `[P]` *Translation kills `Q`; char-2 form* (qn 23–24). `D₀Q = 0`; `Vand(η_S) = Vand(y_S)·Π(1 + y_ay_b)/(y_ay_b)`; `d ≥ 0` iff the `w`-weighted
  committee sum cancels as far as the `s`-weighted one. Lucas weight: `j_S = w(A_S)` (qn 26).
- `[P]` given an odd least tier: `d(J) = 0` exactly (qn 27).
- `[P]` *Frobenius forms* (qn 29a, 29c). `Y_k² = x·η_k`, `Vand(η_S) = x^{−10}Vand(Y_S)²`; reflected chords under a double move.
- `[P]` *`R5 = p^{20} + (weight ≥ 28)`* (qn 30a–c). `R5` closed form (392 terms, `R5(u, …, u) = (1 + u)^{20}`); so `ord R5 = 20` on every five-point set
  `≡ 1 mod 4`: the characteristic-2 five-point lemma. Taylor weights: first order `≥ 24`, order `m`: `≥ 20 − 4(m − 2)`.
- `[P]` *Pair law* (qn 30d–e, 31). `δ_r ≥ 2^{L+1}` for every double move; halving lemma `ord(R − 1) ≠ 2^{λ+1} − 1` for `λ ≥ 1`; given `δ_a ≠ δ_s`,
  `d_pair ≥ 0`, `≥ 4` when the reflected chords resolve.
- `[P]` *The pair law's hypotheses* (qn 32a–b). Cherry-swap energy: deciding swaps have `λ ≥ 1`, so `d_pair ≥ 0` on every cherry-swap-decided pair with
  no `[T]` input; single-point moves with an odd top count: `δ_a = 2^L − 2^{μ*+2}`, the Vandermonde resolves, `d_pair = 0`.
- `[P]` *`μ = (0, 0, 1, 1)` single moves with `A₁ = λ`* (qn 33a). `δ_a = 4(2^λ + 2^{A₂} − 4)`, `4(2^{λ+1} − 2)`, `4(2^{λ+1} − 4)` for `A₂ <, =, > λ`;
  `δ_s − δ_a = 12, ≥ 6, 12`; so `d_pair = 0`.
- `[P]` *Alignment parity bit* (qo 43). `ord_T S = 20 + 4·ord_u σ₅`; `d ≥ 0 ⟺ ord_u D(Q) ≥ 2·ord_u σ₅`; `E_min ≡ 0 mod 8`, so skeleton `≡ 4 mod 8`
  `⟺ ord_u σ₅` odd `⟺` (Tw-formal) is sharp.
- `[P]` **`D(Q) = R²`** (qo 44). `η_k = u·y_k²` and Frobenius give `R = (x + 1)·Σ_j x^{−(k_j+1)/2}(∂_jQ)(y)`; `[T]` `R = (x + 1)²·Q(y)′`.
- `[P]` *Reflected chords factored* (qo 46). `a_B = c^{10}V_ξ(B)·Π(1 + s^{−(k_a+k_b)})`, each committee keeping its order.

**Also `[P]` in §27.8 (lift side).** Channel lemma, `u ≡ skeleton mod 8`, at most `N − 1` steps given the flag law (qn 8–10); window lemma, lift
twist (qo, lift-flag block); orientation dichotomy, symmetries `σG = −G`, `τG = κG = G` (qo 14–16); pulling series, unitarity (qo 17); gap identity, Catalan
Kummer (qo 19); orientation-flip lemma, half nonvanishing by induction (qo 20–21); trichotomy (qo 23); Smith form, zone folding (qo 29);
`G ∈ μ·L` (qo 30); the `F₂` filter across a lift (qo 33).

#### Open

- `[C]` *Doubly cancelling kinks* (qo 34, 36, 38): why the offset-`n/2` group cannot be odd while every smaller offset is even.
- `[C]` *(F′) band law* (qp 62, 70, 73–74, 78): `v₂(r_{i₀−t}) ≥ 2` for `t ≥ 3n/16` (second digit of `P` below its leading `u`-index).
- `[C]` *`T′` deficit below `n`* (qp 57–58).
- `[C]` *The squeeze as (Γ) for `Q`* (qo 44–46): `ord_T Q(y)′ ≥ ord_T σ₅ − 2`; 32 of the 36 extra on misaligned sets unexplained.
- `[C]` *The group bound after the pair* (qn 32c, 33b): every tie group of the tournament (families and split-cherry cubes, up to four components) and
  every split-cherry cube keeps its `w`-sum at or above the least level's final `s`-order (`[T]` on 87 sets; `d − d_pair = −16` at `N = 9` is one such group).
- `[C]` *`μ = (0, 0, 1, 1)` single moves with `A₁ ≠ λ`* (qn 33): all 17 deciding moves at `N = 9` have `A₁ = λ`; without it `δ_a ≥ δ_s` occurs.
- `[C]` / `[D]` *Antipodal law "only if"* (qo 37–40): at `s ≥ 5` it is CORE2 for `s` points; tied `s = 3` and the `s = 1` second derivative open.
- `[C]` *Birth levels* (qo 24, 28; §27.8 "What remains"): freeze by the second level `n* < 2n₀`; a seed birth bound `B(n)` linear in `n`.
- `[C]` *(U_lin)* (§27.8 "What remains"): on half-byte seeds, `u ≤ c·n`.

**`[X]` routes closed:** `2n − 16` for all `N` and `u ≤ n + 4` (fail at `N ≥ 11`, qn 6); Gauss-sum/Arf form (third differences nonzero, qn 10);
`u` as a carry of `σ₅` (qn 5); Plücker and block-spin for `u` (weighted terms break it; flag collapses, qo lift-flag block); Gram/Hankel/Padé (square-ratio law fails, qn 15–20); APWW
2-decimation (no recursion, qn 21); Smith/zone folding/Fox (reduce to `v(G)`, qo 29); square class (invariants free, qo 30); cherry-tree automaton
(same tree, different values, qo 32); dividing out exact zeros (still doubly cancelling, qo 36); Witt-tie lemma as reduction (circular at a tie,
qp 20); derivative parity for the second digit (qp 77); the (Tw-formal) template for `D(Q)` (every `F₂[[u²]]` element is a derivative, qo 43);
`R` as the geometric sum with `w_B = 1` (32 deeper, qo 46).

The prize is not proved.

### 27.11 One polygon across all folds: the fold is FRI, and depth is a tournament on diameters `[P]` / `[T]` / `[C]`

(Harness `experiments/o026qr_moment_collapse.py`, claims 7–11. The prize is not proved.)

**Picture.**
- *The fold is an FRI round.* The certificate is one integer polynomial, and the fold `f(x) ↦ f(x²)` is a ring map, so it commutes with
  every lens (`F₂[x]`, mod `2^k`, each `ζ_{2n}`). One FRI round writes `f(ζ_R) = f_even(ζ_{R/2}) + ζ_R·f_odd(ζ_{R/2})`.
- *Mod 2 is the AIR.* The constraint that sees no fold is the moment identity `σ₅ = P₃P₇ + P₅²`. Everything else lives in the 2's of the
  doubling formulas: `2cos 2θ = (2cos θ)² − 2`, `sin 2θ = 2 sin θ cos θ`, `cot θ − 2cot 2θ = tan θ`. A 2 is a binary digit, a sign is
  a carry, and tan is the fold-difference of cot.
- *Depth is a tournament on diameters.* Fold the polynomial to the bottom of the FRI tree. What remains are the antipodal differences
  `C_r − C_{r+R/2}` of its coefficient classes: ordinary integers, one per diameter of the `R`-gon. The cyclotomic depth is a binary
  tournament on their 2-adic valuations. Climbing a fold doubles the value, and a tie costs exactly one tick at that level.
- *What is invisible at level `n` is visible one fold down,* as an equality of two valuations.

**Results.**
- `[P]` (11) **Tropical FRI.** For an integer polynomial `f` and `R ≥ 4`, let `a = v(f_even(ζ_{R/2}))` and `b = v(f_odd(ζ_{R/2}))`. Then
  `v(f(ζ_R)) = 2·min(a, b)` if `a ≠ b`, and `2a + 1` if `a = b`.
  - *Proof.* Valuations double up one level. Write `ζ_R = 1 + π`, so `f = (A + B) + πB`. On a tie the residue field `F₂` forces
    `v(A + B) ≥ 2a + 2`, while `v(πB) = 2a + 1`.
  - *Consequence.* `v(f(ζ_R))` is a binary tournament on the `R/2` integers `ℓ_r = v₂(C_r − C_{r+R/2})`, read along the exponent bits.
    It is checked against the norm on 160 polynomials, `R = 4` to `32`.
  - *Corollaries.*
    - `G ≠ 0` iff some diameter difference of `B_J` is nonzero.
    - A tie at height `h` costs `2^{L−1−h}` ticks; at `h = 0` this is the half-turn lemma's `n/2`.
    - For `n > λ(J)`, `v(G) = n + λ`, which is the freeze.
    - Two full turns (`v ≥ 2n`) iff every diameter difference is `≡ 0 mod 4`, iff `λ(J) ≥ n`, which is the cluster criterion.
    - No cancellation exists beyond the `+1` tie rule.
- `[P]` (9) **Interference digits.** In the Hankel glued across adjacent folds (`p_{2m} = p_m² − 2E_m`), an interference term of order `e`
  carries `2^e`. The largest order is `C(r, 2)`, so the glued object is exact mod `2^{C(r,2)+1}`: one binary digit per pair (10 for a
  five-point committee).
- `[T]` (10) **Rigid noise.** The interference symbols `E_m` have `π`-order exactly `4m` on every set when `C(N, 2)` is odd. When it is
  even (`N = 5, 9`) they cancel and depend on the set.
- `[P]` / `[T]` (7, 8) **Areas on the tree.**
  - `σ₅` is the shoelace area of the moment arrows `(w³, w⁷)`. It adds up node by node over the 2-adic tree.
  - Three atoms enclose area `s·((w₁w₂w₃)³ + s³e₂(w³))`, with `s` their centroid offset.
  - `[T]` Ties of the minimal node are exactly the top split together with the first odd|odd split inside the even child. These are the
    three-atom configurations.

- `[D]` *Relation to claim 29.* The tournament is the negacyclic picture written fold by fold. Its leaves are the coefficients of
  `f mod (x^{R/2} + 1)`, and `Z₂[ζ_R] = Z₂[x]/(x^{R/2} + 1)` reduces mod 2 to `F₂[x]/(x + 1)^{R/2}`. So
  `v(f(ζ_R)) = (R/2)·cont₂(f mod x^{R/2} + 1) + ord_{x+1}(primitive part mod 2)`.
  - The `+1` tie rule is a per-fold reading of this, and zone folding is its polyphase step.
  - The Fox `[X]` there still applies: an obstruction must reach precision `v(G)`.
  - What is new is the exact per-fold tie cost and the dictionary to FRI, not a new source of depth information.
- `[C]` **What remains, as one integer statement.** In the birth window `n₀ ≤ n ≤ λ(J)` (linear in `n₀` by the top law, `λ ≤ 2D`), some
  diameter difference `C_r − C_{r+n}` of the certificate has small 2-adic valuation, layer by layer in the Witt digits. R1 (doubly
  cancelling kinks) is then a forbidden pattern of leaf valuations. The prize is not proved.

**Status of addendum 4.**
- *New `[P]`:*
  - The fold in closed form: a point is its parent squared plus `T` times a sine squared. The chord law `y_a + y_b = D_{a−b}·y(parent(a+b))`.
    The product law (even half at the sum, odd half at the difference).
  - The `θ`-calculus, with the cascade `def = 2·def + 1` and the parallelogram rule.
  - The quad lemma, and the exact five-point law (equality iff quad plus midpoint single).
  - The generic-order theorem: skeleton `≤ W − 1` on every GP configuration.
  - The twin-product identity, the certificates C1 and C\*r, and Theorem 22.2.
  - The restriction ideal (Lemma 24.1), the lower half of the cherry floor for every number of points (Theorem 24.2), and its sharp form: the
    committees splitting an odd number of cherries cancel exactly, and `ord σ_r ≥ e_C` with equality iff the closed count `n₀` is odd
    (Theorem 24.3).
  - **Theorem U: the square-wave law for seven points.** It has two independent proofs:
    - §26, by hand: square-root jets on the 2-adic tree, with cherry dominance, three tie shapes and the angle defect;
    - §25, computer-assisted: certificates, a stabilisation lemma and the 1,450,650 compressed tries.
- *New `[T]`:* the square-wave law fails at `N = 9` (explicit counterexamples, §24). So lemma (S) is per `N`, and seven is the last case where
  the plain law holds.
- *New `[M]`:* the two-half shape of the law at `N = 5, 7` (§23).
- *New `[P]` (§27):* the fold lemma, the tie lemma on the 2-adic tree, the nine-point area form and its leading term (Theorem 27.5),
  the peeling step, and the code-level floor at nine points.
- *Open:*
  - the upper half of the cherry floor for `N ≥ 9` (§27.6 lists the remaining steps);
  - lemma (U) and the carries.
- *New `[P]` (§27.5e):* the block gain law C1, and the dilation theorem for facet sums at every odd `N` (Theorem 27.11, harness
  `experiments/o026qi_dilation_every_odd_n.py`).
- *New `[P]` (§27.5f):* the uniform law `ord σ₅ ≤ e_face + W_even − 1` in the basic model of two perfect cherry trees and one lone point
  (Theorem 27.14, harness `experiments/o026qj_two_tree_cap.py`). In general it stays `[C]`.
- *New `[P]` (§27.5f):* for every configuration with `N` odd (cherries in any trie and any odd number of lone points),
  `ord σ₅ = m* ≤ e_C + W_even − 1` whenever the least family is attained an odd number of times (claims 20–25 of o026qj). With one lone point,
  even ties resolve within the bound apart from two narrow `[T]` cases.
- *New `[P]` (§27.5f):* with one lone point and any trie of cherries, the least refined family satisfies `m* − e_C ≤ W_even − 1`
  (Theorem 27.16, harness `experiments/o026ql_general_trie.py`). One-class subset sums are weighted code weights, and the odd-led cascade is
  paid exactly at the recursion's `∩` term.
- *New `[P]` (§27.5e):* the exact square law `G_k(2J) = Φ_k(J)²`; the parity rule R(k) at `k = 1` for both parities (the twist identity and
  the bit-0 lemma); and Theorem 27.15: `σ₅` dilates at every odd `N`, given clean condensation pairs (C-a), which are `[C]` (harness
  `experiments/o026qi_dilation_every_odd_n.py`, claims 9–10).
- *New `[P]` (§27.5g):* the Artin–Schreier coordinate. The minors `G_k` and `Φ_k`, and every further fold, are values of one series at
  `ε = π^{−1/2}, π^{−1/4}, …`, and at `ε = 0` sits the geometric Schur minor `s_{δ_m}(x^K)/V(x^K)`, which folds by Frobenius. The direction
  twist lemma shows the odd-led extra `2^{t+1} − 1` is the paired twist `ηη′`, present exactly when `N` is odd (harness
  `experiments/o026qm_direction_twist.py`).
- *New `[P]` (§27.5g):* a Lucas formula for the geometric minor at every `K`, and Theorem 27.17: with one lone point, `σ₅` dilates whenever the
  least family is attained an odd number of times and split committees lie above it, because `value(2F) = 2·value(F) + u(F)`. *New `[X]`:*
  (Γ-par), and the power-of-2 form of the escaped zero pair.
- *New `[P]` (§27.5f):* Theorem 27.21. The uniform law in its original `ẽ`-form, `ord σ₅ ≤ ẽ + W_even − 1`, holds for every odd `N` whenever the
  least family is attained an odd number of times; a protector cherry pays for the gap between the cherry floor and the closed floor.
- *New `[P]` (§27.5g):* Theorem 27.19. `σ₅` dilates for every odd `N` and every trie whenever the least family is attained an odd number of
  times: family values double exactly, except for one extra unit per genuine odd-led weight, and a least family has at most one of those.
- *New `[P]` (§27.5h):* the Box side is a Lucas word (the Dickson injection form), only even twist counts set the order, and Galois acts on the
  twist count as the binary superset sum. (Γ) holds at `m = 2, 3` for every `K` (Theorem 27.18), by a norm identity. *New `[T]`:* the binary
  core of the uniform law at `m = 5`, through the flip word.
- **The prize is not proved.**
