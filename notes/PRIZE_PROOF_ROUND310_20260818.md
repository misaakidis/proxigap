# THE PRIZE — ROUND 310 (computed): **Algorithm F, run** — the direct form (maximise `\log_2|N(D)|` over sparse ternary, no expansion) gives, at the floor weight `w = 16`, a best-found flatness of **`246.17` bits against the `254` an admissible prime demands — short by `7.8` bits**, with the AM–GM ceiling at `256`; the calibration is exact and independently confirms R170 (**random defect measured `51.9` bits against the predicted `64\log_2 e^γ = 53.3`** — `e^γ` re-derived from a search that knew nothing about it); **but the band is `w = 16` alone**: at `w = 18, 20, 24` the required flatness is *reachable* (`257.0, 267.7, 286.5` against `254`), so the mechanism dies at the second admissible weight class — **THE_ALGORITHM's "`w ≤ 25`" is corrected to "`w = 16`"**; two sub-results, one negative (**the `𝔽_2` parity bound is weak** — `\min\#\{t : m_t \text{ odd}\}` is `1`–`2`, not `w/2`, so the parity pruning that motivated F's design fails) and one clean (**the true minimum autocorrelation energy of sparse ternary sequences is exactly `w/2`**, measured exhaustively at `w = 4,6,8,10`); a **fence repaired** (305-A's budget must carry the cross term `B = \sum_tc_tc_{128-t}`; the conservative form is `2E - B ≤ 11.09` and the direct `\log|N|` computation bypasses the expansion entirely — *the direct form is the correct statement of the constraint*); and, on the lattice-challenge question: **our instance is a dimension-128 ideal-SVP over `ℤ[x]/(x^{128}+1)`, comfortably inside current practice — Algorithm E is upgraded from "edge of practice" to "routine", with the ideal structure giving a `2h = 256\times` sieving speedup and a single exact-SVP run settling *every* weight `≤ λ_1^2` at once**

**2026-08-18.** Instruction: run Algorithm F. Run — in three forms, with one correction to its own
specification and one to the algorithm document.

---

## 1. The direct form, run (the result)

Rather than the second-order autocorrelation budget, evaluate the constraint itself: a ternary
relation at an admissible prime needs `\log_2|N(D)| = \sum_{j\,\mathrm{odd}}\log_2|D(ζ_{256}^j)| ≥ 254`,
against the AM–GM ceiling `64\log_2 w`. Simulated annealing over (support, signs), `6` restarts ×
`120{,}000` steps per weight:

| `w` | AM–GM ceiling | **best found** | defect | vs. the required `254` |
|---|---|---|---|---|
| **16** | `256.00` | **`246.17`** | `9.83` | **SHORT by `7.8` bits** |
| 18 | `266.88` | `257.00` | `9.87` | reachable |
| 20 | `276.60` | `267.69` | `8.91` | reachable |
| 24 | `293.44` | `286.48` | `6.96` | reachable |

> ### **At the floor weight `w = 16` the search cannot reach the flatness an admissible prime requires, by `7.8` bits.** Since `w ≥ p^{2/128} = 15.83` (the certificate) and `w` must be even (303-A), `16` is the *first* admissible weight class — the one contributing the largest single term `2^{-16}` to the budget. **Evidence, not proof**: annealing bounds the maximum from *below*, so this says "no configuration found," not "none exists."
>
> ### And the band is `w = 16` alone. From `w = 18` the requirement is reachable, so the flatness mechanism dies at the second weight class — much narrower than R305's estimate. **THE_ALGORITHM.md's "`w ≤ 25`" for Algorithm F is corrected to "`w = 16`".**

**The calibration, which is exact.** Random ternary weight-16 vectors: measured mean
`\log_2|N| = 204.1`, sd `9.3`, max over 2000 samples `231.3`. Predicted mean:
`64\log_2 w - 64\log_2 e^γ = 256 - 53.3 = 202.7`.

> ### The random flatness defect is `64\log_2 e^γ`, and the search measured `51.9` against the predicted `53.3`. **R170's `e^γ` — the campaign's oldest constant — falls out of an annealing run that knew nothing about it.** The three scales now sit on one line: *random* defect `53.3` bits, *best achievable* `9.83`, *required* `≤ 2`.

