# VERIFYING THE ORBIT VERDICT: the Parseval gate CONFIRMED (and attained), the 425,000
# is right in shape and wrong in its weight assumption BOTH WAYS, the inflation mechanism
# is confirmed end-to-end at 20/20 primes, Rogers-ideal IS model D — and it still misses
# the residual by 8%–36%

*My own work as experimentalist, verifying the three **[verify]** items of
`notes/ORCH_the_orbit_verdict.md` and finishing the two delegations that timed out. Tool:
`experiments/orbit_verdict_checks.py` (`--gate`, `--falsifier`, `--m32`, `--m32report`,
`--rogers`). Raw output: `notes/data_orbit_verdict.txt`. Exact integer arithmetic
throughout; floating point appears only where the exact value is independently known.*

**BIT-GAIN 0.0000.** No bound moves, `δ*` unmoved. Two of the three `[verify]` items are
confirmed, one is corrected in both directions, and one new empirical law falls out.

---

## 1. (1) THE TIGHTENED PARSEVAL GATE — **CONFIRMED, and the bound is attained**

**The trace-form derivation, symbolically.** `α·conj(α) = Σ_{i,j} v_i v_j ζ^{i−j}`, and on
the power basis of `Q(ζ_{2m})` with `2m` a power of two,
`Tr(ζ^k) = Σ_{u odd} ζ^{ku}` is `m` for `k ≡ 0 (2m)`, `−m` for `k ≡ m (2m)`, and `0`
otherwise. Since `|i−j| < m`, only `i = j` survives:

> **`Σ_u |σ_u(α)|² = Tr(α conj α) = m · Σ_i v_i²`, exactly.**

Checked: the trace values `Tr(1) = m`, `Tr(ζ^m) = −m`, all others `0` at `m = 4, 8, 16`;
and the identity numerically on 1,160 random ternary vectors across `m = 4, 8, 16, 32` with
maximum relative error `6.3 × 10⁻¹⁶` — floating-point roundoff, i.e. exact.

**The gate, against exact norms** (negacyclic multiplication matrix, Bareiss determinant,
exact integers):

| `m` | trials | max Parseval error | max `\|N\|/S^{m/2}` | max `\|N\|/(2S)^{m/2}` |
|---|---|---|---|---|
| 4 | 400 | 2.2e−16 | **1.000000** | 2.50e−01 |
| 8 | 400 | 5.1e−16 | **1.000000** | 6.25e−02 |
| 16 | 300 | 5.3e−16 | 0.664846 | 2.60e−03 |
| 32 | 60 | 6.3e−16 | 0.036877 | 5.63e−07 |

> **`|N(σ_v)| ≤ (Σ v_i²)^{φ/2}` is never violated, and at `m = 4, 8` it is ATTAINED
> exactly** (ratio `1.000000` — the weight-1 vectors `α = ζ^i` have every `|σ_u(α)| = 1`,
> which is the AM–GM equality case). The loose `(2Σv²)^{φ/2}` form is slack by precisely
> `2^{−m/2}`, which is exactly the factor removed.

At the prize (`φ = 128`, `p ≈ 2^255.5`): `p^{2/128} = 15.914`, so the tightened gate gives
`Σ v_i² ≥ 16` where the loose one gave `≥ 8`.

> ### VERDICT (1): the factor-2 removal is CORRECT. `ORCH_the_parseval_gate.md` §2–§3 may be
> amended as the verdict note proposes. The weight gate doubles to 16.

**One caveat that turns out to matter, and it is the hinge of §2.** The gate constrains
`Σ v_i²`, **not the support**. For a *ternary* vector the two coincide; for the actual
agents — which are **quinary** — they do not, because a `±2` coordinate contributes **4**
to `Σ v_i²` but only **1** to the support.

---

## 2. (2) THE 425,000 — right in shape, right for its own assumption, and wrong in that assumption in BOTH directions

### 2a The decay, exactly

`f_t = C(128−t, (129−t)/2)`, `f_1 = C(127,64) = 2^123.1714`:

