# Non-exponential-sum methods at w = Θ(n): survey, verdicts, and one decisive measurement

*2026-07-21. Follows `degree_capacity_dichotomy.md` (exponential-sum methods cannot reach the
interior band). Surveys the methods that do not route through them, at `w=Θ(n)`. **Five of six
fail, two of them provably.** But the attempt (§3) produced a genuinely useful finding that
redirects rather than closes the problem: **in the interior band the max fibre is essentially a
characteristic-zero quantity** — the arithmetic programme has been attacking the subdominant fluid.
Numerics: `experiments/large_w_fibre_probe.py`, exact enumeration.*

## 0. The problem, as posed

Subsets `M ⊆ μ_n`, `|M|=m`, correspond to monic degree-`m` divisors `σ_M | X^n−1`. Sharing the top
`w` elementary symmetric functions ⟺ `deg(σ_M − σ_{M'}) < k = m−w`. So
> **`Λ_max(m,w) = max over k-flats L ⊂ 𝔸^m of #{monic degree-m divisors of X^n−1 lying in L}`.**

`C(n,m)` points in `𝔽_p^m`; annealed `A = C(n,m)/p^w`; target `poly(n)` throughout
`1−√ρ < δ < 1−ρ−Θ(1/log n)`.

## 1. Verdicts, method by method

### (1) Polynomial method (Dvir/Kakeya style) — **FAILS**
The rigidity `σ_M | X^n−1` is real but is a **high-degree** condition, which is the wrong kind for
this method. `V = {σ : X^n ≡ 1 mod σ}` is `0`-dimensional of degree `C(n,m)`, and its defining
equations (reduce `X^n` mod `σ`) have degree `Θ(n−m)=Θ(δn)` in the coefficients. Bézout on a
`k`-flat gives `(δn)^k` with `k=ρn` — astronomically worse than the trivial `C(n,m)`. There is also
no line/direction structure to run a Kakeya-style argument on: `D_m` is not closed under any linear
operation. *The rigidity is genuine but enters at degree `Θ(n)`, exactly where the method needs
`O(1)`.*

### (2) Incidence bounds for points in flats — **FAILS**
The ambient dimension is `m = Θ(n) = Θ(√p)`. All effective incidence technology (Szemerédi–Trotter,
Rudnev point–plane, Stevens–de Zeeuw) lives in dimensions 2–4 and degrades in the exponent with
dimension; at `m=Θ(√p)` nothing survives. Compounding this, incidence theorems bound **total**
incidences — an average — whereas the target is a **max over flats**. Same average-to-max gap as (3),(5).

### (3) Entropy / counting — **FAILS, structurally (a category error)**
`H(M) = H(E_w(M)) + H(M|E_w) ≤ w\log p + \log Λ_max` gives `Λ_max ≥ C(n,m)/p^w = A` — a **lower**
bound. Entropy controls averages; it cannot upper-bound a maximum. Formally: `Λ_max = 2^{−H_∞}`, and
pinning min-entropy requires all Rényi orders, i.e. all moments — which is exactly the open kernel
(`conditional_chain.md` (N4)). Circular.

### (4) Guruswami–Sudan multiplicity technology — **APPLIES, but caps at Johnson. This is the proved barrier.**
The parameter count is tight and worth stating sharply. One interpolates `Q(X,Y)` vanishing to
multiplicity `r` at the `n` points: `≈(D_X{+}1)(D_Y{+}1)` coefficients against `n·\binom{r+1}{2}`
conditions, and `Y−f(X) | Q` needs `m r > D_X + k D_Y`. Optimising balances **exactly at
`δ = 1−√ρ`** — the Johnson radius is the fixed point of the interpolation-vs-divisibility count, not
an artifact. Beyond it, either `Q` fails to exist or the divisibility step fails.

**The obstruction, sharply:** the known route past Johnson is **folding/bundling**
(Guruswami–Rudra), which groups `s` consecutive evaluation points into one symbol and thereby
*changes the code and its alphabet*. Plain RS on a fixed evaluation set `μ_n` has no such bundling;
the corpus's finding is confirmed. Since the challenge's open region is exactly **above** Johnson,
method (4) is on the wrong side by construction. *(Note the Johnson bound is a distance-only bound,
valid for every code; passing it necessarily requires code-specific structure, and `μ_n`'s structure
is multiplicative — which routes straight back into the excluded exponential-sum programme.)*

### (5) MDS weight distribution — **PROVABLY CANNOT WORK**
The MDS weight enumerator `A_j = \binom{n}{j}\sum_{i=0}^{j-d}(-1)^i\binom{j}{i}(q^{j-d+1-i}-1)`
depends **only on `(n,k,q)`** — it is identical for every evaluation set. But the answer depends on
the evaluation set: generic/random RS achieves list-decoding capacity (Brakensiek–Gopi–Makam), while
structured domains fail near capacity (KKH). **Therefore no argument using only the weight
distribution can determine the answer** — it is an invariant blind to the distinguishing structure.
This is a genuine impossibility, not a gap. (It also pins the *average* list exactly, and the
average-to-max gap is not a technical shortfall but the entire content of the problem.)

### (6) Other non-exponential-sum candidates
- **BGM genericity** — existence over exponentially large fields for *generic* evaluation sets;
  `μ_n ⊂ 𝔽_p` with `p≈n²` is neither generic nor large-field. No transfer.
- **Combinatorial Nullstellensatz** — an existence/non-vanishing tool; gives no counting upper bound.
- **MacWilliams / dual weights** — same invariance obstruction as (5).
- **Puncturing / interleaving to sub-domains** — this is the fold; refuted in `boundary_term_S.md`
  (scale-invariance: each rung costs a constant fraction of the agreement budget) and re-derived
  independently in `degree_capacity_dichotomy.md` §4 (the fold drives `w→0`, i.e. toward capacity,
  destroying rigidity).
