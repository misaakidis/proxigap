# Route 1: the character-sum / additive attack on `J_3(μ_s)`

*2026-07-19. Executes Route 1 of `live_routes_B2.md` at its own stated priority
order: the priority table ranks **"character-sum / additive attack on `J_3(μ_s)`"**
as priority 1 and **"MM`_μ` with additive rewrite"** as 1b, on the grounds that
"MM incidence is hostile to subgroups (max `E_×`)". I followed that and did the
character-sum branch (checklist item 2). **Checklist item 1 — specialising MM
Lemma 3.1 to `μ_s` — was not attempted.***

**Outcome: an exact reduction that relocates the whole difficulty into a single
sharply-stated quantity, plus measurements saying that quantity does not behave
the way B2_assemble needs, in the range I can reach.**

---

## 1. The character expansion lands on the coset sums [THM, verified]

Detecting both conditions of `R_3 = #{(a,b) ∈ μ_s^6 : Σa_i = Σb_i, Σa_i² = Σb_i²}`
with additive characters:

    R_3 = (1/p²) Σ_{u,v ∈ 𝔽_p} |P(u,v)|^6,     P(u,v) = Σ_{a∈μ_s} e_p(ua + va²).

For `u ≠ 0` the group `μ_s` acts freely by `(u,v) ↦ (u/λ, v/λ²)`; the invariant is
`t = v/u²`, and orbits are indexed by `(t, class of u in 𝔽_p^×/μ_s)`. On an orbit,
`P(u_c, t u_c²) = Σ_{b ∈ C_c} e_p(b + tb²) = W_c(t)`. Hence **exactly**

> ### `R_3 = (1/p²) [ Σ_v |P(0,v)|^6 + s · M(3) ]`,  `M(3) := Σ_m Σ_t |W_m(t)|^6`

**Verified to machine precision** (rel. err. `≤ 2.2·10⁻¹⁵`) at 11 points
`(p,s)` against an independent `s³` collision count of `R_3`
(`experiments/route1_character_expansion.py`).

Two things follow.

- **Route 1 and the Layer 2 reformulation are the same object.** `M(3)` is
  precisely the `κ=3` case of the coset-sum moment measured in
  `experiments/layer2_coset_gain.py`. The `ξ`-orthogonality branch of Route 1
  does not escape the coset picture — it *is* the coset picture. This is a third
  independent arrival at `prove_B2_assemble.md` §3.1.
- **The Gaussian baseline reproduces the diagonal exactly.** With
  `M_base(3) = d·p·3!·s³`, one gets `(1/p²)·s·M_base(3) ≈ 6s³ = D_3`. So *"each
  coset sum is a complex Gaussian of variance `s`"* and *"`R_3 = D_3`"* are the
  same statement. That is a satisfying consistency check on both computations,
  and it is why the measured ratio `M(3)/M_base(3) ≈ 0.80–0.93` tracks
  `R_3/6s³`.

## 2. `R_3` is a characteristic-zero count plus an excess [THM]

`μ_s(ℂ) → μ_s(𝔽_p)` is a bijection whenever `s | p−1` (both cyclic of order `s`,
via reduction at a prime above `p` in `ℤ[ζ_s]`). Every characteristic-0 solution
therefore reduces to a solution mod `p`, injectively on 6-tuples. Hence:

> **(i)** `R_3(𝔽_p) ≥ R_3(ℂ)` for every `p ≡ 1 (mod s)`, so `R_3(ℂ) = min_p R_3(𝔽_p)`.
>
> **(ii)** Equality fails only when some *non*-solution `(a,b)` has
> `(Σa_i − Σb_i, Σa_i² − Σb_i²) ≠ (0,0)` in `ℤ[ζ_s]` but `≡ (0,0)` mod `𝔭`.
> Each such pair kills finitely many `p`, so for **fixed `s`**,
> `R_3(𝔽_p) = R_3(ℂ)` for all but finitely many `p`.

**(i) is confirmed empirically**: across ~250 measurements the excess was
**never negative**.

Define `excess(p,s) := R_3(𝔽_p) − R_3(ℂ)(s)`. Then B2_assemble at the prize point
splits cleanly into two independent questions:

| | statement | status |
|---|---|---|
| **(a)** | `R_3(ℂ)(s) = (1+o(1))·D_3(s)` — a pure roots-of-unity count | **[THM]** `route1a_char0_theorem.md`: exactly `D_3 + [3\|s](4s²−12s)` |
| **(b)** | `excess(p,s) = o(s³)` for `p ≈ s²` | **the whole difficulty** — see §4 |

`(a)` is a vanishing-sums-of-roots-of-unity problem, exactly the Conway–Jones /
Mann / **Lam–Leung** territory — and `refs/lam-leung_math-9511209.pdf` is already
in the repo, with `experiments/vanishing_sums_census.py` in the corpus. **This is
the tractable half and it appears to be genuinely tractable.**

`(b)` is a statement about primes `p ≈ s²` dividing differences of triple-sums of
`s`-th roots of unity. **This is a materially different target from "bound
`J_3(μ_s)`"** and is Route 1's actual product.

## 3. Correction made mid-stream

