# PRIZE ROUND 629 — **CLAUSE 2 AND `W` PROVED**: the certifier law's value clause `val(j) = j + hb` and the wrap parity `W = [t = a+1]` are now theorems, by a four-piece split of the second digit — **the count part dies mod 4 by a ring pushforward, the bulk and the pair-triples die by two fixed-point-free involutions and the ternary avoidance, and the whole value is paid by the ONE family of triples that carry exactly one defect point**, whose count is a `d`-term arithmetic progression; with the root residuals `Ξ ≡ Θ ≡ ⌊3β/2^a⌋` cancelling by a ternary-shadow parity lemma `Ψ(n,γ) ≡ 1+γ`

**2026-08-28. The two measured statements of R628 §5, proved.** R628 measured the certifier law
(kernel window, `val(j) = j + hb`, `CERT = 3·H̄`) and its root corollary (`W = [t=a+1]`) at four
conductors. This round proves both, and the proof is short because the right split exists: the
second digit's class sum has four pieces, three vanish for structural reasons, and **the fourth —
triples carrying exactly one of the two defect points — is the entire value**. R624's *source
principle* ("the defect's second record pays, the flat bulk pays nothing") is thereby a theorem in
the general case, not a complement-class computation. Machine check of every lemma:
`experiments/r629_lemmas.py` (zero failures; `h = 16/32/64`, plus the sub-lemmas to `h = 4096`).

---

## 0. Statements

Fix `h = 2^κ`. A co-ball habitat member is `S = ℤ/h \ (B \ P)` with `B = β + 2^aℤ` a ball of scale
`a` (`1 ≤ a ≤ κ−2`), `P = {p, p'}` a pair inside one half-ball `H` of `B` (`hb` = the half-ball
index = `bit_a` of its points), `d = p' − p`, `t = v₂(d)` (so `a+1 ≤ t ≤ κ−1`), `g = 2^t`. Write
`C = ℤ/h \ B` for the co-ball and `m = |S| = h − h/2^a + 2`. The second-digit (`[LIN]`) system is

> `Σ_i deg[r][i]·ε_i = δ_r/2 + K_r` (`r ∈ ℤ/h`),  `δ_r = #{T : ΣT ≡ r (h)}`, `K_r = #{T : ΣT ≡ r (h), ⌊ΣT/h⌋ odd} mod 2`,

and the value of the class `(g, ρ)` is `V(g,ρ) = Σ_{r ≡ ρ (g)} (δ_r/2 + K_r)`.

> ### **THEOREM 1 (clause 2).** `V(2^t, 3β + 2^a j) ≡ j + hb (mod 2)`.
> ### **THEOREM 2.** `W := Σ_r K_r ≡ [t = a+1] (mod 2)`; and `C(m−1,2)`, `C(m,3)/2` are even, so the root certificate's value is `C(m,3)/2 + W = [t = a+1]`.

With R625's kernel-window theorem (clause 1), Theorem 1 is the certifier law: the certifiers are
`ρ ≡ 3x (mod 2^{a+1})` for `x ∈ H̄`. Theorem 2 is the root corollary. **Layer 4 is complete on the
habitat**: `t = a+1` (and the degenerate class, §8) dies at the root; `t > a+1` dies at
`2^{t−a−1} ≥ 1` window classes.

## 1. The master split `[P]`

`Σ_{r≡ρ(g)} δ_r = π_g(𝒟)_ρ`, where `𝒟 ∈ ℤ[ℤ/h]` is the record `e₃(S)` and
`π_g : ℤ[ℤ/h] ↠ ℤ[ℤ/g]` is the ring surjection. So

> ### `V(g,ρ) = \underbrace{π_g(𝒟)_ρ/2}_{\text{count part}} + \underbrace{𝒲_ρ}_{\text{wrap part}}`, `𝒲_ρ = #\{T ⊆ S : ΣT ≡ ρ\ (g),\ ΣT ∈ [h,2h)\} \bmod 2`

(using `⌊ΣT/h⌋ ∈ {0,1,2}`, so `⌊ΣT/h⌋` is odd exactly on the middle band `[h,2h)`).

## 2. The count part dies `[P]`

**Lemma 1 (pushforward).** `π_g(𝒟) = 𝒟(π_g f)`, where for any `F` the record is defined by Newton,
`3𝒟(F) = F(γ(F) − σ₂F) + σ₃F` with `γ(F) = (F² − σ₂F)/2`.
*Proof.* `π_g` is a ring map commuting with every `σ_c` (both multiply exponents) and hence with `γ`;
`ℤ[ℤ/g]` is torsion-free. ∎

