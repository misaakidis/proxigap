# Commit path after compose(1): Deg-only Target E / Conjecture B

*2026-07-20. Follows `layer2_compose1_glue_test.md` (full-`F_3` LIVE) and
`V_JD_mix_equals_conic.md`. This is the active attack, not a new endpoint.*

## What compose(1) buys

On the true Layer-2 sum (`F_3 = dense+axes+origin`):

| piece | measured role |
|---|---|
| **Gen** (both endpoints generic) | cancels: `|Gen|/|NP| ≲ 0.19` (usually `≪0.1`) |
| **Deg** (≥1 endpoint degenerate) | carries: `|Deg|/|NP| ≳ 0.8` |
| **Non** (non-resonant) | ≈0 (dense-line artifact only) |

So the open content of (JD-mix) / Layer 2 / Target E is **not** generic GKR
cancel — that half is empirically free. It is the **degenerate / resonant
additive core**, already identified with collision-conic `O(1)` /
Conjecture B (`targetE_extremal_proof_attempt.md`).

## Degenerate classes (AG → additive)

`J` is *degenerate* if any of:

1. **repeats** — `|#J| < 3` (e.g. `(j,j,k)`), so `𝒢_J` reducible (`𝟙⊕Sym²` risk);
2. **zero** — some `j_i ≡ 0` (trivial twist factor);
3. **antipode** — some `j_i + j_k ≡ 0` (rank-1 / involution risk).

(`layer2_monodromy_attempt.md` §3.)

Subtype split on full `F_3` (`p∈{41,73,97}`, `d∈{5,6,8}`): **no single exclusive
tag owns NP**. Exclusive mass is mostly **mixed** (pair touches ≥2 tags, or
the two endpoints use different tags). Overlapping “touches repeat” is often
large (`≳0.7`). Do **not** hope to kill only antipodes or only zeros —
treat Deg as one additive package.

## Reduced theorem to prove

On prize `s=2^v ≈ √p` (hence `3∤s`):

> **Conjecture B.** For `(u,v)≠(0,0)`,
> `N(u,v) = #(μ_s² ∩ C_{u,v}) = o(s^{2/3})`
> (ideally `O(1)`, or `O((s²/p)(log s)^C)`).

With Theorem A (`N(0,0)=0` when `3∤s`), this ⇒ Target E / Layer-2 Deg core.

Equivalently (JD-mix face): the resonant Vinogradov error from degenerate
tensors is `O(s³)` (or better), matching the triangle after Gen cancel.

## What not to spend budget on

- Generic-class AG cancel for the mixing gap (already small in the sum).
- Dense-line NonRes (artifact; full `F_3` kills it).
- Gas-class formulas, beyond-Lemma-3 Stepanov, (JD-alg)⇒mixing (dead/blocked).

## Concrete next probes (ordered)

1. **Pencil-averaged max** with `(0,0)` removed: use `∑N²` identity at `3∤s`
   to bound `#{(u,v)≠0: N>T}` — see if Deg-only reading of Layer 2 suggests
   a truncated moment that isolates nonzero fibers
   (`targetE_own_objects.md`, compose(3) fallback).
2. **Shkredov / energy increment** on two-condition counts for non-cube
   disc-`−3` conics (`two_condition_stepanov.md`) — still open, but now the
   *only* AG-side budget that matters for Deg.
3. **Explicit Deg→conic map**: for each Deg pattern (rep / zero / ant), write
   the matched-coset Vinogradov weight as an explicit additive count on
   `μ_s` (or a coset) and check which pattern matches the measured Deg mass
   at prize `ρ≈1`. If one pattern’s formula already has a known `o(s^{2/3})`
   bound, strip it from the residual.

## Status

| claim | status |
|---|---|
| compose(1) LIVE on full `F_3` | **[MEASURED]** |
| Deg = open content of Layer 2 | **[DERIV + MEASURED]** |
| exclusive Deg subtype owns NP | **[NO]** — mixed dominates |
| Conjecture B / Deg Vinogradov | **[OPEN]** — commit |
| Target E `O(s³)` | **[OPEN]** — follows from B + Thm A |
