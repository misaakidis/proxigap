# THE WATERLINE: the infinite crystal explored along its finite rungs — the tower at fixed `p` gets its
# exact structure theorems, the prize's column is shown to have EXACTLY ONE supercooled rung, and the
# first census ever taken inside the supercooled phase returns a 5× deficit whose mechanism was hunted
# down within the round — and does NOT transfer to the prize. **Theorem 127 (the tower decomposition,
# [P]): the support-doubling lift `v(y) ↦ v(y^2)` is a bijection from rung-`(k−1)` accidents onto
# rung-`k` accidents with single-parity support (its translates supply the odd-parity ones), giving the
# EXACT decomposition** `N^{(k)}(p) = 2N^{(k-1)}(p) + N_{\mathrm{prim}}^{(k)}(p)` **and the monotonicity
# `N^{(k)} ≥ 2N^{(k-1)}`: wetness rises, dryness sinks, the tower has a single phase boundary. The
# mixed-parity theorem is the statement `N^{(k)}_{\text{lifted}} = 0` where `v_p = 1` forces
# primitivity — and its rung-9 failure mode (lifts ARE double accidents there) is now explained, not
# anomalous.** **Theorem 128 (the three-phase column, [P]): rung `k` (`m = 2^{k-1}`) is FORCED-EMPTY iff
# `p > m^{m/2}` (ceiling), WET iff `p < 3^m` (waterline), SUPERCOOLED between. For the flagship prime:
# rungs `≤ 7` forced-empty (rung 7 needs `w ≥ p^{1/32} = 236 > 128`), rung `8` supercooled — THE UNIQUE
# SUPERCOOLED RUNG — and rungs `≥ 9` wet (`E[N^{(9)}] = 2^{153.6}`). The wall is precisely the claim
# that the one supercooled rung of the prize's column stays dry within budget: the infinite crystal is
# soaked above, sterile below, and the entire question lives on one floor.**
# **Theorem 129 (the supercooled phase subdivides, [P+M]): inside the supercooled window sits the
# TYPICAL-NORM LINE `\mathcal N_{\mathrm{typ}} = (we^{-γ})^{m/2}` (`w = 2m/3`): for `p` ABOVE it,
# accident mass is suppressed by the availability tail `\Pr[\mathcal N(v) ≥ p]`; below it, unsuppressed.
# The line crosses the waterline at `we^{-γ} = 9`, i.e. `m ≈ 24`: SMALL-`m` supercooled windows lie
# entirely in the suppressed sub-phase, while the prize's column has `3^{128} = 2^{203} < p = 2^{252} <
# \mathcal N_{\mathrm{typ}} = 2^{357} < 2^{448}` — the UNSUPPRESSED sub-phase. MEASURED both ways:
# (i) the supercooled census (`m=16`, `1200` primes `≡ 1 \bmod 32` in `[4.5·10^7, 6·10^8]`): observed
# `1` accident prime vs naive-equidistribution `7.7`; (ii) the norm census (`2·10^5` random ternary):
# `2.64\%` carry an in-window prime factor vs the correct norm-form baseline `Σ_p m/p = 13.7\%` — a
# consistent `5.2×` deficit, mechanically explained by the measured norm-size distribution (median
# `\log_2\mathcal N = 21.4` vs window floor `25.4`). FIFTH REGIME CATCH, caught in-round: the `m=16`
# supercooled window cannot emulate the prize's sub-phase, and the deficit is NOT evidence for the
# wall.** **Bonus refutation of my own guess: ternary norms are prime-ROUGH, not smooth — `97.7\%`
# carry a prime factor `> 7·10^4` (random integers: `≈42\%`) — and all `5272` in-window factors satisfy
# `q ≡ 1 \bmod 256/8` as degree-one forcing requires (`0` violations).**
#
# **BIT-GAIN 0.0000. The vertical axis is now theorems instead of intuition; the wall is one rung of
# one column; and the decisive next measurement is specced: the sub-phase-B census at `m=32`.**

*Round output. **[P]** proved, **[M]** measured (`experiments/supercooled_census.py`: 1200 primes in
the supercooled window; `experiments/norm_roughness.py`: 200k-vector norm-factor census). Explores the
infinite-crystal/finite-rung directive; continues Thm 119 (mixed parity), Thm 107 (ceiling), and the
Iwasawa intuitions of `ORCH_the_first_accident.md` §3. No subagents used.*

---

## 1. Theorem 127 — the tower decomposition **[P]**

