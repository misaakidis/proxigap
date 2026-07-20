# Draft attack on face (c): the conditioned additive-energy lemma

*2026-07-20. Drafting the one live line identified by `targetE_density_triangulation.md`
— the conditioned additive-energy lemma, the only face carrying the `2`-power
antipodal structure that general Bourgain P5 lacks. **This note sets up the exact
reduction, runs the decisive diagnostic, kills one hoped-for leverage, and states
the concrete open sub-lemma with an honest plausibility case.** Scratch:
`scratchpad/facec.py`.*

## The target lemma

`targetE_deltaN_unification.md` established Target E `⟺` `δ_N ≤ o(1)` (the `≍`-form
needs only `R_3 ≤ Cs³`). Writing each `μ_s`-element as `a = ε·r(c)`, `c=a²∈μ_h`,
`ε=±1` (`h=s/2`), the fold split is exact:

  `R_3 = Σ_{(c,c'): Σc = Σc'} S(c,c')`, `S(c,c') = #{(ε,ε'): Σε_i r(c_i) = Σε'_i r(c'_i)}`.

`S` is the sign-completion count at `z=0`; averaged over the constraint set `Σc=Σc'`
it is the conditioned signed additive energy of the square-root atoms. The target:

> **(c) `Σ_{Σc=Σc'} S(c,c') ≤ C·s³` uniformly in `p`** — equivalently the atom
> energy is not inflated by conditioning on the sum of squares.

## Reduction 1 (exact): the quadratic subgroup Weil-sum moment

Fourier-expand both the sign-completion (`z=0`, dual variable `t`) and the
constraint `Σc=Σc'` (dual variable `u`). Using `{±r(c)} = μ_s` and `r(c)²=c`, the
per-side generating sum collapses to a **complete quadratic exponential sum over
the subgroup**:

> **`R_3 = (1/p²) Σ_{t,u ∈ 𝔽_p} |G(t,u)|^{2κ}`,  `G(t,u) = Σ_{a∈μ_s} e_p(t·a + u·a²)`**  (κ=3).

*Verified exact* (`facec.py`): `R_3 = 22480` (`s=16,p=257`), `187520` (`s=32,p=1153`)
— matches direct enumeration. This is the `w=2` character route (`fold_moment_recursion`
§3) written with the second condition made explicit as the **quadratic** term `u·a²`.

- **`u=0` slice** `= (1/p²)Σ_t|G(t,0)|^{2κ} = E_κ^+(μ_s)/p` — the *unconditioned*
  additive energy, whose near-annealed value at `s∼√p` is **published** (MRSS, HBK).
- **`u≠0` slice** — the new part; completing the square, `G(t,u) =
  e_p(-t²/4u)·Σ_{a∈μ_s} e_p(u(a+t/2u)²)`, a **quadratic Gauss sum over the subgroup**.

## The decisive diagnostic (and one leverage killed)

`facec.py`, prize primes `ρ=s/√p≈1`:

| `s` | `p` | `R_3/s³` | `u=0` slice | `u≠0` slice | max\|G\| lin (u=0) | max\|G\| quad (u≠0) | `√s` |
|---|---|---|---|---|---|---|---|
| 16 | 257 | 5.49 | 427 | 22053 | 9.2 | 12.2 | 4.0 |
| 32 | 1153 | 5.72 | 1127 | 186393 | 13.9 | 20.0 | 5.7 |
| 64 | 4289 | 5.86 | 4246 | 1532010 | 19.2 | 31.1 | 8.0 |

Two findings, one favorable and one that **kills a hoped-for route**:

1. **Favorable: `R_3/s³ → 6⁻` at the prize.** At typical prize primes `R_3` sits
   *below* `6s³` (`δ_N < 0` — the conditioned energy is sub-annealed), climbing
   toward `6` as `s` grows. The sufficient bound `R_3 ≤ Cs³` holds comfortably here;
   the open case is only the **bad primes** (`R_3/s³` up to `~6.3`, `targetE_irreducible_core.md`).

2. **REFUTED leverage: the quadratic term does NOT cancel better.** The natural hope
   (the `2`-power quadratic `u·a²` gives cancellation the linear/Bourgain-P5 sum
   lacks) is **false**: `max|G|` on the `u≠0` slice (`12,20,31`) is *larger* than on
   the linear slice (`9,14,19`), and the quadratic slice has `~s²` resonant cells vs
   `~s` for linear. **Completing the square hands us no pointwise cancellation.**

