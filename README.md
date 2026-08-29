# Proxigap

Lean 4 / mathlib formalization of the [Proximity Prize](https://proximityprize.org/)
challenges — the Ethereum Foundation's $1M open problems on list decoding and
(mutual) correlated agreement for Reed–Solomon codes — following the companion
paper [ePrint 2026/680](https://eprint.iacr.org/2026/680) (Arnon–Boneh–Fenzi,
`[ABF26]`; a copy lives at `2026-680.pdf`).

The project has three thrusts:

1. **Reference formalization.** Machine-checked statements of the definitions
   (Δ, Λ, ε_pg ≤ ε_ca ≤ ε_mca) and of the two boxed *grand challenges*, so
   that claimed resolutions and the conjectures deployed proof systems rest on
   have one unambiguous form. The field has repeatedly suffered "conjecture
   drift" (the BCIKS 8.4 / DEEP-FRI 2.3 / WHIR 4.12 capacity conjectures were
   all refuted in 2025–26 while systems cited them); a Lean statement is the
   antidote.
2. **Certified attack instances.** The known limitations (Table 1 of [ABF26])
   are, at concrete parameters, *finite decidable statements*. We verify them
   with `native_decide` certificates — starting with a toy field and scaling
   to the production fields (M31, QM31, BabyBear, Goldilocks, Koala Bear).
3. **Certified protocol attacks.** The code-level certificates compose upward:
   the batching IOR of [ABF26] Construction 6.9 (the BaseFold/WHIR core) is
   formalized, and a certified list/CA instance is turned into a machine-
   checked soundness break — an invalid instance the verifier accepts. Over
   𝔽₉₇ the certified soundness error is **1**.

## Notes navigation (for agents)

Research prose lives under `notes/` plus a few root markdown files. **Do not
treat every note as current.** Prefer 680 vocabulary; invent names only with
an explicit go-ahead. Authoritative glossary: [`map_680.md`](map_680.md)
§ Terminology policy.

### Start here (MCA / line-decoding program)

| Order | File | Role |
|---|---|---|
| 1 | [`map_680.md`](map_680.md) | 680 ↔ repo map + **terminology policy** (use this first) |
| 2 | [`objects.md`](objects.md) | Canonical objects, prize focus, ledgers (may still use legacy names) |
| 3 | [`lines_above_johnson.md`](lines_above_johnson.md) | Consolidated research note: dichotomy → line-decoding → \(\varepsilon_{\mathrm{mca}}\); reserve law §7.5 |
| 4 | [`bridging_lemma.md`](bridging_lemma.md) | Lemmas B1–B22 (line bridge + MDS-coset slices) |
| 5 | [`notes/CORPUS.md`](notes/CORPUS.md) | Full index of primers, lit sweeps, experiments |

**680 defaults (retired locals in parentheses):** line-decodable / collinearity of
proximates (\(N_t\) / “cluster” / “sporadic”); agreement set \(S\) (“adversarial
\(Z\)” / “persistent sector”); \(\varepsilon_{\mathrm{mca}}\) (\(\varepsilon_{\mathrm{ll}}\));
worst-case / average (“quenched” / “annealed” as primary jargon); structured vs
generic (“two-fluid” / condensate / gas); **reserve** \(H_2(\rho)/\log_2 q\)
(“floor” / “cliff”).

### Open kernels (prize-facing)

1. **Line-decoding numerator above Johnson** — bound non-collinear proximates /
   MDS-coset low weights of \(D=\mathrm{RS}+\langle f_2\rangle\) at constant rate
   (legacy \(N_t\); B21–B22 close mid-band / bounded-\(k\) \(W=2\) only).
   Attack: [`notes/Nt_attack.md`](notes/Nt_attack.md);
   pedagogy: [`notes/coset_Nt_geometry_primer.md`](notes/coset_Nt_geometry_primer.md).
2. **Lists on a fixed agreement set \(S\subset\mu_n\)** — beyond Johnson, worst-case
   \(S\) (fiber-aligned branch settled bad; open = non-aligned / good translate).
   Lit: [`notes/lit_sweep4_restricted_list_Z.md`](notes/lit_sweep4_restricted_list_Z.md).
3. **List grand challenge (independent)** — \(\Lambda_{\max}\le\mathrm{poly}\cdot A\) in the
   **open interior** of the reserve band (\(E_w\) max-fiber form). Boundary blowup = KKH;
   interior concentration **[NOT FOUND]**.
   Lit: [`notes/lit_sweep5_list_interior_maxfiber.md`](notes/lit_sweep5_list_interior_maxfiber.md).
   Gas-bound **methods** (√q-free structure+remainder): [`notes/lit_sweep6_structure_remainder_methods.md`](notes/lit_sweep6_structure_remainder_methods.md).
   Converged **energy / joint power-sum** kernel: [`notes/lit_sweep7_energy_powersum_kernel.md`](notes/lit_sweep7_energy_powersum_kernel.md).
   Sign-layer LO / fold decorrelation: [`notes/lit_sweep10_Littlewood_Offord_signlayer.md`](notes/lit_sweep10_Littlewood_Offord_signlayer.md);
   condensate counts + joint fold: [`notes/lit_sweep11_condensate_joint_LO.md`](notes/lit_sweep11_condensate_joint_LO.md);
   Stepanov/\(E(A)\) + claim audit: [`notes/lit_sweep12_Stepanov_E_collision.md`](notes/lit_sweep12_Stepanov_E_collision.md).

