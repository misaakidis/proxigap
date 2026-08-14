# THE CLIQUE BOUND IS UNCONDITIONAL: `M ≤ ⌊δn⌋+1` all the way to capacity
**2026-08-14.** Instruction: push `M ≤ t+1` past `2t ≤ n−k`. **Done — the hypothesis comes off
entirely.** The registered CLIQUE conjecture of `AFFINE_COLLAPSE` is now a theorem:

> **Theorem VII.** If `t ≤ n−k` — i.e. `δ ≤ 1−ρ`, below capacity, which is the whole meaningful
> range — then **every clique has size `≤ t+1`.** No other hypothesis.

The old proof spent `2t ≤ n−k` on a wasteful bound. Recovering it needs one observation: the sets
`T*_γ = S_γ ∩ T*` are **pairwise disjoint**, so the MDS step only ever needs the *surplus*, and
disjointness then does the counting for free. Verified in
`experiments/clique_unconditional_20260814.py`: the five structural predictions hold on every
clique of every line tested, and `M = t+1` is **attained at every radius up to `t = 28`** — deep
inside the region `2t > n−k` the old proof could not reach. Consequence: the collapse range of
`AFFINE_COLLAPSE` loses its cap and becomes `δ < 1−ρ^{1/3}` outright, gaining 14% at rate 1/8 and
29% at rate 1/16. **The prize is still not proved.** HANDOFF untouched per instruction.

---

## 1. Where the old hypothesis was being spent

The old route localized the pair onto `T* = W_K^c` and then needed a codeword to vanish on
`S_γ \ T*`, bounding that by `|S_γ| − |T*| ≥ (n−t) − t`. Hence `2t ≤ n−k`.

But **`S_γ` does not meet all of `T*`.** By definition `T* = {x : x ∈ T_γ` for all but at most one
`γ ∈ K}`. So put

> **`T*_γ := {x ∈ T* : x ∉ T_γ}`.**

Two facts, both immediate from that definition:

- **(i) `S_γ ∩ T* = T*_γ` exactly** (`S_γ = T_γ^c`);
- **(ii) the `T*_γ` are pairwise disjoint** — a point of `T*` misses *at most one* `T_γ`, so it
  belongs to at most one `T*_γ`.

Fact (ii) is the whole content. It says the localized support `T*` is **partitioned** among the
members of the clique (plus a common part `T*_all` lying in every `T_γ`), so the `m` members are
competing for room inside a set of size `≤ mt/(m−1) ≈ t`. That is already a clique bound waiting to
be read off — no MDS argument required for the counting itself.

## 2. Theorem VII and its proof

> **Theorem VII (clique bound, unconditional below capacity).** Let `t ≤ n−k` and let `K` be a
> clique of size `m ≥ 2`. Then `m ≤ t+1`.
>
> *Proof.* Write `s₀ := n−k−t ≥ 0` for the surplus, take the clique's data `(a,d)`, and gauge to
> `u = f₁−a`, `v = f₂−d`, so `supp(u), supp(v) ⊆ T*` (Lemma 5) and badness is unchanged.
>
> **(1) On `S_γ`, `u + γv = 0`** for every `γ ∈ K` — immediate from affineness `c_γ = a + γd`, with
> no MDS input.
>
> **(2) Every `T*_γ` is non-empty.** Two cases.
> *If `|T*_γ| ≤ s₀`:* `u|_{S_γ}` is supported in `S_γ ∩ T* = T*_γ`, so any codeword agreeing with
> `u` on `S_γ` vanishes on `S_γ \ T*_γ`, a set of size `≥ (n−t) − |T*_γ| ≥ n−t−s₀ = k`; being MDS it
> is zero. Hence `u ∈ V_{T_γ} ⟺ u|_{S_γ} = 0`, and likewise for `v`. Now if `v|_{S_γ} = 0` then by
> (1) `u|_{S_γ} = 0` too, so **both** lie in `V_{T_γ}` — contradicting badness. So some
> `x ∈ S_γ ∩ T* = T*_γ` has `v(x) ≠ 0`, and `T*_γ ≠ ∅`. (The case `γ = 0` is included: then
> `u|_{S_γ} = 0`, so badness forces `v ∉ V_{T_γ}`, i.e. `v|_{S_γ} ≠ 0`, the same conclusion.)
> *If `|T*_γ| > s₀ ≥ 0`:* then `|T*_γ| ≥ 1` outright.
>
> **(3) Count.** The `m` sets `T*_γ` are non-empty and pairwise disjoint subsets of `T*`, so
> **`m ≤ |T*|`**. And every `x ∈ T*` lies in at least `m−1` of the `T_γ`, so
> `(m−1)|T*| ≤ Σ_{γ∈K}|T_γ| ≤ mt`, giving `|T*| ≤ mt/(m−1)`.
>
> Combining, `m ≤ mt/(m−1)`, i.e. `m−1 ≤ t`, i.e. **`m ≤ t+1`**. ∎

