# The interleaving boundary term S: pinned, measured, and refuted as a descent route

*2026-07-21. Attacks the one object the challenge needs that had never been attacked directly.
**Two findings.** (1) A correction: `S` is a **nonnegative cardinality, not a signed count** — my
own `conditional_chain.md` characterisation was wrong, and job (3a)'s involution approach is
therefore inapplicable. (2) The verdict: `S` does **not** resist because it is arithmetically deep;
the `S`-descent is blocked by a **budget/scale-invariance obstruction** that is independent of any
bound one might prove on `S`, and short by a factor `Θ(log n)` at any constant rate. Numerics:
`experiments/boundary_S_census.py` (exact brute-force census over all candidates). Do not touch
`tex/`.*

---

## 1. The object, pinned exactly

From `rung_theorem.md` (Lean: `Proxigap/Rung.lean`, `rung_agr`, 0 sorry). Word `r:μ_n→𝔽_p` with
pair split `r_e,r_o` on `μ_{n/2}`; candidate `c∈P_{<k}` with coefficient split
`c(x)=q_0(x²)+x q_1(x²)`; `A=q_0−r_e`, `B=q_1−r_o`. Then
```
agr^{(2)} = #{y∈μ_{n/2} : A(y)=B(y)=0},
S         = #{y∈μ_{n/2} : A(y)² = y·B(y)², (A(y),B(y))≠(0,0)},
agr_n(c,r) = 2·agr^{(2)} + S.                                    [THEOREM]
```

**Transparent meaning (the identity is a trivial partition).** For `y` with roots `{x,−x}`,
`c(±x)−r(±x)=A(y)±xB(y)`. `A²=yB²` with `(A,B)≠(0,0)` forces `B≠0` and `A/B=±x`, i.e. **exactly one
of the two points agrees**. So
> **`S` = the number of antipodal fibres `{x,−x}⊂μ_n` on which `c` agrees with `r` at exactly one
> of the two points**, and `agr^{(2)}` = the number of fibres agreeing at both. The identity is the
> partition of the agreement set by fibre type (`0`,`1`,`2` agreements per fibre) — elementary
> bookkeeping, carrying no arithmetic content by itself.

**Sign structure: THERE IS NONE. [CORRECTION]** `S` is a cardinality, `0 ≤ S ≤ n/2`. My
`conditional_chain.md §3.3` called it "a signed collision count on fibre words" — **retracted**.
(The corpus phrase "`g`-scale twisted collisions", `core_object.md` rung 5, refers to the `S`-census
`T(s_0)`, not to signs inside `S`.) The only candidate signed refinement,
`S_± := #{A=xB} − #{A=−xB}`, is **not well defined**: swapping the chosen root `x↦−x` exchanges the
two branches, so `S_±` flips sign and is not an invariant of the fibre. **Job (3a) is inapplicable.**

**Range, and the worst case is attained.** `S` can be as large as `n/2`: given any `c`, define `r` by
`r(x)=c(x)`, `r(−x)=c(−x)+1` on each fibre; then every fibre is odd, `S=n/2`, `agr^{(2)}=0`. Verified
(`adversarial` word: `max S = 4 = n/2` at `n=8`; `max S = 8 = n/2` at `n=16`). **So no word-uniform
bound on `S` itself exists.** The object a bound must address is instead
```
T_r(s_0) := #{c ∈ P_{<k} : S(c,r) ≥ s_0},        and one needs  sup_r T_r(s_0)  small.
```

## 2. The budget — what the recursion tolerates

From the kernel-equivalence lemma (`rung_theorem.md` (a)): `Λ_a(n) ≤ Λ^{int}_{⌈(a−s_0)/2⌉}(n/2) +
T(s_0)`, iterated. Write `n_i=n/2^i`, block dimension `k_i=k/2^i` (**dimension is preserved and
splits**, `rung_theorem.md` Cor. 2), threshold `a_i`, relative agreement `α_i=a_i/n_i`. Then
```
a_{i+1} = (a_i − s_0^{(i)})/2   ⟹   α_{i+1} = α_i − s_0^{(i)}/n_i .
```
So **the cost of a rung is exactly the relative S-threshold `s_0^{(i)}/n_i`**, and the total budget is
the initial relative agreement `α_0 = 1−δ`:
```
Σ_{i<j}  s_0^{(i)}/n_i   <   1−δ ,          j ≈ log₂ n rungs needed to reach bounded order.
```

## 3. Measurements (exact, `boundary_S_census.py`)

**(i) Identity verified** for every candidate and every word tested. ✓

**(ii) The mean of `S` is exact and word-independent.**
`E_c[S] = (n/2)·2(p−1)/p² = n(p−1)/p²` — because `#{c: c(x)=r(x)}=p^{k−1}` and
`#{c: both}=p^{k−2}`, so each fibre is odd for exactly `2p^{k−2}(p−1)` candidates. Verified to 4 dp:
`0.4429` (`n=8,p=17`, `=128/289`), `0.8858` (`n=16,p=17`), `0.1904` (`n=8,p=41`, `=320/1681`) —
**identical across random, zero, and adversarial words.** At prize scale `p≈n²` this is `≈1/n`: the
*typical* candidate has `S=0`.

**(iii) But the typical LIST MEMBER has `S = Θ(δn)`.** Conditioned on `agr ≥ a` — the only candidates
the recursion sees — `S` tracks the random-agreement-set prediction `a(1−a/n)`:

| `a` | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| measured `E[S \| agr≥a]` (`p=17,n=16,k=3`) | 1.43 | 2.08 | 2.76 | 3.26 | 3.27 | 3.50 |
| prediction `a(1−a/n)` | 0.94 | 1.75 | 2.44 | 3.00 | 3.44 | 3.75 |

