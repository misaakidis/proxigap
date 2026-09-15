# Route A: the parity engine cannot fire at the self-dual layer, for *any* bipartition

*2026-09-15, on `main`. Harness `experiments/ns1003ec_bipartition.py` (`PASS O1–O6`, 14 s).
Half the result is a proof, half is a measurement on 2 125 bipartitions, and one explanation of mine
is refuted in §5.*

Route A is "extend the exact law". The exact law has one engine — `M.parity_dichotomy`:
`v(e_j(T)) = min` over the terms **when the minimiser count is odd**. `ns1003dz_conjugation.py`
showed that at the wall pair's middle layer the count is even, because complementation pairs the
terms of the even/odd split with the descent index `j'` as its unique fixed point, and `j'` is never
minimal.

**The obvious next move is to change the split.** The even/odd split is one bipartition out of
`2^{|V|}`; the fixed point moves with it; so find a bipartition whose fixed term *is* minimal and the
engine fires. This note does that scan. **It fails, uniformly, and it fails structurally.**

## 1. The involution is the same for every bipartition `[P]`

For `V = V_1 ⊔ V_2` write `τ_u := e_u(T_1)·e_{j−u}(T_2)`, so `e_j(T) = Σ_u τ_u`. Applying the
duality `conj(e_i(T)) = E·ζ^{−σ(T)}e_{|T|−i}(T)` (proved in `ns1003ea_duality.py`) to each half:

`conj(τ_u) = E_1E_2ζ^{−σ_1−σ_2}·e_{|V_1|−u}(T_1)·e_{|V_2|−j+u}(T_2)`,

and `|V_2| − j + u = j − (|V_1| − u)` **exactly when `|V_1| + |V_2| = 2j`** — i.e. exactly at the
self-dual layer. So

> **At `j = |V|/2`, every bipartition carries the involution `u ↦ |V_1| − u`, and
> `v(τ_u) = v(τ_{|V_1|−u})`.**

Verified on 1 800+ term pairs (O1).

## 2. Its fixed point is middle × middle `[P]`

`u = |V_1| − u` has the single solution `u_0 = |V_1|/2`, and only when `|V_1|` is **even**. Then
`j − u_0 = |V_2|/2`, so

> **`τ_{u_0} = e_{|V_1|/2}(T_1)·e_{|V_2|/2}(T_2)`** — the two halves' own **middle** records.

The even/odd split of the wall pair is the special case `|V_1| = h/2 − 2`, `u_0 = h/4 − 1 = j'`.

## 3. Half the bipartitions die by proof

If `|V_1|` is **odd** the involution has **no fixed point at all**, so the terms pair up completely
and the minimiser count is **even** — unconditionally, with no measurement. `899` such bipartitions
in the scan, all confirming (O3). That is half the design space closed by a one-line argument.

## 4. The other half dies by measurement

| `h` | `a` | `\|V_1\|` even | `τ_{u_0}` is min | `τ_{u_0}` is max | count even |
|---|---|---|---|---|---|
| 16 | 2, 3 | 513 | **0** | 458 | 513 |
| 32 | 2, 3, 4 | 365 | **0** | 275 | 365 |
| 64 | 2, 3, 4, 5 | 348 | **0** | 171 | 348 |

> **`τ_{u_0}` is the ultrametric minimum in `0` of `1 226` bipartitions**, over ground and random
> sections, at `h = 16, 32, 64` and every `a`. So the minimiser count is even in all `1 226`, and
> `v(e_j) > min` in all `1 226`.

Together with §3: **the parity engine is blind at the self-dual layer, and not because of the split
we happened to choose. There is no better split.**

## 5. `[X]` And my explanation for §4 is wrong

The natural reason would be

> **(MAX)** the middle layer is the deepest — so middle × middle maximises both factors at once and
> cannot possibly be minimal.

**(MAX) is false.** Measured (O6): the middle is the maximum in `33/40` at `t = 4`, `40/40` at
`t = 6`, `34/40` at `t = 8` and only `11/40` at `t = 10`; the valuation profile is not unimodal
either (`0/40` at `t = 6` and `t = 10`). It fails in `6` of the `8` cells tested.

