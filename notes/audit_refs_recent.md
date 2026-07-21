# Audit: the recent / unidentified reference cluster

*2026-07-21. Systematic audit of 12 reference PDFs (13 files, one duplicate) against corpus
claims. Companion to `audit_TR25-169.md` (sibling agent, ECCC report) and
`lit_2026_proximity_papers.md`. Every identification is from the source PDF; every corpus
verdict below was grepped before being written.*

**Headline. No gaps of consequence, and nothing contradicts a banked [THM] — including my
own three from today. Coverage is better than expected: 10 of 12 documents are already
recorded, several with theorem-level detail. The one substantive delta is
`019-0112` = Makarychev–Vyugin (Arnold Math J 2019), which achieves a subgroup-curve point
count of `|G|^{2/3}` — NOT the `p^{2/3}` that `conic_grid_bound.md` §98 assessed as vacuous.
Their hypotheses (`P(0,0) = 0`) exclude our `m=4` conic, so the (R7) route is not closed, but
the corpus's verdict on this literature family is too pessimistic as written and should be
refined from "vacuous" to "non-vacuous but hypotheses do not fit". Two housekeeping items:
`2604.09724v1-1.pdf` and `kambire_2604.09724.pdf` are byte-identical (MD5
`55a84dcd…`) — delete one; and the opaque `c646596e…pdf` is Katz, *ESDE* 1990.**

---

## 0. Identification table

| file | identification | status |
|---|---|---|
| `2604.09724v1-1.pdf` ≡ `kambire_2604.09724.pdf` | Kambiré, *Proximity Gaps Conjecture Fails Near Capacity over Prime Fields*, arXiv 2604.09724, 9 Apr 2026 | **COVERED** (§1) — **identical MD5, delete one** |
| `2025-2054.pdf` | Goyal–Guruswami, *Optimal Proximity Gaps for Subspace-Design Codes and (Random) Reed–Solomon Codes*, ePrint 2025/2054, Mar 2026 | **COVERED** (§2) |
| `2605.07595v2.pdf` | Yuan–Zhu, *A Syndrome-Space Approach to Proximity Gaps and Correlated Agreement…*, arXiv 2605.07595v2, 10 Jul 2026 | **COVERED** (§2) |
| `2607.08516v1-1.pdf` | Goyal–Guruswami–Sun–Wootters, *Locality of Curve-Decoding and Improved Proximity Gaps*, arXiv 2607.08516, 9 Jul 2026 | **COVERED** (§2) |
| `019-0112.pdf` | **Makarychev–Vyugin**, *Solutions of Polynomial Equations in Subgroups of `𝔽_p^*`*, Arnold Math. J. **5** (2019) 105–121 | **REFINES a corpus verdict** (§3) |
| `c646596e9a2f991ea01a1249a0a28b33.pdf` | **Katz, *Exponential Sums and Differential Equations*, Princeton UP / Annals of Math Studies 124, 1990** (= our "ESDE") | **COVERED** (§6) — scanned, no text layer |
| `mansfield-mudgal_2310.02950.pdf` | Mansfield–Mudgal, *A Quadratic Vinogradov Mean Value Theorem in Finite Fields*, arXiv 2310.02950v2 (QJM 2024) | **COVERED** (§4) |
| `gottig-perez-privitelli_2401.06964.pdf` | Gottig–Pérez–Privitelli, *An Approach to the Moments Subset Sum Problem…*, arXiv 2401.06964, Jan 2024 | **COVERED** (§4) |
| `sivek_integers-2010-A31.pdf` | Sivek, *On Vanishing Sums of Distinct Roots of Unity*, INTEGERS **10** (2010) #A31, 365–368 | **COVERED** (§5) |
| `FKM_study_in_sums_of_products.pdf` | Fouvry–Kowalski–Michel, *A Study in Sums of Products* | **COVERED + VERIFIED** (§7) |
| `fu_local_fourier_transformations.pdf` | Lei Fu, *Calculation of ℓ-adic Local Fourier Transformations*, arXiv math/0702436v5 (2010) | **background** (§6) |
| `laumon_1987_transformation_de_fourier.pdf` | Laumon, *Transformation de Fourier, constantes d'équations fonctionnelles et conjecture de Weil*, Publ. IHÉS **65** (1987) 131–210 | **background** (§6) — not read past title page, per instruction |

