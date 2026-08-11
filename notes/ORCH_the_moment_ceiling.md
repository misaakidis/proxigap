# THE MOMENT CEILING: the fourth-moment route closed, and — more importantly — A TAUTOLOGY CAUGHT IN MY
# OWN MEASUREMENTS. **Theorem 102 (the fourth moment, [P+M]):**
# `\displaystyle\lim_{T→∞}\frac1{2T}∫_{−T}^{T}|W(t)|^4dt \;=\; 2M_2^2 − M_4 \;+\; E`, `M_k := Σ_cσ_c^k`,
# **where `E` is the signed ADDITIVE ENERGY of the frequency set `\{L_c\} = \{\log|σ_c|\}` — the
# nontrivial solutions of `L_{c_1}+L_{c_2} = L_{c_3}+L_{c_4}`, i.e. the multiplicative coincidences
# `|σ_{c_1}σ_{c_2}| = |σ_{c_3}σ_{c_4}|`. Measured `m_4/(2M_2^2−M_4) = 1.185, 1.042, 0.935, 0.867` at four
# primes: `E ≈ 0`, the frequencies carry negligible additive energy, and `W` is GAUSSIAN to fourth order
# (`\mathbb{E}|W|^4 = 2(\mathbb{E}|W|^2)^2` is exactly the complex-Gaussian relation).** **VERDICT: route
# (a) is DEAD, for the same structural reason as route (b) — the fourth moment is an AVERAGE, and averages
# cannot reach an individual point. Every moment inherits this. Routes (a) and (b) are now both closed,
# leaving only (c), direct non-resonance of `t=0`.**
#
# **AND THE PATTERN — an owned correction to my own previous round. `|W(0)|/\mathrm{RMS}` IS NOT A
# MEASUREMENT; IT IS AN IDENTITY.** Since `W(0) = \mathrm{Tr}(η)` and `p(N+1) = 3^m + u\mathrm{Tr}(η)`,
# `\dfrac{|W(0)|}{\mathrm{RMS}} = \dfrac{|p(N+1)−3^m|}{u\sqrt{M_2}}` — **forced, not observed.** Measured
# against this formula at four primes: `0.088/0.088`, `0.355/0.355`, `0.444/0.444`, `0.972/0.972` — exact,
# four for four. **So last round's reading — "`t=0` is below the RMS at every prime, quieter than average,
# not exceptional" — was TAUTOLOGICAL, not confirmatory. Worse, it was measured in the regime
# `|G| ≪ 3^m`, which is the OPPOSITE of the prize regime `|G|/3^m = 2^{41.3}`. At the critical rung
# `|W(0)|/\mathrm{RMS} = \sqrt{|G|/3^m} = 2^{20.6}`, NOT `<1`. I verified the crossover directly: at
# `p = 105761` (`|G|/3^m = 1.007`) the ratio is `0.972` — the first measurement taken on the prize side.**
# **CONSEQUENCE — Theorem 100 re-priced: the `30.6`-bit allowance decomposes as `20.6` bits CONSUMED by
# the `N=0` value plus `10.0` bits of genuine slack — and `10.0 = \log_2 B`, the accident budget. The real
# allowance was always `B`. The arithmetic in Thm 100 was right; the framing overstated the room by
# `20.6` bits, and I am correcting it here.**
#
# **BIT-GAIN 0.0000. A route closed, a tautology caught, and a measurement-hygiene rule banked at the
# third repetition.**

*Round output. **[P]** proved, **[M]** measured (`experiments/fourth.py`: exact `M_2, M_4, \mathrm{Tr}`
plus numeric `∫|W|^4` at `p = 9377, 20161, 28001, 105761`; the last is the first test with `|G| > 3^m`).
Attacks route (a) of `ORCH_the_mean_square_reduction.md` §4 and audits the measurement record. No
subagents used.*

---

## 1. Theorem 102 — the fourth moment **[P + M]**

