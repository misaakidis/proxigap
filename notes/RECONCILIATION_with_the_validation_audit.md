# Reconciliation with the parallel chain-validation audit — six corrections to my session, and what survives

*2026-07-26. The parallel agent's `corpus/VALIDATION.md`, `notes/interval_vs_mu_ladder_run.md` and
the `q·2^v` ladder run land several hits on this session's notes. **All six are accepted.** This note
records them in one place, marks the affected files, and states plainly what of the session's output
survives. Written after reading their commits `9536155`, `534b4e3`, `d01a7b7`, `6ce5580`, `56a19cd`.*

---

## 1. Accepted corrections

### C-1. `M7` is **not** a free win — the corpus already had a better exponent `[ACCEPTED]`

`M7_banked_and_the_2adic_closed_form.md` bills `Exc ⩽ 512·n^{11/3}` as beating the published
`n^{35/9}` and calls it unbanked. But `RESULTS.md:395` carries

```text
     R₃ = 6s³ + O(s^{18/5})        [THM modulo referee-level constant-checking]
     "better exponent than Corvaja–Zannier (18/5 = 3.6 < 11/3 ≈ 3.667)"
```

with `notes/s185_theorem_closures.md`, `vs_ladder_adaptation.md`, `two_condition_stepanov.md` behind
it — and `RESULTS.md` itself flags the omission as a known staleness gap (Inconsistencies §Z6). **I
walked into a documented staleness trap.**

> **What survives of M7:** an explicit-constant derivation (`512`, via VM Theorem 2 on the
> bidegree-`(2,2)` conic) and the closure of its one hypothesis gap by measurement (`e₂ = 0` carries
> `48/0/0` triples). That is a clean, self-contained `11/3` with constants — useful, not a record.
>
> **And the exponent gap is `n^{3/5}`, not `n^{2/3}`.**

### C-2. "Eight independent routes all stop at `O(n⁴)`" is **false** `[ACCEPTED]`

Two go provably below: `n^{11/3}` (Corvaja–Zannier) and `n^{18/5}` (VS-ladder). So the headline of
`THE_OBJECT_AND_THE_GAP.md` §3 — "nine structurally independent routes, one stopping point… the
strongest structural fact in the corpus" — does not survive being checked against the corpus's own
banked record. I had self-corrected half of this in `what_is_not_blocked.md` §0 (`11/3`); the `18/5`
half I missed.

### C-3. Form 8 (`Conj:SA ⟺ H(e₃|e₁,e₂) = O(1)`) is **disproved** `[ACCEPTED — I verified it]`

Forward holds (Jensen: `H ⩽ log(1 + Exc/36M)`). The converse fails: take `k = M/(H₀ log₂ H₀)` fibres
of size `H₀`. Then `H = Σ(h/M)log₂h = 1` bit exactly while
`Exc/n³ ≈ 6H₀/log₂H₀ → ∞`. **Checked independently: with a fraction `ε = 1/log h` of multisets in
fibres of size `h`, `H = ε log h = O(1)` and `Exc ≈ εn³h = n³h/log h → ∞`.** The claim in
`compressor_reading_truncation_is_almost_free.md` §2 should read `⟹`, not `⟺`.

`core_object.md:166–196` had the correct taxonomy — at most five of my "eight equivalent forms" are
exact, and they collapse to three distinct statements. **My synthesis regressed a distinction the
corpus had deliberately made.**

### C-4. "`h_max ⩽ 2` is probably FALSE" is **unsupported** `[ACCEPTED]`

Three separate faults, all mine:

1. **Misattributed calibration.** `hmax_is_probably_3…` §1 says the `k`-fold rate model is
   "calibrated at `k=2` to 6 %". The 6 % is the **`κ` lifting rate** from
   `fold_descent_identity…` §3 — a different quantity. The `k`-fold model was never calibrated.
