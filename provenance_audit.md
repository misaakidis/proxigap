# Provenance & transfer audit of the prize spine

*2026-07-19. Every definition, lemma, and math object on the **prize-relevant
spine** — the machine-checked Lean formalization plus the canonical list/MCA
objects — traced to its academic source, with a verdict on whether the transfer
is faithful **(a)** to the source paper as written and **(b)** to the prize
challenge as stated in ePrint 2026/680.*

Scope agreed with the user: the Lean formalization (`Proxigap/*.lean`) and the
canonical prize objects (E_w max-fiber, the MCA→list reduction, the
interior/majorization theorem, the boundary/rigidity/condensate work, the
capacity-failure lineage). Excludes the retracted/exploratory notes and the
unrefereed `rs-mca/` drafts.

**Method.** Load-bearing external papers were downloaded to `refs/` and read in
full (theorem-by-theorem); the prize statements were re-read directly from
`2026-680.pdf`; three Cloudflare-gated ePrints were verified via their abstract
pages (flagged below, PDFs not stored). Verdict tags: **✓ faithful** ·
**✓ correct-verdict** (the corpus's own "does/doesn't transfer" call is right) ·
**⚠ imprecise** (substance right, citation wording off) · **✗ error** ·
**[unverified-this-pass]** (cited, plausible, PDF not read here).

Complements — does not replace — `lean_definitions_audit.md` (object-level
680 audit) and `notes/core_object.md`/`notes/literature.md` (the corpus's own
citation neighbourhood). This file adds independent source-reading and a
transfer verdict per object.

---

## 0. Headline findings (act-on-able)

1. **✗ One misattribution, now fixable.** `list_challenge_680.md` §5 wrote
   "**Karppinen–Kopparty–Hariharan**-type counterexamples" for **KKH**. The
   paper KKH / 2026/782 is **Krachun–Kazanin–Häböck**, *Failure of proximity
   gaps close to capacity* — correctly named everywhere else in the corpus
   (`proximity_prize_report.md`, `minimal_reading_list.md`,
   `prize_face_hamming_agreements.md`, `KKH.lean`, `submission_*`). A single
   stray expansion of the acronym. **Corrected in this pass.**

2. **⚠ Mansfield–Mudgal citation is notation-conflated.** The corpus writes the
   w≥2 second moment as "`J_s ≪ s^{2s−2−1/9}`". The actual paper
   (arXiv:2310.02950, *A Quadratic Vinogradov Mean Value Theorem in Finite
   Fields*) proves `J_s(A) ≪ |A|^{2s−2−1/9}` where **`s` is the number of
   variables (the moment order) and `A ⊆ F_p` is an arbitrary set** — it is not
   a roots-of-unity theorem and `s` is not a subgroup size. Instantiating
   `A = μ_s` (a subgroup is a set) at arity `m` gives `J_{m,2}(μ_s) ≪ s^{2m−2−1/9}`
   in the boundary regime `|μ_s| = s ≲ √p`. So the **substance transfers** (a
   1/9-power-saving second moment for the w=2 fiber, boundary regime, average
   not max — and the corpus correctly labels it a *second moment*), but the
   one-symbol form overloads `s`. Recommended wording noted in §6.

3. **Refinement: the antipodal condensate structure is Lam–Leung, not Sivek.**
   For n = 2^v, Sivek's Thm 2 gives only the *even-size* characterization of
   distinct-root vanishing subsets; the *"union of antipodal pairs" structure*
   comes from Lam–Leung (Main Thm / kernel Thm 2.2, relation `1+ζ_2 = 0`). Cite
   both, but attribute size→Sivek, structure→Lam–Leung.

4. **Everything else on the spine checks out.** The Lean reduction objects are
   faithful to 680 (independently re-confirmed against the PDF); the two
   "nearest neighbour" number-theory papers (Zhu–Wan, Göttig–Pérez–Privitelli)
   and the capacity result (Brakensiek–Gopi–Makam) are correctly judged by the
   corpus to **not** transfer to μ_{2^v}; the capacity-failure lineage
   (BCHKS → KKH → Kambiré) is accurately traced.

---

## 0.5. Lean verification (build + axiom profile + sorry scan)

*Run this pass (2026-07-19, lean4 v4.32.0, mathlib cached). This is the check the
first version of this audit skipped — it reviewed math/citations but reported no
build result. Recorded now.*

- **Build.** Spine modules compiled clean, rc=0 each: `Challenges`,
  `LineDecoding`, `CurveDichotomy`, `TwoTierMCA`, `TwoTierCollapse`,
  `Majorization`, `NewtonBridge`, `Rigidity`, `KKH`, `ListToMCA` (on cached
  mathlib). The full project (root `Proxigap`) also builds (3047 jobs) after
  wiring `Majorization`/`NewtonBridge`/`Rigidity`/`InteriorBound` into the root.
- **`sorry`/`admit` scan.** None in code across `Proxigap/*.lean` (only hit is a
  docstring string "zero `sorry`" in `EnergyIdentity.lean`).
- **Axiom profile** (`#print axioms`, transitive — so it certifies the whole
  dependency tree). All of the following depend on **exactly
  `{propext, Classical.choice, Quot.sound}`** — no `sorryAx`, no
  `Lean.ofReduceBool`:

  | Theorem | Role |
  |---|---|
  | `mcaErrorLE_of_lineKernel_main` / `_sharp` / (base) | MCA ← LineKernel reduction (Thm 4.22 target) |
  | `mcaBadFrac_le_of_scalar` | B2 (scalar lines) |
  | `mcaBadFracProx_eq_zero_of_near_codeword` | B2⁺ (near-codeword, two-radius) |
  | `twotier_pairAgrees` / `twotier_collapse` | B9⁺ (value-structured lines) |
  | `curve_dichotomy` | >2-batching (curves) |
  | `newton_majorization` / `esymm_norm_le_major` / `powersetCard_prod_norm_le_major` | interior theorem (Ŝ(ξ)=eₘ, Newton majorant) |
  | `Rigidity.Ew_image_smul` / `fiber_card_twist` / `choose_sq_le` | boundary symmetry + Vandermonde |
  | `kkh_list_lower_bound_antipodal` | KKH near-capacity template (Lemma C.1) |
  | `mcaErrorGE_of_rs_append_spread` | list ⟹ MCA lower bound (GYXK) |
  | `addChar_orthog` / `XPt_le_of_Shat_bound` | **Fourier inversion on Fᵂ** (new: closes the documented gap) |
  | `interior_fiber_bound` / `_choose` | **interior list bound end-to-end**, `X_z ≤ C(s,m)/pʷ + binom(β+m−1,m)`, Weil `β≤w√p` as the one named hypothesis |

  The interior theorem's two previously-documented-only steps are now
  mechanized (`Proxigap/InteriorBound.lean`): the **Fourier inversion**
  `X_z ≤ A + max_{ξ≠0}‖Ŝ(ξ)‖` (from additive-character orthogonality
  `AddChar.sum_mulShift` coordinatewise on `Fᵂ`) and the **factorization**
  `ψ(ξ·E_w M) = ∏_{a∈M} ψ(φ_ξ a)`, composed with the existing
  `powersetCard_prod_norm_le_major`. The **only** remaining input is the Weil
  bound `β ≤ w√p` (Weil–Carlitz–Uchiyama; absent from mathlib), carried as an
  explicit hypothesis `hWeil` — the honest proved/classical boundary.

- **`native_decide` trust boundary.** `native_decide` (which would add the
  `Lean.ofReduceBool` axiom) appears only in `Interface.lean`, `KKH.lean`,
  `Cartography.lean` — and only in the **concrete F97/KoalaBear certificate
  instances**, not in the general theorems. Confirmed: the *general*
  `kkh_list_lower_bound_antipodal` prints the 3 standard axioms only; the extra
  `ofReduceBool` trust is incurred only when a specific field's coverage
  certificate is discharged by computation. So the reduction spine and the
  interior/boundary theorems are `native_decide`-free; the concrete
  broken-parameter certificates are not (by design).

**Bottom line (Lean half).** The MCA→list reduction, the interior list bound, and
the boundary symmetry/condensate facts are machine-checked on the standard three
axioms with no `sorry` — matching the corpus's "standard axioms only" claims. The
open kernel (R′) is, correctly, *not* a Lean theorem; it is abstracted as a
hypothesis (`LineKernel`, and the `β`-bound in the interior theorem).

---

## 0.6. Disambiguation: the two `R_k = D_k + N_k` (notation collision, NOT a retraction)

*Recorded 2026-07-20 after a review flagged an apparent contradiction. There is
none — but the collision is a live trap, so it is written down here.*

The corpus contains **two different quantities** both written `R_k`, both modelled
as `D_k + N_k`, with **opposite verdicts**:

| | fold / direction-(b) | monodromy / (V) |
|---|---|---|
| object | `R_k(w=1, μ_n)`, via `Σ_{v∈𝔽_p}\|Σ_{a∈μ_n}e_p(va)\|^{2k} = p·R_k(1,μ_n)` | `R_k = p^{-2}Σ_ξ\|P(ξ)\|^{2k} = #{(a,b)∈μ_s^{2k} : Σa_i=Σb_i, Σa_i²=Σb_i²}` |
| **w** | **1** (a single power sum) | **2** (the moment curve `(a,a²)`) |
| where | `notes/fold_moment_recursion.md` §13 | `monodromy_w2_problem.md:139`, `properties_of_V.md:7` |
| verdict | **`D+N` retracted as a model** — under-predicts `R` by up to 4.6× | **`R_k = D_k+N_k` to ~1%** — [MEASURED], stands |

So self-review item #4 (`notes/session_review_2026-07-20.md`, "`R ≈ D + N` —
false, off by 4.6×") retracts the **w=1 fold** model *only*. It does **not**
retract the w=2 (V) claim, and `STATE.md`/`properties_of_V.md`/
`monodromy_w2_problem.md` are not carrying a stale result.

**The substantive caveat that does carry across.** The retraction's mechanism is
dimension-agnostic Cauchy–Schwarz: `R = Σ_z F(z)² ≥ (Σ_z F)²/p^w = N`, with
equality only when the fibers are *uniform*. So `D+N` is structurally a
**lower-bound shape**, never automatically a model, at any `w`. At `w=1` the
subgroup's power-sum fibers are conspicuously non-uniform and the model fails by
4.6×. The w=2 (V) measurement says the fibers *are* essentially uniform there —
which is precisely the surprising "structured code = random code" (Katz) content
of (V), not a routine fit. Anyone reasoning "`D+N` models `R`" generically will
be wrong; the w=2 tightness is a claim that has to be earned each time.

---

## 1. The anchor: the two grand challenges (680, re-read from PDF)

Independently re-read from `2026-680.pdf`, p. 4–5 and Def 4.3, to confirm the
Lean encodings are faithful to the prize as *stated* (not just to the corpus's
transcription).

| 680 statement (verbatim locus) | Lean object | Verdict |
|---|---|---|
| Grand MCA challenge, p. 5: RS[F,L,k], smooth L (2-power mult. subgroup), rate ρ ∈ {½,¼,⅛,1/16}, ε\*=2⁻¹²⁸, k≤2⁴⁰, |F|<2²⁵⁶; find largest δ\* with ε_mca(C,δ\*)≤ε\* | `Challenges.MCABoundHolds` / `GrandMCAChallengeAnswer`, `prizeRates=[1/2,1/4,1/8,1/16]`, `εstar=2⁻¹²⁸` | **✓ faithful** |
| Grand list challenge, p. 5: `|Λ(C^{≡m},δ\*)| ≤ ε\*·|F|`, F = the **code's own field** | `Challenges.ListBoundHolds` (`≤ ε·Fintype.card F`) | **✓ faithful** (field = code field, confirms `lean_definitions_audit.md` §6.2) |
| MCA good point (intro + Def 4.3): g good iff **for every S** with g (S,δ)-close, L is (S,δ)-close; ε_mca = fraction of bad points | `Agreement.mcaBadFrac` uses `∃ S` (same S for point and pair) | **✓ faithful** — the load-bearing same-S quantifier is present (re-confirmed; this is what separates MCA from CA) |
| ε_pg ≤ ε_ca ≤ ε_mca (p. 4) | `le_caBadFrac`, `le_mcaBadFrac`, `caErrorLE_of_mcaErrorLE` | **✓ faithful** |
| Lemma 4.16: ε_mca(C,δ) ≥ min(⌊δn⌋/|F|,1) | `mcaError_ge_of_linear` | **✓ faithful** |

The prize itself is a per-code, per-rate optimization over `δ*`; `Challenges.lean`
encodes exactly that (an admissibility predicate + a sup characterization). No
object substituted, no constraint dropped.

---

## 2. The Lean formalization spine → sources

Each module's cited source, read where load-bearing.

| Module | Object / theorem | Source | Verdict |
|---|---|---|---|
| `Basic`, `Code`, `Agreement`, `Challenges` | relDist, RSCode, IsSmoothDomain, interleave, listSize, CA/MCA, PairAgreesOn | 680 Def 2.3/2.8/2.9/2.11/2.12, 4.1, 4.3 | **✓ faithful** (see §1 + `lean_definitions_audit.md`) |
| `LineDecoding` | pointwise dichotomy, `LineKernel`, `mcaErrorLE_of_lineKernel_*` (the reduction) | 680 Def 4.21 (line-decodable), **Thm 4.22** (line-decoding ⟹ MCA) | **✓ faithful** — the conditional `LineKernel → MCAErrorLE` is non-vacuous; matches Thm 4.22's polarity |
| `CurveDichotomy`, `CurveDecoding` | `curve_dichotomy` for {∑γʲfⱼ}, `d·n+1` witnesses | 680 §1 family ℱ_curves; batching >2 words (WHIR) | **✓ faithful** — ℓ=1 recovers the line dichotomy; covers the ">2 batching = curves" scope note |
| `KKH` | `kkh_ca_lower_bound`, `kkh_list_lower_bound_antipodal` | **680 Appendix C, Lemma C.1** (p. 47) + **Lemma C.2 = [KKH26] Lemma 1** | **✓ faithful** (§5) |
| `Johnson`, `Bracket` | `johnson_card_bound`, `johnson_RS_listBound`, MDS min-distance | **Cassuto–Bruck**, *A Combinatorial Bound on the List Size*, Thm 1; classical Johnson [Joh62]; MDS | **✓** structurally; Cassuto–Bruck formula `L≤n(d−e)/(e²−2ne+dn)` [unverified-this-pass, classical] |
| `ProximityGap` | `caErrorLE_rvw` (ε_ca(C,δ,2δ)≤1/|F|), `batchSoundnessLE_of_rvw`, Construction 6.9 at δ<δ_min/3 | Rothblum–Vadhan–Wigderson; BCIKS20 | **✓** structurally [RVW 1/|F| unverified-this-pass]; scope honestly limited (not BCIKS |S|≤n at δ_min/2) |
| `ListToMCA` | `mcaErrorGE_of_rs_append_spread`, GYXK append construction | **Gao–Yang–Xu–Kan**, arXiv:2607.10572, *List-Decoding Counterexamples Yield Lower Bounds on MCA Error* | **✓ faithful** (§5; title + "list counterexamples ⟹ MCA lower bounds" confirmed from PDF) |
| `Majorization`, `NewtonBridge` | `newton_majorization`, `esymm_norm_le_major` | **Newton's identities** via mathlib `MvPolynomial.mul_esymm_eq_sum`; **Weil–Carlitz–Uchiyama** for the β≤w√p input | **✓ faithful** (§4) |
| `Rigidity` | `Ew_image_smul`, `fiber_card_twist` (μ_s symmetry), `choose_sq_le` (Vandermonde) | own theorems (`condensate_rigidity.md`); condensate = Lam–Leung/Sivek | **✓ faithful** (§4, §6) |
| `EnergyIdentity`, `EnergySumset`, `Rung` | E⁺ identity, additive energy, rung descent | own (`submission §4.1`, `rung_theorem.md`); mathlib `Finset.addEnergy` | **✓** internal identities (elementary, Lean-checked) |
| `Moments` | first/second moment, `paley_zygmund` | annealed method (Diamond–Gruen flavour); Shkredov `Q(G)`/E⁺ named as the quenched target | **✓** (identities exact; correctly flagged annealed ≠ quenched) |
| `Interface`, `Protocol` | zero-glue landing for a certified break | 680 §6 toy protocol / Construction 6.9; **BCHKS admissibility Conjecture 1.12** | **✓ faithful**; honestly conditional (no admissibility axiom assumed) |
| `TwoTier`, `TwoTierMCA`, `TwoTierCollapse` | B9/B9⁺ base-extension split | own (`lines_above_johnson §7.7`); standard RS[𝔽]=⊕basⱼ·RS[𝔹] | **✓** (the decomposition is standard base-extension, correctly flagged "not reproved") |
| `Cartography` | rung4/8/16/32 KKH certificates | instantiations of `KKH` at F97-scale via `native_decide` | **✓** |

No Lean object was found to encode a *different* mathematical object than its
cited source, and no load-bearing constraint is silently dropped.

---

## 3. The core prize object: E_w max-fiber, and its number-theory neighbourhood

Object (`core_object.md`, `condensate_rigidity.md`): the list face =
`Λ_max = max_z |E_w⁻¹(z)|` for the truncated symmetric/power-sum map on
m-subsets of μ_s, equivalently divisors of x^s−1 with fixed top-w coefficients.
The reduction "lists = fibers of E_w" is elementary and correct (Newton–Girard).
The external claims are **polarity/regime** claims — who studies the *image* vs
the *max fiber*, and in which regime — and the audit is whether each neighbour
is correctly placed.

| Neighbour (source, read from `refs/`) | What it actually proves | Corpus's transfer verdict | Audit |
|---|---|---|---|
| **Dias da Silva–Hamidoune**, Bull. LMS 26 (1994) | spread lower bound `|h^∧A| ≥ min(p, h(|A|−h)+1)` (Erdős–Heilbronn) — a bound on the **image** | "controls the *average* fiber by pigeonhole; says nothing about the **max**" | **✓ correct** (classical; polarity right). PDF paywalled — not stored |
| **Zhu–Wan**, arXiv:1101.0289 | `M_H(k,b)` = k-subsets of mult. subgroup H with **one** prescribed sum (w=1); Thm 1.1 error `(2/√q)C(√q+k+q/(mp),k)`; **Cor 1.2 needs index m ≲ √q** | "regime-opposite; w=1 only; [BREAKS] for huge-index μ_{2^v}" | **✓ correct** — verified Z1–Z4 TRUE; non-vacuous only for |H|≳√q, i.e. *large* subgroups |
| **Göttig–Pérez–Privitelli**, arXiv:2401.06964 | joint w=m power sums via point-counts on diagonal varieties; **all estimates need D=F_q or deg·m small (D large; §5 needs deg ≲ q^{0.24})** | "nearest joint-w relative; no prize-regime corollary" | **✓ correct** — verified G1/G2 TRUE, G3 (Newton equiv.) stated for b=0 in-paper; μ_{2^v} = image of x^{(p−1)/s}, degree ≈ p ≫ q^{0.24}, so no usable bound |
| **Lam–Leung**, J. Algebra 224 (2000) / math/9511209 | Main Thm: weight set W(m)=ℕp₁+…+ℕp_r (vanishing sums **with repetition**); prime-power ⇒ single prime ⇒ (2^v) antipodal | "condensate = char-0 structural vanishing; 2-power ⇒ antipodal" | **✓ correct** — verified L1–L3 TRUE. Note paper's variables: modulus **m**, weight **n** (opposite of corpus) |
| **Sivek**, INTEGERS 10 (2010) A31 | Thm 2: n is k-balancing iff k and n−k ∈ ℕp₁+…+ℕp_r (**distinct** roots) | "distinct-roots condensate" | **✓ with refinement** — S2 TRUE; but for 2^v Sivek gives even **size** only; the antipodal **structure** is Lam–Leung's (see §0.3) |
| **Brakensiek–Gopi–Makam**, arXiv:2206.05256 | generic/random RS reach list-decoding capacity over **exponentially large** fields (Thm 1.5 symbolic, Thm 1.6 random, |F|=exp(Õ(n/ε))); resolves Shangguan–Tamo | "wrong domain — generic/random, not fixed smooth μ_n" | **✓ correct** — verified B1/B2 TRUE, **B3 does NOT transfer**: μ_{2^v} is a fixed non-generic specialization; paper itself flags full-length structured domains as provably worse (BSKR09 nᶜ) |

**Net:** the corpus's placement of the E_w neighbourhood is accurate. Every
"nearest relative" is genuinely near in *object* and genuinely far in *regime*
(small subgroup, huge index, joint w≥2), and the corpus says so. The
[NOT FOUND] gap it claims — a prize-regime **max-fiber** (ℓ∞) bound for joint
w≥2 on μ_{2^v} — is not filled by any of these papers, confirmed by reading them.

---

## 4. The interior theorem (proved half): Newton majorization + Weil

`majorization.md` / `NewtonBridge.lean` / `Majorization.lean`. Two classical
inputs; both correctly cited and correctly used.

- **Newton majorization** `|e_m| ≤ C(β+m−1,m)` given `|p_k| ≤ β`. Elementary
  consequence of **Newton's identities** `m·e_m = Σ(−1)^{i−1}e_{m−i}p_i`.
  Mechanized via mathlib `MvPolynomial.mul_esymm_eq_sum` (`NewtonBridge`).
  **✓ faithful** — the mathlib lemma is exactly Newton's identity; the majorant
  algebra is self-contained and Lean-checked. Cross-checked sharp (ratio → 1).
- **Weil input** `β = max_k|p_k(ξ)| ≤ w√p`: complete the subgroup sum over the
  (p−1)/s trivial-on-μ_s characters, each inner sum a degree-≤w polynomial phase
  twisted by a multiplicative character, bounded by **Weil–Carlitz–Uchiyama**.
  **✓ correct citation.** The corpus is explicit and honest that mathlib has
  only Gauss sums (`|gaussSum|=√p`), not the general WCU bound, so this step is
  **correctly abstracted as the β-hypothesis**, not claimed as machine-checked.
- **Resulting bound** `Λ_max ≤ A + C(w√p+m−1,m)`, giving poly·A only in the deep
  interior `n ≥ 4(w√p+m)`, `m ≳ w log p`. **✓** and honestly hedged (the earlier
  "closes for all w,m" over-claim is retracted in `majorization.md`).

---

## 5. The capacity-failure lineage and the Lean KKH module

The corpus's most load-bearing external anchor — that lists/CA blow up **near
capacity** on smooth prime-field domains — traced end to end.

- **680 Appendix C, Lemma C.1 (p. 47), re-read from PDF.** Finite, self-contained
  CA lower bound: for RS[F,L,k] with ψ:x↦xᵐ mapping L onto subgroup G of size s,
  `(r−2)m < k ≤ (r−1)m`, and F a family of r-subsets S⊆G,
  `ε_ca(C, 1−r/s) ≥ |Λ_F|/|F|` where `Λ_F={Σ_{α∈S}α}`. Proof: bad line
  `f₀=x^{rm}, f₁=x^{(r−1)m}`, codeword `u_S=p_S(xᵐ)`, agreement on ψ⁻¹(S)
  (rm of ms points). **`KKH.lean` formalizes exactly this** (signs adapted to the
  line `f₁+γf₂` with `f₂=−(xᵐ)^{r−1}`, noted in its docstring). **✓ faithful.**
- **680 Lemma C.2 = [KKH26] Lemma 1**: for q > s^{s/2} and 1 ≤ r ≤ s/2,
  `|Λ_F| ≥ 2·C(s/2, r)` — the additive-combinatorics engine making the bound
  large. This is the **Krachun–Kazanin–Häböck** input (roots-of-unity sum
  lemma). Verified (WebFetch) that 2026/782 = Krachun (Princeton)–Kazanin
  (Stanford)–Häböck (StarkWare), *Failure of proximity gaps close to capacity*:
  affine line not θ-close yet holding 2^{Ω(1/η)} close points at θ=1−ρ−η,
  η=Θ(1/log n) — a **boundary/near-capacity** phenomenon, matching the corpus.
- **Lineage (verified correct):** BCHKS **Thm 1.13** (multiplicative-subgroup
  limit) is **conditional on admissibility Conjecture 1.12** and gives only mild
  loss Θ(1/b)~Θ(1/log n) → KKH made it **unconditional** (Thorner–Zaman-selected
  primes) → **Kambiré** arXiv:2604.09724 fleshes out the Krachun–Kazanin sketch,
  "following the same multiplicative-subgroup and sumset template as **Theorem
  7.1 of BCHKS**", via a quantitative Linnik theorem. This is exactly the chain in
  `proximity_prize_report.md` and `Interface.lean`. **✓ faithful.** Kambiré and
  GYXK now stored in `refs/`.
- **BCHKS identity check.** TR25-169 = *On Proximity Gaps for Reed–Solomon
  Codes*, Ben-Sasson–Carmon–Häböck–Kopparty–Saraf (no Chiesa). Its
  **unconditional** beyond-Johnson counterexamples (Thm 1.6, Cor 1.7) are
  **char-2 / F₂-subspace (additive)** via subspace polynomials; smooth 2-power
  μ_n is covered by **no** counterexample (only the conditional, mild Thm 1.13).
  So `literature.md`'s "beyond-J hardness on additive domains — not smooth μ_n"
  is **✓ correct**. (One nuance: Thm 1.9 is verbatim a counterexample at LDR+2/n
  forcing a≥q/(2n); the "PG past LDR ⟹ list past Johnson" phrasing is the
  paper's own prose interpretation — the corpus transcribes the interpretation,
  which is legitimate but is not the verbatim theorem.)

*ePrint-number note:* the corpus maps TR25-169 ↔ ePrint 2025/2055; the ECCC PDF
prints no ePrint number, so treat the mapping as asserted (plausible dual-post),
not PDF-confirmed.

---

## 6. The boundary residual: Mudgal, Dickson, and the √q wall

`condensate_rigidity.md` reduces the open kernel to accidental power-sum
vanishing sums = multivariate Dickson fibers on μ_s^k. The external inputs:

- **Mansfield–Mudgal** arXiv:2310.02950 — see §0.2. `J_{s,2}(A) ≪ |A|^{2s−2−1/9}`
  for arbitrary `A ⊆ F_p`, `|A| ≲ √p`, `s` = moment order; a **second moment**
  (Cor 1.7: `‖F‖_{L⁶}⁶ = J_3`), **not** a max/ℓ∞ bound (M3 TRUE). Instantiating
  `A=μ_s`, arity m ⇒ `≪ s^{2m−2−1/9}` in the boundary regime. **Substance ✓,
  notation ⚠** (the "`J_s ≪ s^{2s−2−1/9}`" form overloads `s`). Also note the
  companion Thm 1.4 gives a slightly larger saving (→ 1/7) for s ≥ 4. Suggested
  corpus wording: *"Mansfield–Mudgal quadratic Vinogradov `J_{m,2}(μ_s) ≪
  s^{2m−2−1/9}` (their `J_s(A)≪|A|^{2s−2−1/9}` at `A=μ_s`, `|A|≲√p`), a second
  moment."*
- **Dickson reduction** (own, `dickson_reduction.py`): two determined roots split
  over μ_s iff `D_s(B,C)=2 ∧ Cˢ=1` (D_s = Dickson polynomial). Elementary,
  computationally verified. **✓** internal.
- **Sweep-#9 Dickson-fiber neighbours** [unverified-this-pass]:
  Chou–Mullen–Wassermann (exact ℓ∞ Dickson fibers, full field),
  Makarychev–Vyugin / Corvaja–Zannier (bivariate curve-on-G×G ≪ s^{2/3}),
  Shparlinski–Voloch (Kloosterman-over-subgroup). The corpus's verdict — these
  handle **bounded k**, and the prize `k=Θ(s)` with w≥2 is **[NOT FOUND]** (needs
  Stepanov-for-systems on μ_s^k) — is internally consistent and matches the
  regime logic verified for the other neighbours, but these specific PDFs were
  not read in this pass.
- **Gas averages** [unverified-this-pass]: MRSS `E⁺(Γ)≪s^{49/20}`, HBK `s^{5/2}`,
  Barber floor `f(4,n)=4sin²(π/n)`, Thorner–Zaman `κ=9/20`. Named as *average*
  (not quenched) control — a self-consistent role; PDFs not read here.

---

## 7. Local reference store

Downloaded to `refs/` and read this pass:

| File | Paper |
|---|---|
| `zhu-wan_1101.0289.pdf` | Zhu–Wan, subset sums over subgroups |
| `gottig-perez-privitelli_2401.06964.pdf` | Göttig–Pérez–Privitelli, moment SSP |
| `lam-leung_math-9511209.pdf` | Lam–Leung, vanishing sums (with repetition) |
| `sivek_integers-2010-A31.pdf` | Sivek, distinct-root vanishing sums |
| `mansfield-mudgal_2310.02950.pdf` | Mansfield–Mudgal, quadratic Vinogradov MVT |
| `brakensiek-gopi-makam_2206.05256.pdf` | BGM, generic RS achieve capacity |
| `kambire_2604.09724.pdf` | Kambiré, PG fails near capacity (fleshes KKH) |
| `gyxk_2607.10572.pdf` | Gao–Yang–Xu–Kan, list c/ex ⟹ MCA lower bounds |

Already local (primary): `2026-680.pdf` (ABF), `TR25-169.pdf` (BCHKS).

**Cloudflare-gated — verified via abstract page, PDF not stored (fetch manually):**
- ePrint **2026/782** — Krachun–Kazanin–Häböck (KKH)
- ePrint **2025/2046** — Crites–Stewart, *On RS Proximity Gaps Conjectures*
  (disproves CA/MCA up-to-capacity; proposes `δ*=δ_LDC` — matches `Bracket.lean`)
- ePrint **2025/2110** — Häböck, *A note on MCA for RS* (GS/BCIKS ⟹ MCA)

To store these, run in a browser-authenticated session, e.g.
`! curl -L -o refs/kkh_2026-782.pdf https://eprint.iacr.org/2026/782.pdf`
(they resolve fine in a browser; only headless curl hits the JS challenge).

[unverified-this-pass] items to close in a second pass if wanted: Cassuto–Bruck,
RVW 1/|F|, the sweep-#9 Dickson papers, and the gas-average papers
(MRSS/HBK/Barber/Thorner–Zaman).
