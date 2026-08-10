# THE TWO-SIDED LP COLLAPSES TO THE PACKING BOUND. Measured exactly (rational arithmetic, no
# floats) at `n = 8, 16, 32, 64, 128, 256`, `ρ = 1/2`, `q ∈ {7,8,9,17,49,64,81,97,193,257}`:
# **`LP₂ = LP₁ = C(n,k)/C(n−d,k)` for every `d ≤ n−k`, and constraint (iii) carries ZERO dual
# weight in every single case at `ρ = 1/2`.** The LP value does not depend on `q` at all. Overshoot
# over `max(annealed, construction, brute-force Λ)` is **`Θ(n)`, not `o(n)`** — at the prize
# `2^{1013968.7}` against `2^{123.17}`, i.e. **`1,013,845.5` bits `= 0.9669·n`.**
# Two banked claims are contradicted head-on (details in §4 and §9), and one is confirmed (§7).

*Experimentalist's measurement round. Every number below is computed, exactly, by code in
`experiments/`; nothing is asserted from a formula that was not evaluated. Agent's work — **not
vouched by the orchestrator**. Where a measurement contradicts a banked claim it is flagged
**CONTRADICTS** and not smoothed.*

Code: `experiments/two_sided_lp.py` (exact two-phase simplex, Fractions, Bland),
`experiments/lp_report.py`, `experiments/lp_iii_scan.py`, `experiments/certify_lp.py`,
`experiments/vertex_check_largeN.py`, `experiments/brute_lambda.py`,
`experiments/hillclimb_lambda.py`, `experiments/summary_task1.py`,
`experiments/skeleton_n_independence.py`. Logs: `.summary1.log`, `.cert.log`, `.vertex.log`,
`.skel.log`, `.scan16.log`, `.lp32.log`, `.lp64.log`, `.bf16.log`, `.hill16.log`.

---

## 0. METHOD AND THE FLOAT CALIBRATION — floats lie from `n = 16` onward

Exact two-phase simplex over `Fraction`, Bland's rule, artificial columns retained so the optimal
basis inverse (hence the dual `ν`) is read off exactly. Cross-check against `scipy` HiGHS on
row-normalised data (row `j` divided by `K_j(0)`):

| cell | max relative error of float LP vs exact | verdict |
|---|---|---|
| `n=8, k=4, q=9` | `1.0 × 10^{−15}` (all `d`) | float is trustworthy |
| `n=16, k=8, q=17` | `1.0 × 10^{+1}` (at `d=6`), one outright `nan` at `d=14` | **float is wrong by a factor 11** |
| `n=16, k=8, q=97` | `2.3 × 10^{+7}` (at `d=3`: exact `2^{3.322}` vs float `2^{27.748}`) | **float is wrong by 24 bits** |

Conditioning measured: dynamic range `max|K_j(w)| / min_{≠0}|K_j(w)|` is `2^{24}` at `n=8`,
`2^{64}` at `n=16`, `2^{210.7}` at `n=32`, `2^{485.4}` at `n=64`. **Every number in this note is
exact rational.** Any future work on this LP that uses floats above `n = 8` is producing noise.

## 1. THE HEADLINE — the two-sided LP *is* the combinatorial packing bound

> **Measured, exactly, in every cell at `ρ = 1/2`:**
> **`LP₂(n,k,q,d) = LP₁(n,k,q,d) = C(n,k)/C(n−d,k)` for all `0 ≤ d ≤ n−k`.**

`LP₂` = two-sided (constraints (i)+(ii)+(iii)); `LP₁` = one-sided (drop (iii)). Certified two ways:

- **Dual, and this half is a PROOF for all `n,k,q,d`.** `F(w) = C(n−w,k)/C(n−d,k)` is a polynomial
  of degree `k` in `w`, so its Krawtchouk expansion terminates at `K_k`: I verified in exact
  rationals that `ν_j(F) = 0` for **every** `j > k` (`certify_lp.py`, `dual_nu_hi_all_zero True`).
  It is a majorant of `1_{[0,d]}` on the grid, and `E[F] = C(n,k)q^{−k}/C(n−d,k)`. Hence the
  `Σ_{j>k}A_j^⊥|ν_j|` penalty of the sharpest available certificate is **exactly zero**, and
  `LP₂ ≤ C(n,k)/C(n−d,k)` unconditionally.
- **Primal.** The simplex vertex, checked exactly against (i),(ii),(iii),`b ≥ 0` and shown to
  attain the same value — zero duality gap, verified in `Fraction` arithmetic at
  `(n,k,q,d) = (8,4,9,{0,3}), (16,8,17,{6,7}), (16,8,97,7), (32,16,97,{12,14}), (32,16,193,15),
  (64,32,193,{28,30})`. **ALL CERTIFICATES VALID: True.**
- **Pushed to `n = 256` without the simplex.** Complementary slackness against `F` forces the
  primal support into `S = {d} ∪ {n−k+1,…,n}` — exactly `k+1` nodes against the `k+1` equalities
  (i)+(ii), a square system. Solved exactly: `b ≥ 0` **True**, (iii) violations **none**,
  objective `= C(n,k)/C(n−d,k)` **True**, at `n=64, q=193 (d=28,30,31)`,
  `n=128, q=257 (d=56,60,62)`, `n=256, q=257 (d=120,124,126)` [`experiments/lp_data/vertex.log`].

> **Consequence, and it is the whole answer to the delegated question: the LP value does not depend
> on `q` at all.** `q` enters the program only through `A_j^⊥`, i.e. only through (iii), and (iii)
> is inert. `LP₂(32,16,97,12) = LP₂(32,16,193,12) = 124062` exactly.

## 2. IS ANY `j > k` CONSTRAINT ACTIVE? — **No, never, at `ρ = 1/2`.**

The orchestrator asked to be told immediately if (iii) does no work. **It does no work.**

- `ν_j = 0` for all `j > k` in **every** cell and **every** `d` at `ρ = 1/2`:
  `(n,k) = (8,4)` with `q ∈ {7,8,9,17,64}`, `(16,8)` with `q ∈ {17,49,81,97,257}`,
  `(32,16)` with `q ∈ {97,193}`, `(64,32)` with `q = 193`, plus `(6,3,7)`, `(10,5,11)`, `(12,6,13)`.
  That is **208 exactly-solved (cell, `d`) pairs at `ρ = 1/2`, zero exceptions.**
- The (iii) constraints are frequently *saturated* (`|B̂_j| = N·A_j^⊥` at `d = 0` for all `j>k`) but
  saturated **with zero price** — the optimum sits on their boundary without being cut by them.
  Saturation is not activity; the dual weight is the test, and it is `0`.
- **Where (iii) does bite:** only at high rate with small `q`. Measured exceptions, all outside the
  prize's rate: `(8,6,7)` at `d ∈ {1,2,4,6}` (largest effect: `d=1`, `LP₂ = 2^0 = 1` against
  `LP₁ = 2^2 = 4`, i.e. **2 bits**, dual weight on `j = n = 8`); `(8,6,9)` at `d=1` (`0.35` bits);
  `(10,8,11)` at `d=1` (`0.55` bits); `(12,9,13)` at `d=2` (`0.03` bits); `(12,10,13)` at `d=1`
  (`0.72` bits); `(6,4,7)` at `d=1` (`0.14` bits). Every one is `ρ ≥ 2/3`, `d ≤ 2`, and worth
  `≤ 2` bits.

> **The MDS dual-weight constraint is not "where `q` enters" — it is inert at `ρ = 1/2`. The
> two-sided LP and the one-sided LP are the same program.**

## 3. THE OVERSHOOT IS `Θ(n)`, NOT `o(n)`

