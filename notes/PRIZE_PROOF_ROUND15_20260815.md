# THE PRIZE, RIGOROUSLY — ROUND 15: the support obstruction, and the death of the dual route
**2026-08-15.** Instruction: a *coding-theory* proof of the information-theoretic bound. The
handoff ranked the **dual/MacWilliams route** first and called it "the only unblocked route
found". This round took that route, derived it end-to-end — and it dies, for a reason that also
corrects the statement of the open problem itself.

> **The prize is not proved.** What this round delivers is (a) a **refutation of (★) as written**
> in `HANDOFF_PRIZE_PROOF_20260815.md` §4 and `PRIZE_SYNTHESIS_20260815.md` §2 — the
> coset-weight-distribution form of the remaining statement is **false**, by a factor `2^{128}` at
> the prize, because it drops the mutual-agreement exclusion; (b) an exact **shortening identity**
> tying the excluded and un-excluded counts to the weight enumerator; (c) a proof that the
> **Delsarte LP over `W`'s weight enumerator is exactly trivial** (`B ≤ q+1`), sharp, and not
> repairable by better test functions or by the annulus variant; and (d) the measured fact that
> **`B` is not a function of `A_w(W)`** — so no MacWilliams/Krawtchouk/LP argument can ever
> certify it. Routes 1 and 2 of the handoff are retired. The corrected target is stated in three
> equivalent support-side forms, and the next round is registered against them.

