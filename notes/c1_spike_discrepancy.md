# Spike lemma audit + discrepancy (D2) + moments (D3)

*2026-07-24. Script: `experiments/c1_spike_discrepancy.py`.
Parents: `c1_dp_quotient_census.md`, `c1_directions_review.md`. C1 [OPEN].*

---

## 1. Spike predicate — mostly tautological  [EMP+DERIV]

Recall `z_max=(N̄−λ)/√λ` and `z_pois=√(2 log N_z)`. By definition

    N̄ ≤ poisMax  ⟺  z_max ≤ z_pois.

So the empirical rule `F<1 ∧ z≤4.5 ⇒ N̄≤pois` splits as:

| regime | meaning |
|---|---|
| `z_pois > 4.5` (p ≳ 190) | `z≤4.5 ⇒ N̄≤pois` **always**, no use of F |
| `z_pois ≤ 4.5` (small p) | only non-tautological content |

On dens≥6 / ops≤2e8 (285 cells):

| zcut | cells with `z_pois>zcut` (tautology) | F<1 Exc with `z≤zcut` |
|---|---|---|
| 4.0 | 243/285 | none |
| 4.5 | 170/285 | none |
| 5.0 | 57/285 | **`(24,7,73)`** (`z=4.72`) |

**Contentful band** `z_pois<4.5`: 109 F<1 cells, **unique** Exc_max =
`(24,7,73)` with `z−z_pois=0.58` (`z/z_pois=1.14`).

Large-p soft Exc (`p=449,673,…`) all have `z>z_pois>4.5`, so they are
excluded by `z≤4.5` automatically — the cut does not “detect” them; it only
avoids claiming them.

### Verdict

`F<1∧z≤4.5⇒max OK` is **not a new analytic lever**. It is poisMax plus a
fixed numerical cut that (i) is vacuous on most of the prize band and
(ii) reduces on small `p` to “the only Fano condensate is `(24,7,73)`,”
already known from the C-bound census.

**Do not promote to a lemma to prove as stated.** Keep the contentful
small-`p` fact: among F<1 cells with `z_pois<4.5`, Exc_max=`{(24,7,73)}`.

---

## 2. (D2) Angular discrepancy  [EMP]

Axis worst-coset star discrepancy `D*` vs `L` / `K_eff`:

| signal | corr with axis `L` (12 key cells) |
|---|---|
| `D*` | **0.35** (weak) |
| near `θ=½` (phase −1) | −0.36 (does not mark ★) |
| ET proxy `max\|π_k\|/N` | **0.78** |
| `P=max\|π_k\|` | 0.61 |
| `K_eff` | 0.97 |

★ has `D*=0.196` — same ballpark as liquids (`0.18–0.23`) and below FALSE
`(24,12,193)` (`0.25`). Star discrepancy does **not** separate diseases.

Erdős–Turán reduces discrepancy control to exponential sums `|π_k|`, which
is already the Newton input. **(D2) as geometric D* is a dead end;** the
live form is bounding Newton accumulation along `(π_k)`, already in the
P1 / Gauss-sum lane.

---

## 3. (D3) Moment ladder  [EMP]

Bound `N̄ ≤ λ + (N_z m_{2k})^{1/(2k)}`. At ★ and all soft Exc / FALSE
tested, some `k` certifies `N̄` — but the bound is **strictly weaker than
poisMax** on Exc cells (`(λ+t)/pois ∈ [1.05, 3.2]` at `k=4`). Does not
restore `N̄≤poisMax` where it fails. On liquid `(24,8,73)`, `k=4` can beat
pois (`0.986`) while still `≥N̄` — useful for liquids only.

---

## 4. Directional reset

| item | status |
|---|---|
| spike `z≤4.5` lemma | **[REFUTE]** as nontrivial target (tautology) |
| small-`p` Fano Exc = `{(24,7,73)}` | **[EMP]** keep |
| D2 star discrepancy | **[REFUTE]** weak; collapses to `|π_k|` |
| D3 moment ladder vs poisMax | **[REFUTE]** for Exc; OK as soft upper bound |
| P1 Newton maj | dual lemma only (`c1_newton_majorant.md`) |

**Remaining P0 for prize-range max:**

1. Classify / bound the **large-C near-FALSE soft** family (`F∈[0.9,1)`,
   `z>z_pois`) — likely the same mechanism as FALSE with F slightly under 1.
2. Treat classical SOFT_B `(24,7,73)` as a singleton off-axis orbit spike
   (high `var_frac`) — needs orbit-height EV law, not axis Newton.
3. Honest baseline: state theorems on `pois_orb` (★ already Exc_orb).

C1 [OPEN].
