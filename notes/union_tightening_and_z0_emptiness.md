# The agreement-level union is O(d₀), and z=0 block-free emptiness is capacity, not a theorem

*2026-07-22, bookkeeping agent. Two bounded results that were flagged as load-bearing gaps.
Charge: (1) tighten the factor-`n` agreement-level union of the interleaved envelope
(`prize_claim_envelopes_in_phase.md` §1a/§3b, the "single highest-value refinement"); (2) decide
whether the census fact `G_bf(0)=0` (`blockfree_census_B4.md` §2) is a theorem. Companions:
`audit_norm_per_rung_PROMOTED.md` (the per-level [THM]), `gas_death_capacity_law.md` §5,8 (z=0
condensate + capacity law), `incomplete_splitting_delineation.md` §3 (the member heights bound),
`core_object.md` (the fold descent). Scripts (NEW): `experiments/union_tightening.py` (item 1,
extends `prize_claim_envelopes.py`), `experiments/z0_emptiness_probe.py` (item 2). All arithmetic
rows [DERIV]; all census rows [MEASURED]. `w=2` is the degenerate corner and plays no evidentiary
role except where explicitly named. p_min discipline throughout.*

---

## 0. Headlines

1. **Item 1 — PARTIAL restoration.** The conservative factor-`n` collapses to **`O(d₀)` = `O(γn)` =
   `O(n/B)`** as a **[THM]** (exact dyadic-decay union sum), via two exact facts: the level union is
   a **disjoint partition** (each codeword has one agreement level), and `Λ_max(m′) = C(B(w′),⌊B/2⌋)`
   **halves its exponent at every dyadic block boundary**, so the sum is dominated by the first block
   whose width is `≤ d₀/2`. This saves **~4 bits** base / **12–16 bits** interleaved. It moves the
   interleaved ρ=1/2 in-box δ\* from 0.375 to **0.388** but does **NOT** reach the phase edge or fit
   `2²⁰⁰`. The aspirational `O(B)` (which *would* restore the phase edge, δ\*≈0.418 at every rate) is
   **refuted as a counting bound** and requires a per-received-word level-sparsity input that
   rigidity does not supply. Net: the box gap is narrowed (271→**259** bits at ρ=1/2), not closed.
2. **Item 2 — `G_bf(0)=0` is NOT a special theorem; it is z=0 orbit-gas sub-criticality.**
   Decisively measured: at the one cell where the block-free z=0 *average* exceeds 1 within reach
   (**n=16, w=3, p_min=17**: `A0 = N_bf/p^w = 2.2`), `G_bf(0)=0` still holds — but only because z=0 is
   **dilation-fixed**, so block-free z=0 sets come in **orbits of size ~n**, and `2.2/16 < 1` is
   sub-critical. Push to an **orbit-supercritical** cell (**n=64, w=3, p=193**, `A0/n ~ 10⁶`) and
   block-free z=0 sets **reappear by the hundreds** (336 in one MITM split). The census's `G_bf(0)=0`
   is exactly the capacity/gas-death law applied to the z=0 cell. What **is** a theorem: the
   **char-0 converse** (z=0 ⟹ full-coset union, block-full) and the **worst-case threshold**
   (`G_bf(0)=0` unconditionally once `log₂p > (n-1)log₂n/(2w) ≈ (log₂n)/(2γ)`), the member/one-sided
   half of the norm-per-rung inequality.

---

## 1. Item 1 — the factor-`n` agreement-level union, tightened

### 1.1 Setup and the two exact facts

Fixed received word `f : μ_n → 𝔽_p`. The one-sided δ-ball list is
`Λ(C,δ,f) = { g ∈ RS[F,μ_n,k] : |{x : g(x)=f(x)}| ≥ (1-δ)n }`. For each `g` its agreement set is
`M_g = {x : g(x)=f(x)}`; the dictionary (`core_object.md`, `dictionary_m_w_delta_rho.md`) puts `g`
in the fibre `E_{w'}^{-1}(z'(f))` at level `m' = |M_g|`, `w' = m'-k`.

