# The MDS coset identity: a conservation law that proves `Λ_max/annealed → 1`,
# and settles the n-direction without running it

*The user asked me to check first whether we had already run the `n`-direction for
`Λ_max/annealed`. **We had — on a different object, and in the other phase.** That
retrieval is §1. It made re-running pointless and pointed somewhere better: the ratio does
not need to be measured in `n` at all, because there is an exact conservation law that
determines it. §2–§5 derive it, verify it on all cosets of six cells, and evaluate it at the
prize.*

> **THE IDENTITY.** For an MDS `[n,k]_q` code `C` with `r = n−k`, **every** coset satisfies
> **`Σ_{e ∈ coset, wt(e) ≤ r} C(n−wt(e), r−wt(e)) = C(n,r)`.**
> No exceptions, no dependence on `q`, no dependence on the coset.
>
> **THE CONSEQUENCE AT THE PRIZE.** At the capacity radius `δ = 1−ρ`,
> **`1 ≤ Λ_max/annealed ≤ 1 + 2^{−233}`** at `n = 2^20, ρ = 1/2, log₂q = 252`.
> The quenched maximum and the annealed mean agree to 233 bits. **Proved, all `n`, all
> `q`, all rates** — this is the item `ORCH_the_middle_strata.md` listed under
> *"Not claimed … the `n`-dependence is untested."* It is now a theorem.

Script `experiments/mds_coset_identity.py`, data `notes/data_mds_coset_identity.txt`.

---

## 1. The retrieval: the `n`-direction was run, for the *other* object, in the *other* phase

`C1.SELFAVERAGING.SURVIVING.TRACKING.AND.NO.GLASS.WITHOUT.SPARSENESS` and
`THE.EXCEPTIONAL.SET.DENSIFIES.WITH.N.NOT.THINS...` both carry `object: Lambda_max` and
both ran the `n`-sweep — `n = 16, 32, 64` (and `n = 128` for the condensation slice, R149).
But `experiments/residual_entropy_meets_the_short_vector.py` states the object in its own
header, and it is **not** the coset weight-count:

| | **corpus `Λ_max`** (n-direction run) | **this session's `Λ_max`** (q-direction run) |
|---|---|---|
| objects counted | subsets `M ⊆ μ_n` with `\|M\| = m` **exactly** | vectors `e ∈ 𝔽_q^n` with `wt(e) ≤ t` |
| alphabet | `{0,1}` | all of `𝔽_q^*` |
| syndrome | power sums `E_1..E_w`, `w ∈ {1,2,4}` | full RS syndrome, `r = n−k` |
| effective rate | `ρ = 1 − w/n → 1` | `ρ = k/n ∈ {1/2 … 1/16}` |
| radius vs capacity | `m ≫ n−k`: far beyond | `t ≤ r`: at or below |
| **phase (`ACC.PHASE`)** | **crystal** (high rate) | **gas** at `ρ = 1/2` |

**And the two measured answers are the two phases.** The corpus's crystal-side result is
*perfect bimodality*: the load takes the value `28` or `60` at `n = 32` and **nothing in
between** across all 23 primes, with `28 = Λ₀ = C(8,2)` the deterministic block count and
`60 = Λ₀ + n·N_sp`. That is a crystal atom plus a quantized sporadic increment — first-order
coexistence. This session's gas-side result is *unimodal with ratio → 1*. **`ACC.PHASE` was
derived this session; these measurements predate it and are two independent instances of
it.** Recorded as a stitch, not a new measurement.

**Why the `n`-direction cannot simply be re-run on our object.** Exhaustive coset census
costs `q^{n−k}`. At rate `1/2` that is `q^{n/2}`, which caps `n ≈ 8` for `q ≥ 13`. The
corpus reached `n = 64, 128` precisely *because* it worked at `w = 2, 4` syndrome
coordinates — rate `→ 1`. **The two regimes are separated by what is computable**, which is
itself why the crystal phase is the measured one in the corpus and the gas phase is the
unmeasured one. So: derive, don't measure.

## 2. Theorem 190 — the identity **[P]**

