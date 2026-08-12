# **CORRECTION (2026-08-12, the (H-COMB) audit — see `ORCH_the_hcomb_audit.md`).** This note's
# arithmetic survives; its object was misnamed. The budget `ε*|𝔽|` does NOT price "the list at
# `j = 520192`" (the plain list challenge is dead at these radii: Elias average `2^{15,700}`,
# paper's Table 9 caps the list-δ* at 0.468). It prices the **harith max-fibre `Λ_max`** of the
# comb reduction at `(256,129,1)` — and under that correct name Thm 186 becomes **Thm 186′:
# `Λ_max ≤ C(127,64)(1+2^{−8.63}) ≤ ε*p` for `p ≥ 2^{251.175}`, mod Θ\*, with no bound on `N`
# used** — the corpus's target inequality, the wall bypassed. **§4's "sliver" prediction is
# WITHDRAWN** (wrong-frame artifact; in the corrected frame the upper-side margin is minimized
# at large `p`, 0.487 bits, never negative). Thm 185 (the floor `λ₁² ≥ 28`) is frame-free and
# untouched. The union-bound audit (§3) survives with its object renamed.
#
# THE WEIGHTED WALL: the wall's target was mispriced — grading accidents by their damage
# closes the program's own budget accounting with 8.6 bits to spare, and moves the sparsity
# floor from 16 to 28

*The most consequential round of this session, and the one needing the loudest caveats. The
program's wall `N ≤ 1023` prices every accident **uniformly** at `M_v = leftover/1024 = 2^{113.1}`
codewords. But the damage of an accident is **weight-graded**: a colliding class of odd weight `t`
inflates the comb fibre by `f_t = C(m−t, (m+1−t)/2)` — **decaying ~1 bit per unit weight** — while
the banked theta shell bound grows only **0.30 bits per unit weight**. Multiplying the two slopes,
which the program has never done, gives a convergent sum:*

> *at the critical rung, total inflation `≤ 2^{114.5}` against leftover `2^{123.1}` —*
> ***the weighted wall closes, with 8.6 bits of margin, from banked ingredients only.***

*Alongside it: the theta shells + full-orbit quantization give **`λ₁(L_p)² ≥ 28`** (the banked
sparsity floor was 16), whose `m=16` analogue predicts a floor of **7** against a measured minimum
of **7** — tight. And a union-bound audit shows the uniform pricing is heuristically **false**
below `p = 2^{252.14}` — which is where the banked "critical rung `2^{252.15}`" actually comes
from: it is the uniform pricing's safety boundary, not the wall's.*

Script `experiments/weighted_wall.py`, output `notes/data_weighted_wall.txt`. Exact binomials, no
Stirling in the verdicts. **No corpus claims (instructed hold).**

---

## 0. The three hypotheses, stated before the results

1. **(H-COMB)** The list at the top grid point `j = 520192` is the comb fibre at the extremal
   syndrome: `List = Σ_{c ∈ (c₀+L_p) ∩ T, wt odd} f_c`, with `f_1 = C(127,64)` the main term.
   *This is the program's own standing reduction — the same accounting that produced `B = 1024`.
   Measured at `m = 16`: the maximal fibre sits at the characteristic-zero extremal syndrome at
   20/20 primes, and the fibre **is** the coset sum by definition. Not proved at the prize.*
2. **(Θ\*)** The banked theta bound's constant (`Θ_{𝔭*}(1/s) ≈ 1` at `s = p^{1/m}`), exactly as
   in `ACC.THETA`'s `2^{37.8}`. The shell version below uses the *identical* constant.
