# Density-aware Stepanov on the collision conic: one attempt, precise obstruction

*2026-07-20. Face (1) of the Target E open core (`conic_subgroup_problem.md`).
Attempt: inject density into the two-variable Stepanov of Makarychev–Vyugin §3
by relaxing the HBK coprimality constraint (their Lemma 3: `n·A·B ≤ t`) that
locks the method at `N ≤ C s^{2/3}`. **Outcome: no measurable gain past
`s^{2/3}` on small cases; the obstruction is ledger-level and survives even
when Lemma 3 is dropped for this conic. The density term `s²/p` in Corvaja–
Zannier never becomes available from a Ψ = Φ(x, xᵗ, yᵗ) argument.** Script:
`experiments/targetE_conic_density_aware.py`.*

## Setup (recap)

`N(u,v) = #(μ_s × μ_s ∩ C_{u,v})`,
`C_{u,v}: r² + r r' + r'² − u(r+r') + v = 0` (fixed leading form, disc −3).
At prize `s ≍ √p`, truth is `N = O(1)` (tracks `s²/p`); Weil gives `O(√p)`;
CZ / Stepanov give `O(s^{2/3})`. CZ already writes

  `N ≤ max(C s^{2/3}, C' s²/p)`;

at prize the max is the Stepanov branch. A density-aware method is exactly one
that makes the second branch win (or replaces the max by something ≤ `s²/p ·
polylog`).

Standard Stepanov: `Ψ(x,y) = Φ(x, xᵗ, yᵗ)` with `t = s`, coefficient box
`(A,B,C)`, vanishing order `D` along `P = 0`, Bézout
`N ≲ (A+(B+C)t)/D`, existence `ABC ≳ D·A + D²`, and **Lemma 3**: `AB ≤ t`
to guarantee `P ∤ Ψ`. Under `AB ≤ t` the optimum is exactly `N ≤ C s^{2/3}`.

## The attempt: drop Lemma 3 for this conic

**Hypothesis.** Lemma 3 is a *sufficient* coprimality test for a generic
irreducible `P`. For the *specific* disc-(−3) collision conic, maybe `P ∤ Ψ`
still holds in the regime `AB > t`, unlocking parameter choices whose Bézout
bound sits below `s^{2/3}` (toward the density term).

**Probe** (`experiments/targetE_conic_density_aware.py`):

1. **Density ladder.** Across `ρ = s/√p ∈ [1,5]`, compare `max N` to `s²/p`
   and `s^{2/3}`. At `ρ = 1`, `max N / (s²/p) ∈ [8,13]` (flat-ish) while
   `max N / s^{2/3} ∈ [1.1, 1.7]` and drifts down with `s` — truth hugs density,
   not the Stepanov ceiling.
2. **Eval / jet kernel with `AB > t`.** For extremal `(u,v)`, build the
   evaluation (and order-`≤2` jet) matrix of the monomials `x^{a+bt} y^{ct}`
   on `μ_s² ∩ C`, compute the `F_p`-kernel, and test whether a nonzero kernel
   vector specialises to a `Ψ` with `P ∤ Ψ` (exact division in `F_p[x,y]`).
3. **Ledger.** Ask whether any `(A,B,C,D)` with `AB > t` can satisfy
   `ABC ≳ D² + D A` and `(A+(B+C)t)/D < s^{2/3}`.

## Results

### No gain past `s^{2/3}` (measured)

On all tested prize-ish pairs `(p,s) ∈ {(101,10),(101,20),(257,16),(401,20)}`:

| regime | typical pred. Bézout | vs `s^{2/3}` |
|---|---|---|
| control `AB ≤ t`, `D ~ s^{1/3}` | 28–60 | ≫ `s^{2/3} ≈ 5–7` (D=1–3 proxy; full MV recovers `~s^{2/3}`) |
| `AB > t`, `D = 1` | 64–124 | much worse |
| `AB > t`, `D = 3` (need `D ≥ 22–28` for a formal `< s^{2/3}`) | 37–71 | still ≫ `s^{2/3}` |

No run produced a Bézout prediction below `s^{2/3}`. The `*** BELOW s^{2/3} ***`
flag never fired.

### Lemma 3 is not necessary — but that does not help

In every `AB > t` probe, the kernel contained **coprime** vanishers
(`kern_coprime ≥ 7`, typically 12). So for this pencil, Lemma 3 is strictly
stronger than needed: `P ∤ Ψ` holds well beyond `AB ≤ t`.

The obstruction is not coprimality. It is the **coefficient / degree ledger**.

### Ledger obstruction (even without Lemma 3)

To push Bézout below `s^{2/3}` with the beyond-Lemma-3 shape `A = t+1`,
`B = C = k = O(1)` (minimal `AB > t`):

- specialised degree `deg ≳ (2k−1) t`,
- need `D ≳ 2·deg / s^{2/3} ≍ s^{1/3}`,
- coefficient budget required `≳ D² + D·A ≍ s^{4/3}` (the `D·A` term),
- coefficients available `ABC ≍ k² s`.

Since `s^{4/3} ≫ s` for large `s`, the budget **never clears** — checked
explicitly up to `s = 10⁶`. Crossing Lemma 3 with `A ~ s` makes the degree
large enough that the vanishing order needed for a sub-`2/3` bound costs more
linear conditions than the extra coefficients can pay.