And the data refutes it a second way from inside §4: `τ_{u_0}` is the **maximum** in only `904` of
the `1 226` — yet it is the **minimum** in none of them. Whatever forbids `τ_{u_0}` from being
minimal is not "it is maximal".

So §4 stands as a measurement with **no mechanism**, and §5 is the retraction of the mechanism I
proposed for it. That is the same shape as (D)'s own status, one level up, and it should be recorded
as such rather than dressed as a theorem.

## 6. What this does to route A

It removes a whole class of attempts, which is worth more than the class was.

- **Closed:** extending the exact law at the middle layer by choosing a better factorisation of the
  class set. Every bipartition carries the same involution; half have no fixed point; the rest have
  a fixed point that is never minimal.
- **Unaffected:** `(D)` itself. The `α/β` split of `ns1003dz` *is* one of these bipartitions (the
  even/odd one), so `(D) ⟺ min(v_hα, v_hβ) ≤ v_h(T')` stands exactly as before — this note says no
  sibling split will do better, not that `(D)` is harder than it was.
- **What is left:** the exact law past the tie has to come from **the next digit** — the cancellation
  rule of `§89` (`M.cancellation_rule`, proved at `128`, parametric reduction) — and not from a
  smarter split. That is a narrower target than route A had this morning, and it is the one route A
  should now take.

## 7. Amendment (same day): the degeneracy is not about bipartitions

Asked whether the problem could be posed as continuity plus a unique preimage-to-image map, the one
precise version worth testing was the **derivative**: decompose by one-point deletions rather than
by a bipartition. That is `M.balance`, the Euler identity

> **(EU)** `j·e_j(T) = Σ_{s∈T} s·e_{j−1}(T∖s)`, `s = ε_sζ^s` a unit.

Its terms are not a bipartition at all. The deleted sets have **odd** size `2j−1`, so they have no
self-dual layer of their own, and conjugation sends layer `j−1` of `T∖s` to layer `j` of the *same*
deleted set — not to another term. **§1's involution does not act on these terms.** I expected that
to break the even count.

`[X]` **It does not.** Measured in `ns1003ee_derivative.py` (`PASS E1–E4`, 6 s), 14 cells: the count
is even in every one, and for an **independent** reason —

> the minimum is attained at **exactly the odd classes** `s`, all `h/2` of them, at the common
> valuation `h/2 − 2`, while every even class sits strictly deeper. That is the octave rigidity of
> the odd part (`ns1003dk` D2/D3: the odd classes' valuations are section-free and equal), and
> `h/2` is even.

So two structurally different decompositions — one with a forced involution, one with none — give an
even minimiser count by two different mechanisms. That is evidence the degeneracy belongs to **the
self-dual layer itself**, not to any particular way of cutting it up, and it widens §6's "closed"
row from bipartitions to the derivative decomposition as well.

**What it does not damage.** `ns1003ed`'s digit law is decomposition-agnostic: an even count at the
first digit only means *go to the next digit*, and `c_k` is defined for any family of terms. E4 runs
the digit law on the Euler terms and recovers `v(e_j)` exactly, unique minimiser, in all 14 cells —
exactly as it did on the bipartition terms. **No re-decomposition removes the need for the digit
calculus; it is the engine, whichever decomposition is chosen.**

## Fence

§1 and §2 are proofs, given above and verified (O1: 1 800+ term pairs; O2: 190 cases). §3 is a proof
and is checked on `899` bipartitions. §4 is **measured, not proved**: `0` of `1 226`, at `h ≤ 64`,
`t = h − 2`, ground and random sections; nothing here shows it for all `h`, and no mechanism is
claimed. §5 refutes (MAX) on `8` cells. The engine cited, `M.parity_dichotomy`, is taken from the
ledger at `PROVED` and used, not re-derived. Nothing here proves or disproves `(K1)`, `(K2)`, `(D)`
or `(2D)`; nothing touches `δ*`; nothing is banked in `corpus/`.

§7 is measured in `ns1003ee_derivative.py` on 14 cells: the Euler identity and the argmin-is-the-odd-classes
fact are checked, not proved for all `h`.

**The prize is not proved.**
