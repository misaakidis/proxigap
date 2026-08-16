# SEMISTABILITY OF IDEAL LATTICES — can 126-A be replaced by the named RSD conjecture?

**2026-08-16.** Answers S1–S6. Companion to `SUBAGENT_EXTERNAL_LEVERAGE_20260816.md` (M1–M6).
Tags: **[THM read at source]** / **[SUMMARY only]** / **[DERIV]** / **[MEASURED]** / **[NOT FOUND]**.

> ## Headline, in three lines
>
> 1. **Your theorem is TRUE and its every step is KNOWN and citable.** The load-bearing step —
>    "the canonical filtration is Aut-invariant" — is **Proposition 6.1, due to Bost (1996)**.
> 2. **Your S2 arithmetic is inverted, and the correction is decisive**: `√2 = 1.4142 < 5^{1/4} = 1.4953`,
>    so `ℚ(√5)` is *already* a counterexample. **Every real quadratic field** gives an unstable
>    `ι(O_K)`. The roots of unity are doing real work.
> 3. **But the reduction does not buy what you want.** Replacing 126-A by the RSD conjecture is a gain
>    in citability and **no gain in provability**: at your parameters the best *proved* bound is
>    **`2^{333}` against the `7.21` you need** — and closing that gap is *equivalent to* improving the
>    reverse-Minkowski constant from `10(log n+2)` to `O(√log n)`, which is essentially the conjecture
>    itself. **[DERIV, arithmetic below.]**

---

## S1 — Is the theorem in the literature? **Yes, in every step. It is citable.**

### The three ingredients, each named

| step | statement | source |
|---|---|---|
| (a) uniqueness of the canonical (Grayson–Stuhler) filtration | the GS-filtration is *the unique* flag with semistable quotients and strictly increasing slopes | **Grayson [Gra84, Cor. 1.30]**, quoted as Prop. 2.7 in Coulangeon (below); origin **Stuhler (1976)** |
| (b) **Aut-invariance** — your load-bearing step | *"Remarkably, the automorphism group `Aut E` stabilizes the Grayson–Stuhler filtration."* **Proposition 6.1 ([Bos96]).** Let `{0} = E₀ ⊂ E₁ ⊂ ⋯ ⊂ E_ℓ = E` be the GS-filtration. Then **`g(E_i) = E_i` for all `g ∈ Aut E` and all `i`.** | **J.-B. Bost (1996)**, as Prop. 6.1 of **R. Coulangeon, *On slopes of isodual lattices*, arXiv:2206.00331** — **[THM read at source]** |
| (c) irreducibility ⟹ semistable | `E` semistable ⟺ GS-filtration has length 1 (Def. 2.8). If `Aut E` acts irreducibly on `E ⊗ ℚ`, every `E_i` is `0` or `E`, so `ℓ = 1`. | the argument used in Coulangeon §6 (Prop. 6.3 / Cor. 6.4) |

Coulangeon also records that this is a recognised sub-literature: *"The role of automorphisms with
respect to the GS-filtration … has been stressed on by several authors (**[Bos96], [GR13], [CN20],
[Rém19]**)."* **[THM read at source]**

### Your theorem, assembled

**[DERIV]** For `K = ℚ(ζ_N)` and any nonzero fractional ideal `I ⊆ K`: multiplication by `ζ_N` is an
isometry of `ι(I)` (coefficient embedding for `N = 2^k`: the negacyclic shift, orthogonal; canonical
embedding in general: `|σ(ζ)| = 1`), and `ζI = I`. By (b), each `E_i` is `ζ`-stable, hence a
`ℤ[ζ_N]`-submodule; a nonzero `O_K`-submodule of a rank-1 torsion-free `O_K`-module has full `ℤ`-rank
`h = φ(N)`; so `E_1 = I` and `ℓ = 1`. **`ι(I)` is semistable.** ∎

**I checked every step and the proof is correct.** The only thing I could **not** find is the
assembled statement *"ideal lattices over cyclotomic fields are semistable"* written down verbatim.
**[NOT FOUND]** Given (a)–(c) it is a two-line corollary, so I would present it as *"a standard
consequence of Bost's Proposition 6.1"*, not as new. **That is the good news you were hoping for: the
reduction is citable.**

### One thing to be careful about: **well-rounded ⇏ semistable**

**Fukshansky, *Stability of ideal lattices from quadratic number fields*, Lemma 1.1** (read at
source): *"All WR full-rank lattices in `ℝ²` are semi-stable. On the other hand, **for each `n ≥ 3`
there exist infinitely many similarity classes of unstable WR lattices of rank `n`**."*
**[THM read at source]**

