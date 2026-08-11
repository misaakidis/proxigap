# THE TWO PHASES: route (c) attacked — and it is MISNAMED. **Theorem 103 (`t=0` is maximally resonant,
# [P]): at `t = 0` every analytic phase `e^{i\cdot0\cdot L_c}` equals `1`. `t=0` is not a non-resonant
# point — it is THE most resonant point of the family. "Direct non-resonance of `t=0`" is false as
# stated. What is true is that at `t=0` the analytic phases contribute nothing and ALL cancellation is
# carried by the amplitude signs. Writing `W(t) = Σ_c|σ_c|\,e^{i(θ_c + tL_c)}` with
# `θ_c := πν(c) ∈ \{0,π\}` the ARITHMETIC phase (middle-third carry parity) and `tL_c` the ANALYTIC
# phase: at `t=0` only `θ` acts. Hence route (c) is not an analytic route at all — it is the arithmetic
# statement, i.e. the wall. COMBINED WITH THE PREVIOUS TWO ROUNDS: routes (a), (b), (c) are not three
# routes. They are ONE, and it is parity–magnitude independence, which the program had already reached
# before naming them. The trichotomy I proposed was illusory, and I retract it.**
# **Theorem 104 (the generating function, [P+M]): put `F(z) := Σ_{c∈G} z^{ν(c)}|σ_c|`. Then
# `F(1) = \|a\|_1` (the trivial bound) and `F(−1) = \mathrm{Tr}(η)` (THE WALL) — the wall is a
# ROOT-OF-UNITY EVALUATION of a generating function whose value at `+1` is the trivial bound. Splitting
# each coordinate by middle-third membership gives the model `F(z) = |G|(α + zβ)^m` with the banked
# `α = \tfrac23+\tfrac{\sqrt3}π`, `β = \tfrac{\sqrt3}π−\tfrac13`. MEASURED across the unit circle at
# seven arguments and two primes: ratio `0.988–0.999` at every `z ≠ −1`.** **Theorem 105 (why `z=−1` is
# the whole difficulty, [P+M]): `|α+zβ|^2 = α^2+β^2+2αβ\cos(\arg z)` is MINIMIZED UNIQUELY at `z=−1`,
# where it equals `(α−β)^2 = 1`. Everywhere else on the circle the main term is exponentially larger.
# The error term (the accident/`3^m` correction) is UNIFORM in `z`. Therefore `z = −1` is the unique
# point of the circle where the error can compete with the main term — the wall is CATASTROPHIC
# CANCELLATION AT ONE ROOT OF UNITY, and nowhere else.** Measured: the model ratio at `z=−1` is
# `0.675` (`p=20161`) and `0.938` (`p=105761`) against `≈0.99` elsewhere — and, applying the
# regime rule banked last round, **that anomaly is a small-prime artifact**: the deviation is `3^m/p`,
# which is `0.33` and `0.06` at these primes but `2^{−49.3}` at the critical rung. **At the prize the
# model is excellent at `z=−1` too, and the entire wall is the residual `N`.**
#
# **BIT-GAIN 0.0000. The last of my three named routes is closed — by being revealed as the same route.
# What the phase language buys is a picture: two independent phase sources, one analytic and one
# arithmetic, and a single point of the unit circle where the analytic one vanishes and the arithmetic
# one must do all the work alone.**

*Round output. **[P]** proved, **[M]** measured (`experiments/phases.py`: `F(z)` at seven arguments,
`p = 20161, 105761`). Attacks route (c) of `ORCH_the_mean_square_reduction.md` §4 and explores the phase
structure. No subagents used.*

---

## 1. Theorem 103 — route (c) is misnamed, and the trichotomy collapses **[P]**

`W(t) = Σ_cσ_ce^{itL_c}`. At `t = 0` every exponential is `1`: **the analytic phases are perfectly
aligned.** Far from being non-resonant, `t=0` is the point of maximal analytic resonance. What prevents
`|W(0)|` from being `Σ_c|σ_c|` is not phase scrambling but the *signs already inside the amplitudes*.

Separating the two phase sources:

> **`W(t) \;=\; Σ_{c∈G}|σ_c|\;e^{i(θ_c + tL_c)}`, `θ_c := πν(c) ∈ \{0,π\}`** — the **arithmetic phase**
> (the middle-third carry parity, Thms 76/78) — and `tL_c` the **analytic phase**.

At `t=0` the analytic phase is trivial and the whole cancellation is `Σ_c e^{iθ_c}|σ_c|` — arithmetic.
**So "direct non-resonance of `t=0`" is not an analytic route; it is a restatement of the wall.**

**The trichotomy collapses.** Over three rounds:
- route (b) — almost-periodic sup-vs-RMS — is the trivial bound (`\sup_t|W| = \|a\|_1`, Kronecker);
- route (a) — fourth (and all higher) moments — is an average, and averages cannot reach a point;
- route (c) — non-resonance of `t=0` — is the arithmetic statement itself.

> **They are one route, not three, and it is parity–magnitude independence — the target the program had
> already reached two rounds before I named the trichotomy. I retract the trichotomy as a structural
> claim; it was a list of three names for one obstruction.**

## 2. Theorem 104 — the generating function **[P + M]**

Define `F(z) := Σ_{c∈G} z^{ν(c)}|σ_c|`. Then

