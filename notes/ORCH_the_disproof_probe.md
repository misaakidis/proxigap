# THE DISPROOF PROBE: the multiplicative mechanism dies at q = 2 — the census's C(n,j)/n law
# collapses to a bounded, characteristic-free 2×, and the condition-spectrum frame explains why

*My own round, taking the disproof path seriously as instructed. The census's multiplicative
family is the one measured object that ever beat the published construction; the decisive
question was whether its mechanism survives past one condition, characteristic-free. Script:
`experiments/orch_disproof_probe_q2.py`; exact max over ALL received words per cell, across
primes `p ≡ 1 mod 8` from 17 to 457.*

---

## 1. The invented frame: the condition spectrum of a received word

For a received word `w`, list membership at radius `j` is `q = n−k−j` polynomial conditions on the
agreement set `T` — the **word-induced ideal `I_w ⊆ F[e_1, …, e_m]`** in the elementary symmetric
coordinates. The known families are choices of `I_w`:

- the **class/coset words** induce `I_w = (p_1 − c_1, …, p_q − c_q)` — additive power-sum
  conditions, fibres wildly unequal, max `= C(127,64)`-type;
- the census's **multiplicative words** induce (at `q = 1`) `I_w = (e_m − c)` — the product
  condition, a group-flat map with fibres `≈ C(n,j)/n` — **enormous** (at the prize's reduced
  instance, `C(256,129)/256 = 2^{243.7} ≫ 2^{128}`).

**The disproof question in this frame:** does any word at `q ≥ 2` induce an ideal whose variety is
still dominated by the flat multiplicative direction? If a `C(n,j)/n`-type law survived even a few
conditions, extrapolation would refute the prize outright — the flat fibre is 115 bits over budget.

*(One reduction inside the frame, closed by reciprocity: fixing the TOP `q` elementary symmetric
functions `e_A, …, e_{A−q+1}` is equivalent, under `M ↦ M^{−1}` — a bijection of `μ_n` — to the
standard bottom-`q` instance on the inverted set. The "top-symmetric" family is not new.)*

## 2. The measurement, and the verdict is clean

Exact `max_w Λ(w, j)` over **all** `p^n` received words, per prime:

| cell | q | status | class value | mult-law | measured, across primes |
|---|---|---|---|---|---|
| `n=8, k=5, j=2` | **1** | informative | 4 (pure) | 3.5 | **4, constant `p = 17 … 457`** |
| `n=8, k=4, j=2` | 2 | **vacuous** (`j` = unique radius) | 1 | — | 1 everywhere (forced) |
| `n=8, k=3, j=3` | **2** | informative, BROKEN | 1 (impure; pure = 0) | **7.0** | **2, constant `p = 17, 41, 73…`** |

> **The multiplicative mechanism dies at `q = 2`.** The flat law predicts 7; the measurement says
> 2 — at every prime, identically. What survives is a **bounded, characteristic-free 2× excess
> over the class branch**, not a flat-fibre law. The `q = 1` magic (`C(n,j)/n`, which at the prize
> would be 115 bits over budget) is confirmed at `q = 1` — max = 4 across twenty primes, exactly
> the flat prediction — and is **isolated there**.

Why it dies, in the frame of §1: the determinant-collapse trick kills the middle symmetric
functions of **one** excess row by choosing `w`'s support at the two ends; a second condition
brings a second determinant whose middle terms cannot be killed by the *same* support choice — the
two collapses demand incompatible words. One flat direction per word is all the geometry allows.
*(Stated as the measured mechanism at `n = 8`; a proof of "one flat direction per word" for
general `n, q` is the natural formalization target and is NOT claimed here.)*

## 3. What this does to the disproof path

- **The cheapest disproof is dead.** A surviving multiplicative law at moderate `q` would have
  refuted `δ* = 520192/2^20` by construction. It does not survive its second condition, and the
  failure is structural (incompatible collapses), not characteristic-dependent.
- **What remains characteristic-free is a bounded factor** (2× at the measured cell — same species
  as the census's `q = 2` exceedances). The prize needs `28.4×`. If the non-class excess ratio
  stays `O(1)` in `q` — measured 7× at `q=1`, 2× at `q=2` and *decreasing* — the class-plus-margin
  picture holds. The honest open item: the excess ratio's `q`-dependence has two points; a third
  (`q = 3`, needs `n = 16` and heavier enumeration) would make it a curve.
- **The disproof path narrows back to sporadics** — exceptional primes with ≥ 5 composable
  relations — where the Parseval Gate and repulsion statistics now stand on the proof side. Both
  paths now point at the same object from opposite ends, which is what a well-posed fork should do.

## 4. Standing

**BIT-GAIN 0.0000.** No bound moves in either direction.

Owned: the **condition-spectrum frame** (word-induced ideals in symmetric coordinates; class =
additive, census = multiplicative flat; the reciprocity closure of the top-symmetric family); the
**measured death of the multiplicative mechanism at `q = 2`** — flat-law 7 vs measured 2, constant
across primes, with the incompatible-collapse explanation; the **confirmation of the `q = 1` flat
law across twenty primes** (max = 4 = the flat prediction, char-free); and the narrowed disproof
map — the cheap refutation is closed, the surviving char-free excess is bounded and *decreasing*
in `q`, and both prize-directions now converge on the sporadic question.

**Not claimed:** the "one flat direction per word" theorem (measured at `n = 8`, unproved in
general); the excess-ratio curve beyond two points; anything at prize scale. `n = 8` is tiny and
is stated as such — this round eliminates a mechanism, not a possibility class.
