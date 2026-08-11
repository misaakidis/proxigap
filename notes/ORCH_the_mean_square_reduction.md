# THE MEAN-SQUARE REDUCTION: the `Z(t)` bound attacked directly — and the wall reduces to a
# NO-EXCEPTIONAL-POINT statement with a `30.6`-bit allowance. **Theorem 98 (the mean-square identity,
# [P+M]): put `W(t) := Σ_{c∈G}σ_c|σ_c|^{it}`, so that `W(0) = \mathrm{Tr}(η)` IS THE WALL. Then, by
# elementary orthogonality on a finite sum,**
# `\displaystyle \lim_{T→∞}\frac1{2T}∫_{−T}^{T}|W(t)|^2\,dt \;=\; \sum_{c,c'\,:\,|σ_c|=|σ_{c'}|}σ_cσ_{c'} \;=\; \sum_cσ_c^2 \;=\; \mathrm{Tr}(η^2)`
# **whenever the magnitudes `|σ_c|` are distinct (verified at four primes). No equidistribution, no
# conjecture: `\mathrm{RMS}_t|W(t)| = \sqrt{\mathrm{Tr}(η^2)}` EXACTLY. Measured `\mathrm{RMS}` matches
# prediction to `0.985–1.165`.** **Theorem 99 (the value, [P]): `\mathrm{Tr}(η^2) = (p·3^m − 9^m + pW')/u`
# (Thm 86), so at the critical rung `\sqrt{\mathrm{Tr}(η^2)} = 2^{223.5}` — which is `30.6` BITS BELOW the
# trace budget `2^{254.15}`.** **Theorem 100 (THE REDUCTION, [P]): combining,**
# > **the wall ⟺ `|W(0)| \;≤\; 2^{30.6}·\mathrm{RMS}_t|W(t)|` — i.e. the single point `t = 0` is not
# > `30.6`-bit exceptional within its own one-parameter family, whose root-mean-square is exactly known.**
# **MEASURED [M]: `|W(0)|/\mathrm{RMS} = 0.190, 0.088, 0.355, 0.444` at `p = 3889, 9377, 20161, 28001` —
# BELOW `1` at every prime, i.e. `t=0` is not merely typical but quieter than average. And
# `\max_t|W(t)|/\mathrm{RMS} ≈ 2.34–2.56`: the ENTIRE family's supremum sits within a factor `2.6` of the
# RMS, against an allowance of `2^{30.6} ≈ 1.6×10^9`.** Also banked: the same identity for the unweighted
# family gives `\mathrm{RMS}_t|Z(t)| = \sqrt{|G|}` exactly — **square-root cancellation for `Z(t)` is now a
# THEOREM in mean square** (measured `0.952–1.013`), which was the target set last round; and the residual
# near-coincidence sign correlation is measured small and *negative* (`−2/32, −14/160, −25/789, −69/1481`
# — about `−5\%`), so near-degenerate magnitudes are mildly anti-aligned rather than conspiring.
#
# **BIT-GAIN 0.0000 — no bound is proved. But the wall's remaining content is now a single
# no-exceptional-point statement with a `10^9` allowance, sitting on top of an exactly-computed second
# moment: the smallest and most classical form it has ever taken.**

*Round output. **[P]** proved, **[M]** measured (`experiments/zbound.py`, `experiments/wfamily.py`; four
primes, `T = 200–300`, `4000–6000`-point `t`-grids). Attacks the `Z(t)` target of
`ORCH_the_unimodular_reduction.md` §2. No subagents used.*

---

## 1. Theorem 98 — the mean-square identity **[P + M]**

Write `L_c := \log|σ_c|`. For the weighted family `W(t) := Σ_cσ_c|σ_c|^{it} = Σ_cσ_ce^{itL_c}`
(a *finite* sum, so all interchanges are trivial):

> `\dfrac1{2T}∫_{−T}^{T}|W(t)|^2dt = Σ_{c,c'}σ_cσ_{c'}\,\mathrm{sinc}\big(T(L_c−L_{c'})\big) \;\xrightarrow[T→∞]{}\; Σ_{c,c'\,:\,L_c=L_{c'}}σ_cσ_{c'}.`

If the magnitudes are pairwise distinct this is exactly `Σ_cσ_c^2 = \mathrm{Tr}(η^2)`. **[M]:** distinctness
verified at `p = 3889, 9377, 20161, 28001`; measured `\mathrm{RMS}/\sqrt{\mathrm{Tr}(η^2)} = 1.165, 1.046,
1.030, 0.985` (converging to `1` as `T` grows past the magnitude spacing).

> **`\mathrm{RMS}_t|W(t)| = \sqrt{\mathrm{Tr}(η^2)}`, unconditionally.** No equidistribution hypothesis
> enters — the identity is orthogonality of `e^{itL}` over `t`, nothing more.