**Lemma 2 (the explicit pushforward).** With `N = h/g`, `L = β + 2^aℤ/gℤ` (`|L| = ℓ = 2^{t−a}`),
`ρ₀ = p \bmod g`:  `F := π_g(f) = N(Z_g − 𝟙_L) + 2y^{ρ₀}`.
*Proof.* Every class mod `g` meets `ℤ/h` in `N` points; `B` meets exactly the classes of `L`, in `N`
points each (so those classes are emptied); `p ≡ p' (mod g)` because `g = 2^t \| d`. ∎

**Lemma 3.** `π_g(𝒟) ≡ 0 (mod 4)` — for every class `ρ`, not only the window.
*Proof.* Two cases; both use `σ₂Z_g = 2·𝟙_{2ℤ/g}`, `σ₂𝟙_L = 2·𝟙_{2L}` (the map `L → 2L` is 2-to-1
because `g/2 ∈ 2^aℤ`), `σ₃𝟙_L = 𝟙_{3L}`, `𝟙_L·y^{ρ₀} = 𝟙_{2β+2^aℤ}` and `𝟙_L·y^{2ρ₀} = 𝟙_{3L}`.
*(i) `t ≤ κ−2`, so `4 \| N`.* Then `F² ≡ 4y^{2ρ₀}` and `σ₂F ≡ 2y^{2ρ₀} (mod 8)`, hence
`γ(F) ≡ y^{2ρ₀}` and `γ(F) − σ₂F ≡ −y^{2ρ₀} (mod 4)`; with `F ≡ 2y^{ρ₀} (mod 4)` this gives
`F(γ−σ₂F) ≡ −2y^{3ρ₀}`, while `σ₃F ≡ 2y^{3ρ₀} (mod 4)`. They cancel.
*(ii) `t = κ−1`, `N = 2`.* Write `F = 2G`, `G = Z_g − 𝟙_L + y^{ρ₀}`. Then `3𝒟 = 4G³ − 6Gσ₂G + 2σ₃G
≡ 2(Gσ₂G + σ₃G) (mod 4)`, so the claim is `G³ ≡ σ₃G (mod 2)`. Mod 2, `σ₂Z_g = σ₂𝟙_L = 0`, so
`G² = y^{2ρ₀}` and `G³ = Z_g + 𝟙_{L+2ρ₀} + y^{3ρ₀} = Z_g + 𝟙_{3L} + y^{3ρ₀} = σ₃G`. ∎

So **`V(g,ρ) = 𝒲_ρ`**: the value is pure wrap.

## 3. The band calculus `[P]`

Everything below uses one lemma and the fact that `h/2 ≡ 0 (mod g)` (as `t ≤ κ−1`), so **flipping
the top bit of a point never changes a triple's class mod `g`** — and `C` is stable under
`x ↦ x ⊕ h/2` because `h/2 ∈ 2^aℤ`.

> ### **Lemma 4 (band crossing).** Let `Σ, Σ+d' ∈ [0,3h)` with `0 < d' ≤ h`. Then **exactly one** of `Σ, Σ+d'` lies in `[h,2h)` ⟺ `Σ \bmod h ∈ [h−d', h)`.

*Proof.* If `Σ ∈ [0,h)`: the other is in the band iff `Σ ≥ h−d'`. If `Σ ∈ [h,2h)`: the other leaves
the band iff `Σ ≥ 2h−d'`. If `Σ ∈ [2h,3h)`: neither is in the band, and `Σ mod h ≥ h−d'` would force
`Σ+d' ≥ 3h`. ∎

Split the triples of `S` by `k = |T ∩ P|`. In each piece, one flip is available:

