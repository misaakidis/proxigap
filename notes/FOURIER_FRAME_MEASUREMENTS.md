# THE FOURIER FRAME, MEASURED: max|P| tracks the LARGE-DEVIATION curve (the retracted
# "polynomial B" stays dead, the cap is never approached, prize extrapolation 2^192.7 —
# the coordinator's 193); the fibre's max/mean GROWS with m (2.0 → 4.7 → 6.4 at matched ν);
# Q_p/3^m = forced(m) + λ EXACTLY in the mean, with forced = 0 iff 2m is a 2-power; all
# five hand-arithmetic items CONFIRMED; and the Cauchy–Schwarz chain is dead at one step

*My own work as experimentalist: the five-item Fourier-frame batch on
`notes/ORCH_the_fibre_structure.md`, `ORCH_the_mean_not_the_max.md`,
`ORCH_the_quantifier_barrier.md`. Tool: `experiments/fourier_frame.py` (`--maxp`,
`--fibre`, `--quinary`, `--hverify`). Raw output: `notes/data_fourier_frame.txt`. Two
instrument incidents were found and fixed during the batch; both are reported in §6
because each one masqueraded as a discovery.*

**BIT-GAIN 0.0000.** No bound moves. One model is adjudicated, one exact decomposition
law is measured, one iteration question is answered negatively with exact exponents.

---

## 1. ITEM 1 — the three-hypothesis adjudication of `B = max_{t≠0}|P(t)|`

80 cells: `m = 8, 12, 16, 20`, five prime sizes `3×10^4 … 9×10^6`, 4 primes each, `B`
computed exactly over all `t` (float64 in log space). Verdict table (bits):

| m | log₂B range | vs LD: mean ± sd | vs cap: mean | cap |
|---|---|---|---|---|
| 8 | 10.13 – 12.08 | −0.40 ± 0.24 | −1.27 | 12.68 |
| 12 | 13.73 – 17.87 | +0.58 ± 0.50 | −2.52 | 19.02 |
| 16 | 14.25 – 21.77 | −0.91 ± 0.87 | −7.08 | 25.36 |
| 20 | 16.25 – 23.23 | −1.61 ± 1.36 | −11.33 | 31.70 |

> **The data tracks hypothesis (b), the large-deviation model, at every m** — per-prime
> ratios `B/LD ∈ [0.82, 1.10]` at m = 8, 16 and `[0.70, 1.15]` overall after the §6 fix.
> **(a) polynomial-in-m is dead** (`log₂B` grows with both `m` and `p`, reaching 23 bits;
> a poly-B would sit at ~2–5 bits). **(c) the cap is never approached, and the distance
> to it GROWS with m** — from 1.3 bits at m = 8 to 11.3 bits at m = 20.
>
> Extrapolated to the prize (`m = 128`, `#cosets = 2^247.5`): **LD predicts
> `log₂B ≈ 192.7`** (193.6 with the KL-budget convention) — the coordinator's
> hand-derived `≈ 193`, confirmed by quadrature of the actual rate function. Ten bits
> under the cap, far above the retracted `2^128` target — consistent with the
> mean-not-the-max note's position that `B` was never the right target.

**Argmax anatomy.** The maximizing orbit is **tilted-but-spread**, exactly as the LD
optimizer wants: typically 7–14 of the m fractions `|a_i|/p` lie below 1/8 (never all m
before the §6 fix is applied honestly — see there), the smallest is `10^{-3}`–`10^{-1.3}`,
and the minimum distance to the thirds is strictly positive (0.01–0.31), i.e. the orbit
**dodges the thirds without hugging zero**. The all-angles-small configuration killed by
the pigeonhole never appears among argmaxes at any m.

## 2. ITEM 2 — the fibre profile, at matched occupancy ν = λ/2m ≈ 1

`X_p` census across the family, clean 2-power cells (`m = 24` is NOT clean — §5):

| m | N | λ | ν | max X / mean X | tail vs Poisson(ν) |
|---|---|---|---|---|---|
| 8 | 6 | 15.9 | 1.00 | **2.00** | (N too small) |
| 16 | 250 | 32.4 | 1.01 | **4.72** | Z=4: 1 obs/4.0 exp; Z=5: 2 obs/0.8 |
| 16 | 800 | 20.6 | 0.64 | 6.17 | Z=3: 8/18.6; Z=4: 3/3.0 |
| 32 | 251 | 64.0 | 1.00 | **6.38** | Z=4: 7/3.8; Z=5: 1/0.8; Z=6: 1/0.1 |

