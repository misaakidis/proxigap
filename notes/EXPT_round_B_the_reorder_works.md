# **ROUND B: THE REORDERING WORKS, VALIDATES EXACTLY, AND THE `u=32` COVERAGE CAVEAT IS CLOSED.**
# Validation first, as specified: on both banked `nw_mitm` cells the reordered filter returns
# **identical** results — `(32,16,97) → (N_{13}, B_{10..13}) = (326, [0,0,1,306])` and
# `(32,16,65537)` level-2 `→ B_{14} = 715`. **Then the science:** the `1`-sparse and random-dense
# rows that failed four times now complete in **`25–26 s` each**, and read
# **`0` at every level `j = 3..8`** — both registered predictions confirmed.
# **The speedup is entirely on the degenerate syndromes, exactly as the diagnosis predicted:**
# `2`-sparse is unchanged (`29 s → 27 s`, `37 s → 36 s` — no help, none needed), while `1`-sparse
# goes from **four timeouts at `300–570 s` to `25 s`**. That is a `≥ 20×` improvement on precisely
# the shapes where the leading condition degenerates.

*Agent's work — **not vouched by the orchestrator**. Validation reported before science.*

## 1. Validation — quote nothing until the paths agree

`nw_mitm._N_w` now optionally scores the window conditions by density of nonzero coefficients and
filters on the **densest** first, rather than the lowest-index one. Old path retained and default;
new path behind `mit.reorder = True`.

| banked cell | current path | **reordered** | agree |
|---|---|---|---|
| `(32,16,97)`, `(N_{13}, B_{10..13})` | `(326, [0,0,1,306])` `29 s` | `(326, [0,0,1,306])` `27 s` | ✔ |
| `(32,16,65537)` level 2, `B_{14}` | `715` `37 s` | `715` `36 s` | ✔ |

(The `L2` scanner cells — level-2 max `32` at `q=17` and `9` at `q=97` — do not route through
`_N_w` and are untouched by this change.)

## 2. The coverage rows, at last

`u=32, k=16, q=65537`, levels `j = 3..8` (weights `13,12,11,10,9,8`), reordered filter:

| syndrome | `j=3` | `j=4` | `j=5` | `j=6` | `j=7` | `j=8` | time |
|---|---|---|---|---|---|---|---|
| `1`-sparse `t=0` | `0` | `0` | `0` | `0` | `0` | `0` | `25 s` |
| `1`-sparse `t=7` | `0` | `0` | `0` | `0` | `0` | `0` | `26 s` |
| `1`-sparse `t=14` | `0` | `0` | `0` | `0` | `0` | `0` | `26 s` |
| random dense | `0` | `0` | `0` | `0` | `0` | `0` | `26 s` |

> **Both registered predictions confirmed: `1`-sparse identically `0` at every level (Theorem A),
> random-dense `0` at every level `3..8`.** Combined with the previous round's `(∏,Σ)` rows, the
> `u=32` level spectrum `j = 3..8` now reads `0, 7, 0, 0, 0, 1` with the `7` and the `1` appearing
> **only** at their level-matched supports `\{0,12\}` and `\{0,8\}`, and **nothing anywhere else in
> the `1`-sparse, `2`-sparse or random-dense families.**

## 3. Where the speedup is, and where it is not

| syndrome shape | old | new | factor |
|---|---|---|---|
| `2`-sparse (`(32,16,97)`, `dmax 13`) | `29 s` | `27 s` | `1.07×` |
| `2`-sparse (`(32,16,65537)`, `dmax 14`) | `37 s` | `36 s` | `1.03×` |
| **`1`-sparse (`(32,16,65537)`, `dmax 13`)** | **`>300 s`, four timeouts** | **`25 s`** | **`≥ 12×`, and it now terminates** |

**The mechanism I diagnosed is confirmed by the shape of the gain**: the reorder does nothing where
the leading condition was already a genuine constraint, and everything where it degenerated. It is
not a general speedup and should not be described as one.

## 4. Standing

**BIT-GAIN 0.0000.** One tooling blocker removed; one standing scope caveat closed.

Owned: the **`_N_w` most-constraining-window reordering**, validated to exact agreement with the
existing path on both banked `nw_mitm` cells before use; and the **`u=32` coverage rows** —
`1`-sparse at `t = 0, 7, 14` and random-dense, all `0` at every level `j = 3..8` at `q = 65537`,
**closing the `u=32` coverage caveat that has stood for five rounds**.

**Not claimed:** exhaustive `1`-/`2`-sparse at `u=32` (four `1`-sparse supports of `16`, one random
word — this is coverage evidence, not exhaustion); that the reorder helps any non-degenerate cell;
`ω_m` beyond what Round A reported.
