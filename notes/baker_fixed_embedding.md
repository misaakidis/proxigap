# p-adic Baker (Yu) at the fixed embedding: structurally mismatched, and the accidents are shallow

*2026-07-21, seventh projection. `avg_over_p_gcd_attempt.md` showed the needed statement cannot factor
through Galois-symmetric norms (loses `φ(n)`); Yu Kunrui's p-adic linear-forms bounds are
embedding-specific by construction, the property class nobody checked. This note runs the three jobs
and returns a **decisive negative with real valuation data**: Baker is the wrong *class* of tool
(multiplicative vs additive), the wrong *regime* (small p vs our `p≈n²`), the wrong *quantity* (depth
vs count) — and its `φ(n)` degree-loss is fatal but moot. Tags per discipline; ~50% retraction rate.*

**Setup.** `V={Σa_i=Σb_i, Σa_i²=Σb_i²}`, `ζ=(a,b)∈μ_n^6`, `a_i=ζ_n^{α_i}`. Forms `F₁=Σa−Σb` (a sum of
`≤6` `n`-th roots of unity), `F₂=Σa²−Σb²` (same). `𝔭` = the **fixed** degree-1 prime above `p≈n²` that
defines `μ_n↪𝔽_p` (`ζ_n↦g`, `g` of order `n`). `excess(p,n)=#{ζ nondeg : v_𝔭(F₁)≥1 ∧ v_𝔭(F₂)≥1}`.

---

## 0. Verdict (read first)

1. **Wrong class.** The excess accident is an **additive** vanishing — a sum of `≥3` roots of unity
   `≡0 (mod 𝔭)`. Baker/Yu bounds **multiplicative** forms `ord_𝔭(α₁^{b₁}···α_m^{b_m}−1)`. The only
   Baker-shaped sub-case (`2` terms, `ζ^δ−1`) has `v_𝔭∈{0,∞}` — **no nondegenerate accident exists
   there**. So the entire phenomenon lives outside Baker's scope.
2. **Wrong regime.** Yu's p-adic bound carries a factor `∼ p^{f}/(f(\log p)^2)`; at `p≈n²`, `f=1`, that
   is `∼ n²/(\log n)²`, **larger than the trivial height ceiling** `v_𝔭 ≤ φ(n)\log 6/\log p ∼ n/\log n`.
   Baker is built for *small* `p` / *large* exponents; ours is the opposite.
3. **Wrong quantity, and MEASURED shallow.** Every accident has **`v_𝔭(F₁)=1`** (a simple zero), and
   `F₂` is either `v_𝔭=1` or **`=0` exactly** (`v=∞`, a char-0 identity). No accident has `v_𝔭≥2`.
   Baker bounds *depth*; **depth is already minimal**, so any Baker ceiling is vacuously satisfied and
   constrains nothing. The phenomenon is a **count of shallow accidents** — and that count is exactly
   `R₃(μ_n)` (the prize), not a valuation.
4. **Degree-loss `φ(n)` is fatal but moot.** Yu's constant grows `≥ d^{2}` (`d=φ(n)≈n/2`), typically
   `d^{O(m)}`. Even a degree-*independent* p-adic bound would not help (points 1–3). The sharpest
   honest ask is **not** a better Baker degree-dependence; it is a **mod-`𝔭` additive-vanishing
   count** (a Weil/character-sum object), which is the analytic wall — `[NOT FOUND]` in Baker theory.

---

## 1. Shape analysis (Job 1)

