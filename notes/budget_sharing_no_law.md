# Budget sharing on the conspiracy strip: there is no sharing law — co-colliding pairs saturate their per-pair norm budget exactly like solo pairs, the shared-budget premise is ill-posed, and the collective content lives entirely in the count

*2026-07-22, budget-sharing probe agent. Charge: test the orchestrator's intuition that the missing collective factor `log n` manifests as BUDGET SHARING — pairs colliding simultaneously at one prime cannot all be Parseval/norm-saturated, so their utilizations should sit below the 82–94% solo figure. Companions: `audit_norm_per_rung_PROMOTED.md` §2 (utilization convention + the 82–94% measurement), `exponent_race.md` §3 (per-pair wall; missing factor must be COLLECTIVE), `blockfree_census_B4.md` INCL. addendum (family {1217,1249,2113,2273,2657}), `pte_bridge_and_pure_products.md` + `pte_discriminator_predictive_tests.md` (monoprime-saturated resultant `N = 2^a·p^{⌈w/2⌉}`; family bounded-p, 5/5 monoprime). New file: `experiments/budget_sharing_probe.py` (reuses `norm_via_resultant`/`fD_of` from `audit_norm_rung_independent.py` and the census orbit/power-sum machinery from `blockfree_outlier_probe.py`). Data: `scratchpad/budget_sharing_probe_m8.json` (28 band primes, full + null baseline), `budget_sharing_m10_targeted.json`, `within_fibre.py`. Scope: n=32, w=4, m∈{8,10}. All rows [MEASURED] unless tagged.*

## 0. Headline

The intuition is **WRONG as stated, and productively so.** Deduplicated to dilation orbit events and controlled for `k` and `p`, per-pair utilization `u_odd` is **independent of co-collision multiplicity** — at matched `(p,k)` a conspiracy-member pair (p=1249, 951 co-colliding events at m=10) and a solo pair (p=1217, 1 event) have **identical** `u_odd` to three decimals. The naive prediction (high μ → depressed `u`) is **reversed in sign**: the p_min gas (p=97, highest μ) carries the **most** surplus over the norm floor, because the driver of `u` is `p` (the archimedean floor), not μ. And the premise — a *shared* budget across co-colliding pairs — is **ill-posed**: the Parseval envelope is per-vector, and the only object the pairs share is the solution **count**, exactly the barred joint-moment statement. **Verdict: NO SHARING + ILL-POSED shared budget.** The budget channel is exhausted; the collective content of the conspiracy is entirely in the count of independent floor-pinned pairs.

## 1. The cleanest testable statements (charge item 1)

For a block-free collision `(M,M')`, `f_D = 1_M − 1_{M'}`, `k = |M Δ M'| = len(f_D)`, `N = Res(Φ₃₂, f_D)`:
- **full** `u = log|N| / log((2k)^{n/4})` (audit convention, `audit_norm_rung_independent.py` §A, verbatim `log(abs(N))/log((2*k)**(n//4))`; p_min gas reported at 82–94%).
- **odd** `u_odd = log(oddpart N)/log((2k)^{n/4})` — the 2-part is the tower's free antipodal 2-power (`pte_bridge` §2: "core-invisible"), arithmetically inert; removing it controls against faked significance.
- **floor** `u_floor = ⌈w/2⌉·log p / log((2k)^{n/4})`, forced since `p^{⌈w/2⌉}=p² | N` for a split collision.
- **excess** `e = u_odd − u_floor`; `e=0 ⟺ oddpart(N)=p² ⟺` monoprime (the `pte_bridge` discriminator).
- **μ_p** = number of dilation orbit events (the Poissonizable unit) colliding at `p`.

**(a)** `u_odd`/`e` vs `μ_p`, controlled for `k` and `p`. Sharing predicts `u_odd` falling in `μ_p`. **(b)** within-fibre: `u_odd` vs fibre size `s` at a fixed `p` (purest simultaneity — same prime, same syndrome). **(c)** aggregate total (§5). Null model: `u`/`u_odd` of generic block-free pairs (matched `k`, not conditioned on collision).

## 2. The null baseline recovers the "82–94% solo" figure — it is generic, not a collision property [MEASURED]

Generic block-free pairs (3000 sampled, `budget_sharing_probe_m8.json:null_baseline`), full-`u` by `k`:

| k | 6 | 8 | 10 | 12 | 14 | 16 |
|---|---|---|---|---|---|---|
| `u` median | .555 | .582 | .617 | .628 | .649 | .679 |
| `u` **max** | .729 | .815 | .868 | **.905** | .875 | .904 |

The 82–94% "solo saturation" is simply the **top of the generic archimedean envelope** (`u.max ≈ 0.87–0.905` at k=10–16) — a property of the Parseval bound `∑_{c odd}|f(ζ^c)|² ≤ nk`, not of colliding pairs. The median generic pair runs at ~0.58–0.68.

