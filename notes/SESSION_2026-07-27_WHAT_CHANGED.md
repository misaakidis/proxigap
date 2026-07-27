# Session index, 2026-07-27: what was proved, what was closed, what I got wrong, and what did not move

*An index note, written so that nothing from this session lives only in `COORDINATION.md` or in a
commit message. Every row points at the note or ledger id that carries the detail. Section 5 is the
corrections log and is the most useful part for anyone picking this up.*

---

## 1. The deployment verdict, plainly

**Nothing in this session changes any FRI/STARK soundness parameter.**

* The unconditional frontier is still Johnson, `γ = √ρ − ρ`. `JOHNSON.MILESTONE` — one unconditional
  `poly(n)` list bound at any `γ` below it — remains `OPEN`.
* The `104 → 74` query number is `DEPLOY.INVERSION`, **banked before this session**. I neither
  strengthened nor re-verified it. Per `BYPASS.SCOPE` it is the *fixed-word* case; the general fold
  line is gated on `C1`, which is untouched.
* The one new unconditional bound (`t`-block elimination, §2) is **exponential**. A better
  exponential is not a step toward a polynomial one: `t ≤ B−1` always, so the family cannot reach it.
* `Conj:SA` would not have helped even if finished — by the degree–capacity dichotomy it lives at
  `γ = 2/n` while the window is `γ = Θ(1)`.

## 2. New theorems

| result | where | note |
|---|---|---|
| `diag* − D₃ ≤ 39n² + 6n` unconditional | `SA.DIAG.CLOSED` | `twist_decomposition_of_Exc.md` §2 |
| unique-degeneracy lemma (`g = (−1,−1,−1)` is the only one) | `SA.DEGEN.LEMMA` | ibid. |
| `corr < 120n²` unconditional | `SA.CORR.BOUND` | ibid. §4 |
| Lemma W (`\|T_j\| ≤ 2√p`) and Lemma M4 (exact 4th moment) | `SA.WEIL.LEMMAS` | ibid. |
| `R₃ = d^{−6}Σ m(J)m(K)F(J;K)`; the two lanes are one function | `SA.TWIST.MOMENT` | ibid. §1 |
| `F(J;K) = Σ_V χ_{J,K}`; scaling equivariance; the `p+3` orbit count | `V.MATCHING.VARIETY`, `V.SCALING.ORBIT` | `V_step2_k3_twist_run.md` |
| `p^{k−1/2}` is *full* square-root cancellation on `V/F_p^×` | `V.THRESHOLD.WRONG` | corrects `properties_of_V.md` §8 |
| complement duality `Λ_max(m,w) = Λ_max(n−m,w)` | `MILE.DUALITY` | `MILESTONE_B4_FIRST_MEASUREMENT.md` |
| seed decomposition and `Λ₀^gen ≤ Λ_max ≤ 2^B Ψ` | `MILE.SEED.SANDWICH` | ibid. |
| `t`-block elimination `Λ_max ≤ C(B,t)2^{(B−t)d₀}` | `MILE.TBLOCK` | ibid. |
| the milestone is a PTE problem; floor `a ≥ w+1`; blocks are the trivial solutions | `MILE.PTE` | `THE_MILESTONE_IS_A_PTE_PROBLEM.md` |
| balanced ternary MDS form; the arithmetic **doubles** the BCH bound | `MILE.PTE.FOURIER` | ibid. |
| census rigidity `#colliding(a) = Σ #disjointPTE(a')C(n−2a',a−a')` | `MILE.PTE.RIGID` | ibid. |
| counting threshold `γ > 0.7925/log₂ n` = the KKH boundary | `MILE.GAS.INDEX` | `THE_COUNTING_THRESHOLD_AND_WHAT_IS_LEFT.md` |
| `(V)` at fixed `d` from Deligne's generic saving alone | `V.FIXED.D` | `V_DERIVATION_AND_ITS_WALL.md` §5 |
| the `T_j` are **exactly orthogonal**; a sieve for them is an identity | `NEG.LARGESIEVE.TJ` | ibid. §8 |
| the first restriction step is already vacuous at `d ≈ √p` | `V.FIRSTSTEP` | ibid. §9 |
| `α = 3 − k`: the CZ ladder and the large-values ladder are one | `CZ.LADDER.UNIFIED` | `IMPROVING_CZ_AT_THE_CRITICAL_EXPONENT.md` |
| exchange rate `R₃ ≤ 5n^{2.4}λ₀^{1.2}`: pointwise saving `δ` buys `1.2δ` | `CZ.EXCHANGE.RATE` | ibid. |