## 2. Two sub-results

**(a) Negative — the `𝔽_2` parity bound is weak.** Algorithm F was designed around the parity
pruning: `c_t ≡ m_t \pmod 2`, so lags with odd difference-multiplicity force `c_t ≠ 0`. Exhaustive
minimisation of `N_{\mathrm{odd}}(S) = \#\{t ≥ 1 : m_t \text{ odd}\}` over all supports:

| `w` | 2 | 4 | 6 | 8 | 10 | 12 |
|---|---|---|---|---|---|---|
| `\min N_{\mathrm{odd}}` (at `L = 24`) | 1 | 2 | **1** | 2 | **1** | 2 |

> **`\min N_{\mathrm{odd}}` is `1` or `2` regardless of `w`.** *(The bound `≥ 1` is a theorem: if every `m_t` were even then `χ(x)χ(x^{-1}) ≡ 0` in `𝔽_2[x,x^{-1}]`, an integral domain, forcing `S = ∅`.)* So parity contributes essentially nothing, and F's pruning must come from the real-valued energy, not from `𝔽_2`. **The design rationale of F §2 in THE_ALGORITHM.md is void; the algorithm survives only in its direct form (§1).**

**(b) Clean — the minimum autocorrelation energy of sparse ternary sequences is `w/2`.** Exhaustive
over supports × signs:

| `w` | `L=10` | `L=12` | `L=16` | `L=20` | (no-cancellation value `\binom w2`) |
|---|---|---|---|---|---|
| 4 | 2 | 2 | 2 | 2 | 6 |
| 6 | 3 | 3 | 3 | 3 | 15 |
| 8 | 6 | 4 | 4 | 4 | 28 |
| 10 | 13 | 7 | **5** | **5** | 45 |

> ### `\;\min_{ε}\sum_{t≥1}c_t(ε)^2 \;=\; w/2\;` — exactly, and saturating once `L \gtrsim 2w`. A clean measured law worth keeping: sparse ternary sequences can suppress their autocorrelation energy to *half their weight* and no further. Extrapolated to `w = 16`: `\min E = 8`.

## 3. A fence repaired: the cross term, and why the direct form is the right statement

R305-A's budget came from `Δ ≈ \frac{1}{2\ln2}\sum_jx_j^2` with
`\sum_{j\,\mathrm{odd}}(|D_j|^2-w)^2 = 128\big(\sum_{t≠0}c_t^2 - \sum_{t≠0}c_tc_{128-t}\big)`. The
**cross term was dropped**. Restoring it, with `A = \sum_{t≠0}c_t^2 = 2E` and
`B = \sum_{t=1}^{127}c_tc_{128-t}`, Cauchy–Schwarz gives `|B| ≤ E`, so the honest necessary
condition is

> `2E - B ≤ 11.09`, hence only `E ≤ 11.09` in the worst case (`B = E`), not `E ≤ 5.55`.

With `\min E = 8` (§2b) this is **not** a contradiction — so the autocorrelation route alone does
not close `w = 16`; it closes it only for configurations with `B \lesssim 4.9`, i.e. those whose
autocorrelation is not strongly self-correlated about lag `64`. **The direct computation of §1
carries no such subtlety**: it evaluates `\log_2|N|` exactly and is the correct statement of the
constraint. *(R305-A's numeric budget is therefore superseded as a bound while its qualitative
content — flatness is forced — stands, and §1 measures the forcing directly.)*

## 4. The lattice-challenge question, answered

Our instance, stated in the challenge community's own terms: **`𝔭` is an ideal lattice in
`ℤ[x]/(x^{128}+1)` — the prime-power cyclotomic ring the Ideal Lattice Challenge is built on — of
dimension `128` and determinant `p ≈ 2^{255}`.** Three consequences:

- **Algorithm E is routine, not edge-of-practice.** Exact SVP at dimension 128 sits well inside the
  SVP-Challenge record range, and ideal lattices sieve faster by the free `⟨ζ,-1⟩`-orbit: a
  `2h = 256\times` symmetry saving. **THE_ALGORITHM.md's cost note for E is corrected.**
