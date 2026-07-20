# The crude total bound for Target E — ~~short by `n^{1/3}`~~ REFUTED

> **THE `n^{1/3}` EXPONENT IN THIS NOTE IS REFUTED.** Read
> `notes/targetE_gap_is_logarithmic.md` (`e7f2af2`, `3c6e3ae`) and the derivation
> in `b888195`/`8c999c6` instead. Summary of what happened to each claim:
>
> | claim here | fate |
> |---|---|
> | `C ≍ n^{1/3}` on the critical line | **REFUTED.** `1/3` was the *endpoint* slope `16→128`, dominated by the steep first segment. Local slopes run `0.485, 0.238, 0.262, 0.220, 0.102` — decelerating; at `n = 512` the slope is `0.102`, a third of what `n^{1/3}` demands |
> | excluding `p = 65537` as a Fermat prime | **SOUND** ✓ — at `n = 256` the five nearest primes give `2.649 (65537), 5.128, 4.968, 4.577, 5.435`, so it really is anomalously low |
> | "the remaining gap is `n^{1/3}`, not `n`" | **wrong size, right direction** — the gap is at most logarithmic, and `b888195` derives that `C` is **bounded** |
> | the route is non-circular | **false** — `C` bounded `⟺ R_3 = O(n³) ⟺` Target E itself, as I concluded independently in `a7c1d88` |
>
> **My own caveat named the failure and I did not act on it**: *"the exponent
> `1/3` is fitted over four `n` values and should be confirmed at `n = 256, 512`
> on non-Fermat primes."* Someone else ran `n = 256, 512`. Flagging a limitation
> is not the same as testing it.
>
> **What survives**: the identity `∑_{Sol}S = R_κ(2,μ_n)` (independently
> re-confirmed in `b888195`), and the observation that the crude bound needs no
> diagonal subtraction. The *quantitative* conclusions below do not.

*2026-07-20. Following `targetE_is_deltaN.md` — Target E needs `√p` less than
`δ_N`, so a crude bound might do. Tested the crudest one. **It does not close,
and the shortfall is exactly `n^{1/3}`** — which is a far better position than
where the line started, and it says precisely what a refinement must recover.*

---

## The idea

`δ_N` requires `(∑_{Sol}S − ∑_{diag}S)/|Sol_nd|` — a **difference** in which the
diagonal is 89–100% of the total (`delta_N_char_attempt.md` §2). That is why the
character route to `δ_N` is circular: characters give the total, and the total is
the diagonal.

But Target E needs only an **upper** bound, so the subtraction can be dropped:

    LO  =  ∑_{Sol,nd} S / (4^κ|Sol_nd|)   ≤   ∑_{Sol} S / (4^κ|Sol_nd|)

and `∑_{Sol}S` is *exactly* character-computable —
`∑_{Sol}S = h^{2κ}(4^κ/p²)∑_{u,v}|A(u,v)|^{2κ}`, verified 4/4 in
`delta_N_diagonal_split.py`. **No subtraction, so no circularity.**

## Off-critical: bounded

`C := s·∑_{Sol}S/(4^κ|Sol_nd|)` over 11 points with `s/√p ∈ [0.5, 8]`:
`C ∈ [0.43, 2.17]`. Flat.

## On the critical line `s ≈ √p`: `C ∼ n^{1/3}`

Three primes nearest `n²` for each `n` (`experiments/targetE_crude_bound_critical.py`):

| `n` | `p` (3 nearest `n²`) | `C` | mean |
|---|---|---|---|
| 16 | 193, 241, 257 | 2.154, 2.154, 2.168 | **2.16** |
| 32 | 929, 1153, 1217 | 2.611, 3.014, 3.088 | **2.90** |
| 64 | 4289, 4481, 4673 | 3.556, 4.224, 3.715 | **3.83** |
| 128 | 15233, 15361, 16001 | 4.264, 4.243, 4.431 | **4.31** |

Spread within each `n` is small (≤ 16 %), so this is trend, not noise:

    log₂(4.31/2.16) / log₂(128/16) = 1/3      ⟹   C ≍ n^{1/3}.

*(`p = 65537, n = 256` gave `C = 2.649`, breaking the trend — but `p − 1 = 2¹⁶`
makes it a Fermat prime with `μ_s` of full 2-power index, structurally atypical.
Excluded.)*

## Verdict: short by exactly `n^{1/3}`

At the critical line `s = n ∼ √p`, so `p ∼ n²`:

| quantity | size |
|---|---|
| truth (`δ_N ≤ 0`, annealed) | `n^{−2}` |
| **Target E needs** | **`n^{−1}`** |
| crude total bound gives | `n^{−2/3}` |

So dropping the diagonal entirely **overshoots the requirement by `n^{1/3}`**.

**This is still a large gain.** The starting position was `δ_N`'s target — reach
`n^{−2}`, i.e. close a factor `n` below the requirement, by a route §17 proved
circular. The crude bound gets to within `n^{1/3}` of the requirement by a route
that is *not* circular. **The remaining gap is `n^{1/3}`, not `n`.**

## What a refinement must recover

Dropping the whole diagonal costs `n^{4/3}` (from the true `n^{−2}` to `n^{−2/3}`)
and we can afford to waste `n` of it. So a refinement need only recover `n^{1/3}`
of the discarded diagonal — not all of it. Concretely: subtract the **leading**
diagonal term (the `κ!`-type permutation count, which is explicit) rather than
the whole diagonal, and check whether the residual clears `n^{−1}`.

That is a sharply posed, cheap next experiment, and unlike `δ_N` it does not
require the difference of two near-equal character sums — only the removal of one
combinatorially explicit term.

## Caveat

`true LO` is `0.00000` at most critical-line points (the finiteness phenomenon of
`deltaN_finiteness.md`), so these rows constrain the **bound**, not the truth.
The `C` values are honest — they are ratios of exactly computed quantities — but
the exponent `1/3` is fitted over `n = 16…128`, four points. It should be
confirmed at `n = 256, 512` on non-Fermat primes before being relied on.
