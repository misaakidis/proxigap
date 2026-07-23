# Status: the high-degree line sector of the degree-stratified cluster theorem

*2026-07-23, consolidation agent. Charge: reconcile the independently-run, adversarially-verified
angles on the HIGH-DEGREE LINE SECTOR — the sole remaining C1 residual now that the deployed
fixed-word `Λ_max = Λ₀` is a [THM] at the prize box (frozen strip, `STATUS_convolution_residual_inequality.md`
§6). Read at source: `cluster_count_covered_cells_degree_stratified.md` (N̄, reductions 2.1–2.3, the
§3 obstruction, the B8 annealed benchmark, the §4 carve-outs), `Nt_attack.md` (A.1/A.2 packing, A.2.0
Merge/Prony–Hankel), `descent_certificate_roadmap.md` §1, `exponent_race.md` (the per-pair wall),
`translate_cluster_hierarchy.md` + `STATUS_convolution_residual_inequality.md` (the convolution = C1),
`audit_norm_per_rung_PROMOTED.md` §1/§4, `Proxigap/LineDecoding.lean`, `Proxigap/TwoTierMCA.lean`.
Every line tagged. Three (candidate, verdict) pairs were supplied and both survived adversarial
re-derivation; a fourth angle was named in the charge but not delivered — I report only what was
verified. Notation: line `{f₁+γf₂}`, `f₂∉C`, coset-leader form; `a = t+1`; `m₂ = k+e₂` the excess
agreement of `f₂` with `C`; `e₂ = m₂−k` the excess-agreement dial (random `f₂`: `e₂=O(log_q n)`);
`δ₂ = dist(f₂,C)/n = 1−ρ−e₂/n`; `N̄ = |{c∈C : ∃γ, spor_γ(c) ≥ a}|`; `Γ = {γ : ∃c∈C, agr(c,f₁+γf₂)≥a}`
(the LIVE CHALLENGES); `Λ₀ = C(B,⌊B/2⌋)` the frozen-strip fixed-word list.*

---

## 0. VERDICT BOX — read first

> **HEADLINE (honest): every angle bottomed out at the SAME object, and none closed it. The high-degree
> line sector reduces — unconditionally, degree-independently — to a single clean sub-claim
> `|Γ| ≤ poly(n)` worst-case (Lemma A1+ / Lemma A2), and that sub-claim is IDENTICAL to the reduced
> convolution residual of `STATUS_convolution_residual_inequality.md` §3 (the `N_{4j}(z)` seed-fibre
> count "one size down"). It is C1 = arithmetic self-averaging = the one factor `log n`. No angle
> supplied it. The net advance is a sharp degree-independent reduction plus two first-class NEGATIVE
> results (the RS-locator/resultant route and the second-moment route are each provably vacuous where it
> matters). The deployable FRI/large-e₂ case does NOT close unconditionally: it reduces GENERICALLY
> and CONDITIONALLY (on Lemma A2) to the single-γ sporadic count, with the multi-γ family sector
> provably removed — but the worst-case fold line can sit in a genuine middle gap that is untouched.**

### [THM] — unconditional, survived adversarial re-derivation (promote this session)