Because `LP = C(n,k)/C(n−d,k)` is `q`-free while the benchmarks are not, the gap grows linearly in
`n` at fixed rung `u` (radius `d = n(1−ρ) − n/u`) and fixed field:

| `q` | `u` | `n=16` | `n=32` | `n=64` | growth |
|---|---|---|---|---|---|
| `97` | `8` | `6.575` bits | `15.336` bits | — | ×2.33 per doubling |
| `193` | `8` | — | `15.336` bits | `32.887` bits | ×2.14 per doubling |
| `193` | `16` | — | `8.377` bits | `15.440` bits | ×1.84 per doubling |

(entries are `log₂LP₂ − log₂max(annealed, construction over `F_q`)`.) **The construction count at
fixed `u` and `q` is `n`-independent (measured: `3` at `u=8, q=97` for both `n=16` and `n=32`);
the LP value is not.** Extrapolated to the prize (`n = 2^{20}`, `ρ = 1/2`, `d = 520192`), computed
directly:

| `u` | `d` | `log₂ LP₂ = log₂ C(n,k)/C(n−d,k)` | `log₂` construction | **overshoot** | as fraction of `n` |
|---|---|---|---|---|---|
| `64` | `507904` | `942651.32` | `28.16` | `942623.16` | `0.8990 n` |
| `128` | `516096` | `987511.08` | `59.67` | `987451.41` | `0.9417 n` |
| **`256`** | **`520192`** | **`1013968.69`** | **`123.17`** | **`1013845.52`** | **`0.9669 n`** |
| `512` | `522240` | `1029228.09` | `250.67` | `1028977.42` | `0.9813 n` |

`1013968.69` reproduces the banked packing figure `2^{1013970}` (`ORCH_the_descent.md` §4) to
`1.3` bits. Annealed at the prize is `2^{−56.49}` (recomputed here; banked `2^{−56.5}` ✓).

> ### DECISION VALUE, stated plainly.
> **The LP as stated does not track `max(annealed, construction)` to `o(n)`. It overshoots by
> `0.967 n` bits at the prize point.** It is not "off by a constant factor in the exponent" — the
> LP exponent is `Θ(n)` where the conjectured truth is `O(1)`. **The master conjecture does not
> follow from this linear program, and no strengthening confined to `|S_j(f)| ≤ A_j^⊥` will change
> that, because that constraint is already inert.** This is the cheap negative the round was
> designed to buy, and it is bought.

## 4. **CONTRADICTS `ORCH_the_spectral_form.md` §5 — no-go 2 is FALSE**

Banked: *"the one-sided Delsarte LP is vacuous — it permits `Λ ≈ |𝒞|/2`, `log₂Λ ≤ Qk − 1`."*

Measured, exactly:

| cell | `d` | `LP₁` (exact) | `N/2` | ratio `LP₁/(N/2)` |
|---|---|---|---|---|
| `8,4,9` | `0` | **`1`** | `3280.5` | `2^{−11.68}` |
| `8,4,9` | `3` | **`14`** | `3280.5` | `2^{−7.87}` |
| `16,8,17` | `0` | **`1`** | `3.49×10^9` | `2^{−31.70}` |
| `16,8,17` | `7` | **`1430`** | `3.49×10^9` | `2^{−21.22}` |
| `64,32,193` | `30` | **`2^{51.54}`** | `2^{241.96}` | `2^{−190.42}` |

**The one-sided LP is not vacuous. It equals the packing bound exactly, and at `d = 0` it equals
`1` — the exact truth.** The banked argument fails because the configuration "mass `M` at `w=0`,
remainder above `δn`" must satisfy `k` *simultaneous* equalities `Σ_w B_w K_j(w) = 0`,
`j = 1..k`, not one; a single ratio `K_j(w_0)/K_j(0) = −M/(N−M)` cannot hold for all `j ≤ k`.
The bound `|K_j(w)| ≤ K_j(0)` is true but far too lossy to conclude `M ≤ N/2`.