| `t` | `log₂ f_t` | `log₂(f_1/f_t)` |
|---|---|---|
| 13 | 111.242 | **11.9293** |
| 15 | 109.255 | **13.9168** |
| 17 | 107.267 | 15.9040 |
| 19 | 105.280 | 17.8910 |
| 21 | 103.293 | 19.8778 |
| 23 | 101.307 | 21.8645 |
| 25 | 99.321 | 23.8509 |
| 27 | 97.335 | 25.8369 |
| 29 | 95.349 | 27.8227 |
| 31 | 93.363 | 29.8082 |

The verdict note quotes `f_1/f_15 ≈ 2^13.86`; the exact value is **`2^13.9168`**. A 0.057-bit
slip, immaterial to the conclusion but recorded.

### 2b THE MINIMUM WEIGHT IS 13, NOT 15 — and the reason is the note's own refutation (a)

The agents are **quinary** differences `d = c − c₀`, not ternary relations — that is exactly
what refutation (a) established. With `c₀ = e₀`: `d_i = c_i` for `i ≠ 0` and
`d_0 = c_0 − 1 ∈ {−2,−1,0}`. So

  `S := Σ d_i²` `=` `wt(c) + 1` if `c_0 = 0`; `wt(c) − 1` if `c_0 = +1`; **`wt(c) + 3`** if
  `c_0 = −1` — the **sign flip**, which costs 4 and not 1.

> **The gate `S ≥ 16` therefore permits `wt(c) ≥ 13` through the `c_0 = −1` branch**, `≥ 15`
> through `c_0 = 0`, and `≥ 17` through `c_0 = +1`. The verdict note used only the middle
> branch.

Counts required to reach `28.4× = 2^4.83` (excess `27.443·f_1`):