Expanding `|W|^4 = |W|^2\overline{|W|^2}` and averaging over `t`:

> `\dfrac1{2T}∫_{−T}^{T}|W|^4dt \;\xrightarrow[T→∞]{}\; \displaystyle\sum_{\substack{c_1,c_2,c_3,c_4\\ L_{c_1}+L_{c_2}=L_{c_3}+L_{c_4}}}σ_{c_1}σ_{c_2}σ_{c_3}σ_{c_4}.`

The **trivial** solutions are the two pairings `\{c_1,c_3\},\{c_2,c_4\}` and `\{c_1,c_4\},\{c_2,c_3\}`,
overlapping on the full diagonal, contributing `2M_2^2 − M_4`. Everything else is the **signed additive
energy `E`** of `\{L_c\}` — equivalently, the multiplicative coincidences
`|σ_{c_1}σ_{c_2}| = |σ_{c_3}σ_{c_4}|`.

**Measured** `m_4^{\text{meas}}/(2M_2^2−M_4)`: `1.185` (`p=9377`), `1.042` (`20161`), `0.935` (`28001`),
`0.867` (`105761`) — consistent with `E ≈ 0` (the drift below `1` at large `|G|` is the finite-`T`
artifact, `T = 400` being short relative to the frequency spacing once `|G| = 6610`).

> **`W` is Gaussian to fourth order:** `\mathbb{E}|W|^4 ≈ 2(\mathbb{E}|W|^2)^2` is exactly the
> complex-Gaussian moment relation, and the frequency set `\{\log|σ_c|\}` has negligible additive
> energy — a genuine structural fact, and the natural companion to the distinctness verified earlier.

**Verdict on the route.** The fourth moment is an average over `t`. By the barrier established last
round — averages are blind to individual points — it cannot bound `|W(0)|`, and neither can any higher
moment: the whole hierarchy is averages. **Route (a) is dead by the same theorem that killed route (b).**
What it does buy: `E ≈ 0` (banked), and Chebyshev large-values bounds
`\mathrm{meas}\{|W| ≥ V\} ≤ 2T·m_4/V^4` — measure statements, which is precisely what does not suffice.

## 2. The pattern — a tautology in my own measurements **[P + M]**

**The catch.** `W(0) = \mathrm{Tr}(η)`, and Theorem 73 fixes `\mathrm{Tr}(η) = (p(N+1)−3^m)/u`. So

> **`\dfrac{|W(0)|}{\mathrm{RMS}} = \dfrac{|p(N+1)−3^m|}{u\sqrt{M_2}}` — an identity, not an observation.**

| `p` | `\|G\|/3^m` | measured `\|W(0)\|/\mathrm{RMS}` | forced by `N=0` |
|---|---|---|---|
| 9377 | 0.089 | 0.088 | **0.088** |
| 20161 | 0.192 | 0.355 | **0.355** |
| 28001 | 0.267 | 0.444 | **0.444** |
| **105761** | **1.007** | **0.972** | **0.972** |

**Four for four, exact.** Last round I wrote that `t=0` is "below the RMS at every prime — quieter than
average, not exceptional," and offered it as support. **That was tautological.** The quantity measures
`N`, nothing else; it cannot be evidence about `t=0`'s typicality because it is *determined* by the
accident count the wall is about.

**And the regime was wrong.** For `p ≫ 3^m`, `|W(0)|/\mathrm{RMS} ≈ \sqrt{|G|/3^m}`. Every earlier test
prime had `|G| ≪ 3^m`, so the ratio was `<1` for trivial reasons. **The prize regime is the opposite:
`|G|/3^m = 2^{41.3}`, giving `|W(0)|/\mathrm{RMS} = 2^{20.6}`.** I therefore ran the first test on the
prize side (`p = 105761`, `|G|/3^m = 1.007`) and the ratio duly crosses `1` (`0.972`).

**Theorem 100, re-priced.** The `30.6`-bit allowance splits as

