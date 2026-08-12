# SYNTHESIS — one question, three certificates, one map
**2026-08-12.** Written after digesting `[GS99]` and `[GLSTW]`
(`refs/DIGEST_gs99_guruswami_sudan.md`, `refs/DIGEST_glstw_treepacking.md`) alongside this
program's `THEOREM_B` / `L2_gamma_distinctness`. **This note replaces four separate proofs with one
statement, and the replacement is strictly more general than any of them.**

> **The three headline simplifications.**
> 1. **Theorem A is one line of cyclotomic divisibility**, not an induction — and it holds for
>    *every* `n` and *every* vanishing set, not just `n = 2^b` and `{1,…,h}`.
> 2. **Lemma B2 is a resultant height bound** — Parseval + AM-GM on the primitive roots, i.e. the
>    inequality behind Landau's `M(P) ≤ ‖P‖₂` — applied *after* reduction mod `Φ_d`.
> 3. **All four proofs in the field (GS99, ST20a/GLSTW, KKH, ours) prove one thing: a structured
>    determinant is nonzero.** They differ only in the *certificate*, and the certificate is forced
>    by how much freedom you have in choosing `ℒ`.

---

## 1. The one question

Every result in this literature — Johnson, tree packings, our Theorem B — is an instance of:

> **Given a configuration of agreement sets `I₁,…,I_t ⊆ ℒ` that is "too heavy", show that a
> determinant built from it cannot vanish.**

`[GLSTW]` makes the determinant explicit (Definition 2.2, the `t`-wise intersection matrix
`M_{k,(I₁,…,I_t)}`); `[GS99]` hides it inside a bivariate interpolation; ours is a resultant. The
combinatorial input is the *same* in all of them:

> `wt(I₁,…,I_t) := Σ|I_i| − |∪I_i|`, with the threshold `wt(I_J) ≤ (|J|−1)k`.

This is a **polymatroid rank condition**, which is why Nash-Williams–Tutte (base packing in the
graphic matroid) is the right tool for `[GLSTW]` and why `[CCV09]`'s polymatroid theorem is their
available relaxation.

**Dictionary (established, exact).** With radius `δ = 1−ρ−ε`, agreement `j = n(1−δ) = k + εn`:

> **`[GLSTW]`'s `ε` is our `h/n`.** Their conjectured optimal list `⌈(1−R−ε)/ε⌉` is our
> `⌈(n−k)/h⌉ − 1`. Their `t = L+1` is our number of tube codewords. For `t = 2`,
> `wt(I₁,I₂) = |I₁∩I₂|` and the excess over `k` is exactly `h`.

## 2. The three certificates — and why the prize forces the third

A determinant is proved nonzero in exactly one of three ways, and **which one is available is
decided by how much freedom you have over the evaluation points `ℒ`.**

| | certificate | needs | reaches | who |
|---|---|---|---|---|
| **C1** | **degree / Bézout**: two degree budgets cross | nothing — uniform over `ℒ` | exactly `1−√ρ` | `[GS99]`, and our elementary Johnson floor |
| **C2** | **monomial uniqueness**: `det` is a polynomial in the `α_i`; exhibit a monomial occurring once | `α_i` **free** ⟹ *existence* results only | capacity up to `log(1/ε)` | `[ST20a]`, `[GLSTW]` (unique tree-packing signature), `[FKS20]`, `[GST21]` |
| **C3** | **archimedean size**: `det` is a *specific* nonzero algebraic integer of bounded height, so few primes kill it | `ℒ` **fixed and algebraic** (smooth) | `1−ρ−log₂(δn)/(2b)`, and the ladder | `[KKH26]` Lemma 1, our Theorem B / C |

> **This is the whole reason the prize is not covered by the literature.** The prize *fixes*
> `ℒ = μ_n` smooth, so C2 is unavailable — `det M` is not a polynomial in free variables, it is one
> field element. And C1 stops at Johnson by construction. **C3 is the only certificate the prize's
> instance admits**, and C3 is number-theoretic, not combinatorial. `[GLSTW]` needs
> `q = (1/ε)^{Cn}`; `[FKS20]` needs `q = poly(n)` but still free `α_i`. **No prior beyond-Johnson RS
> result applies to a fixed smooth `ℒ`.**

## 3. Theorem A, in one line (and fully general)

Let `ℒ = μ_n`, `A ⊆ μ_n`, `P_A(x) := Σ_{a∈A} x^a ∈ ℤ[x]/(x^n−1)`, so `Â(i) = P_A(ζ^i)`.

> **`Â(i) = 0` in `ℂ` ⟺ `Φ_{n/gcd(i,n)}` divides `P_A`** — because `ζ^i` has order `n/gcd(i,n)` and
> its minimal polynomial over `ℚ` is that cyclotomic.

