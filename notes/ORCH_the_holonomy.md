# THE HOLONOMY: the `×3` ergodic sum attacked — the wall priced exactly, and the cohomological reason it
# is hard identified. **Theorem 82 (the sign holonomy — the obstruction, [P+M]): the MAGNITUDE of `η`'s
# conjugates is a coboundary (Thm 77), so on every `×3`-cycle the signed product reduces to a pure sign,
# `∏_{i<L}σ_{3^ic}(η) = ∏_{i<L}ε(3^ic) = ±1` — the HOLONOMY of the carry-parity around the cycle. It is a
# genuine invariant and it is NONTRIVIAL: measured `−1` at five of seven primes (`353, 881, 2113, 6689,
# 9377`) and `+1` at two (`3889, 12097`). Consequently `σ` is NOT a real coboundary: the sign represents a
# nonzero class in `H^1(⟨T⟩, \{±1\})`, `T = ×3`. This is the exact cohomological reason the norm is
# trivial and the trace is hard — the magnitude telescopes, the sign does not, and no reorganization can
# make it.** **Theorem 83 (the root cause of the literature's silence, [P]): `\int_0^1\log|1+2\cos 2πx|\,dx
# = 0` because `1+x+x^2` is CYCLOTOMIC — its Mahler measure is `1` (Kronecker). Habegger/Duke/Myerson prove
# coset log-averages converge to a Mahler measure; ours is the Mahler measure of a cyclotomic polynomial,
# i.e. zero. Their theorem is not merely uninformative here (Thm 75, measured) — it is STRUCTURALLY forced
# to be `0 = 0`, because the ternary alphabet's generating polynomial has all roots on the unit circle.**
# **Theorem 80 (the growth constant, [P+M]): `\mathbb{E}|f| = 1 + 2(\sqrt3/π − 1/3) = 1.43599…`, so the
# mean conjugate size is `C^m`, `\log_2 C = 0.52205`. Predicted `18.08` at `m = 8`; measured `15.9 → 18.8`
# rising with `p` across seven primes.** **Theorem 81 (THE CANCELLATION LEDGER — the wall, priced): at the
# critical rung (`m = 128`, `u = 256`, `p = 2^{252.15}`, orbit budget `B = 2^{10}`):**
#
# | quantity | value | verdict |
# |---|---|---|
# | **needed** `\|\mathrm{Tr}(η)\| ≤ pB/u` | `2^{254.15}` | the wall |
# | **trivial** `Σ_c\|σ_c\| = \|G\|·C^m` | `2^{310.97}` | **deficit 56.8 bits** |
# | **square-root** `\sqrt{Σ_cσ_c^2} = \sqrt{p·3^m/u}` | `2^{223.51}` | **MARGIN 30.6 bits** ✓ |
#
# **So square-root cancellation in the signed ergodic sum SUFFICES, with 30.6 bits to spare — and the
# 56.8-bit trivial deficit reproduces the banked per-prime handle's "56.4 bits short" to within rounding.
# The program's oldest quantitative diagnosis and its newest coordinates agree to a bit.**
#
# **BIT-GAIN 0.0000. No bound moves. The wall is now a priced, named request: square-root cancellation for
# one explicit ergodic sum — with the obstruction to every cheap route identified as a cohomology class.**

*Round output. **[P]** proved, **[M]** measured (`experiments/ergodic.py`: seven primes, `u = 16` —
`×3`-cycle decomposition of `G`, holonomy per cycle, mean `|σ_c|` vs the predicted `C^m`; ledger
arithmetic reproduced in-line). Direct attack on the ergodic sum of `ORCH_the_triple_map.md`.*

---

## 1. Theorem 82 — the sign holonomy is a nontrivial cohomology class **[P + M]**

By Thm 77, `|σ_c| = P(3c)/P(c)`, so on a `×3`-cycle `c, 3c, …, 3^{L−1}c` of `G` the magnitudes
telescope to `1` and the *signed* product is a pure sign:

> **`\mathrm{hol}(c) := ∏_{i<L} σ_{3^ic}(η) = ∏_{i<L} ε(3^ic) = ±1`** — the **holonomy** of the carry
> parity around the cycle.

**Measured [M]** (`u = 16`; `T = ×3` on `G`, cycle structure `|G|/\mathrm{ord}_G(3)`):

| `p` | `\|G\|` | cycles | lengths | all holonomies `+1`? |
|---|---|---|---|---|
| 353 | 22 | 1 | 22 | **no** |
| 881 | 55 | 1 | 55 | **no** |
| 2113 | 132 | 2 | 66 | **no** |
| 3889 | 243 | 3 | 81 | yes |
| 6689 | 418 | 1 | 418 | **no** |
| 9377 | 586 | 1 | 586 | **no** |
| 12097 | 756 | 12 | 63 | yes |

> **The holonomy is nontrivial. Hence `σ` is NOT of the form `Q(3c)/Q(c)` for any real `Q: G → ℝ^*`:
> the sign is a nonzero class in `H^1(⟨T⟩, \{±1\})`.**

**This is the structural answer to "why is the trace hard when the norm is free."** The norm is a
telescoping identity because the magnitude *is* a coboundary; the trace resists because the sign *is not*,
and no change of variables can absorb it. Every cheap route — telescoping, AM–GM, potential-theoretic
reorganization — dies on this class. It is the first time the program has an obstruction expressed as a
cohomological invariant rather than as a failed estimate.