Note the internal inconsistency this resolves: §5 of the same note *derives* the degree-`k` test
polynomial and correctly prices it at the packing bound, then separately asserts vacuity. The
former is right; the LP optimum over **all** degree-`k` majorants is exactly the packing bound, not
more.

## 5. SECOND CONTROL — `LP(d = 0)`, where the truth is known exactly

> **`LP₂(d=0) = LP₁(d=0) = 1` exactly, in every cell.** Overshoot at `d = 0`: **`0.00000` bits.**

The relaxation is *tight* at the one point where `Λ = 1` is known. Cells verified: `(8,4,q)` for
`q ∈ {7,8,9,17,64}`; `(16,8,q)` for `q ∈ {17,49,81,97,257}`; `(32,16,97)`, `(32,16,193)`,
`(64,32,193)`; also `(6,3,7)`, `(10,5,11)`, `(12,6,13)`, `(8,2,9)`, `(8,6,9)`. **This single number
calibrates the relaxation as honest, not loose-by-construction — the `Θ(n)` overshoot at the prize
radius is a genuine feature of the radius, not a defect of the encoding.**

## 6. BRUTE-FORCE `Λ` — exact at `n = 8`, and the LP is *tight* at and above capacity

Exhaustive over all `q^{n−k}` cosets (`brute_lambda.py`), `n=8, k=4, q=9` (`μ_8 = F_9^*`,
`9 ≡ 1 mod 8`), all `d = 0..8`, full weight distribution:

| `d` | `0` | `1` | `2` | `3` | `4` | `5` | `6` | `7` | `8` |
|---|---|---|---|---|---|---|---|---|---|
| **`Λ` (exact, exhaustive)** | `1` | `1` | `1` | **`8`** | `70` | `449` | `1470` | `4033` | `6561` |
| **`LP₂`** | `1` | `2` | `14/3` | **`14`** | `70` | `449` | `1470` | `4033` | `6561` |
| overshoot (bits) | `0` | `1.000` | `2.222` | **`0.807`** | `0` | `0` | `0` | `0` | `0` |
| annealed | `2^{−12.68}` | `2^{−6.66}` | `2^{−1.82}` | `2^{2.22}` | `2^{5.60}` | `2^{8.36}` | `2^{10.50}` | `2^{11.97}` | `2^{12.68}` |

> **The LP is EXACT at `d = 0` and at every `d ≥ n−k = 4` (capacity and beyond) — five of the nine
> radii, to the last bit.** It overshoots only strictly inside `0 < d < n−k`, and the worst
> overshoot at `n = 8` is `2.22` bits. **At `n = 8` the LP looks excellent; that is precisely why
> the `n`-scaling in §3 matters and why measuring one small cell would have been misleading.**

`n = 16, k = 8, q = 17` (`μ_16 = F_17^*`). Exhaustive is `17^8 = 6.98×10^9` cosets — infeasible.
Best `Λ` found by (a) the staircase words for every `u | 16`, (b) `20176` random cosets, (c)
coordinate hill-climbing with restarts:

| `d` | `4` (`u=4`) | `5` | `6` (`u=8`) | `7` (`u=16`) | `8` (capacity) |
|---|---|---|---|---|---|
| `Λ ≥` (best found) | `1` | `4` | `32` | `673` | `8762` |
| `LP₂` (exact) | `26` | `78` | `286` | `1430` | `12870` |
| overshoot `≤` (bits) | `4.700` | `4.285` | `3.160` | `1.087` | `0.554` |

Per-`f` weight distributions here are **exact**, via the identity `B_e = H[e]/C(n−e,k)` where
`H[e]` counts the `k`-subsets whose interpolant lands at distance `e` — valid for all `e ≤ n−k`,
so the whole sub-capacity regime is covered with no dedup and no approximation.

## 7. THE DUAL CERTIFICATE `F` — nonnegative, tight on exactly `k+1` points, and **no cliff**

