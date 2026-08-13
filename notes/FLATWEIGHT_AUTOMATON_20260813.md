# THE FLAT-WEIGHT CELL AND THE LEVEL-INDEPENDENCE LAW
**2026-08-13.** Attacks the sub-problem `BALLPLUS` §4 isolated as the only hard class, and builds
the weighted tree automaton. Both land. Code `experiments/flatweight_automaton_20260813.py`,
data `notes/data_flatweight_automaton.txt`. Three corrections recorded — one floating-point bug
that made an earlier table meaningless, one wrong baseline that manufactured a fake "excess", and
one **refuted pre-registration, refuted in the favourable direction**. HANDOFF untouched per
instruction.

> **Headline.** In the flat-weight cell the annealed count is not merely correct, it is correct to
> an error **astronomically below square-root cancellation** — at `n = 2048` the main term is
> `2^{1010}` and the *entire* error is `2^{75}`. And the tower levels are **statistically
> independent** as events, exactly as Theorem T's diagonalization predicts, verified against
> brute force. Together they give the count a graded product formula.

---

## 1. The flat-weight cell, computed exactly to `n = 2048`

The cell: `Z(n,p) = #{ε ∈ {±1}^L : Σ_{i<L} ε_i ω^i = 0 in 𝔽_p}`, `L = n/2`, `ω` of exact order
`n = 2^b`. Equivalently the "one point per antipodal pair" subsets with zero sum — **maximal
asymmetry**, flat multiplicity weights, no height suppression available. It is one condition, so
the DP state is a single element of `𝔽_p` and the whole distribution costs `L·p`: this reaches
tower depth `b = 11` against the prize's 20, at exact counts of order `2^{1024}`.

Write `D := Z·p − 2^L` (an exact integer; `err = D/p`). Square-root cancellation would mean
`|D| ≈ √(p·2^L)`. Measured:

| `n` | `p` | `log₂ main` | `log₂\|D\|` | √-scale | **excess** |
|---|---|---|---|---|---|
| 64 | 12289 | 18.4 | 21.9 | 22.8 | −0.85 |
| 128 | 12289 | 50.4 | 31.6 | 38.8 | −7.2 |
| 256 | 12289 | 114.4 | 42.7 | 70.8 | −28.1 |
| 512 | 12289 | 242.4 | 61.3 | 134.8 | −73.5 |
| 1024 | 12289 | 498.4 | 63.9 | 262.8 | −198.8 |
| 2048 | 12289 | 1010.4 | 75.3 | 518.8 | **−443.5** |

**Pre-registration refuted, favourably.** I predicted the excess would *grow* with `n` (the
`n = 32` Fourier measurement of `TRANSVERSALITY_attack` §3 showed a floor). It does the opposite:
the error stays in the range `2^8 … 2^{75}` while the square-root scale runs away to `2^{519}`.
The flat-weight cell is not merely equidistributed — it is equidistributed far beyond what
randomness would give.

**Two exact structures, both proved/verified:**