| piece | the flip | `d'` | Lemma 4 gives |
|---|---|---|---|
| `k=0`, three distinct residues mod `h/2` | flip the top bits of the two smallest-residue points | `h` | *always* exactly one |
| `k=0`, `T = {u, u⊕h/2, z}` | flip `z`'s top bit | `h/2` | `(2u+ζ) \bmod h ∈ [0,h/2)` |
| `k=1`, `x,y` distinct residues | flip the top bits of `x,y` | `h` | *always* exactly one |
| `k=1`, `{x,y} = {u, u⊕h/2}` | swap `z = p ↔ p'` | `d` | `(2u + h/2 + p) \bmod h ∈ [h−d,h)` |
| `k=2`, `T = {p,p',z}` | flip `z`'s top bit | `h/2` | `(p+p'+ζ) \bmod h ∈ [h/2,h)` |

(`ζ = z \bmod h/2`; `R := \{r ∈ [0,h/2) : r \not≡ β\ (2^a)\}` indexes the residues of `C`.)

**The two "always" rows contribute 0.** Fixing the residues, the four choices of the two flipped
bits form two orbits: the equal-bit orbit shifts `Σ` by `±h` and contributes `1`; the mixed orbit
shifts by `0` and contributes `0`. So each *(residue data, remaining data)* contributes exactly `1`,
and the remaining data comes in pairs — the third point's own bit (`k=0`), or the choice `z ∈ P`
(`k=1`). **Even count ⟹ 0.** ∎

## 4. `k=2` dies by ternary avoidance `[P]`

By the table, the `k=2` contribution to `𝒲_ρ` is `#\{ζ ∈ R : (P+ζ) \bmod h ∈ [h/2,h),\ P+ζ ≡ ρ\ (g)\}`
with `P = p+p'`. The class condition forces `ζ ≡ ρ − P (mod 2^a)`; on the window `ρ ≡ 3β` and
`P ≡ 2β (mod 2^a)`, so `ζ ≡ β (mod 2^a)` — i.e. `ζ ∉ R`. **The count is empty.** ∎

*This is R625's avoidance mechanism in one line: the window class pulls the third point back into
the very ball that was removed.*

## 5. `k=0` dies by a second involution `[P]`

The surviving `k=0` piece is `#\{(u,ζ) ∈ R×R,\ ζ ≠ u : (2u+ζ) \bmod h ∈ [0,h/2),\ 2u+ζ ≡ ρ\ (g)\}`.

**The involution.** `ι : u ↦ u ⊕ h/4` (available since `a ≤ κ−2`, so `2^a \| h/4`) preserves `R`,
preserves the class (`2u` moves by `±h/2 ≡ 0 mod g`), and **flips** the condition (`(2u+ζ) mod h`
moves by `h/2`). It is fixed-point-free on `𝒮_ρ := \{(u,ζ) ∈ R×R : 2u+ζ ≡ ρ (g)\}`, so exactly
half of `𝒮_ρ` satisfies the condition.

**The diagonal.** `ι` does not preserve `\{ζ ≠ u\}`; the correction is
`#\{u ∈ R : 3u ≡ ρ (g),\ 3u \bmod h ∈ [0,h/2)\}`, which on the window is **empty**: `3u ≡ ρ ≡ 3β
(mod 2^a)` forces `u ≡ β (mod 2^a)`, i.e. `u ∉ R`. (Avoidance again.)

**The half.** `#\{ζ ∈ R : ζ ≡ c\ (g)\} = N/2` if `c \not≡ β (2^a)` and `0` otherwise; on the window
`ρ − 2u ≡ β (2^a) ⟺ u ≡ β (2^{a−1})`, so
`|𝒮_ρ| = (N/2)·(h/2 − h/2^a) = (N/2)·2^{κ−a}(2^{a−1}−1)`. For `a = 1` this is `0`. For `a ≥ 2` its
2-adic valuation is `2κ−t−a−1 ≥ 2` (because `t ≤ κ−1`, `a ≤ κ−2`), so `|𝒮_ρ|/2` is even. **0.** ∎

## 6. `k=1` is the whole value `[P]`

By the table the surviving `k=1` piece is
`#\{u ∈ R : v := (2u + h/2 + p) \bmod h ∈ [h−d,h),\ v ≡ ρ\ (g)\}`.

*The bijection.* As `u` runs over `[0,h/2)`, `2u` runs once over the even residues mod `h`, so `v`
runs **once** over every residue of the parity of `p`.

*The class.* `[h−d,h)` is `d` consecutive residues and `g = 2^t \| d`, so exactly `d/g` of them
satisfy `v ≡ ρ (g)`, and `d/g` is **odd**. All of them have `v ≡ ρ ≡ β ≡ p (mod 2)`, so each yields
one `u`.

*The membership.* `u ≡ β (2^a) ⟺ 2u ≡ 2β (2^{a+1}) ⟺ v ≡ p + 2β (mod 2^{a+1})` (using
`h/2 ≡ 0 mod 2^{a+1}`, valid as `a+1 ≤ κ−1`). Since `2^{a+1} \| g`, this is **constant** over the
class: `u ∈ R ⟺ ρ \not≡ p + 2β (mod 2^{a+1})`.