Fix `p` and compatible roots `ω_k` (`ω_k^2 = ω_{k-1}`) of orders `2^k ≤ 2^{v_2(p-1)}`. The lift
`L: v(y) ↦ v(y^2)` sends rung-`(k−1)` ternary kernel vectors to rung-`k` ones
(`v(ω_k^2) = v(ω_{k-1}) ≡ 0`), preserving weight, with image = accidents supported on even positions;
odd-position accidents are exactly `y·L(\cdot)` translates; and every single-parity rung-`k` accident
descends (`x = v(y^2)` with `v` ternary forced). Counting vectors:

> **`N^{(k)}(p) \;=\; 2\,N^{(k-1)}(p)\; +\; N^{(k)}_{\mathrm{prim}}(p)`** — exact, where "prim" =
> mixed-parity accidents — hence **`N^{(k)} ≥ 2N^{(k-1)}`: dryness propagates down, wetness up; each
> column has a single phase boundary.**

Interlocks, all verified against banked theorems: (i) Thm 119 (mixed parity at the critical rung) is
the statement `N^{(8)}_{\text{lifted}} = 0`, equivalently `N^{(7)} = 0` — which the sparsity floor
confirms independently (rung 7 needs `w ≥ 236 > 128`). (ii) At rung 9 lifts are *double* accidents
(`v_p(\mathcal N) = 2`), permitted there since `p^{4/256} = 15.3 ≤ w` — the "failure" of mixed-parity
above the critical rung is the lift structure, not an anomaly. (iii) The no-solenoid intuition is now
an exact statement: an inverse-limit accident would need infinitely many descents with ternary folds,
but the fold squares alphabets — accidents are boundary objects of the tower.

## 2. Theorem 128 — the three-phase column **[P]**

Rung `k`, `m = 2^{k-1}`:

| phase | condition | mechanism |
|---|---|---|
| **forced-empty** | `p > m^{m/2}` | norm ceiling (Thm 107b): no `\mathcal N` reaches `p` |
| **supercooled** | `3^m < p < m^{m/2}` | `E[N] = 3^m/p < 1` but accidents not excluded |
| **wet** | `p < 3^m` | `E[N] > 1`: accidents generic |

For the flagship prime (`\log_2 p = 252.15`; `v_2(p−1) ≥ 20` from the FRI domain, so the column is
tall): rung 7: ceiling `2^{192} < p` — forced-empty. Rung 8: `2^{202.9} < 2^{252.15} < 2^{448}` —
**supercooled, uniquely**. Rung 9: waterline `2^{405.8} > p` — wet, with `E[N^{(9)}] = 2^{153.6}`;
all higher rungs wetter.

> **The prize's column is soaked from rung 9 up, sterile through rung 7, and the wall is the dryness
> of the single floor in between.** By Thm 127 the wet floors above teem with accidents whose folds
> land on rung 8 with squared alphabet — the wall says none of that flood re-enters the ternary box.
> (Whether one or several rungs can be simultaneously supercooled: for `\log_2 p ≲ 450` exactly one;
> multiple supercooled floors first appear for much larger towers.)

## 3. Theorem 129 — the supercooled phase subdivides **[P + M]**

`E[N] = 3^m/p` is an average; its mass is carried by vectors with `\mathcal N(v) ≥ p`. The norm-size
distribution has typical value `\mathcal N_{\mathrm{typ}} = (we^{-γ})^{m/2}` at typical weight
`w = 2m/3` (the Gaussian/Mahler heuristic, banked). Hence within the supercooled window:

> **sub-phase A (`p > \mathcal N_{\mathrm{typ}}`): accident mass suppressed by `\Pr[\mathcal N ≥ p]`;
> sub-phase B (`p < \mathcal N_{\mathrm{typ}}`): unsuppressed.** The line crosses the waterline when
> `we^{-γ} = 9`, i.e. `m ≈ 24`: for `m ≤ 16` the whole supercooled window is sub-phase A; for the
> prize, `\mathcal N_{\mathrm{typ}} = 47.9^{64} = 2^{357}` and the ordering is
> `3^{128} = 2^{203} \;<\; p = 2^{252} \;<\; 2^{357} \;<\; 128^{64} = 2^{448}` — **sub-phase B.**

**Measured (i) — the supercooled census** (`m=16`, `u=32`; 1200 primes `≡ 1 \bmod 32` uniformly in
`[4.5·10^7, 6·10^8]`, exact MITM counts): observed **1** prime with `N > 0` (`N = 32`, one orbit,
`E[N] = 0.71` there) against the naive per-prime prediction `Σ(1−e^{-3^{16}/(up)}) = 7.7`.