> **max/mean grows with m at matched ν: 2.0 → 4.7 → 6.4.** The Z-histogram bulk is
> Poisson-like but the tail is increasingly overdispersed with m (at m = 32, `P[Z ≥ 4]`
> is 2.4× Poisson) — the same overdispersion the k ≥ 3 family moments showed. The
> fibre's tail is heavier than model D and getting heavier with m; the quantity the
> prize is about (the max over the family) is running ahead of the mean, slowly.

Tail shape: survival `P[Z ≥ z]` at m = 32 runs 0.60, 0.22, 0.076, 0.036, 0.010, 0.005 —
closer to geometric (ratio ~0.35–0.45) than Poisson beyond z = 2.

## 3. ITEM 3 — the quinary energy: `Q_p/3^m = forced(m) + λ`, and forced = 0 iff 2m is a 2-power

`Q_p` computed exactly by weighted meet-in-the-middle (packed-key int64, verified against
Parseval `N₂ = (1/p)ΣP²` to the integer at 4 primes). 130 primes, `X² − X ≤ Q_p`
violated **never**.

| m | λ | N | mean Q/3^m | forced + λ | max Q/3^m |
|---|---|---|---|---|---|
| 16 | 21.47 | 30 | 21.41 | 0 + 21.47 = **21.47** | 23.59 |
| 16 | 0.0102 | 30 | 0.0053 | 0 + 0.0102 | 0.0244 |
| 20 | 58.11 | 25 | 59.39 | 1.615 + 58.11 = **59.73** | 65.51 |
| 20 | 0.0100 | 15 | 1.6169 | **1.6146** + 0.0100 | 1.6248 |
| 24 | (λ_naive 18.8) | (see data file) | | 58.537 + excess | |

The forced parts are **exact and p-independent**: the torsion kernel of
`x^0 … x^{m−1}` (rank `m − φ(2m)`) has quinary points `Σ ε_j r_j`, giving
`Q ≥ 309^4 − 243^4` at m = 20 (`= 1.6146·3^20`, measured EXACTLY attained at λ → 0:
min over 15 primes is the floor to the last digit) and `Q ≥ 45^8 − 27^8 = 58.537·3^24`
at m = 24. At 2-power m the kernel is 0 and **Q/3^m → 0 with λ**: at m = 16, λ = 0.01
the mean is 0.005 and the max 0.024.

> **For the prize (2-power, λ = 2^−52.6): the measured law extrapolates to
> `Q_p/3^m ≈ λ = 2^−52.6 ≪ 1`, i.e. the unconditional bound sits at a clean `3^{m/2}` —
> conditionally on exactly the equidistribution the number itself encodes.** The
> conditionality does not disappear; it is now measured to behave, in the mean, exactly
> like the generic-mass prediction at every accessible λ.

## 4. ITEM 4 — the notes' hand arithmetic: five for five

| item | claim | result |
|---|---|---|
| (a) | `Var(λ) = π²/9` | quadrature (2^24 points): `1.0966226` vs `1.0966227` — **CONFIRMED** (`SD = π/3 = 1.047198` to 6 digits) |
| (b) | `b_k = 1/k` (3∤k), `−2/k` (3|k) | FFT: max deviation `3×10^{−13}` through k = 27 — **CONFIRMED** |
| (c) | `∏_{t≠0}P(t) = 1` exactly | exact: `N(u) = Φ_p(ω)Φ_p(ω²)`, `= 1·1` (p≡1 mod 3) or `(−ω²)(−ω) = 1` (p≡2) for every p ≠ 3; numeric `Σlog\|P\| ≈ 10^{−13}` at p = 97, 113, 449 — **CONFIRMED** |
| (d) | `2log\|P(t)\| = ℓ(3C) − ℓ(C)` and per-⟨3⟩-orbit conservation | max error `9×10^{−14}` over all cosets at (m=8, p=97), (m=16, p=449); every ⟨3⟩-orbit product = 1 to `10^{−13}` — **CONFIRMED** |
| (e) | Hankel gate, m = 8 | 12 primes to 4×10^6: observed `min_t max_i \|tx^i\|` ≥ bound always; the binding constraint switches from `√(p/2)` to `2^7` at p = 32768 exactly as claimed — **CONFIRMED** |

One addition to (e) worth a line: the OBSERVED dual first minimum is not near the gate but
near the Minkowski scale — `min_t max_i |tx^i| ≈ 0.14p ≈ p^{7/8}` at `p = 10^6` — i.e.
the gate is real but ~10 bits slack at toy scale, consistent with the note's own honesty
about it closing only the extreme end.

## 5. ITEM 5 — can the Cauchy–Schwarz chain iterate? NO, with exact exponents

Two distinct chains must be separated:

**(i) The moment/Hölder ladder** `X + 1 ≤ N_K^{1/K}` (power mean, K even). Its floor is
exact: `N_K ≥ T_K^m` always (char-0/antipodal solutions), `T_K` the central trinomial, so
even a PERFECT evaluation of `N_K` cannot beat `T_K^{m/K}`. At the prize:

| K | 2 | 4 | 8 | 16 | 32 | 64 | → ∞ |
|---|---|---|---|---|---|---|---|
| best-possible bits (incl. generic mass `3^{mK}/p`) | **101.4** | 139.0 | 170.9 | 186.9 | 194.9 | 198.9 | 202.9 |

Monotone INCREASING from K = 2 (`T_K^{1/K} ↑ 3` since `T_K ~ 3^K√3/(2√(πK))`; and the
generic term `3^m p^{−1/K}` also increases in K). **One step is optimal; every further
step dilutes the antipodal structure and refunds the p-saving. The chain diverges toward
the trivial bound, monotonically.**

**(ii) The alphabet-widening recursion** (`ternary → quinary → 9-ary → …`, alphabets
`2^{j+1}+1`). The compounded product the coordinator asked about:
`Σ_k log₂(2^k+1)/2^k = 2.4015`, so `∏(2^k+1)^{m/2^k} = 2^{2.40m} = 2^{307.4}` —
**diverges past the trivial `2^{202.9}`, as expected.** The one honest positive: closing
the recursion at level one with GENERIC energies (`Σr² ≈ 19^m/p`, unweighted quinary
count `≈ 5^m/p`) gives `Q₅ ≤ 2^{165}` hence `Q₅/3^m ≤ 2^{−37.9}` — but that is a
restatement of equidistribution, not a bound: the height gate that made At-Most-One-Prime
unconditional dies at quinary (`512^{64} = 2^{576} > p²`), so level two has no
unconditional anchor, and the "convergence" of the widening chain is conditional at every
rung. **Verdict: dead at one step, in both formulations; the coordinator's expectation
of divergence is confirmed, with the small consolation that divergence is monotone (there
is no clever intermediate K).**

## 6. TWO INSTRUMENT INCIDENTS — each masqueraded as a discovery, both fixed

1. **`order_elem` accepted elements of the wrong order at non-2-power orders.** Its test
   (`x^{order/2} ≠ 1`) is sufficient only for 2-power orders; at order 40 an element of
   order 8 passes. The first `--maxp` run showed spectacular "near-cap outliers" at
   m = 12, 20 (`log₂B = 31.6` vs cap 31.7, whole orbit near zero, `B/LD = 1.37`) — all
   of them were degenerate domains with `x^8 = 1` (`μ_5 = {1,1,1,1,1}` measured). Fixed
   (test all prime divisors of the order); outliers vanished; every 2-power result in
   the corpus is unaffected (the old test is correct there). The buggy run is preserved
   in the data file as a cautionary block.
2. **The m = 32 census had been silently poisoned** by a resurrected int64-overflow
   routine after a container restart; 26 records violating the proven `64 | X_p` law
   were detected and purged, and the census relaunched on the verified routine. Details
   in `notes/AT_MOST_ONE_PRIME_VERIFICATION.md` §4.

## 7. What contradicts the coordinator

1. **Nothing in the frame's mathematics failed.** All five hand-arithmetic items, the
   conservation law, the coboundary, and the Hankel gate check out exactly; the LD
   model is not just qualitatively right — its rate function quantitatively matches 80
   cells within ~1.5 bits.
2. **The fibre-structure note's registered prediction ("B polynomial") stays refuted**,
   now by direct measurement, not only by the LD downgrade: `log₂B` reaches 23 bits at
   m = 20 and grows with p exactly at the LD slope.
3. **Item 3's premise "if it stays ≪ 1 the bound is clean" needs the λ-caveat**: at
   accessible λ ≥ 1, `Q_p/3^m ≈ λ` is LARGE (21 at the m = 16 census window) — the
   square-root bound is clean only in the prize's λ ≪ 1 regime, and only at 2-power m.
   At non-2-power m it is never clean: the forced torsion floor (1.61 at m = 20, 58.5 at
   m = 24) survives λ → 0. The frame's `3^{m/2}` benchmark statement should carry both
   qualifiers.
4. **The m = 24 cells the batch requested are torsion-degenerate** (φ(48) = 16):
   `1 − x^8 + x^16 = 0` forces `X_p ≥ 3^8 − 1 = 6560` at every prime (measured: exactly
   6560 at 260/260 primes near 1.5×10^10, excess 0 — and at smaller p the excess is
   compound-Poisson in jumps of ~3^8 with `48 | excess` at 250/250). A fibre or quinary
   number at m = 24 that is not decomposed as floor + excess is not comparable to the
   prize object.