`HANDOFF.md` (the parallel session's crystal program) untouched per instruction.

---

## 0. Notation

`𝒞 = RS[𝔽,ℒ,k]`, `ℒ = μ_n` smooth, `q = |𝔽|`, `L = n−k`, surplus `s`, radius `t = L−s`,
`d(𝒞) = L+1 > t`. `W = 𝒞 + ⟨f₁,f₂⟩` a 2-dimensional extension; directions of `W/𝒞` are the `q+1`
projective points `[α:β]`. For `T ⊆ [n]` write

> `W(T) := { c ∈ W : supp(c) ⊆ T }`,  `dim W(T) ∈ {0,1,2}` for `|T| ≤ t`

(the ceiling 2 because `W(T) ∩ 𝒞 = 0`: a codeword supported in `T` has weight `≤ t < d(𝒞)`).
`a_i := #{ |T| = t : dim W(T) = i }`. `A_w(W)` is the weight enumerator; `μ = C(n,t)q^{−s}`,
`qμ` the entropy floor.

**The dictionary** (this is Round 13's P-L1, with the exclusion kept):

| ε_mca language | shortening lattice |
|---|---|
| `f₁+γf₂` is `(S,δ)`-close, `S = T^c` | `W(T)` meets the class `[γ]` |
| the pair is *jointly* `(S,δ)`-close | `dim W(T) = 2` |
| **`γ` is bad** | `∃T, |T| ≤ t : dim W(T) = 1` and `W(T) ⊆ [γ]` |

So `B = #{ directions witnessed by some T with dim W(T) = 1 }`, and the un-excluded count
`B̃ := #{ directions whose coset contains a word of weight ≤ t }` is the same count with
`dim W(T) ≥ 1`.

## 1. Theorem P-N1 — (★) as stated is false

> **Theorem P-N1.** Let `s ≥ 2` and `t ≥ 1`. For the pair `(f₁,f₂) = (e₁,e₂)` (two distinct
> coordinate indicators):
>
> 1. `Σ_{0<w≤t} A_w(W) = q²−1` — **every** nonzero word of `W` outside `𝒞` of weight `≤ t` is
>    accounted for, and **every** one of the `q+1` directions has a coset word of weight `≤ 2 ≤ t`,
>    i.e. `B̃ = q+1`;
> 2. `B = 2`, the two coordinate directions `[1:0]`, `[0:1]`.
>
> Consequently `max_W B̃ = q+1 = 2^{255}+1` at the prize, against the target `2^{127}`: the
> statement **"(★) the number of classes of `W/𝒞` whose coset contains a word of weight `≤ t*` is
> at most `2^{127}`" is false by a factor `2^{128}`**, for every rate and every `t* ≥ 1`.

*Proof.* Words of `W` are `c + αe₁ + βe₂`, `c ∈ 𝒞`. If `c ≠ 0` then `wt ≥ d(𝒞) − 2 = L−1 > t`
(using `s ≥ 2`), so the words of weight `≤ t` are exactly the `q²−1` nonzero `αe₁+βe₂`, of weight
`≤ 2 ≤ t`; each of the `q+1` directions contains `q−1` of them, giving (1).

For (2): a direction with `α,β ≠ 0` has all its words supported on `{1,2}`, so any witness `T`
contains `{1,2}`; but then `e₁,e₂ ∈ W(T)`, `dim W(T) = 2`, and the witness is a joint explanation
— excluded. (No other `T` can witness it: `αh₁+βh₂ = Σ_{x∈T}c_xh_x` is a linear relation among
`≤ t+2 ≤ L` columns of the parity check of an MDS code, hence trivial.) For the direction `[1:0]`,
take any `T ∋ 1` with `2 ∉ T`: then `W(T) = ⟨e₁⟩` is 1-dimensional, so `S = T^c` witnesses `e₁`
while `e₂|_S ≠ 0` is a weight-one word of `𝔽^S`, not in the MDS code `𝒞|_S` — the pair is *not*
jointly explained. Same for `[0:1]`. ∎

**Registered prediction, refuted.** This round registered `B = 0` for the counterexample. It is
`B = 2`: the two coordinate directions survive the exclusion, because a member of the pair can be
individually close on a set where its partner is not. The refutation does not touch P-N1's
purpose — `2 ≪ 2^{127} ≪ q+1` — but it is the exact reason the exclusion is subtle: it is *not*
"the pair is close ⟹ discard", it is per-witness.

**Where the error entered.** Round 13's P-L1 is correct as a sparse-cone statement ("counting only
components `V_T` that do **not** contain `P`"), but its "equivalently" clause, and every
restatement after it — synthesis §2, handoff §4, and handoff routes 1–2 — dropped the exclusion.
Everything built on the un-excluded form is void; everything built on the sparse-cone form stands.

## 2. Theorem P-N2 — the shortening identity

> **Theorem P-N2.** For every 2-dimensional extension `W` and every `t < d(𝒞)`:
>
> > **`a₁(q−1) + a₂(q²−1) = Σ_{w=1}^{t} A_w(W)·C(n−w, t−w)`.**
>
> The left side is the witness census of the `t`-sets, split into the `B`-relevant (`a₁`) and the
> jointly-explained (`a₂`) parts; the right side is the weight enumerator below the radius. In
> particular `B ≤ a₁` and the weight enumerator determines `a₁` **only up to `a₂`**.

*Proof.* Double-count pairs `(c,T)` with `c ∈ W\{0}`, `|T| = t`, `supp(c) ⊆ T`. Summing over `T`
gives `Σ_{|T|=t}(q^{dim W(T)} − 1)`, i.e. the left side. Summing over `c` gives, for each `c` of
weight `w ≤ t`, the number `C(n−w,t−w)` of `t`-sets containing its support. ∎

`B ≤ a₁` is the exact form of the union bound: each `T` with `dim W(T) = 1` serves at most one
direction (a line not inside a subspace meets it once), and each bad direction has at least one
such `T`. Its mean is the entropy floor: `E[a₁] ≈ C(n,t)(q+1)q^{−s} ≈ qμ`, so the union bound is
tight *in the mean* and the entire question is its worst case.

## 3. Theorem P-N3 — the Delsarte LP is exactly trivial, and sharply so

> **Theorem P-N3.** Call `f : 𝔽_q^n → ℝ` *admissible* if (i) `f ≥ 1` on the ball of radius `t`,
> (ii) `f ≥ 0` everywhere, (iii) `f̂(y) ≤ 0` for every `y` of weight `≥ k+1` (the possible nonzero
> weights of `W^⊥ ⊆ 𝒞^⊥`). Then every admissible `f` has
>
> > **`Σ_x f(x) ≥ q^{n−k}`**,
>
> hence the Delsarte/Poisson bound for a `(k+2)`-dimensional extension is
> `#{c ∈ W : wt(c) ≤ t} ≤ |W| f̂(0) = q^{k+2−n}Σ_x f(x) ≥ q²`, i.e. `B ≤ (q²−1)/(q−1) = q+1`:
> **the trivial bound**. The loss is exactly the reciprocal of the syndrome density,
> `q²/(q²μ) = 1/μ = 2^{139}` at rate 1/16.

*Proof.* Poisson summation on `𝒞`: `Σ_{c∈𝒞} f(c) = |𝒞| Σ_{y∈𝒞^⊥} f̂(y)`. Since `𝒞^⊥` is MDS with
minimum distance `k+1`, every nonzero `y ∈ 𝒞^⊥` has `f̂(y) ≤ 0` by (iii), so
`Σ_{c∈𝒞} f(c) ≤ |𝒞| f̂(0) = q^{k}·q^{−n}Σ_x f(x)`. The left side is `≥ f(0) ≥ 1` by (i). ∎

**The bound is attained, so no test function can do better.** By P-N1 the extension
`W = 𝒞+⟨e₁,e₂⟩` has exactly `q²−1` nonzero words of weight `≤ t`. So

> **`max_W Σ_{0<w≤t} A_w(W) ≥ q²−1`** over honest 2-dimensional extensions of RS,

and *any* valid upper bound on the word count — LP, MacWilliams, Krawtchouk shell sums, coset
rigidity, anything — is `≥ q²−1 = 2^{510}`, while certifying `B ≤ 2^{127}` through
`B ≤ N/(q−1)` needs `N ≤ 2^{382}`. **Overshoot: `2^{128}`, unconditionally.**

**The annulus repair fails too.** The natural fix — drop the small-weight range, majorize only
`t/2 < w ≤ t`, which removes the `f(0) ≥ 1` obstruction above — is killed by a second family:
take `f₁,f₂` supported on one common `t`-set. Then all `q²−1` mixed words have weight `≈ t`, all
of them in the annulus, and `B` stays at the floor (measured: §4, `N = 15744 ≈ 1.67q²` with `A_6 =
15072` at `(q,n,k,s) = (97,16,8,2)`). The same construction defeats any weight-window variant that
contains the critical stratum `w = t` — and the critical stratum is where the entropy floor lives,
so no variant can avoid it.

> **Corollary P-N3′ (routes 1 and 2 are retired).** The dual/MacWilliams route and MDS coset
> rigidity both bound the *word/class count*, which is `q²−1`-large while `B` is floor-small.
> Neither can certify the safe half. This corrects the handoff's ranking, where they stood 1st
> and 2nd and were described as "the only unblocked route found".

## 4. Verification (exact and exhaustive — `experiments/prize_round15_20260815.py`)

The engine computes `dim W(T)` for **every** `T` with `|T| ≤ t` by left-nullspace over `𝔽_q`, and
derives `B`, `B̃`, `a_i` and — by Möbius inversion of `q^{dim W(T)}−1` over the subset lattice —
the weight enumerator `A_w(W)`. Data banked in `notes/data_prize_round15.txt`.

| cell | pair | `B` | `B̃` | `Σ_{w≤t}A_w` | `a₁` | `a₂` |
|---|---|---|---|---|---|---|
| `q=17,n=8,k=2,s=2,t=4` | `(e₁,e₂)` | **2** | **18 = q+1** | **288 = q²−1** | 40 | 15 |
| " | common `t`-set | 5–6 | 18 | 304–320 | 17–18 | 1 |
| " | random | 3–5 | 3–5 | 48–144 | — | 0 |
| `q=97,n=16,k=8,s=2,t=6` | `(e₁,e₂)` | **2** | **98 = q+1** | **9408 = q²−1** | 4004 | 1001 |
| " | common `t`-set | 51–56 | 98 | 15072–17376 | 119–153 | 1 |
| " | random | 54–59 | 54–59 | 7584–8448 | — | 0 |

- `(e₁,e₂)`: `A_w = [0, 2(q−1), (q−1)², 0, …]` exactly, i.e. `[0,192,9216,0,0,0,0]` at `q=97`,
  and `a₂ = C(n−2,t−2) = 1001`, `a₁ = 2C(n−2,t−1) = 4004` — the closed forms of P-N1, matched
  exactly at both cells.
- **P-N2 verified on 8 random pairs at two cells** — `48=48`, `48=48`, `144=144`, `64=64`,
  `8160=8160`, `8448=8448`, `8064=8064`, `7584=7584` — an identity check, not a sample.
- The Möbius weight enumerator was cross-checked against brute-force enumeration of all `q^{k+2} =
  83521` words at the small cell on 4 pairs: identical.
- **Cross-engine agreement:** the random pairs at `(97,16,8,t=6)` give `B = 54,56,59` against
  Round 13's independently-computed `B = 54` and `B = 51` at the same cell.
- **The locator form of §5.3 is verified as an identity, not a fit.** For 6 random pairs across
  both cells, `dim W(T) = 2 − rank[H_{σ₁}Λ_T ; H_{σ₂}Λ_T]` held for **every** `T` of size `t`
  (all `C(8,4) = 70` and all `C(16,6) = 8008` sets, `0` mismatches), and the locator-side `B`
  reproduced the lattice-side `B` exactly (`3,2,3` and `49,52,49`). This confirms both the
  reversal identity `∏_{S}(1−xX)·∏_{U}(1−xX) = 1−X^n ≡ 1 (mod X^L)` and the placement of the
  exclusion at `(a,b) = (0,0)`.
- **`B` does not factor through `A_w(W)`** (4000 random pairs, `q=17,n=8,k=2,s=2`): 41 distinct
  weight enumerators occur, and the enumerator `A = [0,0,0,16,128]` occurs with **`B = 7, 8` and
  `9`**; `A = [0,0,0,0,48]` occurs with `B = 2` and `B = 3`. Two extensions of the *same* code with
  *identical* weight enumerators and different `B`: **no function of the weight enumerator can
  bound `B`.** This is the decisive form of §3 — it kills the route as a class, not one attempt.

## 5. What survives: the corrected target, in three equivalent forms

> **(★₂)** For every 2-dimensional extension `W = 𝒞+⟨f₁,f₂⟩` of `RS[𝔽,μ_n,k]`,
> `B := #{ directions of W/𝒞 witnessed by some T, |T| ≤ t*, with dim W(T) = 1 } ≤ 2^{127}`.

Equivalently (each is a literal restatement, no loss):

1. **Shortening lattice.** `B ≤ a₁ = #{|T| = t : dim W(T) = 1}`, whose mean is `qμ`.
2. **Sparse cone** (Round 13 P-L1, exclusion kept). With `P = ⟨Hf₁,Hf₂⟩ ⊂ 𝔽^L`,
   `B = #{ directions of P lying in some `V_T = ⟨h_x : x∈T⟩` with `P ⊄ V_T }`.
3. **Locator / key equation** (Round 4 P-D's frame, made exact). Let `σ_i ∈ 𝔽[X]/X^L` be the
   reversed top-`L` coefficients of `f_i`. Then `f` agrees with a codeword off `U` (`|U| = t`)
   **iff** `σ·Λ_U` has vanishing coefficients at `X^t,…,X^{L−1}`, where
   `Λ_U(X) = ∏_{x∈U}(1−xX)` — because `∏_{x∈S}(1−xX)·∏_{x∈U}(1−xX) = 1−X^n ≡ 1 mod X^L`, so the
   *complementary* locator is the inverse of the agreement polynomial. Hence, with `H_σ` the
   `s×(t+1)` Toeplitz matrix `(H_σ)_{i,r} = σ_{t+i−r}`:
   > `B = #{ distinct ratios −a/b : Λ | X^n−1, deg Λ = t, (a,b) := (H_{σ₁}Λ, H_{σ₂}Λ) ≠ 0, a ∥ b }`.
   The exclusion is exactly `(a,b) ≠ (0,0)`; the divisor set has `|Div_t(X^n−1)| = C(n,t)`
   elements and the rank-`≤1` locus in `𝔽^{2s}` has density `q^{1−s}`, whose product is the
   entropy floor `qμ` — the floor is the transversality count of the pencil against the divisors.

Form 3 is the one with the domain in it: **`Λ` must divide `X^n−1`**, `n = 2^{20}`. The
`GV_CONNECTION` finding ("the threshold is a parameter, the difficulty is the domain") is exactly
the statement that `Div_t(X^n−1)` — and not the linear algebra — carries the hardness.

## 6. One positive consequence of the exclusion (and its exact limit)

> **Lemma P-N4 (weight rigidity under no-joint-explanation).** If `a₂ = 0` — no `t`-set jointly
> explains the pair — and `w₁` is the minimum weight of `W\{0}` attained at `c₁`, then **every**
> word of `W` of weight `≤ t − w₁` is a scalar multiple of `c₁`.

*Proof.* If `c` is independent of `c₁` with `wt(c) ≤ t−w₁`, then `|supp(c₁) ∪ supp(c)| ≤ t`;
extend to `T` of size `t`, and `dim W(T) ≥ 2`, i.e. `a₂ > 0`. ∎

So the exclusion *does* have weight-level content — it forces the low-weight part of `W` into a
single direction. **But it is exactly vacuous where it matters:** at `w₁ = t` the range
`w ≤ t−w₁` is empty. The critical stratum `w = t`, which carries the entropy floor, is untouched
by any weight-level consequence of the exclusion. That is the sharp statement of why §3 cannot be
repaired: what is needed is not the weights but *which* `t`-sets, and no weight-enumerator
functional sees supports.

## 7. Corrections logged this round

1. **(★) as stated is false** (§1). The un-excluded coset-class count is `q+1` at the prize, not
   `≤ 2^{127}`. Handoff §4, synthesis §2, and Round 13 P-L1's "equivalently" clause are corrected
   to (★₂). *The reduction is unharmed; only its restatement was.*
2. **The dual/MacWilliams route (handoff route 1) is dead**, not merely hard, and so is **MDS
   coset rigidity as a target** (route 2) — §3 and the measured non-factoring in §4. Coset
   rigidity remains interesting as an *input*, never as the statement to be proved.
3. **Registered prediction refuted**: `B = 0` for `(e₁,e₂)`; the truth is `B = 2` (§1).
4. **The synthesis's rate-1/16 slack is stale**: `PRIZE_SYNTHESIS_20260815.md` §2 says `2^{11.1}`
   (from the pre-Stirling ledger `qμ = 2^{115.9}`); the corrected ledger in the handoff §3 gives
   `log₂ qμ = 106.6` and slack **`20.4` bits**. Use the handoff's numbers.

## 8. Round 16 registration

1. **The transversality form (§5.3) at small `s`.** For `s = 1` the rank-`≤1` condition is
   `a ∥ b` in `𝔽¹` — automatic — so `B = #{distinct ratios over Div_t}`; derive the exact law
   there and climb in `s`. *Kill criterion:* if the `s=1` law does not extend past `s=2`, drop.
2. **A support-side no-go or bound.** Ask of the union bound `B ≤ a₁` the question §3 answered for
   weights: is there a family with `a₁ ≫ qμ` and `B ≈ qμ`? (The `(e₁,e₂)` family has
   `a₁ = 4004 ≫ qμ = 82.6` with `B = 2` — so **yes**, and `a₁` is *also* not the right handle.)
   Register the next candidate handle: the census restricted to `T` that are **minimal** witnesses,
   `#{T : dim W(T) = 1, W(T) has a word of support exactly T}`, whose mean is still `qμ`.
   *Kill criterion:* a family with that census `≫ qμ` and `B ≈ qμ` kills it too.
3. **Divisor-side incidence.** In form 3, bound `#{Λ ∈ Div_t(X^n−1) : rank[H_{σ₁}Λ; H_{σ₂}Λ] = 1}`
   using that `Div_t` is the set of degree-`t` divisors of `X^{2^m}−1` — i.e. a multiplicative
   condition against a linear one. This is the first formulation in which the smooth domain is the
   *only* remaining structure, and it is where the season's structured/generic split lives.
4. **Do not** re-attempt: MacWilliams/LP/Krawtchouk on `A_w(W)` (§3, closed); pairwise and
   second-moment (saturation, Round 13 §3); union-bound-over-lines (P-M1).

## 9. Fences

P-N1, P-N2, P-N3, P-N4 are complete proofs with their hypotheses stated (`s ≥ 2` in P-N1; `t <
d(𝒞)` throughout). The verification is **exact and exhaustive** over the shortening lattice at two
cells — an identity check, not sampling — with an independent brute-force cross-check of the
weight enumerator and cross-engine agreement with Round 13 at `(97,16,8,6)`. The non-factoring in
§4 is measured over 4000 random pairs at one small cell: it exhibits explicit witnesses, so it is
a **proof by example** that `B` is not a weight-enumerator functional, and it is not a claim about
how large the spread grows. §3's no-go is a theorem about a *method class* (bounds that read only
`|W|`, `d(W^⊥)`, and `A_w(W)`), not about the prize. The corrected target (★₂) is stated, not
proved. **The prize is not proved.** `HANDOFF.md` untouched per instruction.
