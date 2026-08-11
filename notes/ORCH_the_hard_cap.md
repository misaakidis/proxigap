# THE HARD CAP: the intuition round that killed its own best model and found something better. **Theorem
# 84 (the exact log-variance, [P+M]): `v₀ := ∫_0^1 \log^2|1+2\cos 2πx|\,dx = π²/9` EXACTLY** — proof by
# Fourier: `\log|f| = Σ_n c_n\cos 2πnx` with `c_n = 1/n` for `3∤n` and `c_n = −2/n` for `3\,|\,n`, so
# Parseval gives `\tfrac12 ζ(2)\big[\tfrac89 + \tfrac49\big] = π²/9` (measured `1.096622` vs
# `π²/9 = 1.096623`). The Kronecker zero-mean plus this closed-form variance make the conjugate ensemble
# an exactly-calibrated log-normal — IN THE BULK. **Theorem 85 (the hard cap and the forced floor,
# [P+M]): in the TAIL the log-normal is FALSE, killed by an elementary fact: `|1+2\cos| ≤ 3`, so
# `|σ_c(η)| ≤ 3^m` ALWAYS — and at the critical rung the cap `2^{202.9}` sits 51.3 BITS BELOW the trace
# budget `2^{254.15}`. NO SINGLE CONJUGATE — no single clinging coset — CAN EVER THREATEN THE WALL. The
# wall can only fail through `≈ 2^{51}`-fold sign-aligned near-cap alignment.** The iid-Gumbel prediction
# (`\sqrt{2v₀m\ln|G|} = 314.5` bits) exceeds the cap by 112 bits — the model self-destructs in the tail,
# and the measured maxima confirm strong sub-Gumbel behaviour (`0.63–0.68×` the prediction at four
# primes). The true tail is the clinging/level-set object — the ensemble reconnects to the
# metric-entropy form exactly where the Gaussian model dies. **And the floor: `N ≥ 0` forces
# `\mathrm{Tr}(η) ≥ (p−3^m)/u > 0` at deep primes, with EQUALITY at accident-free primes — measured
# exact: `\mathrm{Tr} = 8 = (6689−6561)/16` and `176 = (9377−6561)/16`. The wall is a two-sided pinch:
# the trace is trapped in `[(p−3^m)/u,\ (p−3^m)/u + pB/u]`.** **Theorem 86 (the quinary slack, [P]):
# `Σ_cσ_c^2 = (p·3^m − 9^m + pW')/u` with `W'` the nonzero-quinary weighted count, so RMS calibration of
# the ensemble needs only `W' ≤ 2^{49}·(9^m/p)` — the quinary wall WITH 49.3 BITS OF SLACK. The moment
# hierarchy is a ladder of walls each needing only weak control of the next.** **Two corrections owned:
# (i) `×3` on `G` is a group TRANSLATION — a rotation, zero entropy — not an expanding map; the
# Furstenberg framing of the triple-map note is corrected: the expansion lives on the circle side
# (angles under `x ↦ 3x` mod 1), the coset side is quasi-periodic, and the wall couples the two. (ii)
# The carry sign `ε` is NOT a character of `G` — measured 48–50% multiplicativity violations — so no
# genus-theory/character-sum shortcut exists for the sign.**
#
# **BIT-GAIN 0.0000. What moved: the extreme-value threat is DEAD (hard cap, 51 bits of protection), the
# trace is pinched from BOTH sides, the bulk ensemble is exactly calibrated (`π²/9`), and the wall's
# failure mode is narrowed to one shape: massive sign-aligned near-cap alignment — which is precisely
# the clinging count the program has been bounding all along.**

*Round output. **[P]** proved, **[M]** measured (`experiments/gumbel.py`: `v₀` to `10^{−6}`; Gumbel vs
budget at the critical rung; measured maxima at 4 primes; sign-multiplicativity at 2 primes ×400 random
pairs). Free intuition round following `ORCH_the_holonomy.md`.*

---

## 1. Theorem 84 — `v₀ = π²/9`, exactly **[P + M]**

`\log|2\sin πx| = −Σ_{k≥1}\cos(2πkx)/k` (classical), and `|f(x)| = |2\sin 3πx|/|2\sin πx|`, so
`\log|f| = Σ_n c_n \cos(2πnx)` with

> `c_n = 1/n` (`3 ∤ n`),  `c_n = 1/n − 3/n = −2/n` (`3 \mid n`).

Parseval: `v₀ = \tfrac12\big[Σ_{3∤n}n^{−2} + Σ_{3|n}4n^{−2}\big] = \tfrac12 ζ(2)\big(\tfrac89+\tfrac49\big)
= \tfrac12·\tfracπ²6·\tfrac43 = \boxed{π²/9}`. **Measured: `1.096622` vs `1.0966227`.** ∎

With the Kronecker zero mean (Thm 83), the log-conjugates have exact mean `0` and exact variance
`mπ²/9` — the bulk ensemble is fully calibrated, no free parameters. (The mean-|σ| constant
`C = 1+2(\sqrt3/π − 1/3)` of Thm 80 and `v₀` disagree with a naive lognormal-moment match
(`2\ln C = 0.724 ≠ 1.097`) — as they must, since `f` is not lognormal per factor; the CLT statement is
about the sum over `j`, and only the bulk.)

## 2. Theorem 85 — the hard cap, the dead extreme-value threat, and the forced floor **[P + M]**

**The cap.** `|1+2\cos θ| ≤ 3`, so `|σ_c(η)| ≤ 3^m` for every coset, at every prime — an equality-free
hard bound. At the critical rung:

