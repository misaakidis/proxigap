# The sufficient form as a third central moment, and its elementary pointwise reduction

*2026-07-20. Attempting route #1 (the conditioned-energy / sufficient-`≍`-form estimate).
**Outcome: two clean artifacts and an honest partial. (1) A verified moment-hierarchy
identity `R_3 = 4s³ − 3s² + E[Δ³]` making `R_2` the (Lean-exact) variance and the target the
third central moment (skewness) of `|P|²` — Gaussian value `2s³`. (2) The `≍`-form reduces
ELEMENTARILY, via the Lean-exact `R_2` and Cauchy–Schwarz, to a SINGLE pointwise bound
`max_{(t,u)≠0}|P| ≤ C√(s log p)` — the quadratic-subgroup-sum analogue of Bourgain P5,
measured true with `C≈1.3`. This is the corpus's assembler/Cauchy–Schwarz wall made
explicit and single-sum; it does NOT prove the `≍`-form (the pointwise bound is open, and
harder than linear Bourgain P5), and the genuine FJLS *aggregate* improvement past it still
needs inverse-LO machinery. But it is a cleaner, more standard target than the 6th-moment
large sieve.** Scratch: `scratchpad/central_moment.py`.*

## The moment-hierarchy identity [THEOREM, verified]

Let `X = |P(t,u)|²`, `P(t,u)=Σ_{a∈μ_s}e_p(ta+ua²)`. Over `(t,u)∈𝔽_p²`:
`E[X]=s`, `E[X²]=R_2=2s²−s` **[Lean-exact]**, `E[X³]=R_3`. The third central moment
`E[Δ³] := E[(X−s)³] = R_3 − 3sR_2 + 3s²·s − s³` gives

> **`R_3 = 4s³ − 3s² + E[Δ³]`** — verified exactly (`recon == R_3`, 4/4 primes).

So the `≍`-target `R_3 ≤ Cs³` **`⟺` `E[Δ³] ≤ Cs³`** — a bounded **third central moment
(skewness)** of the subgroup quadratic Weil sum. `R_2` is the variance (proved, `Var=s²−s`);
the open content is exactly *one moment up*. Measured `E[Δ³]/s³ = 1.68, 1.82, 1.91` at
`s=16,32,64` (→ the complex-Gaussian `E[(|Z|²−1)³]=2`); `2.19` at the bad prime `7937`.

**Combinatorial form of `E[Δ³]`.** Expanding `X−s = Σ_{a≠b}e_p(t(a−b)+u(a²−b²))`,
`E[Δ³] = #{(a_i,b_i)∈μ_s²,\ a_i≠b_i,\ i=1,2,3 : Σ(a_i−b_i)=0,\ Σ(a_i²−b_i²)=0}` — three
displacement "dipoles" `(d_i, d_iσ_i)` (`d_i=a_i−b_i≠0`, `σ_i=a_i+b_i`) summing to zero.

## The elementary pointwise reduction (via `R_2`)

By Cauchy–Schwarz/Hölder, `R_3 = (1/p²)Σ|P|^6 ≤ s² + (max_{(t,u)≠0}|P|²)·R_2`. With
`R_2=2s²−s` **[Lean]**:

> **`max_{(t,u)≠0}|P(t,u)| ≤ C√(s log p)` `⟹` `R_3 ≤ (2C² log p)·s³`** — the `≍`-form
> (up to a `log p`), from a **single** exponential-sum bound.

Measured (excluding the principal `(0,0)` term):

| `s` | `p` | `max|P|/√s` | `max|P|/√(s log p)` | `R_3`-bound `/s³` |
|---|---|---|---|---|
| 16 | 257 | 3.05 | 1.30 | 18 |
| 32 | 1153 | 3.53 | 1.33 | 25 |
| 64 | 4289 | 3.89 | 1.34 | 30 |
| 64 | **7937** | 4.88 | **1.63** | 47 |

`max|P|/√(s log p) ≈ 1.3` (constant; spikes to `1.63` at the bad prime). **So the pointwise
conjecture `max|P| ≤ C√(s log p)` is measured true, and it delivers the `≍`-form
elementarily.**

## Honest status — what this is and is NOT

- **Genuinely new/clean:** the central-moment identity (skewness form, `R_2`=variance
  Lean-exact); the *single-sum* target `max|P| ≤ C√(s log p)` with a measured constant,
  identified as the **quadratic-subgroup-sum analogue of Bourgain P5**.
- **NOT a proof of the `≍`-form.** The pointwise bound is **open** at `s≈√p` — it is a
  subgroup exponential-sum estimate at critical density (Bourgain–Chang–Konyagin territory),
  and the `facec` diagnostic showed the *quadratic* max is **larger** than the linear one, so
  this single-sum bound is **harder** than linear Bourgain P5, not easier.
- **This is the corpus's assembler/Cauchy–Schwarz wall** (`kernel_synthesis.md`: "the `√q`
  wall is a wall of Cauchy–Schwarz"), now made explicit and single-sum. The `≍`-form via
  this route is *conditional* on that wall being broken pointwise.
- **The genuine FJLS *aggregate* route** (that would beat the pointwise max, "aggregate
  survives where pointwise fails") is still **untried at the estimate level** — every
  *elementary* moment manipulation (Cauchy–Schwarz, Hölder, central moments) reduces to the
  pointwise bound; beating it needs the inverse-LO / structure-vs-randomness machinery the
  corpus flagged `[NOT FOUND]`. The published MRSS/HBK energy bound is the `u=0` slice only
  and does **not** extend to the quadratic `u≠0` slice by elementary means.

## Net

Route #1 does not close the sufficient form, but it sharpens it to the two cleanest targets
the program has: **`E[Δ³] ≤ (2+o(1))s³`** (a standard skewness statement, `R_2`=variance
proved) and, elementarily sufficient for it, **`max|P| ≤ C√(s log p)`** (a single quadratic
subgroup Gauss sum — a well-posed question for the subgroup-exp-sum literature, though open
and quadratic-harder than Bourgain P5). The honest boundary is unchanged: the `√p` wall
stands, now reached through the cleanest single-sum door.

## Status

| item | status |
|---|---|
| `R_3 = 4s³ − 3s² + E[Δ³]`; target `⟺ E[Δ³]≤Cs³` (skewness) | **[THEOREM, verified]** |
| `E[Δ³]` dipole combinatorial form | **[THEOREM, elementary]** |
| `≍`-form `⟸ max|P| ≤ C√(s log p)` via Lean `R_2` | **[THEOREM]** (elementary CS) |
| `max|P| ≤ C√(s log p)` (quadratic Bourgain P5), measured `C≈1.3` | **[MEASURED / OPEN]** — the `√p` wall, single-sum |
| FJLS aggregate improvement past the pointwise max | **[UNTRIED at estimate level]** — needs inverse-LO |