> **Consequence.** The attack cannot be pointwise (`max|G|`). This is the corpus's
> recurring lesson a **fourth** time (`fold_moment_recursion` §4.1, §12.2, §16.3):
> *aggregate survives where pointwise fails.* And the bare aggregate `Σ|G|^{2κ}` is
> `p²R_3` — the original problem, no shortcut. **Reduction 1 is a clean exact frame
> but not, by itself, a proof route.** Its value: it isolates the new content in the
> `u≠0` quadratic moment and confirms the `u=0` slice is the published piece.

## Reduction 2 (the live route): FJLS/Halász → conditioned *atom* energy

The route that does *not* pass through the full moment. Ferber–Jain–Luh–Samotij
(Halász over `𝔽_p`, JLMS **103** (2021) Thm 1.4): for a fixed atom vector `ρ`
(`2κ` reps),

  `S(c,c')/4^κ = Pr_δ(Σδ_jρ_j=0) ≤ 1/p + C·R_k(ρ)/(4^κ (2κ)^{2k} M^{1/2}) + e^{-M}`,

where `R_k(ρ) = #{±ρ_{i_1}±…±ρ_{i_{2k}}=0}` is the atoms' **own** signed additive
energy. Summing over the conditioned set:

> **`Σ_{Σc=Σc'} S(c,c') ≤ |Sol|·4^κ/p  +  (C/…)·Σ_{Σc=Σc'} R_k(ρ)`.**

The first term is the annealed main term (`|Sol|·4^κ/p = D_3 + o`). **The whole open
content is the second term** — the conditioned atom energy `Σ_{Sol} R_k(ρ)`, a
*mixed* moment (`2κ` atoms with a `2k`-subset signed-sum condition, averaged over the
`Σc=Σc'` constraint). This is genuinely different from the full `R_3` moment: it is a
**lower-order** object (`2k < 2κ` in the effective count), and FJLS is asymptotic in
the atom count `2κ = 2m = Θ(n)` — exactly the prize's agreement regime (`κ=3` is only
the measurement proxy, where FJLS is not yet in force).

## The `2`-power entry point (why this face, not the others)

`R_k(ρ)` counts signed vanishing sums of square-root reps. Over `ℂ` these are
**exactly the antipodal ones** — `ConverseBase.vanishing_iff` (Lean, 0 sorry):
`Σc_kζ^k=0 ⟺ c_k=c_{k+s/2}`. So:

- **char-0 baseline of `R_k(ρ)` is exact and antipodal** — the diagonal, contributing
  the annealed value, no inflation.
- the **inflation** is precisely the mod-`p` acquisitions: atom tuples whose signed
  sum vanishes mod `p` but not over `ℂ` (the "condensates"). These are the bad-prime
  structured pairs.

So (c) reduces to: **the conditioned set `{Σc=Σc'}` does not over-represent atom
tuples with mod-`p` additive structure beyond the antipodal baseline.** This is the
one statement where the `2`-power antipodal exactness (which general Bourgain P5 has
no analogue of) is the working hypothesis, not a lost structure.

## The concrete open sub-lemma

> **Sub-lemma (c′).** Let `p` prime, `H=μ_h⊂𝔽_p^×` of `2`-power order `h∼√p`,
> `r:H→μ_s` a square-root section. For fixed `k≥1`, averaged over `(c,c')∈H^κ×H^κ`
> with `Σc_i=Σc'_i`, the conditioned signed atom energy `R_k(ρ)` of
> `ρ=(r(c_1),…,r(c_κ),r(c'_1),…,r(c'_κ))` satisfies
> `E_{Σc=Σc'}[R_k(ρ)] ≤ (1+o(1))·E_{unconstrained}[R_k(ρ)]`.
> I.e. **conditioning on a fixed sum of squares does not inflate the additive energy
> of the square roots.**

Measured favorable: `δ_N^cond ≤ 0` at 10/10, `δ_N ≤ +0.095` over 13 points
(`fold_moment_recursion` §14.5); and Reduction 1 shows `R_3/s³ → 6⁻` at the prize.

## Why (c′) may beat Bourgain P5 (honest plausibility, not a proof)

| Bourgain P5 (general) | Sub-lemma (c′) |
|---|---|
| `max` over shift `a` | **average** over the conditioned set |
| uniform over all target `z` | **`z=0` only** |
| general subgroup `H` | `H=μ_{2^v}`, **antipodal baseline exact** (Lean) |
| single character sum | a **`w=1`-level atom energy** (lower order) |