> ### THEOREM A (divisibility form). For any `T ⊆ {1,…,n−1}`, put `D_T := {n/gcd(i,n) : i ∈ T}`.
> > **`Â(i) = 0` for all `i ∈ T`  ⟺  `F_T(x) := ∏_{d ∈ D_T} Φ_d(x)` divides `P_A(x)`.**
>
> If `D_T = {d : d | n, d ∤ m}` for some `m | n`, then `F_T = (x^n−1)/(x^m−1) = Σ_{j<n/m} x^{jm}`,
> which is **the indicator of the subgroup `H = ⟨m⟩` of order `n/m`**. Since `P_A` has `0/1`
> coefficients, `P_A ∈ P_H·ℤ[x]/(x^n−1)` forces **`A` = a union of `H`-cosets**, count
> `C(n/|H|, |A|/|H|)`.

*Everything the old §2 proved by induction is this.* At `n = 2^b`, `T = {1,…,h}`: `gcd(i,n) = 2^{v₂(i)}`
with `v₂(i) ≤ ν` where `2^ν ≤ h < 2^{ν+1}`, so `D_T = {n, n/2, …, n/2^ν}` = all divisors not dividing
`m := n/2^{ν+1}`, giving `|H| = 2^{ν+1} = M`. ✓ **Theorem A′ (free indices) is the same statement with
`i ∈ [1,h]∖F`** — the skipped `i` simply drops `Φ_{n/gcd(i,n)}` from the product; no separate
argument, and the conclusion is *sharper* than the induction gave (it also records the surviving
higher factors as extra conditions on the cofactor).

**Gains over the induction:** arbitrary `n`; arbitrary vanishing set; free indices for free; and the
`0/1`-coefficient step is isolated as the *only* place the "indicator" structure is used.

## 4. Lemma B2, in one line (and it is a classical height bound)

For `d = 2^s` the primitive `d`-th roots satisfy `Σ_{β} β^{m} = φ(d)·[d | m]` for `|m| < φ(d)`
(Ramanujan sum), so for `R` of degree `< φ(d)`, **Parseval on the primitive roots is exact**:
`Σ_β |R(β)|² = φ(d)·‖R‖₂²`. With AM–GM:

> ### LEMMA B2 (resultant height form)
> `|Res(P, Φ_d)| = |N_{ℚ(ζ_d)/ℚ}(P(ζ_d))| = ∏_β |R(β)| ≤ ‖R‖₂^{φ(d)}`, where **`R := P mod Φ_d`**.

This is the inequality behind **Landau's `M(P) ≤ ‖P‖₂`** (Parseval + Jensen/AM–GM), specialised to
the primitive-root product. Two things fall out that the old formulation obscured:

- **Reducing mod `Φ_d` first is the whole trick.** `‖P_A‖₂² = |A| = j`, but
  `‖P_A mod Φ_n‖₂² = ‖ε‖² ≤ min(j, n−j)`. The reduction is exactly the folding
  `ε_β = 1_A(β) − 1_A(β+n/2)` — *the same `ε` as `Ψ`*.
- **It is attained** (`data_theoremB_norm_descent.txt`: `max|Norm| = 2401 = 7⁴`, ratio 1.0000), so
  the certificate is sharp and its range is its range.

> ### THE RESULTANT DICHOTOMY (this is Theorem B, stated once, for any `n`)
> If `Â(i) ≡ 0 (mod 𝔭)` for `i ∈ T`, then for each `d ∈ D_T`, **either** `Φ_d | P_A` in `ℤ[x]`
> (the *rigid* alternative — Theorem A classifies it), **or** `p | Res(P_A, Φ_d)`, a nonzero integer
> of size `≤ ‖P_A mod Φ_d‖₂^{φ(d)}`. Distinct `i` with the same `d` pin **distinct primes above `p`**,
> so `p^{#{i∈T : gcd(i,n)=n/d}}` divides that resultant.

The second alternative is then killed in one of two ways — and this is the *only* remaining choice
in the whole program:

| | how the resultant alternative dies | cost |
|---|---|---|
| **pointwise** | `p` exceeds the height bound | `p > ‖·‖₂^{φ(d)}` — `[KKH26]`'s `p > s^{s/2}`; **astronomically false at the prize** |
| **on average over the field** | a nonzero integer of size `2^S` has `≤ S/log₂p` prime divisors of that size; union-bound over the configuration space | needs `#configurations < #admissible fields ≈ p/n`; **this is Theorem C, and it is what closed L2** |

## 5. One map, three questions, two of them opposite

The single object `Ψ : {−1,0,1}^{n/2} → 𝔽_p`, `ε ↦ Σ_β ε_β w^β` (equivalently: reduction of `P_A`
mod `Φ_n`, then mod `𝔭`) now carries **three** of this program's questions — and two of them pull in
*opposite* directions:

| | statement about `Ψ` | serves |
|---|---|---|
| **S-B** (bound side) | the **zero fibre** is small | `ε_mca` upper bound; the last open link |
| **L2 / [KKH26] Lemma 1** (attack side) | `Ψ` is **injective** (image large) | the coset ladder fires — `ε_mca` *lower* bound |
| **single-word list size** | `Ψ` is **non-injective** (fibres large) | large list at one received word |

> **The second and third are exact opposites.** On the smooth domain the coset family gives many
> distinct `γ`'s *or* a big list at one word — never both. That is a clean structural reason why
> `[CS25]` Theorem 2's implication (**mca safety ⟹ list safety**) is *not* reversible, and it is why
> the ladder is an **mca** counterexample and **not** a list-decoding counterexample.

**Care required here** (a claim I had to withdraw while writing this): on the smooth domain with
`n, k` both powers of two, the *single-received-word* coset list at a monomial is **empty** — the
divisibility `M | j` together with `h < M` has no solution when `M | k`. The ladder escapes this only
because the line supplies the free coefficient `γ`. So the smooth domain is **not** shown to be a
`[BKR10]`-style bad code for list-decoding by anything here; only for **mca**. The cofactor case
(`deg f₁ > |A|`) remains open and is where a genuine list statement would have to come from.

## 6. What the generalization bought — L2 at every rate

The reformulation is not decorative. Re-deriving the difference set in the `Ψ`-coordinates gave the
constraint that closed the two open rates:

> For `η = ε − ε'` with `|supp ε|, |supp ε'| ≤ s_max`, writing `t = |supp η|` and
> `a = #{|η_β| = 2}`: **`t + a ≤ 2 s_max`** (a coordinate has `|η_β| = 2` only if *both* `ε, ε'` are
> nonzero there, and disjointly-supported sparse vectors differ by a `{−1,0,1}` vector).

The old bound `Σ_t C(d,t)4^t = 2^{256.5}` ignored this; the true count is `2^{217.3}` — **39.3 bits**.
Plus **7 bits** from *choosing the generator* (`p` is good as soon as *one* of the `φ(N)` primes above
it misses the difference set, so `#bad p ≤ (1/φ(N))·Σ_η ν(η)`), and `ν` is an *integer* and often `0`.

**Result — every prize rate now closes:**

| `ρ` | rung | `r_E` | rung vs `r_E` | margin at bad-fraction `≤ 2^{−20}` |
|---|---|---|---|---|
| 1/2 | 0.4960938 | 0.4960786 | +16 steps (above) | +17.5 bits |
| 1/4 | **0.7460938** | 0.7467988 | **−739 steps** | +17.1 bits |
| 1/8 | **0.8710938** | 0.8728448 | **−1836 steps** | +5.0 bits |
| 1/16 | **0.9355469** | 0.9361568 | **−640 steps** | +5.5 bits |

> **`δ* = r_E − Θ̃(1/n)` is false at `ρ = 1/4, 1/8, 1/16`** — unconditionally, for all but a `2^{−20}`
> fraction of admissible fields, across the whole range `|𝔽| < 2^{256}`. At `ρ = 1/2` the ladder
> lands 16 grid steps *above* `r_E`, so `r_E` still wins there, and the two now agree to `1.5×10^{−5}`
> by wholly different arguments.

## 7. The residual open problem, in the unified language

Exactly one thing is still open, and it is now a single sentence:

> ### ⚠ THIS PARAGRAPH WAS AT THE WRONG LEVEL — see `notes/SBpp_gap_divisors_20260812.md`.
> Posing S-B″ as "`ker Ψ` misses `{−1,0,1}^{n/2}`" is the **level-0** lattice, and at `δ ≈ r_E` that
> lattice holds `≈ 2^{296 265}` box points while the true solution set is empty. Correct statement:
> count **weight-`j` binary vectors in the codimension-`h` MDS code** `𝒟_h = {v : v̂(i)=0, i≤h}`;
> equivalently classify the monic `F | x^n−1` with a **gap of length `h`** below the leading term.
> `r_E` is *exactly* where the annealed count `C(n,j)/p^h` crosses 1 (verified to `10^{−16}`), and
> the residual factor is **`9.49 = 1.585 × 5.99`**, not `6` — the first factor being the price of
> reducing to level 0 at all. Four elementary characteristic-free theorems (D1–D4) and the reduction
> `#{minimal solutions} = O(n/M) ⟹ S-B″` are in that note.

**Fences.** §3–§4 are unconditional and elementary. §4's Parseval step is exact for `d = 2^s`; for
general `d` the same argument gives `‖R‖₁^{φ(d)}` instead. §6's numbers are from
`experiments/L2_close_low_rates.py`; the `|D|` counts are upper bounds, so the margins are
conservative. The "almost all fields" in §6 rests on the standard Siegel–Walfisz count for
`p ≡ 1 mod 2^{20}` (fixed modulus, 2-power conductor); every margin is `2^{15}` clear of needing the
explicit constant. §5's withdrawal is recorded deliberately: the smooth domain is **not** established
here as a bad list-decoding code.