**Measured (ii) — the norm census** (`2·10^5` random nonzero ternary at `m=16`): `2.64\%` have an
in-window prime factor, against the correct norm-form baseline `Σ_{p∈W} m/p = 13.7\%` (a completely
split `p` has `m = 16` degree-one primes above it, so `\Pr[p \mid \mathcal N] ≈ m/p`, not the
random-integer `1/p` — my in-script baseline was mis-normalized by exactly this factor and is
corrected here). **Deficit `5.2×`, consistent with (i)'s `7.7 → 1`.** Mechanism visible in the same
data: median `\log_2\mathcal N = 21.4`, `q_{90} = 25.5`, vs window floor `25.4` — the deficit *is*
the availability tail `\Pr[\mathcal N ≥ p]`, as sub-phase A predicts.

**Two more facts from the census.** All `5272` in-window prime factors satisfy the degree-one
congruence (`0` violations) — a clean bulk confirmation of the splitting forcing. And ternary norms
are **prime-rough**, not smooth: `97.7\%` carry a prime factor `> 7·10^4` versus `≈42\%` for random
integers of matched size — refuting the smoothness guess I formed two rounds ago from the flat
ground-states' norms (those are the extreme tail; the bulk is rough). Owned within the round.

> **The regime verdict (fifth catch, caught before interpretation).** The `m=16` supercooled window
> lies entirely in sub-phase A; the prize lives in sub-phase B. The measured `5×` suppression is a
> real phenomenon of the wrong sub-phase and is NOT evidence for the wall. The decisive census —
> supercooled sub-phase B, matching the prize on both governing ratios — first exists at `m = 32`
> (`u = 64`): window `p ∈ [3^{32}, 12^{16}] = [2^{50.7}, 2^{57.3}]`, primes `≡ 1 \bmod 64`, MITM over
> `3^{16}` half-sums. **Specced as the program's top builder ticket: the sub-phase-B census.**

## 4. Standing

**BIT-GAIN 0.0000** on the wall.

**Proved [P]:** Thm 127 (lift bijection, exact decomposition, monotonicity, single boundary; the
mixed-parity and rung-9 interlocks); Thm 128 (three phases with exact thresholds; the prize's column
has exactly one supercooled rung); Thm 129's subdivision (availability tail; the `m ≈ 24` crossover;
the prize's sub-phase-B ordering).

**Measured [M]:** the first in-phase censuses — 1 vs 7.7 (supercooled primes), `2.64\%` vs `13.7\%`
(norm factors), the two consistent at `≈5×`; the availability mechanism (median `\log_2\mathcal N =
21.4`); degree-one forcing `5272/5272`; norm prime-roughness `97.7\%` vs `42\%`.

**Owned:** the in-script "random-integer" baseline was mis-normalized by the factor `m` (norm forms
are `m`-fold more divisible by split primes than random integers); corrected in the analysis before
any conclusion was drawn from it. My norm-smoothness guess from the flat-vector anecdotes was
backwards for the bulk. And the deficit — briefly the best-looking news the wall ever had — is a
sub-phase-A artifact that does not transfer.

**Specced:** the sub-phase-B census at `m=32` (top ticket); vertical-profile measurements at
`v_2`-rich primes and the lift-fraction check (carried).

**Not claimed:** that sub-phase B is unsuppressed *in fact* (that is exactly what the `m=32` census
will measure); that the tower height of real prize primes changes anything at rung 8 (the wet floors
above influence rung 8 only through folds, which leave the ternary box).

**Method note.** "Explore the infinite crystal — finite rung" turned the one axis the program had
never measured — the vertical — into three theorems and two censuses in one round. The striking
experience was watching a beautiful result almost happen: a `5×` accident deficit in the supercooled
phase, exactly what the wall would love, significant at `p ≈ 0.004` — and then the mechanism hunt
(demanded by the banked regime rule) found the availability tail, the mis-normalized baseline, and
the sub-phase line, and relocated the prize to the other side of it. The round ends with the honest
version: the supercooled phase is real, the prize occupies its unsuppressed half, and the program now
knows the exact coordinates (`m = 32`, `p ∈ [2^{50.7}, 2^{57.3}]`, `p ≡ 1 \bmod 64`) of the first
experiment in history that would share both governing ratios with the prize.