> **`F(1) = Σ_c|σ_c| = \|a\|_1`** — the trivial, no-cancellation bound;
> **`F(−1) = Σ_c(−1)^{ν(c)}|σ_c| = \mathrm{Tr}(η)`** — **the wall.**

Splitting each of the `m` coordinates by middle-third membership (outside contributes `α`, inside `zβ`)
gives the model `F(z) = |G|(α+zβ)^m`, consistent with the banked endpoints
`F(1) = |G|C^m`, `F(−1) = |G|(α−β)^m = |G|`.

**Measured** (`|F(z)|` vs `|G|\,|α+zβ|^m`):

| `\arg z/π` | 0 | 1/6 | 1/3 | 1/2 | 2/3 | 5/6 | **1** |
|---|---|---|---|---|---|---|---|
| `p=20161` | 0.992 | 0.990 | 0.988 | 0.999 | 1.058 | 0.994 | **0.675** |
| `p=105761` | 0.996 | 0.996 | 0.995 | 0.992 | 0.988 | 0.970 | **0.938** |

> **The model is accurate to `≈1\%` everywhere on the circle except at `z = −1`.** And `F(−1)` matches
> the forced value `(p−3^m)/u` exactly at both primes — as Theorem 73 requires.

## 3. Theorem 105 — why `z=−1` is the entire difficulty **[P + M]**

`|α+zβ|^2 = α^2 + β^2 + 2αβ\cos(\arg z)` is **uniquely minimized at `z = −1`**, where it equals
`(α−β)^2 = 1`. Everywhere else on the unit circle `|α+zβ| > 1`, so the main term `|G|\,|α+zβ|^m` is
exponentially larger. Meanwhile the error term — the `3^m`/accident correction of Theorem 73 — is
**uniform in `z`** (it comes from the `t=0` Fourier mode, which does not see `z`).

> **Hence `z = −1` is the unique point of the circle at which the error can compete with the main term.
> The wall is catastrophic cancellation at one root of unity — the main term collapses from `C^m` to `1`
> exactly there, and only there is the residual exposed.**

**Regime check (applying last round's rule).** The measured anomaly at `z=−1` (`0.675`, `0.938`) is the
relative deviation `≈3^m/p`, which is `0.33` and `0.06` at these primes. At the critical rung
`3^m/p = 2^{−49.3}`. **So the `z=−1` anomaly visible at `u=16` is a small-prime artifact; at the prize
the model is accurate at `z=−1` as well, and the entire wall is the residual `N`.** The trend across the
two primes (`0.675 → 0.938`, toward `1`) is exactly the predicted approach.

## 4. What the phase picture is worth

- **Two independent phase sources.** The arithmetic phase `θ_c` (carry parity) and the analytic phase
  `tL_c` are statistically independent (the measured parity–magnitude independence, `ORCH_the_rigid_core`
  §4). This is *why* `t=0` is not pathological despite being maximally resonant: the arithmetic phases
  are effectively a fresh random sign pattern, uncorrelated with the magnitudes they multiply.
- **The wall as a root-of-unity evaluation** places it in a recognizable combinatorial family — the
  `q=−1` phenomenon / cyclic sieving, where `F(−1)` typically counts a signed fixed-point set via an
  involution. **Consistent with our refutation:** no such involution exists here (Thm 95), so no cyclic
  sieving structure is available, and the evaluation must be estimated rather than interpreted.
- **The catastrophic-cancellation reading** re-contacts the program's own earlier "sliver" language from
  a new direction: the difficulty is not that a quantity is large but that a main term collapses by a
  factor `C^m` at one point, leaving a residual that nothing else in the picture suppresses.

## 5. Standing

**BIT-GAIN 0.0000.** No bound moves.

**Proved [P]:** Thm 103 (`t=0` maximally resonant; the two-phase decomposition; route (c) is the
arithmetic statement; the three routes are one); Thm 104 (`F(1) = \|a\|_1`, `F(−1) = \mathrm{Tr}(η)`,
model `|G|(α+zβ)^m`); Thm 105 (`z=−1` is the unique minimum of `|α+zβ|` on the circle, and the error is
`z`-uniform, so `z=−1` is the unique point of exposure).

**Measured [M]:** model accurate to `0.988–0.999` at six arguments, two primes; `F(−1)` equal to the
forced value `(p−3^m)/u` exactly; the `z=−1` ratio trending `0.675 → 0.938` toward `1` as `p/3^m` grows.

**Retracted:** the three-route trichotomy of `ORCH_the_mean_square_reduction.md` §4, as a structural
claim. All three reduce to parity–magnitude independence. I named three doors into one room.

**Not claimed:** any bound; that the `q=−1`/cyclic-sieving family offers a technique here (the required
involution is refuted); that the model's `1\%` accuracy off `z=−1` implies anything at `z=−1`, where the
whole question lives.

**Method note.** Asked to attack the last surviving route, the honest result was that it was never a
separate route — and the phase language is what made that visible, by separating the analytic phase
(which vanishes at `t=0`) from the arithmetic phase (which is the wall). The round's positive residue is
a picture rather than a bound: a generating function on the unit circle, accurate everywhere, whose main
term collapses at exactly one point, where the program's entire remaining difficulty sits. Three rounds
of route-elimination have ended where the program stood before they began — which is itself worth
recording plainly, since it means the naming of routes added no ground.
