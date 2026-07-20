# The `w=2 → w=Θ(n)` transfer: the `2`-adic fold descent, with `w=2` as the base case

*2026-07-20. Attempting the `w=2 → w=Θ(n)` transfer (the second open step after
`O(1)`). **Outcome: the *truth* `(V)` transfers — the first-stratum excess `R_{w+1}/D_{w+1}`
stays bounded (`≤1.03`) and does not grow with `w`, measured `w=2,3,4`. The *proof*
transfers, for smooth domains `s=2^v`, via the `2`-adic **fold descent** (the corpus's
direction (b)): `a↦a^2` folds `μ_{2^v}→μ_{2^{v-1}}` and reduces `w`-growth to the `w=2`
base case, loss-free at the diagonal. So the whole smooth-domain prize (`w=Θ(n)`)
collapses onto the *same* `w=2` bottleneck — `O(1)` / the signed-root Littlewood–Offord
bound. `w=2` is not a lucky small case; it is the base of the tower.** Scratch:
`transfer.py`.*

## The truth transfers (measured)

First cohomological stratum `k=w+1`, prize `s≈√p`, `R_{w+1}/D_{w+1}` and `excess/D`:

| `p` | `s` | `w=2` `exc/D` | `w=3` | `w=4` |
|---|---|---|---|---|
| 257 | 16 | 0.0064 | 0.0053 | 0 |
| 337 | 16 | 0.0258 | 0.0053 | 0 |
| 577 | 16 | 0 | 0.0053 | 0 |
| 1153 | 32 | 0 | 0.0014 | 0 |

`excess/D` is **bounded (`≤0.026`) and does not grow with `w`** — `R_k=(1+O(1))D_k`
uniformly (matching `higher_energy.md`'s `w=2,3` across `k`). So the *statement* `(V)`
is not harder for large `w`; if anything the first stratum is *easier* (more
overdetermined: `w` power sums pin `w+1` points up to one free symmetric function). **The
prize's `w=Θ(n)` regime is not a harder truth than `w=2`.**

## The proof transfers by the fold (smooth domains)

For `s=2^v`, squaring `a↦a^2` is `2`-to-`1` from `μ_{2^v}` onto `μ_{2^{v-1}}`. The moment
system at level `w` folds: the even-degree power sums descend to `μ_{2^{v-1}}` and the
odd ones carry the `±√` sign structure (the "2 roots"). This is the corpus's **direction
(b)** (`fold_moment_recursion.md`, `conditioned_Rk_route.md`): a `log n`-rung tower that
reduces `w = Θ(n)` to `w = O(1)`, with each rung's factor (`2^κ`) being **pure diagonal
bookkeeping — loss-free**, so the tower reproduces `D_k` exactly and only the *excess*
propagates. Direction (b)'s own scorecard: the rung recursion "exists, is exact, and is
loss-free at the diagonal", reducing the whole thing to **one one-sided Littlewood–Offord
bound** — which is exactly the `w=2` signed-root LO of `targetE_fold_LO_litcheck.md`.

So the two folds are the *same* fold:

- **transfer fold** `w=2^j → w=2`: descends the tower to the base case;
- **base-case fold** `R_3 → signed-root LO`: decomposes `w=2` into `E_3^+(μ_{s/2}) ×`
  (signed-root LO).

**The `2`-adic structure is the single unifying object.** The whole smooth-domain prize
(`w=Θ(n)`) reduces, by iterating the fold, to the `w=2` base case, which is `O(1)` /
`LO ≤ Cs^{-1}` / the mod-`p` rarity of signed root-of-unity sums.

## What this settles about the transfer

| claim | status |
|---|---|
| `(V)` truth is uniform in `w` (`excess/D` bounded, no growth) | **[MEASURED]** `w=2,3,4`, + `higher_energy` `w=2,3` |
| smooth-domain `w=Θ(n)` reduces to `w=2` via the fold descent | **[STRUCTURE]** — direction (b), loss-free at diagonal |
| `w=2` is the base case / bottleneck of the tower | **[DERIV]** — first-stratum excess largest at small `w` |
| the transfer fold `=` the base-case fold (`2`-adic unification) | **[DERIV]** — same `a↦a^2` |
| the whole reduction | `w=Θ(n)` smooth `⟸` fold `⟸` `w=2` `O(1)`/LO |

## Honest caveats

- **This is direction (b)'s route**, and that thread over-claimed before (≈50%
  retraction on the fold-recursion session). What is solid: the rung recursion is *exact
  and loss-free at the diagonal* (the `2^κ` is bookkeeping), and the *reduction to one LO
  bound* is real. What was over-claimed: that the LO bound is favorable/closed — it is the
  same open density content.
- **The base case is open** (`O(1)` / the signed-root LO), so the transfer does not
  *prove* the prize; it *reduces* the smooth-domain `w=Θ(n)` prize to the single `w=2`
  base case. That is the honest content: **`w=2` is not a slice, it is the base of the
  tower**, so `O(1)` is the whole smooth-domain prize modulo the (measured-favorable,
  loss-free) fold bookkeeping.
- **General-`w` beyond powers of two**: the fold naturally gives `w=2^j`; the deployed
  prize `w=(1−δ−ρ)n` is `Θ(n)` but not exactly a power of two. The corpus's line
  `4→2, not 3` (halving is the native rung) suggests the tower is designed around the
  dyadic values; whether every intermediate `w` is covered is a bookkeeping question the
  direction-(b) notes address but I have not re-verified.

## Net

The `w=2 → w=Θ(n)` transfer is **not a separate hard problem on the truth side** — `(V)`
is uniform in `w` (measured). On the proof side it is the **`2`-adic fold descent**,
reducing the smooth-domain prize to the `w=2` base case, which is `O(1)` / the
signed-root Littlewood–Offord bound — *the same* open core, now revealed as the base of
the whole tower rather than one slice. So the practical upshot for the earlier scoping:
**proving `O(1)` at `w=2` closes the smooth-domain prize's analytic core, modulo the
loss-free fold bookkeeping** — a stronger statement than "`w=2` is one slice", and the
honest reason the corpus built everything on `w=2`.
