# THE SIGN PROBLEM: the second sweep's top lead RETIRED by measurement, and the wall's true nature
# identified — it is a **sign-cancellation** statement, not a size statement, and the signs are a
# **middle-third parity**. **Theorem 75 (the norm is uninformative — the honest kill of the literature
# lead) [P+M]: `\mathrm{Norm}(η) = ±1` (already proved, Thm 73 Step 5) means the coset LOG-AVERAGE
# `\frac{u}{p−1}Σ_c \log|σ_c(η)|` is IDENTICALLY ZERO at every prime — measured `0.0000` at 20/20 primes.
# The entire Myerson → Duke → Habegger → Cornelissen–Hokken–Ringeling literature (the scanner's ranked
# lead #1) computes exactly this limit and its rate. Their deepest theorem is our one-line fact, and a
# log-average says NOTHING about an arithmetic sum. Worse — it points the wrong way: AM–GM on
# `\mathrm{Norm} = ±1` FORCES `Σ_c|σ_c(η)| ≥ (p−1)/u`, a LOWER bound. The conjugates are provably large;
# the trace is small only because the SIGNS CANCEL. Measured cancellation factor `Σ|σ_c| / |\mathrm{Tr}|`
# grows from `1.5` to `908` across `p ∈ [97, 9377]`.** **Theorem 74 (the Weyl form) [P+M]:
# `N(p,ω) + 1 = \dfrac{3^m}{p} + M(p)`, EXACTLY, where `M(p) := \frac{u}{p−1}Σ_c ∏_{j<m}(1+2\cos(2πcω^j/p))`
# is the coset average of the product — a Weyl average whose integrand has `∫_{T} (1+2\cos) = 1` per
# coordinate, hence expected value exactly `1`. Verified to two decimals at nine primes. So the accident
# count splits cleanly into (mean term `3^m/p`) + (Weyl discrepancy `M`), and the wall is: `M(p) = O(1)`
# — the empirical coset-average must not exceed its own integral by more than the budget, against a
# test function of sup-norm `3^m` sampled at only `(p−1)/u` points.** **Theorem 76 (the middle-third
# parity law) [P+M]: `\mathrm{sign}\,σ_c(η) = (−1)^{ν(c)}`, where
# `ν(c) := \#\{ j < m : (cω^j \bmod p)/p ∈ (1/3, 2/3) \}` — because `1+2\cos(2πx) < 0` precisely on the
# MIDDLE THIRD of the circle. Verified for every coset at every prime tested. So the wall is:
# `Σ_c (−1)^{ν(c)}|σ_c(η)|` stays small — cancellation in a sum signed by the PARITY OF MIDDLE-THIRD
# HITS of the multiplicative orbit. The `×3` structure the F-conjecture guessed at is now literal and
# exact: the sign lives on the Cantor middle third.**
#
# **BIT-GAIN 0.0000. A lead retired on evidence, and the wall's genre corrected: not equidistribution of
# sizes (which the norm already pins), but cancellation of an orbit-parity sign — the "sign problem," in
# the physicists' sense, for the ternary period unit.**

*Round output. **[P]** proved, **[M]** measured exactly (`experiments/trace_vs_norm.py`,
`experiments/middle_third.py`; `u = 16`, twenty primes `97 … 9377`). Adjudicates
`notes/SCAN_period_unit_literature.md` (second sweep) against measurement. Continues
`ORCH_the_period_unit.md` (Thm 73).*

---

## 1. Theorem 74 — the Weyl form of the accident count **[P + M]**

Divide Theorem 73 by `p` and write `M(p)` for the coset average of the product:

> **`N(p, ω) + 1 = \dfrac{3^m}{p} + M(p)`, `M(p) := \dfrac{u}{p−1}\displaystyle Σ_{c} ∏_{j<m}\big(1 + 2\cos(2π c ω^j/p)\big)`.**