Let `C` be MDS `[n,k]_q`, `d = r+1`, `H` an `r×n` parity check. Minimum distance `r+1` is
equivalent to **every `r` columns of `H` being linearly independent**, so for `|T| = r` the
matrix `H_T` is invertible and

> for every syndrome `s` and every `T` with `|T| = r`, the coset contains **exactly one**
> vector supported inside `T`.

Count the pairs `(e, T)` with `|T| = r`, `supp(e) ⊆ T`, `He^⊤ = s`. By `T`: exactly
`C(n,r)`. By `e`: a coset vector of weight `j` lies in `C(n−j, r−j)` such `T` when `j ≤ r`,
and in none when `j > r`. Hence

> **`Σ_{e ∈ coset, wt(e) ≤ r} C(n−wt(e), r−wt(e)) = C(n,r)`.  ∎**

**Verified exhaustively on every coset of six cells** — `2197 + 6859 + 29791 + 83521 + 4913
+ 289 = 127,570` cosets, zero exceptions.

## 3. Corollary — a field-free cap on the list at every radius **[P]**

Every term is `≥ C(n−t, r−t)` when `wt(e) ≤ t ≤ r`, so

> **`Λ_max(t) ≤ C(n,r)/C(n−t,r−t) = C(n,t)/C(r,t) = ∏_{i<t}(n−i)/(r−i)`.**

**Independent of `q`.** Against the exhaustive truth, and against the packing (Johnson)
bound `|supp(e) ∩ supp(e')| ≤ 2t − (r+1)`:

| cell | `t` | `Λ_max` | identity bd | packing bd |
|---|---|---|---|---|
| `F₁₃,μ₆,3` | 2 / **3** | 3 / **20** | 5 / **20** | 3 / 20 |
| `F₁₇,μ₈,4` | 3 / **4** | 7 / **70** | 14 / **70** | 9 / 70 |
| `F₁₇,μ₈,5` | 2 / **3** | 4 / **56** | 9.33 / **56** | 4 / 56 |
| `F₁₇,μ₈,6` | 1 / **2** | 1 / **28** | 4 / **28** | 1 / 28 |

**At `t = r` the identity bound is attained exactly, 6/6.** Below capacity it is loose and
the packing bound is the better of the two — the two constraints are complementary, and
their conjunction (a linear program in the profile `A(j)`) is the natural successor object.

## 4. Theorem 191 — the squeeze at capacity, and why `q` was the wrong axis **[P]**

At `t = r`: `annealed(r) = Vol_q(r,n)/q^r` and `Λ_max(r) ≥ annealed(r)` trivially, while §3
gives `Λ_max(r) ≤ C(n,r)`. Hence, **unconditionally**,

> **`1 ≤ Λ_max(r)/annealed(r) ≤ C(n,r)·q^r / Vol_q(r,n) = 1/[(1−1/q)^r(1+T)]`**,
> `T = tail/lead`, and to leading order `ratio − 1 ≤ (r/q)(1 − 1/(n−r+1))`.

| `n` | `log₂q` | `log₂(ratio−1)` exact | asymptotic |
|---|---|---|---|
| 6 | 4 / 252 | −2.696 / −250.830 | −2.830 / −250.830 |
| 8 | 4 / 252 | −2.140 / −250.322 | −2.322 / −250.322 |
| 64 | 8 / 252 | −2.953 / −247.044 | −3.044 / −247.044 |
| 1024 | 252 | — | −243.003 |
| **2^20** | **252** | — | **−233.000** |

This **explains and replaces** the measured `q`-trend of `ORCH_the_middle_strata.md`. The
measured `1.194 / 1.128 / 1.076` at `q = 13/19/31` are reproduced to three decimals by the
closed form (`pred ratio` column, 6/6 cells). **`q` was never the interesting axis: the
ratio is `1 + Θ(r/q)` and nothing else.** And the `n`-dependence — the thing the middle-
strata note flagged as untested — is `+log₂ r` against `−log₂ q`, so growth in `n` *helps
the ratio not at all and hurts it only logarithmically*: at `n = 2^20` the excess is
`2^{−233}`, and it would take `n ≈ 2^{252}` to bring it to `Θ(1)`.