> cap `= 3^m = 2^{202.88}`  vs  budget `= pB/u = 2^{254.15}` — **the cap is 51.3 bits below the budget.**

**Consequences.**
- **No single conjugate can threaten the wall.** The extreme-value scenario — one catastrophically
  clinging coset — is dead by inspection. To violate the budget the trace needs `≥ 2^{51.3}`
  *sign-aligned* conjugates within `O(1)` of the cap.
- **The iid-Gumbel model kills itself:** it predicts max `= \sqrt{2v₀m\ln|G|} = 314.5` bits `>` cap by
  112 bits — impossible. Measured maxima run at `0.63–0.68×` Gumbel at `u = 16` (four primes) — the
  ensemble is strongly sub-iid, suppressed by the `\mathrm{Norm} = ±1` linear constraint, the gradient
  structure (`\log|σ_c| = h(3c)−h(c)` — increments of one potential, hence correlated), and the cap.
  The true tail is polynomial-in-window clinging counts, not Gaussian — **the model hands the problem
  back to the level-set/metric-entropy object exactly where it fails**, which is the consistent closure:
  every road leads to the clinging count.
- **The forced floor.** `N ≥ 0` in Thm 73 gives `\mathrm{Tr}(η) ≥ (p−3^m)/u`, strictly positive at deep
  primes, with equality iff the prime is accident-free. **Measured exact:** `\mathrm{Tr} = 8 =
  (6689−6561)/16`, `176 = (9377−6561)/16`. So the wall is a **two-sided pinch**:
  > `\dfrac{p−3^m}{u} \;≤\; \mathrm{Tr}(η) \;≤\; \dfrac{p−3^m}{u} + \dfrac{pB}{u}` — the trace lives on a
  > forced positive floor and may exceed it by at most the budget. The lower half is a theorem; the
  > upper half is the prize.

## 3. Theorem 86 — the quinary slack: the moment hierarchy needs only weak control **[P]**

By Thm 79, `Σ_cσ_c^2 = \mathrm{Tr}(η^2) = (pW − 9^m)/u` with `W = 3^m + W'` (`W'` = the
`(1,2,3,2,1)`-weighted count over *nonzero* quinary kernel vectors). Hence

> `Σ_cσ_c^2 = \dfrac{p·3^m − 9^m + pW'}{u}`, and the RMS calibration `Σσ_c^2 ≈ p·3^m/u` holds provided
> **`W' ≲ 3^m`, i.e. `W' ≤ 2^{49.3}·\mathbb{E}[W']`** (`\mathbb{E}[W'] ≈ 9^m/p = 2^{153.6}`).

The second moment of the ternary problem needs only a `49`-bits-of-room bound on the quinary problem —
each rung of the moment ladder requires only *weak* (tens-of-bits slack) control of the next. The
hierarchy does not collapse the wall (the first moment's square-root cancellation is still unprovided),
but it localizes all *moment-side* risk into generously-slack statements.

## 4. Two corrections, owned **[P] / [M]**

- **`×3` on `G` is a rotation, not an expansion.** `T(c) = 3c` on the cyclic group `G` is translation by
  the element `3` — invertible, zero-entropy, quasi-periodic. The "Furstenberg ×3 dynamics" framing of
  `ORCH_the_triple_map.md` is corrected: the *expanding* `×3` acts on the circle of angles (`x ↦ 3x`
  mod `1`, where the carry lives), while the coset side is a rotation, and the wall couples the two —
  a skew-product of a finite rotation (base) with circle-tripling data (fibre). The right model class
  is quasi-periodic/rotation cocycles, not positive-entropy transversality — consistent, in hindsight,
  with the sweeps finding the transversality literature empty.
- **The carry sign is not a character:** `ε(c_1c_2) ≠ ε(c_1)ε(c_2)` at `48–50\%` of random pairs (two
  primes, 400 pairs each). No genus-theory factorization of the sign exists; the holonomy class
  (Thm 82) is genuinely non-abelian-cocycle content, not a disguised Legendre symbol.

## 5. Standing

**BIT-GAIN 0.0000.** No bound moves.

**Proved [P]:** Thm 84 (`v₀ = π²/9`, Fourier/Parseval); Thm 85's cap (`|σ_c| ≤ 3^m`, 51.3 bits below
budget; the `2^{51}`-alignment failure-mode reduction; the forced floor `\mathrm{Tr} ≥ (p−3^m)/u` with
equality iff accident-free); Thm 86 (second moment = quinary count with `49.3` bits of slack); the
rotation correction.

**Measured [M]:** `v₀` to six decimals; sub-Gumbel maxima (`0.63–0.68×`) at four primes; the floor
attained exactly at both deep primes; sign non-multiplicativity at ~50%.

**Not claimed:** any bound on the aligned-clinging count (the wall, in its newest and narrowest failure
mode); that sub-Gumbel suppression persists to the critical rung (measured at `u=16` only); that the
quinary slack is usable without a quinary bound (it prices the need, not the supply).

**Method note.** The round set out to test a beautiful model (iid log-normal conjugates, Gumbel
extremes) and the honest outcome was the model's double death: exactly calibrated in the bulk
(`π²/9` — a closed form the program can keep) and impossibly wrong in the tail (predicting maxima above
a hard cap a one-line inequality forbids). The failure was the finding: the cap is 51 bits below the
budget, so the only way the wall can fall is a `2^{51}`-fold conspiracy of sign-aligned clinging cosets
— and clinging counts are the object every previous road also reached. The program's many costumes —
anti-concentration, ideal ternary points, twisted intersections, unit traces, ergodic sums — have now
all delivered their difficulty to the same address. What remains is one quantity: how many cosets can
cling, with one sign.
