# THE PRIZE — ROUND 132: the ideal lattice is **semistable**, and that puts the residual inside the Regev–Stephens-Davidowitz conjecture

**2026-08-16.** The subagent's external-leverage report closed with a reason why the residual could
not be handed to the literature:

> *"The `det > 1` content is genuinely outside RSD's scope: rescaling `L` to covolume 1 via
> `d^{−1/h}L` destroys stability (a rank-`r` sublattice acquires covolume `≥ d^{−r/h} < 1`), so the
> stable-lattice conjecture does not apply to the rescaled lattice. The balance hypothesis is doing
> the work stability does."*

That is correct for a **generic** integral lattice. It is **false for `𝔭`**, and the reason is a
theorem with a three-line proof.

> ### A. THEOREM 132-A (rank-1 case = the corpus's AM–GM certificate)
>
> *Attribution, after the subagent's S1 check: every step is named. Present this as a corollary of
> **Bost's Proposition 6.1** ([Bos96], quoted as Prop. 6.1 of Coulangeon, *On slopes of isodual
> lattices*, arXiv:2206.00331 §6): "the automorphism group `Aut E` stabilizes the Grayson–Stuhler
> filtration"; uniqueness of that filtration is Grayson [Gra84, Cor. 1.30] / Stuhler (1976). The
> assembled statement below was **not found verbatim** in the literature, but it is a two-line
> corollary of a recognised technique ([Bos96], [GR13], [CN20], [Rém19]) — **not new mathematics,
> and that is exactly what makes the reduction citable.***
>
> Let `K = ℚ(ζ_N)`, `O = O_K = ℤ[ζ_N]`, `h = φ(N)`, and let `I` be **any** nonzero fractional ideal.
> Then the lattice `ι(I) ⊂ ℝ^h` (coefficient embedding for `N = 2^k`; canonical embedding in
> general) is **semistable**:
>
> ### `det(M)^{1/j} ≥ det(ι(I))^{1/h}` for every rank-`j` sublattice `M ⊆ ι(I)`.
>
> Equivalently: **`p^{−1/128}·𝔭` has covolume 1 and every sublattice has covolume `≥ 1`** — it is a
> *stable* lattice in the exact sense of Shapira–Weiss / Regev–Stephens-Davidowitz / Kominers.
>
> ### B. THE CONSEQUENCE
>
> The RSD/Dadush conjecture (`ℤ^n` maximises `Θ_L(t)` over **stable** lattices, every `t > 0`)
> applies **verbatim** to `L̃ := p^{−1/128}𝔭` at `s = σ/p^{1/128} = 0.539163`, giving
>
> | quantity | value |
> |---|---|
> | needed (§5 of THE_REDUCTION) | `ρ_σ(𝔭∖0) ≤ 6.2147` |
> | **RSD gives** | `ρ_s(L̃∖0) ≤ θ(e^{−π/s²})^{128} − 1 = ` **`0.00519854`** |
> | slack | **`1195×` = 10.22 bits** |
> | resulting bound | `max_λ N(λ) ≤ C(128,65)·1.0051985 = 2^{124.1565} < 2^{127}` |
> | margin | **2.8435 bits** |
>
> **Conjecture 126-A is off the critical path.** The residual is now conditional on a *named*
> conjecture with no bespoke constant, proved through rank 32 in the unimodular case (Kominers,
> arXiv:2606.01347), instead of on a hypothesis the subagent could not find stated anywhere.

---

## 1. Theorem 132-A, with proof

**Setup.** `N = 2^k`, `K = ℚ(ζ_N)`, `h = φ(N) = N/2`, `O = ℤ[ζ_N] = ℤ[x]/(x^h+1)`. The coefficient
embedding `ι(Σa_iζ^i) = (a_0,…,a_{h−1})` is an isomorphism `O ≅ ℤ^h`, and
`⟨ι(a),ι(b)⟩ = (1/h)Tr_{K/ℚ}(a\bar b)` — so it is the canonical embedding rescaled by `√h`, and in
particular a **similarity**. For `I = 𝔭` above `p ≡ 1 (mod N)`, `det ι(𝔭) = N(𝔭) = p`.