- **`n | D` in every cell.** The negacyclic shift `ε ↦ (−ε_{L−1}, ε_0, …, ε_{L−2})` multiplies the
  sum by `ω`, so the distribution is `μ_n`-invariant; `D` is `n` times a sum over `μ_n`-cosets.
  (Theorem Q's Burnside mechanism again, now on the error term.)
- **`D = ±(p−1)` exactly whenever `2^L ≡ ±1 (mod p)`** — verified at `(128, 257)`, `(256, 257)`,
  `(64, 65537)` (`D = +(p−1)`) and `(64, 641)` (`D = −(p−1)`). Then every nonzero value is hit
  **exactly** `(2^L−1)/p` times and `0` exactly once more: *the distribution is perfectly uniform
  apart from the single unit of imbalance forced by `2^L ≢ 0 (mod p)`.* This is a closed form for
  the sub-problem in a nontrivial family of fields — and the `+1` at zero is arithmetic residue,
  not structure (there are no char-0 solutions in this cell at all).

**The mechanism — a critical, zero-rate cancellation.** The exact Fourier form is
`D = Σ_{t≠0} Π_{i<L} 2cos(2π t ω^i/p)`. The product has **zero exponential rate**, because
`∫₀¹ log|2cos(πx)| dx = 0` — the Mahler measure of `1 + x` is 1. A typical term is therefore
`exp(O(√L))` rather than `exp(Θ(L))`, and the sum over `t` inherits it. The flat-weight cell sits
exactly at the critical point of this Mahler functional, which is *why* its error is subexponential
where a generic weight would give an exponential floor. Measured growth in `log₂|D|` is consistent
with polynomial-in-`L` (the odd parts of `D` factor generically; no closed form beyond the `±1`
family above).

## 2. The automaton: the levels are statistically independent

The coset DP generalises to `r` conditions with state in `𝔽_p^r`. The question is **not** whether
`(exact − structured)/annealed` multiplies — that baseline mixes two levels with very different
structured populations, and an earlier draft doing exactly that manufactured a spurious "excess"
of `3.8×–5.9×` (recorded in §3). The right question is independence of the events:

> `corr := c_{12}·N_bg / (c_1·c_2)`, `c_K = #{A in background : p_k(A) = 0 ∀k ∈ K}`.

| `n` | `p` | `s` | `c_1` | `c_2` | `c_{12}` | independent prediction | **corr** |
|---|---|---|---|---|---|---|---|
| 32 | 97 | 2 | 19 042 | 70 978 | 738 | 746.4 | 0.989 |
| 32 | 97 | 3 | 462 962 | 490 066 | 4 722 | 5 051.2 | 0.935 |
| 64 | 193 | 2 | 14 661 852 418 | 18 131 512 994 | 93 952 034 | 93 946 914 | **1.0001** |
| 64 | 641 | 2 | 4 414 180 226 | 8 230 380 130 | 12 842 850 | 12 838 952 | **1.0003** |
| 64 | 193 | 3 | 3 993 110 546 690 | 3 994 617 898 402 | 20 697 549 474 | 20 697 501 388 | **1.0000** |

**`corr → 1` as the background grows.** The `n = 32` deviations (0.78–1.08) are finite-size noise —
there `c_{12}` is only 98–4722, so Poisson fluctuation alone is percent-to-ten-percent. At `n = 64`
the agreement is 4 decimal places on counts of `10^{10}`.

> **The level-independence law.** Conditions at different tower levels are independent events over
> a factorized background. This is the *statistical* form of Theorem T: the conditions don't merely
> decouple algebraically (each level's condition constrains its own `d_ℓ`), they decouple
> probabilistically, despite the reconstruction inequality coupling the domain.

**Brute-force validated.** At `(n, s, p) = (32, 2, 97)`, all 1 810 690 background configurations
enumerated independently: brute `(c_1, c_2, c_{12}) = (19042, 70978, 738)` = DP exactly. The
automaton is correct as implemented, not merely plausible.

## 3. Three corrections

1. **Floating-point cancellation (self-caught, invalidating).** The first version computed
   `Z − 2^L/p` in floats. For `n ≥ 128` that is catastrophic cancellation between two numbers of
   size `10^{16}–10^{304}`, and it printed a meaningless `err/√main = 0.000` for every large cell —
   which *looked* like a beautiful result. Redone in exact integer arithmetic with logs taken only
   at the end. The conclusion survived, but the first table was worthless and any reading of it
   would have been fabricated precision.
2. **Wrong joint baseline (self-caught).** Comparing `(c_{12} − structured_{12})` against
   `(N_bg − structured_{12})/p²` ignores that the level-1 condition has a huge structured marginal;
   it produced apparent excesses of 3.8× and 5.9×, i.e. an apparent **refutation of the no-excess
   law**. Recomputing as independence gives 0.989. There was no excess.
3. **Refuted pre-registration (§1).** Predicted a growing floor; measured the opposite.

## 4. What this does to the program

Combining §1, §2, and `BALLPLUS`:

> **The graded product formula (conjecture, now well-supported).**
> `N(gap) ≈ N_bg · Π_ℓ P_ℓ`, where `P_ℓ` is the probability that level `ℓ`'s conditions hold.
> Level 0 (odd frequencies, flat weights) contributes the annealed factor with error far below
> square-root; every deeper level contributes `structured_ℓ/N_bg` plus a *suppressed* annealed term
> (the height/2-smooth-norm deficit of `BALLPLUS` §3).

This is the sharpest positive statement the program has: it accounts for the count multiplicatively
across the tower, with a proved algebraic decomposition (T), a measured statistical one (§2), an
exact hardest factor (§1), and a named suppression mechanism for the rest.

**What it does *not* do.** Every measurement here has main term `≫ 1`. The prize lives in the
large-deviation regime (`main ≲ 1` near `r_E`), and *"the error is tiny while the main term is
huge" does not imply "the error is tiny when the main term is 1."* The Fourier floor argument of
`TRANSVERSALITY_attack` §2 still applies there; what this round changes is its **exponent** —
the flat-weight floor is `exp(O(√n))`-shaped rather than `exp(n^{1−o(1)})`, an enormous
improvement in the estimate, but `exp(c√n)` at `n = 2^{20}` is still `2^{~10^3}`, far above the
budget `2^{127}`. The strip stands.

## 5. Registered next

1. **Push the flat-weight cell into the deviation regime.** The only way is a background that
   shrinks faster than `p` grows: use `ball_s + {odd k}` with `s` large, where `N_bg` is
   controllable, and drive `N_bg/p → 1`. That is the one computable window onto `main ≈ 1`.
2. **Test the graded product formula with three levels** (`r = 3`, small `p`) — does
   `corr` stay 1 for `{1, 2, 4}`?
3. **Prove the `D = ±(p−1)` identity** for `2^L ≡ ±1 (mod p)`; it looks like a tractable exact
   evaluation of `Σ_{t≠0} Π 2cos`, and a proof would be the program's first *exact* count in the
   asymmetric sector.

**Fences.** All part-A counts are exact integers; `n | D` is proved (μ_n-invariance) and the
`D = ±(p−1)` identity is verified in four cells, not proved. The Mahler-measure explanation of
subexponentiality is a mechanism with the right shape, not a theorem with constants. Part B is
measurement plus one exhaustive brute-force validation; `corr = 1` is a law with 4-decimal support
at `n = 64` only. The graded product formula is a conjecture over one and two conditions — not
`h`. HANDOFF untouched per instruction.
