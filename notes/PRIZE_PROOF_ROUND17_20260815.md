# THE PRIZE, RIGOROUSLY — ROUND 17: the two functors of the tower, and what the sporadics are doing here
**2026-08-15.** Instruction: keep exploring the geometry of the tower and settle the interpolation
question left open by Round 16; `q = 97` is special and must be controlled for.

> **The prize is not proved.** This round (a) finds the mechanism Round 16's model was missing and
> in doing so **withdraws Round 16's charge against P-G2** — the season's coset charge was right,
> and its scope is now exactly identified; (b) **answers the interpolation question: no**, the
> tower's power-of-two granularity is a theorem, not an accident, so the Round-16 corrected table
> stands including rate 1/2's 17-coordinate margin; (c) gives the threshold as a **recursion over
> the tower** that reproduces the corrected table exactly; and (d) explains **why the season's
> sporadic primes bear on the prize at all** — they are the primes at which the attack's count
> degrades, and the prize's field is far too large for any of them to help.

`HANDOFF.md` untouched per instruction. Web search remains lifted by user instruction.

---

## 1. The tower has two functors, not one

For `m | n`, `s = n/m`, the tower level `μ_m ⊆ μ_n` gives **two** maps, and `RS` is closed under
both. That is the whole of what "smooth" buys the adversary.

> **Theorem P-P1 (the two functors).**
> **(quotient)** `π : μ_n → μ_s`, `x ↦ x^m`. Pullback `π^*g(x) = g(x^m)` preserves relative
> Hamming distance exactly and satisfies `π^*RS[μ_s, j] ⊆ RS[μ_n, jm]`. **Rate and relative radius
> are preserved; the length divides by `m`.**
> **(fibre)** `ι : cμ_m ↪ μ_n`, a coset. Restriction satisfies `RS[μ_n,k]|_{cμ_m} = RS[μ_m,k]`
> twisted by `c` (for `k ≤ m`), since `P(cζ) = Σ_i (p_ic^i)ζ^i`. **Dimension is preserved; the rate
> multiplies by `M := n/m`; the length divides by `m`.**
>
> A generic evaluation domain is not a group and admits neither.

The two are dual and they power two different attacks. The quotient side was Round 16 (the KKH
family); the fibre side is below, and it is the season's own.

## 2. Theorem P-P2 — the fibre mechanism (and the reconciliation with P-G2)

> **Theorem P-P2 (class exchange).** Let `M = n/m` with `k ≤ m`, and let `f₁, f₂` be **a different
> codeword on each coset of `μ_m`** (`f_i = c_{i,j}` on class `j`). If
>
> > `k + σ − 1 ≤ m`  (equivalently `|A| − 1 ≤ m`),
>
> then every ordered pair of distinct classes together with a point of the second class yields one
> bad direction, and `B = M(M−1)·m = (M−1)·n`, all of them MCA-bad.

*Proof.* Take `A` = `k+σ−1` points of class `j₁` plus one point `x` of class `j₂ ≠ j₁`. A codeword
`P` agreeing with `αf₁+βf₂` on `A` must equal `αc_{1,j₁}+βc_{2,j₁}` (they agree on `k+σ−1 ≥ k`
points), so the only remaining condition is at `x`:
`D_{α,β}(x) = 0` where `D_{α,β} := α(c_{1,j₁}−c_{1,j₂}) + β(c_{2,j₁}−c_{2,j₂})` — one linear
condition on `[α:β]`, i.e. **one direction per exchange point**. The pair is not jointly explained
on `A`: a codeword agreeing with `f₁` on all of `A` would have to be `c_{1,j₁}`, and
`c_{1,j₁}(x) ≠ c_{1,j₂}(x)` generically. ∎

**Verified exactly** (three primes × the admissible cells, `experiments/` this round): predicted
`M(M−1)m = 16` at `n=16, k=4, m=8, M=2`, measured `B ∈ {14,15,16}` at `q = 97, 113, 193` (the
occasional `14/15` is two exchange points giving the same direction). At every **inadmissible**
cell (`m < k+σ−1`, e.g. `k=8, σ=3`) the same construction gives `B ∈ {0,1}` — the admissibility
condition is sharp, not decorative.

