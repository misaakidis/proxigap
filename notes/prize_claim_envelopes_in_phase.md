# Claim-ready prize envelopes for in-phase codes — the two proved sides and the residual

*2026-07-22. Delineation of what the campaign has actually resolved for the Proximity Prize
grand challenges (ePrint 2026/680) on **in-phase** prize-box codes, at the audit's witness
family. Consolidates `audit_norm_per_rung_PROMOTED.md` §4 (bound side, [THM]),
`dictionary_m_w_delta_rho.md` / `core_object.md` (the fibre↔list dictionary),
`Proxigap/Interleaving.lean` + `Proxigap/ParameterCard.lean` + 680 Lemma 2.10 (interleaving
transfer), `lambda0_growth.md` + `Proxigap/Cartography.lean` + `crites_stewart.md` (attack side).
Arithmetic: `experiments/prize_claim_envelopes.py` (new, this session). Every link tagged.*

**Witness code family** (audit §4): `p ≈ 2^199.9`, `p ≡ 1 (mod 2^41)`, `n = 2^41`, four rates
`ρ ∈ {1/2,1/4,1/8,1/16}` at `n ∈ {2^41,2^42,2^43,2^44}`. Box: smooth `L`, `k ≤ 2^40`, `|F| < 2^256`,
`ε* = 2^{-128}`. Gap-to-capacity coordinate `γ = (1−ρ) − δ = w/n`, `w = m_agr − k`.

> **⚠ Two `m`'s.** In the corpus `m` = agreement size `|M|`; in the *challenge* `m` = the
> interleaving degree of `C^{≡m}`. Here: `m_agr` = agreement, `m_int` = interleaving. The whole
> bound-side subtlety below is that these are transferred by *different* theorems.

---

## 0. Headline envelopes (per rate, witness `p ≈ 2^200`, `ε* = 2^{-128}`)

| ρ | Johnson δ_J | **BOUND** proved-safe δ* (base, m_int=1) | **ATTACK** proved-fail δ (sharpest) | **RESIDUAL** open δ | residual in γ |
|---|---|---|---|---|---|
| 1/2 | 0.2929 | **0.4180** (γ*=0.0820) | **0.4923** (cond.) / 0.4950 (C–S) | (0.418, 0.492–0.495) | (0.005–0.008, 0.082) |
| 1/4 | 0.5000 | **0.6672** (γ*=0.0828) | 0.7459 (C–S) | (0.667, 0.746) | (0.004, 0.083) |
| 1/8 | 0.6464 | **0.7915** (γ*=0.0835) | 0.8722 (C–S) | (0.792, 0.872) | (0.003, 0.084) |
| 1/16| 0.7500 | **0.8531** (γ*=0.0844) | 0.9358 (C–S) | (0.853, 0.936) | (0.002, 0.084) |

The bound side is a genuine **past-Johnson** statement (δ* > δ_J at every rate) for the **base
code**. For the challenge's actual `C^{≡m_int}` object the bound side is weaker — see §3.

---

## 1. BOUND SIDE — largest proved δ* (base code)

Chain: **norm-per-rung [THM]** (`audit_norm_per_rung_PROMOTED.md`) → **monotonicity in `w`** [THM]
→ **two dictionary links** (verified below) → **ε*-budget line**.

- **Core [THM audited].** For `γ ≥ γ*` (phase threshold `log₂p > (1/2γ)(1+log₂K)`, exact-rung
  engine), every fibre of `E_w` on the block-free stratum is a single coset-exchange class of size
  `≤ C(B,⌊B/2⌋)`, `B = n/d₀`, uniform in `m_agr` and `z`. So `Λ_max = ` char-0 value `= O(1)` at
  fixed `γ`. `γ*` per rate: **0.0820 / 0.0828 / 0.0835 / 0.0844** (audit §4 table).
- **ε*-budget line [DERIV].** `|Λ(C,δ)| ≤ ε*|F| = 2^{-128}p` needs
  `log₂p ≥ 128 + log₂(n·C(B,⌊B/2⌋))`. At the phase edge `γ*`, `B = 8`, `C(8,4)=70`:
  need **175.1 / 176.1 / 177.1 / 178.1 bits** — fits the `2^200` witness with **24.9 / 23.9 / 22.9 /
  21.9 bits** to spare (and 80.9…77.9 bits to the `2^256` box ceiling; the audit's 84.4…81.4 were
  the *mid-strip* figures).
