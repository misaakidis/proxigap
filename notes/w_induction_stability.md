# w-induction degree stability — UNSTABLE: forced-factor degree = w, verified exactly

*2026-07-21. Round 6, lemma #1 option (A): is the fixed-`n` `w`-induction
(`conditioned_Rk_route.md` §2, [PLAUSIBLE]) degree-stable? Attack: derive the higher rungs'
constrained-family expansion exactly and track the forced-factor degree. Script:
`experiments/w_induction_stability.py` (censusA-style, exact). Companion to
`tower_kappa_audit.md` §8. **Verdict: UNSTABLE — degrees accumulate as `2·⌊w/2⌋ = w`.**

---

## 0. Verdict

**The forced-factor / core object of the `w`-rung's conditioned-`R_k` expansion has degree exactly
`w` (in `r`), i.e. `⌊w/2⌋` in `c`. It is NOT stable at 2.** The corpus's "only `w=2` objects
`W(η,ν)` appear" (`conditioned_Rk_route.md` §7 I2) is a **single-constraint artifact** — it was
verified for the `Σc=Σc'` family, which is the `w=2` base (one even condition). Adding the further
even conditions of higher rungs raises the degree one-for-one. Exact chain checks reproduce brute
force at `w=2,4` and the core-object identity at `w=8`:

| rung | even constraints `M` | core object `W_M(η,ν)` | degree in `r` | degree in `c` | chain = brute |
|---|---|---|---|---|---|
| `w=2` | `{1}` | `Σ_r e_p(η₁r² + νr)` | 2 | 1 | 576 = 576 ✓ |
| `w=4` | `{1,2}` | `Σ_r e_p(η₁r² + η₂r⁴ + νr)` | **4** | **2** | 8064 = 8064 ✓, 512 = 512 ✓ |
| `w=8` | `{1,2,3,4}` | `Σ_r e_p(η₁r²+η₂r⁴+η₃r⁶+η₄r⁸ + νr)` | **8** | **4** | I2 verified (`err 3e−15`) |

All identities exact to machine precision (`≤3·10⁻¹²`). So option (A) is **refuted**: OSV's degree-2
bound does not close the induction; degrees grow, and OSV's saving `η_d ≥ c(7ε/9)^{d−1}/(d−2)!` decays
super-exponentially in `d` (`tower_kappa_audit.md` §8).

---

## 1. The exact expansion at the `w`-rung

The `w`-rung's even layer is the `⌊w/2⌋`-condition system `Sol_M = {(c,c') : Σc_i^m = Σc'^m_i,
m∈M}`, `M={1,…,⌊w/2⌋}` (with `c=r²`). Detect each constraint `m` with frequency `η_m`. Generalising
`censusA_conditioned_Rk_attempt.md` §1:
```
   E[R_k | Sol_M] = (4^k /(p^{|M|+1} |Sol_M|)) Σ_{η∈𝔽_p^{|M|}} Σ_ξ T(η,ξ),
   T(η,ξ) = Σ_j C(2k,j) Φ_j(η,ξ) Φ_{2k−j}(−η,ξ),
   Φ_j(η,ξ) = Σ_{c∈μ_h^κ} e_p(Σ_{m∈M} η_m Σ_i c_i^m) A_ξ(c)^j.
   L(η,ξ,j) = Σ_{c∈μ_h} e_p(Σ_m η_m c^m) f_ξ(c)^j            (one slot)
            = ½ Σ_{r∈μ_n} e_p(Σ_m η_m r^{2m}) cos^j(2πξr/p)   (free completion, c=r², even)
            = 2^{−(j+1)} Σ_l C(j,l) W_M(η,(j−2l)ξ),
   W_M(η,ν)  = Σ_{r∈μ_n} e_p( Σ_{m∈M} η_m r^{2m} + ν r ).      (★ the core object)
```
**`(★)` has degree `2·max(M) = 2·⌊w/2⌋ = w` in `r`.** The `r^{2m}` term is present and non-removable
for each active `η_m` — verified: I1 (free completion) and I2 (the `W_M` identity) hold exactly at
`M={1},{1,2},{1,2,3,4}`, and the full chain `E[R_k|Sol_M]` reproduces brute force at `w=2,4`.

**Why §7 saw only degree 2.** §7's family was the *single* constraint `Σc=Σc'` (`M={1}`), so
`Σ_m η_m r^{2m} = η₁r²` — degree 2. That is the `w=2` base, not a step of the `w`-induction. The step
`w=2→4` genuinely introduces `η₂r⁴` (degree 4); the fold analysis of `tower_kappa_audit.md` §8 (degree
`⌊w/2⌋` in `c`) is confirmed, and the §2 "error needs `w=2` on `μ_n`" reading is **wrong**.

