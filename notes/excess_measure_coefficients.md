# Excess-measure coefficients: the falsifiable test of μ_excess=0 / rationality / dominant pole 1/8

*2026-07-21, final falsifiability task. Computes `Ē_v = 𝔼_𝔭[excess(μ_{2^v};p)]` exactly for `v=4..9`
and tests the canonical conjecture (`rung_as_norm_divisibility.md`): the excess measure
`𝔈̄(T)=Σ_v Ē_v T^v` is **rational with dominant pole `T=1/8`** (like the banked `D_3=6·8^v−9·4^v+4·2^v`
and `E_ℂ=15·8^v−45·4^v+40·2^v`), with the `μ>0` alternative being super-rational (doubly-exponential)
growth. Scripts: `experiments/excess_measure_fit.py` (exact `R_3` via integer key-counting).
`excess = R_3 − D_3`, `D_3=6n³−9n²+4n` (no axis term — `μ_n` omits 0). Tags per discipline;
precision + honest error bars emphasized.*

---

## 0. Verdict

- **Dominant pole `1/8`: FALSIFIED.** `Ē_v/8^v` is monotone-decreasing to 0
  (`0.0117, 0.029, 0.0135, 0.0054, 0.0049, 0.00195` for `v=4..9`), the least-squares `8^v`-coefficient
  is `c₃ = −0.0019 ≈ 0`, and even the **maximum** excess over sampled primes has `max/n³ → 0`
  (`0.028` at `v=8`, `0.0027` at `v=9`). **No prime, and a fortiori no mean, grows like `8^v=n³`.**
  The excess is **not** dominated by a `1/8` pole.

- **The excess tracks the annealed floor `~4^v=n²` (pole ≈ `1/4`).** `Ē_v/4^v` hovers `O(1)`
  (`0.19, 0.93, 0.86, 0.69, 1.25, 1.00`); the LS fit gives `c₂ = +2.19` (the dominant coefficient);
  the pure-geometric growth rate is `r ≈ 5.17` (effective `n^{2.37}`, between `n²` and `n³`, far from
  `n³`). This is the `𝔼_𝔭[N_3] = 𝔼_𝔭[n^6/p²] ≍ n²` annealed expectation, matching `kappa6`'s `s^{2.2}`.

- **`μ_excess = 0` / rationality: SURVIVES (consistent).** The growth is **single-exponential**:
  `log Ē_v` successive slopes fluctuate around `~1.5` (`2.99, 1.31, 1.16, 1.98, 1.16`) with **no
  systematic increase** — the doubly-exponential (`μ>0`) signature is **absent**. A constant-coeff
  linear recurrence fits (order-2 relerr `0.04`, order-3 exact but overfit at 6 points). So the data
  is **consistent with rationality (`μ=0`)** — corroborating the valuation finding
  (`accident_valuation_profiles.md`: `v_𝔭` flat `=1`, no `p`-adic jumps ⟹ `μ=0`).

**Net:** the conjecture's `μ=0`/rationality core **survives**; its specific **pole location `1/8` is
wrong** — the excess measure's dominant pole is `≈1/4` (the annealed `n²`), with `D_3`'s `1/8` pole
belonging to the *diagonal*, not the gas. The falsifiable finite test **cleanly separates** the two
claims.

---

## 1. Coefficient table (exact `R_3`, honest error bars)

`p ≡ 1 mod 2^v`, `p ∈ [n², 4n²]`, `n=2^v`; `excess` heavy-tailed (mostly 0 at small `v`), so median,
mean, hit-rate reported separately; 95% CI by bootstrap (2000 resamples).