- **Proved δ\* (base) = 1 − ρ − γ\* = 0.418 / 0.667 / 0.792 / 0.853.** vs Johnson 0.293 / 0.500 /
  0.646 / 0.750 — past-Johnson at every rate.

### 1a. Link (a): fibre ↔ list dictionary — **VERIFIED**, one conservative factor flagged
- `w = m_agr − k` [core_object.md rung 1, "exact, elementary"; `dictionary_m_w_delta_rho.md`
  D1 confirmed 10/10]. `δ = 1 − m_agr/n` — matches 680 Def 2.3/2.8: `g` is δ-close iff agreement
  `|S| ≥ (1−δ)n`, i.e. `m_agr = (1−δ)n`. **Agrees.** [VERIFIED at source, 680.txt L131–133]
- **One-sided.** 680's δ-ball is one-sided (agreement ≥ threshold). The list `Λ(C,δ,f)` unions over
  *all* agreement levels `m' ≥ (1−δ)n`, so
  `|Λ(C,δ)| ≤ Σ_{m'≥(1−δ)n} Λ_max(m') ≤ n·max_{m'} C(B,⌊B/2⌋) = n·C(B(w),⌊B/2⌋)` — the boundary
  term dominates by monotonicity (`Λ_max` decreasing in `w`, and `w' ≥ w`). The **factor `n`**
  (agreement-level sum) is the audit's `n·C(B,⌊B/2⌋)`; it is **conservative** — a geometric-decay
  union bound would replace `n` by `O(d₀)` or better. Tightening it is the **highest-value open
  refinement** (it is what forces the interleaved budget over the box in §3). [DERIV; factor-`n`
  conservative, sharper union OPEN]
- **z ranges over all syndromes.** `Λ_max = max_z |E_w^{-1}(z)|` = worst received word =
  680's `Λ(C,δ) := max_f |Λ(C,δ,f)|`. **Agrees.** [VERIFIED at source, 680.txt Def 2.8]

> **Verdict (a): VERIFIED.** `w = m−k`, `δ = 1−m/n`, one-sided, worst-case-`f = max_z` all match
> the 680 definitions. The only slack is the conservative agreement-level factor `n`.

### 1b. Link (b): interleaving transfer to `C^{≡m_int}` — the audit's [RECALLED] item, **SETTLED**
Three transfers exist; the audit did not distinguish them.

| transfer | statement | validity | tag |
|---|---|---|---|
| elementary `L^m` | `Λ(C^{≡m},δ) ≤ Λ(C,δ)^m` | all δ | **[THM Lean]** `Interleaving.lean::interleave_listBound` |
| same-Johnson-constant | `Λ(C^{≡m},δ) ≤ (1−δ)/((1−δ)²−ρ)`, m-indep | **δ < δ_J only** | **[THM Lean]** `ParameterCard.lean::listChallenge_holds_interleaved` |
| covering (Lemma 2.10) | `Λ(C^{≡m},δ) ≤ r·Λ(C,δ)^r`, `r=⌈log₂(δmin/η)⌉`, **m-indep** | **all δ < δmin = capacity** | **[THM ext]** GGR11 via 680 Lemma 2.10 — *not* in repo Lean |

- **Past Johnson** (where the in-phase strip lives): the same-Johnson-constant result **does not
  apply** (it needs `δ < δ_J`). **Lemma 2.10 does** (`δ < δmin ≈ 1−ρ`), with exponent
  `r = ⌈log₂((1−ρ)/γ)⌉`, **independent of `m_int`**. Both Lean docstrings flag Lemma 2.10 as the
  harder open formalization (680 §7); it is a literature theorem, tag **[THM external, not
  repo-Lean]**.
- **Does in-phase `Λ_max = O(1)` survive interleaving? YES, m-independently** — via Lemma 2.10,
  `Λ(C^{≡m_int},δ) ≤ r·Λ_max^r = O(1)` for constant `γ` (`r = O(1)`). It survives the crude `L^m`
  too but that costs a factor `m_int` in the budget; Lemma 2.10 removes the `m_int`-dependence at
  the price of the **fixed** exponent `r`.
- **The cost is real.** The budget becomes `log₂p ≥ 128 + log₂r + r·log₂(n·C(B,⌊B/2⌋))`. At the
  phase edge `γ*` (`r=3` at ρ=1/2) this is **271 bits** — over the `2^200` witness *and* over the
  `2^256` box. So the audit's 81–84-bit margins are **base-code (m_int=1)** margins; the interleaved
  object is materially tighter (§3).