> **Fact A (disjoint partition) [THM, elementary].** Each codeword `g` has **exactly one** agreement
> size `m_g = |M_g|`. So `Λ(C,δ,f) = ⨆_{m′≥(1-δ)n} Λ^{=m′}(f)` is a **partition** by exact agreement,
> and `|Λ(C,δ,f)| = Σ_{m′} |Λ^{=m′}(f)|` **exactly** — no over-count. (This settles the charge's
> "can one codeword appear at multiple levels": it cannot. It also means the sum is legitimate but
> *irreducible by de-duplication* — the factor `n` is the **number of levels**, and that is what must
> be cut, not a multiplicity.)

> **Fact B (dyadic decay of the per-level bound) [THM, from the audit].** In the rigid regime
> `γ ≥ γ*` the audited [THM] (`audit_norm_per_rung_PROMOTED.md` §1) gives
> `|Λ^{=m′}(f)| ≤ Λ_max(m′) = C(B(w′), ⌊B(w′)/2⌋)`, `B(w′) = n/d₀(w′)`, `d₀(w′)` = least 2-power `>w′`.
> `B(w′)` is **constant across a dyadic block** `w′ ∈ [d₀/2, d₀)` and **halves at each block
> boundary**. Since `C(B,⌊B/2⌋) ≈ 2^B/√B`, the per-level bound **square-roots** at each boundary:
> `Λ_max` on block `i+1` is `≈ Λ_max(block i)^{1/2}`.

### 1.2 The tightened union [THM]

Let `m₀ = ⌈(1-δ)n⌉`, `w₀ = m₀-k`, `d₀ = d₀(w₀)`, `B = n/d₀`, `j₀ = ⌈log₂(w₀+1)⌉` (so `d₀ = 2^{j₀}`).

> **[THM] (O(d₀) one-sided union).**
> ```
> |Λ(C,δ,f)| = Σ_{m′≥m₀} |Λ^{=m′}(f)|          (Fact A, exact partition)
>            ≤ Σ_{w′=w₀}^{n-k} C(B(w′), ⌊B(w′)/2⌋)   (Fact B, per level)
>            = C(B,⌊B/2⌋) · [ (d₀ - w₀) + Σ_{i≥1} (block-i width)·2^{-(1-2^{-i})B} ]
>            ≤ (d₀ - w₀) · C(B,⌊B/2⌋) · (1 + o(1))   =  O(d₀)·C(B,⌊B/2⌋).
> ```
> **First-block width** `d₀ - w₀ ≤ d₀/2 ≤ w₀ = γn` (since `d₀ ≤ 2w₀`). The geometric tail sums to
> `< 1` for `B ≥ 4` (ratio `≤ 2^{1-B/2}`; `= 2^{-3}` at the phase-edge `B=8`). **The audit's factor
> `n` is replaced by `d₀ - w₀ = O(d₀) = O(γn) = O(n/B)`.**

The exact sum is computed in `union_tightening.py` (`exact_union_bits`, summing the true
`C(B(w′),·)` over every dyadic block) and matches the `(d₀/2)·C(B,⌊B/2⌋)` closed form to `<0.1` bit.

### 1.3 Why `O(B)` is NOT provable by counting (honest limit)

The charge asked whether the levels are `d₀`-quantized (only `d₀ | m′` nonempty). **They are not, in
the counting bound.** In the rigid regime a fibre at level `m′` is a coset-exchange class: a fixed
core `R` (which may include one *partially* filled μ_{d₀}-coset that is **frozen**, i.e. not
swappable, since only *full* cosets can be exchanged — `audit` §1 rung step) plus `t = ⌊m′/d₀⌋`
freely-chosen full cosets. The maximum over `z` is:
- `d₀ | m′`: pure condensate `C(B, m′/d₀)`, `= C(B,⌊B/2⌋) = Λ_max` at `m′ = n/2`;
- `d₀ ∤ m′`: one frozen coset ⟹ `≤ C(B-1, ⌊(B-1)/2⌋) ≈ Λ_max/√2` — **smaller by a constant, not
  empty**.