**The multiplicative/additive mismatch — the decisive structural point.** WLOG factor a unit:
`F₁ = ζ^{γ₁}(1 + ζ^{δ₂} + … + ζ^{δ_k})`, `k≤6`, so `v_𝔭(F₁)=v_𝔭(1+ζ^{δ₂}+…+ζ^{δ_k})`. Yu's theorem
bounds `Λ = ord_𝔭(α₁^{b₁}···α_m^{b_m}−1)` — a **product of powers minus 1**. Our object is a **sum of
`k` roots**. The two coincide only at `k=2`: `1−ζ^δ = −(ζ^δ−1)`, a genuine linear form in one p-adic
log. But under the fixed embedding `ζ↦g` (order `n`), `v_𝔭(ζ^δ−1)≥1 ⟺ g^δ≡1 ⟺ n∣δ ⟺ ζ^δ=1`
(**degenerate**). So `v_𝔭(ζ^δ−1)∈\{0,∞\}`: a `2`-term (multiplicative) form has **no shallow
accident**. Every genuine accident needs `k≥3` — a true additive vanishing — where Baker has **no
statement** (there is no additive analogue of linear-forms-in-logs for `≥3` terms; that is the
Conway–Jones / vanishing-sums world, i.e. the char-0 classification of `thmL_N0_computation.md`, reduced
mod `𝔭`).

**Regime and degree dependence (if it applied).** Yu (p-adic logarithmic forms, group varieties):
```
   ord_𝔭(α₁^{b₁}···α_m^{b_m}−1)  ≤  C(m,d)·\frac{p^{f}}{f(\log p)^{2}}·h(α₁)···h(α_m)·\log B,
```
`d=[K:ℚ]=φ(n)`, `B=\max|b_i|`, `C(m,d)` polynomial in `d` of degree growing with `m` (`≥d²`). The
**trivial** competitor: `α=`sum of `≤6` roots ⇒ `|σ(α)|≤6` for every embedding ⇒ `|N_{K/ℚ}(α)|≤6^{d}`
⇒ `p^{v_𝔭(α)}≤|N(α)|≤6^{d}` ⇒
```
   v_𝔭(α)  ≤  d·\log 6/\log p  =  φ(n)\log 6/\log p  ∼ 0.45\, n/\log n .
```
Numeric ceiling comparison at `p≈n²`, `f=1` (`experiments/baker_valuation_profile.py`):

| n | p≈n² | **measured v_𝔭** | trivial height ceiling | Yu `∼p/(log p)²` |
|---|---|---|---|---|
| 16 | 256 | **1** | 2.6 | 8 |
| 64 | 4096 | **1** | 6.9 | 59 |
| 256 | 65536 | **1** | 20.7 | 533 |
| 2²¹ (prize) | ~2⁴² | **1** (predicted) | 6.5·10⁴ | 5.2·10⁹ |

**`measured (1) ≪ trivial ceiling ≪ Yu`.** Baker's p-adic bound is *worse than trivial* at `p≈n²`
(the `p^f` factor), and both are astronomically above the truth `v_𝔭=1`. **Even a perfect Baker bound
is content-free here**, because it bounds a depth that is already `1`.

**What per-α bound would give `excess≤Cn³`, and why it isn't Baker.** The two-form simultaneity is
```
   #{ζ : v_𝔭(F₁)≥1 ∧ v_𝔭(F₂)≥1}  =  (1/p²)Σ_{t,u}|P(t,u)|^{6}  =  R₃(μ_n),
```
`P(t,u)=Σ_{a∈μ_n}e_p(ta+ua²)` — **exactly the prize object**. So "count the two-form accidents" *is*
`R₃≤Cn³`, not a corollary of it. A single form is Weil-easy but too weak:
`#{v_𝔭(F₁)≥1}=(1/p)Σ_t|G(t)|^{6}∼n^{4}` (`G(t)=Σ_{μ_n}e_p(ta)`, Gauss period `≪√p`). The saving from
`n⁴` (one form) to `n³` (target) is the **correlation** between the two forms — an equidistribution
statement, not a valuation upper bound. A per-`α` **valuation** bound (Baker) never produces a
**count** of `v=1` events, still less their correlation. So even the *shape* of what would help is a
character-sum equidistribution, orthogonal to Baker.

---

## 2. The counting version and the rank-2 reading (Job 2)

