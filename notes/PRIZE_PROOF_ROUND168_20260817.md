# THE PRIZE — ROUND 168: the naive fiber tower is loose by 2910× — relations do not independently make fibers, they must ALIGN; the sparse-Halász target sharpens to a max-clique bound on the small-relation Cayley graph

**2026-08-17.** Continuing R166/167's fiber tower: is the paper inequality
`max_λ N_m ≤ 1 + R(4m)` (`R(t)` = relations of norm² ≤ t) strong enough for rung 4? **No — and
the way it fails is the point.**

## 1. The measurement (n=32, p=1000033, relation shells by meet-in-the-middle)

| `m` | `4m` | `R(4m)` = relations ‖·‖²≤4m | `1+R(4m)` bound | **measured max fiber** | looseness |
|---|---|---|---|---|---|
| 2 | 8 | 0 | 1 | 1 | 1.0× |
| 3 | 12 | 80 | 81 | 1 | 81× |
| 4 | 16 | 560 | 561 | 2 | 280× |
| 5 | 20 | 3,088 | 3,089 | 3 | 1030× |
| 6 | 24 | 10,080 | 10,081 | 5 | 2016× |
| 7 | 28 | 23,584 | 23,585 | 9 | 2621× |
| 8 | 32 | 40,736 | 40,737 | 14 | **2910×** |

Relation shells begin at norm² = 9 (certificate floor `p^{1/8}=5.62` ⟹ ≥6; measured min 9),
then grow fast: `16, 32, 16, 16, 16, 128, 176, 160, …` up to `~4000` per shell by norm 30.

## 2. The finding: fibers are alignment-limited, not count-limited

The inequality is correct (fix a fiber representative `u₀`; every other element is `u₀+d` with
`d ∈ 𝔭`, `‖d‖² ≤ 4m`) but **loose by a factor growing to 2910× and climbing** — there are tens of
thousands of small relations but the fiber never exceeds 14. So:

> **Relations do not independently create fiber mass. A fiber of size `k` requires `k−1`
> relations `d₁,…,d_{k−1}` such that `u₀, u₀+d₁, …, u₀+d_{k−1}` are *all* weight-`m` signed
> vectors — the relations must fit together into one coherent cluster around a single
> representative.** The count of relations is astronomical; the largest such cluster is tiny.

This is *exactly* the gap between Minkowski/theta (count vectors) and Halász (their additive
structure), now quantified for this problem: the naive relation-count tower recovers nothing, and
the entire content of the safety half is the **alignment deficit** — why the huge relation set
refuses to cluster.

## 3. The sharpened target (the precise combinatorial object)

> ### `max_λ N_m(λ) = 1 + ω_m`, where `ω_m` = the **max clique** in the Cayley graph on
> weight-`m` signed vectors with edges = small relations of `𝔭` (‖d‖²≤4m) that preserve
> weight-`m`-ness.

Rung 4 (unconditional) = a subexponential bound on `ω_m` at the binding weights; rung 3 (sharp) =
`ω_m ≤ ` the crystal clique + one loop. This replaces "sparse Halász inequality" (vague) with a
**Turán/clique problem on an explicit arithmetic Cayley graph** — and it is the right shape:
cliques are built from small edges, which is exactly what the certificate controls (min relation
norm), and the measured `ω_m` (1,1,2,3,5,9,14) is subexponential and supply-gated as the route
needs.

**Why it is genuinely hard (and correctly placed):** bounding the max clique of a Cayley graph
by its edge count is the hopeless direction (measured 2910× loss); one must use the graph's
*arithmetic* structure — the relations are ternary-ish vectors in one ideal lattice, their
alignment is governed by the lattice's geometry — which is the Halász/inverse-LO content and the
zero-entropy-rigidity content of R162 in graph-theoretic clothing. The clique is small because
the small relations of a *semistable* ideal lattice (132-A) cannot mutually align — this is the
downstairs shadow of the upstairs frame-rigidity (R146/161 Chain 2), and it is the first time the
two chiralities' hard cores have appeared as *the same statement* (no large clique of aligned
small relations) on both sides.

## 4. Net

The fiber tower's naive form is dead (measured), and its death sharpens the LO route from a vague
inequality to an explicit **max-clique-of-aligned-small-relations** bound — the same object
upstairs (frame alignment of short vectors) and downstairs (relation alignment). This unifies
R161's two rung-4 chains: they are one clique bound seen on the two stages. The certificate gives
the edge-scale; semistability gives the anti-alignment; the missing step is the quantitative
clique bound. That is the single cleanest statement of the remaining rung-4 work the campaign has
reached.

## Fences

Measurement: one prime, `n = 32`, exact relation shells to norm² 36 (MITM, one per `±`), exact
max fibers to `m = 8`. The paper inequality is proved; its looseness is measured, monotone,
growing. §3's clique reformulation is exact (a fiber is a clique in the difference graph by
definition); "cliques from small edges" and "semistable ⟹ anti-alignment" are the *proposed*
mechanism, not proved — the clique bound is open, and is precisely rung 4. §3's "same statement
both sides" is a structural claim about the two chains, not a formal equivalence. **No bound
moved. The prize is not proved — but the rung-4 target is now one explicit clique inequality.**