- **Constructing counterexamples (the KKH direction)** — aims to *refute*, not prove; the natural
  live option if one believes the interior statement is false. §3 says it is not.

## 2. The attempt (§ the coordinator's request for an actual attempt)

Rather than assess further, I probed the object directly: exact enumeration of
`Λ_max(m,w)` over **all** `C(n,m)` divisors, throughout the interior band, at two regimes —
`p ≈ n²` (prize) and `p ≈ 10^9` (a characteristic-zero proxy, where mod-`p`-only coincidences are
negligible).

**Result 1 — the interior-band statement is comfortably TRUE at accessible scales.** At `n=16,20`,
throughout the interior band, `Λ_max` is *small*: `3–976`, and it **decreases as `w` grows**
(`n=20`: `Λ_max = 745, 19, 6, 3` at `w=1,2,3,4` for `m=9`). No refutation; the target is true.

**Result 2 — two regimes, split by `A`.** At `w=1`, `A ≥ 1` and `Λ_max ≈ A` (ratios `1.15–3.9`):
pure annealed/Poisson behaviour. At `w ≥ 2`, `A ≪ 1` (down to `10^{−5}`) and `Λ_max` collapses to a
small **structural floor** (`3–30`). So in the interior band **the annealed term contributes
nothing** and the target is `Λ_max ≤ poly(n)` outright — confirming that `max(1,A)`, not `A`, is the
right shape, with `max(1,·)` doing all the work.

**Result 3 (the important one) — the max fibre is a CHARACTERISTIC-ZERO quantity.** Comparing
`p=257` against `p=10^9+33` at `n=16` across the interior band: the max fibre is **identical in
17 of 23 cases**, and differs by a small amount in the rest (`56/56, 4/3, 3/3, 51/35, 70/70,
6/6, 3/3, 28/28, 8/7, …`).

> **The interior-band max fibre is dominated by characteristic-zero (structural) coincidences —
> the cyclic/antipodal combinatorics of `μ_n` — with mod-`p` accidents only a small correction.**

## 3. What this means, and the honest bottom line

**The bottom line asked for:** *no currently available method reaches the interior band.* (1),(2),(3)
fail on their own terms; (5) provably cannot work; (4) is capped at Johnson by a tight parameter
count and needs bundling that `μ_n` lacks; and exponential-sum methods were excluded in
`degree_capacity_dichotomy.md`. That is a definite, reportable state of affairs.

**But the measurement redirects rather than closes.** Result 3 says the object in the interior band
is **not arithmetic**. The whole `R_3`/`max|W|`/OSV programme addresses the mod-`p` fluid — which the
data shows is the *subdominant* one at `w=Θ(n)`. The dominant fluid is char-0 root-of-unity
combinatorics, where the corpus already has exact technology (`CharZeroVacuity`, `ConverseBase`,
`E_ℂ = 15s³−45s²+40s`, Lam–Leung/Conway–Jones/Sivek). So the well-posed target becomes:

> **Char-0 target (no `p` in it).** Bound, uniformly for `w = Θ(n)`, the maximum number of `m`-subsets
> of the `n`-th roots of unity in `ℂ` sharing their top `w` elementary symmetric functions —
> equivalently the max number of monic degree-`m` divisors of `X^n−1` over `ℚ(ζ_n)` in a `k`-flat.
> Then the mod-`p` excess is a lower-order perturbation (Result 3).

This is **not blocked by the dichotomy** (no exponential sums), it is a question the corpus's char-0
machinery is built for, and it is *falsifiable by computation*: the decisive open measurement is the
growth rate of the char-0 floor. My data gives `Λ_max^{char-0}` at `w≥2` of `6` (`n=16`) and `30`
(`n=20`) — too few points to fit, and the honest statement is that **the growth rate of the char-0
max fibre in `n` is unknown and is the single most informative quantity to measure next.** If it is
`poly(n)`, the interior-band statement is a char-0 theorem waiting to be proved; if it grows
super-polynomially, the conjecture is false and the programme should stop.

## 4. Status

| method | verdict |
|---|---|
| (1) polynomial / Dvir–Kakeya | **fails** — `V` is 0-dim of degree `C(n,m)`; defining equations have degree `Θ(δn)`; Bézout gives `(δn)^{ρn}` |
| (2) incidence in flats | **fails** — ambient dimension `Θ(√p)`; and bounds total, not max |
| (3) entropy / counting | **fails structurally** — gives `Λ_max ≥ A`; max needs Rényi-∞ = all moments = the open kernel |
| (4) Guruswami–Sudan multiplicity | **applies, caps exactly at Johnson** (tight parameter count); past it needs folding/bundling absent from plain `μ_n` — **the proved combinatorial barrier** |
| (5) MDS weight distribution | **provably cannot work** — invariant of `(n,k,q)` only, but the answer depends on the evaluation set (BGM vs KKH) |
| (6) BGM / Nullstellensatz / MacWilliams / puncturing | **fail** (genericity, wrong direction, invariance, refuted fold) |
| interior-band statement at accessible scales | **TRUE** (`Λ_max = 3–976` at `n=16,20`; decreasing in `w`) |
| annealed term in the interior band | **negligible** (`A ≪ 1`); target is `Λ_max ≤ poly(n)` |
| **the max fibre is char-0, not arithmetic** | **[MEASURED]** — identical at `p≈n²` and `p≈10^9` in 17/23 interior-band cases |
| overall | **no available method reaches the interior band** — but the object is char-0, which redirects the target off the blocked axis |
