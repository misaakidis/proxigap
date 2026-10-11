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

*Harness `experiments/o026qe_fold_halves.py` (about 2 min); sections 18–24. The model is that of addenda 2–3: `x = 1 + π` over `F₂[[π]]`, `T = x + 1/x`, all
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

**Status of addendum 4 (so far).**
- *New `[P]`:*
  - the fold in closed form: a point is its parent squared plus `T` times a sine squared; the chord law `y_a + y_b = D_{a−b}·y(parent(a+b))`;
    the product law (even half at the sum, odd half at the difference);
  - the `θ`-calculus with the cascade `def = 2·def + 1` and the parallelogram rule;
  - the quad lemma and the exact five-point law (equality iff quad plus midpoint single);
  - the generic-order theorem: skeleton `≤ W − 1` on every GP configuration;
  - the twin-product identity, the certificates C1 and C\*r, and Theorem 22.2 for non-accidental configurations.
- *New `[M]`:* the two-half shape of the law at `N = 5, 7` (§23).
- *New `[T]`/`[P]`:* the square-wave law fails at `N = 9` (explicit counterexamples), and the restriction ideal (Lemma 24.1) explains why seven is the last good case.
- *New `[P]`:* the lower half of the cherry floor for every `|K|` and `r` (Theorem 24.2). The upper half `ord σ_r ≤ ẽ + W − 1` is `[T]` on all samples and is the uniform-in-`N` statement that remains.
- *Not proved here:* the square-wave law on non-GP accidental seven-point configurations (a computer-assisted fold-certificate proof is under
  independent verification and will be recorded with its status), uniformity in `N`, (S), (U). **The prize is not proved.**