> So **M3 (well-roundedness) does not deliver semistability** at rank 128 — they are genuinely
> different properties and you need the strictly stronger one. Good thing the `ζ`-orbit argument
> proves the stronger one directly.

---

## S2 — Known counterexample for non-cyclotomic `K`? **Yes — every real quadratic field.**

**[MEASURED]** For `K = ℚ(√d)` totally real, `ι(O_K) ⊂ ℝ²` has covolume `√disc`, and the rank-1
sublattice `ℤ·1` has `det = ‖ι(1)‖ = √2`. Semistability requires `√2 ≥ disc^{1/4}`, i.e.
**`disc ≤ 4`** — impossible, since `disc ≥ 5` for every real quadratic field.

| `K` | `disc` | `‖ι(1)‖` | threshold `disc^{1/4}` | semistable? |
|---|---|---|---|---|
| `ℚ(√5)` | 5 | 1.41421 | **1.49535** | **NO** |
| `ℚ(√2)` | 8 | 1.41421 | 1.68179 | NO |
| `ℚ(√3)` | 12 | 1.41421 | 1.86121 | NO |
| `ℚ(√13)` | 13 | 1.41421 | 1.89883 | NO |
| `ℚ(√17)` | 17 | 1.41421 | 2.03054 | NO |

> **Your check had the inequality backwards**: `√2 = 1.41421` is **less than** `5^{1/4} = 1.49535`, so
> `ℚ(√5)` — the *smallest* real quadratic field — already fails, with `ℤ·1` as the destabiliser.

This is exactly the subject of **L. Fukshansky, *Stability of ideal lattices from quadratic number
fields***, whose abstract reads: *"we demonstrate infinite families of **semi-stable and unstable**
ideal lattices of trace type … an ideal lattice of trace type coming from a real quadratic field is
semi-stable with **positive probability**"* — i.e. instability is common, not exceptional.
**[THM read at source]** (For real quadratic `K` the trace form *is* the canonical embedding, so this
is the same object.)

**Sanity check that the cyclotomic theorem is sharp, not vacuous. [MEASURED]** For `K = ℚ(ζ_256)`:
`|disc| = 2^{896}`, so `det(ι_can(O_K)) = 2^{448}` and the threshold is `(2^{448})^{1/128} = 2^{3.5} = 11.3137`;
meanwhile `‖ι_can(1)‖ = √h = √128 = 11.3137`. **Exactly equal.** (Consistent: `‖σ(β)‖² = 128‖β‖²_coeff`
because all Ramanujan sums `c_{256}(t)` vanish for `0 < |t| < 128`, so `ι_can(ℤ[ζ_{256}]) = √128·ℤ^{128}`
and `ι_coeff(ℤ[ζ_{256}]) = ℤ^{128}` exactly.) So `ζ`-invariance is holding the case together at
equality — remove it and it breaks, which is precisely what the quadratic table shows.

**Corollary worth noting:** for `I = O_K` in a 2-power cyclotomic field your theorem is *trivial*
(`ι(O_K)` is a scaled `ℤ^h`). **All the content is at `I = 𝔭`.** And there the rank-1 case of your
conclusion is `‖r‖ ≥ p^{1/128} = 2^{1.992} = 3.978`, i.e. `‖r‖² ≥ 16` — **exactly the corpus's AM–GM /
R98 certificate**, as you predicted. Your theorem upgrades that from rank 1 to all ranks. **[DERIV]**

---

## S3 — The RSD/Dadush statements, quoted exactly

**[THM read at source: Regev–Stephens-Davidowitz, arXiv:1611.05979 = *A Reverse Minkowski Theorem*,
Ann. of Math. 199 (2024) 1–49.]**

> **Theorem 1.2 (Reverse Minkowski Theorem).** For any lattice `L ⊂ ℝⁿ` with **`det(L') ≥ 1` for all
> sublattices `L' ⊆ L`**, `ρ_{1/t}(L) ≤ 3/2`, where **`t := 10(log n + 2)`**.

with `ρ_s(L) := Σ_{y∈L} e^{−π‖y‖²/s²}`. They add: *"the constant `3/2` … is chosen for convenience,
and a similar statement holds with any constant strictly bigger than 1."*

**The normalisation subtlety you flagged is real, and it cuts in your favour.** Theorem 1.2's
hypothesis is **only** `det(L') ≥ 1 for all sublattices` — it does **not** require covolume 1. They
define *stable* separately (§1.1): *"`L` is **stable** if `det(L) = 1` and `det(L') ≥ 1` for all
sublattices `L' ⊆ L`."* So Thm 1.2 applies to **every integral lattice** with no normalisation at
all (a sublattice of an integral lattice is integral, so its Gram determinant is a positive integer).