Almost-all generators already track the reserve via B8 + §7.5; the prize residue
is **worst-case** lines / sets \(S\). Target quantity is always
\(\varepsilon_{\mathrm{mca}}\) via Def. 4.21 → Thm. 4.22 — not a separate
line-annealed error.

### Other note clusters (secondary)

| Cluster | Entry | When to open |
|---|---|---|
| Primers (680 language) | [`notes/primer_approach_680.md`](notes/primer_approach_680.md) | Teaching MCA → counting |
| Citation graph | [`notes/literature.md`](notes/literature.md) | Who cites whom; gaps |
| Lit sweeps | `notes/cluster_count_Nt.md`, `lit_sweep3_*`–`lit_sweep7_*` | [NOT FOUND]s; #7 = energy / joint power-sum kernel |
| Fold / IRS identity | [`notes/rung_theorem.md`](notes/rung_theorem.md) + `Proxigap/Rung.lean` | Descent / even-odd split |
| Energy / admissibility | `notes/first_principles_*`, `physics_primer_*`, submission drafts | Additive-energy / STARK-prime track (parallel; not the MCA line kernel) |
| Experiments | `experiments/verify_B*.py`, `midW_coset_census.py`, `leader_genericity_census.py` | Small-field checks for B-lemmas |

### Lean hooks for the note program

| Module | Ties to |
|---|---|
| `Proxigap/LineDecoding.lean` | LineKernel → `MCAErrorLE` (B1–B10 bridge) |
| `Proxigap/ListToMCA.lean` | List counterexamples ⇒ MCA lower bounds (GYXK; not prize \(\varepsilon_{\mathrm{mca}}\) on fixed smooth \(\mathcal L\)) |
| `Proxigap/Rung.lean` | Fold identity `agr = 2·agr⁽²⁾ + S` |
| `Proxigap/Moments.lean` | Average list moments (Eli57 / 680 Lem. 3.7–3.8) |

Full module table below. Index of all notes: [`notes/CORPUS.md`](notes/CORPUS.md).

## Build

```sh
elan default stable   # or any toolchain matching lean-toolchain
lake exe cache get    # fetch prebuilt mathlib
lake build
```

## Module map