The optimal dual is, in every cell and every `d ≤ n−k`, exactly

> **`F(w) = C(n−w,k) / C(n−d,k)`,  `ν_0 = E[F] = C(n,k)q^{−k}/C(n−d,k)`,  `ν_j = 0` for `j > k`.**

Read off at `n=8,k=4,d=3`: `F = (14, 7, 3, 1, 1/5, 0, 0, 0, 0)`; at `d=4`: `(70,35,15,5,1,0,0,0,0)`.

- **Nonnegative on the grid: YES**, in every cell, every `d` (`F ≥ 0 everywhere: True` throughout).
  The escape route of §5 of `ORCH_the_dual_certificate.md` (`F < 0` above `d`) is **not** taken by
  the optimum.
- **Crosses `1` exactly at `w = d`**, by construction of the normalisation; `F(w) > 1` strictly
  below and `F(w) < 1` strictly above.
- **CONFIRMS the free-frequency / `ρ` prediction.** Number of tight pointwise constraints
  `F(w) = 1_{w≤d}`: `5` at `n=8`, `9` at `n=16`, `17` at `n=32`, `33` at `n=64` — i.e. **exactly
  `k+1 = ρn+1`**, against the prediction "roughly `ρ(n+1)`" (`4.5, 8.5, 16.5, 32.5`). The tight set
  is exactly `{d} ∪ {n−k+1,…,n}`. §2 of the dual-certificate note is right on the nose.
- **CONTRADICTS the cliff prediction of `ORCH_the_dual_certificate.md` §5.** Banked:
  `F(d+1) ≤ 2^{−71.5}`, `F(d+2) ≤ 2^{−327.5}` — "the certificate must fall off a cliff". The
  optimal certificate's decay is **`F(d+1)/F(d) = (n−d−k)/(n−d)` — one polynomial factor per
  step**, not a field's worth. At `n=8,k=4,d=3`: `1/5 = 2^{−2.32}`. At the prize:
  `(n−d−k)/(n−d) = 4096/528384 = 2^{−7.01}`, i.e. `7` bits per step against the `256` bits per step
  the budget requires. **This is not a contradiction of the §5 *derivation* — it is the reason the
  LP fails.** §5 says any *within-budget* nonnegative majorant must fall `256` bits per step; the
  measurement says **no degree-`≤k` majorant can do that**, its decay is capped at
  `(n−d−k)/(n−d)`, and since (iii) is inert there is nothing else in the program to pay for a
  steeper fall. **The absence of a smoothing scale and the inertness of (iii) together are exactly
  what makes the LP value `Θ(n)`.**
- **Which `ν_j` for `j > k` are nonzero: none.** (§2.)

## 8. PRIMAL SHAPE

Two-point-plus-bulk, and identically so in every cell:

> **`supp(B) = {d} ∪ {n−k+1, …, n}` — exactly `k+1` points; `B_d = C(n,k)/C(n−d,k)` carries the
> *entire* objective, and the remaining mass `1 − B_d/N` sits at the top `k` weights.**

Measured supports: `n=8,d=3`: `{3,5,6,7,8}`; `n=16,d=0`: `{0,9,…,16}`; `n=32,d=17`: `{0,17,…,32}`;
`n=64`: `{d} ∪ {33,…,64}`. Not spread — a single low-weight atom plus a near-capacity bulk. The
`k+1` support points against the `k+1` equalities (i)+(ii) make the vertex a square, uniquely
determined **quadrature rule**: `B/N` is the unique measure on those `k+1` nodes matching the first
`k` moments of `Bin(n,(q−1)/q)`. Its positivity (verified to `n=128`) is the whole content of
`LP = packing`.

## 9. **CONTRADICTS the construction benchmark at small `q`** — `Λ_u = C(u/2−1, ρu/2)` is char-0 only