2. **Internal contradiction across two commits.** `THE_OBJECT_AND_THE_GAP.md` §5 uses the model to
   argue the `n = 88` mechanism is *excluded* at `n = 2^v`; the next note uses the same model to
   argue `h_max ⩽ 2` is *false*. Both cannot be read off one model, and I noticed neither.
3. **The evidence cuts the other way.** Conditional on the observed pair counts,
   `E[triples] ≈ 0.263` at the hottest prime and `≈ 0.04` at `n = 512`. **What is supported is "the
   census is uninformative", not "the statement is false".**

`[AND]` it silently invalidated a live gate — Lemma M∘ ⟹ H_dist ⟹ `h_max ⩽ 2` — without saying so.

### C-5. The `h_max` programme targets the wrong object `[ACCEPTED — and this is the deepest one]`

Their ladder run settles it. At `3 │ n`, `h_max = n/3` exactly (`4, 8, 16, 32, 64` at
`n = 12…192`) — **and Conj:SA still holds**, window sums `4.000, 3.938, 4.287, 4.087, 3.587`,
bounded across five scales. The whole `3│n` anomaly is one closed-form class: the `μ_3` orbit at
`(0,0)` contributes `Exc(0,0) = 4n² − 12n` **exactly**, which is `O(n²)`.

> **So `h_max` and `Exc` come apart.** `h_max ⩽ K ⟹ Exc ⩽ 6(K−1)n³` is a *correct but vacuous*
> implication once `K` grows: at `n = 192`, `K = 64` gives `Exc ⩽ 2n⁴` while the truth is `⩽ 0.16n³`.
> **Anyone tracking `h_max` would read `3│n` as Conj:SA failing. It does not fail.**
>
> This corrects my constraint **C3** ("must use `n = 2^v`"): that constrains the *pointwise* route
> only. **Conj:SA itself appears to hold at `3│n` too** — the interval, not `3│n`, is what breaks it.
> C4 is the real constraint; C3 as I stated it was over-drawn.
>
> And it re-prices the `ℓ¹` target: Conj:SA needs only `Σ_z\binom{h}{2} = O(n³)`, where Poisson gives
> `≈ n²/72` — **a full factor `n` of cushion that the `h_max` framing was not aiming at.**

### C-6. Two factual slips `[ACCEPTED]`

- **`n = 112` has `h_max = 3`**, at `p = 48049` (three fibres of size 3, none antipodally matched —
  a second exotic-triple family, after `n = 88`). My ladder scan capped at 40 primes and reported
  `h_max = 2`. `[The pattern is now: exotic triples at n = q·2^v with q odd > 1 — 88 = 8·11,
  112 = 16·7 — and none at q = 1 through n = 256, none at q = 5 through n = 160.]`
- **Delsarte/Cohn–Elkies was not "untried"** — `notes/delsarte_lp.md` (2026-07-21) exists. And my
  motivating statistic was backwards: "1.6 % of `(u,v)` carry 39 % of `Σ|S|⁶`" means **98.4 % carry
  61 %**, i.e. bulk domination — which is `GAP_LEDGER` **G6**, the measured *absence* of the spectral
  gap a positivity certificate needs. (I withdrew the recommendation in
  `orbits_glossary_and_LP_majorant_attempt.md` for a different, also correct, reason.)

---

## 2. The framing correction that matters most: Conj:SA ≠ C1

`VALIDATION.md` Link 3: **T3** (elementary, unconditional) shows no bounded-order moment can control
worst-case `Λ_max`; poly requires `r = Ω(n)` moments. **Conj:SA is a fixed (second) moment, so it sits
inside the class the corpus's own theorem excludes.** `GAP_LEDGER.md:79–84` banked exactly this —
*"proving Conj:SA does not deliver `Λ_max`. Separate them."*

> **Everything in this session is about Conj:SA**, i.e. `Exc = R₃ − D₃`, an `ℓ²` functional. That
> object is well-posed and the results below stand. **What does not stand is any suggestion that
> closing it closes C1/`Λ_max`.** The session opened on "Conj:SA (a.k.a. C1)" and I carried the
> identification without checking it. It is wrong, and the corpus had already said so.