3. Budget = `ε*·|𝔽|` at the list challenge (the program's standing frame).

Everything below is relative to these. Within them, the results are exact.

## 1. Theorem 185 — the floor moves from 16 to 28 **[P mod Θ\*; validated at m=16]**

**Full-orbit lemma [P, elementary].** For `0 ≠ x ∈ L_p` (any integer vector, deg `< m`):
`S^k x = x ⟹ V(ζ)(ζ^k − 1) = 0 ⟹ ζ^k = 1 ⟹ 2m | k`, since `V(ζ) ≠ 0` (degree `< m =` deg of the
minimal polynomial). So **every** nonzero lattice vector has a full orbit of `2m = 256` under the
signed shifts, and the orbit preserves `‖x‖²` and membership in `L_p`.

**Shell bound.** The Gaussian-mass argument behind `ACC.THETA`, run at radius `√q` instead of `√m`:
`#{x ∈ L_p : ‖x‖² ≤ q} ≤ e^{πq/p^{2/m}}·Θ*`. At the critical rung `p^{2/m} = 15.35`:
`shell(27) = 251.4 < 256 ≤ shell(28)`. A nonempty shell set is a union of full 256-orbits, so a
count `< 256` is a count of **zero**:

> **`λ₁(L_p)² ≥ 28`** at the critical rung (`≥ 27` at `p = 2^{251.17}`, `≥ 29` at `2^{256}`).
> The banked sparsity floor was `16`. The theta-floor no-go is untouched — reaching the `N = 0`
> threshold `λ₁² ≥ 121` would need `shell(120) = 2^{35.4} < 256`, hopeless, exactly as
> `ACC.THETA.FLOOR` says.

**Validation.** The same computation at `m = 16`, `p ≈ 2×10⁶` (the exceptional-primes window,
orbit quantum `32`): predicted floor `λ₁² ≥ 7`. The measured minimum support over the worst ten
primes — ternary, so support `= ‖x‖²` — is **7**. **Tight match**, on data collected before this
argument existed.

## 2. Theorem 186 — the weighted wall closes **[P mod H-COMB, Θ\*]**

A colliding class `c = c₀ + x` (`x ∈ L_p∖0`, `c` ternary of odd weight `t`) contributes
`f_t = C(m−t, (m+1−t)/2)`. Two slopes:

- **damage:** `log₂ f_t` falls by `≈ 1` per unit `t` (`f_17 = 2^{107.3}`, `f_19 = 2^{105.3}`, …);
- **count:** by the shell bound and `‖x‖ ≤ √t + 1`, the number of weight-`t` collisions is
  `≤ e^{π(√t+1)²/p^{2/m}}` — rising only `≈ 0.30` bits per unit `t`.

The floor gives `t ≥ (√28 − 1)² = 18.4`, so `t ≥ 19`, and the sum telescopes at `−0.7` bits/step:

| `t` | shell | `f_t` | damage |
|---|---|---|---|
| 19 | `2^{8.5}` | `2^{105.3}` | `2^{113.8}` |
| 21 | `2^{9.2}` | `2^{103.3}` | `2^{112.5}` |
| 23 | `2^{9.9}` | `2^{101.3}` | `2^{111.2}` |

> **Total inflation `≤ 2^{114.5}`, against leftover `ε*p − C(127,64) = 2^{123.1}`:**
> ### the weighted wall closes with **8.6 bits** of margin at the critical rung,
> and the margin **grows with `p`** (10.1 at `2^{253}`, 13.8 at `2^{256}`). The exact crossover:
> the argument closes for **all `p > p₀·(1 + 2^{−7.29})`**, `p₀ = 2^{128}·C(127,64) = 2^{251.171}`
> the entropy threshold. Only a `2^{−7.3}`-relative sliver above `p₀` is out of reach.

**Why this beats the 27.8-bit wall.** The unweighted wall demands `N ≤ 1023` — a bound on the
*count* — and the theta bound is 27.8 bits short of that *because the count is dominated by
weight-85 accidents*, which the Gaussian cannot suppress. But weight-85 accidents are harmless:
`f_85 = 2^{39.9}`, invisible against `2^{123}`. **The damaging accidents are the light ones, and
the light ones are exactly what the theta bound suppresses exponentially.** The archimedean floor
(`w ≥ 28`) caps the maximum single damage at `f_19 = 2^{105.3}` — no single accident, at any prime
in range, can overflow — and the geometric decay does the rest. The energy/ledger complementarity
(`ACC.LEDGER.PRIME`), made quantitative at last: the wall's two constraints marry instead of
failing separately.

**The m=16 check.** The same bound at `m = 16`, `λ = 21.5` predicts inflation `≤ 142×`; measured
`1.003–1.080×`. The bound **holds** and is very loose at small `m` (where `p^{2/m}` is small the
shells are weak) — the prize's exponent geometry (`p^{2/m} = 15.3` vs `m = 128`) is what makes it
sharp there. Upper bounds are allowed to be loose; they are not allowed to be violated, and it
is not.

## 3. The union-bound audit — where `2^{252.15}` actually comes from **[M, heuristic]**

Price accidents uniformly at `M_v = 2^{113.1}` (the wall's implicit pricing) and ask, per octave of
`p`: how many admissible primes (`≡ 1 mod 2^{20}`) are Poisson-expected to violate `B(p)`?

| `log₂ p` | `B(p)` | orbits to violate | `log₂ E[bad primes]` |
|---|---|---|---|
| 251.3 | 98 | 1 | **+168.4** |
| 251.7 | 467 | 2 | **+110.6** |
| 252.0 | 819 | 4 | −7.5 |
| **252.14** | **1010** | **4** | **−8.0** |
| 253.0 | 2693 | 11 | −438 |

> **The uniform pricing is heuristically FALSE below `p ≈ 2^{252.0}`** — at `2^{251.3}` it predicts
> `2^{168}` violating primes — **and crosses safe at `2^{252.14}`**. The banked "critical rung
> `p = 2^{252.15}`" is thus identified: it is the smallest `p` at which the uniformly-priced budget
> affords a full quantum of four orbits, i.e. **the safety boundary of the mispricing, not a
> property of the problem.** The weighted wall covers the abandoned interval
> `[2^{251.18}, 2^{252.14}]` — about `2^{225}` admissible primes — where no uniform-priced argument
> could ever have worked.

## 4. The sliver — δ* cannot be uniform in the field **[heuristic prediction, registered]**

In the window `ε*p − C(127,64) < f_19`, i.e. `p ∈ (p₀, p₀(1 + 2^{−17.9}))`, a **single** weight-19
collision overflows the budget. Poisson accounting: `≈ 2^{206.8}` admissible primes in the sliver,
collision rate `2^{−158}` each:

> **`E ≈ 2^{48.9}` critically-loaded primes** — fields whose size is tuned to within `2^{−17.9}`
> of `2^{128}·C(127,64)` — **where the uniform answer `δ* = 127/256` fails by one light accident.**
> Registered as a falsifiable structural prediction: *the grand challenge's answer at the last grid
> point is not a uniform function of the parameters; in a thin critical window it depends on the
> individual prime.* (Between `2^{−17.9}` and `2^{−7.3}` there is a 10.6-bit annulus where the
> answer is heuristically uniform but this round's argument does not reach — the honest gap.)

## 5. Standing

**Against the program's own accounting, the wall's 27.8-bit gap is dissolved**: the gap was to the
wrong target. The weighted target — the one the budget actually needs under (H-COMB) — is closed
by banked ingredients with 8.6 bits of margin, for every admissible prime outside a
`2^{−7.3}`-relative sliver at the entropy threshold. **This is not a claim that the prize is
solved:** it is conditional on (H-COMB) — the completeness of the comb-fibre reduction at the top
grid point — which is the program's long-standing open flank, inherited by the old wall and the
new one alike, plus (Θ\*).

**Proved [P] (mod stated hypotheses):** the full-orbit lemma (elementary, unconditional);
`λ₁(L_p)² ≥ 28` at the critical rung [Θ\* only]; the damage-theta closure `2^{114.5} < 2^{123.1}`
with the exact crossover `p > p₀(1+2^{−7.29})` [H-COMB + Θ\*]; single-accident overflow impossible
for any `p ≥ p₀` outside the `2^{−17.9}` sliver.

**Measured [M]:** the `m=16` floor prediction 7 vs measured minimum 7 (tight); the `m=16`
inflation bound 142× vs measured max 1.08× (holds, loose); the union-bound table locating the
uniform pricing's failure at `2^{252.0–252.14}`.

**Registered:** the sliver prediction (§4); the identification of `2^{252.15}` as the uniform
pricing's safety boundary.

**Not claimed:** that (H-COMB) is proved (it is the open flank); that the prize is closed; that
the sliver primes exist (Poisson heuristic, no construction); that the `m=16` inflation bound is
sharp (it is not, and small `m` explains why).

**Next steps, in order of leverage:** (1) **audit (H-COMB)** — find or reconstruct the exact
reduction from the list challenge to the comb-fibre accounting and determine what, beyond the
fibre, feeds the list at `j = 520192`; this hypothesis now carries everything. (2) **firm up Θ\***
— evaluate the dual theta term explicitly at the critical rung; if it is `1 + 2^{−large}` the floor
and the closure become clean theorems relative to (H-COMB) alone. (3) **the sliver** — decide
whether the prize's field range is meant to dodge it, and if not, hunt one critically-loaded prime
at a toy rung to make §4 constructive.