The staircase count is `max_c #{S ⊆ μ_u : |S| = ρu+1, Σ_{α∈S}α = c}` over `F_q`. Computed exactly
by DP over `F_q` (`brute_lambda.staircase_count`):

| `n` | `q` | `u` | `d` | **`F_q` count (exact)** | banked char-0 `C(u/2−1,u/4)` | `C(u,u/2+1)/q` |
|---|---|---|---|---|---|---|
| `8` | `9` | `8` | `3` | **`8`** | `3` | `6.2` |
| `16` | `17` | `8` | `6` | **`4`** | `3` | `3.3` |
| `16` | `17` | `16` | `7` | **`673`** | `35` | `672.9` |
| `16` | `97` | `16` | `7` | **`144`** | `35` | `117.9` |
| `32` | `97` | `32` | `15` | **`5832207`** | `6435` | `5832193.0` |
| `64` | `193` | `64` | `31` | **`9207720601376044`** | `300540195` | `9207720601375868.0` |

At small `q` the count is the **pigeonhole/collision term `≈ C(u,ρu+1)/q`**, which swamps the
char-0 combinatorics. The two cross at `q ≈ 2^{u/2+1}`; at the prize `u = 256` needs
`q ≫ 2^{129}`, and `q = 2^{256}` is comfortably past it, so **the banked `C(127,64) = 2^{123.17}`
is correct at the prize** — but **it is not the right benchmark at any computationally reachable
scale**, and any small-`n` experiment that compares against `C(u/2−1,ρu/2)` is comparing against
the wrong number. §3 and §6 above use the `F_q` count throughout. *(At `n=8,k=4,q=9,u=8` the `F_q`
count `8` equals the exhaustive maximum `Λ = 8` exactly — the staircase is optimal there.)*

Also measured, and worth banking: at `n=16, q=17, u=8` the staircase word's coset contains `26`
elements at weight `≤ 6` while only `4` of them are "extra zeros form a full coset". **The coset
construction's members are a strict subset of the list at its own radius** — relevant to
`ORCH_the_descent.md` §2, which is careful to say "the coset construction is the case where…",
but the count `C(u/2−1,ρu/2)` is a lower bound on `Λ_u`, not an equality.

---

# TASK 2 — the analytic skeleton's `n`-independence: **CONFIRMED**; the `u_c` gap: **Stirling was right, `268` is wrong**

## 10. `n`-independence of `u*` and `δ*`

`ρ = 1/2`, phase boundary `ε* = |𝔽|^{−1/2}` so `β = Q/2` and `min(Q,2β) = Q`. `u*` computed as the
largest dyadic `u | n` with `max(L_exact(u), A(n,u,Q)) ≤ β`, where `L_exact(u) = log₂C(u/2−1,u/4)`
(**exact binomials**) and `A(n,u,Q) = log₂C(n, n/2−n/u) − (n/u)Q` (**exact binomials for
`n ≤ 2^{15}`, lgamma above**).

| `Q = log₂|𝔽|` | `β` | `u*` at `n=2^{10}` | `2^{12}` | `2^{14}` | `2^{20}` | `δ* = 1/2 − 1/u*` | invariant? |
|---|---|---|---|---|---|---|---|
| `8` | `4` | `8` | `8` | `8` | `8` | `0.3750000000` | **YES** |
| `16` | `8` | `16` | `16` | `16` | `16` | `0.4375000000` | **YES** |
| `24` | `12` | `16` | `16` | `16` | `16` | `0.4375000000` | **YES** |
| `32` | `16` | `32` | `32` | `32` | `32` | `0.4687500000` | **YES** |
| `64` | `32` | `64` | `64` | `64` | `64` | `0.4843750000` | **YES** |
| `128` | `64` | `128` | `128` | `128` | `128` | `0.4921875000` | **YES** |
| **`256`** (the prize) | `128` | `256` | `256` | `256` | `256` | **`0.4960937500`** | **YES** |