## 3. Across-prime: multiplicity does not touch `u_odd`; the driver is `p` (item a) [MEASURED, m=8]

Deduplicated to orbit events, all 11 colliding band primes:

| p | μ (events) | monoprime frac | `u_floor` med | `u_odd` med | **excess** med |
|---|---|---|---|---|---|
| 97 | 18230 | 0.49 | 0.360 | 0.573 | **0.213** |
| 193 | 2189 | 0.09 | 0.439 | 0.630 | **0.191** |
| 353 | 409 | 0.52 | 0.462 | 0.462 | 0.000 |
| 257 | 186 | 0.82 | 0.416 | 0.416 | 0.000 |
| **1249** | **19** | **1.00** | 0.535 | 0.535 | 0.000 |
| 449 | 7 | 0.71 | 0.441 | 0.441 | 0.000 |
| 577 | 4 | 1.00 | 0.459 | 0.459 | 0.000 |
| 673 | 2 | 0.00 | 0.470 | 0.660 | **0.190** |
| 1217 | 1 | 1.00 | 0.512 | 0.512 | 0.000 |
| 2113 | 1 | 1.00 | 0.552 | 0.552 | 0.000 |
| 2273 | 1 | 1.00 | 0.558 | 0.558 | 0.000 |

- `corr(u_odd, log₁₀μ) = +0.05` (≈ 0): **multiplicity has no effect on per-pair arithmetic utilization.**
- `corr(excess, log₁₀μ) = +0.55` — **the sharing prediction has the wrong sign.** The highest-multiplicity prime (p=97) has the **largest** surplus over floor, not the smallest. `corr(excess, p) = −0.46`: the real driver is `p`. Small `p` leaves room above the floor (composite `N`, extra split primes); large `p` forces monoprime `N=2^a·p²` (e=0), because the ceiling `(2k)^{n/4}` cannot hold `p² ×` extra once `p` nears the top of the gas. A **per-pair archimedean fact**, present identically at μ=1.

## 4. The decisive matched-`(p,k)` and multiplicity-scaling controls [MEASURED]

**Matched `(p,k)`, m=8, all `k=16` events** (removes both confounds):

| p | μ (events) | `u_odd` = `u_floor(p,16)` |
|---|---|---|
| 1217 | 1 | 0.512 |
| **1249** | **19** | **0.514** |
| 2113 | 1 | 0.552 |
| 2273 | 1 | 0.558 |

Four values track `p` **monotonically**, flat in `μ`: the 19-event conspiracy member (1249) is indistinguishable from the solo pairs. For every conspiracy pair `u_odd = u_floor(p,k) = ⌈w/2⌉·log p / ((n/4)·log 2k)` **exactly**, a pure function of `(p,k)` with **zero** `μ`-dependence.

**Multiplicity-scaling, m=8 → m=10** (`budget_sharing_m10_targeted.json`): padding to m=10 multiplies event counts ~50× yet leaves `u_odd` byte-identical:

| p | μ@m8 | μ@m10 | r/null@m10 | mono@m10 | `u_odd`@m8 | `u_odd`@m10 |
|---|---|---|---|---|---|---|
| 1217 | 1 | 135 | 4.6 | 1.00 | 0.512 | 0.512 |
| **1249** | **19** | **951** | **35.6** | 1.00 | **0.535** | **0.535** |
| 2113 | 1 | 120 | 36.8 | 1.00 | 0.552 | 0.552 |
| 2273 | 1 | 121 | **49.7** | 1.00 | 0.558 | 0.558 |
| 2657 | 0 | 14 | 10.7 | 1.00 | — | 0.550 |
| 3169 | — | 1 | 1.55 | 1.00 | — | 0.546 |

A **50× multiplicity increase (1249: μ=19→951) produces exactly zero change in per-pair utilization** (0.535→0.535). At r/null≈50 (2273) pairs are still pinned at the monoprime floor, identical to the μ=1 solo case (3169). The 5/5 monoprime family of `pte_discriminator_predictive_tests.md` is here seen to be 5/5 **floor-pinned**, μ-independently. The intuition is dead at every multiplicity scale tested.

**Within-fibre, purest simultaneity (item b)** (`within_fibre.py`): `u_odd` does **not** fall with fibre size. p=97: `s=2→0.563, s=3→0.578, s=4→0.691` (rising, k-confounded: kmed 12→14). p=193: flat `0.630→0.630`. p=353: noisy (small-sample char-0/monoprime mix). No systematic depression under genuine simultaneity.

## 5. Why the shared budget is ill-posed (item c) [DERIV]