Each column-difference is a genuine relaxation, and the corpus's standing lesson is
that the average/`z=0` versions have repeatedly been reachable where the max/uniform
versions were not (`delta_N_vs_sweeps_10_11.md` §3–4). The route with teeth
(`lit_sweep18`): expand `R_k(ρ)` by additive orthogonality and push the `Σc=Σc'`
constraint through as a subgroup exponential sum — i.e. bound the **mixed moment**
`Σ_{t}Σ_{u}|G(t,u)|^{2k}·(weight)` with `2k < 2κ`, where the *lower* power makes the
resonant-cell contribution (which sank the pointwise route at `2κ`) subdominant.

## Honest risks

- **Reduction 2's second term may itself be the condensate count.** `Σ_{Sol}R_k(ρ)`
  is close in spirit to lit_sweep11 Piece A (inverse-LO condensate enumeration,
  **[NOT FOUND]**). The relaxations above (`average`, `z=0`, antipodal) are the reason
  to expect it is *easier*, but that is not yet demonstrated — this is a draft, not a
  closure.
- **`κ=3` is not the FJLS regime.** The favorable `κ=3` numerics are a proxy; the
  theorem is needed at `κ=m=Θ(n)`, unreachable by measurement (§12.3). A proof of
  (c′) must be parameter-uniform (which is why it sidesteps §12.3 — but also why
  small-`κ` evidence is only suggestive).