## 2. Self-similarity — a clean recursion, but it bottoms out at degree 2

`(★)` is genuinely self-similar but **not** degree-reducing: `W_M(η,ν)` is a slice of the full
`w`-dimensional seed `P(t)=Σ_{r∈μ_n} e_p(Σ_{l=1}^{w} t_l r^l)` — it *is* a `w`-object on `μ_n`. So the
`w`-rung's conditioned-`R_k` error is controlled by the **same class of object it is trying to
bound**, one power-degree lower on the even side (`⌊w/2⌋` in `c` on `μ_h`). This gives the honest
recursion:
```
   (conditioned R_k at rung w)  ⟸  max_{η,ν} |W_M(η,ν)|,  deg_c = ⌊w/2⌋, on μ_h,
```
and `max|W_M|` is exactly OSV's `S(μ_h; f)` with `deg f = ⌊w/2⌋`. The recursion **bottoms out at
`deg_c = 2`** (OSV Lemma 3.7, binomial, `τ≥p^{3/7}`, `η₂≈0.056`) and `deg_c = 1` (`w=2`, BGK, any
`τ≥p^ε`). For `deg_c ≥ 3` (`w≥6`) OSV's `η_d` is `≤3·10⁻³` and the subgroup floor rises — no useful
bound. At the prize scale `w=Θ(n)`, `deg_c=⌊w/2⌋=Θ(h)` is comparable to the subgroup order, so the
phase is an arbitrary function on `μ_h` (Lagrange) — **provably no cancellation**.

## 3. Composed statement and what remains

**Refuted:** option (A) (degree-stable fixed-`n` `w`-induction). The tower's per-rung error degree is
`w`, not 2.

**What is banked (unchanged from `tower_kappa_audit.md`):**
- `w=2` rungs (`deg_c=1`): BGK at every density. **[THM]**
- `w=4` rungs (`deg_c=2`): OSV Lemma 3.7 on `τ≥p^{3/7}`. **[THM on OSV]**

**The sharpest replacement lemma (the residual, now pinned):**
> **Lemma #1 (open).** For `μ_h ≤ 𝔽_p^×`, `|μ_h|=h≍√p`, and `f(c)=Σ_{m=1}^{d} η_m c^m` with
> `η_d≠0`, a power-saving bound `max_{η≠0,ν} |Σ_{c∈μ_h} e_p(f(c)+νr)| ≤ θ_d·h` with `θ_d<1`
> **uniform in the degree `d = ⌊w/2⌋` up to `d=Θ(h)`**.
>
> OSV gives this for `d≤2` (with `θ_d = p^{−η_d}`, `η_d→0` super-exponentially); it is **[NOT FOUND]
> and provably impossible by subgroup sums once `d ≍ h`** (arbitrary phase). This is *the* high-`w`
> tower obstruction, and it is **not** the same object as the `w=2` seed — it is a genuinely
> higher-degree family, growing with the rung.

**Consequence.** The fold tower is **not** covered by iterating a fixed degree-2 lemma. The
"banked-except-one-named-lemma" status of `tower_kappa_audit.md` stands, and the named lemma is now
sharply the **growing-degree subgroup-sum bound (Lemma #1 above)** — which no banked tool (BGK is
degree-1; OSV is degree-`O(1)` with `η_d→0`) supplies, and which is impossible in the prize regime
`d=Θ(h)`. The `κ=3` conic `R_3` remains a separate unreached object.

## 4. Evidence ledger

| claim | status |
|---|---|
| `w`-rung core object `= W_M(η,ν)`, `deg_r = 2⌊w/2⌋ = w` | **[THM, verified]** — I1/I2 exact, `w=2,4,8` |
| chain `E[R_k\|Sol_M]` = brute force | **[VERIFIED]** — `w=2`: 576; `w=4`: 8064, 512 (exact) |
| "only `w=2` objects appear" | **single-constraint (`w=2`) only** — false for `w≥4` |
| fixed-`n` `w`-induction degree-stable (option A) | **[REFUTED]** |
| self-similar recursion, bottoms out at `deg_c=2` | **[DERIV]** |
| Lemma #1 (growing-degree subgroup sum) | **[OPEN / impossible at `d≍h`]** |
