# THE PRIZE — ROUND 86: the proof chains end-to-end, and the analytic derivation of each terminus
**2026-08-16.** Every candidate route from published theorems to the prize's **safety** side, drawn
to its end and given an analytic reason for stopping where it stops. Then the one live chain,
derived. Script `experiments/prize_round86_transposition_20260816.py` (50/50 verification).

**The target.** `ε_mca(RS[𝔽,μ_n,n/2], δ) ≤ 2^{-128}` for every `δ < 0.4921875`, at `n = 2^20`,
`|𝔽| ≈ 2^255`. The attack side is settled to that number (R83/R85); the open window is
**`[0.2929, 0.4921875]`**.

> **THE CHAIN MAP**
>
> | # | chain | terminus | why, analytically |
> |---|---|---|---|
> | I | list ⟹ MCA ([GCXK25] Thm 5.1) | **`1−√ρ` = Johnson** | output radius is `F^{-1}(δ_L) = 1−√(1−δ_L)` and `δ_L ≤ δ_min = 1−ρ`; substituting gives `1−√ρ` **exactly**, at every rate. **CLOSED.** |
> | II | `K`-body set intersections | **`1−ρ^{1/K}`, best at `K=2`** | Jensen on `Σ_x C(d_x,K)` gives mean `K`-wise intersection `→ n(1−δ)^K`; MDS rigidity needs `≥ ρn`. Decreasing in `K`. **CLOSED at Johnson.** |
> | III | the fold filtration (R83) | exact, but only for **closed** agreement sets | gives the whole attack side; gives *nothing* for general `S`. **LIVE, one-sided.** |
> | IV | **the transposition** (R86, new) | **codewords near a line**, zero loss | `ε_mca·\|𝔽\| ≤ #{c ∈ 𝒞 : (c−f₁)/f₂ constant on `(1−δ)n` points}`. **LIVE.** |
> | V | syndrome-line / holes (R86 §6) | `ε_mca ≤ \|L ∩ Syn_δ\|/\|𝔽\|` | the proximity gap in syndrome space: **`γ` is good iff its coset is DEEP.** Reformulation, not progress — but it is where the safety side meets the "holes" picture. |
>
> **And the single number the whole thing reduces to:** the counting prediction sits at
> `t* = 520175` (`δ = 0.4960783`), the certified attack at `t = 516096` (`δ = 0.4921875`).
> **4 079 coordinates apart.** Any proof must explain those 4 079 coordinates *structurally* —
> counting cannot, because at the attack's radius the annealed value is `2^{−1040561}` while the
> truth is `≥ 2^{−20}`.

---

## 1. Chain I, derived: list ⟹ MCA can never beat Johnson

[GCXK25] Thm 5.1: `|Λ(𝒞,δ_L)| ≤ L` ⟹ `ε_mca(𝒞, 1−√(1−δ_L)+η) ≤ (L²δ_L n + 1/η)/|𝔽|`.

The output radius is `F^{-1}(δ_L)` with `F^{-1}(x) = 1−√(1−x)`, strictly increasing. The input
radius is capped: for `δ_L > δ_min = 1−ρ` the list is `q^{Ω(n)}` by Elias, and `L` enters
**squared**, so the bound is worse than trivial. Hence the best attainable output is

> **`F^{-1}(δ_min) = 1 − √(1−(1−ρ)) = 1 − √ρ` — Johnson, exactly, at every rate.**

This is the synthesis's *"Johnson is one un-fold of capacity"* stated as a hard cap: **no
improvement to list bounds, however strong, moves Chain I past Johnson.** Only removing the
square-root loss would, and [BCHKS25] Thm 5.4 shows the loss cannot be removed in general.

## 2. Chain II, derived: the `K`-body ladder, in full

Let `Γ` be the bad set, `N = |Γ|`, each `γ` with witness `S_γ`, `|S_γ| ≥ an`, `a := 1−δ`. Put
`d_x := #{γ : x ∈ S_γ}`, so `Σ_x d_x ≥ Nan`.

**Step 1 (Jensen).** `C(·,K)` is convex, so `Σ_x C(d_x,K) ≥ n·C(d̄,K)` with `d̄ = Na`.

**Step 2 (double count).** `Σ_{|I|=K} |∩_{γ∈I} S_γ| = Σ_x C(d_x,K)`, and there are `C(N,K)`
index sets, so

> `max_{|I|=K} |∩_{γ∈I}S_γ| ≥ n·C(Na,K)/C(N,K) ⟶ n·a^K` as `N → ∞`.

**Step 3 (what an intersection buys).** On `S_γ ∩ S_{γ'}`, `f₂ = (g_γ−g_{γ'})/(γ−γ') ∈ 𝒞` and
`f₁` likewise. For the codeword to be *pinned* (MDS: two codewords agree on `≤ k−1` points) the
intersection must have `≥ k = ρn` points. So the `K`-body argument runs iff