My first reading of the data called the excess **"sporadic"** — nonzero at only a
few `p` per `s`. **That was wrong, and it was an artifact of sampling primes far
above `s²`.** Checking `s = 72` against 18 primes near `s²` showed **17 of 18
exceptional**. Recording this because the erroneous reading, had it stood, would
have made §4's conclusion look far more favourable than it is.

## 4. Where the excess actually lives — and it is at the prize point

`experiments/route1_excess_regime.py`, fraction of exceptional primes by band,
with `max(excess)/s³` after the slash:

| `s` | `p ≈ 0.2s²` | **`p ≈ s²` (PRIZE)** | `p ≈ 4s²` | `p ≈ 20s²` |
|---|---|---|---|---|
| 16 | 0.17 / 0.352 | **0.11 / 0.141** | 0.00 / 0 | 0.00 / 0 |
| 24 | 0.28 / 0.250 | **0.00 / 0** | 0.00 / 0 | 0.00 / 0 |
| 32 | 0.50 / 0.606 | **0.44 / 0.141** | 0.06 / 0.070 | 0.00 / 0 |
| 40 | 0.61 / 0.203 | **0.28 / 0.090** | 0.17 / 0.045 | 0.00 / 0 |
| 48 | 0.50 / 0.391 | **0.39 / 0.031** | 0.06 / 0.031 | 0.00 / 0 |
| 56 | 0.72 / 0.241 | **0.33 / 0.080** | 0.17 / 0.080 | 0.11 / 0.046 |
| 72 | 0.94 / 0.257 | **0.44 / 0.125** | 0.00 / 0 | 0.00 / 0 |

Read across: **the excess dies out for `p ≫ s²`** (confirming §2(ii)) **and is
common exactly at `p ≈ s²`**, with the exceptional fraction *rising in `s`*
(`0.11 → ~0.4`). Read down the max column: **`excess = Θ(s³)` when nonzero**,
with no decay — the same order as `D_3 = 6s³` itself.

### The consequence, stated plainly

`N_3 = s^6/p² ≈ s²` at the prize point, so `D_3 + N_3 ≈ 6s³` and the excess is
**an order of magnitude larger than the annealed term**. At `s = 72`, `p = 5689`:
`excess = 46656` vs `N_3 ≈ 4305`.

The corpus's own metric `η = |R_3 − (D_3+N_3)|/(D_3+N_3)` along the prize
diagonal, `s = 8…72` (16 points):

    0.019 0.034 0.005 0.007 0.018 0.012 0.004 0.013
    0.007 0.003 0.016 0.008 0.005 0.008 0.002 0.028

> **`η` shows no decay.** It fluctuates in `[0.002, 0.034]` across a 9× range in
> `s`, and its largest values are driven by the excess (at `s=72`, the excess
> alone accounts for `0.021` of the total `0.028`).

## 5. Honest assessment

**What Route 1 delivered:**

1. an **exact** reduction (§1), verified to machine precision, unifying Route 1
   with the Layer 2 coset picture;
2. a **clean structural theorem** (§2) splitting `R_3` into a characteristic-0
   count and an excess, with the char-0 half looking tractable by existing
   roots-of-unity literature already in `refs/`;
3. a **sharp, new target** for the hard half: `excess(p,s) = o(s³)` at `p ≈ s²`.

**What it did not deliver, and must not be read as delivering:**

- **No evidence that B2_assemble is true.** `η` does not decay in the accessible
  range and the excess is `Θ(s³)`. This is *not* a refutation either — `s ≤ 72`
  is small, and `η` could decay slowly (e.g. `1/log s`) invisibly here. **The
  measurements are neutral-to-unfavourable, and I am not claiming more.**
- **No new exponent.** `live_routes_B2.md` checklist item 3 asks to record any
  `4−δ` with `δ > 1/9` as B2_MM⁺. **Nothing here produces one.**
- **Checklist item 1 (MM Lemma 3.1 specialised to `μ_s`) untouched.** Priority 1b,
  deliberately deferred per the note's own ordering.

**Regime check** (the pre-flight I owe every claim): the `η` and excess
measurements walk `p ≈ s²` with `s` as the varying parameter over 16 values — the
regime the prize actually asks about. The one place I *was* out of regime, §3,
is recorded as a correction rather than quietly fixed.

## 6. Recommended next step

**Attack §2(a) first — it is the tractable half and it is genuinely close.**
Proving `R_3(ℂ)(s) = (1+o(1))D_3(s)` is a self-contained vanishing-sums problem
with the tools already in `refs/` (Lam–Leung) and a census script already in the
corpus. It would convert half of B2_assemble from `[OPEN]` to `[THM]` and leave
a single, precisely-stated arithmetic obstruction:

> **Target E (the residue of B2_assemble).** For `p ≈ s²`, `s | p−1`,
> `#{(a,b) ∈ μ_s^6 : Σa_i ≡ Σb_i, Σa_i² ≡ Σb_i² (mod p)}` minus its
> characteristic-zero count is `o(s³)`.

That is a cleaner circulation ask than "prove Vinogradov for `μ_s`", and unlike
route C of `layer2_strategy.md` it is **not** circular: it is a statement about
reduction of cyclotomic integers, not about the exponential sums themselves.