*The answer.* `ρ = 3β + 2^a j` and `p + 2β = 3β + 2^a q` with `q ≡ hb (mod 2)`, so
`ρ ≡ p+2β (mod 2^{a+1}) ⟺ j ≡ hb (mod 2)`. Hence the count is
`(d/g)·[\,j \not≡ hb\,] ≡ j + hb (mod 2)`. ∎

> ### **Theorem 1 is proved**: count part `0` (§2) + `k=0` `0` (§5) + `k=1` `j+hb` (§6) + `k=2` `0` (§4).

## 7. The root: `W = [t = a+1]` `[P]`

Now drop the class condition. `k=1` repeats §6 with no class: among the `d` residues of `[h−d,h)`,
`d/2` have the parity of `p`, and `d/2^{a+1}` of those are excluded by `v ≡ p+2β (mod 2^{a+1})`
(exact, since `2^{a+1} \| d`). So the `k=1` contribution is

> ### `d/2 − d/2^{a+1} = 2^{t−1}·\text{odd} − 2^{t−a−1}·\text{odd} ≡ [\,t = a+1\,] (mod 2)`

(`t ≥ a+1 ≥ 2` kills the first term). The other two pieces no longer vanish, but they **cancel**:

- `k=2` `≡ Θ := #\{u ∈ R : (u+P) \bmod h ≥ h/2\}`;
- `k=0` `≡ Ξ := #\{u ∈ R : 3u \bmod h < h/2\}` (§5's half is `|R|²/2`, of valuation `2κ−2a−3 ≥ 1`,
  so `0`; the diagonal correction is `Ξ`).

> ### **Lemma 5.** `Θ ≡ Ξ ≡ ⌊3β/2^a⌋ (mod 2)`, hence `Ξ + Θ ≡ 0`.

*Proof of `Θ`.* `P = 2β + 2^a(q+q')` with `q ≡ q' (mod 2)`, so `P ≡ 2β (mod 2^{a+1})`, and the same
holds for `P̄ = P \bmod h`. Split `Θ = Θ_{\text{all}} − Θ_β`. As `u` runs over `[0,h/2)`, `u+P̄`
covers an arc of length `h/2`, so `Θ_{\text{all}} = \min(P̄, h−P̄)`, **even** (`P̄` is even). For
`Θ_β` put `u = β + 2^a i`, `i ∈ [0,n/2)`, `n = h/2^a`; then `u + P̄ ≡ 2^a·((W₀+i) \bmod n) + r` with
`r = 3β \bmod 2^a` and `W₀ ≡ γ := ⌊3β/2^a⌋ (mod 2)` (the `2^{a+1}`-part of `P̄ − 2β` contributes an
even multiple). The condition `≥ h/2` becomes `(W₀+i) \bmod n ≥ n/2`, whose count over an arc of
`n/2` consecutive residues is `W₀` or `n−W₀` — either way `≡ γ`. ∎

*Proof of `Ξ`.* Split `Ξ = Ξ_{\text{all}} − Ξ_β`. Since `3u < 3h/2`, `3u \bmod h ≥ h/2 ⟺ u ∈
[⌈h/6⌉, ⌈h/3⌉)`, so `Ξ_{\text{all}} = h/2 − D` with `D = ⌈2^κ/3⌉ − ⌈2^{κ−1}/3⌉`, i.e.
`D = (2^{κ−1}+1)/3` (`κ` even) or `(2^{κ−1}−1)/3` (`κ` odd). Both are odd —
`(2^{2m+1}+1)/3 = 2(1+4+\dots+4^{m−1})+1` and `(2^{2m}−1)/3 = 1+4+\dots+4^{m−1}` — so
**`Ξ_{\text{all}} ≡ 1`**. For `Ξ_β` put `u = β + 2^a i`: `3u = 2^a(γ+3i) + r`, so
`Ξ_β = Ψ(n,γ)` where `Ψ(n,γ) := #\{i < n/2 : (γ+3i) \bmod n < n/2\}`.

> ### **Lemma 6 (ternary shadow parity).** For `n = 2^ν ≥ 4`, `Ψ(n,γ) ≡ Ψ(n,0) + γ ≡ 1 + γ (mod 2)`.

