# The security-bits ledger: what the corpus is worth to a protocol designer

*2026-07-21. Converts the campaign's theorems and impossibilities into the unit cryptographic
practice uses. Companion to `THE_RESIDUE.md` (what is open), `SESSION_CLOSURES.md` (what closed),
`stark_playbook.md` (deployment guidance), `dictionary_m_w_delta_rho.md` (the translation).*

**Headline, before the tables:**

> **The conjectured-versus-proved gap in FRI is exactly a factor 2 in queries, at every rate,
> field, and domain size. The corpus does not move it. Our results are worth ZERO deployed
> security bits today.**
>
> **One result would be worth 27–50% of that gap if a single open hypothesis were discharged:
> the Delsarte LP, conditional on `ε = poly(n)`.** ⚠ **UPDATE 2026-07-21:** `ε = poly(n)` was
> subsequently proved **equivalent** to the residue, not weaker (`eps_polynomial_attack.md`).
> So the "highest-value sub-problem" framing is **withdrawn** — discharging `ε` is exactly as
> hard as (R) itself. The 27–50% figure stands as *what the LP would be worth if (R) held*, but
> it is not a cheaper target. §3.3.
>
> **Additive floor (new, from `audit_TR25-169.md` §8 Lemma 8.4):** independently of
> list-decoding, TR25-169's Ethstark-toy attack carries an unconditional *additive* soundness
> floor `1/(2n)` per query. This is list-decoding-independent and belongs in the query-count
> accounting; it does not change the factor-2 multiplicative gap but sets an absolute per-query
> error that no proximity argument removes.

---

## 1. The factor of 2

### 1.1 The model

FRI query-phase soundness error is `(1−δ)^s` for `s` queries. So

```
      bits per query   B(δ) = log₂(1/(1−δ))          queries for λ bits   s = ⌈λ/B(δ)⌉
```

This is the only place `δ` enters multiplicatively; commit-phase and proximity-gap terms are
additive and field-size-dominated (§1.4).

### 1.2 The identity **[DERIV — new to the corpus]**

```
      B_capacity / B_Johnson  =  log₂(1/ρ) / ( ½ log₂(1/ρ) )  =  2      for EVERY ρ.
```

because `1−δ_J = √ρ` and `1−δ_cap = ρ`. Therefore, independently of rate, field, and `n`:

- at fixed query count, deploying at capacity claims **exactly twice** the bits that are proved;
- at fixed security target, an unconditional deployment needs **exactly twice** the queries.

The corpus records the radius-window split (`dictionary_m_w_delta_rho.md:101–118`) and the
reserve law (`stark_playbook.md:106–112`) but **nowhere states this bit factor**. It is the
cleanest one-line summary of the open problem's cryptographic content.

### 1.3 The numbers

`γ = w/n = capacity − δ` is the gap to capacity (`dictionary_m_w_delta_rho.md:9–21`).
"LP" = the Delsarte-LP radius `δ = 1−ρ−1/8`, **conditional** (§3.3).

| `ρ` | `δ_J` (proved) | `δ_LP` (cond.) | `δ_cap` (conj.) | `B_J` | `B_LP` | `B_cap` | `s@128`: J / LP / cap |
|---|---|---|---|---|---|---|---|
| 1/2 | 0.2929 | 0.3750 | 0.5000 | 0.500 | 0.678 | 1.000 | **257 / 189 / 128** |
| 1/4 | 0.5000 | 0.6250 | 0.7500 | 1.000 | 1.415 | 2.000 | **128 / 91 / 64** |
| 1/8 | 0.6464 | 0.7500 | 0.8750 | 1.500 | 2.000 | 3.000 | **86 / 64 / 43** |
| 1/16 | 0.7500 | 0.8125 | 0.9375 | 2.000 | 2.415 | 4.000 | **64 / 54 / 32** |

Fraction of the factor-2 gap the conditional LP would close: **44% / 50% / 42% / 27%**.

⚠ Deployed query counts are **not recorded anywhere in the corpus** (the closest is the linter's
`budget_bits ∈ {100,128}`). The `s@128` column is what the model implies, not an observed
deployment.

### 1.4 Field-dependence: none *for this factor*, but plenty elsewhere

The factor 2 depends only on `ρ`. Field choice does not touch it. But field choice matters a lot
on other lines, and those must not be conflated:

- **Small-field extension-list pricing costs ~10 soundness bits** on BabyBear-class fields
  (Fenzi–Sanso; `stark_playbook.md:30–34`) — **an order of magnitude larger than anything our
  results could offer**, and it is an additive `L/|F|`-type term, not a `δ` shift.
- **The `2^{−128}·|F|` budget needs `q > 2^128`**; reference `q ≈ 2^192` gives budget `Λ < 2^64`
  (`proximity_prize_report.md:7`).
- **M31 / circle STARK has `v₂(p−1) = 1`** — no smooth multiplicative domain at all. Every
  multiplicative-domain number in this note is **inapplicable** there
  (`stark_playbook.md:57–59`). Do not carry these rows into a circle-STARK security argument.
- **KKH's *arithmetic* lemma needs `p > s^{s/2}`**, which excludes every deployed STARK prime at
  operative scales (`s ≲ 15` BabyBear, `s ≲ 24` Goldilocks; `field_requirements.md:22`). Its
  *list-size* form (Remark 5) is unconditional for every prime — §4.

---

## 2. Where `δ` may be set

| radius | value | status |
|---|---|---|
| unique decoding | `(1−ρ)/2` | **[THM]** unconditional |
| **Johnson** | `1 − √ρ` | **[THM]** BCIKS/BCHKS — *the proved FRI radius today*; `O(n)` exceptions |
| Delsarte LP | `1 − ρ − 1/8` | **[CONDITIONAL on `ε = poly(n)`, OPEN]** |
| **capacity** | `1 − ρ` | **[DISPROVED at the boundary]** — §4 |
| KKH refuted zone | `δ > 1 − ρ − Θ(1/log n)` | **[THM]** proximity gaps **fail** here |

---

## 3. What each result is worth

| result | status | why it does / doesn't move a deployed parameter | **bits** |
|---|---|---|---|
| Johnson-constant "sharpening" | **[THM]** but **not new** | §3.1 — Lean already proves this numerator | **0** |
| `Λ₀ = 2^{Θ(1/γ)} = O(1)` at constant gap | **[THM]** (not Lean) | bounds only the **condensate**; `Λ_max = Λ₀ + gas`, gas is the open summand | **0** |
| Delsarte LP `Λ_max ≤ 2n−2` at `γ ≈ 1/8` | **[CONDITIONAL, `ε` OPEN]** | §3.3 — **the one result with real latent value** | **0 today; 27–50% of the gap if discharged** |
| `m = 4` closed, `Λ_max = O(n²)` | **[THM]** | `m=4` is density `m/n → 0`; deployments live at `m = ρn`. Corpus itself: "for any FIXED `m` the problem is already closed trivially" | **0** |
| Monotonicity `Λ_max(m,w+1) ≤ Λ_max(m,w)` | **[THM]** | §3.4 — structurally important, cryptographically inert | **0** |

**Total deployed value today: 0 bits.**

### 3.1 The Johnson sharpening is worth zero — and it was never a sharpening

