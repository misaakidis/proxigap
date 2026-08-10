# THE LP IS DEAD — and the corpse has a closed form. Measured exactly to `n = 256`:
# **`LP₂ = LP₁ = C(n,k)/C(n−δn,k)`, constraint (iii) carries zero dual weight, the LP value does not
# depend on `q` at all.** Overshoot `0.9669n` at the prize. Here I derive that number analytically:
# **`LP = C(n,k)/C(k+nΔ,\,nΔ)`**, so `log₂LP = n[H(ρ) − (1−δ)H(ρ/(1−δ))]` and the overshoot fraction is
# **`1 − (1/u)\log_2(eu/2) → 1`**, giving `0.96700` against the measured `0.9669`. The mechanism:
# **packing is EXACT at capacity and barely moves below it** — over the last `nΔ = 4096` coordinates
# the truth falls by `0.9999n` bits and packing falls by `0.033n`. Three of my claims are corrected,
# one prediction lands exactly, and the `4`-of-`26` scare **dissolves into the annealed background**.

*Adjudicating `EXPT_the_two_sided_lp_collapses.md` (agent's work, exact rational arithmetic). The
measurement is decisive and I take it. What I add is the analytic account of *why*, which the
measurement does not contain. **[verify]** marks my hand arithmetic.*

---

## 1. WHAT I GOT WRONG — three corrections, banners placed

| claim | where | verdict |
|---|---|---|
| "the one-sided LP is vacuous, permits `Λ ≈ \|𝒞\|/2`" | `spectral_form` §5 | **REFUTED.** `LP₁(8,4,9,0) = 1`; `LP₁(16,8,17,7) = 1430`. My `Mδ_0` argument treated (ii) as one inequality; it is `k` **simultaneous** equalities. |
| "constraint (iii) is essential; any proof must use the two-sided LP" | `spectral_form` §5 | **REFUTED in the opposite direction.** (iii) is **inert** — `ν_j = 0` for all `j>k` in `208`/`208` cells. The right conclusion is *no LP of this form works at all*. |
| "both endpoints miss, so the optimum is deep in the interior" | `dual_certificate` §4 | **REFUTED.** My `2^{34849}` priced only `j = k+1`; the sum is dominated at `j ≈ n−d`, reaching `≈2^{2×10^6}`. The sharp certificate is **worse** than degree-`k`, and **the optimum IS the degree-`k` endpoint.** |
| "the `u_c` gap wants exact binomials, not Stirling" | `analytic_skeleton` §2 | **REFUTED.** Exact moves `u_c` by `0.0054`, not `2.4`. **Stirling was right; `268` was simply wrong. `u_c = 265.711`.** |

Two predictions land, and one exactly: **the `ρ` degrees-of-freedom count** — the tight set is
`{d} ∪ {n−k+1,…,n}`, of size **exactly `k+1 = ρn+1`**, against my "roughly `ρ(n+1)`"; and the
**`n`-independence of `δ*`**, confirmed across `n = 2^{10}…2^{20}` and `Q = 8…256`, with `u*` matching
`2^{⌊log₂(min(Q,2β)/H(ρ))⌋}` in every cell including the prize's own.

## 2. THE CLOSED FORM OF THE FAILURE

Since `LP = C(n,k)/C(n−d,k)` and `n − d = k + nΔ` where `Δ = 1−ρ−δ`:

> **`LP = \dbinom{n}{k}\Big/\dbinom{k+nΔ}{\,nΔ\,}`.**

The denominator counts **only the placements of the `nΔ` slack coordinates.** So

> **`\log_2 LP = n\big[H(ρ) − (1−δ)H\big(\tfrac{ρ}{1−δ}\big)\big] + O(\log n)`,**

and at `ρ = 1/2`, `δ = 1/2 − 1/u`, expanding `H` about `1`:

> **overshoot fraction `= 1 − \tfrac{1}{u}\log_2\tfrac{eu}{2} \;\longrightarrow\; 1` as `u → ∞`.**

At `u = 256`: `1 − 8.4423/256 = ` **`0.96700`**, against the measured **`0.9669`**. **[verify]** Four
digits, from a formula with no `q` in it — which is itself the point: **the measurement's "LP does not
depend on `q`" is visible in the closed form.**

## 3. THE MECHANISM: packing is exact at capacity and barely moves below it

At `d = n−k` exactly, each `k`-subset `S` determines the unique codeword agreeing with `f` on `S`, so
for generic `f` **`Λ = C(n,k)` exactly** — and `C(n−d,k) = C(k,k) = 1`, so `LP = C(n,k)` too.

> **Packing is not an estimate at capacity; it is the truth.** That is why the LP is measured exact at
> `d = 0` and at every `d ≥ n−k`, and overshoots only strictly inside.

Now walk down the last `nΔ = 4096` coordinates, from `d = n−k = 524288` to the prize `d = 520192`:

| | at `d = n−k` | at `d = 520192` | fall |
|---|---|---|---|
| **truth `Λ`** | `2^{1048566}` | `2^{123.17}` | **`0.9999 n`** |
| **packing `LP`** | `2^{1048566}` | `2^{1013969}` | **`0.033 n`** |

> **Over the same `4096` steps the true list size collapses by essentially the whole ambient entropy
> and the packing bound gives up `3.3%` of it. That is the entire failure, in one line.**

And it meets §5 of `ORCH_the_dual_certificate.md` exactly. A degree-`≤k` majorant's steepest possible
decay is

> **`F(d+1)/F(d) = \dfrac{n−d−k}{n−d} = \dfrac{Δ}{ρ+Δ} = \dfrac{1}{1+ρu} = 2^{−7.011}`,**

while §5 proved an *admissible* certificate must fall `q^{−1} = 2^{−256}` per step. **Deficit
`Q − \log_2(1+ρu) = 248.99` bits per step, over `≈ nΔ = 4096` steps: `1.020×10^6`, against the measured
overshoot `1.0138×10^6` — agreement to `0.6%`.** **[verify]** So the cliff derivation was not refuted
by the measurement; **it is the proof of the measurement.** No degree-`≤k` majorant can fall that
fast, and (iii) being inert means nothing in the program can buy a steeper fall.

## 4. THE `4`-OF-`26` DISSOLVES — and confirms the master conjecture's shape

The one result that looked threatening: at `n=16,k=8,q=17,u=8,d=6` the staircase coset holds `26`
elements of weight `≤ d`, of which **only `4`** have coset-aligned zero sets. If the non-aligned
excess grew, the true `Λ` would outrun the construction and `δ*` would sit **below** the banked value.
It does not grow, and the reason is a calculation:

  `annealed = |𝒞|·|B|/q^n = 17^{8}·\big(Σ_{w≤6}C(16,w)16^{w}\big)/17^{16} = ` **`19.9`**, against the
  observed **`26 − 4 = 22`**. **[verify]**

> **The `22` scattered members are the annealed background, not a defect of the construction.**
> `Λ ≈ construction + annealed` — `4 + 19.9 = 23.9` against `26`. **This is a quantitative
> confirmation of the master conjecture's shape at a cell where both terms are the same order**, and
> it argues the `max` in `ORCH_the_analytic_skeleton.md` §3 should be a `+`. At the prize the terms are
> `2^{123.17}` and `2^{−56.5}`: the distinction costs nothing, and **the construction is the entire
> list.** Threat retired; the cell is evidence *for* the conjecture, not against it.

*(Also taken: the char-0 staircase count `C(u/2−1,ρu/2)` is the wrong benchmark below
`q ≈ 2^{u/2+1}`, where the pigeonhole term `C(u,ρu+1)/q` dominates. At the prize `q = 2^{256} ≫
2^{129}`, so `C(127,64)` stands — but no small-`n` experiment may compare against it. Banner placed on
`ORCH_the_descent.md` §2.)*

## 5. WHERE THIS LEAVES THE PROGRAM

The measurement closes a branch, and it closes exactly the branch the previous two rounds had already
argued was closed — but by argument rather than proof. Now it is measured:

> **`LP₂ = LP₁` and (iii) is inert ⟹ no strengthening confined to `|S_j(f)| ≤ A_j^⊥` can prove the
> prize.** Every remaining route must add information not implied by that bound — i.e. **cancellation
> in the dual character sum `Σ_{y∈𝒞^⊥}ĝ(y)χ(−y·f)`.**

That is precisely the sign-changing requirement of `ORCH_the_sign_changing_certificate.md`, and the
measurement supplies its missing half: §7 of that note observed the optimal dual is **nonnegative
everywhere** — the sign-changing escape is *available* and *not taken* by the LP, because within the
LP's data there is nothing to gain by taking it. **The signs only pay once `f` enters, and `f` enters
only through the phases.**

So the program's remaining obligation is unchanged in content and now unique in status:

> **Obtain a power saving `θ = 0.1883` in `Σ_{y∈𝒞^⊥}ĝ(y)χ(−y·f)`, uniformly in `f`, for a
> sign-changing `ĝ` — concretely, the Gauss-period family `û(s) = q^{−1}[A−C+Bη(s)]`, whose evaluation
> is a mixed character sum, additive in the dual polynomial's coefficients and multiplicative in its
> values.** No LP, no combinatorial cone, and no moment ladder shorter than `r ≈ 53n` can substitute.

## 6. Standing

**BIT-GAIN 0.0000.** No bound moves. A branch closes with a proof, and three of my claims are
corrected against measurement.

Owned this round: the **closed form `LP = C(n,k)/C(k+nΔ,nΔ)`** and the resulting overshoot fraction
**`1 − (1/u)log₂(eu/2)`**, reproducing the measured `0.9669` to four digits with no `q` in the formula;
the **mechanism** — packing is *exact* at capacity (`Λ = C(n,k)` there, for generic `f`) and gives up
only `0.033n` over the `nΔ` steps in which the truth gives up `0.9999n`; the **reconciliation of the
cliff derivation with the measurement**, with the degree-`k` decay cap `1/(1+ρu) = 2^{−7.011}` against
the required `2^{−256}` and the per-step deficit accounting for the overshoot to `0.6%`; and the
**dissolution of the `4`-of-`26` finding** into the annealed background (`19.9` predicted against `22`
observed), turning an apparent threat into a confirmation of `Λ ≈ construction + annealed`.

Accepted from the measurement and banked: `LP₂ = LP₁ = C(n,k)/C(n−d,k)`; (iii) inert in `208`/`208`
`ρ=1/2` cells; LP `q`-independent; `LP(d=0) = 1` exactly; exhaustive `Λ = (1,1,1,8,70,449,1470,4033,
6561)` at `n=8,k=4,q=9`; the optimal dual `F(w) = C(n−w,k)/C(n−d,k)`, nonnegative, tight on exactly
`k+1` points; `u_c = 265.711`; `n`-independence of `δ*` over four decades of `n` and seven field sizes;
the descent's three claims verified at toy scale.

**Not claimed:** `LP₂ = C(n,k)/C(n−d,k)` at `n = 2^{20}` — the `≤` is proved for all parameters, the
`=` is verified to `n = 256` and rests beyond that on positivity of the `k+1`-node quadrature weights;
anything about `ρ ≠ 1/2`, where the agent's own scan shows (iii) does bite (up to `2` bits at
`ρ ≥ 2/3`, `d ≤ 2`); the `[verify]` arithmetic.

**Methodological note worth keeping.** At `n = 8` the LP's worst overshoot is `2.22` bits and it is
exact at five of nine radii — **a single small cell would have said the LP works.** The `Θ(n)` scaling
is only visible across `n = 16 → 32 → 64`. Any future measurement of this program that runs one cell
and generalises is producing an artefact. So is any that uses floats above `n = 8`: the measured
Krawtchouk dynamic range is `2^{485}` at `n = 64`, and float LP was wrong by `24` bits already at
`n = 16`.