**Nothing here proves `N_sp ≤ poly(n)` uniformly in `m`, or bounds ternary near-minimum-weight
BCH codewords, or closes the residue. Nothing contradicts the fold bijection, (R8), char-0
lift uniqueness, or the circle-domain rank-2 finding** — §5 and §8 check those explicitly.

---

## 1. Kambiré — COVERED, and I can upgrade the citation chain to verified

**[THM, read from source] Theorem 1.** For every constant `C > 0` and rate `ρ ∈ (0, 1/2)`,
there exist infinitely many block lengths `n` and dimensions `k` such that with
`δ = (1 − k/n) − Ω(1/log n)`:
- there is a prime `p < n^A` with `p ≡ 1 (mod n)`, for a constant `A = A(ρ, C)`;
- with `ω` a primitive `n`-th root of unity in `𝔽_p^×`, `D = ⟨ω⟩`, `𝒞 = RS[𝔽_p, D, k]`, there
  exist `f, g ∈ 𝔽_p^D` with `|{z ∈ 𝔽_p : Δ(f+zg, 𝒞) ≤ δ}| ≥ n^C` while `Δ([f,g], 𝒞²) > δ`.

Two components: a coding-theoretic argument using "the same multiplicative-subgroup and
sumset template as Theorem 7.1 of [1]", and a quantitative Linnik theorem producing the primes.

**Reference chain, verified from the bibliography:** `[1]` = Ben-Sasson–Carmon–Haböck–
Kopparty–Saraf, ECCC Report No. 169 (2025) — i.e. **TR25-169, the document the sibling agent
is auditing**. `[2]` = BCIKS ePrint 2020/654. `[3]` = Carmon–Goldberg–Haböck–Lerer–Lesokhin–
Papini–Samocha, *S-two whitepaper*, ePrint 2026/532. `[4]` = Krachun–Kazanin, personal
communication, 2026.

> **Relationship to TR25-169, for the sibling agent:** Kambiré's construction is an explicit,
> self-contained instantiation of **TR25-169 Theorem 7.1**, and Kambiré states that Appendix
> A.5 of the S-two whitepaper (2026/532) used his result to formalise a conjecture on list- and
> curve-decodability over prime fields. This confirms `audit_TR25-169.md` §"KKH sharpens and
> unconditionalises what TR25-169 could only conjecture".

**COVERED, thoroughly.** `proximity_prize_report.md` §17 already records the full lineage —
"BCHKS Thm 1.13 (conditional on admissibility) → Krachun–Kazanin–Haböck ePrint 2026/782
(unconditional, Thorner–Zaman-selected primes) → Kambiré arXiv 2604.09724 (explicit constants,
quantitative Linnik)" — and `proximity_prize_session_archive.md` §204 records a completed diff
against our own Lemma A/B. `THE_RESIDUE.md` §25's "`γ = o(1/log n)` (KKH strip) FALSE" is the
same fact.

**One thing worth stating more precisely than we currently do.** Kambiré's failure sits at
`δ = capacity − Ω(1/log n)`, i.e. `γ = 1 − δ − ρ = Ω(1/log n)` — the **lower edge of our open
window**, with a constant depending on `(ρ, C)`. Our table says the strip `γ = o(1/log n)` is
false; the sharper reading is that failure occurs at `γ ≤ c(ρ,C)/log n` for an explicit `c`.
This does not contradict `THE_RESIDUE.md` (which already flags the endpoint as the binding
one at §43–45), but the window's lower edge deserves an explicit constant rather than an
asymptotic. **[Suggested edit, not made — `THE_RESIDUE.md` is high-traffic.]**

**Also relevant to `PROGRAM_sidon_primes.md` link L6.** Kambiré *constructs* bad primes
`p ≡ 1 (mod n)`, `p < n^A`, via quantitative Linnik. So L6 cannot take the form "the
exceptional set of primes is empty" — bad primes provably exist at `γ ≍ 1/log n`. L6 must be
"the exceptional set is confined above the window" or the programme must absorb them. That
constraint on L6's possible shape is, as far as I can grep, not written down anywhere.

## 2. Goyal–Guruswami (2025/2054), Yuan–Zhu, GGSW — COVERED, no transfer

All three prove near-capacity proximity gaps for **structured or random ensembles**, never for
plain RS on a smooth multiplicative domain.

- **GG25 (2025/2054)** [THM, abstract read]: proximity gaps for `δ → 1 − R` for folded RS,
  univariate multiplicity codes, and any code with a *subspace-design* property; via a "curve
  decodability" property; field size only linear in block length; extends to random linear and
  random RS via a local property; also mutual correlated agreement, and a slacked theorem for
  constant-size fields via AEL. **COVERED**: `cluster_count_Nt.md` §91 records Def. 3.1 and
  Thm 3.5 as **[VERIFIED]**, with the correct caveat "not smooth plain RS above Johnson".