Under Lemma 3 (`AB ≤ t`) the same ledger saturates at `s^{2/3}` and
**provably cannot** reach `O(1) = s²/p` (`targetE_stepanov_ceiling.md`).
Without Lemma 3, for the natural beyond-boundary boxes, it still cannot reach
below `s^{2/3}`. Density `s²/p` / the ambient `p` never appears in either
ledger.

### Why Frobenius does not inject `p` either

At the `2/3`-optimum, specialised degree is `≍ s^{4/3}`. At prize
`s ≍ √p` this is `p^{2/3} < p`, so `X^p − X` reduction does not truncate the
auxiliary. Reduction would kick in only for `s ≳ p^{3/4}` — past the CZ
validity edge, where the density branch of CZ already dominates anyway.

## Precise obstruction

> **Obstruction.** Any auxiliary of shape `Ψ = Φ(x, x^s, y^s)` has degree cost
> linear in `s` per `y`-frequency and a coefficient count that, under the
> natural coprimality / jet constraints, optimises at `N ≤ C s^{2/3}`. Relaxing
> HBK’s `AB ≤ t` for the collision conic (which *is* valid empirically) does
> not change the optimum: the `D·A` term blocks every beyond-boundary box
> from a sub-`2/3` Bézout. The ambient density `s²/p` is invisible to this
> shape of auxiliary.

This sharpens `targetE_stepanov_ceiling.md` and `targetE_density_aware_attempt.md`
(Route 1–3): the barrier is not merely “coefficient-blind,” but specifically
that **the only density handle in CZ (`s²/p`) is external to Stepanov**, and
no local modification of the MV §3 box reaches it.

## Minimal modification that would beat `s^{2/3}`

Need an auxiliary whose **degree cost scales with the index `d = (p−1)/s`**
(or otherwise with `p`), not only with `s`. Candidates:

1. **Dual-frequency / Kummer form.** Parametrize subgroup membership via
   `r = X^d`, work in the `X`-coordinate with frequencies of cost `d` at
   prize `d ≍ s` — same cost, unless a mixed `(s,d)` basis can be shown to
   have effective degree `min(s,d)` after Frobenius. (Route 1 of the earlier
   note is the pure `d`-power substitution and returns Weil; a *Stepanov* in
   `X` with controlled genus/degree is the missing piece.)
2. **Pencil-averaged Stepanov** with a large-values exponent `k > 2.4` on
   `{N(u,v)}` — already capped near `s^{18/5}` for `R_3`
   (`targetE_stepanov_average_orbit.md`); not a per-conic gain past `s^{2/3}`.
3. **Replace `max(s^{2/3}, s²/p)` by the density branch at `ρ ≤ 1`**, by proving
   that GV/CZ-extremal configurations (size `≍ s^{2/3}`) cannot occur for
   *this* pencil when `s ≤ √p`. That is a structural lemma about the
   disc-(−3) family, not an auxiliary-polynomial tuning.

## Best next lemma — status update

The extremal-incompatibility lemma was probed in
`notes/targetE_extremal_incompatibility.md`:

- **`3|s`:** `max N = 2s` exactly at `ρ≈1` (cube triples) — Stepanov-scale,
  but classified; blanket “no extremals at `ρ≤1`” is false.
- **`3∤s` (prize / FFT):** `N/s^{2/3}` decays with fitted `δ≈0.39` on
  `s=2^v≤128`; `N/(s²/p)` stays in `[8,16]`. The restricted conjecture
  (`3∤s` ⇒ `max N = o(s^{2/3})` at `ρ≤1`) is live.

Why this lemma (not another Stepanov box): the present attempt shows the
`Ψ = Φ(x,x^s,y^s)` ledger has no room left; the only unused CZ ingredient is
the density branch, and the only unused structural fact is that the known
GV-extremals on this pencil at critical density are exactly the `3|s` cubes.

## Status

| item | status |
|---|---|
| density ladder: `max N` tracks `s²/p`, not `s^{2/3}`, at `ρ=1` | **[MEASURED]** |
| Lemma 3 not necessary for collision conic (`AB > t` still `P ∤ Ψ`) | **[MEASURED]** |
| sub-`s^{2/3}` Bézout from beyond-Lemma-3 boxes | **[NO]** — ledger `D·A ~ s^{4/3} ≫ ABC ~ s` |
| `O(1)` / density from any `Ψ=Φ(x,x^s,y^s)` | **[NO]** — same obstruction as `targetE_stepanov_ceiling.md` |
| Frobenius truncation injects `p` at prize | **[NO]** — deg `s^{4/3} = p^{2/3} < p` |
| best next lemma: extremal-incompatibility / drop CZ’s `s^{2/3}` branch at `ρ≤1` | **[OPEN]** — posed |

## Relation to prior notes

- Does **not** reopen Routes 1–3 of `targetE_density_aware_attempt.md` (those
  remain dead).
- Sharpens `targetE_stepanov_ceiling.md`: the ceiling is not just
  “Lemma-3-locked,” but locked by the ledger even after Lemma 3 is removed
  for this `P`.
- Leaves standing the banked `R_3 ≤ C s^{11/3}` and the outreach statement in
  `conic_subgroup_problem.md`.