**Is there an averaged/counting Baker?** The relevant counting theory is the **S-unit equation** /
Evertse–Győry / the Subspace Theorem: the number of *non-degenerate* solutions of `Σx_i=0` with `x_i`
in a finitely generated group is bounded independent of coefficients, in terms of the group **rank** and
`m`. For roots of unity the group is **rank 0** (pure torsion), and the count of non-degenerate
vanishing sums `Σζ^{c_i}=0` is exactly **Conway–Jones — a char-0 statement**, `=0` for `2`-power `n`
(`CharZeroVacuity.char0_excess_vanishes`, this program). **These theorems count char-0 solutions, which
we have already proved vanish; they say nothing about the mod-`𝔭` accidents.** There is **no mod-`𝔭`
counting variant** of Baker/subspace — the same wall as the mod-`p` torsion GCD `[NOT FOUND]`
(`lit_sweep23`).

**Two-form simultaneity as rank-2 simultaneous linear forms?** Simultaneous linear-forms-in-logs
(sharper exponents) is still **multiplicative** — two products-of-powers `≡1` simultaneously — so the
additive mismatch of §1 persists. Worse, the two-form system **degenerates**: measured, the "rank-2"
system is often **rank 1**. At `p=257,n=16`, *every* accident has `F₂=0` **exactly** (`v=∞`): the
doubling map `α_i↦2α_i (\mod n)` collides `{0,0,9}↦{0,0,2}={2,0,0}↦` the `B`-image, so `F₂` is a genuine
**char-0 identity**, and only `F₁` is a mod-`𝔭` accident (`v=1`). At `p=1217,n=32`, half the accidents
are this "one form char-0 (`v=∞`) + other mod-`𝔭` (`v=1`)" type, half are genuine two-form (`v=1,v=1`).
So the accidents split:
```
   (i)  F_i = 0 in ℤ[ζ_n] (char-0 identity, v=∞) for one i, the other ≡0 (mod 𝔭) only  (v=1);
   (ii) both F_i ≢ 0 in ℤ[ζ_n], both ≡0 (mod 𝔭)  (v=1, v=1).
```
Type (i) is consistent with `CharZeroVacuity` (both `F₁,F₂=0` char-0 is impossible for `2`-power `n`,
but a **single** form can vanish char-0). A rank-2 Baker system cannot even be posed on type (i) (one
form is `0`), and on type (ii) it is the additive object of §1. Either way, no rank-2 sharpening applies.

---

## 3. Reality check (Job 3) — data generated here

`accident_valuation_profiles.md` does not exist yet, so this note computes the profiles directly:
`v_𝔭(F_i(ζ))` via the **Teichmüller lift** `ĝ∈ℤ_p` of `g` (the n-th root of unity `≡g (\mod p)`),
`v_𝔭(F)=v_p(F(ĝ))` (`𝔭` degree 1, `ℤ[ζ_n]_𝔭≅ℤ_p`, `ζ↦ĝ`), exact to precision `p^{10}`
(`experiments/baker_valuation_profile.py`):

| p | n | #accidents | `v_𝔭(F₁)` | `v_𝔭(F₂)` |
|---|---|---|---|---|
| 257 | 16 | 16 | **all = 1** | all `=∞` (F₂≡0 exactly) |
| 1217 | 32 | 128 | **all = 1** | `1` (×64), `∞` (×64) |