---

## 3. What their run **confirms** of mine

| my claim | their run |
|---|---|
| `R₃` is the critical Vinogradov system `J_{3,2}`; the interval analogue is FALSE (`≍N³log N`, `18/π²`) | **computed for the first time**: `Exc/N³` linear in `ln N`, slope `1.716` (six points) / `1.794` (last three) vs `1.8238` predicted, converging from below — 2 % |
| the constraint C4: any proof must distinguish `μ_n` from an interval | adopted; and `h_max` over an interval is **unbounded** (`3,4,6,8,12,16 ≈ N^{0.41}`) |
| the mechanism: the `ℤ` log is a divisor-function effect that `μ_n`'s multiplicative rigidity destroys | adopted verbatim as the mechanism replacing the Poisson heuristic |
| `h_max = n/3` exactly when `3│n` (the `ω`-construction) | confirmed at `n = 12…192`, and sharpened to the exact `Exc(0,0) = 4n² − 12n` |

---

## 4. What survives, unaffected

These are identities or measurements, and none is touched by the audit:

1. **The fold-descent identity** `R₃ = Σ_{E₃(μ_{n/2})} κ`, `κ ⩽ 64`, with the diagonal **exactly**
   `D₃` — two independent derivations, verified.
2. **The 2-adic closed form** `v₂(Res(Φ_n,f)) = min_{k⩾1}(k + (n/2)v₂(c_k))`, `c_k = Σ_A\binom{a}{k} −
   Σ_B\binom{b}{k}` — 280/280, and its Lucas reading (binary-submask parity), plus
   `V(f) ⩾ n/4 ⟺ Φ_{n/2}│f` (2816/2816, and a theorem via `v_λ(1+i) = n/4`).
3. **`gcd(Res(Φ_n,f), Res(Φ_{n/2},f)) = 2^a·p`** — odd cofactor 1 in 90–100 % of all collision pairs.
4. **The self-dual incidence form**: `I_res = R₃/n` exactly at five scales, the hyperbola collapse
   `(u₂−c)(u₃−c) = (v₁−1)(v₂−1)`, and `I_res/N → 12 + 2·Exc/n³`.
5. The structural verdicts: Rudnev's incidence quantity is arithmetic-free; LO is vacuous at `k = 6`;
   the `p`-adic Newton polygon is flat at `p` (ramification asymmetry); Mahler measure does not
   discriminate while `v₂` does.

**Net:** the derivations survive; several of the *headline framings* around them do not. The audit is
right that "the mathematics is in better shape than the narrative."

---

## 5. Status

| item | tag |
|---|---|
| M7 superseded by the banked `n^{18/5}`; exponent gap is `n^{3/5}` | **[CORRECTED]** |
| "eight/nine routes stop at `n⁴`" — false | **[CORRECTED]** |
| Form 8 `⟺` → `⟹` only; "eight equivalent forms" → at most five, three distinct | **[CORRECTED — verified independently]** |
| "`h_max ⩽ 2` probably false" → **unsupported**; census uninformative; 6 % calibration misattributed | **[CORRECTED]** |
| **`h_max` is the wrong target — `3│n` has `h_max = n/3` and Conj:SA still holds** | **[CORRECTED — deepest]** |
| C3 over-drawn: it constrains the pointwise route, not Conj:SA; **C4 is the real one** | **[CORRECTED]** |
| `n = 112`, `p = 48049`: `h_max = 3` (my scan was capped) | **[CORRECTED]** |
| Delsarte LP not untried (`delsarte_lp.md`); my motivating statistic was backwards | **[CORRECTED]** |
| **Conj:SA ≠ C1 — T3 excludes fixed moments; the corpus banked this** | **[CORRECTED — the framing error that matters]** |
| interval control, C4, and the divisor-structure mechanism | **[CONFIRMED by their run]** |
| fold-descent identity, 2-adic closed form, `2^a·p`, self-dual incidence form | **[UNAFFECTED]** |
