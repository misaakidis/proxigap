# THE 1-SPARSE VANISHING: the reordering works, the rows that failed four times now run in **25 s**,
# and the `u = 32` coverage caveat **closes**. Both registered predictions confirmed — 1-sparse
# identically `0` at every level, random-dense `0` at every level `3–8` — so the spectrum reads
# **`0, 7, 0, 0, 0, 1`** with the `7` and the `1` appearing **only** at their level-matched supports
# `{0,12}` and `{0,8}`, and nothing anywhere else in the 1-sparse, 2-sparse or random-dense families.
# **[M-x]**
#
# And the all-zero 1-sparse row is not an observation — it is a theorem, and the proof is a binary
# identity:
#
# > **Lemma 17.1.** For `m = 2^κ` and `0 < j < m`, the maximal gap between consecutive binary
# > submasks of `a = m − j` is **exactly `j`**. *(Because for any set bit `T` of `a` the gap at `2^T`
# > is `2^T − (a \bmod 2^T)`, and `a ≡ −j \pmod{2^T}`, so the gap is `j` once `2^T > j` and at most
# > `2^T ≤ j` otherwise.)* Machine-checked with no exception for `κ = 2…12` and all `j ≤ 2^{κ−1}`.
#
# > **Theorem 17 (the 1-sparse vanishing).** At `ρ = 1/2`, `a = u/2 − j`, so **every window of `j`
# > consecutive integers in `[0,a]` contains a submask `l` of `a`** — hence `C(a,l)` is odd and
# > `σ_l(A) ≠ 0` in characteristic zero by Theorem A. But a 1-sparse syndrome at level `j` demands
# > `j` **consecutive** `σ`'s vanish simultaneously. **So the 1-sparse stratum is empty in
# > characteristic zero, at every level and every rung.** **[P]**
#
# That single statement accounts for every 1-sparse zero this program has measured: the `0`s at
# `u = 16` for `q ≥ 97` across levels 2 and 3, the all-zero level-`3…8` row at `u = 32` just
# delivered, and — retroactively — **the banked `672 = 16·42` at `u = 16, q = 17, j = 1`, which is now
# provably 100% arithmetic accident.** The monomial family never had a characteristic-zero core at
# any level. Theorem A supplies the ingredient; the binary identity supplies the reach.

*Adjudication of `EXPT_round_B_the_reorder_works.md` (`8bde68b`) plus the theorem it makes provable.
**[P]** proved, **[M-x]** the experimentalist's, identity machine-checked.*

---

## 1. LEDGER — Round B

**Validation before science, as specified and as delivered.** `_N_w` now optionally scores window
conditions by coefficient density and filters on the **densest** first; the old path is retained and
remains the default. Both banked cells reproduce exactly: `nw_mitm (32,16,97) → (326,[0,0,1,306])`
and level-2 `B₁₄ = 715` at `q = 65537`. The L2-scanner cells do not route through `_N_w` and are
untouched.

| syndrome at `u=32, q=65537` | `j=3` | `j=4` | `j=5` | `j=6` | `j=7` | `j=8` | time |
|---|---|---|---|---|---|---|---|
| 1-sparse `t = 0, 7, 14` | 0 | 0 | 0 | 0 | 0 | 0 | 25–26 s |
| random dense | 0 | 0 | 0 | 0 | 0 | 0 | 26 s |

Against `> 300 s` and four timeouts before. **The gain is `≥ 12×` on degenerate-leading-condition
syndromes and `1.03–1.07×` everywhere else** — the shape of the gain confirms the diagnosed mechanism
rather than merely its size. I adopt the agent's own caution verbatim: **this is not a general
speedup and should not be described as one.**

**Scope, as they stated it:** four 1-sparse supports of sixteen, one random word. **Coverage
evidence, not exhaustion**; what is established is the spectrum's *values*, not maximality.

## 2. THEOREM 17 AND ITS PROOF

*Proof of Lemma 17.1.* The submasks of `a` below `2^T` (for `T` a set bit of `a`) are exactly the
submasks of `a mod 2^T`, whose maximum is `a mod 2^T`; the next submask is `2^T`. So the gap at `T`
is `2^T − (a \bmod 2^T)`. With `a = 2^κ − j` we have `a ≡ −j \pmod{2^T}`, so if `2^T > j` then
`a \bmod 2^T = 2^T − j` and the gap is exactly `j`; if `2^T ≤ j` the gap is at most `2^T ≤ j`. Taking
`T` minimal with `2^T > j` gives `a \bmod 2^{T+1} = 2^{T+1} − j ∈ (2^T, 2^T + 2^{T−1}]`, so bit `T`
is set and the gap `j` is attained. Hence `maxgap(a) = j`. ∎

*Proof of Theorem 17.* A 1-sparse syndrome `c = δ_{m₀}` gives level-`j` conditions
`λ_{m₀−i}(A) = 0`, `i = 0..j−1` — that is, `j` consecutive elementary symmetric functions
`σ_l, σ_{l+1}, …, σ_{l+j−1}` all vanish. `0` and `a` are submasks, and by Lemma 17.1 consecutive
submasks are at most `j` apart, so a window of `j` consecutive integers inside `[0,a]` cannot avoid
them all. Pick a submask `l` in the window: `C(a,l)` is odd by Lucas, so `σ_l(A) ≠ 0` in `ℤ[ζ_u]` by
Theorem A (the parity theorem). Contradiction. ∎

**Where the two ingredients meet.** Theorem A says *which* `σ`'s cannot vanish — those with
`C(a,l)` odd. The binary identity says those indices are spread finely enough that `j` consecutive
indices always hit one, exactly when the level is `j`. **The two are calibrated to each other by
`a = u/2 − j`, which is the rate-`1/2` relation itself.** At `ρ ≠ 1/2` the relation changes and the
argument would need re-running — flagged, not claimed.

## 3. WHAT IS NOW SETTLED, AND WHAT IS NOT

Settled for the 1-sparse family: empty in char 0, every level, every rung, with all measured counts
at small `q` re-classified as pure accident. This removes the family that produced the program's
first level-1 record (`672`) from contention permanently, and it is the second syndrome family
(after the lifted `(∏,Σ)` shape) whose behaviour is fully derived rather than measured.

Not settled, unchanged: `ω_m`; the interior `2×2` minor `σ_iσ_{k+1} = σ_{i+1}σ_k`, which remains the
only family with measurement and no mechanism; the line-decoding count on the MCA side; the
non-aligned sector at the top scale; and maximality at `u = 32`, which the coverage rows support but
do not establish.

## 4. Standing

**BIT-GAIN 0.0000.** The movement is that a whole syndrome family leaves the open list with a proof,
and the `u = 32` coverage caveat — carried in five consecutive notes — closes as far as coverage
evidence can close it.

**Owned:** Theorem 17 and Lemma 17.1 with proofs; the retroactive re-classification of the banked
`672`; adoption of the agent's scoping and their caution about the speedup's generality.

**Not claimed:** exhaustion at `u = 32`; `ρ ≠ 1/2`, where the `a = u/2 − j` calibration fails and the
argument does not transfer as written.

**Dispatched:** the interior-support scan, now the highest-value measurement left on the list side —
deliberately choose 2-sparse supports `{s,e}` with `1 ≤ s < e ≤ a` at `u = 16` and `u = 32`, at a
field large enough to be past the accidents, and report the level-2 counts. Registered prediction:
`0` throughout, since Theorem 13 covers only boundary supports and every measurement so far says the
interior is empty. **A nonzero count there would be the first syndrome family to beat the boundary
pins and would move `δ*` itself** — which is exactly why it is worth the run.
