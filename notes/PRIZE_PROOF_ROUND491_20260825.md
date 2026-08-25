# PRIZE ROUND 491 — non-sign stages verified exactly; the two Lucas bits `C(m−1,d)` and `C(m−2,d−1)`; the rank law is "one honest digit per trie node"

**2026-08-25. Exact verification + proofs.** Executing R490's owed items: one exact verification of
a non-sign stage (done — stages 0, 1, 2 at `N = 16`, all combinations), and the mechanism behind
what the first run exposed. The staged structure is confirmed **exactly**; the band occupancy is
governed by **two closed-form Lucas bits**; and the rank law lands on the cleanest Merkle statement
the program has produced.

Experiment: exact in `ℤ[ζ_{16}]`, three movable points × all stage bits × all finer digits
(up to 1,716 combos per instance), spectators fixed, band congruences by exact valuation.

---

## 1. The staged linearization: confirmed at every tested stage `[M — exact, all combos]`

At stages `s = 0, 1, 2` (bands `[1,2), [2,4), [4,8)`), in every instance:

- **finer-independence**: `F \bmod 𝔮^{2^{s+1}}` did not depend on any unrevealed finer digit — OK
  in all cases;
- **affinity**: `F(b) ≡ F(0) + Σ_i b_i(F(e_i) − F(0))` in the band — OK in all cases.

R490 §1 is now verified beyond the sign stage. The structure is exact; only the *ranks* needed a
mechanism, and the first run supplied it by failing.

## 2. The two Lucas bits `[P — one line each; M — on/off contrast measured]`

The first run's bands were nearly **empty** (rank 0–1 where 2–3 was predicted). Mechanism: a cell
move's increment is `x(ζ^{2^s}−1)·R(x)` with `R` the **full** tail, so its leading digit is
`R(1) \bmod 𝔮 = Σ_{e>d}\binom me \bmod 2` — and by the one-line identity
`Σ_{e≤d}\binom me ≡ \binom{m−1}d \pmod 2` (generating functions: `(1+X)^m/(1+X) = (1+X)^{m−1}`):

> ### `β_{\text{cell}}(m,d) = \binom{m−1}{d} \bmod 2` — one bit governs **all** cell stages at once;
> ### `β_{\text{sign}}(m,d) = \binom{m−2}{d−1} \bmod 2` — R487's odd-tail bit in closed form (`X(1+X)^{m−2}`).

Both identities verified for all `m ≤ 20`. The first run's readouts (`d = 2, 3` at `m = 6`) have
`β_{\text{cell}} = \binom 5d = 0` — bands empty, as measured; `d = 4, 5` have `β = 1` — bands
fill. **The on/off contrast confirms the mechanism** (`d = 3` control: rank collapsed; `d = 5`:
full).

## 3. The rank law `[P + M]`

With `β_{\text{cell}} = 1`, the stage-`s` rank is the truncated-precision version of R487's
engine: the kernel of the additive part is **class-pairing** — `Σ_I(1+u)^{a_i} ≡ 0 \bmod u^{2^s}`
iff every residue class mod `2^s` is hit evenly (truncated Sierpiński unitriangularity) — so

> ### `\mathrm{rank}_s = \#\{\text{occupied classes mod } 2^s\}` (long tails; short tails can lose `O(1)` — measured: `d = 5` **exact match** at both stages, `d = 4` deficit exactly 1, tail degree 2).

Summing the stages: `Σ_s \#\{\text{occupied mod-}2^s\text{ classes}\}` = **the number of internal
nodes of the configuration's 2-adic trie**:

> ### **One honest digit per trie node.** The certificate writes, verifiably and linearly, one fresh digit for every internal node of the configuration's tree — the Merkle statement, now as a proved rank count (modulo the standing residues).

Parametric value: at `μ = ½` the trie-node count is `≈ 0.82n` (coarse levels contribute
`Σ2^s ≈ n/2`, the top level `≈ (1−e^{−1})h ≈ 0.32n`) — the proved floor ladder now reads
`G = 0.356 → 0.5` (deep stages, R490) `→ ≈ 0.82` (all stages, this round) toward the measured
`γ_{\mathrm{base}} ≈ 1`; the remainder is within-class multiplicity bookkeeping.

## 4. What the mechanism says, plainly

- The two bits are **consecutive-row Pascal entries**: `\binom{m−1}d` (cells) and `\binom{m−2}{d−1}`
  (signs). At a readout where both are on, *every* stage of the staged engine writes; the
  `β = 0` cases fall to the next Hasse digit — the same cascade as every parity split in this
  program, now with the exact pair of bits named.
- The verification's failure-then-fix is the program's standard immune response working: the
  *structural* theorem (linearization) was right; the *occupancy* needed its own Lucas bit, and the
  contrast test pinned it.

## 5. Owed

1. **Movability bookkeeping**: a move whose target is occupied is frozen (pair moves — the strata);
   re-book by B85 and adjust the class count to "classes with a movable representative" (at the
   sign stage this is exactly `l`, recovering R487).
2. The `β = 0` cascade (next Hasse digit) — now for the closed-form pair of bits.
3. Assemble: `Q_{\text{free}} ≤ 2^{−\#\text{trie nodes} + \text{deficits}}` as a single theorem,
   and push the floor `0.82 → 1 − o(1)` (within-class multiplicities).
4. Scale-up (`N = 32`) and a `β`-on middle-pencil instance.

## Fences

§1 is exact and exhaustive over the stated combos. §2's identities are proved and verified; the
mechanism attribution rests on the measured on/off contrast. §3's rank law is proved for long
tails modulo R487's standing residues (`D`-type deficits; the `d = 4` deficit is measured and
attributed, not yet derived). The `0.82n` figure is arithmetic on the class counts, conditional on
the movability bookkeeping (§5.1). **The prize is not proved.**