So across the `~d₀/2` levels of the dominant block, **each** supports a near-maximal exchange class.
`O(B)` would require that only `O(B)` of these `d₀/2` levels are **nonempty for a fixed `f`** — a
level-sparsity statement about the received word, which (i) the max-fibre counting cannot deliver
(it is level-uniform) and (ii) rigidity does not imply (rigidity constrains *within* a fibre, not
*which levels* a given `f` populates). The pairwise agreement bound `m_i+m_j ≤ n+k-1` caps the
*top* level but not the *count* of active levels. **Verdict: `O(d₀)` is the honest [THM]; `O(B)` is
[OPEN] and needs a genuinely new per-`f` input.**

### 1.4 Recomputed envelopes (`union_tightening.py`, witness `p≈2²⁰⁰`, `ε*=2⁻¹²⁸`, box `2²⁵⁶`)

Base-code list bits at the phase edge `γ*` (`B=8`, `C(8,4)=70`, `log₂=6.13`), per union model:

| ρ | `n` (audit) | **`exact`=O(d₀) [THM]** | `B` (aspirational) | `1` (condensate) |
|---|---|---|---|---|
| 1/2 | 47.13 | **43.09** | 9.13 | 6.13 |
| 1/4 | 48.13 | **44.16** | 9.13 | 6.13 |
| 1/8 | 49.13 | **45.18** | 9.13 | 6.13 |
| 1/16| 50.13 | **46.18** | 9.13 | 6.13 |

Interleaved (680 Lemma 2.10, `r·Λ^r`, m-independent) field-size budget at `γ*`, bits needed:

| ρ | r | `n` | **`exact`=O(d₀)** | `B` | `1` | box `2²⁵⁶`? |
|---|---|---|---|---|---|---|
| 1/2 | 3 | 271.0 | **258.9** | 157.0 | 148.0 | exact **over by 3**; B,1 **inside** |
| 1/4 | 4 | 322.5 | **306.6** | 166.5 | 154.5 | exact over; B,1 inside |
| 1/8 | 4 | 326.5 | **310.7** | 166.5 | 154.5 | exact over; B,1 inside |
| 1/16| 4 | 330.5 | **314.7** | 166.5 | 154.5 | exact over; B,1 inside |

**Restored interleaved δ\* inside the box** (smallest γ whose r-fold budget fits 256, floored at γ*):

| ρ | δ\*_int(`n`, old) | **δ\*_int(`exact`=O(d₀) [THM])** | δ\*_int(`B`, if provable) | Johnson |
|---|---|---|---|---|
| 1/2 | 0.3750 | **0.3884** | 0.4180 | 0.2929 |
| 1/4 | 0.5624 | **0.5624** | 0.6672 | 0.5000 |
| 1/8 | 0.6562 | **0.6562** | 0.7915 | 0.6464 |
| 1/16| 0.7031 | **0.7031** | 0.8531 | 0.7500 |

- **Base code (m_int=1):** every union model fits `2²⁰⁰` with room (≤48 bits ≪ 72 of ε\*-budget
  headroom); the O(d₀) tightening leaves the base past-Johnson δ\* = 0.418/0.667/0.792/0.853
  **unchanged** and nudges the box margin from 84.4 to **84.9** bits. No change to the headline base
  claim.
- **Interleaved:** the O(d₀) tightening is a **real but sub-threshold** gain. It improves the ρ=1/2
  in-box δ\* by **+0.013** (0.375→0.388, still past Johnson 0.293) and is **flat at ρ∈{1/4,1/8,1/16}**
  because the r-fold budget is a step function in `γ` (via `B(γ)`) and the 12–16-bit saving lands
  inside a step. It does **not** fit the `2²⁰⁰` witness past Johnson (259 > 200) nor reach the phase
  edge inside `2²⁵⁶` (259 > 256 at ρ=1/2). **Only `O(B)`/`O(1)` reach the phase edge** — and those
  are the open/refuted models. **The conservative factor `n` was NOT the whole story: `O(d₀)`
  narrows the box gap to 3 bits at ρ=1/2 but a phase-edge interleaved claim still needs the
  unproven level-sparsity.**

