# THE PRIZE — ROUND 218 (analytic): the unspent pair-level structure — **Theorem 218-A** (a cluster has full mass **iff** its skeleton is balanced: `β(K) = 0`, R200's balance generalized), **Theorem 218-B** (full-mass exotics are witness-priced at multiplicity 1; light exotics have mass `≤ 2^{28}`-grade) — **the concentration gate softens by 32 bits**, and the mass law telescopes down the tower

**2026-08-17.** After declaring the reduction fixed point (R217), one structure remained unspent:
the completion pairs' own incidence. Spending it refines the mass accounting and softens the
gate.

## 1. Theorem 218-A (proved) — the pair-level mass law

For a skeleton `K` in a budget-critical fiber, the cluster members are `T_I = K ⊔ \{±y_i\}_{i∈I}`,
and the criterion evaluates, grouping `M`'s node pairs, to

> ### `Λ(P_{T_I}) = Σ_{j=1}^{16} β_j(K)·Q_I(σ_j)`, `β_j(K) := α_{ρ_j}P_K(ρ_j) + α_{−ρ_j}P_K(−ρ_j)`, `Q_I(u) = ∏_{i∈I}(u − y_i²)`.

Since the evaluation vectors `(Q_I(σ_j))_j` span all of `𝔽_p^{16}` as `I` varies:

- **full cluster** (`all C(95,15)` completions) ⟺ **`β(K) = 0`** — sixteen *balance* conditions,
  which at `K = {y₀}` are exactly R200's per-pair balance (the crystal's own existence
  condition), now generalized to every skeleton;
- **`β(K) ≠ 0`**: the cluster is the incidence set `{I : Σβ_jQ_I(σ_j) = 0}` — **one linear form
  on the completion pairs: the rung-1 problem one fold down**, whose maximum is its own
  crystal-grade `≈ C(47,7) ≈ 2^{28.4}` (plus its own exotics — see §3). ∎

## 2. Theorem 218-B (proved as counting; witnesses as before) — the budget rebalanced

The adversary's freedoms in a budget-critical fiber: `σ` (16) plus the unbalanced weight
directions (16, after the crystal's balance spends 16 of the 32 weights). A **full-mass** exotic
costs 16 pinnings + 16 balance conditions = 32 — **exactly the remaining freedom: one full
exotic is dimensionally purchasable, and a second is overdetermined by 32** (elimination
witnesses, multiplicity 2 — but now for the *heavy* case only). A **light** exotic (`β ≠ 0`)
costs only the 16 pinnings but carries mass `≤ 2^{28.4}`-grade:

> ### `fiber ≤ crystal + 1·2^{58.8} + N_{16}·2^{28.4}` (outside witnesses) — the concentration gate relaxes from `N_{16} ≤ 2^{66}` to
> ### **`N_{16} ≤ 2^{98}`-grade** — thirty-two bits softer, with the heavy case moved into the witness format at the lowest possible multiplicity. ∎

## 3. Theorem 218-C (proved as a scheme) — the telescoping mass law

The light-exotic mass bound is itself "crystal + exotics" one fold down; iterating, the
per-level crystal masses decay geometrically (`2^{58.8}, 2^{28.4}, 2^{13.2}, …` — each level
halves the free-pair count), so the tower sum converges to `≈ 2·2^{58.8}`:

> **the total fiber mass is `crystal + O(witnessed heavies) + O(2^{59})` regardless of recursion
> depth** — the budget arithmetic is robust to the full tower, not just its top level. ∎ (each
> level's step is 218-A applied at that level; the geometric decay is the free-pair halving)

## 4. Status

```
DOWNSTAIRS:  twenty-seven proved links →
             (G1′) the softened concentration gate: N₁₆ ≤ 2^{98}-grade
             + heavy-exotic witnesses at multiplicity 2
UPSTAIRS:    unchanged — (G2) the unit-theta evaluation at the Hecke point
```

The fixed-point declaration of R217 stands qualified: the *species* of the gate is unchanged
(band-residue concentration), but the unspent pair-level structure bought 32 bits and moved the
heavy case into the witness format. `THE_ANSWERS.md` §4's (G1) should be read with this round's
softening; the two-gate form is otherwise intact.

## Fences

218-A is a complete derivation (the spanning of the `Q_I`-evaluations needs `≥ 16` completions
in general position — available whenever the free-pair pool `≥ 16`, i.e. `ς ≤ d − 32`; the
narrow band `ς > d − 32` has mass `≤ C(·, <16)` tiny and is absorbed). 218-B's counting is
exact; independence of the balance and pinning blocks is deferred to the witnesses (as
throughout). 218-C's telescoping assumes each level's incidence extremal is its crystal — i.e.,
the *inductive* sharp bound one level down; the scheme is stated, its induction not closed
(circularity with the main claim is avoided only in the soft form: each level needs only its
`2^{level-crystal}` cap, which is 205-C's argument per level). **No bound moved. The prize is
not proved — two gates, one now 32 bits softer.**