The integrand is a product of Dirichlet kernels with `∫_0^1(1+2\cos 2πx)\,dx = 1` in each coordinate, so
under equidistribution of the orbit `{cω^j/p}_{j<m}` its expected value is exactly `1`.

**Verified [M]** at `p = 97, 353, 881, 1153, 2113, 3041, 3889, 6689, 9377`: `3^m/p + M` reproduces
`N+1` to two decimals every time (e.g. `p=881`: `7.45 + 9.56 = 17.01` vs `N+1 = 17`; `p ≥ 1153`:
`1.00` vs `N+1 = 1`).

**The wall, in Weyl language.** The knife-edge budget `B ≈ 2^{10}` orbits (`ORCH_the_expected_result.md`
§1) becomes: **`M(p) ≤ B`** — the empirical coset-average must not exceed its integral `1` by more than
`B`. The difficulty is quantified exactly by the sampling mismatch: the test function has sup-norm `3^m`
(`= 2^{202.9}` at the critical rung) and integral `1`, sampled at `(p−1)/u ≈ 2^{244}` points. Plenty of
samples — but a single coset near the maximum contributes `3^m/\#\text{cosets}`, so the statement is
genuinely about the *tail* of the coset distribution, not its bulk.

## 2. Theorem 75 — the norm is uninformative: the scanner's lead #1, retired **[P + M]**

The second sweep ranked as most promising the Myerson → Duke → Habegger →
Cornelissen–Hokken–Ringeling line, whose strongest result (Habegger 2018) gives a **per-prime rate** for
the convergence of the coset **log-average** of period-type quantities to a Mahler measure. Measured
against our object, that lead is dead, for a reason that is one line:

> **`\mathrm{Norm}_{F/ℚ}(η) = ±1`** (Thm 73, Step 5) **⟹ `Σ_c \log|σ_c(η)| = 0` exactly, at every
> admissible prime.** **Measured: log-average `= 0.0000` at 20/20 primes.**

So the quantity that literature computes — with great effort, and with rates — is *identically zero* for
`η`, by an elementary telescoping argument we already own. **Their hardest theorem is our trivial fact.**
And a log-average (geometric mean) carries no information about an arithmetic sum: `\mathrm{Tr}(η)` is
invisible to it.

**It is worse than uninformative — it points the wrong way.** By AM–GM, geometric mean `= 1` forces

> **`Σ_c |σ_c(η)| ≥ (p−1)/u`** — a **lower** bound on the conjugate sizes.

**Measured [M]:** `Σ_c|σ_c|` tracks `≈ 20 × \#\text{cosets}` at `u = 16` while `|\mathrm{Tr}|` stays in
the hundreds; the cancellation factor `Σ|σ_c|/|\mathrm{Tr}|` grows `1.5 → 908` over `p ∈ [97, 9377]`.
Individual conjugates routinely exceed the entire trace (measured `\max|σ_c| / |\mathrm{Tr}|` up to
`4.09`).

> **Conclusion: the conjugates of `η` are provably large; the trace is small only because the signs
> cancel. The wall is a SIGN PROBLEM, not a size problem.** Every technique that controls magnitudes
> (Mahler measure, heights, Lehmer, Schur–Siegel–Smyth, the whole period-norm literature) is structurally
> incapable of touching it — which also explains, retroactively, why two full literature sweeps returned
> nothing: they were all searching the magnitude aisle.

## 3. Theorem 76 — the middle-third parity law **[P + M]**

`1 + 2\cos(2πx) < 0 ⟺ \cos 2πx < −1/2 ⟺ x ∈ (1/3, 2/3) \pmod 1` — the **middle third**. (No factor
vanishes: `x = a/p = 1/3` needs `p = 3a`, impossible for prime `p > 3`.) Hence, exactly:

> **`\mathrm{sign}\,σ_c(η) = (−1)^{ν(c)}`, `ν(c) = \#\{j < m : (cω^j \bmod p)/p ∈ (1/3, 2/3)\}`** — the
> parity of the number of points of the multiplicative orbit `c⟨ω⟩` landing in the middle third.