Write `μ(M) := −(1/rk M)·log det M` (the Arakelov slope) for `0 ≠ M ⊆ L := ι(I)`. Semistability is
exactly `μ(M) ≤ μ(L)` for all `M`.

**Step 1 — `μ_max := sup_M μ(M)` is attained.**
Replacing `M` by its saturation does not increase `det`, so the sup is over saturated sublattices.
Minkowski's second theorem gives `det(M) ≥ (V_j/2^j)∏_{i≤j}λ_i(M) ≥ (V_j/2^j)λ_1(L)^j`, so
`μ(M) ≤ −log λ_1(L) + log(2/V_j^{1/j})` is bounded above. And `{det M : M` saturated of rank `j}` is
the set of norms of primitive **decomposable** vectors of `Λ^jL`, a subset of a discrete set. So the
sup is attained. ∎

**Step 2 — the maximiser is unique (Stuhler submodularity).**
For sublattices `A,B`: the natural group isomorphism `B/(A∩B) → (A+B)/A` does not increase length,
because the quotient metric on `(A+B)/A` is taken modulo `span(A) ⊇ span(A∩B)`. Hence
`det(A+B)/det(A) ≤ det(B)/det(A∩B)`, i.e.

> `det(A+B)·det(A∩B) ≤ det(A)·det(B)` — **Stuhler (1976)**; = Stephens-Davidowitz thesis Lemma 2.2.1.

Taking `−log` and using `rk(A+B) + rk(A∩B) = rk A + rk B`: if `μ(A) = μ(B) = μ_max` then
`μ(A+B)·rk(A+B) + μ(A∩B)·rk(A∩B) ≥ μ_max(rk A + rk B)`, and since neither slope exceeds `μ_max`,
both equal it (if `A∩B = 0` the same computation gives `μ(A+B) ≥ μ_max` directly). So the
maximal-slope saturated sublattices are closed under sum; ranks are bounded by `h`; therefore their
sum `M₁` is the **unique maximal** one. ∎