*(Not claimed: that nontrivial holonomy is necessary for the wall's truth. I checked this and it is not —
`+1` holonomy still permits an even number of sign flips per cycle and ample cancellation. The holonomy
obstructs the coboundary reduction, nothing more.)*

## 2. Theorem 83 — why the literature is silent, at the root **[P]**

`\int_0^1 \log|1+2\cos 2πx|\,dx = \log M(1+x+x^2) = 0`, because `1+x+x^2` is **cyclotomic**: its roots
are primitive cube roots of unity, so by Kronecker its Mahler measure is exactly `1`.

The Myerson → Duke → Habegger → Cornelissen–Hokken–Ringeling line proves that coset log-averages of
period-type quantities converge to a **Mahler measure**, with rates. For our object that Mahler measure
is `0`. Last round this was found by measurement (Thm 75: log-average `= 0.0000` at 20/20 primes); the
cause is now identified and is not an accident of parameters:

> **The ternary alphabet's generating polynomial `1+x+x^2` is cyclotomic, so the entire log-average
> machinery evaluates to `0 = 0` on `η` by Kronecker's theorem.** The literature's deepest available
> theorem is structurally blind to our object — not because our case is exotic, but because our case is
> the degenerate one its limit does not distinguish.

## 3. Theorem 80 — the growth constant **[P + M]**

`\mathbb{E}_x|1+2\cos 2πx| = 1 + 2\big(\sqrt3/π − 1/3\big) = 1.435991…`, `\log_2 C = 0.52205`. Under
equidistribution of the orbit, `\mathrm{mean}_c|σ_c| → C^m`.

**Measured:** predicted `C^8 = 18.08`; observed mean `|σ_c| = 15.85, 15.55, 16.13, 16.28, 17.39, 18.81,
17.94` at `p = 353 … 12097` — rising toward the prediction as `p` grows, as the finite-sample model
requires.

## 4. Theorem 81 — the cancellation ledger **[P]**

At the critical rung (`m = 128`, `u = 256`, `p ≈ 2^{252.15}`, `|G| = 2^{244.15}`, `3^m = 2^{202.88}`,
orbit budget `B = 2^{10}`):

| quantity | expression | bits |
|---|---|---|
| **needed** | `\|\mathrm{Tr}(η)\| ≤ pB/u` | `254.15` |
| trivial (no cancellation) | `Σ_c\|σ_c\| = \|G\|·C^m` | `310.97` — **56.8 short** |
| square-root (RMS) | `\sqrt{Σ_cσ_c^2} = \sqrt{p·3^m/u}` | `223.51` — **30.6 to spare** |

Two consequences worth stating plainly:

- **Square-root cancellation suffices, and is not tight** — it clears the budget by `30.6` bits. The wall
  does not require anything beyond the canonical square-root shape, and it grants a real margin. (The
  second moment here is exactly computable via Thm 79: `Σσ_c^2 = \mathrm{Tr}(η^2) = (pW − 9^m)/u`.)
- **The `56.8`-bit deficit is the banked `56.4`-bit per-prime floor**, re-derived from scratch in
  coordinates (unit trace, `×3` ergodic sum) that did not exist when that number was first computed via
  additive energy. Two independent derivations agreeing to `0.4` bits is the strongest internal
  consistency check the program has produced.

**Note on what square-root means here.** The needed statement is RMS-level (`|Σ a_c| ≲ \|a\|_2`), *not*
Cauchy–Schwarz (`|Σ a_c| ≤ \sqrt{|G|}\|a\|_2`), which gives `2^{345}` and fails by `2^{91}` — that
Cauchy–Schwarz route is precisely the alphabet-ladder/moment floor retired in Thm 79. The distinction is
the entire remaining content.

## 5. Standing

**BIT-GAIN 0.0000.** No bound moves.

**Proved [P]:** Thm 80 (`C = 1+2(\sqrt3/π−1/3)`); Thm 81 (the ledger, and the identification of its
`56.8`-bit deficit with the banked `56.4`); Thm 82 (holonomy well-defined per `×3`-cycle; nontriviality
⟹ `σ` is not a real coboundary ⟹ nonzero class in `H^1`); Thm 83 (`\int\log|f| = 0` by Kronecker, the
structural cause of the log-average machinery's blindness).

**Measured [M]:** holonomy `−1` at 5 of 7 primes; `×3`-cycle structures (transitive at `353, 881, 6689,
9377`; splitting into `2, 3, 12` cycles at `2113, 3889, 12097`); mean `|σ_c|` converging to `C^m`.

**Not claimed:** any bound on the ergodic sum (the wall, unmoved); that nontrivial holonomy is *necessary*
for the wall (explicitly checked and disclaimed in §1); that the `30.6`-bit margin makes square-root
cancellation attainable — it makes it *sufficient*, which is a statement about the target, not about our
ability to reach it.

**Method note.** Attacking the ergodic sum produced no bound and three things better than a failed
attempt: the sum is now *priced* (56.8 bits needed, 30.6 to spare if square-root holds), the cheap routes
are closed by an *invariant* rather than by exhaustion (the holonomy class), and the literature's silence
has a *cause* rather than a symptom (Kronecker: our alphabet polynomial is cyclotomic, so every
log-average theorem reads `0 = 0`). The program's oldest number — `56.4` bits short, computed years of
rounds ago from additive energy — reappeared as `56.8` from an entirely disjoint derivation. When a
program's independent coordinate systems agree to a fraction of a bit, the accounting is real even though
the theorem is not.