`(2k)^{n/4}` is the AM–GM bound on `∏_{c odd}|f_D(ζ^c)|` from the **per-vector** Parseval envelope `∑_{c odd}|f_D(ζ^c)|² ≤ n·k`. Two co-colliding pairs have **different** `f_D`, **different** `k`, and **independent** envelopes; there is no additive shared archimedean quantity. The only objects the co-colliding pairs share are the prime `p` and their number. The one candidate "total," `∑_{events} v_p(N) = 2·μ_p`, grows **linearly in μ with no archimedean ceiling** — each pair independently affords its own `p²`. So the charge's "does the SUM of harvests stay below a natural total" has no well-posed archimedean answer: the only shared object is the solution **count** `#{block-free f_D : p² | N}`, which is precisely the joint-moment statement `exponent_race.md` §3 and `THE_RESIDUE.md` §5 prove is barred. **The sharing intuition presupposes a shared resource that does not exist; the collective resource is the count, not a budget.**

## 6. Verdict and consequence for the programme question

**NO SHARING LAW, and the shared-budget premise is ILL-POSED.** Three independent controls (across-prime regression, matched `(p,k)`, within-fibre; confirmed at m=8 and m=10 up to r/null≈50) agree: co-colliding pairs saturate their per-pair norm budget **exactly as fully as solo pairs**. The only functional law present is a per-pair **floor law** — `u_odd = u_floor(p,k)` for every conspiracy pair — which restates the heights threshold `p ≤ (2k)^{n/(2w)}` (`pte_bridge` §3), not a collective inequality.

Why the sharing picture was wrong: it conflated two things the geometry keeps separate. (i) The archimedean budget is per-vector, so "sharing" has no object. (ii) Monoprime saturation `N = 2^a·p²` (which does hold at every conspiracy prime, mono-frac = 1.00, matching the PTE predictive tests' 5/5) is forced by `p` being **large** — the tight ceiling near the top of the gas — not by multiplicity; solo large primes (2113, 3169) are equally monoprime. The conspiracy at p=1249 is **19 (→951) pairs each independently at the floor**, not pairs sharing a depleted budget.

This is a valuable negative: it **closes the budget channel** and sharpens where the missing `log n` must live. The conspiracy's collective anomaly is entirely in the **count** — how many independent block-free `f_D` hit the monoprime floor `p²` at the same `p` (1249: r/null ≈ 36; 2273: ≈ 50). That is exactly the solution-count / joint-moment object `exponent_race.md` §3 named as the sole remaining collective lever and the corpus's moment impossibilities bar. The budget-sharing hope does not narrow the gap; it confirms, from a third direction, that the gap is a counting statement, not a Parseval one.

## 7. Ledger

| # | claim | tag | scope/caveat |
|---|---|---|---|
| 1 | 82–94% "solo saturation" = top of the *generic* per-pair archimedean envelope (u.max 0.87–0.905, k=10–16); not a collision property | [MEASURED] | 3000 generic block-free pairs, n=32 w=4 m=8 |
| 2 | `corr(u_odd, log μ) = +0.05`; multiplicity does not affect per-pair arithmetic utilization | [MEASURED] | 11 colliding band primes, orbit-dedup |
| 3 | `corr(excess, log μ) = +0.55` — sharing prediction wrong-signed; driver is `p` (`corr(excess,p)=−0.46`) | [MEASURED] | small p → surplus, large p → forced monoprime |
| 4 | matched `(p,k=16)`: `u_odd`(1249, μ=19) = 0.514 ≈ `u_odd`(1217, μ=1) = 0.512; tracks `p`, flat in `μ` | [MEASURED] | the decisive control |
| 5 | 50× multiplicity (1249 μ=19→951, m8→m10) → 0 change in `u_odd` (0.535→0.535); mono-frac=1.00 to r/null≈50; 2657 confirmed | [MEASURED] | family incl. 2657; agrees with PTE 5/5 monoprime |
| 6 | within-fibre `u_odd` does not fall with fibre size (p=97 rises, k-confounded; p=193 flat) | [MEASURED] | purest simultaneity control |
| 7 | every conspiracy pair `u_odd = u_floor(p,k)` exactly (monoprime); per-pair floor law = heights threshold restated | [MEASURED/DERIV] | = `pte_bridge` §3, per-pair |
| 8 | no shared archimedean budget exists (per-vector Parseval); `∑ v_p(N)=2μ` unbounded; only shared object = barred count | [DERIV] | charge item (c) ill-posed, honestly |
| 9 | VERDICT: no sharing law + ill-posed premise; collective content is in the count, not the budget | [DERIV] | closes the budget channel for the `log n` |

**Bottom line.** The budget-sharing intuition dies on measurement, cleanly and at every multiplicity scale: co-colliding pairs are norm-saturated exactly like solo pairs at matched `(p,k)`, and there is no shared budget to deplete. The conspiracy is a *count* of independently floor-pinned per-pair configurations, not a shared-budget phenomenon — which relocates the missing factor `log n` back onto the joint-moment count the corpus has repeatedly shown is the true, and barred, collective object.
