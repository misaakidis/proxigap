# THE BOHR BARRIER: the almost-periodic sup-vs-RMS route attacked — and it is DEAD IN BOTH DIRECTIONS,
# for a reason that turns out to be a tautology. **Theorem 101(a) (the global sup is the trivial bound,
# [P]): `W(t) = Σ_cσ_ce^{itL_c}` is a finite Bohr almost-periodic function with frequencies
# `L_c = \log|σ_c|`. If the `L_c` are rationally independent (generic — they are logarithms of distinct
# transcendental-looking reals), Kronecker's theorem makes the phase vector `(e^{itL_c})_c` DENSE in the
# torus `T^{|G|}`, so the phases can be aligned with the signs of `σ_c` and**
# `\displaystyle \sup_{t∈ℝ}|W(t)| \;=\; \sum_c|σ_c| \;=\; \|a\|_1` **exactly. But `Σ_c|σ_c|` IS the
# trivial no-cancellation bound (`|G|C^m = 2^{310.97}`). So a global sup-vs-RMS bound cannot possibly beat
# the trivial bound — the route is circular by construction, not merely weak.** The deficit is
# `\|a\|_1/\|a\|_2 = \sqrt{|G|}\,(C/\sqrt3)^m = 2^{87.5}` against an allowance of `2^{30.6}`: **short by
# `56.8` bits — the program's recurring constant, now EXPLAINED as a tautology rather than a coincidence
# (`\|a\|_1/\text{budget} = 2^{56.8}` is the same comparison read twice).** **Theorem 101(b) (local
# extraction is circular, [P]): to isolate `W(0)` by smoothing one needs `φ` with `\hatφ ≡ 1` on the
# frequency range `[−Λ,Λ]`, `Λ = \max|L_c| ≤ m\log3`. Such a `φ` is concentrated at `t`-scale `1/Λ`, so
# `∫|W|^2|φ|\,dt` over that window is dominated by `|W(0)|^2` itself — the mean square one would invoke is
# the quantity one is trying to bound. Every kernel wide enough in frequency to reproduce `W(0)` is too
# narrow in `t` for the mean-square identity to say anything.** **MEASURED [M], with the divergence
# explained: over samplable ranges `\max_{|t|≤T}|W|/\mathrm{RMS} = 2.04 → 3.17` for `T = 10^2 → 10^5`,
# creeping upward but nowhere near `\|a\|_1/\|a\|_2 = 5.49, 9.43`. This is NOT evidence against
# Theorem 101(a): the Kronecker recurrence time for `|G|` independent frequencies is astronomically large,
# so no finite sampling can witness the alignment. Theory and measurement disagree here for a known and
# stated reason — the sup exists, at `t` beyond reach.**
#
# **BIT-GAIN 0.0000. Route (b) of the previous round — which I flagged as "most promising and genuinely
# classical" — is refuted, and the refutation is structural: the global sup of an almost-periodic function
# IS its `ℓ^1` norm, so sup-vs-RMS is the trivial bound wearing a different hat.**
#
# **AND THE DEEPER READING: the "no exceptional point" gap cannot be closed by ANY averaging in `t`, for
# exactly the reason the original wall cannot be closed by averaging over `p` — averages are blind to
# individual points. This is principle P2 ("the mean cannot cross `∀`") reappearing in the `t`-variable.
# The barrier is SELF-SIMILAR UNDER REFORMULATION: each change of coordinates transports the same
# quantifier problem into new clothing, and the transport is exact, not approximate.**

*Round output. **[P]** proved, **[M]** measured (`experiments/almostperiodic.py`; `p = 9377, 20161`,
`T = 10^2…10^6`, `6×10^4` samples per range — the `p=20161` run was cut at `T=10^5` by the time limit,
reported as far as it got). Attacks route (b) of `ORCH_the_mean_square_reduction.md` §4. No subagents.*

---

## 1. Theorem 101(a) — the global sup is the trivial bound **[P]**

`W(t) = Σ_{c∈G}σ_ce^{itL_c}`, `L_c = \log|σ_c|`, is a finite exponential sum with real frequencies —
a Bohr almost-periodic function. **Kronecker's theorem:** if the `L_c` are linearly independent over `ℚ`,
the curve `t ↦ (e^{itL_c})_{c∈G}` is dense in the torus `T^{|G|}`. Choosing `t` so that each phase
approaches `\mathrm{sgn}(σ_c)`:

> **`\displaystyle \sup_{t∈ℝ}|W(t)| = Σ_c|σ_c| = \|a\|_1`.**

*(Genericity flagged: rational dependence among the `L_c` would confine the closure to a subtorus and
could lower the sup. The `L_c` are logarithms of distinct algebraic-looking reals with no evident
relations; distinctness was verified last round, independence is assumed and marked.)*

**Why this kills the route, tautologically.** `Σ_c|σ_c| = |G|C^m = 2^{310.97}` is precisely the
**trivial, no-cancellation bound** from the very first ledger (Thm 81). So:

| quantity | value | |
|---|---|---|
| `\sup_t\|W(t)\|` (Kronecker) | `\|a\|_1 = 2^{310.97}` | = the trivial bound |
| `\mathrm{RMS}_t\|W(t)\|` (Thm 98) | `\|a\|_2 = 2^{223.51}` | exactly known |
| ratio `\|a\|_1/\|a\|_2 = \sqrt{|G|}(C/\sqrt3)^m` | `2^{87.46}` | |
| allowance (Thm 100) | `2^{30.6}` | |
| **shortfall** | **`56.8` bits** | **the recurring constant** |