> **`a^K ≥ ρ`, i.e. `δ ≤ 1 − ρ^{1/K}`.**

**The ladder, and why it explains the published landscape exactly:**

| `K` | radius | `ρ=1/2` | what it is |
|---|---|---|---|
| worst-case pair (`\|S∩S'\| ≥ (2a−1)n`) | `(1−ρ)/2` | 0.2500 | **unique decoding** — [BCIKS20] Thm 1.4, `ε ≤ n/\|𝔽\|`, sharp |
| 2 (average) | `1−√ρ` | **0.2929** | **Johnson** — [BCHKS25] Thm 4.6, [Hab25] |
| 3 (average, zero loss) | `1−ρ^{1/3}` | 0.2063 | **"1.5 Johnson"** — LANDING Thm 4.11, general linear codes |
| `K ≥ 4` | `1−ρ^{1/K}` | ↓ | strictly worse |

> **`1−ρ^{1/K}` is decreasing in `K`, so `K = 2` is optimal and the ladder tops out at Johnson.**
> Zero-loss MCA needs `K = 3` (three sets are what force the pairwise codewords `h_{γγ'}` to
> *coincide*), which is precisely why the zero-loss radius `1−ρ^{1/3}` sits **below** the
> with-loss radius `1−√ρ` in the literature. The whole positive landscape is one convexity
> inequality. **CLOSED: no `K` reaches 0.4922.**

*Reconciliation owed:* R-K recorded *"the K-tuple threshold is Johnson for every K"*. That is a
different quantity from the rigidity radius derived here (which is `1−ρ^{1/K}`); they agree at
`K=2`. **I have not reconciled the two statements and flag it rather than assert either.**

## 3. Chain IV, derived: the transposition

Let `Z := {x : f₂(x) = 0}` and, for `c ∈ 𝒞`, `Φ_c := (c−f₁)/f₂` on `ℒ∖Z`.

> **Theorem 86.1 (the fibre identity).**
> **`|Agree(f₁+γf₂, c)| = #{x ∈ Z : f₁(x) = c(x)} + |Φ_c^{-1}(γ)|`.**

*Proof.* For `x ∉ Z`, `f₁(x)+γf₂(x) = c(x) ⟺ γ = Φ_c(x)`; for `x ∈ Z` the condition is
`f₁(x) = c(x)`, independent of `γ`. ∎

Since `{Φ_c : c ∈ 𝒞}` is a coset of the `k`-dimensional space `𝒞/f₂`, this says:

> **the MCA problem for RS against a line transposes into a proximity problem for the GRS code
> `𝒞/f₂` against the CONSTANT code** — a `k`-dimensional affine family tested against a
> 1-dimensional one, instead of a 1-dimensional family tested against a `k`-dimensional one.

> **Lemma 86.2 (injectivity).** If `|Z| < (1−2δ)n` then `γ ↦ c_γ` is injective on the bad set.

*Proof.* If `c_γ = c_{γ'} = c` then `c = f₁+γf₂` on `S_γ` and `c = f₁+γ'f₂` on `S_{γ'}`, so
`(γ−γ')f₂ = 0` on `S_γ∩S_{γ'}`, which has `≥ (2a−1)n = (1−2δ)n` points; hence
`S_γ∩S_{γ'} ⊆ Z`, contradicting `|Z| < (1−2δ)n`. ∎

> **Corollary 86.3 (the transposed bound, ZERO proximity loss).**
> **`ε_mca(𝒞,δ)·|𝔽| ≤ #{c ∈ 𝒞 : Φ_c has a fibre of size ≥ (1−δ)n − |Z_c|}`**
> `= #` codewords of the GRS code `𝒞/f₂` within relative distance `δ` of the line `{u+γ·1}`.

**Verified** (`p=17, n=8, k=4`, `δ ∈ {1/4, 3/8}`, 25 trials each, `f₂` forced to have zeros on a
fifth of them): `N ≤ |G|` on **50/50**, injectivity on **50/50**, and **no witness set ever served
two `γ`** — Lemma 83.1 again, independently.

> This lands *exactly* on the synthesis's named open half — *"bound `|Λ(δ,L)|`, codewords within
> `δn` of a fixed line"* — and now it is **derived**, with the scope conditions explicit, rather
> than posited.

## 4. Chain IV's inner wall — and why it is the same wall

Try to bound `|G|` by comparing pairs. For `w ≠ w' ∈ G`, `w−w'` is constant on `S_w∩S_{w'}`, so
`w−w' = μ·h/f₂` with `h ∈ 𝒞` agreeing with `f₂` on `≥ (1−2δ)n` points. Two consequences:

- each `h ∈ Λ(𝒞, 2δ, f₂)` colours a set of pairs, and its colour class is a **partition of `G` into
  cosets of the line `𝔽·(h/f₂)`** — so colour classes are disjoint unions of cliques;
- counting edges of `K_N`: `C(N,2) ≤ L₂·N·(M−1)/2` with `L₂ := |Λ(𝒞,2δ,f₂)|` and `M` the largest
  clique, giving **`N ≤ L₂·M + 1`**;
- and `M ≤ n/((1−δ)n − |Z_B|)`, because inside a clique the parameter `t` is forced to
  `−B/D` pointwise and those fibres are disjoint.

**Why it dies.** At the target `δ = 0.4921875`, `2δ = 0.984375` — far above capacity `0.5` — so
`L₂` is `q^{Ω(n)}` and the bound is vacuous. More sharply: the pairwise intersection has density
only `1−2δ = 1/64`, against the `ρ = 1/2` that MDS rigidity demands — **short by a factor 32.**

> **So the transposition removes the proximity loss from the OUTER step and the pair comparison
> reintroduces it in the INNER step.** Every two-body step costs the same factor two. The target
> sits at `capacity − 2/256`, where `1−2δ` has almost nothing left. **A proof must be genuinely
> one-body**: it must bound `|G|` by looking at each codeword `c` alone, never at `c − c'`.

## 5. Chain V: the syndrome line, and where "holes" enters the safety side

Write `syn : 𝔽^ℒ → 𝔽^{n−k}` for the syndrome map and `Syn_δ := syn({e : wt(e) ≤ δn})`. Then
`γ` close ⟺ `syn(f₁) + γ·syn(f₂) ∈ Syn_δ`, and bad ⟹ close, so

> **`ε_mca(𝒞,δ) ≤ |{γ : syn(f₁)+γ·syn(f₂) ∈ Syn_δ}| / |𝔽|`** — the fraction of a **line in
> syndrome space** that lands in the syndrome image of the Hamming ball.

Equivalently, since `syn^{-1}(σ)` is a coset: **`γ` is good exactly when its coset has minimum
weight `> δn` — i.e. when it is a DEEP coset, a hole.** So the safety side reads:

> **almost every point of every line in syndrome space is a hole.**

That is the first time the programme's "holes" object appears on the *safety* side; until now deep
holes were only the attack's fuel (`u₁` a deep hole in KKH). And the annealed density of `Syn_δ` is
`Vol_q(δn)/q^{n−k}` — the **GV ratio** — which crosses `ε*` at exactly the corpus's
`t* = 520175`, `δ = 0.4960783`. The certified attack sits `4 079` coordinates below that, at
`t = 516096`. **Counting has 4 079 coordinates of slack over the attack and still cannot prove
anything, because the adversarial line is not equidistributed against `Syn_δ`.**

*Scope:* this bound is vacuous when the whole line is `δ`-close (`p(L) = 1`), which is precisely
the case the proximity-gap dichotomy exists to handle. It is a reformulation, not a new bound.

## 6. What single input would close Chain IV

A one-body bound on `|G|`. The one structural fact not yet used in Chain IV is the **group
structure of `ℒ`**, which is the only thing Chain III uses without loss. Concretely:

> **Open (86-A).** Bound `#{c ∈ 𝒞 : (c−f₁)/f₂ is constant on ≥ (1−δ)n points of μ_n}` by
> `ε*|𝔽|` for `δ < 1−ρ−2/256`, **without comparing two codewords.**

Two handles that are one-body and unused: (i) the fibres of `Φ_c` are `μ_{n/s}`-closed for
resolution-`s` configurations, which is R83's filtration applied *inside* the transposed problem;
(ii) `Φ_c` is a **rational function of degree `< k` over `f₂`**, so a large fibre is a
`(c − f₁ − γf₂)`-vanishing set — the corpus's band object, at width `n−k` rather than `w`.

## 7. Fences

Chains I and II are closed **analytically and unconditionally** — those are derivations, not
measurements, and they say the published positive machinery cannot reach the window at any rate.
Chain IV's Theorem 86.1 and Lemma 86.2 are proved and verified at one parameter set
(`p=17,n=8,k=4`), which is small; the verification tests the *statements*, not their behaviour at
scale. Corollary 86.3's scope conditions (`δ < 1/2`, `|Z| < (1−2δ)n`) are stated and the
complementary stratum (`f₂` within `2δ` of a codeword) is **not handled here**. §4's clique bound
is correct and vacuous at the target — recorded as a closed sub-route, not a result. §5 is a
restatement of the proximity gap in syndrome coordinates and claims no new bound. The `4 079`
coordinate figure uses the corpus's banked `t*` values (cross-checked against `s*` = 4113/3358/
2261/1409) and the R83/corpus attack radius. **The safety side remains at Johnson. The prize is not
proved.**