Master-formula prediction `u* = 2^{⌊log₂(min(Q,2β)/H(ρ))⌋}` gives `8, 16, 16, 32, 64, 128, 256`
for `Q = 8, 16, 24, 32, 64, 128, 256` — **the measured `u*` matches the formula in every case, and
is identical across four decades of `n` (`2^{10}` to `2^{20}`). The `n`-independence prediction of
`ORCH_the_analytic_skeleton.md` §1 is CONFIRMED as measured, over `7` field sizes × `4` lengths,
including the prize's own `(Q,β) = (256,128)` where it returns `δ* = 0.49609375` at every `n`.**
The annealed exponent at the prize entry comes out `A(2^{20}, 256, 256) = −56.492`, reproducing the
banked `2^{−56.5}` exactly. The binding ceiling is the **construction** one at every entry (the annealed exponent at
`u*` is hugely negative: `−47790` at `Q=8, n=2^{20}`; it is the *next* rung `2u*` whose annealed
exponent explodes to `+512428` that closes the ladder). **So the `n`-independence prediction of
`ORCH_the_analytic_skeleton.md` §1 is confirmed as measured, with the caveat that what enforces the
quantisation at these `Q` is the annealed ceiling at `2u*`, whose exponent is `Θ(n)` — the *floor*
`u*` is `n`-free but the *margin* is not.**

## 11. `u_c` reconciliation — **the banked `268` is wrong, and Stirling is not the culprit**

Solve `L(u) = 128`:

| method | `u_c` |
|---|---|
| Stirling `L(u) = u/2 − 1 − ½log₂(πu/4)` | **`265.7052`** |
| **exact binomial** `log₂ C(u/2−1, u/4)` via `Γ` | **`265.7106`** |
| banked | `268` |

> **Exact binomials move `u_c` by `0.0054`, not by `2.4`.** The Stirling form is accurate to
> `0.003` bits at `u ≈ 266` (`Stirling 128.1466` vs `exact 128.1439` at `u = 266`). At `u = 268`
> the exact value is `log₂C(133,67) = 129.1385`, which is **`1.14` bits over budget** — `268` is
> not the crossing under either method. **CONTRADICTS `ORCH_the_analytic_skeleton.md` §2's
> diagnosis that "the `2.4` gap wants the exact binomial rather than Stirling".** The `2.4` gap is
> not a Stirling artefact; wherever `268` came from, it is a different quantity. Nothing downstream
> moves (both floor to the dyadic `256`), but the banked constant should be corrected to `265.71`.

Spot checks of the same formula against banked values, exact binomials: `u=256 →
log₂C(127,64) = 123.1714` (banked `123.18`, Stirling `123.1743`); `u=512 →
log₂C(255,128) = 250.6728` (banked `250.67`). ✓

---

---

# TASK 3 — the descent, checked numerically at toy scale: **all three claims hold**

## 12a. `μ_16 → μ_4`, `4`-fold, over `F_17` (`experiments/descent_check.py`)

Scale map: prize `n=2^{20}, k=2^{19}, u=256` labels, `h=4096` fibre `→ RS[μ_256,128]` `4096`-fold;
toy `n=16, k=8, u=4` labels, `h=4` fibre `→ RS[μ_4,2]` `4`-fold. `ζ = 3` generates `μ_16 = F_17^*`;
labels `y_i = ζ^{4i} = (1,13,16,4)`; `|C'| = 289 = 17^2` ✓.

| claim (`ORCH_the_descent.md`) | test | result |
|---|---|---|
| §1 `e ∈ C ⟺ every `v_t = (ζ^{−it}ê_i(t))_i ∈ C'` | `300` random codewords | **`300/300` accepted** |
| | `300` uniform random words | **`300/300` verdicts agree with direct membership** |
| | `300` distance-`1` perturbations of codewords | **`300/300` correctly rejected** |
| §2 information-set lemma: no nonzero codeword vanishes on `u/2` full cosets | all `C(4,2)=6` subsets | **`0/6` carry one** ✓ |