> **Verdict (b): SETTLED.** Elementary `L^m` [THM Lean] and Lemma 2.10 m-independent covering [THM
> ext] both hold past Johnson; in-phase `O(1)` survives m-independently; the `r`-fold budget cost is
> the price and it moves the concrete envelope off the phase edge.

---

## 2. ATTACK SIDE — smallest proved-failing δ

The challenge needs `ε > ε*` proved for **all** `δ > δ*`. Inventory at the witness (`p≈2^200`,
`n=2^41`):

- **Pigeonhole / average (cleanest, unconditional at scale) [DERIV].** `Λ_max ≥ A = C(n,m)/p^w`.
  `A > 2^{-128}p` (the `n·H` term swamps the 128-bit offset) at the fixed point
  `γ_sat = H(ρ+γ_sat)/log₂p` = **0.00500 / 0.00409 / 0.00276 / 0.00172**, i.e. `δ_LDC = 1 − H_p(ρ)`
  = **0.4950 / 0.7459 / 0.8722 / 0.9358**. This is exactly the **Crites–Stewart** list-decoding-
  capacity boundary (`crites_stewart.md`, `H_q(ρ)−ρ = H(ρ)/log₂q`, [VERIFIED at source]).
- **Condensate `Λ_0` blowup (sharper) [THM small-n + DERIV at scale].** `Λ_0^max = C(B,⌊B/2⌋)`,
  `B = n/d₀`, crosses `2^{-128}p = 2^{72}` when `B ≳ 78` (`log₂C(B,⌊B/2⌋) ≳ 72`), i.e.
  `w ≲ 2^{34}` ⇒ **`γ ≲ 0.0077`** (`δ ≳ 0.4923`) at ρ=1/2. Reaches a *larger* γ than the average,
  because the image is sparse (average ≪ 1 there while the max fibre is `2^{124}`). Realized as an
  actual decoding list by the antipodal coset-exchange construction — **Lean-certified at small `n`**
  (`Cartography.lean`, `KKH.lean::kkh_list_lower_bound_antipodal`, tower over `𝔽₁₉₃`, `s ≤ 32`);
  at `p≈2^200`, `n=2^41` it is [DERIV] (same construction, `p ≡ 1 mod 2^41` exists, not
  `native_decide`-instantiated at scale).
- **KKH.** Bites at `γ = Θ(1/log n) = c/41`; the condensate there is `n^{H(ρ)/(κc)}`, over budget
  for `c ≲ 0.28`–`0.57` ⇒ `γ ≲ 0.007`–`0.014` — the same scale as the condensate crossing. The
  KKH `2^{Ω(1/η)}` headline counts *scalars*, not codewords (`kkh_functional_check.md`); the
  codeword lower bound at this scale is exactly `Λ_0`.
- **Cartography certificate.** Certifies the envelope *shape* `δ* ≤ capacity − Θ(1/log|F|)`; the
  concrete rungs are `𝔽₁₉₃`, small `s`. **Does not directly apply at `p≈2^200`** without a scale
  instantiation. [THM Lean small-n]
- **Diamond–Gruen.** Disproof at `γ = o(n^{−1/2}) = o(2^{−20.5})` — far below `γ_sat`; not binding
  here. [external]

> **Smallest proved-failing δ (witness):** `δ_attack = 0.492` (condensate, [THM small-n + DERIV]) or,
> conservatively-at-scale, `δ_LDC = 0.495` (pigeonhole/Crites–Stewart, [DERIV], unconditional).
> Per rate `δ_LDC = 0.4950 / 0.7459 / 0.8722 / 0.9358`.

---

## 3. THE RESIDUAL

### 3a. Base code (`m_int = 1`), witness `p ≈ 2^200`
Open interval between proved-safe `δ*` (§1) and proved-fail `δ` (§2), using the conservative
Crites–Stewart attack:

| ρ | **γ open** | **δ open** | width (δ) |
|---|---|---|---|
| 1/2 | (0.0050, 0.0820) | (0.4180, 0.4950) | 0.077 |
| 1/4 | (0.0041, 0.0828) | (0.6672, 0.7459) | 0.079 |
| 1/8 | (0.0028, 0.0835) | (0.7915, 0.8722) | 0.081 |
| 1/16| (0.0017, 0.0844) | (0.8531, 0.9358) | 0.083 |