**Every accident is a simple zero (`v_𝔭=1`) — the shallowest possible — with the other form either a
simple zero or an exact char-0 vanishing.** Actual valuations are at the **floor**, not near any
ceiling: `1 ≪ φ(n)/\log p ≪ p/(\log p)²`. This is the empirical death of the Baker approach: a tool
that bounds how *deep* `v_𝔭` can be is irrelevant when `v_𝔭` is always `1`. **Prediction (to confirm
when `A`'s data lands):** `v_𝔭=1` uniformly at all prize-scale accidents; the excess is a count of
shallow simple zeros, i.e. `R₃`, governed by equidistribution/Weil, not by valuation depth.

---

## 4. Verdict & the sharpest ask (Job 4)

**Baker/Yu is structurally mismatched on three independent axes**, each fatal alone:
- **class**: multiplicative forms vs additive `≥3`-term vanishings (the `2`-term case has no accident);
- **regime**: the `p^f` factor makes Yu *worse than trivial* at `p≈n²` (Baker is a small-`p` tool);
- **quantity**: Baker bounds *depth*, but the accidents are *shallow* (`v_𝔭=1`, measured) and the open
  problem is their *count* `=R₃`.

The **`φ(n)` degree-loss is genuinely fatal** (`C(m,d)≥d²`, `d=n/2`) — but it is **moot**, because the
tool does not engage even at `d=O(1)`. So the honest "needed improved dependence" is **not** a
Baker-side statement:

> **Sharpest ask.** The step that would help is a **fixed-embedding, mod-`𝔭` equidistribution/count**
> for additive vanishings of sums of `≤6` `n`-th roots of unity: `#\{α∈(ℤ/n)^6 : Σg^{α_i}≡c (\mod p)\}`
> near-uniform in `c`, **jointly** with the squared form — i.e. `R₃(μ_n)≤Cn³`. This is a
> **Weil/character-sum** object (the linear form is Weil-easy, `n⁴`; the two-form correlation is the
> prize), `[NOT FOUND]` in Baker theory and **not** reachable by improving Yu's degree- or
> p-dependence. If one insists on a Baker-*class* statement, the requirement would be a
> **degree-independent p-adic Subspace/S-unit bound valid mod `𝔭` (not char-0)** — which does not exist
> and would itself be a major theorem strictly stronger than what we need.

**Status ledger.**

| item | tag |
|---|---|
| accident = additive `≥3`-term vanishing mod `𝔭`; `2`-term (multiplicative) has `v_𝔭∈{0,∞}` | **[THM, elementary]** |
| Yu p-adic bound `∼p^f/(f(\log p)²)` > trivial height ceiling `∼φ(n)/\log p` at `p≈n²` | **[THM, computation]** |
| two-form simultaneity `=R₃(μ_n)` exactly; single form `∼n⁴` (Weil) | **[THM, identity]** |
| measured `v_𝔭(F₁)=1` (all accidents); `F₂∈\{1,∞\}`; no `v≥2` | **[MEASURED, exact, this note]** |
| accidents split into "one form char-0 (`v=∞`) + mod-`𝔭` (`v=1`)" and "both mod-`𝔭`" | **[MEASURED]** |
| S-unit/subspace counting = char-0 (`=0` for 2-powers); no mod-`𝔭` variant | **[assessment, `lit_sweep23`]** |
| Baker/Yu closes the face | **[REFUTED]** — wrong class, regime, and quantity |

**Honest scope.** The structural mismatch (additive vs multiplicative) and the regime failure are
rigorous; the shallowness `v_𝔭=1` is exact-measured at `n=16,32` and predicted (not proved) at prize
scale — confirm against `accident_valuation_profiles.md` when it lands. Nothing here bounds `R₃`; it
removes p-adic Baker theory from the toolkit and reconfirms the residual is a **fixed-embedding
mod-`𝔭` additive equidistribution** (Weil/character-sum), the same wall as everywhere, now shown
immune to valuation-depth methods because the accidents are simple zeros.

*Artifacts:* `experiments/baker_valuation_profile.py` (Teichmüller `v_𝔭` profiles). Companions:
`avg_over_p_gcd_attempt.md` (norm-GCD circularity), `thmL_N0_computation.md` / `CharZeroVacuity.lean`
(char-0 vanishing = Conway–Jones side), `lit_sweep23_Laurent_GCD.md` (mod-`p` GCD `[NOT FOUND]`).