- **Yuan–Zhu (2605.07595v2)** [abstract read]: syndrome-space reformulation + witness-based
  reduction, avoiding list-decoding as the engine; `ρ < 1 − R − ε` for `q = Θ(n)`; random
  parity-check model; for random RS the union bound is replaced by a local-profile argument.
  **COVERED**: `lit_2026_proximity_papers.md` §2 and `core_object.md` §152 ("our object is
  **structured**, so the union-bound / syndrome-space wins do not transfer") — correct.
- **GGSW (2607.08516)** [abstract read]: row-span-constrained LCL framework; casts
  curve-decodability directly as an LCL property; black-box transference from subspace-design
  codes to random ensembles. **COVERED**: `cluster_count_Nt.md` §105, tagged
  `[PLAUSIBLE, pending]` — **I can upgrade that to [VERIFIED] on the abstract**; the verdict
  ("no evidence of a smooth-`μ_n` cluster count") is right.

**Excluded-tool-class check:** none of these is an exponential-sum method; they are
union-bound / local-property / subspace-design combinatorics. They do not touch our
degree/capacity dichotomy.

## 3. Makarychev–Vyugin — THE DELTA, and it refines a corpus verdict

**[THM, read from source] Theorem 2.** Let `P ∈ 𝔽_p[x,y]` be irreducible of bidegree `(m,n)`
with **`P(0,0) = 0`** and `deg_x P(x,0) ≥ 1`, `n ≥ 1`. Let `g = gcd{ j₁−j₂ : ∃ i₁,i₂,
a_{i₁j₁}a_{i₂j₂} ≠ 0 }`. Let `P₁,…,P_h ∈ 𝒫 = {P(q'x, q''y)}` be `G`-independent, and let `G ≤ 𝔽_p^*`
satisfy `10³ < |G| < (1/3)p^{3/4}h^{−1/4}` with `h < (40mn²)^{−3}|G|²`. Then, with
`N_h = ⋃_{k≤h} {(x,y) ∈ G×G : P_k(x,y) = 0}`,

```
        #N_h  ≤  12 m n g (m+n) h^{2/3} |G|^{2/3} .
```

**[THM] Theorem 3** gives polynomial-energy bounds `Ê^q_P(G)` for `P` homogeneous of degree `n`
with `deg P(x,0) = 0` and `P − 1` irreducible, `10³ < |G| < (1/3)p^{1/2}`: `Ê² ≤ 10³n⁸|G|^{5/2}`,
`Ê³ ≤ 17³n¹²(n)|G|³ln|G|`, `Ê^q ≤ 17q³n^{4q}|G|^{1+2q/3}` for `q ≥ 4`.

### Why this matters, and why it still does not close (R7)

`conic_grid_bound.md` §98 assessed this literature family as:

> "Corvaja–Zannier / Kerr–Mérai–Shparlinski subgroup-curve | applies formally (`d=2`, grid
> `μ_n×μ_n`) but **vacuous**: `4d^{4/3}p^{2/3}+3p ≈ 3p ≍ 3n² ≫ 2n` | worse than trivial"

That is a `p^{2/3}` bound. **Makarychev–Vyugin Theorem 2 is a `|G|^{2/3}` bound** — for `h = 1`
and `G = μ_n` it reads `#{(x,y) ∈ μ_n×μ_n : P(x,y)=0} ≤ 12mng(m+n)·n^{2/3}`, which is *better*
than the trivial `n` and better than our banked Weil `O(n^{3/4})`. The side conditions are
satisfied in our regime (`|G| = n < p^{3/4}/3` holds comfortably at `p ≈ n²`).

**But the hypotheses exclude our conic, and this is decisive.** Theorem 2 requires
`P(0,0) = 0` — the curve must pass through the origin. Our `m=4` sporadic conic
(`THE_RESIDUE.md` (R7)) is

```
        b² + bc + c² + b + c + 1 = 0 ,
```

which has constant term `1`, so `P(0,0) = 1 ≠ 0`. Theorem 3 does not fit either: it needs
`deg P(x,0) = 0` for the homogeneous part, and ours has the pure term `b²`. Translation would
fix the constant term but does **not** preserve the subgroup grid `μ_n × μ_n` (only the
scalings `x ↦ q'x, y ↦ q''y` do, and those are exactly the `h`-coset family already in the
theorem). So there is no free reduction.