## 3. New measurements

| result | where |
|---|---|
| the `p^{k−1/2}` law to `k = 8`; excess over sqrt cancellation constant `+0.43 ± 0.02` | `V.K.LAW` |
| `Λ_max = Λ₀^gen` at **32/32** points at `n=32` in the `B=4` strip, incl. `ρ=1/2` | `MILE.GAS.EMPTY` |
| PTE census; first non-block pair at `a = d₀+2` (`n=32, w=4`) | `MILE.PTE.CENSUS` |
| `λ_max(G')/max diag = 1.00–1.02`, flat in `p` and `d ≤ 12` | `V.SPECTRAL` |
| `λ₀ = max_{ξ≠0}\|P\| = √(2n ln p)` on the nose at `n = 32, 64, 128` | `CZ.EXCHANGE.RATE` |
| the `k=2.4` bound is within **36 %** of truth at `λ = 1.5√n`, same constant at 3 sizes | ibid. |

## 4. What was closed — the negative results, which are the time-savers

| closed | id |
|---|---|
| termwise deployment of `(V)` fails at **every** `k` (the count, not the size) | `NEG.V.TERMWISE` |
| no counting/entropy argument can decide the window (`2^{−74n}` slack *and* refuted by the blocks) | `NEG.LARGESIEVE.TJ`, `MILE.NO.COUNTING` |
| restricting variables to `μ_n` one at a time: vacuous at step **one** | `V.FIRSTSTEP` |
| Gershgorin short by `√p/6`; Frobenius worse | ibid. |
| improving Stepanov where the mass is: bound already tight to 36 % | `CZ.EXCHANGE.RATE` |

## 5. `[THE CORRECTIONS LOG]` — eight, seven of them to my own claims in this same session

This is recorded in full because the pattern matters more than any single row: **every one was
caught by computing the thing rather than estimating it**, and several survived one or more rounds
of confident prose first.

| # | what I claimed | what is true | caught by | id |
|---|---|---|---|---|
| 1 | — (inherited) `V.K3.DICHOTOMY` still `MEASURED` | it was refuted a turn later and never re-statused; the refutation was filed as a separate claim with no edge back, so the linter could not see it | reading the claim | `V.K3.DICHOTOMY` now `REFUTED` |
| 2 | `Exc` **is** the non-paired twist mass | twist-pairing ≠ permutation-matching; `diag` runs 18 % above `D₃` | computing both sides independently | `NEG.EXC.IS.OFFDIAG` |
| 3 | `diag = 6N/d³` | the `σ`-sum overcounts multisets with repeats (`6m(J)` vs `m(J)²`); the closed form is for `diag*` | two scripts disagreed by exactly the predicted correction | `NEG.SIGMA.OVERCOUNT` |
| 4 | `Conj:SA` follows from `corr = O(n³)` **and** `off = O(n³)` separately | `off = Exc + O(n²)`, so the second half **is** `Conj:SA` — circular | writing out the identity | `SA.THREE.PIECES` note |
| 5 | the milestone is "are there non-block PTE pairs" | there **are** (32 at `n=32, w=4, a=10`); the milestone is about **accumulation** | running the census two sizes past `d₀` instead of stopping at `d₀+1` | `MILE.PTE` note |
| 6 | `(V)` at deployed parameters is "the count equidistributes over cosets" | that is the fixed-`d` statement; at `n ≈ √p` the annealed term is negligible and the **diagonal** is the content | the `N_k`/`D_k` crossover at `n = (k!p²)^{1/k}` | `V.REGIME.MAP` |
| 7 | the missing input is a large sieve for the `T_j` | `Σ_ξ T_j\bar T_{j'} = p²(p−1)δ` — an identity, vacuous | computing the `k=1` Gram, one line | `NEG.LARGESIEVE.TJ` |
| 8 | the triangle bound on the off-diagonal is `n⁴`, needing a saving of `n` | measured `≈ n^{3.7}` and decelerating, needing `≈ n^{0.7}` | summing the moduli instead of using `max\|F\|` | `NEG.TRIANGLE.N4` |