| all agents at weight | agents needed | | rotation orbits |
|---|---|---|---|
| **13** (gate minimum, sign-flip branch) | **107,029** | `2^16.708` | 418 |
| 15 (the note's assumption) | **424,427** | `2^18.695` | 1,658 |
| 17 | 1,682,814 | `2^20.682` | 6,573 |
| 19 | 6,671,156 | `2^22.670` | 26,059 |
| 29 (typical — see 2c) | 6,514,835,188 | `2^32.60` | 25,448,575 |

> **The note's own arithmetic is exact for its assumption: `424,427 = 2^18.695 ≈ 425,000` ✓.**
> But the assumption is not the binding one in either direction.

### 2c THE END-TO-END CHECK — mechanism CONFIRMED at 20/20 primes

At the same 20 supercritical primes (`m = 16`, `λ ≈ 21.5`), comparing the measured inflation
against `Σ_c f_c / f_{c₀}` over the actual colliding classes:

> **Exact agreement at all 20 primes** (totals `20.574204` vs `20.574204`). The mechanism is
> confirmed end-to-end: fibre inflation *is* the profile-weighted sum over colliding classes,
> and nothing else is present.

> **The gate holds with slack**: the smallest `Σ d_i²` over every agent at every prime is
> **9**, against a predicted floor of `p^{2/16} = 6.13 → 7`.

**The three branches, counted exactly** (196 agents over the 20 primes):

| branch | agents | share | measured MINIMUM weight | predicted floor at `S ≥ 7` |
|---|---|---|---|---|
| `c_0 = −1` (sign flip, `d_0 = −2`) | 70 | 35.7% | **7** | 4 |
| `c_0 = 0` (the note's branch) | 66 | 33.7% | **9** | 6 |
| `c_0 = +1` | 60 | 30.6% | **11** | 8 |

> **The three branches are near-equally populated, and their minimum weights are `7, 9, 11`
> — separated by exactly the 2 the `S`-formula predicts** (`S = wt+3, wt+1, wt−1`, so at a
> fixed `S` floor the weight floors differ by 2). The `c_0 = −1` branch reaches **two rungs
> lower** than the branch the verdict note assumed, and it carries a third of the agents —
> not a rare corner. That is the whole of the `15 → 13` correction, measured.

Measured agent-weight histogram over all 20 primes (odd weights, the only ones with `f > 0`):

| `t` | 7 | 9 | 11 | 13 | 15 |
|---|---|---|---|---|---|
| count | 8 | 44 | **103** | 38 | 3 |
| fraction | 0.041 | 0.225 | **0.526** | 0.194 | 0.015 |

### 2d A NEW LAW FALLS OUT: the typical weight is `e^γ · p^{2/φ}`, not the gate floor

Mean measured agent weight `= 10.837`; gate floor `p^{2/m} = 6.132`; ratio **`1.7671`**.

> **`e^γ = 1.78107` — agreement to 0.8%, with nothing fitted.**

The reason is the same AM–GM slack the gate throws away: the *geometric* mean of
`|σ_u(α)|²` is `e^{−γ}` times the arithmetic mean for a random-coefficient polynomial, so a
*typical* relation needs `wt ≈ e^γ · p^{2/φ}` while the gate only forbids
`wt < p^{2/φ}`. This is the corpus's banked random-polynomial Mahler constant
(`SINGLEROW.MULTIPLICITY.THEOREM`: geometric mean pinned at `e^{−γ/2}·2√t`) reappearing on
the weight axis.

**Consequently the right rescaling to the prize is by `p^{2/φ}`, not by `φ`.** At the prize
the floor is `15.914` and the typical weight is `e^γ × 15.914 = 28.34`.

### 2e THE CORRECTED BRACKET

Rescaling the measured `m = 16` weight spread by `p^{2/φ}` and recomputing:

> **Mean contribution per agent `= 2^{−22.06}` of `f_1`, so reaching `28.4×` needs
> `119,878,478 = 2^{26.84}` agents (`468,275` rotation orbits).**

| assumption | agents | orbits |
|---|---|---|
| all at the gate floor (wt 13) — a hard lower bound | `2^16.71` = 107,029 | 418 |
| the note's wt-15 assumption | `2^18.70` = 424,427 | 1,658 |
| **measured weight spread, rescaled by `p^{2/φ}`** | **`2^26.84` = 1.2×10⁸** | **4.7×10⁵** |
| all at the typical weight (wt 29) | `2^32.60` = 6.5×10⁹ | 2.5×10⁷ |

Note which end drives the answer: the mean contribution is dominated by the **lightest**
agents present (the 4% at rescaled weight 19 contribute `2^{−22.6}`, more than the 53% mode
at weight 29 contributes `2^{−26.9}`), so the count is governed by the **lower tail** of the
weight distribution and the gate is what truncates that tail.

> ### VERDICT (2): the DOUBLING ASSUMPTION IS DEAD and the note is right about that. The
> number is not 425,000 but a bracket `[10^5, 10^10]` with the measured-spread value at
> **≈1.2×10⁸ agents ≈ 4.7×10⁵ orbits**. The note's 425,000 sits near the bottom of the
> bracket — it is the "everything at the floor" scenario, and the floor itself is one rung
> lower than the note computed (13, not 15). The target moved out by 12–28 bits, not by
> exactly 18.7.

The self-defeat mechanism the note names survives intact and is now measured: the height
gate forces relations dense, dense relations land in high-weight classes, high-weight
classes have negligible multiplicity — and the measured inflation at 20 supercritical primes
is `1.0031×–1.0802×` with the maximum fibre sitting at the char-0 extremal syndrome at all
20.

---

## 3. (3) THE m = 32 MOMENT COMPARISON — **the sample cannot answer the question, and I can show exactly why**

Resumable census (`--m32`, state in `experiments/orbit_verdict_m32_state.json`), `λ = 64`
so the orbit rate is exactly 1 per prime, `p ≈ 2.895×10^13`, ~20 s and ~0.4–1.8 GB per
prime. **23 primes completed**, then frozen at its budget.

**What IS established, and it is the transferable part:**

> **`2m = 64` divides `X_p` at 23/23.** The orbit law — the one theorem in this thread —
> transports to the new `m`. Observed orbit counts `Z = X/64`: `0`×10, `1`×7, `2`×5, `6`×1;
> **mean exactly `1.00` against the predicted `λ/2m = 1.00`.** The Siegel/orbit mean is dead
> on at `m = 32`.

**What is NOT established.** Every moment beyond the first is dominated by a single prime:

| | k=1 | k=2 | k=3 | k=4 | k=5 |
|---|---|---|---|---|---|
| measured / model D, all 23 primes | 1.00 | 1.37 | 2.30 | 4.06 | **6.76** |
| share of the moment from the single `Z = 6` prime | 26.1% | 57.3% | 82.4% | 93.9% | **98.0%** |
| measured / model D, **jackknife** (that prime dropped) | 0.77 | 0.61 | 0.42 | 0.26 | **0.14** |

> **One prime out of 23 flips the sign of the entire conclusion.** With it, `m = 32` reads
> strongly super-Poisson and growing in `k`; without it, deeply sub-Poisson and deepening.
> It supplies 98% of the `k = 5` moment. **The `m = 32` sample cannot distinguish "stable",
> "drifts toward 1" and "deepens with `m`", and I will not pretend it can.**

Is the outlier itself meaningful? Under Poisson(1) orbits `P[Z ≥ 6] = 5.9×10⁻⁴`, so `0.014`
expected over 23 primes — a ~1-in-70 draw. Either chance or a genuine heavy tail at
`m = 32`, and 23 primes cannot tell which. **To settle it you need enough primes that no
single one supplies more than a few percent of the `k = 5` moment: roughly 500–1000 primes,
i.e. 3–7 hours of dedicated CPU at this `m`.** The census is resumable — `--m32 --batch N`
appends to the state file — so this is a matter of budget, not of method. A stated omission
with its price.

### 3b And the same audit applied to the m = 16 headline, which I should have run first

| | k=1 | k=2 | k=3 | k=4 | k=5 |
|---|---|---|---|---|---|
| measured / model D (2,563 primes) | 1.04 | **0.92** | **0.80** | 0.70 | 0.64 |
| share from the single largest prime | 0.32% | 1.15% | 3.43% | 8.30% | **16.34%** |
| share from the top ten primes | 2.3% | 6.1% | 14.1% | 27.0% | **43.5%** |

> **The sub-Poisson finding is solid at `k = 2` and `k = 3`** (no prime supplies more than
> 3.4%) **and progressively less so at `k = 4, 5`**, where the top ten primes carry 27% and
> 44% of the moment. The headline `0.64` at `k = 5` should be quoted with that concentration
> attached; `0.92` and `0.80` should not.

This is a correction to my own previous report, which quoted `0.64` without the caveat.

---

## 4. (4) THE RESIDUAL: Rogers-ideal **IS** model D, and it still misses by 8%–36%

**Rogers for a random lattice is the ± model, exactly.** Rogers (1955) gives, for the Siegel
transform of a symmetric set `S` of volume `L` in a random unimodular lattice,
`E[X] = L` and `E[X²] = L² + Σ_{(k,q) coprime} vol(S ∩ (q/k)S)`. For the indicator of a
symmetric **box** and primitive vectors, only `w = ±v` survives — `w = 2v` leaves the ternary
box unless `v = 0` — so

  `E[X²] = L² + 2L`, i.e. `E[X(X−1)] = L² + L` — **model B on the nose.**

**For an ideal lattice the proportional-vector orbit is the unit orbit.** `L_𝔭` is the prime
`𝔭 ⊂ Z[ζ_{2m}]` in the power basis; `ζ` preserves it and is an isometry, so the orbit of `v`
is `{ζ^j v : j = 0…2m−1}` — all in `L_𝔭`, all ternary, all distinct. The correction term has
`2m` summands instead of 2:

> **`E[X²] = L² + 2m·L`, i.e. `E[X(X−1)] = L² + (2m−1)L` — which is EXACTLY model D.**
> **Model D is not a new model: it is Rogers' second moment with the proportional-vector term
> corrected for the ideal structure. Nothing in it is fitted.**

**Does it land on 1.00 at `k = 2`? No — it lands at 0.92.**

| `k` | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| measured / Rogers-ideal | 1.04 | **0.92** | 0.80 | 0.70 | 0.64 |

And the deficit is **not** a normalisation artifact in the forgiving direction: the `k = 1`
ratio is `1.04`, i.e. `E[X]` sits 4% *above* Siegel, so renormalising the model to the
measured mean makes `k = 2` read `0.92/1.04² = 0.851` — **worse**.

> ### VERDICT (4): Rogers-corrected-for-the-ideal-lattice explains the ENTIRE super-Poisson
> excess (94.20 → 0.92 at `k = 5`… → 0.64) but does **not** close the model. There is a
> residual deficit of 8% at `k = 2` deepening to 36% at `k = 5`, in the SUB-Poisson
> direction. We do not have "the full statistical model with nothing fitted"; we have the
> right model and a measured 8%–36% gap.

**What the gap is, stated plainly.** Rogers averages over the *full* space of unimodular
lattices with Haar measure. `{L_𝔭}` is one lattice per prime — a thin Hecke family of
density zero in that space — so the deficit is precisely the thin-family discrepancy the
scanner named as open (no Rogers-type result exists for this family; Kelmer–Yu is the
nearest precedent). The measurement does not close the question; it **puts a number on it**,
and the number is favourable: at every `k` tested the thin family is *more repelling* than
the random ensemble.

---

## 5. What contradicts the verdict note

1. **The minimum agent weight is 13, not 15** (§2b). The verdict note applied the gate to
   ternary relations; the agents are quinary, and the `c_0 = −1` sign-flip branch — which its
   own refutation (a) discovered — reaches three weight rungs lower. Minimal count `2^16.71`,
   four times smaller than 425,000.
2. **425,000 is not the realistic number.** Under the measured weight spread the count is
   `2^26.84 ≈ 1.2×10⁸` (§2e), ~280× larger. The correct statement is a bracket, not a point.
3. **`f_1/f_15` is `2^13.9168`, not `2^13.86`** (§2a). Immaterial, recorded.
4. **"The full statistical model with nothing fitted" is not achieved** (§4). Rogers-ideal is
   the right model and it is 8%–36% off. The residual is real at `k = 2, 3`, and it is the
   thin-family gap.
5. **A correction to my OWN previous report** (§3b): the `k = 5` ratio `0.64` has 16% of its
   mass in one prime and 44% in ten. The sub-Poisson claim should be made at `k = 2, 3`
   (`0.92`, `0.80`, well-spread) and hedged at `k = 4, 5`. The verdict note's headline
   *"below one and decreasing in `k`"* is safe as far as `k = 3` and thinly supported beyond.

**Confirmed without qualification:** the tightened Parseval gate and its factor-2 removal
(§1), the weight gate `Σv² ≥ 16` at the prize, the death of the doubling assumption, the
self-defeat mechanism, and the identification of the clustering with the `2m` orbit.

---

## 6. Standing

**BIT-GAIN 0.0000.** No bound on `Λ_max`, no movement in `δ*`, no route minted. Everything
measured is at `m ≤ 32` and `p ≤ 10^{15}`; only the two theorems (the trace-form gate and the
`2m` orbit) are claimed to transfer.

**Owned.** The gate confirmed and shown attained; the inflation mechanism confirmed
end-to-end at 20/20 primes with exact agreement; the minimum-weight correction `15 → 13` with
its branch identified; the corrected falsifier bracket with the measured-spread value; the
new empirical law `typical weight = e^γ · p^{2/φ}` matching to 0.8% with nothing fitted; the
identification of model D as Rogers' own correction term for an ideal lattice; and a
quantified 8%–36% thin-family residual that Rogers does not supply.

**Not claimed.** The rescaling of the `m = 16` weight spread to the prize assumes the shape
of the distribution transports under `p^{2/φ}`; only its *mean* is verified to do so (0.8%),
and the bracket is stated because the tail is not. Nothing about `m` between 32 and 128.