## 12b. Are the construction's members exactly the `e_J` with a full extra coset? — **Yes, exactly, and they are a minority of the list**

At `n=16, k=8, q=17`, staircase word at `u=8` (`h=2`), radius `d = 6`:

> **`|{e ∈ f+C : wt(e) ≤ 6}| = 26`. Of these, exactly `4` have a zero-set that is a union of full
> `μ_2`-cosets. The staircase subset-sum count is `4`.**

So §2's identification is **exact**: the full-coset members are precisely the counted family, no
more and no fewer. But **the list at the construction's own radius is `6.5×` larger than the
construction** — `22` of the `26` have their extra zeros scattered rather than forming a coset.
`Λ_u = C(u/2−1,ρu/2)` (or its `F_q` refinement) is a **lower bound on `Λ`, not the value.** At
`u=16` (`h=1`) the test is vacuous (every set is a union of singleton cosets) and gives `673 = 673`.

---

---

## 13. Standing

**BIT-GAIN 0.0000.** No bound moves. What moves is that a proposed proof strategy is closed.

Owned this round (all measured, all exact): the identity **`LP₂ = LP₁ = C(n,k)/C(n−d,k)`** for
`d ≤ n−k`, with the `≤` half proved for all parameters by the degree-`k` certificate having
literally zero mass above `K_k`, and the `=` verified in exact rationals at
`n = 8,16,32,64,128,256`; the finding that **constraint (iii) carries zero dual weight at `ρ = 1/2` in
all 208 exactly-solved `ρ=1/2` cases**, so **the LP value is independent of `q`**; the consequent
**`Θ(n)` overshoot** — `0.9669 n = 1{,}013{,}845.5` bits at the prize; the **refutation of no-go 2**
(one-sided LP is `1` at `d=0`, not `|𝒞|/2`); **`LP(d=0) = 1` exactly** as the calibration point;
**exhaustive `Λ` at `n=8,k=4,q=9`** `= (1,1,1,8,70,449,1470,4033,6561)` with the LP exact at `d=0`
and all `d ≥ n−k`; best-found `Λ` at `n=16,k=8,q=17`; the **optimal dual `F(w) = C(n−w,k)/C(n−d,k)`**
with its nonnegativity, its exactly-`k+1` tight points (confirming the `ρ` degrees-of-freedom
prediction) and its **polynomial `(n−d−k)/(n−d)` decay** in place of the predicted cliff; the
**primal quadrature vertex** on `{d} ∪ {n−k+1..n}`; the **`F_q` staircase count** and the
demonstration that the char-0 `C(u/2−1,ρu/2)` is the wrong benchmark below `q ≈ 2^{u/2+1}`; the
**confirmation of `n`-independence** of `u*` and `δ*`; the **`u_c = 265.711` reconciliation**; and the toy-scale **verification of the descent** with the
quantified finding that the coset family is `4` of the `26` list elements at its own radius.

**Not claimed:** that `LP₂ = C(n,k)/C(n−d,k)` at `n = 2^{20}` — the `≤` is proved, the `=` is
verified only to `n = 256` and extrapolated beyond (the open point is positivity of the `k+1`-node
quadrature weights, which held in every case computed); that the best-found `Λ` at `n = 16` is the
maximum; anything about `ρ ≠ 1/2` beyond the small high-rate scan of §2; that the `n=16` descent
test at `u=4` transfers to `u=256` (same algebra, different instance).

**What I would do next, if asked:** the program's escape from §3 is not a better LP over the same
data — the data is exhausted. It is to add a constraint that is *not* implied by
`|S_j(f)| ≤ A_j^⊥`, i.e. cancellation in the dual character sum. `ORCH_the_dual_certificate.md` §6
anticipates exactly this and names `θ = 0.188`; the measurement says that branch is now the **only**
branch.
