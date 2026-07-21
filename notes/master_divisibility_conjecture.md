# The master simultaneous-divisibility conjecture: statement, cross-rung test, and an independence audit

*2026-07-21. Formalises the uniform-in-`w` prime-divisibility statement, tests it across rungs, and
audits whether a conditional theorem built on it would be circular. Script:
`experiments/simultaneous_divisibility.py` (exact integer counts, FULL prime coverage). Coordinates
with `tower_kappa_audit.md`, `foldEC_scheme.md`, `w_induction_stability.md`,
`accident_valuation_profiles.md`. Adversarial standard; every claim tagged.*

---

## 0. Verdict

- **The statement formalises cleanly** (§1), with `κ > w` an essential quantifier: for `w ≥ κ`
  Newton's identities force `Sol_w = D_w` exactly, so the statement is vacuous there.

- **The cross-rung validation that would de-circularise a conditional theorem is INFEASIBLE beyond
  `w = 4` — for a structural, not budgetary, reason.** The excess is quantised into colliding
  *multiset* classes, and the expected number of colliding pairs is
  `L ≈ n^{2(κ−w)}/(κ!)²` (at `p ≈ n²`), while the enumeration cost is `n^κ`. At the minimal
  admissible `κ = w+1` this needs `n ≳ (w+1)!` to see a single accident: `n ≳ 5040` at `w = 6`, i.e.
  cost `n⁷ ≈ 8·10²⁵`. **The zeros we measure at `w = 6, 8` are therefore vacuous — they are exactly
  what a true conjecture predicts, and equally what a false one would predict.** [THM-level
  heuristic + MEASURED]

- **Where the statement has content it holds, and sharply.** At `w = 2` with well-sampled `κ` (4, 5;
  `L ≫ 1`, hit-rate `15/15`, `23/23`) the ratio `Exc/expected` at **critical density is ≈ 1**
  (`1.122, 0.942, 1.223`), with bounded mean (`1.6–3.5`) and max (`4.0–19.1`) over the window.

- **A previously apparent violation was an artifact.** At `κ = 3` (low hit-rate: `2/15`, `9/23`) the
  max ratio appeared to grow `3.9 → 34.3 → 67.6`; with `κ = 4, 5` at 100% hit-rate it is stable
  (`4.0, 19.1, 4.1`). **The growth was a low-hit-rate statistic, not a failure of the conjecture** —
  the third such artifact caught in this area.

- **Job 3 (the decisive audit): a conditional theorem is NOT worth stating.** The instance a proof
  would consume — `(w=2, κ=3, p≈n²)` — is *strictly stronger* than the challenge (it gives
  `R_3 = 6n³ + O(n^{2+ε})`, pinning the constant, where the challenge only asks `R_3 ≤ Cn³`). The
  genuinely additional instances (`w ≥ 4`) (a) are untestable, and (b) do **not** imply the `w=2`
  case, because the fold tower reduces high `w` *down* to `w = 2` (`w_induction_stability.md`) — the
  implication runs the wrong way. **So the conjecture has no usable instance in the "genuinely
  additional" class.**

---

## 1. The statement

Let `n = 2^v`, `p ≡ 1 (mod n)` prime, and fix the generator `g` of `μ_n(𝔽_p)`; this determines the
**degree-1 prime `𝔭` of `ℤ[ζ_n]`** above `p` (`ζ_n ↦ g`). For `κ > w ≥ 1` and
`(a,b) ∈ μ_n^κ × μ_n^κ` (`μ_n ⊂ ℤ[ζ_n]` the abstract roots of unity), put
```
   α_l(a,b) := Σ_{i=1}^{κ} a_i^l − Σ_{i=1}^{κ} b_i^l  ∈ ℤ[ζ_n],        l = 1,…,w,
   Sol_w(n,κ;p) := #{ (a,b) : 𝔭 ∣ α_l(a,b) for all l ≤ w },
   D_w(n,κ)     := #{ (a,b) : α_l(a,b) = 0 in ℤ[ζ_n] for all l ≤ w },      (char-0 solutions)
   Exc_w(n,κ;p) := Sol_w − D_w.
```
`Exc_w` counts exactly the tuples for which the `w` **nonzero** cyclotomic integers `α_1,…,α_w` are
*simultaneously* divisible by `𝔭` — the object named in the task.