---

## 2. Item 2 — is `G_bf(0)=0` a theorem?

The census (`blockfree_census_B4.md` §2) measured `G_bf(0) = 0` identically (no block-free m-subset
`M ⊂ μ_n` with `E_w(M)=0`) at n=32, w∈{4,5}, every band prime. Three layers, three verdicts.

### 2.1 Char-0: `E_w(M)=0 ⟹ full-coset union` — **[THM]** (the converse the charge asked for)

`E_w(M)=0` ⟺ `p_1(M)=…=p_w(M)=0` (char 0, or `p>w`, via Newton). Over ℚ:

> **[THM char-0].** `M ⊂ μ_{2^v}`, `p_1=…=p_w=0` ⟹ `M` is a **union of full μ_{d₀}-cosets**,
> `d₀`= least 2-power `>w`. Hence `M` is **block-full**: **no block-free `M` has `E_w(M)=0` in char 0.**

*Proof (the norm-per-rung fold descent applied to the single set `1_M`).* Base case `p_1=0`:
Lam–Leung/Sivek for prime-power order — a vanishing sum of distinct `2^v`-th roots of unity is a
union of `μ_2`-cosets (antipodal pairs), so `M = -M`. Descent: write `M = M_+ ⊔ (-M_+)`; odd power
sums vanish automatically, and `p_{2j}(M) = 2·p_j(M′)`, `M′ = {ζ² : ζ∈M_+} ⊂ μ_{2^{v-1}}`,
`|M′|=m/2`. So `p_1=…=p_w=0` reduces to `p_1(M′)=…=p_{⌊w/2⌋}(M′)=0`. Iterate `r*=⌊log₂w⌋` folds
(the exact `audit` §1 rung step, `2` invertible); `M` becomes invariant under `μ_{2^{r*+1}} = μ_{d₀}`,
i.e. a union of full μ_{d₀}-cosets. ∎ This **is** the "z=0 char-0-forced to pure condensate"
statement (`gas_death_capacity_law.md` §8 gave the forward direction — full cosets ⟹ z=0; this is
the converse). It is the member/one-sided specialisation of the norm-per-rung classification (the
difference `f_D ∈ {-1,0,1}` replaced by the member `1_M ∈ {0,1}`, `‖1_M‖²=m`).

### 2.2 Mod-p worst case: `G_bf(0)=0` above a threshold — **[THM]**

Over 𝔽_p the char-0 base case fails (mod-p vanishing sums of roots of unity need not be coset
unions — this is the entire "gas"). The unconditional replacement is the **member heights bound**
(the one-sided form of `incomplete_splitting_delineation.md` §3, at `f=1`, `p≡1 mod n`):

Let `f_M(X)=Σ_{e∈M}X^e`, `R'_M = Res(f_M,(X^n-1)/(X-1)) = ∏_{j=1}^{n-1} p_j(M) ∈ ℤ`. Block-free ⟹
`R'_M ≠ 0`. `E_w(M)≡0 mod p` ⟹ `𝔭 | p_j(M)` for `j=1..w`; Frobenius-forcing at `f=1` keeps the
forced set `{1..w}`, so `v_p(R'_M) ≥ w`. Mahler/Parseval: `∏_{j≥1}|p_j|² ≤ (m(n-m)/(n-1))^{n-1}` gives
`|R'_M| ≤ m^{(n-1)/2}`. Combining `p^w ≤ |R'_M| ≤ m^{(n-1)/2}`:

> **[THM].** A block-free `M ⊂ μ_n` with `E_w(M)≡0 (mod p)` can exist **only if**
> `log₂p ≤ (n-1)log₂n / (2w) ≈ (log₂n)/(2γ)`. Equivalently, for
> **`log₂p > (n-1)log₂n/(2w)`, `G_bf(0)=0` unconditionally.**