| # | statement | sub-regime | source |
|---|---|---|---|
| T1 | **Degree-independent reduction** `N̄ ≤ |Γ|·Λ₀`. Union bound: `N̄ = |⋃_{γ∈Γ} Λ(C,≥a,f₁+γf₂)| ≤ Σ_γ |Λ(C,≥a,f₁+γf₂)| ≤ |Γ|·max_γ|Λ_γ|`, and `max_γ|Λ_γ| ≤ Λ₀` is the frozen-strip [THM] applied **per word** to each `f₁+γf₂` (legitimate: `Λ_max` is by definition a max over ALL received words; deployed prize box is in-phase, `STATUS_convolution` §6). | in-phase base code `C` (any prize box). Keeps `C` in phase — SIDESTEPS the §3 obstruction (`D=C+⟨f₂⟩` has no in-phase RS superset) by never treating `D` as a code. `deg f₂` is a RED HERRING. | rs-locator + lemmaA2 (both verified CONFIRMED) |
| T2 | **Resultant/Hankel dichotomy (negative).** The RS-locator description `γ∈Γ ⟺ s(γ)=a+γb` meets the weight-≤w Hankel-rank variety yields a degree-≤n resultant bound `|Γ|=O(n)` **IFF** a size-`(w+1)` Hankel minor fits the length-`(n−k)` syndrome window, i.e. `2w+1 ≤ n−k ⟺ a ≥` unique-decoding radius. In the genuine list regime (`a <` UD radius, the whole prize mid-window) the resultant is degree-0 / positive-dimensional — **VACUOUS**. | dichotomy holds for all `p`; the useful side coincides exactly with regimes already covered by `|Γ|≤1`. | rs-locator (CONFIRMED) |
| T3 | **Moment-to-max impossibility (negative).** `max_{f₂∈F} X ≤ (|F|·𝔼[X^r])^{1/r} ≥ |F|^{1/r}μ`; with `|F|=Θ(q^{n−k})` and `μ=A(a)=q^{−Θ(n)}`, the loss factor `q^{(n−a+1)/r}` is EXPONENTIAL for any bounded `r`. Poly requires `r=Ω(n)` moments = the full worst case. So no bounded-order moment (incl. the second) can control the worst-case `|Γ|` over the small-e₂ family, even with EXACT Poisson concentration. | unconditional (elementary). Rules out the second-moment/concentration angle in principle. | lemmaA2 (CONFIRMED) |
| T4 | **A2.a family-emptiness.** Two live challenges `γ≠γ'` sharing an agreement set `T` force `(γ−γ')f₂|_T = (c−c')|_T`, so `f₂` agrees with a codeword on `T` ⟹ `|T| ≤ m₂`. Hence `a > m₂` ⟹ each `a`-set carries `≤1` challenge ⟹ **no multi-γ family**. (`card_inter_le_of_distinct_challenges`, Lean L554.) This is genuine code linearity, NOT intersection-only packing. | `δ₂ > δ` (i.e. `e₂ < (1−ρ−δ)n`, small-e₂ / generic high-degree incl. the 680 template). | fri-descent + lemmaA2 (CONFIRMED) |
| T5 | **e₂-axis coverage theorem (exact geometry).** Near-codeword carve-out (`mcaBadFracProx_eq_zero_of_near_codeword`, Lean L1036) is non-vacuous ⟺ `δ₂ ≤ γ_c := (1−ρ)−δ`; A2.a fires ⟺ `δ₂ > δ`. The two THM sectors COVER the whole axis `[0,1−ρ]` **IFF** `γ_c ≥ δ` ⟺ `δ ≤ (1−ρ)/2` (unique-decoding radius). Past UD (`δ > (1−ρ)/2` — the entire deployed past-Johnson regime) there is a genuine **MIDDLE GAP** `δ₂ ∈ (γ_c, δ]`, width `2δ−(1−ρ)`, where NEITHER THM sector applies. | exact thresholds; see §4 map. | fri-descent (CONFIRMED) |
| C1-carveouts | Scalar lines cost `1/|𝔽|` (`mcaBadFrac_le_of_scalar`, Lean L455); near-codeword generators cost `0` at proximity loss (`mcaBadFracProx_eq_zero_of_near_codeword`, Lean L1036). Both required — naive lemma FALSE on raw lines (`N̄=|𝔽|` blowup, §4 measured). | scalar / near-codeword (`δ₂ ≤ γ_c`). | Lean [THM], pre-existing |

### [REDUCED] — the true deliverable, one named sub-claim

> **All three angles independently reduce the high-degree line `N̄` to the SAME clean sub-claim:**
> ```
>     |Γ| ≤ poly(n)   worst-case over f₂,
>     Γ = {γ ∈ 𝔽 : ∃ c ∈ C, agr(c, f₁+γf₂) ≥ a} = the LIVE CHALLENGES.
> ```
> This is Lemma A1+ (rs-locator, lemmaA2) = Lemma A2 (fri-descent single-γ sporadic count). Via T1,
> `|Γ| ≤ poly ⟺ N̄ ≤ poly` (with `Λ₀=O(1)` at constant γ). The reduction is NOT circular and is
> strictly finer than the exponential intersection-size packing `N̄ ≤ C(M,m₂+1)/C(a,m₂+1)`
> (`Nt_attack` §A.1). [DERIV, valid reduction — verified CONFIRMED on both angles.]

### [OPEN] = C1