> **Verdict [DERIV].** The corpus's "vacuous" verdict on subgroup-curve counting is **correct
> for the specific Corvaja–Zannier/KMS statements evaluated, but too pessimistic as a verdict
> on the family.** A genuine `|G|^{2/3}` subgroup-curve bound exists in the literature; it
> misses our conic on a hypothesis (`P(0,0)=0`), not on the parameter regime. Recommended edit
> to `conic_grid_bound.md` §98 and `conic_subgroup_problem.md`: change the [NOT FOUND] from
> "no non-vacuous subgroup-curve bound exists" to "**the required input is an extension of
> Makarychev–Vyugin Thm 2 to curves with a non-zero constant term**". That is a far more
> targeted external ask than what is currently recorded, and it is the kind of extension a
> specialist could plausibly supply or refute quickly.

**Scope honesty.** This is dimension 1 (a plane curve on a 2-dimensional grid). The corpus's
twice-recorded [NOT FOUND] for the `m ≥ 5` route is for **varieties on a subgroup grid in
dimension ≥ 2** (i.e. surfaces and up). Makarychev–Vyugin does **not** address that; it is
strictly the `m=4` case. **The `m ≥ 5` [NOT FOUND] stands unchanged.**

**Excluded-tool-class check.** The method is Stepanov/Corvaja–Zannier descent on curves, not
exponential sums. It does not test the degree/capacity dichotomy.

## 4. Mansfield–Mudgal and Gottig–Pérez–Privitelli — COVERED, correctly

- **Mansfield–Mudgal** [THM, abstract read]: for `A ⊆ 𝔽_p` with `|A| ≪ p^{1/2}` and `s ≥ 3`,
  `J_s(A) ≪ |A|^{2s−2−1/9}` where `J_s` counts solutions of `Σ(x_i − x_{i+s}) = Σ(x_i² − x_{i+s}²) = 0`.
  Technique: incidences between `A × A` and a family of modular hyperbolae.
  **COVERED exactly**: `target_B4_vinogradov_w2.md` §42 banks "`R_3 ≪ s^{4−1/9}` (`s ≪ √p`) —
  **[THM]** B2_MM (Mudgal)", with the right caveat (§48–50) that it is "not full `D_k+N_k`, and
  not packaged as `R_k` for the subgroup sum `P`". `1/9` is `8/9` short of the `s^{2s−3}` target.
  This is our `w=2` degenerate corner (`THE_RESIDUE.md` §7), not the challenge regime.
- **Gottig–Pérez–Privitelli** [THM, abstract read]: `N_m(k,b,D) = #{S ⊆ D : |S| = k,
  Σ_{a∈S} a^i = b_i, i ≤ m}` — **literally our `Λ(m,w)` fibre count**, called the *moments subset
  sum problem*; NP-complete for general `D`; they estimate `𝔽_q`-rational points on the
  underlying diagonal varieties. **COVERED with theorem-level detail**: `core_object.md` §52–59
  and §282–286 tag it **[VERIFIED]** (Thms 3.7, 4.2–4.3, 4.10), note the results are for
  `D = 𝔽_q`, that §5 needs `deg·m` small hence large `D`, and conclude for small `μ_{2^v}` the
  "CI/singularity package or `d_m`-error **[BREAKS]** — no prize-regime corollary". I agree with
  that assessment; the regime mismatch is real.

## 5. Sivek — COVERED, and it independently corroborates today's char-0 work

**[THM, read from source].** For `n ≥ 2` and `0 ≤ k ≤ n`, there exist `k` **distinct** `n`-th
roots of unity summing to `0` **iff** both `k` and `n−k` are expressible as non-negative
integer combinations of the prime factors of `n`. (Lam–Leung is the with-repetition version;
Sivek adds the distinctness and the complement condition.)

**For `n = 2^v` the only prime factor is `2`, so the criterion reads: `k` even.**

**COVERED** — cited in ≥10 notes (`converse_condensate_2power.md`, `core_object.md`,
`RESULTS.md`, `lens_ag_combinatorial.md`, …).