This is `~½` the pair rigidity threshold (`(1/(2γ))(1+log₂K)`), consistent with the member being its
own accident (`gas_death_capacity_law.md` §5: one-sided reaches `(1/(2γ))(1+log₂2m)`). Note the
bound is **loose** vs what is observed (below) — it is a *sufficient* worst-case guarantee, not the
mechanism operating at small p.

### 2.3 Mod-p unconditional (small p): **REFUTED — it is capacity, not obstruction** [MEASURED]

The census's *small-p* emptiness is **not** unconditional. The key structural fact:

> **z=0 is dilation-fixed.** `E_w(cM) = (c e_1,…,c^w e_w)`, so `E_w(M)=0 ⟹ E_w(cM)=0` for all
> `c∈μ_n`, and `cM` is block-free ⟺ `M` is. **Block-free z=0 sets come in dilation orbits of size
> `n/|stab| ≈ n`.** Hence `G_bf(0) ∈ {0} ∪ {≥ orbit size}`, and it is 0 exactly when the **effective
> count** `A0/n_orbit = N_bf/(p^w·n_orbit)` is `< 1` — i.e. **z=0 orbit-gas sub-criticality**, the
> capacity law (`gas_death_capacity_law.md`) at the z=0 cell.

**Decisive test** (`z0_emptiness_probe.py n16`, exhaustive over all `2¹⁶` subsets, every prime
`≡1 mod 16` in `[17,257]`). n=16 maximises `A0` at `p_min=17` (`p³=4913`); at **w=3** the average
exceeds 1 while `G_bf(0)` stays 0 — because `A0/16 < 1`:

| cell (n=16, p=17) | `N_bf` | `A0 = N_bf/p^w` | `A0/orbit(16)` | **G_bf(0)** |
|---|---|---|---|---|
| m=6, w=3 | 7744 | 1.576 | 0.099 | **0** |
| m=7, w=3 | 10560 | 2.149 | 0.134 | **0** |
| m=8, w=3 | 10896 | 2.218 | 0.139 | **0** (6 z=0 sets exist — all block-**full**) |
| m=9, w=3 | 8320 | 1.694 | 0.106 | **0** |

The clean control: **w=2 and w=3 share the block-free notion** (`d₀=4`) and the primes, differing
only in `p^w` (289 vs 4913). At w=2 the average is super-critical and block-free z=0 sets **exist**:

| cell (n=16, p=17, d₀=4) | `A0` | `A0/orbit` | **G_bf(0)** |
|---|---|---|---|
| m=5..10, w=2 | 14.9 – 37.7 | 0.93 – 2.36 | **16, 32, 32, 48, 16, 16** (all multiples of the orbit size) |

The nonzero counts are exact multiples of ~16 — confirming the orbit-granularity reading. n=16
cannot reach w≥3 super-criticality (`p≥17 ⟹ A0/n < 1`), so the **super-critical w=3 test needs
larger n**: `z0_emptiness_probe.py` MITM at **n=64, m=8, w=3, p=193** (`A0 = N_bf/p^w ≈ 6.8·10⁷`,
`A0/64 ≈ 10⁶`, wildly super-critical) finds **336 block-free z=0 sets** in a single balanced MITM
split (e.g. `{0,1,6,20,32,33,38,52}`), all-strata z=0 = 456. **Block-free z=0 sets reappear by the
hundreds the moment the z=0 orbit-gas is super-critical.**

> **Verdict item 2.** `G_bf(0)=0` is **measured-only and fully explained by the capacity law**: it is
> the z=0 orbit-gas being sub-critical (`N_bf/(p^w·n) < 1`), which holds at n=32 w∈{4,5} every band
> prime (there `A0 ≪ 1`) and at n=16 w=3 (there `A0/16 ≈ 0.13`), and **fails** — block-free z=0 sets
> exist — the moment it is super-critical (n=64 w=3 p=193, 336 found). It is **NOT** a remarkable
> unconditional obstruction. The genuine theorems are the **char-0 converse** (§2.1) and the
> **worst-case threshold** `log₂p > (log₂n)/(2γ)` (§2.2); the small-p unconditional reading is
> disproven.