> **The residual `|Γ| ≤ poly` is exactly arithmetic self-averaging** — the one factor `log n`
> (`exponent_race.md` §2; `PROOF_STRATEGY.md`). Algebraically it is the count of divisors of `Xⁿ−1`
> (locators with distinct roots in `μ_n`) that the moving syndrome line `s(γ)=a+γb` hits — a
> **max-over-γ** point count. That divisor-hitting count is the seed-fibre count `N_{4j}(z)` of
> `STATUS_convolution_residual_inequality.md` §3, one size down (see §3 below). Combinatorics /
> resultants / Hankel-rank / BCH-dimension control only the mean/sum over the moving line (trivially
> `≪Λ₀`); the mean→max gap is precisely C1. **Not supplied by any angle. OPEN.**

### [RETRACTION-adjacent — first-class NEGATIVE results]

- **The RS-locator / resultant ingredient is strictly stronger than intersection-size packing yet
  VACUOUS in the regime that matters** (T2). Its linear-algebraic content is null past unique decoding
  because the excess-syndrome count `t−k` is strictly below the `2w` that Berlekamp–Massey needs to turn
  Hankel-rank into a constraint on the pencil. The only regime where the resultant gives a real
  `|Γ|=O(n)` bound (unique decoding, `e₂` small) is already covered by `|Γ|≤1` / A1−/B4(ii). No new
  ground. This upgrades the `Nt_attack` §A.1 pivot ("needs constraints stronger than intersection
  size") to a proved negative: those constraints exist, are stronger, and are vacuous here. [THM]
- **The second-moment / bounded-order concentration angle is impossible in principle** (T3). Even exact
  Poisson-ness of `|Γ|` (measured `Var/mean=1.03`, §5) bounds only the tail SIZE (Markov/Chebyshev),
  never drives heavy-tail emptiness to 0. This is `exponent_race` §3's "moments = the problem" wall in
  second-moment language. [THM]
- **No inequality was retracted here** (unlike `STATUS_convolution` where inequality (i) was false).
  The T1 reduction and the T2/T3 negatives are all sound.

---

## 1. The deployment-relevant result (FRI fold / large-e₂), stated honestly

The deployed FRI **fold line** is `f₂ = r_o` (odd part), peeled as `r_o = c_o + e_o` with generic
`wt(e_o)/n = 2δ*` (each parent-error coord hits a distinct antipodal fiber). So generically
`δ₂ = δ_o = 2δ* > δ*`, which lands in the **A2.a-fires** region (`δ₂ > δ`): the multi-γ B10 family is
PROVABLY removed [T4], and `N̄` reduces to the single-γ sporadic count = **Lemma A2**.

> **[REDUCED, generic + conditional] Deployed FRI fold sector `N̄ ⟶ Lemma A2`, family sector removed.**
> A2.a-firing is GUARANTEED when `δ* < (1−ρ)/3` (then `min(2δ*, (1−ρ)−2δ*) > δ*`). This does NOT close
> C1; it is conditional on Lemma A2 (= `|Γ|≤poly`, OPEN) and holds only for the GENERIC fold line.

**Why it is not unconditional (the honest wall):**
- For deployed `δ*` (DAS `0.338`, Johnson-edge `0.293`) we have `δ* > (1−ρ)/3 = 0.167`, so the A2.a
  lower bound fails and the **worst-case adversary** (choose `r_o` simultaneously `δ*`-close to two
  child codewords) can drive `δ_o` DOWN into the **middle gap** `(γ_c, δ]`, where the family is present
  and its MCA mass is not bounded by any current result. That gap-resident fold line IS the C1 residual,
  untouched.
- For ethSTARK (`ρ=3/4`, `δ*=0.561`): `γ_c = (1−ρ)−δ = −0.311 < 0`, so the near-codeword carve-out is
  vacuous for ALL `δ₂` and the WHOLE e₂ axis is gap; even exact codewords need the scalar carve-out. The
  clean `ρ=1/2` numbers do not transfer.

So: **the deployable case reduces (conditionally, generically) to Lemma A2, but does not close.** No
poly bound and no Lean carve-out covers the worst-case deployed fold line. Stated plainly per the
honesty discipline: **every angle bottomed out at C1.**

---

## 2. What is genuinely NEW and unconditional this session

1. **T1, the degree-independent reduction `N̄ ≤ |Γ|·Λ₀`.** Prior work (cluster note §2.1) had
   `N̄ ≤ |Λ(D,≥a,f₁)|` but pushed into the augmented code `D`, which for high-degree `f₂` has no
   in-phase RS superset (the §3 obstruction). The new step is the exact identity
   `|Λ(D,≥a,f₁)| = Σ_{γ} |Λ(C,≥a,f₁−γf₂)|` (`d=c+γf₂` unique for `f₂∉C`; `agr(c+γf₂,f₁)=agr(c,f₁−γf₂)`),
   which keeps `C` in phase and localizes ALL difficulty into `|Γ|`, fully separated from lists (already
   a theorem). The list members within a fixed-γ stratum differ by pure `C`-codewords (deg `≤k−1`)
   irrespective of `deg f₂`, and the norm-per-rung rigidity (`audit_norm_per_rung` §1) constrains exactly
   those low-degree differences — so `deg f₂` drops out. **[THM, this session.]**
2. **T2, the unique-decoding-vs-list dichotomy for the resultant** (first-class negative). **[THM.]**
3. **T3, the moment-to-max impossibility** (first-class negative). **[THM, elementary.]**
4. **T5, the exact e₂-axis coverage geometry** with the middle-gap threshold `δ > (1−ρ)/2`. **[DERIV,
   exact.]**

None of these close C1. They REDUCE and SHARPEN, and they rule out two attack families for good.

---

## 3. The single sharpest remaining open sub-claim, and its relation to the convolution residual

> **[OPEN = C1].** For a coset-leader line `{f₁+γf₂}` with high-degree `f₂` at an in-phase prize box,
> prove `|Γ| ≤ poly(n)` worst-case, where `Γ = {γ : ∃c∈C, agr(c,f₁+γf₂) ≥ a}` and, algebraically,
> `γ∈Γ` iff the affine syndrome line `s(γ)=a+γb ∈ 𝔽^{n−k}` (`a,b` = DFTs of `f₁,f₂` on the high
> frequencies `k..n−1`) admits a weight-`≤w` locator dividing `Xⁿ−1` with distinct roots in `μ_n`.

**This is the SAME object as the reduced convolution residual** of
`STATUS_convolution_residual_inequality.md` §3:
```
    Σ_{j≥1} N_{4j}(z) · C(n/4−j−1, m/4−j) ≤ Λ₀ ,   N_{4j}(z) = #{block-free size-4j seeds : p(S)=z}.
```
The identification (asserted by the rs-locator angle, `[DERIV/CONJECTURE]`, not proved — but on the
CONSERVATIVE side, claiming the residual is as hard as the known-hard C1, so it cannot inflate the
outcome): `|Γ|` = the number of syndromes on the moving line `s(γ)` that hit the divisor variety = the
`N_{4j}(z)` seed/fibre count "one size down." `STATUS_convolution` §6 already established, from the
OTHER direction, that the deployed fixed-word `Λ_max=Λ₀` is a [THM] at the prize box (above the ~146-bit
injectivity threshold, ~172–175-bit list threshold; deployed `p≈2²⁰⁰`) and that **C1's genuine residual
is EXACTLY the high-degree line sector** — the one object that cannot be brought above the injectivity
threshold for any `p`, because `C+⟨f₂⟩` sits outside the frozen strip. This session confirms the loop
closes: the high-degree line reduces back to the same `N_{4j}(z)`-style seed/divisor count. **One
problem, not two.**

Which named sub-claim is it? **Lemma A2 (= Lemma A1+ = `|Γ|≤poly`).** NOT the algebraic packing rank
bound (T2 proves that route vacuous). NOT the descent base case (the CLOSE-branch fold tower was closed
NEGATIVELY in `fold_descent_contraction.md` §5 — loses a factor `log₂n` per rung, needs `p ≥ n^{1/γ}`
vs truth `p ≥ 2^{1/γ}`; does not terminate poly). It is the arithmetic self-averaging max-over-z /
max-over-γ statement, unchanged.

---

## 4. Map of the e₂ axis: covered [THM], reduced, open — and whether generators are covered

Axis `δ₂ = dist(f₂,C)/n ∈ [0, 1−ρ]`, equivalently `e₂ = (1−ρ−δ₂)·n` from small (`δ₂` large, generic
random high-degree `f₂` incl. 680 template) to large (`δ₂` small, near-generator/near-codeword). Let
`γ_c = (1−ρ)−δ`, unique-decoding radius `= (1−ρ)/2`.

| interval on `δ₂` | e₂ regime | status | covers generators? |
|---|---|---|---|
| `[0, γ_c]` | LARGE e₂ = near-codeword generator | **[THM] unconditional `ε_mca=0`** (Lean L1036 near-codeword carve-out) | YES where `γ_c ≥ 0` (i.e. `δ ≤ 1−ρ`); EMPTY for ethSTARK (`γ_c<0`) → scalar carve-out only |
| `(γ_c, δ]` = **MIDDLE GAP** | intermediate e₂ | **[OPEN]** — NEITHER THM sector; family present + Lemma A2 residual. Nonempty ⟺ `δ > (1−ρ)/2` (past unique decoding = deployed regime). Width `2δ−(1−ρ)` (DAS `0.176`, Johnson `0.086`). | NO — genuine gap; worst-case FRI fold can land here |
| `(δ, 1−ρ]` | SMALL e₂ = generic random high-degree (incl. 680 template, FRI fold generic `δ_o=2δ*`) | **[REDUCED to Lemma A2]** — multi-γ family PROVABLY removed by A2.a [T4]; single-γ sporadic count = Lemma A2 = `|Γ|≤poly`, **OPEN** | reduces, not closed |
| scalar line `f₂=s·f₁` (off-axis) | — | **[THM]** `1/|𝔽|` (Lean L455) | YES |

**Coverage verdict:** the two THM escape sectors COVER the whole axis **iff** `δ ≤ (1−ρ)/2` (unique
decoding). At/below UD there is NO gap. PAST UD — the entire deployed past-Johnson regime — there is a
genuine middle gap of width `2δ−(1−ρ)`, plus a "reduced-to-A2" band on the small-e₂ side that is also
not unconditionally closed. So **on the e₂ axis the ONLY unconditional THM coverage is the large-e₂
near-codeword sub-interval `[0,γ_c]`** (and the off-axis scalar line). Everything else is reduced-to-A2
or open. (The orthogonal LOW-DEGREE sector `d₂ < t` with the bigger code in-phase — cluster note §2.3 —
is a separate pre-existing [THM] on the DEGREE axis, `d₂ ≲ 0.8t`, not the e₂ axis; it does not touch the
high-degree target.)

---

## 5. Numeric evidence and its scale limits

All exact/exhaustive; all `n ≤ 16` — **consistency scale only, CANNOT separate `poly(n)` from `O(1)`.**

- **T1 reduction verified exactly** (rs-locator `scratchpad/alg2.py`; lemmaA2 independent recheck at
  `p=17,n=8,k=3,a=5,f₂∉C`): `|Λ(D,≥a,f₁)| = Σ_γ|Λ(C,≥a,f₁−γf₂)|` holds identically; `N̄ ≤ |Γ|·Λ₀`
  in every cell. In-phase (`C=RS[μ₈,k=2]`, `p=1153`, `f₂`=indicator of a random 6-set, `e₂=4`, list
  regime `a=3`): `N̄=31`, `|Γ|=36`, per-challenge `Lmax=1` → `31 ≤ 36·1` (near-tight). Out-of-phase
  (`p=97`): `N̄=122`, `|Γ|=97=p` (ALL live), `Lmax=2`. **The entire in-phase/out-of-phase swing lives in
  `|Γ|` (36 vs 97=p); per-challenge lists stay `O(1)` and phase-robust** — confirming the bottleneck is
  arithmetic (`|Γ|`), not the list. [MEASURED, exact, n=8.]
- **T3 exponents verified:** `r=2` bound `(|F|𝔼[X²])^{1/2}` = `2^{66.9}` at `n=16` in-phase; `2^{9.3·10¹³}`
  at deployed `n=2⁴¹`; both `≫ Λ₀=6`. Poly needs `r=Ω(n)` moments. [MEASURED + DERIV.]
- **T4 / Poisson decoupling** (`experiments/a2_second_moment.py`, `a2_ctrl.py`): gas-alive control
  `p=97, n=16, k=5, a=8`: `Var/mean=1.033`, `𝔼[N²]/mean=2.289=1+mean`, exact Poisson(1.256) histogram.
  In-phase `p=10337`: generic and small-e₂-planted `f₂` give `N̄≡0`. [MEASURED, exact, n=16.]
- **§4 blowup / carve-out (naive lemma FALSE):** `a2_joint_align.py`. In-phase `p=10337`, jointly-aligned
  near-codeword pencil at common `j≥m−1=7`: `N̄ = 9,9,8,7,6,5` exactly (`Var=0`, deterministic algebraic
  blowup) vs `N̄=0` for coset leaders. `p=97` control: mean JUMPS from `~1.3` to `9.8` at `j=7`. This is
  the §4 sec-4 family removed by the leader carve-out (`mcaBadFrac_translate` [Lean]). The heavy tail is
  the jointly-aligned pencil, NOT the small-e₂ near-generator. [MEASURED, exact.]
- **T2 / T5 threshold arithmetic** (exact, `ρ=1/2`): rank-wall `2w+1 ≤ n−k` first holds at `a=6 =` UD
  radius for `n=8,k=2` (resultant regime), where `N̄=0` already; vacuous throughout the list regime.
  Middle-gap widths reproduce: DAS `0.176`, Johnson `0.086`, UD-edge `0`, ethSTARK `γ_c<0` (whole axis
  gap). [DERIV, exact arithmetic.]

**Scale caveat (load-bearing).** `n ≤ 16` is the audit MITM consistency scale; `p ≈ n²` "gas-dead-by-
measurement" is NOT algebraic in-phase (deployed `~172–175` bits, `audit_norm_per_rung` §4). None of the
`|Γ|` numerics can rule out a super-poly `|Γ|` emerging only at large `n` — that separation IS C1. No
load-bearing step depends on the numerics: T1 is a union bound, T2/T5 are Hankel/dimension counts, T3 is
elementary. The MEASURED `|Γ|=36` in-phase is not a proved poly bound.

---

## 6. Ledger

| # | claim | tag |
|---|---|---|
| 1 | degree-independent reduction `N̄ ≤ |Γ|·Λ₀` (union bound + per-word frozen strip); sidesteps §3 obstruction | **[THM, this session]** (rs-locator, lemmaA2; both CONFIRMED) |
| 2 | RS-locator/resultant dichotomy: `|Γ|=O(n)` iff `a ≥` UD radius; VACUOUS in list regime | **[THM]** (first-class negative) |
| 3 | moment-to-max impossibility: loss `q^{(n−a+1)/r}`, poly needs `r=Ω(n)` moments | **[THM, elementary]** (first-class negative) |
| 4 | A2.a family-emptiness `a>m₂` ⟹ no multi-γ family (code linearity, Lean `card_inter_le_of_distinct_challenges`) | **[THM]** |
| 5 | exact e₂-axis coverage; THM sectors cover all iff `δ ≤ (1−ρ)/2`; middle gap width `2δ−(1−ρ)` past UD | **[DERIV, exact]** (T5) |
| 6 | scalar `1/|𝔽|` + near-codeword `ε=0` carve-outs (Lean L455, L1036); naive lemma FALSE on raw lines | **[THM, Lean]** (pre-existing) |
| 7 | high-degree line `N̄` ⟶ `|Γ| ≤ poly` = Lemma A1+ = Lemma A2 | **[REDUCED]** (valid reduction, verified) |
| 8 | deployed FRI fold ⟶ Lemma A2, family removed (generic `δ_o=2δ*`); worst-case fold in middle gap untouched | **[REDUCED, generic + conditional]** |
| 9 | `|Γ| ≤ poly` = divisor-of-`Xⁿ−1` hitting count = `N_{4j}(z)` "one size down" = `STATUS_convolution` §3 residual | **[DERIV/CONJECTURE]** (identification asserted, conservative side) |
| 10 | the residual `|Γ| ≤ poly` = arithmetic self-averaging = one factor `log n` | **[OPEN = C1]** |
| 11 | annealed `𝔼_{f₂}[N̄] ≤ A(a) = C(n,a)q^{k+1−a} ≪ 1` (gas dead in expectation) | **[THM, Lean B8]** — context only, NEVER used as worst-case bound |
| 12 | CLOSE-branch fold tower does not terminate poly (loses `log₂n`/rung) | **[DERIV, negative]** (`fold_descent_contraction` §5) |
| 13 | all `|Γ|`/Poisson/blowup numerics `n ≤ 16`, consistency scale, cannot separate poly from O(1) | **[MEASURED, exact, scope-limited]** |

**Net.** Two verified angles independently produced the SAME degree-independent reduction
`N̄ ≤ |Γ|·Λ₀` [THM] and two first-class negatives (RS-locator/resultant vacuous, second-moment
impossible). The third verified the exact e₂-axis coverage geometry and reduced the deployed FRI fold
GENERICALLY and CONDITIONALLY to Lemma A2, with a genuine middle gap remaining past unique decoding. No
angle closed C1. The high-degree line residual is exactly `|Γ| ≤ poly` = the `STATUS_convolution` §3
`N_{4j}(z)` residual = arithmetic self-averaging = the one factor `log n`, OPEN. **The honest advance is
a sharp reduction and two dead attack families — a materially sharper footing (one named, evidence-
supported, falsifiable sub-claim whose fixed-word half is a [THM]), not a proof of C1.**