At `a=(1−δ)n` this is `S ≈ δ(1−δ)n` — **a constant fraction of `n`.**

**(iv) `T_r(s_0)` is essentially its union bound** (so the obstruction is real, not an artefact of a
lossy estimate). At `p=41,n=8,k=3`: `T(1)=12215` vs UB `13448`; `T(2)=875` vs `984`; `T(3)=29` vs
`32` — **tight to ~10%**, and far above the interpolation floor `p^{k−s_0}` (`1681, 41, 1`). Hence
```
T_r(s_0) ≍ C(n/2,s_0)·2^{s_0}·p^{k−s_0},   so  T_r(s_0) ≤ n^{o(1)}  requires  s_0 ≳ 2k.
```
**Threshold validated:** the first `s_0` with `T=0` is `6 = 2k` at `(p=17,n=16,k=3)`; `4 = 2k` at
`(p=17,n=8,k=2)`; `7` vs `2k=8` at `(p=17,n=16,k=4)` (capped by `n/2=8`). ✓

## 4. The verdict: a scale-invariance obstruction, not arithmetic depth

Two independent routes give the same answer.

**(A) Via the `T`-threshold.** Requirement `s_0^{(i)} ≳ 2k_i`. Cost per rung:
```
s_0^{(i)}/n_i  ≳  2k_i/n_i  =  2(k/2^i)/(n/2^i)  =  2k/n  =  2ρ      — INVARIANT in i.
```
Total over `j` rungs: `2ρ·j < 1−δ`, i.e. **`j < (1−δ)/(2ρ)`**.

**(B) Via the typical `S` of a list member.** For the recursion to do work at all, `s_0` must exceed
the `S` of the members being descended, `≈ δ(1−δ)n_i`; cost per rung `≈ δ(1−δ)`, giving
**`j < 1/δ`**.

> **Both give `j = O(1)` rungs affordable, while `j ≈ log₂ n` are needed to reach bounded order.
> Shortfall: a factor `Θ(log n)`.**

**The mechanism is scale invariance.** The rung halves the level *and* the block dimension, so the
only ratio that matters, `k_i/n_i = ρ`, is **invariant**. Each rung therefore costs the same constant
fraction of relative agreement, and there is no gain from descending — the descent is *neutral*, in
exactly the sense the arithmetic side found for the fold (`layer2_discussion_log §4`:
"2-smoothness makes the problem exactly self-similar — a renormalization fixed point"). Here the same
neutrality appears **combinatorially**, on the boundary term.

**Crucially this is independent of any bound on `S`.** Even granting the strongest conceivable
`S`-bound, the threshold arithmetic `a→(a−s_0)/2` alone forces the shortfall. So:

> **The `S`-descent is refuted as a route to agreement `Θ(n)` at constant rate — not shown hard,
> refuted.** It survives only in regimes of no interest: `ρ = O(1/log n)` (vanishing rate) from (A),
> or `δ = O(1/log n)` from (B) — and `δ=O(1/log n)` is far **below** the Johnson radius `1−√ρ=Θ(1)`,
> hence worthless.

**Answering job (4)'s framing directly:** the tower does **not** have two independent hard arithmetic
steps. It has one hard arithmetic step (the kernel / max-fibre control) and one route (`S`-descent)
that is blocked for a *soft*, structural reason. That is worth knowing precisely because it is
cheaper than the alternative: no further arithmetic effort should be spent on bounding `S`.

## 5. What would have to change

Any repair must break the scale invariance of §4 — i.e. a rung that does **not** halve dimension and
level together. Two shapes, both currently absent:
1. **An unbalanced rung**: descend the level by `2` while descending dimension by `<2` (or not at
   all), so `k_i/n_i` *decreases*. The coefficient split `m_0+m_1=m` is exactly balanced, so this
   requires a different splitting of the candidate space.
2. **A joint bound**, replacing the crude either/or split `Λ_a ≤ Λ^{int} + T(s_0)` by a bound using
   the *joint* law of `(agr^{(2)}, S)`. Measured (iii) shows the joint law is close to the
   random-agreement-set model, so this would have to exploit a correlation the data does not show.

## 6. Status

| item | verdict |
|---|---|
| `S` definition, range `[0,n/2]`, meaning (# odd antipodal fibres) | **pinned; identity is a trivial partition** |
| "`S` is a signed collision count" (`conditional_chain.md §3.3`) | **RETRACTED — `S` is a nonneg cardinality** |
| Job (3a) involution / parity argument | **inapplicable** — no signs; `S_±` not root-choice invariant |
| Word-uniform bound on `S` itself | **impossible** — `S=n/2` attained (adversarial word, verified) |
| `E_c[S] = n(p−1)/p²`, word-independent | **[THM, verified to 4 dp]** |
| `E[S \| agr≥a] ≈ a(1−a/n) = Θ(δn)` for list members | **[MEASURED]**, matches prediction |
| `T_r(s_0) ≍ C(n/2,s_0)2^{s_0}p^{k−s_0}`; `T` small ⟺ `s_0 ≳ 2k` | **[MEASURED, tight to 10%; threshold `s_0*=2k` confirmed]** |
| Per-rung cost `= 2ρ` (route A) or `δ(1−δ)` (route B), **scale-invariant** | **[DERIV, two independent routes agree]** |
| `S`-descent to bounded order at constant rate | **REFUTED — short by `Θ(log n)`, independent of any `S`-bound** |
| Does the tower have two hard arithmetic steps? | **No** — one hard arithmetic step; the `S`-route is blocked structurally |