The sharper condensate attack narrows the upper δ-end to ≈0.492 (ρ=1/2), width ≈ 0.074. **This
open γ-interval `(γ_sat, γ*)` is what remains of the grand LIST challenge for in-phase base codes.**
Its two edges are pinned by the two proven halves of the same object: the char-0 classification
(safe, `γ ≥ γ*`) and the char-0 max-fibre lower bound (broken, `γ ≲ γ_sat`). Closing it is the
programme question (one factor `log n` in the exponent of `p`; `exponent_race.md`).

### 3b. Interleaved `C^{≡m_int}` (the challenge's actual object), inside the box `|F| < 2^256`
Via Lemma 2.10 (m-independent, `r`-fold). Proved-safe δ* = `max(δ_J, 1−ρ−γ_int)` where `γ_int` is
the smallest gap whose `r`-fold budget fits `2^256`:

| ρ | γ_int@256 | δ* (Lemma 2.10) | δ_J | **δ* interleaved** | past-J gain |
|---|---|---|---|---|---|
| 1/2 | 0.125 | 0.375 | 0.293 | **0.375** | +0.082 |
| 1/4 | 0.188 | 0.562 | 0.500 | **0.562** | +0.062 |
| 1/8 | 0.219 | 0.656 | 0.646 | **0.656** | +0.010 |
| 1/16| 0.234 | 0.703 | 0.750 | **0.750** | **0 (none)** |

- At the fixed `p≈2^200` witness the interleaved challenge does **not** reach past Johnson at all
  (needs ≥ 271 bits at ρ=1/2); the past-Johnson interleaved content appears only in the larger box
  up to `2^256`, and **only for ρ ∈ {1/2,1/4,1/8}** — at **ρ=1/16 the `r`-fold cost erases the
  entire past-Johnson gain**, and the binding proved-safe edge is `δ_J` (below Johnson, via the
  ParameterCard same-Johnson-constant [THM Lean]).
- Certifying the interleaved challenge down to the phase edge `γ*` would need `log₂p ≥` **271 / 322 /
  326 / 330 bits** — outside the `2^256` box at every rate. **Removing the conservative factor-`n`
  of link (a) is what would bring it back inside** (the "tight" variant fits the box down to
  `γ ≈ 0.031`, δ* ≈ 0.418, at every rate). That union-bound tightening is [OPEN].

### 3c. MCA challenge
- **Equivalence at ε\*.** `ε* = 2^{-128} ≪ 1/k` (`k ≤ 2^40`), so Crites–Stewart Thm 2
  (`CA(ε<1/k) ⇒ list-decoding`) applies: **MCA ⇒ CA ⇒ LIST**. With `LIST ⇒ MCA` (loosely,
  `Proxigap/ListToMCA.lean`; via BCIKS Thm 1.9), the two are **essentially equivalent at small
  error** (HANDOFF Corrections 20/21). [THM ext + THM Lean, loosely]
- **Interleaving is FREE for MCA.** 680 **Thm 4.7 [Jo26]**: `ε_mca(C^{≡t},δ) = ε_mca(C,δ)` exactly
  — no `r`-fold cost. So the MCA interleaved envelope reaches the **base-code** δ* ≈ **0.418**
  (ρ=1/2), *better* than the LIST interleaved 0.375. [VERIFIED at source, 680.txt L1162]
- **What "loosely" costs.** `LIST ⇒ MCA` carries a **proximity loss** between pre-condition and
  conclusion (680 §4.1) — the δ at which MCA is certified is smaller than the LIST δ by a bounded
  but here-unquantified slack. Lemma 4.6 [ACFY25] (`CA = MCA`) only holds in unique decoding
  `δ < δmin/2`, **not** in our past-Johnson strip, so it does not remove the slack.
- **Attack transfers directly:** `¬LIST ⇒ ¬MCA` (contrapositive of MCA⇒LIST), so the §2 boundary
  `δ_LDC` / `γ_sat` is a proved MCA failure too.
- **Net MCA residual** ≈ the base-code LIST residual `(0.418, 0.495)` (ρ=1/2), **cleaner on
  interleaving** (Thm 4.7 free) but with an **extra bounded proximity-loss uncertainty** on the safe
  edge from the `LIST ⇒ MCA` "loosely".

---

## 4. Honesty ledger