The scale-free form is cleanest and is what you should quote:

> **RSD Eq. (1).** `(2/3)·η_det(L) ≤ η*(L) ≤ 10(log n + 2)·η_det(L)`, where
> `η*(L) := inf{t : ρ_{1/t}(L) ≤ 3/2}` and `η_det(L) := max_{L'⊆L} det(L')^{−1/rank(L')}`.
> *"Eq. (1) is not far from tight, as can be seen by noting that `η*(ℤⁿ) = √(log n/π) + o(1)` and
> `η_det(ℤⁿ) = 1`."*

**The conjecture**, quoted from Kominers arXiv:2605.25126 §7.3 **[THM read at source]**:

> *"The conjecture asks whether `Σ_{y∈ℒ} e^{−τ‖y‖²} ≤ Σ_{z∈ℤⁿ} e^{−τ‖z‖²}` holds for **all stable
> lattices `ℒ ⊂ ℝⁿ` and all `τ > 0`**."*

Attribution chain, now exact: **Dadush** conjectured the nearly-sharp reverse Minkowski inequality;
**RSD [RSD24]** proved it (Thm 1.2) and established the sharp pointwise form *only at extreme `τ`*;
the sharp form at **every** `τ` is open and is called the **RSD conjecture**.

---

## S4 — The two 2026 preprints, read at source, and the parameter question

### (a) Does either state a covolume-weighted form? **No.**

**Kominers, arXiv:2606.03482v2** (*Majorization and Gaussian-Mass Maximality for Construction-A
Lattices from Binary Self-Dual Codes*), abstract, verbatim: *"**Regev and Stephens-Davidowitz
conjectured that the integer lattice maximizes Gaussian mass among integral lattices of a given
rank.** We prove this, including the equality case, for **all unimodular Construction-A lattices
arising from binary self-dual codes**."* **[THM read at source]**

> So the *unweighted* "among integral lattices of fixed rank" form **is** attributed to RSD — this
> settles the item I flagged as decisive in the M-sweep. **M2's covolume-weighted form is strictly
> stronger and I still could not find it stated. [NOT FOUND] — M2's status is unchanged.**

**Kominers, arXiv:2605.25126v1** is a *shell-equality classification*, not a `Θ` bound: RSD26 proved
`N_{=k}(ℒ) ≤ 2·C(n+2k−2, 2k−1)` for integral `ℒ` (via the antipodal Delsarte–Goethals–Seidel absolute
bound applied to the normalised shell, since `⟨y,z⟩/k ∈ (1/k)ℤ` gives `≤ 2k` distinct inner
products), and Kominers classifies equality: **only `(√k ℤ, k)`, `(ℤⁿ, 1)` for `n ≥ 2`, and
`(E₈, 2)`.** **[THM read at source]** New exact references obtained:
- **[RSD26]** Regev–Stephens-Davidowitz, *A simple proof of a reverse Minkowski theorem for integral
  lattices*, **J. Number Theory 279 (2026) 256–266** — the shell bound.
- **[ERSD]** Eisenberg–Regev–Stephens-Davidowitz, *A tight reverse Minkowski inequality for the
  Epstein zeta function*, **Proc. AMS, to appear** (arXiv:2201.05201): **`ζ(ℒ,s) ≤ ζ(ℤⁿ,s)` for
  `s > n/2`, stable `ℒ`, equality only at `ℤⁿ` — PROVED.**
- **[HMTVZ23]** Heimendahl–Marafioti–Thiemeyer–Vallentin–Zimmermann, *Critical even unimodular
  lattices in the Gaussian core model*, **IMRN 2023, no. 6, 5352–5396**.
- **[Reg22]** Regev, *Some questions related to the reverse Minkowski theorem*, ICM 2022, Vol. VI,
  4898–4912.

**A warning you should have.** Kominers §7.3, verbatim: *"**The principal obstruction in the
intermediate regime is the existence of local maxima of Gaussian mass in high dimensions**, as
established by [HMTVZ23]."* Your parameter is squarely in the intermediate regime. This says the
conjecture will not fall to a convexity or soft-optimisation argument there.

### (b) Does anything cover rank 128 at `s = 0.5392`? **No — and the gap is 333 bits.**

**[DERIV, arithmetic.]** `n = 128` ⟹ `t = 10(log 128 + 2) = 10(4.85203 + 2) = 68.5203`. Your
`s = 0.5392` sits in `1/t = 0.014594 < s < t`, so the applicable clause is