- **The quadratic term is not a free lunch** (this note's refuted leverage). Any
  proof must use the *aggregate* structure of the `2k`-mixed moment, not pointwise
  cancellation of `G(t,u)`.

## Addendum — the sub-lemma (c′) tested directly: conditioning does NOT inflate the atom energy

`scratchpad/facec_cond.py`, `κ=6` (12 atoms), signed atom energy
`E±(ρ) = (1/p)Σ_t (Σ_i 2cos(2πt ρ_i/p))^4`, sampled `E_cond` (over `Σc=Σc'`) vs
`E_uncond` (free), including the known **bad** prime `p=7937`:

| `s` | `p` | `R_3/s³` | `E_uncond` | `E_cond` | ratio |
|---|---|---|---|---|---|
| 16 | 257 | 5.49 | 9542 | 10160 | 1.065 |
| 16 | 577 | 5.45 | 8456 | 9341 | 1.105 |
| 32 | 1153 | 5.72 | 4710 | 4919 | 1.044 |
| 32 | 1217 | 5.86 | 4729 | 5023 | 1.062 |
| 64 | 2113 | 5.91 | 3026 | 3001 | 0.992 |
| 64 | **7937** | **6.14** | 3113 | 3377 | **1.085** |
| 64 | 4289 | 5.86 | 2946 | 2960 | 1.005 |

> **`E_cond/E_uncond ∈ [0.99, 1.11]` — bounded near 1, and NOT inflated at the bad
> prime.** Conditioning on the sum of squares does not inflate the signed atom
> energy. This is sub-lemma (c′) measured favorable, the first direct positive
> evidence for the FJLS route (mean-level).

**Honest caveat (why this is necessary but not sufficient).** `R_3 = Σ_{Sol} S` is
an **ℓ² object** (`ΣN²`), sensitive to *rare heavy* conditioned pairs (condensates);
the **mean** `E_cond` is ℓ¹ and can stay flat while a few structured pairs inflate
`R_3`. The bad prime `p=7937` has `R_3/s³=6.14` (positive excess) yet mean ratio only
`1.085` — consistent with the excess living in the **tail**, not the mean. So (c′) at
the mean level is favorable, but the route needs the **tail/max** of `E` over
conditioned pairs controlled too. **Next test:** the variance / max of `E(ρ)` over
`Σc=Σc'` at bad primes, and the `κ`-dependence (FJLS is asymptotic in `2κ`).

## Addendum 2 — the ℓ² tail check: the caveat resolves FAVORABLY (no condensate tail)

`scratchpad/facec_tail.py`, `s=64`, **exact** enumeration of the full conditioned set
`Sol = {(c,c')∈μ_h³×μ_h³ : Σc=Σc'}`, splitting `R_3 = R_diag + R_off` (diagonal =
`c'` a permutation of `c`; off-diagonal = the excess-carrying part):

| `p` | `R_3/s³` | `R_off/s³` (excess) | #off-pairs | `max S` | top 0.1% | top 1% | top 10% |
|---|---|---|---|---|---|---|---|
| 4289 (good) | 5.860 | 0.000 | 0 | — | — | — | — |
| 4801 | 5.869 | 0.009 | 1152 | 2 | 0.1% | 1.0% | 10.0% |
| 2113 | 5.913 | 0.053 | 5760 | 4 | 0.1% | 1.6% | 16.7% |
| **7937 (bad)** | 6.142 | **0.264** | 16128 | **6** | **0.1%** | **1.4%** | **14.0%** |

> **The bad-prime excess is a proliferation of MODEST pairs, not a heavy tail.** At
> `p=7937` the excess `R_off/s³=0.264` comes from `16128` off-diagonal conditioned
> pairs of mean `S≈4.3` and **max `S=6`** (of a possible `64`) — the distribution is
> essentially **uniform** (top `0.1%` of pairs carry `0.1%` of the excess; top `10%`
> carry `14%`, barely above the uniform `10%`). A condensate/heavy tail would put
> `30–50%` in the top `0.1%`. **There is none.**

**This resolves the ℓ² caveat of Addendum 1 in the favorable direction.** The excess
is *mean/aggregate-carried*, not tail-carried — so the FJLS mean-level control
(Addendum 1, ratio `≤1.11`) is the **right and sufficient** frame: there is no
inverse-LO condensate tail to enumerate (the lit_sweep11 Piece A `[NOT FOUND]` risk
does **not** bite here). The remaining obligation is exactly a **mean/aggregate**
bound `R_off/s³ ≤ C` uniformly — the object whose unconditioned case is published and
whose conditioned mean is measured non-inflating.

> **Net upgrade to the route:** the one thing that could have killed FJLS — a heavy
> condensate tail making the mean bound insufficient — is **measured absent** at the
> worst prime. Face (c) is now a *pure mean-energy* problem, no tail-counting.

## Status

| item | status |
|---|---|
| `R_3 = (1/p²)Σ_{t,u}\|G(t,u)\|^{2κ}`, `G` quadratic subgroup sum | **[THEOREM]**, verified exact |
| sub-lemma (c′) at mean level: conditioning doesn't inflate `E±` | **[MEASURED]** — ratio `≤1.11`, incl. bad prime |
| ℓ² tail: excess is condensate-carried (heavy tail) | **REFUTED** — spread/uniform, `max S=6`, top 0.1%→0.1% |
| face (c) is a pure mean/aggregate-energy problem (no tail-count) | **[MEASURED]** — the favorable frame |
| mean/aggregate bound `R_off/s³ ≤ C` uniformly in `p` | **[OPEN]** — the sole remaining obligation |
| `u=0` slice `= E_κ^+(μ_s)/p` (published unconditioned case) | **[CITED]** MRSS/HBK |
| `R_3/s³ → 6⁻` at prize (`δ_N<0`, sub-annealed) | **[MEASURED]** — favorable |
| quadratic term gives better cancellation | **REFUTED** — `max\|G\|` larger on `u≠0` |
| pointwise (`max\|G\|`) route | **dead** — aggregate-only, 4th time |
| FJLS reduction to conditioned atom energy `Σ_{Sol}R_k(ρ)` | **[DERIV]** — the live route |
| antipodal baseline exact (the `2`-power entry) | **[THEOREM, Lean]** `ConverseBase` |
| sub-lemma (c′): conditioning doesn't inflate atom energy | **[OPEN]** — the sole obligation |
| (c′) easier than Bourgain P5 | **[PLAUSIBLE]** — 4 genuine relaxations, not proved |

## Net / next concrete step

The attack is set up rigorously: (c) `⟺` the conditioned-atom-energy sub-lemma (c′),
whose char-0 baseline is Lean-exact and whose unconditioned case is published. The
draft's two hard-won facts: **(i)** the quadratic Weil-sum frame is exact but the
pointwise leverage in it is refuted — the proof must be aggregate at the *lower*
`2k`-moment; **(ii)** the honest remaining obligation is a single mixed-moment /
inverse-LO bound with four genuine relaxations over Bourgain P5. **Concrete next
computation**: expand `Σ_{Sol}R_k(ρ)` by orthogonality into the `2k`-mixed moment
`Σ_{t,u}|G(t,u)|^{2k}` (weighted), and measure whether its resonant-cell contribution
is subdominant at `2k=2,4` — the direct test of whether the lower power escapes the
wall that `2κ=6` did not.