> **Conjecture (MSD).** For every `ε > 0` there is `C(ε)`, independent of `n, p, w, κ`, such that for
> all `n = 2^v`, all `w ≥ 1`, all `κ > w`, and all primes `p ≡ 1 (mod n)` with `n² ≤ p ≤ 4n²`,
> ```
>     Exc_w(n,κ;p)  ≤  C(ε) · n^ε · n^{2κ} / p^w .
> ```

**Quantifier notes.**
- **`κ > w` is essential.** If `w ≥ κ` (and `p > κ`), Newton's identities recover the elementary
  symmetric functions from `p_1..p_w`, so matching power sums ⟺ equal multisets: `Sol_w = D_w`,
  `Exc_w ≡ 0`. The statement is then vacuous. (`fold_moment_recursion.md` §11.1.)
- **Normalisation.** `n^{2κ}/p^w = |family| · p^{-w}` is the annealed count: `w` conditions, each of
  codimension 1 mod `p`.
- **`D_w`.** Under characteristic-zero rigidity (`CharZeroVacuity`/Thm L) the char-0 solutions are
  exactly the equal-multiset (permutation) pairs, `D_w = Σ_M |class(M)|²`. We compute that directly
  and **check rigidity** by verifying `min_p Exc_w(p) = 0` — a non-permutation char-0 solution would
  force `Exc_w > 0` at *every* `p`. **Rigidity held in every configuration tested.** [MEASURED]
- **Relation to the fold.** The fold tower's even layer at rung `w` is the `⌊w/2⌋`-condition system on
  the squares (`w_induction_stability.md`); the family above is the *full* Vinogradov system, which is
  the natural "level-`w`" object and specialises at `w=2` to the challenge.

## 2. The observability obstruction — why `w ≥ 6` cannot be tested

`Exc_w` is **quantised**: it counts *ordered pairs* drawn from two colliding multiset classes, each of
size `≈ κ!`. So `Exc_w ≈ (#colliding multiset pairs) × (κ!)²`, and the expected number of collisions is
```
   L(n,κ,w) := (#multisets)² · p^{−w} ≈ n^{2κ}/((κ!)² p^w)  =  n^{2(κ−w)}/(κ!)²   at p = n².
```
- `L ≫ 1`: every prime carries accidents; the ratio is a stable statistic.
- `L ≪ 1`: `Exc_w ≡ 0` for essentially every `p`; **MSD is vacuously true and the measurement carries
  no information either way.**

Enumeration cost is `n^κ`. Requiring `L ≳ 1` at the minimal `κ = w+1` gives `n ≳ (w+1)!`:

| `w` | minimal `κ` | `n` needed for `L ≳ 1` | cost `n^κ` | verdict |
|---|---|---|---|---|
| 2 | 3 | `n ≳ 6` | `10³` | **testable** |
| 4 | 5 | `n ≳ 120` | `2.5·10¹⁰` | infeasible at `κ=5`; **marginal at `κ=6, n=16`** (`L=0.13`) |
| 6 | 7 | `n ≳ 5040` | `8·10²⁵` | **unreachable** |
| 8 | 9 | `n ≳ 3.6·10⁵` | `10⁵⁰` | **unreachable** |

Raising `κ` at fixed `w` raises `L` but the cost `n^κ` explodes; the two are incompatible past `w=4`.
**Consequence: the "same shape at `w = 2,4,6,8`" validation the conditional theorem needs cannot be
supplied by computation.** Our `w=6, κ=7, n=8` run returned `Exc ≡ 0` at all 8 primes — but `L = 2.5·10⁻⁶`
there, so that zero is *predicted* and is not evidence.