> `30.6 = \underbrace{20.6}_{\text{consumed by the } N=0 \text{ value } \sqrt{|G|/3^m}} + \underbrace{10.0}_{= \log_2 B,\ \text{genuine slack}}`

**The real allowance was always the accident budget `B = 2^{10}`.** Theorem 100's arithmetic stands; its
framing ("a factor of a billion of room") overstated the slack by `20.6` bits. Corrected here.

## 3. The other patterns in the measurement record

**(P-a) Regime mismatch — third occurrence.** The program has now been misled three times by measuring on
the wrong side of a governing ratio: `u=12` (not a 2-power — degenerate accidents); `#\text{primes}` vs
`#\text{vectors}` (the first-moment round's small-field artifact); and now `|G|` vs `3^m`.
> **Rule banked: before interpreting any measurement, identify the governing ratio and check which side
> the prize sits on.** Small rungs are not scale models of the prize; they are sometimes its mirror.

**(P-b) One constant, five faces.** `56.8` bits has appeared as: the additive-energy per-prime floor; the
trivial-vs-budget deficit; the `C^m/B` stratification deficit; the `\|a\|_1/\|a\|_2` sup-vs-RMS shortfall.
Last round showed why — all are `\|a\|_1/\text{budget}` read in different coordinates. **It is one number,
not a recurring coincidence.**

**(P-c) Gaussian locally, rigid globally.** `\max_{|t|≤T}|W|/\mathrm{RMS} ≈ 2.5`, the fourth moment
`≈ 2M_2^2`, and the parity bias at the noise floor all say the same thing: on any accessible window `W`
behaves like a Gaussian process. Yet globally `\sup_t|W| = \|a\|_1` (Kronecker). **Local Gaussianity and
global rigidity coexist, and the wall lives at a single point where neither applies.**

**(P-d) Every proved floor is respected with slack.** `E_- ≥ 1` (measured `10, 42`); `R ≤ 2.15` against a
`\sqrt p` bound; the resonance bound `2^{128}` against a truth far larger; the middle-third asymmetry
minimum `4m`. **The crystal always leaves room above what the program can prove** — which is the
qualitative form of the bet, and also a warning that proved floors are far from the truth.

## 4. Standing

**BIT-GAIN 0.0000.** No bound moves.

**Proved [P]:** Thm 102 (the fourth-moment identity with the additive-energy remainder; Gaussianity to
fourth order given `E ≈ 0`); the identity `|W(0)|/\mathrm{RMS} = |p(N+1)−3^m|/(u\sqrt{M_2})`; the
decomposition `30.6 = 20.6 + \log_2 B`.

**Measured [M]:** `m_4/(2M_2^2−M_4) ≈ 1` at four primes; the `|W(0)|/\mathrm{RMS}` identity exact four
for four; the first prize-side test (`p = 105761`, `|G|/3^m = 1.007`).

**Closed:** route (a), fourth moment — dead for the same reason as route (b). Only route (c) (direct
non-resonance of `t = 0`) survives, and it is not an averaging method, which is now the *only* reason to
expect anything from it.

**Owned corrections:** (i) last round's "`t=0` is quieter than average" was a tautology in disguise;
(ii) the `30.6`-bit allowance is really `10.0` bits of slack once the forced part is removed; (iii) all
`u=16` measurements of this ratio were taken in the regime opposite to the prize.

**Not claimed:** that `E = 0` exactly (measured `≈0` at four primes, finite-`T` limited); that route (c)
is promising — it is merely the last one standing.

**Method note.** The question "did you notice any patterns" was the more valuable half of this round. The
pattern I found was in my own work: a ratio I had presented as evidence was an identity, evaluated on the
wrong side of the governing regime. That is the third time this program has been caught by a regime
mismatch, and it is now a written rule rather than a lesson relearned. The fourth-moment attack, by
contrast, closed cleanly and negatively — as expected once the previous round's barrier is taken
seriously, since a moment is an average and the wall is a point.