| Module | Contents | Status |
|---|---|---|
| `Proxigap.Basic` | Δ, Δ_T, δ-close, (S,δ)-close, pair/interleaved variants (Def. 2.3, Sec. 1); counting lemmas; bridge lemma `closeTo_iff_exists_sClose` | ✅ proved |
| `Proxigap.Code` | interleaved code C^{≡m}, list size Λ(C,δ,f), `RSCode`, smooth domains (Def. 2.8–2.12) | ✅ proved |
| `Proxigap.Agreement` | ε_pg / ε_ca (Def. 4.1, with proximity loss) / ε_mca (Def. 4.3) + attack interfaces; **Fact 4.5** (both halves) and **Lemma 4.16** (unconditional MCA lower bound) | ✅ proved |
| `Proxigap.Challenges` | ε* = 2⁻¹²⁸, `MCABoundHolds`, `ListBoundHolds`, and the two grand-challenge answer predicates | ✅ builds |
| `Proxigap.KKH` | **Lemma C.1** (KKH attack template), vanishing-polynomial toolkit, **Lemma C.5 engine**, **Corollaries C.6 and C.7** (antipodal, via transversal), common-sum case — all proved, **no `proof_wanted` remain** | ✅ proved |
| `Proxigap.Instances.F97` | concrete attacks over 𝔽₉₇ by `native_decide`: ε_ca = 1 headline, `listSize_ge_136`, `listSize_ge_56_antipodal` (exercises C.7), and **`batch_soundness_one`** — the certified Construction 6.9 protocol break (soundness error 1) | ✅ proved |
| `Proxigap.Cartography` | certified near-capacity **tower** over 𝔽₁₉₃: rungs s=4,8,16,32 with list `(s/2 choose s/4)` at gap `1/s` below capacity — culminating in **12870 > \|𝔽\|** codewords at 1/32 below capacity | ✅ proved |
| `Proxigap.Johnson` | **worst-case combinatorial Johnson bound** (Cassuto–Bruck Thm 1): `johnson_card_bound` (agreement-matrix double count + Cauchy–Schwarz, sqrt-free) and `johnson_listBound` — `\|Λ\| ≤ (δ_min−δ)/((1−δ)²−(1−δ_min))`, a constant, for `δ < J(δ_min)`. The rigorous **lower envelope** for δ* | ✅ proved |
| `Proxigap.Bracket` | ties both envelopes to `RSCode`: MDS min-distance (`RSCode_relDist_ge`) fed into the Johnson bound gives `johnson_RS_listBound`, the lower envelope `δ* ≥ J(δ_min)` as a theorem about Reed–Solomon codes; docstrings identify the upper edge `capacity − Θ(1/log\|𝔽\|)` with list-decoding capacity `δ_LDC = H_q⁻¹(1−ρ)` | ✅ proved |
| `Proxigap.CurveDecoding` | degree-`ℓ` curves generalizing lines (`ℓ = 1`); the [GGSW26] curve-decodability framework — `curveEval`, `curveCloseFrac`, and the proved `ℓ = 1` sanity check that curves recover the line-based proximity gap. The GGSW **near-capacity** bounds are for subspace-design/random codes, **not** smooth-domain plain RS, so nothing here raises the bracket; the unique-decoding half is proved downstream | ✅ proved (defs + ℓ=1) |
| `Proxigap.CurveAgreement` | **unique decoding for curves.** Curve correlated agreement with *no proximity loss* — `curveCAErrorLE_ud_sharp : ε_ca^{(ℓ)}(C,δ,δ) ≤ ℓ·(⌊δn⌋+1)/\|F\|` for `(ℓ+2)δ < δ_min` — via Lagrange interpolation in the challenge variable, the intersection of `ℓ+1` agreement sets, and an incidence double count (`card_fold_curve_close_le_sharp`); hence the honest curve dichotomy `curvePGErrorLE_ud_sharp`. The coarser `ℓ·n/\|F\|` form ([BCIKS20] Thm 1.5's shape) is kept alongside. At `ℓ = 1` this **sharpens `ProximityGap`**: `caErrorLE_ud_noloss(_sharp)` (equal radii) and `pgErrorLE_ud(_sharp)`, neither of which followed from RVW | ✅ proved |
| `Proxigap.CurveProtocol` | curve-batched Construction 6.9 — `CurveValid`, `curveWinningFrac`, `CurveBatchSoundnessLE/GE`. **Upper**: `ℓ·(⌊δn⌋+1)/\|F\|` at `δ < δ_min/(ℓ+2)` (`curveBatchSoundnessLE_of_ud_sharp`), on every smooth domain (`curveBatchSoundnessLE_smoothDomain_sharp`). **Lower**: `curveBatchSoundnessGE_of_roots` — a claim polynomial with `ℓ` roots is accepted `ℓ` times, so the factor `ℓ` is real. Cards: `F97` at `ℓ = 2, 3` (`12/97`, `15/97`), **`KoalaBear.curve_batch_soundness_fold16_sharp`** = one FRI round at folding factor 16, error `60/q ≈ 2⁻²⁵` | ✅ proved |
| `Proxigap.Domain.CurveCard` | the curve card landed on the `Smooth` structure (`Smooth.curveBatchSoundnessLE_uniqueDecode`), plus `F97_pts_eq` / `F97_L_isSmoothDomain`: `Instances.F97.L` and `Domain.F97.pts` are the same order-32 subgroup, so the 𝔽₉₇ cards are certified **smooth-domain** cards. First contact between the protocol layer and `Domain/`.  Also the `δ_min/2` cards on `μ_{2^v}`: `Smooth.curveBatchSoundnessLE_fullRadius`, `Smooth.batchSoundnessLE_fullRadius`, `Smooth.caErrorLE_fullRadius`, `Smooth.pgErrorLE_fullRadius` | ✅ proved |
| `Proxigap.FormalBW` | the square Berlekamp–Welch matrix over `𝔽[Z]`: `natDegree_det_le_of_cols` (determinant degree from a designated set of heavy columns), `bwMatrix` and its kernel dictionary, `deg_Z det ≤ ℓ(t+1)` and the same for every adjugate entry, and `exists_kernel_of_det_eq_zero` | ✅ proved |
| `Proxigap.CurveUniqueDecoding` | **curve correlated agreement at the full unique-decoding radius `δ_min/2`.** `exists_curve_correlated_agreement`: for `k + 2t ≤ n` and more than `(k+2)·ℓ(t+1) + ℓ` challenges folding to at most `t` errors (`t` attained), all `ℓ+1` coefficient words agree with one codeword tuple off `≤ t` positions. **No factor `ℓ` in the radius** — the folding factor is paid for in the constant only. One row short of square, squared up by a *duplicated row* (so `det = 0` is free); corank is exactly `1` at the challenge attaining the maximum error count, so no pigeonhole is needed | ✅ proved |
| `Proxigap.CurveUDCard` | the `δ_min/2` card for `RS[𝔽,L,k]`: `card_le_of_forall_curveCloseTo_uniqueDecode`, `curveCAErrorLE_uniqueDecode`, `curvePGErrorLE_uniqueDecode`, `curveBatchSoundnessLE_RS_fullRadius`, and `radius_of_lt_half` (the hypothesis `k + 2⌊δn⌋ ≤ n` **is** `δ < δ_min/2`). At `ℓ = 1` this is the **line** chain at `δ_min/2`: `caErrorLE_RS_fullRadius` (equal radii, no proximity loss), `pgErrorLE_RS_fullRadius`, `batchSoundnessLE_RS_fullRadius` — Construction 6.9 above the `δ_min/3` band of `ProximityGap`. Cards: **`KoalaBear.curve_batch_soundness_fold16_fullRadius`** (folding factor 16 at `δ = 1/4`, more than **8×** the elementary card's `δ_min/17`, error `32685/q ≈ 2⁻¹⁶`), **`KoalaBear.batch_soundness_fullRadius`** (two words at `δ = 1/4`, 48% past `δ_min/3`, `2179/q ≈ 2⁻²⁰`), **`F97.batch_soundness_above_third`** (`k = 4`, `δ = 1/3 > δ_min/3`, `67/97`). Constant `O(ℓke)`, so weak over small fields | ✅ proved |
| `Proxigap.CurveSharpLimit` | **the sharp constant `ℓ(⌊δn⌋+1)` does not survive to `δ_min/2`** — a machine-checked counterexample on the smooth domain `μ₄ ⊆ 𝔽₉₇` at `k = 2`, `δ = 1/4`. `δ < δ_min/2 = 3/8` (inside the full radius) but `(ℓ+2)δ = 3/4 = δ_min` (just outside the elementary band); the tuple `u₀=(0,0,0,1)`, `u₁=(0,0,1,1)` is **far** yet **four** challenges carry the curve into the code, against `ℓ(⌊δn⌋+1)=2`. `sharp_constant_fails_at_full_radius`, `curveCAErrorGE_four`. The error position *moves with the challenge*, which is what a fixed codeword curve cannot do — so the `k`-factor of `CurveUDCard` is not pure slack. Standard axioms, no `native_decide` | ✅ proved |
| `Proxigap.BerlekampWelch` | **Berlekamp–Welch correctness, field-generically** — `IsBW`, the locator pair, and `bw_cross` (any two BW pairs cross-multiply, needing only `dN + e < \|pts\|`), hence `bw_eq_mul_of_locator` (a decodable word forces every BW pair to decode) and `bw_eq_bwLocator_mul` (**the BW kernel has dimension `e − t + 1`**, `t` = true error count). Not in mathlib. The prerequisite for the `δ_min/2` route of [BCIKS20] §4.3, now carried out in `CurveUniqueDecoding`; see `notes/DELTA_MIN_HALF_REACHED_20260829.md` | ✅ proved |
| `Proxigap.CorankOne` | `adjugate_ne_zero_of_ker_le_one`: a square matrix over a field whose kernel is at most one-dimensional has a **nonzero adjugate** — i.e. some `(n−1)×(n−1)` minor is nonzero. Mathlib has the easy direction (`Matrix.exists_mulVec_eq_zero_iff`) but nothing relating rank to minors; this is what turns `det = 0` into a kernel vector with *controlled entry degrees*. Proved by a hyperplane argument, no submatrix bookkeeping | ✅ proved |
| `Proxigap.ListToMCA` | [GYXK26](https://arxiv.org/abs/2607.10572) list near `y` ⇒ `MCAErrorGE`. Proved: append + spike, collision averaging `exists_eval_spread`, `mcaErrorGE_of_rs_append_spread`, same-length puncture-and-append `exists_mcaErrorGE_of_rs_puncture_append`. Does **not** pin prize `ε_mca` on a fixed smooth domain | ✅ append + puncture |
| `Proxigap.Moments` | list size as a **partition function**: first/second-moment identities, average-case union bound, and the **second-moment method** (`paley_zygmund`). Average scaffold; worst-case bridge to δ* is open | ✅ proved |
| `Proxigap.LineDecoding` | dichotomy bookkeeping → `LineKernel` → `MCAErrorLE` (680 Def. 4.21 / Thm. 4.22 packaging); sharp constants; scalar lines \(1/q\) | ✅ proved |
| `Proxigap.EnergyIdentity` | exact identity `E⁺(μ_s) = 3s²−3s + 24s·V₄`: defs + `T=T_triv+T_acc` + `|T_triv|=2s−3` + scaling `E⁺=s²+s·T` + boxed form under `GenericStabilizer` (**0 `sorry`**) | ✅ proved |
| `Proxigap.Rung` | fold / two-word descent identity (`notes/rung_theorem.md`): pair split + coefficient split `c(x)=q₀(x²)+x·q₁(x²)`, fiber trichotomy `fiberAgr_trichotomy`, square-domain census, and the main **`rung_agr`** `agr(c,r) = 2·agr⁽²⁾ + S` on an `EnergyDomain` (char ≠ 2), plus even-word corollary `rung_agr_evenWord_evenSector` (**0 `sorry`**). **Out of scope:** per-rung `S`-sector bounds; FFT-decimation iteration | ✅ proved |
| `Proxigap.EnergySumset` | energy→sumset bridge: `additiveEnergy = Finset.addEnergy` + Cauchy–Schwarz `|G|⁴ ≤ \|G+G|·E⁺(G)` (pairwise distinct-sums lower bound). **Honest scope:** `r=2` only; `r`-fold coverage for full KKH/admissibility is not proved here | ✅ proved |
| `Proxigap.Attack` | **Lemma 6.12** (`winning_set_lower_bound`): a full pair list `Λ` with `0 < \|Λ\| < \|𝔽\|` yields an invalid instance won on `≥ \|𝔽\|·\|Λ\|/(\|𝔽\|+2\|Λ\|)` challenges; built from linear-functional kernel counting + **Claim B.1** (averaging + Cauchy–Schwarz) applied twice | ✅ proved |
| `Proxigap.Protocol` | **Construction 6.9** batching IOR: relations `Rel1Mem`/`PairValid`, `winningFrac`, `BatchSoundnessGE`; **Lemma 6.13** (`batchSoundnessGE_of_line`) and **Lemma 6.12** in soundness-error form (`batchSoundnessGE_of_pairList`); the RS encoder `RSEnc` as a linear map with image `= RSCode` | ✅ proved |
| `Proxigap.Instances.KoalaBear` | certified list blow-up over the Koala Bear prime `q = 2³¹−2²⁴+1` (the [ABF26] §6.4 base field), rate exactly 1/2: `(128 choose 64) ≈ 2¹²⁴` codewords at `δ = 1/2` (C.6), folded/antipodal rungs, and `exceeds_challenge_budget` (`q⁶ < 2¹²⁸·(128 choose 64)` via the central-binomial bound) | ✅ proved |
| `Proxigap.ParameterCard` | **two-sided parameter cards** (safe dual of the attack ladder): below Johnson, `\|Λ\|` is a field-independent constant and `ListBoundHolds ρ m δ ε*` for **every** interleaving `m` (`listChallenge_holds_interleaved`); protocol dual includes `winningFrac ≤ lineCloseFrac` and `batchSoundnessLE_of_ca_unique` (equal-threshold CA + list-uniqueness → `ε + 1/\|F\|`); concrete F97 list card `≤12` at `δ=2/5` vs `≥136` at `δ=5/8` | ✅ proved |
| `Proxigap.ProximityGap` | **protocol soundness number** below unique decoding: RVW half-threshold CA `ε_ca(C,δ,2δ)≤1/\|F\|`, composition to `BatchSoundnessLE` with `ε=(n+1)/\|F\|` at `δ<δ_min/3`, and `F97.batch_soundness_uniqueDecode` at `δ=1/5`. Sharpened to `n/\|F\|` (and equal radii) by `CurveAgreement`; the **radius** is extended to `δ_min/2` by `CurveUDCard.batchSoundnessLE_RS_fullRadius` at a worse constant. **Honest scope:** not Johnson−η / near-capacity PG | ✅ proved |
| `Proxigap.Interleaving` | elementary transfer `Λ(C^{≡m},δ) ≤ Λ(C,δ)^m` (row-domination + product injection). **Honest scope:** easy exponent-`m` bound; the load-bearing safe verdict (same Johnson constant, independent of `m`) lives in `ParameterCard`; GGR11 / Lemma 2.10 covering argument not claimed | ✅ proved |
| `Proxigap.Interface` | seam to the admissibility track: `batchSoundnessGE_one_of_caError` (any `ε_ca=1` ⇒ Construction 6.9 soundness error 1) and **conditional** `KoalaBear.batch_soundness_one_of_ca`. **Honest scope:** zero-glue landing pad — does *not* discharge the production CA certificate | ✅ proved |

**Axiom audit** (`#print axioms`): `kkh_ca_lower_bound`, `mcaError_ge_of_linear`,
`caErrorLE_of_mcaErrorLE`, `pgErrorLE_of_caErrorLE`, `winning_set_lower_bound`
(Lemma 6.12), the `Protocol` layer, `ProximityGap` (RVW / UD protocol card)
and the whole curve chain (`curveCAErrorLE_ud`, `curvePGErrorLE_ud`,
`curveBatchSoundnessLE_of_ud`, `curveBatchSoundnessGE_of_roots`,
`curveBatchSoundnessLE_smoothDomain`, `Domain.F97_L_isSmoothDomain`,
and every `_sharp` variant), and the whole `δ_min/2` chain
(`exists_curve_correlated_agreement`, `exists_curve_correlated_agreement_of_close`,
`card_le_of_forall_curveCloseTo_uniqueDecode`, `curveCAErrorLE_uniqueDecode`,
`curvePGErrorLE_uniqueDecode`, `curveBatchSoundnessLE_RS_fullRadius`,
`Domain.Smooth.curveBatchSoundnessLE_fullRadius`, the `ℓ = 1` line
specializations `caErrorLE_RS_fullRadius`, `pgErrorLE_RS_fullRadius`,
`batchSoundnessLE_RS_fullRadius`, and the refutation
`Mu4.sharp_constant_fails_at_full_radius`)
use only `propext`, `Classical.choice`, `Quot.sound`.  The 𝔽₉₇ headline, the
protocol break `batch_soundness_one`, and `F97.batch_soundness_uniqueDecode`
additionally trust the compiler for their `native_decide` certificates; the
Koala Bear instance for its own. `Proxigap.EnergyIdentity` has **zero**
`sorry`s (trivial-count and scaling bijections discharged); the rest of the
library likewise has none.

Notes recorded while formalizing:
- Lemma 4.16's information-set/Singleton-bound argument can be replaced by a
  direct minimum-distance argument (any coordinate set of size `n − r` works);
  the Lean proof does so, adding only the implicit hypothesis `δ ≤ 1`.
- Kambiré (arXiv:2604.09724) has a benign slip in the CA-failure step
  ("at most k roots" should be "(r−1)m roots"); the formal proof uses the
  correct bound, which still beats the `r·m` agreement.
- In Lemma C.5's list bound, distinctness of the codewords `u_S` does not
  need distinctness of vanishing polynomials: the agreement set of `u_S`
  with `f` is exactly `ψ^{-1}(S)`, so `S` is recoverable by sampling one
  fiber point per subgroup element. C.7's `k ≤ r·m` upper constraint is
  also unnecessary for the pure list-size claim.
- Corollary C.7 needs odd characteristic (antipodal pairs `{α, −α}` have
  size 2). The proved form takes an explicit transversal `P` with
  `P ⊔ (−P) = G`; then `|P| = s/2` is derived, negation-closed subsets have
  sum 0 for the structural reason `2·Σ = 0`, and the count `(s/2 choose r/2)`
  follows by recovering `T = S ∩ P`. Concrete instances discharge the
  transversal hypotheses by `native_decide`.

**Exact subset-sum law (computational finding, 2026-07-16).** For a
power-of-two multiplicative subgroup `G` of order `s` in a large field, the
number of *distinct subset sums* is exactly **3^(s/2)** — verified for
s = 4,8,16 (→ 9, 81, 6561). Reason: `G` is a union of `s/2` antipodal pairs
`{α,−α}`, each contributing independently one of `{−α, 0, +α}`. This
**de-conjectures** the BCIKS admissibility question for the power-of-two
case: the KKH/C.7 subset-sum count is not conjectural but exactly `3^(s/2)`,
reaching `|F|` at `s ≈ 1.26·log₂|F|`. Consequence: over power-of-two smooth
domains the near-capacity list blow-up is unconditional. Small-case
cartography (p=193, n=16) shows lists stay *small* (=2 for structured words)
through the Johnson–capacity gap and blow up only near capacity — evidence
that **δ\* ≈ capacity − Θ(1/log n)**, not Johnson. See `scratchpad/` notes.

## The 𝔽₉₇ pilot instance

`RS[𝔽₉₇, ⟨28⟩, 10]`: smooth domain of size n = 32 (order-2⁵ subgroup),
ψ(x) = x² two-to-one onto G = ⟨8⟩ of order 16, attack parameters r = 6,
δ = 1 − r/s = 5/8. Machine-checked facts:

- the 6-subset sums of G cover **all 97 field elements**
  (`badSums_eq_univ`) — so via Lemma C.1 every γ is a bad challenge:
  ε_ca(C, 5/8) = 1;
- δ = 5/8 is strictly **above the Johnson radius** ≈ 0.470
  (`johnson_lt_delta`, a real-arithmetic proof, no `sorry`);
- 136 subsets share sum 0 (`zeroSum_count`), and `listSize_ge_136` **proves**
  ≥ 136 > 97 = |𝔽| codewords at radius 5/8 around a single word — a
  machine-checked instance of "list size exceeds field size above Johnson".

Toy field, so no "sufficiently large field" conjecture is touched — but the
certificate skeleton is parameter-generic.

## From certificate to certified protocol break

The code-level facts above compose into an attack on an actual proof system.
`Proxigap.Protocol` formalizes [ABF26] Construction 6.9 — the linear-batching
IOR underlying BaseFold/WHIR: a prover committed to `f₁, f₂` claiming linear
values `μ₁, μ₂` of their messages, a verifier that samples `γ ← 𝔽` and checks
`f₁ + γ·f₂` against `μ₁ + γ·μ₂`. `BatchSoundnessGE` is the attack predicate —
an *invalid* instance accepted on an ε-fraction of challenges — and two lemmas
supply ε:

- **Lemma 6.13** (`batchSoundnessGE_of_line`): a line far from `C^{≡2}` whose
  every combination is close to `C` breaks soundness with the trivial instance
  `v = 0, μ₁ = μ₂ = 0`. No list-size cap.
- **Lemma 6.12** (`batchSoundnessGE_of_pairList`, via `Attack`): a full pair
  list `Λ` with `0 < |Λ| < |𝔽|` gives an invalid instance won with probability
  `≥ |Λ|/(|𝔽| + 2|Λ|)`.

The RS encoder `RSEnc` (a genuine `LinearMap`, image `= RSCode`) transfers the
`native_decide` code certificates into the encoder language. The payoff,
`F97.batch_soundness_one`: for Construction 6.9 over `RS[𝔽₉₇, L, 10]` at
δ = 5/8 (above Johnson), the **soundness error is 1** — an invalid committed
pair the verifier accepts on *every* challenge. This lifts "list size exceeds
field size above Johnson" to "the batching protocol is unsound at these
parameters", machine-checked end to end.

## Roadmap

1. ~~Prove `kkh_ca_lower_bound` (Lemma C.1)~~ — **done**.
2. ~~Prove Lemma 4.16 (`mcaError_ge_of_linear`)~~ — **done**.
3. ~~Corollary C.6 + list-decoding engine~~ — **done** (the engine
   `kkh_list_lower_bound_of_head` proves Lemma C.5's essence; injectivity of
   `S ↦ u_S` turned out to be purely combinatorial — the agreement set is
   exactly `ψ^{-1}(S)` — no polynomial-uniqueness machinery needed). Open:
   C.7's antipodal pair-partition count (`proof_wanted`, needs char ≠ 2).
4. **Production-field certificates.** Started (`Proxigap.Instances.KoalaBear`):
   the [ABF26] §6.4 base field `q = 2³¹−2²⁴+1` is certified at rate 1/2 —
   `(128 choose 64)` codewords at δ = 1/2, exceeding the grand-challenge budget
   `2⁻¹²⁸·q⁶`. The list-decoding route (C.6/C.7) needs no subset-sum
   enumeration and avoids the `(s choose r)` counting problem. Remaining:
   M31 = 2³¹ − 1, QM31 ≈ 2¹²⁴, BabyBear, Goldilocks, and the ε_ca side over
   these fields (blocked as in [ABF26] §6.4 — no large family ℱ with large Λ_ℱ
   is known there).
5. ~~Certified cartography~~ — **done** (`Proxigap.Cartography`): the
   near-capacity **upper envelope** `δ*(ρ) ≤ capacity − Θ(1/log|𝔽|)`.
6. ~~Worst-case Johnson bound~~ — **done** (`Proxigap.Johnson`): the
   rigorous **lower envelope** `δ*(ρ) ≥ J(δ_min)` — lists stay a constant
   size below the Johnson radius (`johnson_listBound`), proved from scratch
   via the Cassuto–Bruck double-count (no Guruswami–Sudan decoder needed).

**Both envelopes are now machine-checked**, bracketing the open δ*:

      J(δ_min) ≤ δ*(ρ) ≤ capacity(ρ) − Θ(1/log|𝔽|).

Pinning δ* inside this bracket remains the open research problem — its
resolution does not yet exist to formalize (see the second-moment / `E[Λ²]
= Q(G)` reduction in `notes/`).
7. ~~Certified protocol attack~~ — **done** (`Proxigap.Protocol`,
   `F97.batch_soundness_one`): [ABF26] Construction 6.9 formalized, Lemmas 6.12
   and 6.13 proved, and a code-level certificate lifted to a machine-checked
   soundness break (error 1 over 𝔽₉₇). Next: lift the attack to the interleaved
   codeword-pair language, and compose the Koala Bear list certificate through
   Lemma 6.12 once an ε_ca instance for it exists.
8. ~~Parameter cards (safe side)~~ — **done** (`Proxigap.ParameterCard` +
   `Proxigap.ProximityGap`): below Johnson the list-decoding grand challenge
   *holds* (`ListBoundHolds ρ m δ ε*` for every `m`); F97 two-sided list card
   (`≤12` below J / `≥136` above J). Protocol dual: `winningFrac ≤ lineCloseFrac`
   bridge plus a concrete **unique-decoding** soundness number
   `BatchSoundnessLE … ε=(n+1)/|F|` at `δ < δ_min/3` (RVW; F97 card at `δ=1/5`).
   Johnson−η / near-capacity PG remain open. Seam to production breaks:
   `Proxigap.Interface` (conditional on CA).
9. **Upstream** (on hold until approved) definitions to [ArkLib](https://github.com/Verified-zkEVM/ArkLib)
   (EF's Verified-zkEVM formalization of FRI/STIR/WHIR), where they can anchor
   protocol soundness statements with the open conjectures as named axioms.

## Blocked and open topics

An honest account of what stands between the current state and a full
resolution. **Blocked** = cannot be formalized now (no proof exists, or an
external result is missing); **open** = doable, just not done.

### Blocked (no proof to check yet)

- **The prize itself — worst-case δ\* inside the bracket.** Pinning δ* in
  `[J(δ_min), capacity − Θ(1/log|𝔽|)]` is the open *research* problem; Lean
  checks proofs, and this one does not exist. The likely answer is
  δ\* = δ_LDC = H_q⁻¹(1−ρ), but the matching worst-case *upper* bound on the
  list in the gap is unproved. This is the one blocker that is not ours to
  remove — it needs a mathematical advance first.
- **Production-field CA / protocol break (Koala Bear, M31, …).** We have the
  *list-decoding* certificate over Koala Bear (`Instances.KoalaBear`:
  list > budget at δ = 1/2), the *safe* list verdict below Johnson for every
  `m` (`ParameterCard.listChallenge_holds_interleaved`), and the
  zero-glue seam (`Interface.batchSoundnessGE_one_of_caError` /
  `KoalaBear.batch_soundness_one_of_ca`). What is still missing is the
  correlated-agreement certificate itself, so the `F97.batch_soundness_one`-style
  protocol break does not yet transfer to a production field. Root cause is
  external: [ABF26] §6.4 notes Lemma C.1 needs a large family ℱ with large
  `Λ_ℱ`, and none is known for these smooth-domain prime fields (BCHKS
  admissibility, Conjecture 1.12 — the subject of the additive-energy notes in
  `notes/`). `EnergySumset` supplies only the pairwise (`r=2`) Cauchy–Schwarz
  end of that bridge. Blocked until either an admissibility instance is proven
  or a large ℱ is exhibited — then `Interface` completes the break with no
  extra glue.
- **Near-capacity / Johnson−η protocol soundness number.**
  Unique-decoding RVW card (`ProximityGap`: `ε = (n+1)/|F|` at `δ < δ_min/3`)
  is in. Turning `winningFrac ≤ lineCloseFrac` into a concrete ε up to
  Johnson−η or near capacity still needs a proximity-gap bound for
  smooth-domain RS in that window — open; we deliberately do not fabricate
  a constant there.
- **`native_decide` at deployed scale.** Certificates over a realistic domain
  (`n = 2¹⁸`, full field) exceed memory: `Finset.decidableBAll` at large
  `ZMod` moduli costs ~5 GB to native-compile (see
  `memory/proxigap-build-environment`). Worked around with small `n` +
  filter-count statements, but a *full-scale* certificate needs kernel-level
  `decide` or a verified external counter — not feasible in this environment.

### Open (doable, not yet done)

- **BCIKS/BCHKS proximity gap up to Johnson−η.** Equal-threshold CA with
  `|S| ≤ n` (or Cor 1.4 with slack BW + Polishchuk–Spielman) at
  `δ < J−η` — next rung after the RVW unique-decoding card.
- **Interleaved lift of the *attack*.** List-side interleaving is done
  (`ParameterCard` same-constant Johnson; `Interleaving` elementary `L^m`).
  The *powers-of-one-challenge* lift is now done in both directions
  (`CurveProtocol`, arity `ℓ+1`, upper and lower bounds).  What remains is
  `Attack`'s winning-set bound (Lemma 6.12), still stated for a codeword
  *pair* `(f₁, f₂)`: generalize it to `m` **independent** challenges and the
  interleaved metric.
- **The sharp constant at the full radius.**  The *radius* question is
  closed: `CurveUniqueDecoding` / `CurveUDCard` reach `δ < δ_min/2` for every
  arity `ℓ` (`notes/DELTA_MIN_HALF_REACHED_20260829.md`).  What is open is
  the *constant* there.  The proved value is `(k+2)·ℓ(e+1) + ℓ`.  The target
  is **`O(ℓ·n)`** ([BCIKS20] Thm 1.5's shape) — **not** the elementary
  `ℓ(e+1)`, which `Proxigap.CurveSharpLimit` **refutes** above the elementary
  band.  Exhaustive search (`experiments/curve_sharp_constant_limit.py`)
  shows `ℓ(e+1)` is attained exactly when `(ℓ+2)δ < δ_min` and is exceeded
  immediately outside it, at `≈ ℓn`.  Closing the gap means removing the
  factor `k+2` — the interpolation nodes a challenge must see simultaneously
  in the readout.
- **Koala Bear through Lemma 6.12.** `batchSoundnessGE_of_pairList` needs
  `0 < |Λ| < |𝔽|`; the Koala Bear list is `≫ |𝔽|`, so it cannot feed 6.12
  directly (F97 used the size-uncapped Lemma 6.13 route). A protocol break
  there needs either a CA certificate (see blocked, above — `Interface` is
  ready) or a size-`(|𝔽|−1)` sublist argument that preserves invalidity — an
  open design question.
- **Multi-round soundness.** Only the single-round Construction 6.9 is
  formalized. Composing rounds (the full FRI/WHIR folding, Construction 6.2)
  to an end-to-end soundness error is a larger open target.
- **The average→worst-case list bridge.** `Moments` (average second moment) and
  `EnergyIdentity` (`E⁺(μ_s) = 3s²−3s+24s·V₄`) / `EnergySumset` (pairwise
  `|G+G|`) are ends of that reduction; connecting them into a worst-case list
  bound — and lifting pairwise sums to `r`-fold coverage — is the analytic
  core the research notes are circling (`notes/`).
- **GGR11 / Lemma 2.10 for general codes.** The covering-argument form of
  interleaving (exponent independent of `m` without using MDS distance) is
  flagged open in [ABF26] §7; our RS-specific same-constant bound does not
  settle it.
- **Quantum.** No formal quantum model in the repo; the Grover-grinding
  security analysis is prose only. Formalizing a QROM grinding bound is
  out-of-scope but noted.

### Coordination

The repo is developed by parallel sessions in one worktree; commit only your
own files (`git add <file>`) to avoid entangling an in-flight lint/research
pass. See `memory/proxigap-build-environment` for the OOM limits and the
targeted-import baseline.

## Trust notes

- `native_decide` certificates trust the Lean compiler (not just the kernel).
  Kernel-only `decide` is feasible for the 𝔽₉₇ facts but slow; production-
  field instances will need compiled evaluation regardless.
- Prize rules: peer-reviewed publication required; formal verification
  encouraged; partial results eligible; AI-assisted work allowed if
  human-verified.