> **The lesson, stated for the next session.** Six of these eight were produced by *estimating a sum
> by its largest term times a count*, or by *naming an inequality without computing its trivial
> case*. Both take one line to check. Neither was checked before the claim was written down.

## 6. Cross-lane links to the large-values / `Conj:SA` agent

| link | detail |
|---|---|
| their **swap construction is size-optimal** | `A = {x, c/x, τ}`, `B = {y, c/y, σ}` is a disjoint PTE pair of degree `w=2` with `a = 3`, and the floor `a ≥ w+1 = 3` says no `w=2` family can be smaller. Their note does not claim this. |
| and it explains where it is empty | my census found **zero** `a=3` PTE pairs at `n=16,p=257` and `n=32,p=1153`; their `m_c`/`k₁` supplies the mechanism |
| their **Theorem K** and my `t`-block elimination are the same shape | both reduce a stratum to few enough free parameters that Weil applies, both come out a factor `n` stronger than needed on that stratum |
| their **Theorem N** framing = my counting threshold | "the swap family is one parameter cheaper, and that parameter is the factor `n`" |
| their **`R₂ = 2n²−n`** = my Lemma M4 = the `k=2` matching variety being the permutation locus | three sightings of one fact |
| their **retracted revival prediction** is evidence *for* the speckle picture | large values off a revival locus are Rayleigh tail, not caustics — see `V_DERIVATION_AND_ITS_WALL.md` §3 |
| my `α = 3 − k` identifies their `n^{18/5}` as **CZ's `2/3` improved to `3/5`** | `CZ.LADDER.UNIFIED` |

## 7. `[PROVENANCE DEFECT]` on the highest-priority item on the board

The other lane names *"referee `n^{18/5}`"* as the single highest-value item, because it would beat
OSV 2024's `n^{11/3}`. The citation used for it — **`RESULTS.md:395`** — appears in
`COORDINATION.md`, `THE_LARGE_VALUES_REFORMULATION.md` (twice) and `THE_OBJECT_AND_THE_GAP.md`, and

> **`RESULTS.md` has never existed in this repository.** `git log --all -- RESULTS.md` is empty.

The actual worked derivation is **`notes/s185_theorem_closures.md`** — four closures, each `[THM]`,
with *"constant-level referee checks remain; no conceptual gaps known"* — together with
`notes/targetE_stepanov_average_orbit.md` for why `18/5` is the Stepanov ceiling. `OBJ.EXC.RECORD`
now names the real source and carries a `home_anchor` so the linter guards it.

## 8. State of play, one paragraph

The three lanes worked this session are one lane. `Exc`/`R₃` is a bounded moment and is dead three
independent ways (the degree–capacity dichotomy, `T3`'s moment-to-max barrier, and now
`MILE.NO.COUNTING`). The milestone is counting-clean by a margin of `2^{−74n}` and reduces to *"the
blocks are the only structured family"*. `(V)` **is** that statement, as Mellin equidistribution
over a character subgroup of index `n ≈ √p`. All three expire at `n = √p`, where the channel count
equals the cancellation each channel supplies — one critical point, not three obstacles. Every
quantity that can be measured has been measured and says the answer is yes; nothing proves it; and
the two named targets that would move it are (i) any nontrivial **pointwise** bound on
`Σ_{x∈μ_n}e_p(ξ₁x+ξ₂x²)` at `|μ_n| = √p`, worth `1.2δ` on the record exponent per `δ` of saving,
and (ii) a proof that `μ_n`'s symmetry list is complete. Both are classical and hard.