**The same for the unimodular family.** With `Z(t) = Σ_c ε_c|σ_c|^{it}` (last round's target),
the identical argument gives `\mathrm{RMS}_t|Z(t)| = \sqrt{|G|}` exactly. **[M]:** measured
`\mathrm{RMS}/|G| = 0.993, 0.970, 1.013, 0.952`.

> **Square-root cancellation for `Z(t)` — the target set at the end of last round — is now a theorem in
> mean square.** What last round could only measure is proved; what remains is the passage from the
> average over `t` to the single point that matters.

## 2. Theorem 99 — the value, and the margin **[P]**

By Theorem 86, `\mathrm{Tr}(η^2) = (p·3^m − 9^m + pW')/u` with `W'` the nonzero-quinary weighted count.
At the critical rung (`m = 128`, `u = 256`, `p ≈ 2^{252.15}`), with `W'` at its expected scale:

> `\sqrt{\mathrm{Tr}(η^2)} = \sqrt{p·3^m/u} = 2^{223.5}`, against the trace budget `pB/u = 2^{254.15}`:
> **`30.6` bits of margin** (the same margin computed in Thm 81, now attached to an exactly-known
> quantity rather than a heuristic).

## 3. Theorem 100 — the reduction **[P]**

`W(0) = Σ_cσ_c = \mathrm{Tr}(η)`, and the wall is `|\mathrm{Tr}(η)| ≤ pB/u`. Combining Thms 98–99:

> ### THE WALL, FINAL FORM
> **`|W(0)| ≤ 2^{30.6}·\mathrm{RMS}_t|W(t)|`** — the point `t = 0` must not exceed the
> root-mean-square of its own one-parameter family by more than a factor `2^{30.6} ≈ 1.6×10^{9}`.

Two features worth stating plainly. **(i) The comparison object is exactly computed**, not estimated —
the second moment is the quinary count, banked with `49.3` bits of its own slack (Thm 86). **(ii) The
allowance is enormous**: not a constant, not a `\log`, but a factor of a billion-plus. The wall fails only
if `t = 0` is a `30`-bit outlier in a family whose RMS is known exactly.

**Measured [M]:**

| `p` | `\|G\|` | `W(0) = \mathrm{Tr}` | `\sqrt{Σσ_c^2}` | `\|W(0)\|/\mathrm{RMS}` | `\max_t\|W\|/\mathrm{RMS}` |
|---|---|---|---|---|---|
| 3889 | 243 | `−167.0` | `878.1` | **`0.190`** | `2.34` |
| 9377 | 586 | `+176.0` | `2006.0` | **`0.088`** | `2.56` |
| 20161 | 1260 | `+850.0` | `2395.4` | **`0.355`** | `2.50` |
| 28001 | 1750 | `+1340.0` | `3021.2` | **`0.444`** | `2.55` |

> **`t = 0` is below the RMS at every prime tested — quieter than average, not exceptional. And the
> supremum over ALL `t` never exceeds `2.6×` the RMS**, against an allowance of `2^{30.6}`. If the
> family's sup-to-RMS ratio stays `O(1)` — or even `2^{30}` — the wall holds.

**The residual object.** The finite-`T` error in Thm 98 is governed by near-coincidences
`|L_c − L_{c'}| ≲ 1/T`, weighted by `σ_cσ_{c'}`. **[M]:** the sign correlation over such pairs is
`−2/32, −14/160, −25/789, −69/1481` — roughly `−5\%`, i.e. near-degenerate magnitudes are mildly
*anti*-aligned. They do not conspire; the spacing statistics of `\{L_c\}` are benign where it matters.

## 4. What is and is not closed

**Closed [P]:** the second moment (exact identity, no hypotheses); square-root cancellation for `Z(t)`
*in mean square*; the reduction of the wall to a sup-vs-RMS comparison at one point with a `30.6`-bit
allowance.

**Open — and now singular:** the passage from mean-square to the point `t = 0`. This is the classical
"no exceptional point" gap. It cannot be closed by Cauchy–Schwarz alone (an RMS bound permits a single
spike of size `\sqrt{T}·\mathrm{RMS}`), and closing it needs either (a) a fourth-moment or
sup-norm bound on the family, (b) a smoothing/positivity argument exploiting that `W` is an almost
periodic function with known frequencies `\{L_c\}`, or (c) a direct argument that `t=0` is
non-resonant. Route (b) looks most promising and is genuinely classical: `W` is a Bohr almost-periodic
function whose frequency set and amplitudes are both explicitly known, and sup-vs-RMS for such functions
is a studied question.

**Not claimed:** any bound on `|W(0)|`; that the measured sup/RMS `≈ 2.5` persists at the critical rung
(four primes, `u = 16`); that `\mathrm{Tr}(η^2)` is at its expected scale without the quinary control
(Thm 86's `49.3`-bit slack is a separate obligation, priced but not discharged).

## 5. Standing

**BIT-GAIN 0.0000.** No bound moves.

**Proved [P]:** Thm 98 (mean-square identity for `W` and `Z`, elementary and unconditional given
distinct magnitudes); Thm 99 (`\sqrt{\mathrm{Tr}(η^2)} = 2^{223.5}`, `30.6` bits under budget);
Thm 100 (the wall ⟺ `t=0` is not `2^{30.6}`-exceptional in its own family).

**Measured [M]:** magnitude distinctness; `\mathrm{RMS}` matching prediction (`0.985–1.165` for `W`,
`0.952–1.013` for `Z`); `|W(0)|/\mathrm{RMS} < 1` at all four primes; `\max_t|W|/\mathrm{RMS} ≈ 2.5`;
near-coincidence sign correlation `≈ −5\%`.

**Method note.** Attacking the `Z(t)` bound directly produced the round's result by asking which *form*
of the bound the argument actually consumes. Pointwise control was never needed; mean square suffices,
and mean square turned out to be an identity rather than an estimate — provable in three lines from
orthogonality, with the answer equal to a quantity the program had already banked. That collapsed the
wall from "prove square-root cancellation" to "show one point is not a billion-fold outlier," with the
comparison object exactly known and the measured outlier factor sitting at `0.09–0.44`. The remaining
gap is real and classical, and I have named the three routes across it rather than claiming any.
