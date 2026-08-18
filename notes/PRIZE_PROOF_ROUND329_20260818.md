# THE PRIZE — ROUND 329 (cross-examination + correction): **the post-305 work against the terminal chain, link by link — and R326-D was too strong** — computing the 287-B budget as a function of a proved ternary weight floor `W` shows `\text{budget}(W) = 2^{-127.00}` for **every** `W ≤ 32` (the mass is at `64`, so cutting below it removes nothing), `2^{-127.90}` at `W = 64`, `2^{-148.28}` at `W = 92` — and **`0` at `W = 129`, because "no ternary vector at all" makes the sum empty and proves 287-B outright**; so 317-B's certificate is **not disconnected from 287-B**, it is a partial step on a genuinely sufficient route that happens to cover the `16` weights carrying no mass; and the strategic finding: **there are two routes to 287-B with different margins — mass (`127` bits) and emptiness (`53` bits) — and the campaign has spent its machinery on the stronger demand with `74` fewer bits of room**

**2026-08-18.** Instruction: see how the commits after 305 inform, improve or refute the terminal
chain.

---

## 1. Link by link

| chain link | post-305 verdict |
|---|---|
| **281-B/C** crystal classified in char 0; only escape is `𝔭`-divisibility | **INFORMED + REFINED.** 319-C/320-D make the split *visible in data*: max `e_1`-fibre `35 = C(7,4)` and `56 = C(8,5)` at generic `p`, deviating to `36` **only** at `p = 1153`, where `3^8/p = 5.7` char-`p` relations are expected. **Refinement:** the universal, characteristic-free vanishing sums are not only antipodal pairs but *all* subgroup-coset geometric series (`\sum_j(-1)^jα^{2j+1} = 0`); they fold to **zero** in `ℤ[ζ_n]`, which is why the relation lattice never sees them. 281-B is the statement *after* folding |
| **287-A** the gate, `\max_λ N(λ) ≤ \text{crystal}×3.760×(1+\sum2^{-w})` | **IMPROVED in reading, untouched as a theorem.** 326-A names `\sum2^{-w}` a **theta series at `q = 1/2`** and locates its mass at `w ≈ 64` |
| **288-A** one vector, one prime | **QUANTIFIED.** 312-B: `(3/4)^{128} = 2^{-53.12}` relations expected; 326-B: mass-weighted, `2^{128}/p = 2^{-127}` |
| **301-A** a given field `=` one certified computation | **IMPROVED, materially.** 317-B costs it at `2^{28.63}` nodes on a BKZ-40 basis — laptop-minutes. This is a genuine upgrade of 301-A |
| **303-A** parity ⟹ the ideal `𝔮𝔭` | **UNUSED.** No post-305 bound cashes the `𝔮` factor or the even-weight restriction. Both remain on the shelf (326-E) |
| **304-A** the generator lemma (a weight-16 relation generates `𝔭`) | **INFORMED, and its premise is heuristically empty.** 317-A measures `λ_1^2 ≈ 126`, so there is no ternary vector of weight `< 126` at all — 304-A remains true and becomes vacuous. Conditional lemmas about the low band survive by having nothing to talk about |
| **305-A** flatness forced, crossover `w = 26` | **SHARPENED then bounded.** 310 corrects the band to **`w = 16` alone** and repairs the cross-term fence; 326-C places the mass `38` units above the crossover, so 305-A is vacuous where it matters |
| **295-A** the census: extremal functionals are two-point evaluations on `ℙ^1` | **COMPUTED.** 322-B/323-A give the strata explicitly: a rank-`r` functional's zero set is `\{T ⊇ \{\mu_i^{-1}\}\}` of size `C(n-r,|T|-r)`, verified at seven ranks. The census **is** the `r = 2` row |
| **300** the rank dichotomy | **CONFIRMED and extended.** 328-A matches it term by term; 323-B adds a case R300 did not separate — ratios **outside** `μ_n` give an **empty** list |
| **297** Lemma D / Lemma X–M / mixture | **UNTOUCHED.** 328-B identifies 323-D's open stratum as Lemma M's target; no post-305 round attempted D, M or the mixture |
| **302-A** the ladder collapse | **UNTOUCHED** |
| **301** the quantifier audit | **CONFIRMED.** 318 §0: the challenge is per-code (`δ^*_𝒞`), so the field is fixed — and 317-D's contrary claim was refuted |

**Nothing after 305 refutes a link of the terminal chain.** Two things refuted *rounds* (317-D, and
the T4 lever), and one thing refuted an instrument's aim — this round's own subject.

---

## 2. 329-A — R326-D was too strong, and here is the correction

R326-D said the `2^{28.63}` certificate "does nothing for 287-B". Computing the budget as a function
of a **proved ternary weight floor `W`**, with the heuristic count `N_w = C(128,w)2^w/p`:

| `W` | `\text{budget}(W) = \sum_{w≥W}C(128,w)/p` | room | enumeration cost at radius² `= W` |
|---|---|---|---|
| 0 | `2^{-127.00}` | 127.0 | — |
| **16** | `2^{-127.00}` | 127.0 | `2^{28.63}` |
| 26 | `2^{-127.00}` | 127.0 | `2^{38.87}` |
| 32 | `2^{-127.00}` | 127.0 | `2^{44.01}` |
| 64 | `2^{-127.90}` | 127.9 | `2^{64.70}` |
| 92 | `2^{-148.28}` | 148.3 | `2^{77.86}` |
| 126 | `2^{-241.99}` | 242.0 | `2^{90.64}` |
| **129** | **`0`** | **`∞`** | — (*no ternary vector at all*) |

> ### **329-A.** The last row is the correction. **"No ternary vector at all" makes the sum empty and proves 287-B outright.** So 317-B is **not** disconnected from the terminal statement — it is a *partial* step on a genuinely sufficient route, covering weights `≤ 16`. R326-D's claim is retracted and replaced by the accurate one: **the weights 317-B covers carry no mass, so covering them buys `0.00` bits of the budget — but the route they belong to, carried to all weights, would close 287-B.**

> ### **329-B.** And raising the floor is nearly worthless until it passes the mass: `W = 16, 26, 32` all give the identical budget `2^{-127.00}`. **The enumeration ladder of 326-D is not merely expensive, it is inert below `w = 64`** — `2^{44.01}` nodes at `W = 32` buys `0.00` bits.

---

## 3. 329-C — the strategic finding: two routes, and we picked the harder one

| route to 287-B | statement | heuristic margin | what the campaign built for it |
|---|---|---|---|
| **R1 — mass** | `\sum_w N_w2^{-w} ≤ 0.918` | **`127` bits** | *nothing* |
| **R2 — emptiness** | `N_w = 0` for **all** `w` | **`53` bits** (`(3/4)^{128} = 2^{-53.12}`) | 288-A, 143-A, 301-A, 317-B, Algorithm E/S, the fold-MITM, Grover |

> ### **329-C.** R2 implies R1 and is strictly stronger, and it has **74 fewer bits of room**. Every instrument built since R288 aims at R2. **The terminal statement only needs R1** — and R1's `127` bits of room have never been attacked, because no post-305 round produced a bound on `N_w` at any weight.

The gap on each route, stated exactly:

- **R1 needs** a rigorous upper bound on `N_w` — the number of ternary vectors of weight `w` in
  `𝔮𝔭` — for `w` near `64`. **No current handle reaches there:** the norm window closes at `15.83`;
  at `w = 64` it gives only `N(𝔠) ≤ 64^{64}/p = 2^{129}`, unconstraining; and 305-A's defect budget
  `Δ_{64} = 128\log_264 - 508 = 260` bits is above the random value (`≈53`), so flatness is vacuous.
- **R2 needs** the certificate at all weights: `2^{202.9}` by alphabet, `2^{91}` by enumeration.
  Out of reach; `143-A` already gives it for all but `2^{-101.7}` of fields.

---

## 4. What to do, restated

1. **Attack R1**, which nobody has. The target is `\#\{v ∈ 𝔮𝔭 : v \text{ ternary}, w(v) = 64\}`, and
   the three unused assets — **ternarity**, the **`𝔮` factor**, **even parity** — are all
   weight-independent, so they apply at `64` exactly as at `16`.
2. **Stop extending the enumeration ladder.** 329-B shows it is inert below `w = 64` and
   `2^{64.70}` at `64`.
3. **Half B is untouched since 302.** Lemma D, Lemma M's rank-`≥3` bound and the mixture residual
   have had no post-305 attention beyond 328-A's identification of the strata.

---

## Fences

- **The budget table is heuristic in `N_w`.** Every row assumes `N_w = C(128,w)2^w/p`. The point of
  the table is *relative* — which floors buy margin — and that comparison is robust to the constant;
  the absolute values are not bounds.
- The `W = 129` row is exact given its hypothesis (an empty sum is `0`); the hypothesis is what is
  unproved.
- 329-C's margins are both heuristic (`2^{-127}` and `2^{-53.12}`). The *ordering* — R2 stronger,
  R1 roomier — is structural and does not depend on the constants.
- §1's verdicts are judgements against a fixed criterion (does it change a link's truth, its reading,
  or its usable form); the entries marked UNTOUCHED are the ones to check hardest, since absence of
  attention is easy to mistake for absence of impact.
- No new bound was produced. This round corrects an over-claim and relocates the target.
- No subagents, no workflows, no ledger claims.

**The prize is not proved.** The post-305 work informed six links, improved two, refuted none — and
its most useful product this round is the discovery that **the terminal statement has a route with
`74` more bits of room than the one every instrument was built for, and that route has never been
tried.**