**Verified [M]:** holds for *every* coset at every prime tested (`97 … 9377`). Combining with Thm 75:

> **THE WALL, in its sharpest form to date:**
> `\displaystyle Σ_c (−1)^{ν(c)}\,\big|σ_c(η)\big| \;=\; \mathrm{Tr}(η) \;\text{ stays } O(p/u)`,
> while `Σ_c |σ_c(η)| ≥ (p−1)/u` and the weights `|σ_c|` are heavy-tailed. **Cancellation in a sum signed
> by an orbit's middle-third hit parity.**

**Why this is the right genre.** The `×3` structure that Conjecture F (`ORCH_the_conjecture_battery.md`)
posited on transversality grounds is now *literal*: the sign is a function of how the multiplicative
orbit meets the Cantor middle third, and the alphabet-3 of the ternary box is the same 3. The parity
`ν(c) \bmod 2` is a genuine `𝔽₂`-valued observable of the orbit — which re-contacts the program's binary
engine (P4) from a completely new direction, and is the first quantity to do so on the accident side
after Theorem 69 proved the trident invisible to the `𝔽₂` fiber.

*(Honest caveat: the unweighted parity balance `\#\{ν \text{ even}\} − \#\{ν \text{ odd}\}` — measured
`+2, +4, −3, +12, −4, +11, +20` — is NOT the wall by itself; the weights `|σ_c|` are heavy-tailed and do
the real work. The wall is the *weighted* cancellation. I record the unweighted numbers as suggestive,
not as the statement.)*

## 4. Standing

**BIT-GAIN 0.0000.** No bound moves.

**Proved [P]:** Thm 74 (`N+1 = 3^m/p + M(p)`, the Weyl split); Thm 75 (log-average `≡ 0` from
`\mathrm{Norm} = ±1`; AM–GM forcing `Σ|σ_c| ≥ \#\text{cosets}`; hence the wall is sign cancellation);
Thm 76 (the middle-third parity law for `\mathrm{sign}\,σ_c`).

**Measured [M]:** log-average `0.0000` at 20/20 primes; Thm 74's identity to two decimals at 9 primes;
cancellation factor `1.5 → 908`; parity law exact at every coset at every prime.

**Retired on evidence:** the second sweep's ranked lead #1 (adapt Habegger/Duke orbit-equidistribution
rates to the trace). It cannot work as stated: those theorems control the log-average, which is `0` here
by triviality. *This is a correction to my own commissioning brief as much as to the scanner's ranking —
the brief asked for trace bounds and the scanner correctly reported the nearest literature; the kill
required the measurement, which is why it is banked here rather than blamed there.* The scanner's lead
#2 (per-prime low-moment evaluation of `\{σ_c\}` via point counts) is **unaffected** and is now the
standing top lead, because second moments see magnitudes *and* the sign structure enters at the
cross-terms.

**Not claimed:** any bound on `M(p)` or `\mathrm{Tr}(η)` (the wall); that the unweighted parity balance
controls the trace (explicitly disclaimed above); that the middle-third law yields leverage today — it
is an exact reformulation whose value is that it names the correct genre and connects to the `𝔽₂`
engine.

**Method note.** The lesson is the one this program keeps paying for and keeps profiting from: *measure
the lead before investing in it.* A well-executed literature sweep handed back a ranked recommendation;
one afternoon's arithmetic showed the recommended theorem evaluates to `0 = 0` on our object. The same
measurement then produced the replacement — the conjugates are large, the trace is small, so the content
is in the signs — and the signs turned out to be a middle-third parity, which is the `×3` structure the
program had guessed at two rounds earlier from an entirely different direction. Two independent arrivals
at the same trichotomy is the strongest signal available at this stage that the wall's genre has finally
been identified correctly.