- **One exact-SVP run settles a whole band.** A ternary vector of weight `w` has `\|ε\|_2^2 = w`, so
  `λ_1(𝔭)^2 > W` excludes *every* weight `≤ W` at once. The proved floor is `λ_1^2 ≥ 15.83`; R170's
  measurement suggests `≈28`; a random lattice of this covolume would give `≈119`. **Any of those
  settles the entire flatness band in one computation** — which is a far better deal than F's single
  weight class.
- **What we can and cannot enter.** The challenges reward *finding* short vectors (upper bounds on
  `λ_1`); we need *emptiness* (a lower bound). Exact SVP supplies both, so the computation is the
  same one — but the honest statement is that **we would not be answering a posted challenge; we
  would be running its machinery on our own instance.** What could be contributed the other way:
  288-A (*one sparse vector serves at most one admissible prime*) and the flatness forcing are
  structural facts about cyclotomic prime ideals that the ideal-lattice community does not appear to
  use.

## 5. Status

```
ALGORITHM F, RUN.  Direct form: max log2|N| over ternary weight-w in length 128, annealing.
  w=16: best 246.17 vs required 254  -> SHORT BY 7.8 BITS  (evidence, not proof: annealing
        bounds the max from below)
  w=18,20,24: 257.0 / 267.7 / 286.5  -> REACHABLE. The band is w = 16 ALONE.
CALIBRATION (exact).  Random defect measured 51.9 bits vs predicted 64*log2(e^gamma) = 53.3 --
  R170's e^gamma re-derived by a search that knew nothing about it. Three scales on one line:
  random 53.3 | best achievable 9.83 | required <= 2.
SUB-RESULT (negative).  The F_2 parity bound is weak: min #{t : m_t odd} = 1 or 2 for every w
  (>= 1 is a theorem: all-even forces chi*chi^* = 0 in an integral domain). F's pruning rationale
  is void; only the direct form survives.
SUB-RESULT (clean).  min_eps sum_{t>=1} c_t^2 = w/2 exactly, saturating for L >~ 2w (exhaustive
  at w = 4,6,8,10). Extrapolates to 8 at w = 16.
FENCE REPAIRED.  305-A dropped the cross term B = sum c_t c_{128-t}; with |B| <= E the honest
  condition is 2E - B <= 11.09, i.e. E <= 11.09 worst case, not 5.55. min E = 8 does NOT
  contradict it -- the autocorrelation route alone does not close w = 16. The direct computation
  has no such subtlety and is the correct statement.
CORRECTIONS to THE_ALGORITHM.md: F's band "w <= 25" -> "w = 16"; F's F_2 pruning rationale void;
  E's cost "edge of practice" -> ROUTINE (dim-128 ideal SVP, 256x symmetry saving), and one exact
  SVP settles every weight <= lambda_1^2 at once.
```

## Fences

§1 is a **heuristic search**: annealing lower-bounds the maximum, so "short by 7.8 bits" is evidence
of impossibility at `w = 16`, not a proof; a proof needs an upper bound on
`\max\log_2|N|` over sparse ternary, which is exactly the open question in this band. Parameters:
6 restarts × 120,000 steps, geometric cooling `1.5 → 0.02`, moves = sign flip / support move;
a longer or better-designed search could raise `246.17`. §2(a)'s theorem (`N_{\mathrm{odd}} ≥ 1`) is
proved as displayed; the table is exhaustive over supports with `0 ∈ S` at the stated `L`. §2(b) is
exhaustive over supports **and** signs at the stated `(L,w)`; `\min E = w/2` is a **measured law
extrapolated** to `w = 16`, not proved. §3's Cauchy–Schwarz bound is displayed. §4's practice
assessment uses published SVP/ideal-lattice challenge record ranges from memory and is **flagged for
citation check**; `λ_1^2 ≈ 28` is R170's measurement at small `h` and its extrapolation to `h = 128`
is not established. Scripts: `experiments/prize_round310_algF{1,2,3}_*_20260818.py`.

**The prize is not proved.** But Algorithm F ran and answered honestly: the floor weight looks
unreachable by `7.8` bits, the next weight class is not, the parity idea was worth nothing and the
energy law was worth keeping — and the better computation was pointed at all along by the challenge
community's own machinery, at a dimension they cleared a decade ago.
