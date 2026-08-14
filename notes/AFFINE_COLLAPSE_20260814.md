# PUSHING THE COLLAPSE PAST 3t: the covering dichotomy, and why witness sets cannot avoid each other
**2026-08-14.** Instruction: attack the triple intersection. Done — the `3t ≤ n−k` hypothesis of
`AFFINE_SELECTOR`'s Theorem III is **not** the real obstruction, only its worst case. Replacing it
with a counting statement about how three witness sets can sit inside `[n]` moves the elementary
range from

> `δ ≤ (1−ρ)/3`   to   **`δ < min(1 − ρ^{1/3}, (1−ρ)/2)`**

— a gain of **24% at rate 1/2 and 50% at rates 1/8 and 1/16**, and at the low rates it lands
exactly on the unique-decoding radius. The price is that past `(1−ρ)/3` the bound degrades from the
exact `⌊δn⌋+1` to `O(δn)`. Verified in `experiments/affine_collapse_20260814.py`: all four
registered predictions hold on 18 audits, and the engine is **tight** — on the season's `B = 58`
witness the minimum union over non-collapsing triples equals `d = n−k+1` on the nose. **The prize
is still not proved.** HANDOFF untouched per instruction.

---

## 1. Where the `3t` actually came from

Theorem III collapsed the divided differences because `d_{γγ'} − d_{γ'γ''}` is a codeword vanishing
on `S_γ∩S_{γ'}∩S_{γ''}`, and `3t ≤ n−k` made that intersection too big for a nonzero codeword.
Turn it around and the content is a **dichotomy**, with no size hypothesis at all:

> **Lemma 6 (Covering Dichotomy).** For any three bad slopes, **either** all three pairwise divided
> differences coincide — the triple lies in a single clique — **or** the three witness sets cover:
> `|T_γ ∪ T_{γ'} ∪ T_{γ''}| ≥ d := n−k+1`.
>
> *Proof.* If two of the three differ, their difference is a **nonzero** codeword; by Lemma 3 both
> equal `f₂` on `S_γ∩S_{γ'}∩S_{γ''}`, so it vanishes there. A nonzero MDS codeword has `≤ k−1`
> zeros, so that intersection has `≤ k−1` points, and its complement is the union of the three
> `T`'s. ∎

Theorem III is now visibly just the crude corollary: `|T∪T∪T| ≤ 3t`, so `3t < d` kills the second
branch outright. **The hypothesis was never about triples — it was about the worst case of a union.**

**The dichotomy is exactly tight.** On the `B = 58` census witness, and on the `B = 33` monomial
pencil, the minimum union over all non-collapsing triples is **31 = d** precisely. Not `≥ d` with
room — equal. The mechanism is calibrated to the minimum distance and nothing else.

## 2. The slack: witness sets cannot avoid one another

`3t` assumes three witness sets are disjoint. But there are `B` of them, each of size `≤ t`, all
inside `[n]`, with `Σ_γ |T_γ| ≤ Bt`. Once `Bt > n` they are **forced** to overlap, and the typical
union of three is far below `3t`.

> **Lemma 7 (Overlap forcing).** Let `m_x = #{γ ∈ Γ : x ∈ T_γ}`, so `Σ_x m_x ≤ Bt`. Then
> `Σ_{triples} |T_γ∪T_{γ'}∪T_{γ''}| = Σ_x [C(B,3) − C(B−m_x,3)] ≤ n[C(B,3) − C(B(1−δ),3)]`,
> so the mean union satisfies `μ̄ ≤ n(1−R)`, `R := C(B(1−δ),3)/C(B,3)`.
>
> *Proof.* The first equality counts incidences `(triple, x)` with `x` in the union. The summand
> `m ↦ C(B,3) − C(B−m,3)` is **concave** (because `y ↦ C(y,3)` is convex), so Jensen applies with
> `m̄ = Σm_x/n ≤ Bδ`, and the summand is increasing. ∎

`R ≤ (1−δ)³` always, with `R → (1−δ)³` as `B` grows; quantitatively
`1−R ≤ 1−(1−δ)³ + 3δ(1−δ)²/(B−2)`. So

> **mean union `≲ n(1−(1−δ)³)`, versus the worst case `3δn`.**

At `δ = 0.3` that is `0.657n` against `0.9n`. Measured means sit comfortably under the bound in
every audit (e.g. `31.01 ≤ 31.58` on the `B=58` witness).

## 3. Counting cliques instead of collapsing them

Two exact book-keeping identities (both measured, both exact):

- pairs partition: `Σ_cliques C(m_r,2) = C(B,2)`;
- monochromatic triples are exactly the within-clique triples: `#mono = Σ_cliques C(m_r,3)`.

> **Theorem VI (extended collapse bound).** Let `M` be the largest clique, `d = n−k+1`, and
> `F_∞ := n(1−(1−δ)³)/d`. If `F_∞ < 1` then
>
> > **`B ≤ 2 + (M − 2 + c)/(1 − F_∞)`,  where `c = 3nδ(1−δ)²/d`.**
>
> *Proof.* By Lemma 6 every non-mono triple has union `≥ d`, so by Lemma 7
> `#nonmono ≤ μ̄·C(B,3)/d =: F·C(B,3)` and `#mono ≥ (1−F)C(B,3)`. But
> `#mono = Σ_r C(m_r,3) = Σ_r C(m_r,2)(m_r−2)/3 ≤ ((M−2)/3)·C(B,2)`. Comparing and cancelling,
> `(1−F)(B−2) ≤ M−2`. Finally `F ≤ F_∞ + c/(B−2)` by the quantitative form of Lemma 7, so
> `(1−F_∞)(B−2) ≤ M−2+c`. ∎

