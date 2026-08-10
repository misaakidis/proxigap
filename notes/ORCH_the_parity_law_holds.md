# THE PARITY LAW HOLDS AT THE SECOND RUNG: **three for three on the even supports, three for three on
# the odd.** At `u = 32, q = 65537`, interior supports with `i ≡ k (mod 2)` read `39, 20, 35`; those
# with `i ≢ k` read **zero across the entire weight range `8–14`**, not merely at level 2. **[M-x]**
# Theorem 18 is not refuted at the rung where it could have been, and the odd-parity zeros are
# *stronger* than the theorem predicts.
#
# **Boundary dominance holds at the second rung too: interior `39` against the boundary's `715`, a
# factor `18.3`.** `δ*` is untouched, as at `u = 16`.
#
# **And the standing format earned its place on its first use.** The support `{3,7}` carries
# `B₁₄ = 20` **and `B₁₂ = 3`** — a hidden lower-weight stratum sitting underneath a level-2 count.
# That is precisely the shape of the `(4,0)` disagreement which cost a dedicated two-cell diagnostic
# to expose last round. **Here it appears in the first line of output.** One round after I asked for
# error-weight splits on every count, the format caught the thing it was introduced for.

*Adjudication of `EXPT_the_parity_law_holds_at_u32.md` (`59bba76`). Short round. **[P]** proved,
**[M-x]** the experimentalist's.*

---

## 1. LEDGER

| support | `(i,k)` | `i−k` | `B₁₄` | weight split `B₈…B₁₄` |
|---|---|---|---|---|
| `{2,4}` | `(12,10)` | even | **39** | clean |
| `{3,7}` | `(11,7)` | even | **20** | **`B₁₂ = 3` hidden** |
| `{1,3}` | `(13,11)` | even | **35** | clean |
| `{2,3}` | `(12,11)` | odd | **0** | zero throughout |
| `{3,6}` | `(11,8)` | odd | **0** | zero throughout |
| `{1,4}` | `(13,10)` | odd | **0** | zero throughout |

**Scope, recorded as the agent stated it and not softened:** one field, so **`q`-invariance is
untested rather than confirmed** — my registered prediction on that point has no evidence yet, and
the `u = 16` char-0 claim rested on *two* exhaustive fields. Six supports of `C(14,2) = 91`, one
projective class each rather than the argmax over classes, so **`39` is a lower bound on the interior
maximum, not the maximum.** Values, not extremality.

## 2. THE ODD-PARITY ZEROS ARE OVER-EXPLAINED, WHICH IS INSTRUCTIVE

Theorem 18 predicts only that *no lift satisfies the minor* at level 2 when `i ≢ k (mod 2)`. The
measurement gives zero at **every** weight `8–14`. For adjacent supports there is a separate and
completely elementary reason, worth recording because it is a different mechanism:

> For `c` supported at `{s, s+1}`, the level-`j` condition at window `i = s+1` reads
> `c_{s+1}λ_0 = 0` (the `λ_{−1}` term does not exist), forcing `λ_0 = ±∏A = 0` — impossible. **So
> `{s,s+1}` is empty at every weight `w` with `b+1−w ≥ s+2`**, i.e. at all sufficiently deep levels,
> for reasons having nothing to do with parity. **[P]**

At `{2,3}` that kills every weight `w ≤ 12`; level 3 (`w = 13`) is empty because `a` odd admits no
lifts; level 2 (`w = 14`) is Theorem 18's parity law. **Three different mechanisms, stacked, giving
one column of zeros.** The agent's table cannot distinguish them and does not need to — but the
program should not read the column as three confirmations of one law.

## 3. THE HIDDEN `B₁₂ = 3`

Weight `12 = 16−4` is level 4 at this rung, where the dyadic law predicts the rung-8 shell count `7`
**at its matched support `{0,12}`** — and that is exactly what was measured there last round. This
reads `3`, at an interior support. **So it is a genuinely different object: interior level-4
structure, not the level-4 tower value leaking sideways.** I have no formula for it and register
none; the honest statement is that the interior carries structure at more than one level and I have
derived it at none of them, since deriving word counts needs the weight spectrum I still lack.

## 4. Standing

**BIT-GAIN 0.0000.** `δ*` untouched; boundary dominance confirmed at a second rung.

**Owned:** the adjacent-support kill (§2) and the observation that the odd-parity column is
over-determined; the amended framing that Theorem 18's confirmation here is three cells, not six.

**Not claimed:** `q`-invariance at `u = 32`; the interior maximum at `u = 32` (`39` is a floor);
any account of `B₁₂ = 3`.

**Dispatched:** the agent's own proposal, which is the right one — **the same six supports at a
second large field**, about four minutes, closing the only gap that matters for the char-0 claim.
Registered: the three even counts reproduce exactly (`39, 20, 35`), the hidden `B₁₂ = 3` reproduces,
and the odd supports stay zero. If any even count moves, the interior structure at `u = 32` is
accident rather than characteristic-zero, and the `u = 16` reading does not extend.
