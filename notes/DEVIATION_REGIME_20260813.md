# THE DEVIATION REGIME CROSSED — transversality holds, and the one cell is solved completely
**2026-08-13.** Executes `FLATWEIGHT` §5 item 1: push the flat-weight cell past the annealed
threshold, where the prize actually lives. Both halves land. Code
`experiments/deviation_regime_20260813.py` + `experiments/deviation_supply_20260813.py`, data
`notes/data_deviation_regime.txt` + `notes/data_deviation_supply.txt`. HANDOFF untouched per
instruction.

> **Result.** Transversality **survives into the large-deviation regime**: solutions appear at
> exactly the annealed rate, Poisson-distributed, down to `λ ≈ 0.06`. The one apparent collapse
> (`n = 32`, deepest band, `obs/exp = 0.21`) is now **completely explained and completely solved**
> — that cell has solutions at exactly 67 primes, the largest being **70529**, and is provably
> empty at every other prime. The cause is a *finite supply of large prime factors*, its threshold
> obeys Golomb–Dickman to 4%, and at prize scale that threshold sits at `2^{3·10^6}` — so the
> exhaustion is a small-`n` artifact that **cannot** be used on the bound side.

---

## 1. Design: orbit granularity puts `λ = 1` at a reachable prime

The cell: `Z(n,p) = #{ε ∈ {±1}^L : Σ_{i<L} ε_i ω^i = 0 in 𝔽_p}`, `L = n/2`. It has **no char-0
solutions** (verified: 0 of 2048 norms vanish), so every solution is an accidental — the count
*is* the deviation being tested.

**Orbit granularity [proved].** The negacyclic shift `S(ε) = (−ε_{L−1}, ε_0, …, ε_{L−2})`
multiplies the sum by `ω`, so it permutes solutions; `S^L = −1`, so `S` has order `n`. The action
is **free**: a nontrivial stabiliser inside the 2-power cyclic group `⟨S⟩` must contain its unique
involution `S^L = −1`, and `S^Lε = −ε ≠ ε`. Hence `n | Z` always (verified in every cell), and the
natural unit is the orbit:

> `obs := Z/n`, `λ := 2^L/(n·p)`. **`λ = 1` at `p = 2^L/n`** — `p = 2048` for `n = 32`,
> `p ≈ 6.7·10^7` for `n = 64`. Both are crossable.

Meet-in-the-middle makes the cost independent of `p`, so the whole crossing can be swept.

## 2. Transversality holds into the deviation regime

**`n = 64`, sampled bands straddling `λ = 1`** (240 primes):

| band | #primes | `Σλ` | observed | obs/exp | hit ratio |
|---|---|---|---|---|---|
| `[1, 4)` | 150 | 273.0 | 259 | **0.949** | 1.026 |
| `[0.06, 0.25)` | 90 | 20.1 | 20 | **0.994** | 0.998 |

Poisson histogram over the deviation-regime primes: observed `72 / 16 / 2`, predicted
`71.96 / 16.10 / 1.80`. **This is the measurement the program wanted** — annealed is not merely
the right average, it is the right *distribution*, below the threshold.

**`n = 32`, full sweep** (every prime `≡ 1 mod 32` up to `3·10^5`, 1622 primes) tracks annealed
from `λ ≈ 50` down to `λ ≈ 0.25`, then falls off a cliff: `obs/exp = 0.21` for `λ < 0.06`, and no
solution at all above `p = 70529`. The witness vectors are perfectly generic — popcount histogram
`38/96/183/246/258/246/183/96/38` against binomial `39/94/172/246/277/246/172/94/39`. So the
solutions that *do* occur are structureless; what fails is their *supply*.

## 3. The `n = 32` cell, solved completely

**The identity.** With `N(ε) := Res(E_ε, x^L+1) = Π_{j odd} E_ε(ζ_n^j) ∈ ℤ`, for `p ≡ 1 (mod n)`:

> `Z(p) > 0` ⟺ `p` divides `N(ε)` for some `ε`.

(⇐) if `p | N(ε)` then `E_ε(ω^j) = 0` for some odd `j`; the map `i ↦ ij mod n` sends `{0..L−1}`
onto itself up to the sign twist `ω^{i+L} = −ω^i`, so `E_ε(ω^j) = E_{ε'}(ω)` for another `±1`
vector. `N` is constant on negacyclic orbits (the shift multiplies `E(ζ)` by the unit `ζ`), so at
`n = 32` there are only **2048 norms**, each `≤ L^{L/2} = 2^{32}`. Enumerating and factoring them
settles the cell for *every* prime:

> **Exactly 67 primes `≡ 1 (mod 32)` carry a solution; the largest is 70529. At every other prime
> the cell is empty.** Measured norm statistics: `min = 2^{15}`, geometric mean `2^{25.71}`,
> `max = 2^{31.11}` against the Parseval/AM–GM ceiling `2^{32}`.

**Fine structure.** Each carrying prime divides the norms of exactly `φ(n) = 16` negacyclic orbits
— one full *dilation* class, since `N` is Galois-invariant — of which exactly one member solves at
the fixed generator `ω`. Hence solution orbits `=` incidences`/φ(n)`, giving 864/16 = 54, matching
the independent sweep exactly (46 primes with 1 orbit + 4 with 2). *(This factor was a live error
in my first table, which reported `obs/exp` up to 551 by counting incidences as solutions; caught
by cross-checking against the sweep.)*

**The accounting that matters:** over `p ∈ (2048, 70529]` — inside the supply — the observed 54
orbits against annealed 48.81 give **ratio 1.11**. Transversality holds. Beyond 70529 annealed
keeps predicting (divergently, like `log log`), and the truth is exactly 0.

## 4. The supply threshold — and why it is a small-`n` artifact

The mechanism is a **global budget**, not a per-solution bound: orbit–prime incidence is the
factorisation of a fixed finite multiset of integers, so large primes run out.

- **Norm size (Mahler/Gaussian heuristic).** For random `±1` coefficients `E(ζ)` is a complex
  Gaussian of variance `L`, so `log₂|N| ≈ (L/2)(log₂L − γ/ln2)`. Predicted `25.3`, **measured
  `25.71`**.
- **Threshold (Golomb–Dickman).** The largest prime factor of a random `X` is `≈ X^{0.624}`, so
  the last carrying prime should be `≈ 2^{0.624·25.7} = 2^{16.0} ≈ 6.75·10^4`. **Measured 70529.**
  Agreement to 4%.
- **Why `n = 64` shows nothing:** its threshold is `2^{41.6}`, far above the swept `p ≈ 2^{28}` —
  and indeed it matched Poisson exactly.
- **At the prize:** `L = 2^{19}`, `log₂|N| ≈ 4.76·10^6`, threshold `≈ 2^{2.97·10^6}` —
  astronomically above `|𝔽| < 2^{256}`.

> **Consequence, stated against interest.** The exhaustion effect is real, exactly quantified, and
> **useless for the prize**: at prize scale the supply exceeds the field size by six orders of
> magnitude in the exponent. Nothing here rescues the bound side. What it does do is remove the
> last reason to suspect the annealed model in the deviation regime — the one anomaly we found
> turned out to be finite-size, with a matching closed-form explanation.

## 5. Where this leaves the program

- **The registered question is answered.** Transversality holds into the large-deviation regime,
  in distribution, at two scales. Combined with `FLATWEIGHT` (error far below square-root at large
  main) and the level-independence law, the graded product formula now has support on *both* sides
  of the annealed threshold.
- **The strip is untouched.** This is one condition and one cell; the prize needs `h ≈ 40 000`
  conditions simultaneously, and the Fourier floor argument still applies there. Good evidence for
  the *model*, no progress on the *proof*.
- **New quantitative handle:** `log₂|N| ≈ (L/2)(log₂L − γ/ln2)` for Littlewood-type norms, plus
  the Dickman threshold, gives the first honest prediction of *where* annealed stops being valid —
  and it says: much later than any computation can reach, at prize scale.

**Registered next.** (i) The same supply computation for the two-condition cell (`h = 2`), where
the norms become resultants of a pair — does the threshold drop enough to matter? (ii) Push
`n = 128` in the flat-weight cell by MITM at `2^{32}` (feasible in C, not Python) to test the
Dickman threshold prediction `2^{86}` at a third scale. (iii) The `D = ±(p−1)` identity from
`FLATWEIGHT` §1 remains the best candidate for the program's first exact theorem in the
asymmetric sector.

**Fences.** All counts exact (MITM and Bareiss determinants over ℤ); the completeness claim for
`n = 32` rests on the proved ⟺ identity plus exhaustive factorisation of all 2048 norms (trial
division to `2^{16}` fully factors integers `≤ 2^{32}`). The Mahler and Dickman statements are
heuristics matched to data (4% and 2%), not theorems. The `n = 64` sweep is 240 sampled primes,
not exhaustive. One correction recorded in §3. HANDOFF untouched per instruction.