**Step 3 — `M₁` is canonical, hence `ζ`-invariant.** *(= Bost's Prop. 6.1.)*
`M₁` was defined with no choices, from `L` alone. Any isometry `γ` of `ℝ^h` with `γL = L` permutes
sublattices preserving rank and determinant, hence fixes `μ_max`, hence `γM₁ = M₁`. Multiplication
by `ζ_N` is such an isometry: in the coefficient embedding it is the **negacyclic shift**
`(r_0,…,r_{h−1}) ↦ (−r_{h−1}, r_0,…,r_{h−2})`, a signed permutation matrix; and `ζ ∈ O^×` so
`ζI = I`. ∎

**Step 4 — a `ζ`-invariant sublattice has full rank.**
`ζM₁ = M₁` makes `M₁` a module over `ℤ[ζ_N] = O`. Pick `0 ≠ x ∈ M₁`; then `Ox ⊆ M₁`, and `Ox ≅ O`
has `ℤ`-rank `h` because `K` is a field. So `rk M₁ = h`; being saturated of full rank, `M₁ = L`.
Therefore `μ_max = μ(L)`. ∎∎

**Remarks.**

- **The rank-1 case is Theorem 114-A's certificate, re-proved without AM–GM.** `j = 1` gives
  `‖r‖ ≥ p^{1/128}`, i.e. `‖r‖² ≥ p^{1/64} = 2^{3.984} = 15.83 → ≥ 16`. The corpus obtained this from
  AM–GM on the conjugates plus `|N(β)| ≥ p`; semistability delivers it as one line of a general
  statement, and extends it to every rank.
- **Sharp, and exactly sharp at the prize's own field.** `ℤ[i] ⊃ 𝔭 = (1+i)`: `det = 2`,
  `λ_1 = √2 = det^{1/2}` — equality. And for `ℚ(ζ_256)` itself: `‖ι_can(1)‖ = √128 = 11.3137` against
  the threshold `det^{1/128} = (2^{448})^{1/128} = 2^{3.5} = 11.3137` — **equal to five decimals**.
  `O_K` sits *on* the semistability boundary, not inside it. The numerics in §3 reach `1.0057` at
  rank 3 for the same reason: the rescaling by `p^{−1/128}` is legitimate but has no slack to spare.
- **The roots of unity do the work.** The argument needs `O = ℤ[μ_K]`, i.e. `K` cyclotomic. It fails
  otherwise, and *must*: for `K = ℚ(√d)`, `σ(O_K)` has `λ_1 ≤ ‖σ(1)‖ = √2` and `det = √disc`, so
  semistability would need `disc ≤ 4` — **every real quadratic field is unstable**, already at rank 2
  (§3, teeth 2; and this is a studied subject — Fukshansky, *Stability of ideal lattices from
  quadratic number fields*, finds infinite families of both kinds).
- **Balance is not a substitute.** Fukshansky's Lemma 1.1: all well-rounded lattices in `ℝ²` are
  semistable, but **for every rank `≥ 3` there are infinitely many unstable well-rounded lattices**.
  So R114-B (balance) does *not* deliver R132; only the `ζ`-orbit argument does. This also explains
  retrospectively why 126-A needed balance *as an extra hypothesis* rather than deriving it.
- **General `N`.** In the canonical embedding `|σ_j(ζ)| = 1` for every embedding, so `ζ·` is an
  isometry for all `N`, and `O_K = ℤ[ζ_N]` for all cyclotomic fields. The theorem holds for every
  `ℚ(ζ_N)`; `N = 2^k` merely makes the coefficient embedding a similarity of the canonical one.

## 2. Why this is the input that was missing

The subagent's objection is precisely the statement *"a rank-`r` sublattice acquires covolume
`d^{−r/h} < 1`"*. Theorem 132-A says that for `𝔭` **no rank-`r` sublattice has covolume below
`p^{r/h}`**, so rescaling by `p^{−1/h}` lands exactly on — never below — the stability boundary. The
objection is generic-lattice-correct and ideal-lattice-false, and `𝔭` is an ideal lattice.

The two routes to the same residual now read:

| route | hypothesis | in the literature? | what it needs |
|---|---|---|---|
| R126 | Conjecture 126-A: `det(L)ρ_q(L∖0) ≤ C(θ(q)^h−1)` for **balanced integral** `L` | **not found** at `det > 1` | an exponentially weak constant `C ≤ 2^{116.7}` |
| **R132** | Theorem 132-A (**proved**) + RSD/Dadush stable-lattice conjecture | **named**; `det = 1` unimodular proved to rank 32 [Kominers 2026] | nothing bespoke; 10.22 bits of slack |

126-A remains an interesting conjecture — the subagent's structural analysis of why *balance* is the
right hypothesis stands — but **it is no longer on the critical path**, because for the one lattice
the prize cares about, stability is a theorem and balance is not needed.

## 3. The numbers, and how robust they are

`q = 0.5052001189682581`, `σ = √(π/ln(1/q)) = 2.1450033`, `h = 128`, `log₂p = 255`.

```
det^{1/h} = 2^{255/128} = 3.9783977          s = σ/det^{1/h} = 0.5391626      t = 1/s = 1.8547
nome at s = e^{−π/s²} = 2.0254602e−05        θ(nome) = 1.0000405092
ρ_s(ℤ^128) = θ^128 = 1.0051985               ρ_s(L̃∖0) ≤ 0.00519854
max_λ N(λ) ≤ C(128,65)·1.0051985 = 2^{124.1565}          need ≤ 2^{127}   ✓ margin 2.8435 bits
```

**Robustness in `p`.** The closure survives all the way down to

> **`log₂ p ≥ 181.141`** — the prize has `255`, so there are **74 bits of headroom** in the field
> size, and Theorem 114-A's domain restriction (`log₂p ≥ 254.55`) is not needed at all here.

| `log₂p` | 255 | 254.55 | 200 | 195 | 193 | 181.14 |
|---|---|---|---|---|---|---|
| `ρ_s(L̃∖0) ≤` | 0.0052 | 0.0055 | 0.936 | 1.469 | 1.772 | 6.2147 |
| margin (bits) | 2.8435 | 2.8430 | 1.898 | 1.547 | 1.380 | 0 |

## 4. Verification

`experiments/prize_round132_semistability_20260816.py`: LLL-reduce `ι(𝔭)`, enumerate short vectors,
minimise `det(M)^{1/j}/det(L)^{1/h}` over subsets. **Semistable ⟺ every entry `≥ 1`.**

> | `N` | `h` | primes | `j=1` | `j=2` | `j=3` | … | `j=h−1` | violations |
> |---|---|---|---|---|---|---|---|---|
> | 8 | 4 | 113,137,193,233 | 1.0172–1.1157 | 1.0087–1.0626 | **1.0057**–1.0372 | | | **0** |
> | 16 | 8 | 1009,1153,1201,1217 | 1.0905–1.2344 | 1.0675–1.1683 | 1.0491–1.1352 | … | 1.0117–1.0344 | **0** |
> | 32 | 16 | 10177,10273,10337,10369 | 1.2546–1.3751 | 1.2011–1.2797 | 1.1765–1.2468 | … | — | **0** |
>
> **Teeth 1 — random index-`p` sublattices of `ℤ^h`** (same shape, no ideal structure): **5/5 violate
> at `h=4`, 5/5 at `h=8`**, ratios down to `0.0884`. The test is not vacuous.
>
> **Teeth 2 — non-cyclotomic fields, exact:** `ℚ(√d)` unstable for `d = 2,3,5,6,7,10`; `ℚ(√−d)`
> unstable for `d = 2,5,6,7,11`. **Ideal lattices are routinely unstable outside the cyclotomic
> case**, at rank 2.

The ratios hugging `1` from above (min `1.0057`) are the signature of a **sharp** statement: `𝔭` is
as close to unstable as it can be without being unstable. A false theorem would have shown a ratio
below 1 somewhere in 12 lattices × 7 ranks; a vacuous one would have shown large ratios.

## 5. What this does **not** do

- **It does not improve the unconditional bound — and the subagent quantified exactly how far off
  we are.** At `(n,s) = (128, 0.5392)` we land in **RSD24 Theorem 1.3 case 2**, `ρ_s ≤ (Cst)^{n/2}`
  with `st = 36.95`: the proved bound is **`≥ 2^{333.2}` against the `7.21` needed** (the conjecture
  would give `1.00518`). Case 1 of that theorem applies only for `s ≤ 1/t = 0.0146`, 37× too small.
  Scale-free: we need the smoothing ratio `η* ≲ 1.85`, RSD prove `≤ 68.52`, and the truth for
  `ℤ^128` is `1.243`.
  > **So closing the gap means improving the reverse-Minkowski constant from `Θ(log n)` to
  > `Θ(√log n)` — which is essentially the conjecture itself, not a corollary of it.**
  No post-2017 improvement to `10(log n+2)` was found. Kominers flags that the principal obstruction
  in exactly this intermediate regime is the existence of **local maxima** of Gaussian mass (HMTVZ,
  IMRN 2023), so soft arguments will not work here. Two further routes died: RSD26's shell bound
  gives `Θ_{ι(𝔭)} ≤ 1.0055` at our nome but is **vacuous**, since `ι(𝔭) ⊆ ℤ^{128}` makes the
  unweighted comparison trivially true — all content must come from the covolume `p`, and there the
  nome returns to `0.505` where the shell series diverges. Also, the standard `ρ_s(L)/s^n`
  monotonicity applied to RSD's theorem gives `(0.5392·68.52)^{128}·1.5 = 2^{666.5}`, far worse than
  R119's `2^{102.46}`. Applying 132-A to
  `𝔭𝔭'` (norm `p²`, so `s_1 = 0.09583`) inside R119's coprime step gives `ρ(𝔭𝔭'∖0) = 0` to machine
  precision — which identifies R119's bound exactly:
  `½·128·log₂θ(e^{−π/2σ²}) = ½·204.9254 = ` **`102.4627`**, i.e. R119 *is* the one-step coprime
  inequality with the second factor equal to 1, and stability adds nothing there.
  **Unconditionally the residual still stands at 99.6 bits.**
- **It does not touch the safety half.** §8 of THE_REDUCTION is unchanged: `max_λ N(λ)` bounds the
  coset-structured part of `max_w|Λ|`, and the quantifier over *all* words is still open.
- **It does not prove RSD.** Telescoping the coprime inequality down the full chain
  `𝔭 → 𝔭𝔭' → … → (p)` (all `2^j`-fold products of conjugate primes are pairwise coprime, so every
  sum is `ℤ^{128}` and the recursion is `f_j² ≤ ρ_{σ2^{(1−j)/2}}(ℤ^{128})·f_{j+1}`, terminating at
  `f_7 = ρ_{σ/2^{3.5}}(pℤ^{128}) = 1`) gives `2^{148.806}` — **worse than one step**, because the
  `j = 0` level alone contributes `64/128` of `204.93`. That route to an unconditional proof is
  closed too.