### 2.4 What blocks a stronger proof / what this corrects

- The char-0 [THM] does not survive to 𝔽_p because the Lam–Leung base case is char-0-only; the mod-p
  version is exactly the gas, and it is threshold-conditional (§2.2), not unconditional.
- The measured `G_bf(0)=0` is a **capacity coincidence** (sub-critical z=0 orbit-gas at the tested
  cells), sharpening `blockfree_census_B4.md` §2 (which reported it as an identity without the
  super-critical control) and consistent with the reconciliation in `SESSION_2026-07-21_directions.md`
  §3 (z=0 recursion "cannot bound the block-free residue"): correct, and now the reason is pinned —
  **z=0 block-free mass is not zero by structure, only by sub-criticality**, so a z=0-only reduction
  gains nothing on the block-free stratum in the super-critical regime.

---

## 3. Ledger

| # | claim | tag | scope |
|---|---|---|---|
| 1 | Level union is a disjoint partition; each codeword one agreement level | **[THM]** | elementary |
| 2 | `Λ_max(m′)=C(n/d₀(w′),·)` square-roots at each dyadic block boundary | **[THM]** | from audit per-level bound; rigid regime γ≥γ* |
| 3 | One-sided union `≤ (d₀-w₀)·C(B,⌊B/2⌋) = O(d₀)=O(n/B)`; exact = 43.1 bits vs 47.1 | **[THM/DERIV]** | first-block width ≤ d₀/2; `union_tightening.py` |
| 4 | `O(B)` refuted as counting bound (non-divisible levels lose only const factor); needs per-`f` level-sparsity | **[DERIV / OPEN]** | rigidity does not imply it |
| 5 | Interleaved ρ=1/2 in-box δ\* 0.375→**0.388**; box gap 271→259 bits; base δ\* unchanged | **[DERIV]** | Lemma 2.10, `2²⁰⁰`/`2²⁵⁶`; flat at ρ≤1/4 |
| 6 | Phase-edge interleaved still outside `2²⁵⁶` (259>256 at ρ=1/2); only `O(B)`/`O(1)` reach it | **[DERIV]** | — |
| 7 | char-0: `E_w(M)=0 ⟹ full μ_{d₀}-coset union` (block-full) | **[THM]** | fold descent + Lam–Leung/Sivek |
| 8 | mod-p worst case: `G_bf(0)=0` if `log₂p > (n-1)log₂n/(2w) ≈ (log₂n)/(2γ)` | **[THM]** | member heights bound, f=1; loose vs observed |
| 9 | z=0 dilation-fixed ⟹ block-free z=0 sets in orbits ~n; `G_bf(0)∈{0}∪{≥n}` | **[THM/MEASURED]** | orbit counts 16,32,48 confirm |
| 10 | `G_bf(0)=0` is z=0 orbit-gas sub-criticality (`N_bf/(p^w n)<1`), NOT a special obstruction | **[MEASURED]** | n=16 w=3 p=17 empty at A0=2.2; **n=64 w=3 p=193: 336 exist** |
| 11 | census `G_bf(0)=0` (n=32 w∈{4,5}) reproduced/explained; capacity, not identity | **[MEASURED]** | sharpens `blockfree_census_B4.md` §2 |

**Caveats.** Item 1 numerics are at the audited char-0 max-fibre `C(B,⌊B/2⌋)` and inherit its
`d₀|m` literal-equality caveat and the rigid-regime hypothesis `γ≥γ*`; Lemma 2.10 remains
literature-[THM] (not repo-Lean). Item 2 real-set checks are `n≤64`; the char-0 [THM] and the
threshold [THM] carry the algebra, the super-critical counterexample is the load-bearing measurement.
`w=2` (item 2's control) is the degenerate corner and is used only as a same-`d₀` contrast, not as
evidence for any threshold. No repo files modified; both scripts are new.
