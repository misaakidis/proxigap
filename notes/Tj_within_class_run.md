# `max_j T_j` across the full windows — the `v₂(δ)` partition buys a log, not a reduction

*2026-07-26. Script `experiments/c1_Tj_within_class.py`. Full prime windows `p ≡ 1 (mod n)`,
`n² < p < 4n²`, every prime, exact. **This refutes the salvage I myself proposed** in
`COORDINATION.md` when correcting the other lane's completeness claim.*

## The setup

`v₂(δ)`, `δ = Σβ − Σα (mod n)`, is Aut-invariant (translations shift both index sums by `3t`;
scaling by odd `c` sends `δ ↦ cδ` and preserves `v₂`) but **not** a complete invariant — at
`n=64, p=7937` there are `T = 18` orbits collapsing onto 5 `v₂` classes. So it partitions the
orbit set,

```text
      T  =  Σ_j T_j ,        j = v₂(δ) ∈ {0, …, log₂ n},
```

and I suggested the sharper target `max_j T_j = O(1)`. Measured below: **it is not.**

**Two definitional points, both load-bearing.** Scalings do *not* preserve collisions (`x ↦ x^c`
is not additive mod `p`), so a class is `G·P ∩ collisions`, not a group orbit, and
`|orbit| = |G|/|Stab|` does not apply — classes are computed as full `G`-orbits intersected with
the collision set, never by the index formula. And a pair is unordered, with the swap sending
`δ ↦ −δ`; over `ℤ/2^v`, `v₂(−δ) = v₂(δ)`, so `j` is well defined.

---

## The measurement

| `n` | `sup_p T` | `sup_p #classes` | **`sup_p max_j T_j`** | at `p` | is that `p_min`? | `T/#cls` | **`max_j T_j / (T/#cls)`** |
|---|---|---|---|---|---|---|---|
| 16 | 1 | 1 | **1** | 257 | **yes** | 1.00 | **1.00** |
| 32 | 2 | 2 | **1** | 1217 | no | 1.00 | **1.00** |
| 64 | 18 | 5 | **8** | 7937 | no | 3.60 | **2.22** |
| 128 | 8 | 5 | **3** | 33409 | no | 1.60 | **1.88** |
| 256 | 24 | 8 | **7** | 65537 | **yes** | 3.00 | **2.33** |

The extremal spectrum at `n=256, p=65537` is `{0:3, 1:7, 2:3, 3:5, 4:1, 5:2, 6:1, 7:2}` — 24
orbits spread over all 8 classes.

### Reading it

**1. `max_j T_j = O(1)` is not supported.** The values `1, 1, 8, 3, 7` do not look bounded, and
the structural reason is the last column.

**2. The partition is near-uniform, and that is the point.** `max_j T_j / (T/#classes)` sits in
`[1.00, 2.33]` at every scale. The `v₂` classes do not concentrate `T` into one bucket; they split
it roughly evenly. Therefore

> **`max_j T_j ≍ T / #classes` to within a factor `2.33`, with `#classes ≤ log₂ n` (measured
> `1, 2, 5, 5, 8`).** Bounding `max_j T_j` is bounding `T` up to a factor of at most `log₂ n`.

So the `v₂(δ)` invariant is real, its two-line proof is correct, and it **buys at most a
logarithm** — it does not convert the `T`-route into an `O(1)` question. Against the corrected
obligation `T_trans = O(n²)` (`SA.OBLIG.CORRECTED`), a `log₂ n` saving changes nothing.

**3. Apply the window bias before reading the extremes.** `PROOF_PATH_conj_SA.md` §0 records that
the raw max over a window is biased toward the *smallest* prime in it. Two of the five maximisers
are exactly `p_min`: `257` at `n=16` and `65537` at `n=256` (the window starts at `65536`, so the
Fermat prime is confounded with the bias — the corpus already flagged this exact case). Excluding
`p_min`, `n=256` gives `max_j T_j ≤ 3` (at `231169`), so the honest ladder is

```text
      excluding p_min:   1, 1, 8, 3, 3
      including p_min:   1, 1, 8, 3, 7
```

**4. `p = 7937` is not a bias artifact and stays exceptional.** It is *not* `p_min` at `n=64`
(that is `4289`), and it alone produces `max_j T_j = 8` while every other prime in that window
gives `≤ 2`. This is the fourth statistic on which `7937` leads — after `Exc/n³`, `T`, and
`N_8(0)` at `m=8`.

---

## Consequence for the frontier

The `T`-route now reads:

```text
   Conj:SA  ⟸  T_trans = O(n²)          [SA.OBLIG.CORRECTED, and the correction was a factor n]
   T = Σ_j T_j  over ≤ log₂ n classes    [the v₂(δ) partition — correct, and worth ≤ log₂ n]
   max_j T_j ≍ T/#classes                [MEASURED here, ratio ≤ 2.33 across five scales]
```

so the partition is a bookkeeping refinement, not a reduction. **Whatever bounds `T` will have to
bound it within a single `v₂` class anyway, and that sub-problem is the same shape as the whole.**

That is a negative result about a route, which is worth as much as a positive one here: it is now
recorded so nobody spends a week trying to bound `T_j` in the belief that it is an `O(1)` target.

---

## Status

| claim | tag |
|---|---|
| `v₂(δ)` is Aut-invariant | **[THM]** — two lines, the other lane's; verified |
| `v₂(δ)` is **not** a complete invariant | **[MEASURED]** `T=18` over 5 classes at `(64, 7937)` |
| **`max_j T_j = O(1)`** | **[REFUTED]** — `1, 1, 8, 3, 7` over five full windows |
| `max_j T_j / (T/#classes) ∈ [1.00, 2.33]`, five scales | **[MEASURED]** full windows |
| ⟹ the `v₂` partition is worth at most `log₂ n` on the `T`-route | **[DERIV]** from the two rows above |
| two of five maximisers are `p_min` (`n=16`, `n=256`) | **[MEASURED]** — apply the known window bias |
| `p=7937` leads `max_j T_j` by `4×` and is not `p_min` | **[MEASURED]** — fourth statistic it leads |

**Not established.** Five points, non-monotone (`8` then `3` then `7`), with two contaminated by
the `p_min` bias. No growth law is claimed for `max_j T_j`, and none should be read from the table.