**Contradiction check against my own `[THM]` from `fold_descent_contraction.md` §1.1
(char-0 lift uniqueness).** My claim: a ternary `f` supported on the **half-window**
`{0,…,n/2−1}` with `Σ_i f_i ζ^i = 0` forces `f = 0`, since `deg f < deg Φ_{2^v} = n/2`.
Sivek says vanishing sums of `k` distinct `2^v`-th roots exist for every even `k` — so
vanishing sums are plentiful. **No contradiction:** all of them are generated by antipodal
pairs `{ζ^a, −ζ^a} = {ζ^a, ζ^{a+n/2}}`, and a half-window contains exactly one member of each
antipodal pair. So no vanishing sum survives the half-window restriction. Sivek's
classification is precisely the reason the half-window hypothesis is doing real work, and it
**corroborates** the mechanism rather than threatening it. Likewise no contradiction with the
fold bijection or (R8).

## 6. Katz ESDE, Fu, Laumon — background, covered as citation sources

- **`c646596e…pdf` = Katz, *Exponential Sums and Differential Equations*, Princeton UP 1990.**
  Scanned (tiff→pdf, no text layer); identified from the title page image. This is the corpus's
  "ESDE", already cited at theorem level: `a0_distinctness_theorem.md` §10 (ESDE Cor. 8.5.3.1),
  `A0_is_katz_tiep_family.md` §234/§243 (hypergeometric isomorphism criterion, ch. 8, "book
  p. 277 = PDF p. 282"), `a2_finite_branch.md` §96 (ESDE Prop. 1.8.2 alongside FKM Prop. 1.1).
  **Filename is opaque — recommend renaming to `katz_ESDE_1990.pdf`.**
- **Fu, *Calculation of ℓ-adic Local Fourier Transformations*** (arXiv math/0702436v5, 2010):
  computes local Fourier transforms for a class of `ℚ_ℓ`-sheaves, proving the Laumon–Malgrange
  conjecture ([18] 2.6.3); application to local monodromy of Katz's hypergeometric sheaves.
  **Background** for the `𝓕_j` local-monodromy/Swan-conductor bookkeeping (`primer_monodromy_mellin_V.md`).
- **Laumon (1987)**, Publ. IHÉS 65, 131–210: stationary phase and local Fourier transforms.
  **Background**; identified from title page only, per instruction. Fu's paper is the usable
  computational form of it.

## 7. FKM — specific check (1): our uses match the source

I read Definitions 1.2–1.3, Prop. 1.1, Thm 1.5 and Cor. 1.6 from the PDF. Verbatim findings:

**[THM, verified] Proposition 1.1.** For any `k`-tuple `F = (F_i)` of ℓ-adic middle-extension
sheaves on `𝔸¹_{𝔽_p}` of weight 0 and a middle-extension `G` of weight 0, **IF**
`H²_c(𝔸¹ × F̄_p, ⊗_i F_i ⊗ D(G)) = 0` **THEN** square-root cancellation holds.
→ **Prop 1.1 is conditional on the H²-vanishing.** Our corpus uses it correctly as an
*assembler*: `lit_sweep16_validation_fkm_fit.md` §79 — "one GKR/H²-vanishing computation for
`{𝓕_j}` …; FKM Prop 1.1 is the citable assembler". ✔

**[THM, verified] Definition 1.2 (bountiful).** Middle extension; pointwise pure of weight 0;
rank `r ≥ 2`; geometric monodromy `= SL_r` or `Sp_r`; projective automorphism group
`Aut₀(F) = {γ ∈ PGL₂(F̄_p) : γ*F ≅ F ⊗ L, L rank 1}` **trivial**.
→ Matches `lit_sweep16_validation_fkm_fit.md` §14 word for word. ✔

**[THM, verified] Corollary 1.6.** For `K` the trace function of a bountiful sheaf of conductor
`c`, for any `k ≥ 1` there is a constant **`C = C(k,c)` depending only on `c` and `k`** — i.e.
free of the character order. → This is the load-bearing claim in several notes
(`HANDOFF_2026-07-19.md` §27, §139; `handoff_2026-07-20_layer2_frontier.md` §31). **CONFIRMED
against the source.** ✔

**[THM, verified] Theorem 1.5** supplies the `H²`-vanishing for a bountiful `F`: for `Sp_r`-type,
whenever `γ` is *normal* or `h ≠ 0`; for `SL_r`-type, under the `r`-normality condition on
`(γ, σ)`. *Normal* (Def 1.3) = some `γ ∈ PGL₂(F̄_p)` occurs an **odd** number of times in the tuple.

### Two cautions, both already anticipated by the corpus

1. **Cor. 1.6 is about `PGL₂`-translates of ONE bountiful sheaf**, `⊗_i γ_i^* F` — not about a
   tensor product `𝓕_{k₁} ⊗ 𝓕_{k₂} ⊗ 𝓕_{k₃}` of sheaves with *different* indices. Any use of
   the *unconditional*, conductor-only Cor. 1.6 for mixed-index products would be an error.
   **I grepped for one and did not find it**: the mixed-index claims consistently cite
   "FKM + GKR" or "FKM Prop. 1.1" with the H²-vanishing flagged as the thing to prove
   (`handoff_2026-07-20_layer2_frontier.md` §31; `conditioned_Rk_route.md` §295 tagged
   **[DERIV]**, with §305 recording a retraction of an earlier over-claim). `lit_sweep16` §145
   states the restriction explicitly. **Our uses are sound.** ✔
2. **The signed-rung claim** in `signed_rung_lag_correlation.md` §4 — "each cross-`J` lag pair
   is a `(𝓕, 𝓕⊗L_λ)` quadratic-twist pair, twist-distinct ⟹ FKM applies **per pair**" — is
   consistent with Prop. 1.1 *given* the per-pair `H²`-vanishing, which is what
   twist-distinctness is meant to supply. The note is careful to say the **summed** statement
   is what fails ("the sum inherits only triangle"), which is correct and is the real gap.
   No correction needed. (Independently: `signed_layer_R8_identification.md` showed that whole
   programme is transverse to the fold, so nothing downstream depends on this.)

**A technique we have not exploited.** FKM's §"diagonal cases … classified by the following
combinatorial definitions" (Def. 1.3, normality) is an *explicit combinatorial classification
of exactly when there is no cancellation*. That is structurally the same job as our Wick /
diagonal decomposition, done in the sheaf-theoretic setting with a clean parity criterion
("some `γ` occurs an odd number of times"). Our diagonal bookkeeping is done by hand each time
(`WickLayer.lean`, `D₃`, `κ!n^κ`). **Whether FKM's normality criterion can be imported as the
organising principle for our diagonal is, as far as I can grep, unasked.** Low-cost, and it
would at minimum give a uniform language. `[Suggestion, not a result.]`

## 8. Flag summary — what I looked for and did not find

| flag class | result |
|---|---|
| proof of `N_sp ≤ poly(n)` uniformly in `m` | **none** |
| bound on ternary near-min-weight BCH codeword counts | **none** |
| closure of the residue | **none** — GG25/Yuan–Zhu/GGSW all stop at structured or random ensembles |
| contradiction of the fold bijection / (R8) / char-0 lift uniqueness | **none**; Sivek §5 *corroborates* |
| contradiction of the circle-domain rank-2 finding | **none** — no document treats the norm-one torus |
| working instance of an excluded tool class | **none.** Checked hardest on exponential sums, as instructed: Mansfield–Mudgal is incidence geometry (and lives in our `w=2` degenerate corner, already banked); Makarychev–Vyugin is Stepanov/Corvaja–Zannier curve descent; FKM is sheaf-theoretic and already inside our framework. **The degree/capacity dichotomy is untested by this cluster.** |

## 9. Actions

1. **Delete one of** `refs/2604.09724v1-1.pdf` / `refs/kambire_2604.09724.pdf` — byte-identical
   (MD5 `55a84dcdca00cd07581ef85c6bfde2d0`).
2. **Rename** `refs/c646596e9a2f991ea01a1249a0a28b33.pdf` → `refs/katz_ESDE_1990.pdf`.
3. **Refine** `conic_grid_bound.md` §98 / `conic_subgroup_problem.md`: the subgroup-curve
   [NOT FOUND] should become "needs Makarychev–Vyugin Thm 2 extended to `P(0,0) ≠ 0`", which is
   a specific and answerable external ask. **The `m ≥ 5` / dimension-≥2 [NOT FOUND] is
   unaffected.**
4. **Upgrade** `cluster_count_Nt.md` §105 (GGSW 2607.08516) from `[PLAUSIBLE, pending]` to
   `[VERIFIED on abstract]`; verdict unchanged.
5. **Record in `PROGRAM_sidon_primes.md` L6**: Kambiré constructs bad primes `p ≡ 1 (mod n)`,
   `p < n^A`, by quantitative Linnik — so L6 cannot be "the exceptional prime set is empty".
6. *(Optional)* consider FKM Def. 1.3 normality as an organising language for our diagonal.

*Not performed: items 1–5 touch files owned by other agents or high-traffic notes. Flagged
rather than edited.*