*Proof.* `Ψ(n,γ) − Ψ(n,γ−1)` picks up `+1` at the unique `i` with `3i ≡ n−γ` and `−1` at the unique
`i` with `3i ≡ n/2−γ` (mod `n`; `3` is invertible), **provided that `i` lies in `[0,n/2)`**. The two
solutions differ by `3^{-1}(n/2) ≡ n/2 (mod n)` since `3^{-1}` is odd, so **exactly one** of them
lies in `[0,n/2)`: the difference is `±1`. And `Ψ(n,0) = Ξ_{\text{all}}(n) ≡ 1`. ∎

Hence `Ξ ≡ 1 − (1+γ) ≡ γ`. ∎ (Lemma 5)

**The binomials.** `m = M + 2` with `M = 2^{κ−a}(2^a−1)`, `v₂(M) = κ−a ≥ 2`. Then
`v₂(C(m−1,2)) = v₂(M(M+1)/2) = κ−a−1 ≥ 1` and
`v₂(C(m,3)) = v₂\big((M+2)(M+1)M/6\big) = 1 + 0 + (κ−a) − 1 = κ−a ≥ 2`. **So `C(m−1,2)` is even and
`C(m,3)/2` is even.** ∎

> ### **Theorem 2 is proved**: `W = 0 + [t=a+1] + 0`, and the root value is `C(m,3)/2 + W = [t=a+1]`.

## 8. The degenerate class `[P]`

For `M = B = \{c, c+h/2\}` (the complement class) every triple is of type `k=0` and `S` is a union
of full residue pairs over `R° = [0,h/2) \setminus \{c̄\}`, `c̄ = c \bmod h/2`. The distinct-residue
rows give `0` as in §3. For the rest, with `X̃ = \{(u,ζ) ∈ [0,h/2)² : (2u+ζ) \bmod h < h/2\}`:
`|X̃| = \tfrac12 (h/2)^2 = 2^{2κ−3} ≡ 0`; the two deleted lines contribute
`|X̃ ∩ \{u=c̄\}| = |h/2 − 2c̄|` (even) and `|X̃ ∩ \{ζ=c̄\}| = h/4` (even, `κ ≥ 3`); so
`|X̃ ∩ R°×R°| ≡ [\,3c̄ \bmod h < h/2\,]`, and the diagonal correction is
`Ξ_{\text{all}} − [\,3c̄ \bmod h < h/2\,] ≡ 1 + [\,3c̄ \dots\,]`. The two brackets cancel:
**`W = 1`.** With `v₂(C(h−2,3)) = 2` (R615) and `v₂(C(h−3,2)) = 1`, the root value is `1`. ∎

## 9. What this closes

- **Handoff item 2** (the `3μ` value derivation) — *closed*, and superseded: there is no `3μ` law,
  there is one law (`3H̄`), and §6 is its proof.
- **Handoff item 3** (`δ_{h/2}(e₃(I)) = −(h²−4)/12`) — *off the critical path*, as R628 §5 already
  noted; §8 re-proves the complement-class kill in six lines, without any partition count.
- **Layer 4 on the habitat** — now proved, not measured: every member has a certificate, at the
  root when `t = a+1` and at `2^{t−a−1}` window classes otherwise.
- The **source principle** (R624) is now general: §§4–5 say the bulk and the both-defect triples pay
  nothing; §6 says the single-defect triples pay everything.

**Still open** (unchanged): clause 1 beyond R625's proof is fine, but the co-ball law's `⊆`
direction (EXH) and R627's realization theorem are untouched by this round; so are the per-prime
side and the assembly.

## 10. Fences and a correction owned

- Everything in §§1–8 is proved as stated for `1 ≤ a ≤ κ−2`, `a+1 ≤ t ≤ κ−1` (the whole
  non-degenerate habitat) and, in §8, for the degenerate class. Every lemma is independently machine
  checked in `experiments/r629_lemmas.py`: `L1`–`L6` and both theorems, `h = 16/32/64`
  (1040 members, 3760 window classes), with Lemma 6 and `Ξ_all` checked to `h = 4096`. Zero failures.
- The proof uses R625's kernel-window theorem only to *interpret* the result as the certifier law;
  Theorems 1 and 2 are independent of it.
- **Correction owned (R628 §1, §3).** R628 wrote `K` for two different objects: the **node carry**
  `κ₂(f) = f² + e₂` of the collision equation `σ₃(f) = f·κ₂(f)`, and the **wrap vector** `K_r`
  (= the ALI quotient's image) read by the kill layer. They are not the same element; only the
  latter is the subject of §3b's identity. R628 has been edited to use `κ₂` for the node carry.

**The prize is not proved.**