> **RSD24 Theorem 1.3, case 2:** `ρ_s(L) ≤ (C s t)^{n/2}` for `1/t < s < t`, `C > 1` universal.

`s·t = 0.5392 × 68.5203 = 36.946`, so even at `C = 1` the bound is `36.946^{64} = 2^{333.2}`.

| quantity at `(n,s) = (128, 0.5392)` | value |
|---|---|
| what you need | **7.21** |
| `ρ_s(ℤ^{128})` (the conjectured max) | **1.00518** |
| **best proved bound (RSD24 Thm 1.3(2))** | **`≥ 2^{333.2}`** |
| RSD24 Thm 1.3(1) (`ρ ≤ 1.5`) applies only for | `s ≤ 1/t = 0.014594` — **37× too small** |

**Restated scale-free, which is the honest way to see it.** For `L' = p^{−1/128}ι(𝔭)` stable, we have
`η_det(L') = 1`, so RSD gives `η*(L') ≤ 68.52`. You need `η*(L') ≲ 1.8546` (with `3/2` relaxed to
`7.21`, which RSD's own remark permits). The truth for `ℤ^{128}` is `η*(ℤ^{128}) = √(log 128/π) = 1.243`.

> **So you need the reverse-Minkowski constant improved from `10(log n + 2) = 68.5` to `≈ 1.85` —
> i.e. from `Θ(log n)` to `Θ(√log n)` with a good constant. RSD themselves point at `√(log n/π)` as
> the truth for `ℤⁿ`. Getting there is not a corollary of the conjecture; it is essentially
> equivalent to it.**

**Has anyone improved the constant?** **[NOT FOUND].** I searched specifically and found no
post-2017 improvement to `10(log n + 2)`; the subsequent literature ([ERSD], [RSD26], Kominers ×2)
goes after *sharp* statements in restricted classes rather than better constants in general.

### (c) A route I checked and had to discard

The **RSD26 shell bound is unconditional and needs no stability**, and at the *unnormalised* scale it
is superb: `Θ_{ι(𝔭)}(q) − 1 ≤ Σ_{k≥1} 2C(126+2k, 2k−1)q^k = 5.50×10^{−3}` at `q = 2.03×10^{−5}`, i.e.
`Θ ≤ 1.0055` versus `1.00518` for `ℤ^{128}`. **[DERIV]** **But this is worthless here**, for a reason
worth recording permanently:

> **`ι(𝔭) ⊆ ι(ℤ[ζ_{256}]) = ℤ^{128}`, so `Θ_{ι(𝔭)}(q) ≤ Θ_{ℤ^{128}}(q)` holds trivially for every `q`.**
> Any unweighted comparison of the *unnormalised* ideal lattice against `ℤ^{128}` is vacuous. **All
> the content must come from the covolume `p`** — which is exactly why 126-A carries a `det`
> multiplier and why the reduction must be to the *normalised* lattice. And at the normalised scale
> the nome becomes `e^{−π/(0.5392·p^{1/128})²} = e^{−π/2.145²} = 0.505`, where the shell-bound series
> diverges (its terms grow until `k ≈ 157`). **[MEASURED/DERIV]**

### (d) 126-A versus RSD: they are **not** the same statement, and 126-A is the stronger one

**[DERIV]** 126-A compares at the **same** nome with a `det` multiplier; the RSD conjecture compares
the covolume-normalised lattice against `ℤⁿ` at the same `τ`, which is a **different-parameter**
comparison with no multiplier. At your `q = 2.03×10^{−5}`:
- 126-A gives `ρ_q(ι(𝔭)∖0) ≤ (θ(q)^{128} − 1)/p = 5.18×10^{−3}/2^{255} ≈ 8.9×10^{−80}`;
- the RSD route gives `≈ 7.7×10^{−73}`.

**126-A is stronger by ~7 orders of magnitude.** If `Θ ≤ 7.21` really is all you need, RSD suffices
and the trade is fine; if anything downstream uses the `det`-weighted strength, the swap loses.
**Worth confirming before committing.**

---

## S5 — Does Kominers' rank-≤32 method extend? **No, on two independent counts.**

His technique (abstract, verbatim): *"it parametrizes integral unimodular theta series as
**polynomials in the modular function `u = Δ₈/ϑ₃⁸ ∈ (0, 1/64]`**, with the few coefficients that arise
controlled by **norm-1 splitting, ADE root counts, and shadow positivity**."* **[THM read at source]**

**[DERIV]** Two hard requirements, both violated by `ι(𝔭)`:
1. **Unimodularity is structural, not cosmetic.** It is what puts `Θ_L` in the level-1 modular
   forms ring, hence expressible as a polynomial in `ϑ₃` and `Δ₈` — hence in `u`. A non-unimodular
   integral lattice of covolume `p = 2^{255}` has a theta series of level `~p`, in a space of
   dimension growing with the level. The parametrisation simply does not exist.
2. **Rank ≤ 32 is what makes "the few coefficients" few.** The `u`-polynomial has degree `~n/8`,
   so rank 128 gives degree ~16 with coefficients that root counts and shadow positivity cannot pin.
   The companion paper (arXiv:2606.03482) escapes the rank cap only by restricting to
   **Construction-A lattices from binary self-dual codes** — a family `ι(𝔭)` is not in (it is not
   even unimodular).

---

## S6 — Best proved `f(n,t)` for stable lattices, evaluated at your point

**[THM read at source]** The complete proved menu, and what each gives at `(n, s) = (128, 0.5392)`:

| result | hypothesis | statement | value at your point |
|---|---|---|---|
| **RSD24 Thm 1.2** | `det(L') ≥ 1` ∀`L'` | `ρ_{1/t}(L) ≤ 3/2`, `t = 10(log n + 2)` | applies only at `s ≤ 0.0146`; **inapplicable** |
| **RSD24 Thm 1.3(1)** | same | `ρ_s(L) ≤ 1 + e^{−π(1/s²−t²)}/2`, `s ≤ 1/t` | **inapplicable** (`s` 37× too large) |
| **RSD24 Thm 1.3(2)** | same | `ρ_s(L) ≤ (Cst)^{n/2}`, `1/t < s < t` | **`≥ 2^{333.2}`** ← the binding one |
| **RSD24 Thm 1.3(3)** | same | `ρ_s(L) ≤ 2s^n`, `s ≥ t` | inapplicable |
| **RSD26** (J. Number Theory 279) | **integral** (no stability) | `N_{=k}(L) ≤ 2C(n+2k−2, 2k−1)` | excellent unnormalised, **vacuous** normalised — §S4(c) |
| **[ERSD]** (Proc. AMS) | stable | `ζ(L,s) ≤ ζ(ℤⁿ,s)`, `s > n/2` — **proved, tight** | **integrated, not pointwise**; Mellin gives no pointwise `Θ` |
| Kominers arXiv:2606.01347 | integral **unimodular**, rank ≤ 32 | `Θ_L ≤ Θ_{ℤⁿ}` ∀`t` | rank 128, non-unimodular — **inapplicable** |
| Kominers arXiv:2606.03482 | unimodular Construction-A from self-dual codes | `Θ_L ≤ Θ_{ℤⁿ}` | **inapplicable** |

> **`f(128, 0.5392) = 2^{333.2}` is the state of the art. You need `7.21`. The conjecture would give
> `1.00518`.**

The one proved result that is *tight* — [ERSD]'s Epstein zeta inequality — is an integrated
statement: `Γ(s)ζ(L,s) = ∫₀^∞ τ^{s−1}(Θ_L(τ)−1)dτ`, so `ζ(L,s) ≤ ζ(ℤⁿ,s)` for all `s > n/2` does not
yield `Θ_L(τ) ≤ Θ_{ℤⁿ}(τ)` at any single `τ` without extra pointwise input. **[DERIV]** I could not
find any argument recovering pointwise control from it. **[NOT FOUND]**

---

## What this means for the programme

1. **Do the swap for citability, not for strength.** Your semistability theorem is correct and its
   steps are named (Bost 1996 / Grayson / Stuhler). Replacing bespoke 126-A by "the RSD conjecture
   applied to `p^{−1/128}ι(𝔭)`, which is stable by Bost's Prop. 6.1" is a **real presentational
   win** — a referee can check every step against the literature.
2. **It is not a provability win.** The RSD conjecture is open at your parameter, and the gap to the
   best proved bound is `2^{333}`, not a constant factor. **Do not let the swap create the
   impression that the step is now proved.**
3. **Check the strength trade before committing** (§S4(d)): 126-A is ~7 orders stronger than the RSD
   route at your nome. If the downstream argument only needs `Θ ≤ 7.21`, you are fine.
4. **The `√log n` question is the right one to ask**, and it is *the* open question in this area, not
   a technicality: RSD's own Eq. (1) is tight up to exactly this `√(log n)`-vs-`log n` gap.
5. **Kill the well-roundedness route to semistability** — Fukshansky Lemma 1.1 shows WR ⇏ semistable
   for every rank `≥ 3`.

**Nothing here proves anything about the prize. The prize is not proved.**