> **Correction to Round 16 — withdrawn.** Round 16 §5 said P-G2's coset charge (`all
> subgroup-structured badness ≤ 2^{25}`) was *contradicted* by the KKH family. It is not. P-G2
> bounds the **fibre** side, and its bound is right: the fibre count is
> `(n/m − 1)·n ≤ (n/k − 1)·n < n²/k`, which at the prize is
>
> | rate | `m` | `M` | fibre count |
> |---|---|---|---|
> | 1/2 | — | 1 | **0** (needs `k+σ−1 ≤ n/2`, false at `ρ=1/2`) |
> | 1/4 | `2^19` | 2 | `2^{20}` |
> | 1/8 | `2^18` | 4 | `2^{21.6}` |
> | 1/16 | `2^17` | 8 | `2^{22.8}` |
>
> — polynomial in `n`, never binding, and comfortably inside P-G2's `2^{25}`. **The KKH family is
> on the quotient side, which P-G2 never covered.** So the season's charge is correct and Round
> 16's finding is not a contradiction of it but a discovery of the other half of the tower. The
> two-line summary of the season's error: *it charged the fibre side and never looked at the
> quotient side.*

**Why the two sides have such different sizes.** The fibre mechanism pins its direction with a
*single* exchange point, so its count is (number of class pairs) × (points per class) — polynomial.
The quotient mechanism inherits an entire **binomial** from the shorter problem — exponential.
Local versus global; algebraic versus entropic.

## 3. Theorem P-P3 — the interpolation question, answered

Round 16 asked whether a hybrid witness (`a` full cosets plus `c` free points) can fill the gaps
between the tower's powers of two. It can, and the accounting is exact:

> **Theorem P-P3 (partial pullback).** Fix a level `m | gcd(n,k)`, take `A` with `a` full cosets of
> `μ_m` (over `S ⊆ μ_s`, `|S| = a`) plus `e` extra points in `e` distinct further cosets. If
> `a ≥ k/m` then closeness on `A` descends **exactly** to closeness at level `s` on `S ∪ π(E)`,
> the level-`s` surplus being `σ_s = a + e − k/m`, while the length-`n` surplus is
>
> > **`σ = m·σ_s − (m−1)·e`,  `0 ≤ e ≤ σ_s`.**
>
> Hence `B_max(n,k,σ) ≥ B_max(n/m, k/m, σ_s)` for every such `(m,σ_s,e)`.

*Proof.* Write `P = Σ_{i<m} x^iP_i(x^m)`, `deg P_i < k/m`. On a full coset over `y`, the `m`
equations `Σ_i x^iP_i(y) = g(y)` have a Vandermonde matrix, forcing `P_0(y) = g(y)` and
`P_i(y) = 0` for `i ≥ 1`. With `a ≥ k/m` such `y`, each `P_i` (`i ≥ 1`) vanishes at more points
than its degree, so `P = P_0(x^m)` is a pullback and the extra points impose conditions at
`π(E)`. ∎

> **Corollary P-P3′ (the granularity is a theorem).** The `q`-free case is `σ_s = 1` (at surplus 1
> the rank-`≤1` condition on a `2×1` matrix is **vacuous**, so *every* agreement set witnesses a
> direction). But `e ≤ σ_s = 1` forces `σ ∈ {m, 1}`. **So only the tower levels themselves admit a
> `q`-free quotient mechanism; every intermediate surplus pays at least one factor of `q`**, the
> best available being `C(n/m, n/m − k/m − ⌈σ/m⌉)·q^{1−⌈σ/m⌉}`.

Checked against the prize: at rate 1/2, surplus in `(4096, 8192]` gives at best
`C(256,126)q^{−1} = 2^{−2}` (level 4096, `σ_s=2`) or `C(128,63) = 2^{124.2}` (level 8192,
`σ_s=1`), both under `2^{127}`; at rate 1/16, surplus in `(2048, 4096]` gives at best
`C(256,17) = 2^{86.7}`. **The Round-16 corrected table is unchanged, and rate 1/2's 17-coordinate
survival is structural after all** — it rests on `2^{20}` having no divisor between `4096` and
`8192`, and nothing interpolates across that gap for free.

## 4. Theorem P-P4 — the threshold as a recursion over the tower

> **Theorem P-P4.** Let `σ*(N,K)` be the level's own entropy (Elias/GV) threshold — the least `Σ`
> with `C(N, N−K−Σ)·q^{1−Σ} ≤ ε*q`. Then
>
> > **`s*(n,k) = 1 + max_{m | gcd(n,k)} m·( σ*(n/m, k/m) − 1 )`**,
>
> the `m = 1` term being the classical entropy floor and the `m = s*` term the KKH family.

Verified against the corrected table: rate 1/16, `m = 2048`: the level `(512, 32)` has
`σ_s = 1` unsafe (`C(512,33) = 2^{172.8}`) and `σ_s = 2` safe (`C(512,34)/q = 2^{−78.7}`), so
`σ* = 2` and the term is `2048·1 = 2048`; the `m=1` term is `1408`; `s* = 2049` ✓. Rate 1/2,
`m = 4096`: `σ* = 2`, term `4096`; `m = 8192`: `C(128,63) = 2^{124.1} ≤ 2^{127}` so `σ* = 1` and
the term is `0`; `m=1` term `4112`; `s* = 4113` ✓. **All four rates reproduced exactly.**

The reading: *a smooth-domain code is only as safe as the safest transported threshold of its
quotients*, and the transport `σ_s ↦ mσ_s` amplifies the level's own **integer rounding** by `m`.
That amplified rounding — not any new entropy — is what beats the classical floor.

## 5. Why the sporadics matter

Every tower mechanism counts **distinct values of a symmetric function of subsets of the domain**:

| mechanism | the count is |
|---|---|
| KKH §2 (sums) | `#{ Σ_{y∈S} y : S ⊆ μ_s, |S| = r }` |
| KKH App. A (products) | `#{ ∏_{y∈S} (ζ − y) : S ⊆ μ_s, |S| = r }` |
| fibre exchange | `#{ roots of D_{α,β} }`, i.e. distinct exchange points |

