> **UNGATED DRAFT — DO NOT CITE.** Preserved 2026-09-20 from the session scratchpad because the committed note cites a "§229" that was never inserted (orthocentre note §252 item 8, §253). Status per `LANE_R_REVIEW.md` R16: §228/§229 are the PRE-FIX drafts the reviewer blocked (R6, R7); §230 and §232 were never gated. Several statements here are refuted (anything resting on (Inv), the sheet-parity descent, "165 cases"). Nothing in this file is banked.

## 229. The hub classification is a theorem, the direction lemma, and layer-two safety quantified: `0.45` bits, with the whole residue an accident count on `8n'^6` points of `ℙ^2` `[P]` / `[X]` / `[C]` / `[D]`

*From the algebra lane (`notes/lanes/LANE_A_ALGEBRA.md` A13), integrated; it answers the geometry lane's direction question and removes the conductor-32 dependence the scout flagged. Parametric throughout; `q` denotes the ideal generator, `\mathrm{codim}K` the kernel codimension, `ρ = r/n'`, `σ = 1−ρ`, `m` the pair-part size; instantiation lines marked.*

**1. The hub classification, re-derived `[P]` `⟨any⟩`.** *fold: → O026 §167's `μ`-curve criterion, here in linear algebra rather than on the curve; place: not applicable.* For `K = q\,F[Y]_{≤r−2}` the pencil is `P = ⟨\mathrm{ev}_z, \mathrm{ev}_{z'}⟩` and piercing of a twist `c` by a pair part `S` is
> `\tilde W_S(z)\tilde W_S(z')\big[A_c(z)B_c(z') − A_c(z')B_c(z)\big] = 0`,
whose prefactor never vanishes for `S` coprime to `q`. **So the criterion is `∃x ∈ ℙ^1 : q \mid (A_c − xB_c)`, independent of `S`.** Three consequences, none of which mentions a conductor:
 (a) **Minimal hub size is a degree count.** `B_{c⊔\{x\}} = A_c − xB_c` is monic of degree `j`, so `q \mid B_F` forces `j ≥ \deg q = \mathrm{codim}K`, i.e. **`\lvert F\rvert ≥ 2\,\mathrm{codim}K + 1`** — no polygon, no field, no conductor. *(Instantiation: `\mathrm{codim}K = 2` gives the five-point hub.)*
 (b) **Completeness is proved; only the enumeration was conductor-bound.** Closure under disjoint union is the identity `B_{F⊔F'} = A_FB_{F'} + B_FA_{F'}`, so `q\mid B_F` and `q\mid B_{F'}` give `q\mid B_{F⊔F'}`.
 (c) **No hidden power of `n'`.** Linear type at `S` means `q \mid (Y+τ)\tilde W_S`; since `\deg q = 2 > 1`, a root of `q` must be a **label of `S`**, and then the evaluation collapses: rank one, **one** certificate. **An ideal pencil can therefore never reach the `Θ(n'^2)` fibre.**
Hence `N_j = (2j+1)\cdot\#\{\text{hubs sharing } q\} + \text{accidents}`, with accidents `≈ (2n')^{2j}/\big((2j)!\,\lvert F\rvert\big)` *(instantiation: `2^{-224}`)*. **The `Θ(1)` classification of §228.2 is a theorem**, the scout's Tier 1 flag on O026 §167–§168 is answered, and the `e^* = 2` half of (D′₂-dom′) (§226.5) is no longer conditional. The one structural unknown left is **hub multiplicity** — the two-hub question.

**2. The direction lemma `[P]` `⟨any⟩`.** *fold: → dual to O026's twist points; the five-set identity read as an incidence. place: not found.* Directions `ℓ_c = ⟨A_c, B_c⟩` satisfy: **every forced direction contains one common vector `g`** — `g = B_F` for a hub, `g = Y + τ_S` for a reflection family. So there is **one pencil of directions per mechanism**: `2h+1` directions for a hub (conductor-free), `Θ(n'^2)` for a constant-term pencil, and which case a line is in is decided by (Step B-2). *This is the geometry lane's missing input (§226.5): with it, the twisted census factors as (directions) × (twists per direction) and the `e^* ≥ 4` half of (D′₂-dom′) closes with the entropy-free constant of G16.*

**3. `[X]` and `[P]` (Step B-2), corrected and quantified.** `[X]` §228.5's fibre `1/n'` is wrong: the mechanism needs `y_3 ∈ S` **and** `π_S = π_0`, so the true fibre is
> **`f_π = (r−2)/n'^2 ≈ ρ/n'`** *(instantiation: reproduces the layer ratio `0.9527` exactly)*.
Safety at layer 2 needs `2^{-5.54}` on the mean multiplier (`2^{-7.40}` at the maximum); **O026 §169 already proves `2/(n'−m+1)`** *(instantiation: `2^{-5.09}`)*. The gaps are therefore
> **`0.45` bits (safety, mean), `2.32` (maximum), `2.98 = 2/(ρσ)` (sharpness).**
The `2` in §169 is exactly *"a quadratic has at most two roots"*, so:
> **If the quadratic `Q_{S''}` of O026 §169(d) averages at most one polygon root, layer-2 safety closes — with `0.55` bits to spare.**

**4. `[D]` What the residue is.** The obstruction is O026 §170's third term **(C)**: Möbius maps `M_{S''}` with three or more polygon incidences that are not dihedral — `n'^3(2n')^3 = 8n'^6` explicit loci, each a **single point** of `ℙ^2` (two conditions), heuristic `2^{-470}`. **It is an accident count on explicit points, not a structural statement**, which moves it from the algebra lane to the incidence geometry of the geometry lane's census lemmas. Two constants remain `n'^0` *by assumption* and are the next things to re-derive: the non-polygon `τ`-fibre ("`≤40/≤20`") and the `I`-fibre ("exactly `4`"), both measured at `n' ≤ 32`.

**5. `[D]` The `2%` gap of §225.10 is reconciled — there was no discrepancy.** `0.9527/0.93571 = 1.0182` splits as `+8.18\%` in the captured fraction and `−5.88\%` in the multiplier: the same family in two bookkeepings (`\lvert S\rvert = 61` against `60`, unit `\binom{n'}{k'+1}` against `\binom{n'}{k'}`). **Quote `0.953`.**

`[D]` **The tool, named.** Lam–Leung at `p = 2` — *every vanishing sum of `2`-power roots of unity is a sum of antipodal pairs* — turns **(Rank₂-flat) at `M = 4`, the two-hub question and hub multiplicity into one matching problem in `ℤ/n`.** That is the single lemma the two open characteristic-zero statements have been converging on, and it is where the next effort goes. **(Step B-2), (Rank₂-flat), (D′₂-dom′), (K), (★′) are open; the prize is not proved.**