**Attainment, and why the squeeze does not need it.** `Λ_max(r) = C(n,r)` exactly iff some
coset has weight exactly `r`, i.e. the covering radius is `r` — every such coset has all its
weight-`≤r` vectors at weight exactly `r`, each contributing `C(n−r,0) = 1`. **Observed
6/6** (704 / 416 / 160 / 456 / 2628 / 17340 attaining cosets, all of coset-weight `r`). At
the prize I have *not* established it: the counting proof of covering radius `= r` needs
`C(n,r−1) ≲ q`, which fails badly at `n = 2^20, q = 2^252` — though the same counting fails
at `(17,8,4)` too and the attainment holds there anyway, so this is an open gap and not a
negative result. **The squeeze is unconditional either way**, because the upper bound of §3
holds for every coset regardless.

## 5. Standing

**Proved [P]:** Thm 190 (the identity, for every coset of every MDS code); the field-free
cap `Λ_max(t) ≤ C(n,t)/C(r,t)`; Thm 191 (the two-sided squeeze at capacity, with the closed
form for the finite-`q` excess).

**Measured [M]:** identity exact on all 127,570 cosets of 6 cells; `Λ_max(r) = C(n,r)` 6/6;
covering radius `= r` 6/6; the closed form reproduces the measured ratio to three decimals
6/6; the identity bound is tight at `t = r` and loose below, where packing is better.

**Retrieved, not re-run:** the `n`-direction for `Λ_max` at `n = 16/32/64/128` is banked —
for the constant-weight, binary-alphabet, rate-`→1` object, i.e. the **crystal** phase. Its
signature there is *perfect bimodality* `Λ = Λ₀ + n·N_sp` with `Λ₀ = C(8,2)`, which is
first-order coexistence and an independent instance of `ACC.PHASE`.

**Open / next:** (i) covering radius `= r` for MDS at `q ≫ 2^n` — needed only for exact
attainment, not for the squeeze; ~~(ii) the **identity ∧ packing LP** below capacity, which
is the first field-free tool that could bite between Johnson and capacity — the exact regime
the prize's open half lives in;~~ (iii) whether the identity has a weighted form that sees
`ε_ca` rather than `Λ_max`.

> **CORRECTION to (ii) (`ORCH_the_squeeze_is_a_delta_function.md`, same session).** Audited
> and **withdrawn**. The LP is **inert** — the generalised family `B_m = C(n,m)q^{m−r}`
> holds for every `m ≥ r`, but `A(j)` with `j > r` appears only in the `m > r` constraints,
> so they impose nothing on `Σ_{j≤t}A(j)` and the LP value equals the `m = r` value. And the
> packing half **already dominates the identity at every sub-capacity row of every cell**
> (flagship Johnson radius: identity `2^{401709}` vs packing `2^{174817}`), while packing is
> `ORCH_the_distance_theorem.md`'s Theorem 39 — banked **dead-end #2**. The consulting-
> backwards check belonged before that forward item, not after it. **Thms 190/191 are
> unaffected**; what is withdrawn is only the claim about reach below capacity. Thm 192 now
> prices that reach exactly: `Λ_max/annealed ≤ q^b/C(r,b)` at `t = r−b`, which is `2^{−233}`
> at `b = 0` and `2^{+233}` at `b = 1` — **the squeeze has width zero**, and `δ*` sits at
> `b = 4157`.

**What this changes for the attack.** The middle-strata note ended with *"bound the maximum
coset weight-count of an MDS code above its mean"* as the open problem. At the capacity
radius **that problem is now closed**, by an exact conservation law rather than by any
symmetry, moment method, or measurement — and closed in the direction the phase diagram
predicted: `δ*` is the annealed radius, and the crystal cannot beat the gas at capacity by
more than `2^{−233}`. The remaining open half is strictly the sub-capacity band, where the
identity is loose and packing is the live constraint.