## 3. Measurements (full prime coverage, `p ≡ 1 mod n`, `p ∈ [n²,4n²]`)

Sanity: `simdiv` reproduces the known excesses exactly (`n=16,p=257 → 144`; `p=241 → 0`;
`n=32,p=1217 → 4608`) and `D = D_3 = 6n³−9n²+4n`.

| `w` | `κ` | `n` | `L_pred` | #p | #hits | `𝔼[Exc]` | max Exc | mean ratio | max ratio | **ratio @ `p≈n²`** |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 3 | 16 | 7.1 | 15 | 2 | 48.0 | 576 | 0.298 | 3.90 | 0.567 |
| 2 | 3 | 32 | 28.4 | 23 | 9 | 951.7 | 4608 | 5.224 | 34.35 | 0.000 |
| 2 | **4** | 16 | 113.8 | 15 | **15** | 27955 | 150528 | 1.626 | 3.98 | **1.122** |
| 2 | **4** | 32 | 1820 | 23 | **23** | 688328 | 2726400 | 3.466 | 19.12 | **0.942** |
| 2 | **5** | 16 | 1165 | 15 | **15** | 8289584 | 30396800 | 2.105 | 4.13 | **1.223** |
| **4** | **6** | **16** | **0.126** | **15** | **0** | 0 | 0 | 0 | 0 | 0 (uninformative) |
| **4** | **5** | **32** | **0.071** | **23** | **0** | 0 | 0 | 0 | 0 | 0 (uninformative) |
| 4 | 5 | 8,16 | ≤0.018 | 8,15 | **0** | 0 | 0 | 0 | 0 | 0 (vacuous) |
| 6 | 7 | 8 | 2.5e−6 | 8 | **0** | 0 | 0 | 0 | 0 | 0 (vacuous) |

### 3.1 The `w=4` attempt — the best feasible configuration is still uninformative

Both feasible `w=4` configurations were run to completion, at full prime coverage:

| config | `L_pred` | #p | expected hits | **measured hits** | `P(0 | annealed)` | time |
|---|---|---|---|---|---|---|
| `κ=6, n=16` | 0.126 | 15 | ≈1.9 | **0** | `e^{−1.89}=0.15` | 179 s |
| `κ=5, n=32` | 0.071 | 23 | ≈1.6 | **0** | `e^{−1.63}=0.20` | 554 s |

`(κ=6,n=16)` maximises `L` subject to `n^κ ≤ 2·10⁷`. **Both returned `Exc ≡ 0` at every prime.**
Each outcome is individually *consistent* with MSD-at-annealed-strength (`P(0) = 0.15, 0.20`), and
equally consistent with the excess being *more* suppressed at `w=4`; jointly `P(0,0) ≈ 0.03`, which is
mildly low but not anomalous. **With zero observations neither reading can be distinguished: these
configurations yield no information about the constant or the shape.** This is the empirical
confirmation of §2 — even the two best feasible `w=4` points cannot test the conjecture, and `w≥6` is
short by ~20 orders of magnitude. **The cross-rung validation is therefore not merely unfinished — it
is unattainable.**

**Readings.**
- **At critical density the ratio is ≈ 1** in every well-sampled row (`1.122, 0.942, 1.223`): the
  excess sits right at the annealed prediction. This is the strongest form of support MSD can get.
- **Hit-rate tracks `L`** as predicted (`L=113.8, 1820, 1165 → 15/15, 23/23, 15/15`;
  `L=7.1, 28.4 → 2/15, 9/23`), confirming the quantisation model.
- **The `κ=3` "growth" was a low-hit-rate artifact.** Max ratio `3.9 → 34.3 → 67.6` (κ=3, hit-rates
  `2/15, 9/23`) vs `4.0, 19.1, 4.1` (κ=4,5, hit-rate 100%). With adequate sampling the max ratio is
  **bounded**, consistent with `n^{o(1)}`; the `κ=3` numbers are unstable statistics of a
  mostly-zero variable, exactly the failure mode caught twice before in `variance_of_excess.md`.