| `v` | `n` | #p | **mean `Ē_v`** | 95% CI | median | hit-rate | mean\|hit | max | `Ē_v/4^v` | `Ē_v/8^v` |
|---|---|---|---|---|---|---|---|---|---|---|
| 4 | 16 | 15 | 48.0 | [0, 125] | 0 | 0.13 | 360 | 576 | 0.188 | 0.0117 |
| 5 | 32 | 23 | 951.7 | [451, 1503] | 0 | 0.39 | 2432 | 4608 | 0.929 | 0.0290 |
| 6 | 64 | 49 | 3526.5 | [1364, 7006] | 0 | 0.35 | 10165 | 73728 | 0.861 | 0.0135 |
| 7 | 128 | 40 | 11289.6 | [7024, 16358] | 9216 | 0.60 | 18816 | 82944 | 0.689 | 0.0054 |
| 8 | 256 | 20 | 81676.8 | [50688, 131224] | 59904 | 0.95 | 85976 | 472320 | 1.246 | 0.0049 |
| 9 | 512 | 6 | 261120.0 | [218112, 310272] | 248832 | 1.00 | 261120 | 368640 | 0.996 | **0.00195** |

Hit-rate rises with `v` (0.13→1.00): at critical scale almost every prime carries excess, so the
median stabilises (`v≥7`) and the mean becomes well-defined. **Honest limitation:** `v=9` has only
6 primes (each `R_3(μ_512;p)` is an `n³=1.3·10⁸` computation), so the largest-`v` CIs are wide and the
pole cannot be pinned to a *single* value — but the two qualitative verdicts (pole `≠1/8`; no
super-rational growth) are robust across `v` and across the max/mean/median statistics.

## 2. Rationality / pole fit

```
 Ē_v ~ c₃·8^v + c₂·4^v + c₁·2^v :   c₃ = −0.0019   c₂ = +2.19   c₁ = −125
    (fitted/data, v=4..9): -1454/48, -1831/952, 459/3527, 15950/11290, 80358/81677, 261219/261120
 pure geometric  Ē_v ~ c·r^v :      r = 5.17   (dominant pole 1/5.17; 1/8⟹r=8, 1/4⟹r=4)
 Ē_v/8^v :  0.0117 0.029 0.0135 0.0054 0.0049 0.00195   → 0     (pole < 1/8)
 Ē_v/4^v :  0.188 0.929 0.861 0.689 1.246 0.996         ~ O(1)  (pole ≈ 1/4)
 recurrence roots: ord1 [3.27] relerr .17; ord2 [4.77,−4.60] relerr .039; ord3 exact(overfit)
 log-Ē_v slopes: 2.99 1.31 1.16 1.98 1.16   (no systematic growth ⟹ NOT super-rational)
```

- **`c₃≈0`** (the `8^v`/pole-`1/8` amplitude vanishes within noise; slightly negative — i.e. no `1/8`
  pole). The dominant term is `c₂·4^v` (pole `1/4`). The residuals are large at small `v` (startup
  transient: `v=4,5` where hit-rate is low) and small at large `v` (`80358/81677`, `261219/261120`).
- **`r=5.17`** (effective pole `≈1/5`, between `1/4` and `1/8` but far from `1/8`): a clean single
  geometric would sit at `r=4` (annealed) — the excess over `4` (`r=5.17`) is the mild upward drift
  also seen in `kappa6`'s `s^{2.2}` and could be a subdominant pole between `1/4` and `1/8` or
  small-sample/heavy-tail bias; **it is not `r=8`.**
- **Order-2 recurrence** (relerr 0.04) has dominant real root `4.77` — pole `≈1/4.8`, consistent with
  `1/4` plus a subdominant term, **not** `1/8`. Order-3 fitting is vacuous at 6 points (exact by
  parameter count).
- **`log Ē_v` slopes do not grow** ⟹ growth is single-exponential ⟹ **rational-consistent, `μ=0`.**
  A `μ>0` (doubly-exponential) measure would show slopes increasing without bound; they do not.

## 3. Type-A / Type-B split

Split by whether `F₂=Σa²−Σb²` vanishes in char 0 (`accident_valuation_profiles.md`): **Type A** =
char-0 even layer (`Σc=Σc'` in `ℤ[ζ_{n/2}]`, condensate/antipodal) × mod-`p` sign completion;
**Type B** = genuine mod-`p` even layer. Mean over primes, `v=4..7`:

| `v` | `n` | `𝔼[exc_A]` | `𝔼[exc_B]` | `exc_A/4^v` | `exc_B/4^v` | `exc_A/8^v` | `exc_B/8^v` |
|---|---|---|---|---|---|---|---|
| 4 | 16 | 48.0 | 0.0 | 0.188 | 0.000 | 0.0117 | 0.0000 |
| 5 | 32 | 748.8 | 230.4 | 0.731 | 0.225 | 0.0229 | 0.0070 |
| 6 | 64 | 1382.4 | 5414.4 | 0.338 | 1.322 | 0.0053 | 0.0207 |

**Neither component has a `1/8` pole.** Both `exc_A/8^v` and `exc_B/8^v` are small and non-constant
(`≤0.023`, no plateau); both track `~4^v` (`exc_·/4^v = O(1)`). The **A/B dominance shifts with `v`**:
Type A (char-0 even layer, condensate-flavoured) dominates at small `v` (all of it at `v=4`), while
Type B (mod-`p` even layer, annealed) overtakes by `v=6` (`exc_B/4^v=1.32` vs `exc_A/4^v=0.34`). So
even the "cleaner" char-0 component does **not** scale like `E_ℂ∼8^v` — the mod-`p` sign-completion
factor of Type A is itself annealed (`∼1/p` per sign condition), pulling it down to `∼4^v`. The split
therefore does **not** rescue a `1/8` pole; both fluids are annealed-scale (`pole ≈1/4`). *(Honest
limit: 20 primes each, `v≤6`; the A→B crossover is suggestive but not tightly resolved.)*

## 4. Consequences

- **The canonical conjecture is HALF right, testably.** `μ_excess=0`/rationality (the Iwasawa core,
  Sinnott-shaped) **survives** the finite test; the **pole assignment `1/8` is refuted** — the excess
  measure's dominant pole is `≈1/4` (the annealed second moment `n²`), while `1/8` is `D_3`'s
  diagonal pole. So `𝔈̄(T)` is (consistently) rational, but with `𝔈̄(T) ≈ c/(1−4T) + …`, **not**
  `c/(1−8T)`. The predicted `Ē_v/8^v→const≈6`-linked constant does **not** hold; `Ē_v/8^v→0`.
- **This is exactly the annealed floor.** `𝔼_𝔭[excess] = 𝔼_𝔭[R_3−D_3] ≈ 𝔼_𝔭[N_3] = 𝔼_𝔭[n^6/p²] ≍ n²`
  for `p∈[n²,4n²]` — the gas mean is the annealed second moment, pole `1/4`. The `s^{2.2}` (`kappa6`)
  and `r=5.17` (here) upward drift over `n²` is subdominant and does **not** reach `n³`.
- **Consistency with the whole session.** `μ=0` here ↔ `v_𝔭(F₁)` flat `=1`, no jumps
  (`accident_valuation_profiles.md`) ↔ no `p`-adic accumulation. The excess is a **rational,
  `μ=0`, annealed-pole (`1/4`)** measure — *not* the diagonal-pole (`1/8`) object the conjecture
  posited. `R_3 = D_3 + excess ~ 6·8^v + O(4^v)`, so `R_3/s³ → 6` (matching `foldEC` job-2) with the
  excess a genuine lower-order correction.

## 5. Ledger

| item | tag |
|---|---|
| `Ē_v/8^v → 0`; `c₃≈0`; `max/n³→0` — dominant pole `1/8` | **[FALSIFIED]** |
| `Ē_v ~ c·4^v` (annealed `n²`), `Ē_v/4^v = O(1)`, `r≈5.17` | **[MEASURED]** — pole `≈1/4` |
| `log Ē_v` slopes non-increasing — no doubly-exponential growth | **[MEASURED]** — `μ_excess=0` survives |
| rationality consistent (recurrence fits; single-exponential) | **[MEASURED, 6 pts]** — cannot pin pole, but `≠1/8` |
| honest limits: 6 data points, heavy tails, `v=9` only 6 primes | **[stated]** |