`THE_RESIDUE.md:22` states that "our Plotkin re-derivation sharpens the constant to
`(1−δ−ρ)/((1−δ)²−ρ)`" against a corpus/Lean bound `(1−δ)/((1−δ)²−ρ)`. **The comparison is against
the wrong Lean lemma.** `rem_extreme_value.md:1198–1200` flags exactly this risk ("I take the
corpus bound's numerator `(1−δ)` on the coordinator's statement — I have not read the Lean
source"). Reading it:

- `Proxigap/Bracket.lean:87` `johnson_RS_listBound` has numerator `δmin − δ = 1 − δ − (k−1)/n`
  — **identically the Plotkin numerator**, up to `(k−1)/n` vs `k/n`.
- The `(1−δ)` numerator appears only in `Proxigap/ParameterCard.lean:59`, which **deliberately
  weakens** it to obtain the clean rate `ρ = k/n`.

So the Plotkin argument re-derives what Lean already has. It also does **not** move the radius —
explicitly withdrawn at `rem_extreme_value.md:1112–1115, 1161`.

Even granting it were new: `L` enters soundness as `L/|F|` (`ethereum_fri_pcs.md:25`) or `L²/|F|`
(`DIRECTION.md:44–46`), i.e. **logarithmically in bits**. The ratio `1 − ρ/(1−δ)` is worth
**0.58–0.78 bits** (≈1.6 in the `L²` regime), once, against a 128-bit budget. And the corpus has
already measured that such terms are irrelevant to `δ`: `dictionary_m_w_delta_rho.md:185–189`
finds that restoring `(ext, budget) = (1,0),(4,100),(5,128)` **moves `δ_floor` by `≤ 10⁻⁶`**,
because they are `O(100)` bits against a binomial term of `~n·H₂ ≈ 10⁶` bits.

> **⚠ Corpus correction.** `THE_RESIDUE.md:22`'s "sharpens the constant" should read
> "re-derives, by a different route, the constant already proved in `Bracket.lean`."

### 3.2 `Λ₀ = O(1)`: bounding one summand of an open sum

`lambda0_growth.md:122–124` proves `Λ₀^max ≤ 2^{H(ρ)/γ₀} = O(1)` at constant gap. That note says
plainly at `:126`: "**Only the gas (mod-`p` excess) remains open there.**" A bound on `Λ₀`
constrains `Λ_max = Λ₀ + gas` not at all while `gas` is unbounded. **0 bits** — not a criticism of
the result, just the correct reading of what it is.

### 3.3 The Delsarte LP: the one line with real latent value

`delsarte_lp.md:11–16` gives `Λ_max ≤ 2n−2` exactly for `n = 16…512` at `γ ≈ 1/8`, and `:373`:
"the LP buys exactly one octave in `γ`: from `γ > 1/4` (Johnson) to `γ ≳ 1/8`." Since
`γ = capacity − δ`, that is `δ = 1−ρ−1/8`, which sits **inside the open window** for every
deployed rate (`γ_J = √ρ−ρ ≈ 0.19–0.25`). If unconditional it would give the `δ_LP` column of
§1.3: **44%/50%/42%/27% of the factor-2 gap — 26–30% fewer queries and proportionally smaller
proofs.** That is the only quantified deployable gain in the corpus.

**But the condition is not close to discharged:**

- The hypothesis is `ε = poly(n)`, `ε` = per-codeword count of sporadic pairs at off-`d₀`
  distance. Measured `O(1)` throughout (`0 … 7.71`) — but ⚠ `delsarte_lp.md:333–339` **corrects**
  an earlier "`ε = 0`" reading: it is *not* identically zero.
- ⚠ **It cannot bootstrap.** `delsarte_lp.md:349–355`: trivially `ε ≤ Λ_max − 1`, so substituting
  gives `Λ_max ≤ (2n−2)(1+0.47(Λ_max−1))`, **vacuous**. An *independent* argument is required,
  and the note declines to guess at one.
- ⚠ **It cannot be improved by refinement.** By monotonicity (§3.4) a bound at `γ = 1/8` carries
  **zero** information about `γ = 1/16`; the LP route is reported to stop at `r ≥ 3`
  (`delsarte_lp.md:359–366`).

> **⚠ RETRACTED 2026-07-21 — this recommendation was wrong.** It read: "`ε = poly(n)` is the
> highest-value open sub-problem in the corpus: strictly weaker than the residue … Prioritise it."
> **`ε = poly(n)` is not weaker — it is logically equivalent to the residue**
> (`eps_polynomial_attack.md` §3): `(⇐)` `ε ≤ Λ_max − 1` unconditionally, `(⇒)` the LP. Both
> directions hold. I had repeated `THE_RESIDUE.md:132`'s "weaker" tag without checking it.
>
> The arithmetic above (`δ_LP`, the 27–50% figures) stands **conditionally** and is unchanged.
> What does not stand is that the condition is cheaper to discharge than the residue. Corrected
> row: *worth 0 bits today; would be worth 27–50% of the gap, but only at the price of proving
> the residue itself, which the LP does not reduce.*
>
> **Consequence for this ledger's headline: there is no known sub-problem strictly weaker than
> the residue with a demonstrated deployed payoff.** Every remaining route costs the full residue.
> (Separately, the banked `ε = O(1)` was found to be a `p_min` artefact — at `p_min(16)=17`,
> `ε = 28.4` against a banked ceiling of `7.71`.)

### 3.4 Monotonicity: structurally important, cryptographically inert

`[THM 5]`, `sidon_Bm_propagation.md:202–209`, one line via `E_w = π ∘ E_{w+1}`. Its value is that
**the window collapses to a single threshold**: proving (R) at `γ₀ = c/log₂ n` proves it
everywhere above. But it transfers bounds only *upward* in `γ` (away from capacity), and we have
no bound at small `γ` to transfer. It is why the Sidon route closed, and why the LP result is
known to be the *weakest* point of the window — both real, neither worth a bit.

---

## 4. What "counting-generic" means for practice — and what it does NOT license

`SESSION_CLOSURES.md` §4 records the convergent diagnosis: every route fails because **the object
matches its own random model** — the Sidon bound is non-trivial exactly at the counting threshold;
the fold's lift multiplicity equals its counting prediction to a percent; `N_sp` at `m=4` is
Poisson in the density parameter to four decades (`Nsp_prime_dependence.md` §5.3: `sd(z)=0.961`,
zero excursions past `|z|=2` in 73 exhaustive pairs); the generic fibre stratum is sub-Poisson,
Fano `≤ 1.33` (§11.2).

### 4.1 The temptation, and why it is wrong

It is tempting to conclude "the capacity conjecture is very likely true, and that is why we cannot
prove it." **That conclusion is false as stated, and the corpus is emphatic about it.**

> **The up-to-capacity conjectures are DISPROVED for smooth prime-field domains.**
> Crites–Stewart [2025/2046], Krachun–Kazanin–Haböck [2026/782], Diamond–Gruen [2025/2010]
> falsify up-to-capacity CA/MCA for RS. `ethereum_fri_pcs.md:45`: "Crites–Stewart: nearly all
> EthProofs zkVMs assumed those conjectures." KKH Remark 5 gives `Λ ≥ C(s,r−1) ≈ 2^{s·h₂(ρ)}`
> **unconditionally, for every prime and every smooth domain**, at radius `1−ρ−Θ(1/s)`
> (`proximity_prize_report.md:23`).

Our own machinery reproduces it from the inside: `Λ₀ = 2^{(H(ρ)/2)(1/η)}`
(`lambda0_growth.md:110`) — **the characteristic-zero part alone saturates KKH.** The condensate,
which we have completely classified, is already enough to break capacity. There is no room for a
favourable surprise.

### 4.2 The honest three-way split

```
   PROVED sound        :  δ ≤ 1 − √ρ                        (Johnson, unconditional)
   OPEN, evidence-for  :  1 − √ρ < δ ≤ 1 − ρ − c,   c a CONSTANT
   PROVED UNSOUND      :  δ > 1 − ρ − Θ(1/log n)
```

The counting-genericity evidence supports the **middle** band only. It says nothing in favour of
the top band, which is refuted.

**How close is the refuted zone to deployment?** From the corpus's quantized-ceiling table
(`proximity_prize_report.md:25–34`):

| `ρ` | capacity | unconditional ceiling | margin | as % of capacity |
|---|---|---|---|---|
| 1/2 | 0.50000 | 0.49219 | 0.00781 | **1.56%** |
| 1/4 | 0.75000 | 0.74219 | 0.00781 | 1.04% |
| 1/8 | 0.87500 | 0.86719 | 0.00781 | 0.89% |
| 1/16 | 0.93750 | 0.93359 | 0.00391 | 0.42% |

**A deployment that sets `δ = 1−ρ` is inside a provably-broken zone by 0.4–1.6%.** That is a
narrow but *proved* margin, not a modelling doubt.

### 4.3 Recommendation

> Deployments targeting the capacity conjecture must carry an explicit constant margin below
> `1−ρ`, sized **independently of `n`** — a `Θ(1/log n)`-scale margin is exactly the refuted
> scale. The corpus's advisory `δ* ≈ 1−ρ−0.68/log₂ n` (`stark_playbook.md:138–139`) is the
> calibrated form, and is explicitly advisory.
>
> Follow the labelling discipline already recommended at `stark_playbook.md:114–117` (RISC Zero's
> explicit conjectured/proven modes; the linter's GREEN/AMBER/RED). Our contribution to that
> discipline is §1.2: **the price of the conjectured mode is exactly 2× in queries** — quote that
> number rather than leaving the assumption unpriced.

---

## 5. The condensate as a certificate: assessed and closed

`Λ₀` is not merely bounded but **enumerable** (the `μ_{d₀}`-coset exchanges, classified and
Lean-verified). Does the "condensate soundness monitor" survive the cost model?

**Cost is not the obstacle.** `Λ₀ ≤ 2^{H(ρ)/γ}`, so at `γ = c/log₂ n` — the whole open window down
to the KKH boundary — `2^{1/γ} = n^{1/c}`, i.e. **polynomial**: `n` at `γ=1/log₂ n`, `√n` at
`γ=2/log₂ n`, and 256 at the LP's `γ=1/8`. Enumeration is genuinely cheap where it would matter.

**It nonetheless buys nothing**, for a reason unrelated to cost:

```
      Λ_max  =    Λ₀    +   gas
                  ↑          ↑
       what the monitor certifies   what is actually open
```

A verifier that certifies an instance condensate-free has certified **exactly the component that
was never the problem** — `Λ₀` is already proved `O(1)` at constant gap. The gas is invisible to
the enumeration by construction: the enumeration is a characteristic-zero classification, and the
gas has *no characteristic-zero antecedent* (`THE_ROOT.md` §1, the rank-`φ(n)` → rank-1 collapse).

And the regime where it would suffice (large gap, where `gas = 0` in every measured case) is
exactly the regime where Johnson already proves soundness unconditionally — the same "cheap only
where unnecessary" pattern.

> **Verdict: not a protocol primitive. Recommend recording the idea as closed.** Its one honest
> use is diagnostic — deciding whether a *specific* suspected collision is char-0 — which is a
> debugging tool, not a soundness argument.

---

## 6. Corrections to the corpus surfaced by this ledger

1. **`THE_RESIDUE.md:22`** — "our Plotkin re-derivation **sharpens** the constant" is wrong;
   `Bracket.lean:87` already proves that numerator. Should read "re-derives by a different route".
   (`rem_extreme_value.md:1198–1200` flagged the risk explicitly; the check had not been done.)
2. **`rem_extreme_value.md:873`** — superseded `O(n^{7/4})` text still live; corrected to `O(n²)`.
3. **Naming** — KKH is **Krachun–Kazanin–Haböck** [2026/782]; Kambiré (arXiv 2604.09724) is the
   quantitative companion.
4. **Lean coverage is narrower than the prose suggests.** Of the five results audited, **only** the
   Johnson list bound is Lean-verified. `Λ₀ = O(1)`, the Delsarte LP, the `m=4` closure, and
   monotonicity are all unverified. Worth stating wherever "[Lean]" appears near them.

---

## 7. Ledger of every claim in this note

| claim | tag | conditionality |
|---|---|---|
| `B(δ) = log₂(1/(1−δ))`, `s = λ/B` | [DERIV] | standard FRI query accounting |
| Johnson radius `1−√ρ` proved for FRI | **[THM]** | BCIKS/BCHKS; `O(n)` exceptions |
| conjectured/proved gap `= 2` exactly, all `ρ` | **[DERIV]** | none — new to the corpus |
| gap is field- and `n`-independent | [DERIV] | none |
| `δ > 1−ρ−Θ(1/log n)` **unsound** | **[THM]** | KKH Remark 5, unconditional for every prime |
| KKH *arithmetic* lemma needs `p > s^{s/2}` | **[THM]** | excludes deployed primes; Remark 5 does not |
| deployed `δ=1−ρ` is 0.4–1.6% inside the broken zone | [DERIV] | from the corpus's quantized ceiling |
| Johnson sharpening worth 0 bits | [DERIV] | **and it is not new** — `Bracket.lean:87` |
| `Λ₀=O(1)` worth 0 bits | [DERIV] | none — bounds one summand of an open sum |
| Delsarte LP worth 0 today | [DERIV] | **conditional on `ε=poly(n)`, OPEN, cannot self-bootstrap** |
| Delsarte LP worth 27–50% of the gap if discharged | [DERIV] | conditional as above |
| `m=4` closure worth 0 bits | [DERIV] | none — wrong density regime |
| monotonicity worth 0 bits | [DERIV] | none |
| condensate enumeration poly(n) in the open window | [DERIV] | none |
| condensate monitor certifies the wrong component | [DERIV] | none |
| capacity conjecture **disproved** at the boundary | **[THM]** | not "likely true" — refuted |
| middle band `1−√ρ < δ ≤ 1−ρ−c` open, evidence-for | [MEASURED] | inference, not proof |
| deployed query counts | **[NOT IN CORPUS]** | `s@128` column is model-implied, not observed |