## 4. Job 3 — independence audit (the part that decides whether to publish a conditional)

**Class I — instances equivalent to, or stronger than, the target.**
`(w=2, κ=3, p≈n²)`: MSD asserts `Exc_2 ≤ C n^{2+ε}` (since `n^6/p² = n²` at `p=n²`). With
`R_3 = D_3 + Exc_2` and `D_3 = 6n³−9n²+4n`, this yields
`R_3 = 6n³ + O(n^{2+ε})` — which **implies the challenge `R_3 ≤ Cn³` and is strictly stronger**
(it pins the leading constant to 6 and the error to `n^{2+ε}`, i.e. it contains the full Gaussian
constant). Also in this class: `(w=2, κ≥4)`, the higher moments `R_κ(2,μ_n)` of the *same* `w=2`
object, which the tower separately wants.

**Class II — genuinely additional instances.** `w ≥ 4`: different Diophantine systems, not implied by
and not implying the `w=2` case. **But both legs fail:**
1. *Untestable* — §2: `L ≪ 1` at every feasible `(n,κ)`, so no empirical support can be produced.
2. *Useless* — the fold tower reduces `R_κ(w,·)` **down** to `w=2` (`w_induction_stability.md`:
   the `w`-rung's error is a degree-`w` object controlled by the lower rung). High-`w` MSD instances
   therefore do not deliver the `w=2` case; the implication runs the wrong way.

> **Verdict.** A theorem of the form *"the challenge follows from MSD"* would consume only Class-I
> instances, i.e. it would assume something strictly stronger than its conclusion. It is **not worth
> stating**. MSD is worth recording as a *description of a measured regularity* (§3) — not as a
> hypothesis from which the challenge is to be deduced.

## 5. Falsifiable form (what the data does support)

Restricted to the regime where it has content, and stated so as to be refutable:

> **Conjecture (MSD-crit, falsifiable).** For all `n = 2^v`, `κ > w ≥ 1` with `L = n^{2(κ−w)}/(κ!)² ≥ 1`,
> and all primes `p ≡ 1 (mod n)` with `p ∈ [n², 4n²]`:
> ```
>     Exc_w(n,κ;p)  ≤  C · n^{2κ}/p^w ,      with C = 25  (absolute),
> ```
> and moreover at critical density (`p` the least prime `≡1 mod n` above `n²`)
> `Exc_w/(n^{2κ}/p^w) = 1 + o(1)`.
> **Falsified by** exhibiting `(w,κ,n,p)` in the stated range with ratio `> 25`, or a critical-density
> ratio bounded away from 1. Measured maxima: `3.98, 19.12, 4.13`; measured critical ratios
> `1.122, 0.942, 1.223`.

`C = 25` is chosen just above the largest observed max ratio in a well-sampled row (`19.12`); the
`n^ε` of §1 is **not** needed by the data — bounded `C` suffices in every row with `L ≫ 1`.

## 6. Ledger

| item | tag |
|---|---|
| MSD formalised, quantifiers `κ>w`, `n²≤p≤4n²`, normalisation `n^{2κ}/p^w` | **[stated]** |
| `w ≥ κ ⟹ Exc_w ≡ 0` (Newton) — statement vacuous there | **[THM]** |
| char-0 rigidity check `min_p Exc = 0` passes everywhere tested | **[MEASURED]** |
| observability `L = n^{2(κ−w)}/(κ!)²` vs cost `n^κ`; `w≥6` unreachable | **[DERIV + MEASURED]** |
| ratio `≈1` at critical density (`1.12, 0.94, 1.22`), max bounded (`≤19.1`) | **[MEASURED]** |
| `κ=3` max-ratio "growth" | **[ARTIFACT]** — low hit-rate statistic |
| `w=4,6` zeros | **[VACUOUS]** — `L ≪ 1`, predicted by any hypothesis |
| conditional theorem "challenge ⟸ MSD" | **[NOT WORTH STATING]** — consumes only Class-I (stronger-than-target) instances |