Two subsets collide iff a difference of two such symmetric functions — an algebraic integer in
`ℤ[ζ_s]` — **vanishes mod `p`**, i.e. iff `p` divides its norm. Over `ℚ` the cyclotomic rigidity of
`Φ_{2^j}(X) = X^{2^{j−1}} + 1` makes the only forced relations the antipodal ones `ζ + (−ζ) = 0`.
**The primes where extra vanishing occurs are exactly the season's `m`-term sporadics**, and there
the adversary's count *drops*. Measured (`|S| = 4`, `S ⊆ μ_8`, generic value `C(8,4) = 70`):

| `p` | 17 | 97 | 113 | 193 | 241 | 257 | 337+ … 65537 |
|---|---|---|---|---|---|---|---|
| resonance depth of `μ_16` | **3** | **4** | 5 | 5 | 5 | — | — |
| # distinct **sums** | **17** | 41 | 41 | 41 | 41 | 41 | 41 |
| # distinct **products** | **16** | **62** | **62** | 70 | 69 | 70 | **70** |

Three things fall out of that table.

1. **Sporadics are a *defence*, not an attack.** At `p = 17` (a `(3,16)`-sporadic, depth 3) the
   product count collapses `70 → 16`; at `p = 97` (the season's `(3,32)` sporadic, depth 4) it
   drops to `62`; from `p ≥ 193` it is the full `70`. The field's arithmetic can only *reduce* the
   structured count. **At the prize's field (`≈2^{255}`) no such collision is available, so the
   structured counts are at their maximum `C(n/m, k/m+1)` with no discount** — which is exactly
   what Round 16 assumed, now justified rather than assumed.
2. **Sums are systematically lossy; products are not.** `41 < 70` at *every* prime: the sum
   `Σ_{y∈S}y` has forced collisions because `μ_8` is closed under negation, so any `S` containing
   an antipodal pair loses it. The product `∏(ζ−y)` has no such forced relation. This is precisely
   why **KKH's Appendix A (products) needs no additive combinatorics and no `p > s^{s/2}`
   hypothesis while their §2 (sums) needs both** — their Remark 5 says so; the table measures it.
   Round 16 instantiated the product version, which is why the prize-scale count is clean.
3. **The Teichmüller ceiling is the bridge.** P-C1's `p ≤ m^{φ(n)}` says an `m`-term resonance can
   only exist below a fixed bound, so for large fields the sporadic protection vanishes
   identically. KKH's Lemma 1 (`if p > s^{s/2}, all subset sums are distinct`) is the same
   statement in the attacker's language. **The season's arithmetic programme and the prize's
   structured sector are the same object seen from the two sides: one classifies where the
   char-0 rigidity fails, the other exploits where it holds.**

So the honest one-line answer to "how do sporadics touch the prize": *the structured count is a
count of distinct subset symmetric functions; char-0 cyclotomic rigidity makes them distinct and
powers the attack; a sporadic prime is a place where the reduction mod `p` breaks that rigidity and
the attack loses count; the prize's field is far too large for any sporadic to reach it.*

## 6. The `q = 97` control

`q = 97` is genuinely special — measured resonance depth **4** for `μ_16` against **5** for
`113, 193, 241` (a subsum-free 4-term vanishing sum of 16th roots of unity exists mod 97 and not
mod the others), and its KKH product count is `62 < 70`. Every structural claim of this round was
therefore measured at `≥ 3` primes. All of them are stable across primes: the fibre count
(`14–16` vs predicted `16`), the admissibility threshold `m ≥ k+σ−1`, the pullback monotonicity
(36/36 pairs), and the model/measurement agreement in §7. **No conclusion in Rounds 16–17 rests on
`q = 97`;** the Round-16 verification cells used `q ∈ {65537, 12289, 40961}` and the Round-17
pullback and fibre cells used `q ∈ {97, 113, 193, 241}`.

## 7. The model, and what it now predicts

> **`MaxB(σ) ≈ max{ C(n,t)q^{1−σ}` (entropy) `, max_{m | k, m ≥ σ} C(n/m, k/m+1)` (quotient) `,
> max_{k+σ−1 ≤ m ≤ n/2} (n/m − 1)n` (fibre) `, C(n/m, ⋅)q^{1−⌈σ/m⌉}` (partial pullback) `}`**

At the prize the second term binds at rates 1/4, 1/8, 1/16 and the first at rate 1/2; the third is
`≤ 2^{22.8}` everywhere and the fourth is `q`-suppressed. **The corrected threshold table of Round
16 is unchanged by this round.**

*(Small-cell test of the completed model at `n=16, k=4`, three primes, with fibre seeds now in the
search — see `notes/data_prize_round17_geometry.txt`; the pre-fibre run had `measured/model` of
`2.83×` at `σ=3`, which is exactly the fibre term `16` that the model was missing.)*

## 8. Round 18 registration

1. **Composite functors.** The tower is 21 levels deep and the two functors compose: quotient to
   level `s`, then fibre inside the quotient, and vice versa. Does any composite beat both?
   *Kill criterion:* if the composite count never exceeds `max(quotient, fibre)` at `n ∈ {16,32}`
   across three primes, drop it and promote the model of §7 to a conjecture.
2. **The `σ_s = 1` universality.** At surplus 1 every agreement set witnesses a direction, so
   `B = #distinct ratios` — a pure equidistribution question about `(e_1,…)` of subsets of `μ_s`.
   The whole quotient side reduces to it. Register: is the count exactly
   `min(q+1, C(s,k+1))` for every non-sporadic field?
3. **Sporadics as a design lever.** If a sporadic prime provably lowers the structured count, is
   there a `p ≡ 1 mod 2^{20}` below `2^{256}` whose arithmetic lowers the KKH count below
   `2^{127}` at surplus 2048? That would *raise* `δ*` for that field and make the prize's answer
   field-dependent in a new way. Cheap to test on the resultant side; expensive to certify.

## 9. Fences

P-P1, P-P2, P-P3 and its corollary are proved above with hypotheses stated (`k ≤ m` and
`k+σ−1 ≤ m` for the fibre mechanism; `a ≥ k/m` for the partial pullback). P-P4 is verified against
the four rates, not proved as an upper bound — it is a *lower*-bound recursion (each term is a
construction) plus the conjecture that nothing else exists. The §5 table is exact enumeration at
`|S| = 4, S ⊆ μ_8` for the listed primes; the identification of the collision primes with the
season's `m`-term sporadic lists is an identification of mechanism, and the season's laws count
sums **with repetition** (`N₃` counts `1+ζ₁+ζ₂ = 0`) while §5's resonance depth requires distinct
elements — which is why `257` appears in the season's `(3,16)` list but has depth `None` here.
Every measured `max B` is a **lower** bound from a bounded adversarial search. **The prize is not
proved.** `HANDOFF.md` untouched per instruction.
