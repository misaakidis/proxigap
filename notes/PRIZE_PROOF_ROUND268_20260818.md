# THE PRIZE — ROUND 268 (measured + exact): **the exact ledger pass and the pinned-model measurement.** Exact arithmetic replaces every grade figure: **peak gap +3.32 bits at `ς = 41`, summed residual −5.64 bits** (allowance `2^{126.781}`, total exotic bound `2^{132.417}`); and the model measures the truth: **adversarial planted maximum = 12 = the kissing-catalogue value** (two independent experiments agree), against the determinacy-packing bound's 44 — the residual is, at model scale, **entirely bound-looseness, not adversary room**; landing: 0 in 120,000 (consistent with the corrected heuristic ≈ 0.2)

**2026-08-18.** R267 §4's own recommendation executed: the exact ledger first, the measurement
second (`prize_round268_ledger_20260818.py`).

---

## 1. The exact ledger (integer arithmetic, no Stirling anywhere)

Allowance `A = 2^{127} − C(128,64) = 2^{126.7811}`; masses `M_ς = C(128−ς, \frac{127−ς}{2})`
exact; bounds `= \min(\text{17-shadow}, \text{16-shadow pencil})`:

| `ς` | 33 | 35 | 37 | 39 | **41** | 43 | 45 | 47 | 49 | 51+ |
|---|---|---|---|---|---|---|---|---|---|---|
| gap (bits) | +1.27 | +2.21 | +2.86 | +3.23 | **+3.32** | +2.71 | +2.23 | +1.47 | +0.42 | closed |

> ### Peak **+3.32 at `ς = 41`**; total exotic bound `2^{132.417}` vs `2^{126.781}`: **summed residual 5.64 bits.** These numbers are now exact — the ±1.5 grade caveat is retired, and every prior figure (12.6 → 4.2 → 3.2) is superseded by +3.32/−5.64.

## 2. The pinned-model measurement (level 16, `π = 2`, binding size 5; `p = 977, 1153, 2081`)

- **Random fibers** (4500): planted-count max **1**; nonzero-fiber rate `0.1–0.2\%`, falling
  with `p`, exactly **0** at `p = 2081` — the truth at random nodes is empty, as everywhere.
- **Adversarial (menu) fibers**: planted-count max **12 at every prime** — *equal to the
  kissing-catalogue value* (`(3³−1)/2 − 1 = 12`, the `D₃`/cuboctahedron shell measured by the
  R252–253 census in a *different* experiment): **the planted extremal and the coincidence
  extremal coincide, cross-validating both.** Against the model's determinacy-packing bound
  **44**: the bound is `≈ 1.9` bits loose *even against the adversarial truth*.
- **Landing**: 0 in 120,000 samples of the determined family (the printed `(16/p)²` heuristic
  in the script mislabels; the correct expectation for full quintic splits over the sampled
  parameter boxes is `≈ 0.2` events — measured 0, consistent).

## 3. The interpretation, honestly bounded

At the model scale the entire gap between bound (44) and truth (12) is **looseness of the
determinacy-shadow universe** (shadows that never extend are charged as if they did), and the
true extremum is the catalogue — the torsion world the chain already owns. If the same holds
at prize scale, the +3.32/−5.64 residual is not adversary room but the same looseness, and
the sharpener is structural: a bound of the form *catalogue + generic-remainder* (the
generic-remainder measured at 0–1). What is *proved* at prize scale remains the exact ledger
of §1; the model licenses belief, not bits. The three standing paths are unchanged
(given-instance computation — the count is a geometric degree, 267-A; the model-to-prize
scaling ladder — levels 32/64 of this same measurement are cheap and queued; a fifteenth
idea), now with exact targets: **3.32 bits at `ς = 41`, 5.64 summed.**

## Fences

§1 is exact integer arithmetic (the two bounds and masses as displayed; the rung-2 and
trims of R266 not yet folded in — they are worth ≈ +0.5 and would move the summed residual to
≈ −5.1). §2's model is small (`π = 2` vs 16; level 16); the census-crossing validation
(12 = 12) is the strongest model-internal check available. The landing-heuristic mislabel in
the script's printout is corrected here, not in the artifact. **The prize is not proved. The
ledger is now exact to the bit: three point three two bits at skeleton size forty-one — and
the model, for whatever a model is worth, says those bits belong to the bound, not to any
adversary that exists.**