| link | claim | tag |
|---|---|---|
| norm-per-rung core: `Λ_max = C(B,⌊B/2⌋)`, uniform in `m,z`, `γ ≥ γ*` | bound side | **[THM audited]** (audit §1) |
| monotonicity `Λ_max(m,w+1) ≤ Λ_max(m,w)` | collapses strip to edge | **[THM Lean]** (HANDOFF §2) |
| dict (a): `w=m−k`, `δ=1−m/n`, one-sided, `max_z` | verified vs 680 | **[THM audited + VERIFIED at source]**; factor-`n` union **[conservative, tighten OPEN]** |
| dict (b): elementary `Λ(C^{≡m},δ) ≤ Λ^m` | interleaving, all δ | **[THM Lean]** |
| dict (b): same-Johnson-constant, m-indep | interleaving, **δ<δ_J only** | **[THM Lean]** |
| dict (b): Lemma 2.10 covering `r·Λ^r`, m-indep | interleaving, **δ<capacity** | **[THM external, 680/GGR11 — not repo-Lean]** |
| ε*-budget, base: `≥128+log₂(n·C(B,⌊B/2⌋))` = 175–178 bits | fits `2^200` | **[DERIV]** (this note) |
| ε*-budget, interleaved: `≥128+log₂r+r·log₂(n·C)` = 271–330 bits | over the box | **[DERIV]** (this note) |
| attack, pigeonhole `Λ_max ≥ A > 2^{-128}p` → `γ_sat = H(ρ+γ)/log₂p` | δ_LDC boundary | **[DERIV]** + **[VERIFIED]** Crites–Stewart |
| attack, condensate `C(B,⌊B/2⌋) > 2^{72}` → `γ ≲ 0.0077` | sharper | **[THM Lean small-n]** (Cartography/KKH) **+ [DERIV]** at scale |
| MCA ⇔ LIST at ε\*; interleaving free (Thm 4.7); "loosely" = proximity loss | MCA side | **[THM ext + THM Lean, loosely]** |

## 5. The publishable-grade conservative claim

> **For the in-phase witness family (`p ≈ 2^{199.9} ≡ 1 mod 2^{41}`, `n = 2^{41}`, `ε* = 2^{-128}`):**
>
> 1. **Base-code grand LIST bound** (`m_int = 1`): `|Λ(RS[F,L,k], δ)| ≤ ε*|F|` is **PROVED** for all
>    `δ ≤ δ* = 1 − ρ − γ*` = **0.418 / 0.667 / 0.792 / 0.853** — strictly **past Johnson** at every
>    rate — with 22–25 bits of ε*-budget margin. [THM audited + THM Lean + VERIFIED-at-source
>    dictionary, one conservative factor-`n`]
> 2. **Grand challenge failure** (LIST and MCA, any `m_int`): **PROVED** for all `δ ≥ δ_LDC =
>    1 − H_p(ρ)` = **0.495 / 0.746 / 0.872 / 0.936** (pigeonhole, unconditional; Crites–Stewart-
>    confirmed), sharpened to `δ ≥ 0.492` (ρ=1/2) by the Cartography-realizable condensate.
> 3. **Interleaved `C^{≡m}` LIST bound** (the challenge's object) is **PROVED inside `|F|<2^256`**
>    only down to δ* = **0.375 / 0.562 / 0.656 / 0.750** (Lemma 2.10, m-independent) — past Johnson
>    for ρ ∈ {1/2,1/4,1/8}, **not** for ρ=1/16 — and does **not** fit the `2^200` witness past
>    Johnson. **MCA** reaches the base-code δ* ≈ 0.418 (Thm 4.7 free interleaving), minus a bounded
>    proximity-loss slack.
> 4. **RESIDUAL (open):** `δ ∈ (δ*, δ_LDC)` = **(0.418, 0.495) / (0.667, 0.746) / (0.792, 0.872) /
>    (0.853, 0.936)**, i.e. `γ ∈ (γ_sat, γ*)`. This open strip — the last factor `log n` in the
>    exponent of `p` — is what remains of the grand challenge for in-phase codes. The single
>    highest-value refinement that would *shrink the interleaved gap to the base-code gap* is
>    tightening the conservative agreement-level factor-`n` of link (a). [both OPEN]

**Named gaps carried:** (i) factor-`n` agreement-level union in link (a) — conservative, tightenable;
(ii) Lemma 2.10 not formalized in repo Lean (literature [THM]); (iii) condensate-at-scale
realization is [DERIV] (Lean only at small `n`); (iv) `LIST ⇒ MCA` proximity-loss slack unquantified
here; (v) `lit_sweep25` prior-art skim outstanding before novelty claims (audit §6).
