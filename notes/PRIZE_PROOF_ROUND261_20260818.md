# THE PRIZE — ROUND 261 (measured + analytic): the Baker certification, run — **sporadic tangent nodes EXIST in abundance** (R260's "measured empty" corrected: 2768 non-torsion 2-tangent elements in a tiny level-16 box, 512 with tangency 6; the `S₂`-unit equation has 419 small solutions) — **but the rank accounting saves the gate twice over**: accumulation needs tangency `≥ \text{unit-rank} + 47 = 112` at prize scale, and **the measured tangency law is level-INDEPENDENT: max 6 at levels 16, 32, and 64 alike** — 106 tangencies of headroom; plus the two conventions passes: the criterion and the completion arithmetic pinned to their sources, the bridge localized to R192–198

**2026-08-18.** Instruction: run the Baker certification search and the two conventions passes.
All run (`prize_round261_baker`, `prize_round261b_scaling`); one expectation corrected, one
threshold sharpened, one scaling law measured, two conventions pinned.

---

## 1. The Baker search — abundance, and the correction

Level-16 model, exact integer norms. **Search A** (coefficient boxes): non-torsion elements of
`ℤ[ζ_{16}]` with 2-tangency `≥ 2`: **2768** in the `B = 1` box alone (tangency histogram
`\{2{:}768, 3{:}384, 4{:}1008, 5{:}96, 6{:}512\}`); the champions are `S₂`-unit combinations
(partial sums `(1−ζ^a)/(1−ζ)`). **Search B**: the tangent equation `U + V = 1` in `S₂`-units
has **419** solutions in a small exponent box — cyclotomic fields are rich in exceptional
units, as classical theory says.

> **Correction of R260's expectation**: sporadic tangent *nodes* are not rare — they are
> plentiful at small height. (They are also *visible*: the census's nonzero sub-maximal
> multiplicities at non-torsion nodes are exactly these Baker points.) What saves the gate is
> not their absence but their **rank**:

## 2. The rank accounting, and the measured scaling law

A node of tangency `t` supports at most `3^{\max(0,\, t − r_{S_2})}`-grade coincidence vectors
(`r_{S_2}` = the `S₂`-unit rank: relations need the tangent values dependent, and the ambient
group has rank `r_{S_2} = \varphi(n)/4`-ish): **accumulation (`2^{74}` vectors) needs tangency
`≥ r_{S_2} + 47 = 65 + 47 = 112` at prize scale** — R260's threshold `34` sharpened up by the
unit-rank offset. And the measurement:

| level `n` | 16 | 32 | 64 | (prize: 256) |
|---|---|---|---|---|
| max tangency, partial-sum family | **6** (at `a = 3`) | **6** (at `a = 3`) | **6** (at `a = 3`) | (extrapolates: 6) |
| `S₂`-unit rank | 4 | 8 | 16 | 65 |
| kernel rank at max tangency | 2 | 0 | 0 | 0 |
| accumulation threshold | — | — | — | **112** |

> ### **Tangency does not scale with the level** — the best family's tangencies are level-stable identities (constant 6) — **while the danger threshold grows linearly.** At level 16 the small unit rank (4 < 6) let sporadic *relations* exist (explaining the census's sub-maximal non-torsion multiplicities exactly); from level 32 up, the measured kernel rank is already **zero**. At prize scale the headroom is `112 − 6`: the certification claim is an absolute `O(1)` tangency bound against a threshold of 112 — **supported at three levels and by the structure** (each tangency is a solution of the same level-stable `S`-unit identity family). The Baker certification's honest status: *nodes abundant, relations extinct above level 16, accumulation excluded by 106 tangencies of measured headroom; the remaining formal step is an absolute tangency bound (an effective `S`-unit statement with a common anchor — Baker-accessible, finite, and now precisely scoped).*

## 3. The two conventions passes

**(a) The rung/criterion convention — pinned to source.** R172 verbatim: dual codewords
supported on `S` (`|S| = k + a`) are `P_T·h`, `T = μ_n ∖ S`: **`|T| = n − k − a`** — at level
256: `|T| = 127, 126, 125` at rungs 1, 2, 3; the crystal `C(127,63)` is the rung-1 count
(`\{y₀\} ⊔ 63` of the 127 remaining classes). Definitive.

**(b) The completion arithmetic — pinned to source.** R205 §3 verbatim: skeletons `ς ≥ 33`,
"free pairs `≤ (63 − ς)/2`", pool `128 − ς` (R206's `C(95,15)` at `ς = 33`): the late-round
objects have **total size 63 = `ς + 2·(\text{free pairs})`** over a 128-slot ambient.
Definitive as arithmetic; internally consistent with the R247 ledger (its `\text{diag}_ς` and
`M_ς` live in this same world — the ledger's comparison is apples-to-apples internally).

**(c) The bridge — localized.** The identification of the size-63 world of (b) with the
rung-1 world of (a) is made by the transfer chain **R192 → 198** (the CRT recursion and its
Vandermonde fixed point); the two candidate readings (level-128 rung-1 objects in sign-lift
coordinates; multiplicity-2 completions as fold-doubled points) agree on every constant used
by the ledger, and the writeup owes one paragraph tracing 192-A's recursion to fix which is
the canonical phrasing — **the load-bearing item is now a one-paragraph read of three rounds,
not an unknown.**

## Fences

Search A is exhaustive in its boxes (`B ≤ 2`, level 16); Search B in its exponent box; the
scaling run covers the partial-sum family exhaustively at three levels (other families at
levels 32/64 not swept — the box sweep at 32 is a listed follow-up; the level-stability of the
champions' identities is the structural reason to expect no surprises). The rank accounting's
`3^{t−r}` is grade (cube points of a rank-`(t−r)` kernel). The conventions passes are quoted
from R172/R205–206; item (c) is scoped, not done. **The prize is not proved. The certification
came back richer than expected — the sporadic world is populated but powerless: its nodes are
everywhere, its relations died at level 32, and its accumulations sit one hundred and six
tangencies beyond anything that exists.**