The only hypothesis used is `s₀ ≥ 0`, i.e. `t ≤ n−k`. Beyond capacity `V_T` has dimension `≥ n` and
the whole set-up degenerates, so this is the weakest hypothesis the statement could carry.

**What changed conceptually.** The old proof asked the MDS property to kill a codeword on the whole
localized support and paid `2t`; the new one asks it only on the *`γ`-specific slice* `T*_γ`, whose
sizes sum to at most `|T*|`. Disjointness converts "each member needs a coordinate of its own" into
the bound directly. The counting that used to be an afterthought is now the argument, and the MDS
step is demoted to establishing non-emptiness.

## 3. What was measured

`q=97, n=32, k=2`, so capacity is `t ≤ 30` and the old proof reached only `t ≤ 15`. Sweeping
`t = 6…29` over monomial pencils, extremizers, random lines and the census witness, checking the
proof's structure directly rather than inferring it:

- **C1** `S_γ ∩ T* = T*_γ`, **C2** pairwise disjoint, **C3** all non-empty, **C4** `m ≤ |T*|`,
  **C5** `(m−1)|T*| ≤ Σ|T_γ|` — **all hold on every clique of every line, at every radius.**
- **C6** `M ≤ t+1` holds throughout, and is **attained exactly** (`M = t+1`) at every `t` from 6 to
  **28** — including the entire payoff region `t = 16…28` where `2t > n−k` and the old proof was
  silent. At `t = 29` (`B = 97`, every slope bad) the bound holds with slack, `M = 25 ≤ 30`.

The previously registered evidence — `M = 25 = t+1` on the `B=58` census witness at `t=24` — is now
explained rather than merely observed: it is the theorem, attained.

## 4. Consequences for the range

`AFFINE_COLLAPSE`'s Theorem VI needed `M ≤ t+1`, and therefore carried the cap `δ ≤ (1−ρ)/2`. That
cap is now gone, leaving only the cube-root criterion:

| `ρ` | original `(1−ρ)/3` | with the cap | **now** `1−ρ^{1/3}` | gain vs capped | Johnson |
|---|---|---|---|---|---|
| 1/2  | 0.1667 | 0.2063 | **0.2063** | — | 0.2929 |
| 1/4  | 0.2500 | 0.3700 | **0.3700** | — | 0.5000 |
| 1/8  | 0.2917 | 0.4375 | **0.5000** | **+14.3%** | 0.6464 |
| 1/16 | 0.3125 | 0.4688 | **0.6031** | **+28.7%** | 0.7500 |

At the two high rates the cube-root criterion was already binding, so nothing moves. At the two low
rates the clique cap was the binding constraint and its removal is the whole gain — the elementary
range is now `×1.71` and `×1.93` the original `(1−ρ)/3`, and sits at 77% and 80% of Johnson.

The **exact** determination (`max B = ⌊δn⌋+1`, `ε_mca = (⌊δn⌋+1)/q`) is unchanged in range: it
still needs the divided-difference collapse `3t ≤ n−k`. But its proof simplifies — the old route
went through the localization theorem and its `2t ≤ n−k`; now Theorem VII gives `B = |Γ| ≤ t+1`
directly once Theorem III makes `Γ` a single clique.

## 5. Fences

Theorem VII is a complete proof from [ABF26] Def 4.3, MDS-ness, and Lemma 5 of `AFFINE_SELECTOR`
(whose own proof is unconditional). It bounds clique size, **not** `B`: the number of cliques is
still unbounded, so this does not by itself bound the bad-slope count — Theorem VI is what converts
it, and that still carries the cube-root criterion. The clique structure depends on the canonical
witness choice, as before. Measurements are at one small instance and test the identities and the
attainment, not the asymptotics. `1−ρ^{1/3}` remains below Johnson at every rate and far below
capacity; **WEAK-BC and the prize remain open.** HANDOFF untouched per instruction.