With the clique bound `M ≤ t+1` from `AFFINE_SELECTOR` (which needs `2t ≤ n−k`) and `c = O(δn)`,
this gives `B = O(δn)`, hence `ε_mca = O(n/q)`.

**The new range.** `F_∞ < 1 ⟺ n(1−(1−δ)³) < n−k+1 ⟺ (1−δ)³ > (k−1)/n`, i.e. essentially

> **`δ < 1 − ρ^{1/3}`**, capped by the clique bound's `δ ≤ (1−ρ)/2`.

| `ρ` | old `(1−ρ)/3` | `1−ρ^{1/3}` | clique cap `(1−ρ)/2` | **new effective** | Johnson `1−√ρ` |
|---|---|---|---|---|---|
| 1/2  | 0.1667 | 0.2063 | 0.2500 | **0.2063** | 0.2929 |
| 1/4  | 0.2500 | 0.3700 | 0.3750 | **0.3700** | 0.5000 |
| 1/8  | 0.2917 | 0.5000 | 0.4375 | **0.4375** | 0.6464 |
| 1/16 | 0.3125 | 0.6031 | 0.4688 | **0.4688** | 0.7500 |

> **SUPERSEDED the same day.** The "clique cap" column is gone: Theorem VII of
> `CLIQUE_UNCONDITIONAL_20260814.md` proves `M ≤ t+1` for all `t ≤ n−k`, so the effective range is
> the `1−ρ^{1/3}` column throughout — **0.2063 / 0.3700 / 0.5000 / 0.6031**. The two low-rate rows
> improve by 14.3% and 28.7%. The table is kept as the record of the intermediate state.

Two things are worth reading off. At the **high** rate the cube-root criterion binds; at the **low**
rates the clique bound binds *(as of this note; see the box above — it no longer does)*, and the
route then reaches exactly `(1−ρ)/2`, the unique-decoding radius — which is where the classical
correlated-agreement results sit. And `j`-wise versions are
strictly worse: the criterion becomes `(1−δ)^j > ρ`, decreasing in `j`, so **triples are optimal**
— the mechanism cannot be improved by looking at more slopes at once.

## 4. What was measured

`experiments/affine_collapse_20260814.py`, `q=97, n=32, k=2` (old range `t ≤ 10`, clique cap
`t ≤ 15`, cube-root criterion `t ≤ 21`), 18 audits over the census witness, monomial pencils,
extremizers at `t = 6…21`, and adversarial climbs seeded at the extremizer:

- **P1, the engine** — every non-monochromatic triple covers `≥ d`: holds everywhere, with equality
  attained (min union `= 31 = d`) on both far-regime lines.
- **P2, book-keeping** — both identities exact on every line.
- **P3, Jensen** — measured mean union under `n(1−R)` on every line.
- **P4, conclusion** — the derived bound holds wherever `F < 1`, and is correctly vacuous
  (`F ≥ 1`) on the two far-regime lines at `t = 24`, which sit outside the range. That vacuity is
  the point: the criterion is not idle, it genuinely switches off where it should.
- Adversarial climbs at `t = 12, 14, 15, 18` — all **past** the old `3t` range — never beat the
  extremizer (`B = t+1`) and remained **single-clique**, i.e. the collapse itself keeps holding
  well beyond where it is proved.

## 5. Honest accounting

**Gained.** The `3t` hypothesis is replaced by a criterion with a real mechanism behind it —
witness sets cannot avoid each other — extending the elementary range by 24–50% and reaching the
unique-decoding radius at low rates.

**Lost.** Below `(1−ρ)/3` the earlier round gave `max B = ⌊δn⌋+1` *exactly*; past it Theorem VI
gives only `O(δn)`, with a constant blowing up as `F_∞ → 1`. Exactness does not survive the push.

**Still short.** The range remains below Johnson `1−√ρ` at every rate, and far below capacity
`1−ρ`; the prize needs `δ → 1−ρ`. Two things now block further progress, and they are different
from the old one: (i) ~~the clique cap `2t ≤ n−k`~~ — **REMOVED the same day: the CLIQUE
conjecture is now Theorem VII of `CLIQUE_UNCONDITIONAL_20260814.md`, so this note's range loses its
cap and becomes `δ < 1−ρ^{1/3}` outright: 0.5000 at rate 1/8 (was 0.4375) and 0.6031 at rate 1/16
(was 0.4688)**; (ii) ~~Markov in Theorem VI~~ — **ADDRESSED the same day
(`MARKOV_REFINED_20260814.md`): a two-point floor and one-sided Chebyshev drive `F` to exactly 0 on
the extremal family, giving `B ≤ M` attained (vs `B ≤ 120.8` at `t=24`) — but Markov turns out to
be near-tight *where it fails* (slack 0.050 outside the range vs 0.608 inside), and a barrier
family exists in which every triple covers `≥ d`. So the refinement buys CONSTANT, not RANGE, and
the cube-root criterion is intrinsic to the union-statistics route.** Original text: a
second-moment or a structural bound on the *distribution* of triple unions, rather than
its mean, is the natural next lever.

## 6. Fences

Lemmas 6–7 and Theorem VI are complete proofs from [ABF26] Def 4.3 plus MDS-ness, given the clique
machinery of `AFFINE_SELECTOR` (whose `M ≤ t+1` needs `2t ≤ n−k`; past that the theorem still holds
with `M` as measured, not as bounded). The table's `1−ρ^{1/3}` uses `(k−1)/n ≈ ρ`, exact up to one
coordinate. Lemma 7's Jensen step needs `C(y,3)` extended convexly to real `y ≥ 0`, which it is.
Measurements are at one small instance and test the identities, not the asymptotics. Nothing here
proves WEAK-BC or the prize, and the range remains below the published state of the art. HANDOFF
untouched per instruction.