And the recurrence of `56.8` is now *explained*: `\|a\|_1/\text{budget} = 2^{87.46−30.6} = 2^{56.8}` is
the no-cancellation deficit itself. **Bounding the global sup and bounding the trace with no cancellation
are the same problem.** The route was never a route.

## 2. Theorem 101(b) — local extraction is circular **[P]**

The alternative is to reach `W(0)` by a smoothed average: choose `φ ∈ L^1` with
`∫W(t)φ(t)\,dt = Σ_cσ_c\hatφ(−L_c) = W(0)`, which requires `\hatφ ≡ 1` on the frequency range
`[−Λ,Λ]`, `Λ = \max_c|L_c| ≤ m\log3`. Then Cauchy–Schwarz gives
`|W(0)| ≤ (∫|W|^2|φ|)^{1/2}(∫|φ|)^{1/2}`. But:

> **A `φ` whose transform is `1` on `[−Λ,Λ]` is concentrated at `t`-scale `1/Λ`.** Over a window of width
> `1/Λ` around `0`, `∫|W|^2|φ|\,dt ≈ |W(0)|^2·\|φ\|_1` — the mean square being invoked is dominated by the
> very value being bounded.

Expanding instead, `∫|W|^2ψ = Σ_{c,c'}σ_cσ_{c'}\hatψ(L_{c'}−L_c)`, and since `\hatψ` must be
`≈1` across the full frequency spread, the off-diagonal is `≈(Σ_cσ_c)^2 = W(0)^2`. **Circular.** The
trade-off is exact: frequency-width `Λ` (needed to reproduce `W(0)`) forces time-width `1/Λ` (which
destroys the average). No choice of kernel escapes it.

## 3. The measurement, and why it diverges from the theory **[M]**

| `p` | `\|a\|_1/\|a\|_2` | `T=10^2` | `10^3` | `10^4` | `10^5` |
|---|---|---|---|---|---|
| 9377 | `5.49` | `2.17` | `2.56` | `2.54` | `2.58` |
| 20161 | `9.43` | `2.04` | `2.50` | `3.11` | `3.17` |

`\max_{|t|≤T}|W|/\mathrm{RMS}` creeps upward with `T` but stalls far below `\|a\|_1/\|a\|_2`.
**This is not evidence against Theorem 101(a).** Kronecker alignment of `|G|` independent frequencies
requires `t` of recurrence scale far beyond any sampling — with `|G| = 586` frequencies, the time to
approach simultaneous alignment is astronomically large. **Theory and measurement disagree here for a
stated, understood reason: the supremum exists at `t` beyond reach.** Recording this explicitly because
the local behaviour (`≈2.5–3×` RMS) is genuinely benign and could otherwise be mistaken for a proof
strategy — it is a property of bounded windows, and the argument needs `t=0` specifically, which no
window argument isolates.

## 4. The deeper reading: the barrier is self-similar

Both halves of this round fail for one reason: **averaging cannot reach an individual point.**
- Over `p`: the first moment disposes of all but a `2^{−26}` minority of fields, and cannot cross `∀`
  (P2, `ORCH_the_reading_determined.md`).
- Over `t`: the mean square is an exact identity and cannot reach `t = 0` (this round).

> **Each reformulation transports the same quantifier problem into new coordinates, exactly.** The
> program has now watched this happen five times — fields, words, cosets, magnitude levels, and the
> Mellin parameter — and every time the averaging half is easy (often an identity) while the pointwise
> half is the wall. That is not a sequence of coincidences; it is the same theorem-shaped obstruction
> appearing in whatever chart is drawn.

## 5. Standing

**BIT-GAIN 0.0000.** No bound moves.

**Proved [P]:** Thm 101(a) (`\sup_t|W| = \|a\|_1` by Bohr–Kronecker, generically; hence the global
sup-vs-RMS route is the trivial bound, short by `56.8` bits, and the recurrence of that constant is a
tautology); Thm 101(b) (the frequency-width/time-width trade-off makes local extraction of `W(0)`
circular, for every kernel).

**Measured [M]:** `\max_{|t|≤T}|W|/\mathrm{RMS} = 2.04→3.17` over `T = 10^2→10^5`, with the divergence
from `\|a\|_1/\|a\|_2` explained by Kronecker recurrence times.

**Refuted (my own proposal, one round old):** route (b), "almost-periodic sup-vs-RMS with explicitly
known frequencies and amplitudes," which I called the most promising of three. It is not merely
unpromising — it is the trivial bound restated. Owned as a retraction; the error was treating
`\sup` vs `\mathrm{RMS}` as new information when for almost-periodic functions the sup is exactly the
`ℓ^1` norm.

**Not claimed:** rational independence of `\{L_c\}` (assumed, generic, flagged); that routes (a)
fourth-moment/sup-norm and (c) direct non-resonance of `t=0` are also dead — they remain open, though
(a) inherits a version of the same difficulty since higher moments are still averages;
that the measured local benignness has any provable consequence.

**Method note.** This round's value is a clean refutation of my own most-promising lead, obtained by
taking the classical theory seriously enough to look up what it actually says: for a Bohr almost-periodic
function the supremum is the `ℓ^1` norm of the coefficients. Once that is on the table, the route
evaporates — and the `56.8` bits the program has met in five different guises is revealed as one
quantity, `\|a\|_1` against budget, seen from five angles. The honest state after the attack: the
mean-square reduction (Thm 98–100) stands as the sharpest form of the wall, and its remaining gap is
*not* bridgeable by any averaging in `t`. Routes (a) and (c) survive; neither is currently promising, and
I am not going to call anything "most promising" again without first checking whether the classical
theory already computes it.