**What it does do:** the attack half's last gap now reads *"assume the Regev–Stephens-Davidowitz
conjecture"* rather than *"assume a determinant-weighted inequality nobody has stated"*. Under RSD,
**the `d = 2` rung provably carries no attack**, so the ladder terminates at `d = 1` and
`δ* = 1−ρ−2/n = 0.4921875` is the attack half's final answer.

**The trade, priced.** 126-A and the RSD conjecture are *not* the same statement (same-nome-with-
`det`-multiplier versus different-parameter-no-multiplier), and at our nome **126-A is about seven
orders of magnitude stronger** (`8.9e−80` against `7.7e−73`). Since §5 needs only `≤ 7.21` and RSD
delivers `1.00520`, the swap is free here; it would not be free for anything downstream that used
126-A's *strength* rather than its conclusion, and nothing in the corpus does.

## 6. Fences

§1 is a proof, not a measurement. **The subagent checked it line by line and confirmed it, and
found every step named**: Step 2 is Stuhler (1976) = SD thesis Lemma 2.2.1; Step 1's uniqueness is
Grayson [Gra84, Cor. 1.30]; **Step 3 is Bost's Proposition 6.1**, quoted at source from Coulangeon
arXiv:2206.00331 §6, where the "`Aut` acts irreducibly ⟹ semistable" argument is also run. The
assembled statement was **[NOT FOUND]** verbatim, so it should be presented as a corollary of Bost,
not as new. §1 Step 1's discreteness claim and Step 2's `A∩B = 0` sub-case are stated, not written
out in full detail. §3's `s`, `θ` and margin were recomputed from `q` independently of R111.
**Quantifiers checked (S3):** RSD24 Thm 1.2 requires only `det(L') ≥ 1` (not covolume 1); "stable"
(`det(L) = 1` *and* `det(L') ≥ 1`) is their separate definition and is the one the **conjecture**
uses — `L̃ = p^{−1/128}𝔭` satisfies it, so the application is legitimate. §4 enumerates short vectors up to `C·det^{2/h}` with
`C = 6, 3, 2.2` and minimises over the shortest `20/16/12` of them, so it is an **upper** bound on
the true minimum over sublattices — it can refute semistability but not confirm it; the value is that
it did not refute it on 12 ideal lattices while refuting it on 10/10 controls. §B's conclusion is
**conditional on the exact form of the RSD conjecture being "`ℤ^n` maximises `Θ` over covolume-1
stable lattices for every `t > 0`"**, which the corpus has via Kominers' phrasing quoted by the
subagent but which I have not read at source — S3 asks for it verbatim, and the quantifiers matter.
**No unconditional bound on the prize is improved. The prize is not proved.**
