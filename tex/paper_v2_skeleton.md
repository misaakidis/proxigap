# Information Crystals: worst-case list decoding of Reed–Solomon codes on smooth domains

*(Title USER-SET; `paper_terminology_policy.md` AMENDMENT + AMENDMENT 2 binding, alongside RESOLUTIONS.
"Information crystal" is DEFINED in the abstract's first sentence — a code whose redundancy is organized
by a lattice domain — then used descriptively; "arithmetic self-averaging" remains the paper's sole
in-text coinage. The engineered STARK is named **Crystaline** (one ell — a name, not the adjective).)*

*Consolidation-paper skeleton, v3 — "Information Crystals" funnel, 2026-07-22. Fresh start — supersedes
the old `tex/` build. STRUCTURE (user style ruling): a **Pass-1 miniature** (the whole paper in ~5
pages), then a **fundamentals→composition body** (five short fundamentals F1–F5, each with one figure;
theorems presented as their compositions), closing at **Crystaline**. Proof-status tags inline:
**[THM Lean]**, **[THM audited]**, **[THM this-session]**, **[MEASURED]**, **[CONJECTURE]**, `[DERIV]`,
`[VERIFIED at source]`, `[RECALLED]`. Two pending-measurement flags mark their landing spots:
**⟨SDP-3⟩** (level-3 SDP read-out — `sos6_sdp_levels12_vacuous.md`) gates every claim about the
*provability* of the conjecture; **⟨P(12)⟩** (the `k≥11/m≥12` defect-spectrum edge —
`pte_discriminator_predictive_tests.md` §5) gates the defect-census completeness. Claim inventory,
dependency graph, prior-art gate, prize map: `notes/paper_scoping.md`. Figures are bracketed specs
`[FIGURE: …]` — no ASCII art beyond simple tables. Figure/table inventory: §F.*

---

# PASS 1 — THE MINIATURE

*The complete paper in five pages: hook, question, the spine diagram, the principle, the shape of the
answer, and a hand-checkable example. Everything here is re-derived and enriched in the body.*

### P1.1 The hook: conjecture-drift

For a decade, FRI/STARK deployments priced their soundness on the assumption that Reed–Solomon lists
stay small **up to list-decoding capacity**. Three successive capacity conjectures carried that
assumption — BCIKS Conj. 8.4, the DEEP-FRI 2.3 line, WHIR 4.12, all tracing to ethSTARK's `ρ^t`
per-query mode [VERIFIED at source, ethSTARK 2021/582]. Between 2025 and 2026 **all three were
refuted**: Crites–Stewart (2025/2046), KKH (2026/782), Diamond–Gruen (2025/2010) [VERIFIED at source,
corpus audits]. The community's instinct — that the structure buying FFT efficiency is *free* — was
arithmetically false. This paper is about *why*, and about what is provable in its place.

### P1.2 The question, in one sentence

> On a smooth domain `μ_n ⊂ 𝔽_p` (the FFT domain of every deployed STARK), for how large a proximity
> radius `δ` — in the gap between the Johnson radius and capacity — is the worst-case Reed–Solomon list
> size provably small?

### P1.3 The spine: the phase diagram

> **[FIGURE: phase-diagram cartoon (SPINE, recurs ×3)].** Axes: proximity radius `δ` (x, 0→1) vs field
> size `\log_2 p` (y). Horizontal bands bottom→top by `δ`: **broken** (below the saturation/condensate
> floor `γ_{sat}=H/\log_2 p` — the list is provably *large*); **classical** (below Johnson `J=1-\sqrt ρ`);
> the **new crystal phase** (Johnson→`γ^*`, where this paper proves `Λ_{\max}=Λ_0`); the **conjectural
> strip** (`γ^*→γ_{sat}` — the one factor `\log n`, the fluid); **capacity** (`δ_{\min}=1-ρ`, refuted).
> The crystal-phase lower edge is the melting curve `\log_2 p=(1/2γ)(1+\log_2 K)` (a curve in the
> plane). Overlay deployed systems as points: BabyBear/KoalaBear/M31 (31-bit, crystal phase empty),
> Goldilocks (64-bit, crystal phase nonempty), the ~2^128 native and ~2^200 prize-box witnesses.
> Cartoon version here; annotated in the body (§after F5); deployed-points+ledger version in Part III.*

### P1.4 The opacity principle

> **Perfect crystals are informationally opaque.** The more ordered the lattice domain — the closer the
> prime is to splitting completely — the *harder* its list behaviour is to certify. FFT-friendliness
> (`n\mid p-1`) is the *perfect* crystal: trivial Frobenius, no friction, and therefore maximal
> opacity. Provability scales with the crystal's disorder parameter (the residue degree
> `f=\mathrm{ord}_n(p)`); the deployed domain, having `f=1` by construction, sits at the hardest locus.
> *(Proved quantitatively in Part II as the delineation theorem T3.)*

### P1.5 The shape of the answer

Five theorems, one conjecture, one artifact:

| id | plain words | key constant | status |
|---|---|---|---|
| **T1** crystallization (vanishing-sum rigidity) | above a field-size threshold every list is one exactly-counted structured class | `\log_2 p>(1/2γ)(1+\log_2 K)` | **[THM audited]** |
| **T2** the v=1 law | Witt-level separation at *half* the threshold | `\log_2 p>(1/4γ)(1+\log_2 K)` | **[THM this-session]** |
| **T3** the delineation (opacity, proved) | the missing factor `\log n` = the residue degree `f` | melting `\propto 1/(fγ)` | **[THM]** |
| **T4** the cluster theorem | first unconditional past-Johnson MCA in-box, low-degree sector | `ε_{\mathrm{mca}}≤\mathrm{poly}(n)/|𝔽|` | **[THM this-session]** |
| **T5** the O(d₀) union | the agreement-level union collapses `n→O(d_0)` | `O(n/B)` | **[THM]** |
| **C1** arithmetic self-averaging | below the melting curve, no glass: quenched=annealed over primes | `R_X→0` | **[CONJECTURE]** ⟨SDP-3⟩ |
| **Crystaline** | the engineered crystal: a STARK citing only T1–T5+C1 | parameter card §III | design |

### P1.6 The micro-example (hand-checkable)

The smallest live cell, from `sos_level_probe.py`'s exact ground truth: `n=16`, `p=17`,
generator `ζ=3` (so `μ_{16}=\{3^i\bmod 17\}`), excess `w=3`, agreement `m=6`. Here `d_0=4` (least
power of two `>3`), `B=4`; the four **cosets of `μ_4`** are the exponent classes mod 4:
`\{0,4,8,12\},\{1,5,9,13\},\{2,6,10,14\},\{3,7,11,15\}`. The worst-case fibre has **`Λ=5`** [MEASURED,
exact, brute force over all `C(16,6)=8008` subsets; the argmax syndrome `z=(0,3,0)` is one of 8 tied
`Λ=5` fibres].

**The allowed crystallographic move (a coset-exchange; holds in characteristic zero).** Freeze the pair
`\{ζ^2,ζ^3\}` and swap a full `μ_4`-coset:
- `M = \{ζ^0,ζ^2,ζ^3,ζ^4,ζ^8,ζ^{12}\}` and `M' = \{ζ^1,ζ^2,ζ^3,ζ^5,ζ^9,ζ^{13}\}` both have syndrome
  `E_3=(2,11,12)` [MEASURED, exact]. The difference `f_D = 1_{\{0,4,8,12\}} - 1_{\{1,5,9,13\}}` is
  **constant on `μ_4`-cosets** (`+1` on one full coset, `-1` on another, `0` on the frozen part). This is
  the structured part `Λ_0`; it holds over `ℚ` — a "regular polyhedral shape."

**An exceptional collision (exists only mod 17; melts at larger `p`).** In the `Λ=5` worst-case fibre
`z=(0,3,0)`:
- `M_1 = \{ζ^0,ζ^1,ζ^2,ζ^6,ζ^7,ζ^{13}\}` and `M_2 = \{ζ^1,ζ^4,ζ^7,ζ^9,ζ^{12},ζ^{15}\}` both have
  `E_3=(0,3,0)` [MEASURED, exact]. Their symmetric difference `\{0,2,4,6,9,12,13,15\}` is **not** a union
  of `μ_4`-cosets — it is **block-free**, a vanishing sum with no characteristic-zero explanation. By T1,
  such a collision cannot survive once `\log_2 p > (1/2γ)(1+\log_2 K)`; at `p=17` the crystal has not yet
  frozen, so the defect is present. *(This one fibre displays the whole paper: the structured move that
  always occurs, and the defect that the melting curve of T1 eliminates.)*

---

# BODY — FUNDAMENTALS

*Five short, self-contained sections, each with exactly one figure. The theorems (next part) are their
compositions.*

## F1. The crystal

> **[FIGURE: the crystal].** The circle carrying `μ_n=\{ζ^i\}` as `n` equally-spaced points; the four
> `μ_{d_0}`-cosets drawn as four interleaved sublattices in four colors; one **coset-exchange** shown as
> swapping one full colored sublattice for another (the structured move); one **defect** shown as an
> irregular block-free subset that is not color-aligned.*

- **F1.1** A **smooth domain** (680 Def. 2.12) is a multiplicative coset of a power-of-two-order
  subgroup; take `L=μ_n`, `n=2^v`, `μ_n⊂𝔽_p^×` (requires `n\mid p-1`). This is literally a
  one-dimensional lattice on the circle; the FFT is its Bloch–Fourier theory. *[Definitional;
  `glass_reading_of_self_averaging.md` §2.]*
- **F1.2 The code and its parts.** `C=\mathrm{RS}[𝔽_p,μ_n,k]`, rate `ρ=k/n`, capacity `δ_{\min}=1-ρ`,
  Johnson `J=1-\sqrt ρ`. **Structured part** `Λ_0=C(B,m/d_0)` = unions of full `μ_{d_0}`-cosets;
  **block-free stratum** = configs whose error-locator `σ_M` has no binomial factor `X^{d_0}-c`.
- **F1.3 The counting object.** `Λ_{\max}=\max_f|Λ(C,δ,f)|` (680 Def. 2.8) is a **coset
  weight-distribution maximum** for the split narrow-sense BCH/RS code with defining set `\{ζ^1..ζ^w\}`
  (Charpin lineage — prior-art gate G1). Agreement `m`, excess `w=m-k`, gap `γ=(1-ρ)-δ=w/n`.

## F2. The prism (THE ROOT)

> **[FIGURE: the prism / rank-collapse].** A single white beam (one char-0 vanishing-sum equation)
> entering a prism and fanning into `φ(n)` colored rays (its Galois conjugates = independent
> constraints). A second panel: with `n\mid p-1` the prism is removed — the beam passes straight through,
> `φ(n)→1`, rank collapses.*

- **F2.1** `n\mid p-1` ⟺ `p` splits completely in `ℚ(ζ_n)` ⟺ Frobenius trivial on `μ_n`. A collision
  `E_w(M)=E_w(M')` is a vanishing sum of roots of unity; in char 0 its `φ(n)` Galois conjugates are
  *independent* constraints (Mann; Conway–Jones; Lam–Leung, cited). *[`THE_ROOT.md`.]*
- **F2.2** Complete splitting removes the prism: the `φ(n)` conjugate constraints collapse to rank 1
  mod `𝔭`; the char-0 classification is lost and **exceptional** collisions appear. This is "the price of
  FFT-friendliness." The char-0-vs-mod-𝔭 dichotomy is a *pair* — Dvornicich–Zannier mod-ℓ + Voloch/
  Derksen–Masser mod-𝔭 [VERIFIED, corpus].

## F3. The two budgets

> **[FIGURE: the two meters].** Two side-by-side gauges for the nonzero integer `N(f_D)=\mathrm{Res}(\Phi_n,f_D)`:
> LEFT an archimedean "size" meter capped at `(2k_\Delta)^{n/4}` (Parseval/AM–GM ceiling); RIGHT a
> `𝔭`-adic "divisibility" meter forced up by `\lceil w/2\rceil` per rung (each odd defining-set index a
> forced zero at the split `𝔭`). Rigidity = the right meter overruns the left.*

- **F3.1** `N(f_D)=\prod_{c\text{ odd}}f_D(ζ^c)∈ℤ`, nonzero on the block-free stratum. At a completely
  split prime `v_p(N)=v_𝔭(N)`. **Archimedean ceiling** `|N|≤(2k_\Delta)^{n/4}`; **𝔭-adic floor**
  `v_p(N)≥\lceil w/2\rceil`. A nonzero integer cannot satisfy both once `p` is large — that is the whole
  rigidity engine. *[`audit_norm_per_rung_PROMOTED.md` §1.]*

## F4. The entropy ledger

> **[FIGURE: entropy ledger (three bars)].** Three stacked bars in bits: **source** `nH(μ)` (the
> adversary's placement freedom), **capacity** `w\log_2 p` (what the syndrome channel records),
> **invisible** `H/(2γ)` (structurally unrecordable — full-coset power sums vanish). Two regimes labeled:
> **field-limited** (source > capacity, `p<n^2`, 31-bit fields) vs **domain-limited** (capacity ample,
> blindness binds, Goldilocks).*

- **F4.1** `\log_2 Λ_{\max}≈\max(nH(μ)-w\log_2 p,\ H/(2γ))` — the two ways a proof system leaks are the
  two boundaries of the phase diagram (§P1.3). The min-entropy chain rule gives only the trivial lower
  bound `Λ_{\max}≥C(n,m)/p^w`, tight for concentrated maps [THM, repo] — **no information-profile *upper*
  bound exists**; past-Johnson soundness is arithmetic, not information-theoretic. *[`it_lens_for_fri_starks.md`.]*

## F5. Defects

> **[FIGURE: the defect / discriminator].** A perfect crystal with a single highlighted lattice defect;
> beside it the resultant readout `N=2^a·p^{\lceil w/2\rceil}` (monoprime-saturated) that fingerprints an
> exceptional prime, contrasted with an ordinary prime's composite/zero resultant.*

- **F5.1 Defects = exceptional collisions.** A defect is a collision surviving crystallization with no
  char-0 explanation; over the prime ensemble defects concentrate on **exceptional primes**
  (`\{1217,1249,2113,2273,2657\}` at `n=32`; the outlier is a FAMILY, `Λ_{\max}` stays 2). *(`blockfree_census_B4.md`.)*
- **F5.2 The resultant discriminator [MEASURED/VERIFIED].** A prime is exceptional ⟺ ∃ block-free `f_D`
  with `\mathrm{Res}(\Phi_n,f_D)=±2^a p^{\lceil w/2\rceil}` (`p` the sole odd factor,
  `v_p=2=\lceil w/2\rceil`). Ordinary excesses are char-0-structural (`N=0`) or prime-shared. The `2^a`
  is the crystal's free antipodal 2-power (core-invisible orthogonality lemma). *(`pte_bridge...` §2.)*

---

# BODY — COMPOSITIONS

*Each theorem is labeled as a combination of the fundamentals.*

> **[FIGURE: phase diagram, annotated (spine ×2)].** The §P1.3 diagram with the theorem boundaries drawn
> on: T1 melting curve, T2 half-threshold, T3's `f`-family of curves, T5 union, and the C1 fluid strip.*

### 6. F2+F3 per rung → the dichotomy, and the fold ladder → T1 (crystallization)

**The per-rung dichotomy (F2+F3).** At each frequency, either `\Phi_{n_r}\mid f` (a char-0 antipodal
symmetry — descend a rung) or the odd defining-set indices force `v_p(N)≥\lceil w_r/2\rceil` against the
archimedean ceiling. This is the prism (F2) feeding the two meters (F3), one rung at a time.

> **[FIGURE: the descent ladder].** A vertical ladder of rungs `r=0,1,2,…`; at each rung the halved
> window `w_r=\lfloor w/2^r\rfloor` and halved support `k_r=k/2^r`, with a miniature two-meter (F3) beside
> each rung; the fold map `S_{2j'}=2S_{j'}(\bar f)` shown as the step between rungs; the accumulated
> `𝔭`-adic harvest telescoping to force `f_D` constant on `μ_{d_0}`-cosets at the bottom.*

> **Theorem 6.1 = T1 (Crystallization / vanishing-sum rigidity, norm-per-rung form). [THM audited]**
> If `\log_2 p > (1/(2γ))(1+\log_2 K)` under `K≤w^3/54` (absorbed) — equivalently `(3/(4γ))(1+\log_2 K)`
> unconditional, or the exact per-rung max `A_r=(n_r/(4\lceil w_r/2\rceil))(1+\log_2 k_r)` — then for
> every collision on the block-free stratum `f_D` is constant on `μ_{d_0}`-cosets; every fibre of `E_w`
> is a single coset-exchange class of size `≤C(B,\lfloor B/2\rfloor)`; `Λ_{\max}` equals the char-0 value
> (`=Λ_0=C(B,m/d_0)` when `d_0\mid m`); the block-free stratum is `E_w`-injective. Uniform in `m,z`.
> **This is the melting curve of the phase diagram, computed and audited.**

*Composition:* per-rung dichotomy (F2+F3) + the fold ladder. *Sub-claims* [THM audited]: odd-class
dichotomy; rung-step descent; threshold accounting with absorption `K≤w^3/54`; headline exact at
`w=2^a,3·2^a`. *Numeric* [MEASURED, 0 failures]: 1760 block-free pairs, independent `Res(\Phi_n,f_D)`;
MITM `n=16,w=4,p=1153` (0 block-free collisions). *External consistency* [VERIFIED at source + DERIV]:
no 680 §3.2 limitation intersects the phase; KKH26 realizes `Λ_0` from below exactly as T1 pins it from
above; AGL23/BDG24 necessity forces `\exp(Θ(1/γ))` field, T1 supplies the matching sufficiency, the
distance is one factor `\log n`. *(`audit_norm_per_rung_PROMOTED.md`.)*

### 7. Doubled F3 on the folded rung → T2 (the v=1 law at half threshold)

> **Theorem 7.1 = T2 (v=1 half-threshold law; fold×Witt). [THM this-session / DERIV general]**
> If `\log_2 p>(1/(4γ))(1+\log_2 K)` — **exactly half the T1 threshold** — no block-free colliding pair
> is a Witt-level-2 exception: `(E_w,dE_w)` is injective on the block-free stratum; equivalently every
> such pair has a defining-set coordinate with `v_p(F_j(D))` exactly 1.

*Composition:* the fold identity `F_{2j'}=2\bar F_{j'}` sends a depth-2 accident on an even coordinate to
one on the folded odd coordinate, **doubling the 𝔭-adic meter (F3)** — `v_p(N_1)≥2\lceil w_1/2\rceil`
against the same ceiling. [THM, verified 16/16; `(32,3,8,97)`: `N_1=2·97^2`, existence@97/extinction@193
to the number, MEASURED]. A sharpening of T1's constant, not a new source; the Witt tower is collectively
inert through level 3 (§10, X1). *(`witt_level3_and_fold_interlock.md` §1.)*

### 8. F2 at residue degree f>1 → T3 (the delineation = opacity, proved)

> **Theorem 8.1 = T3 (Opacity principle, quantitative; Frobenius forcing / delineation). [THM]**
> For rational `δ`, `S_j(δ)=0⟹S_{p^i j}(δ)=0`; the true defining set is the p-cyclotomic-coset closure
> `\bar U=\bigcup_{j≤w}\{p^i j\bmod n\}`, `|\bar U|≈(2/3)wf`, `f=\mathrm{ord}_n(p)`. On the block-free
> stratum `v_p(R')=|\bar U|`, so the crystal melts once `\log_2 p>(3/(2γf))(1+\tfrac12\log_2 k)\propto
> 1/(fγ)`.

*Composition:* run the prism (F2) at a *disordered* prime `f>1`. **This proves the opacity principle of
§P1.4:** the one factor `\log n` between the proved bound and the conjectured truth is exactly `f=1`
(perfect crystal, prize) vs `f=Θ(\log n)` (polynomial melting). The perfect crystal *minimizes* the
forced defining set — maximally opaque. [Frobenius forcing THM, 0/271960 over `F_81`; `v_p(R')=|\bar U|`
exactly on all 27200 `f=4` pairs, MEASURED.] A **delineation, not a prize attack** — a second,
arithmetic-side proof of the same melting curve. *(`incomplete_splitting_delineation.md`.)*

### 9. T1 on the augmented code → T4 (cluster theorem); F1 counting → T5 (the O(d₀) union)

> **Theorem 9.1 = T4 (Degree-stratified cluster bound → unconditional ε_mca envelope). [THM this-session]**
> In a covered cell, for every coset-leader line `\{f_1+γf_2\}` whose generator has degree `d_2<t` with
> `p` in-phase for `\mathrm{RS}[μ_n,d_2+1]` at excess `w'=t-d_2`, the cluster count
> `\bar N≤(d_0'-w')C(B',\lfloor B'/2\rfloor)=O(n/B')Λ_0'=\mathrm{poly}(n)`; composed with the
> machine-checked line-decoding bridge and the scalar/near-codeword carve-outs,
> `ε_{\mathrm{mca}}(C,δ^*)≤O(n^2)/|𝔽|=\mathrm{poly}(n)/|𝔽|`, unconditionally, on scalar/near-codeword/
> low-degree-generator lines.

*Composition:* T1 applied one code up (`\mathrm{RS}[μ_n,d_2+1]`), via the injective coset-dictionary
reduction `\bar N≤|Λ(C+\langle f_2\rangle,≥a,f_1)|`. Bridge + carve-outs [THM Lean, `LineDecoding.lean`];
`\bar L` discharged by T1+T5. **The naive lemma is FALSE on raw lines** (`\bar N=|𝔽|`) — carve-outs
load-bearing [MEASURED, exact]. 3 in-phase past-Johnson cells, 0 violations [MEASURED, exhaustive]. **The
high-degree residual (`d_2≥t`) IS the no-glass conjecture C1.** ⟨SDP-3⟩ *(`cluster_count_...md`.)*

> **Theorem 9.2 = T5 (O(d₀) one-sided union). [THM]** F1 counting: the one-sided list is a disjoint
> partition by exact agreement, and the per-level bound square-roots at each dyadic block boundary; hence
> `|Λ(C,δ,f)|≤(d_0-w_0)C(B,\lfloor B/2\rfloor)=O(d_0)=O(n/B)`. `O(B)` refuted as a counting bound.
> *Companion* [THM]: `E_w(M)=0⟹M` block-full; small-p `G_{bf}(0)=0` is capacity, not obstruction (336
> block-free z=0 sets at `n=64,w=3,p=193` super-critical) [MEASURED]. *(`union_tightening_and_z0_emptiness.md`.)*

### 10. F4+F5+the measurement corpus → C1 (arithmetic self-averaging; the no-glass statement)

> **[FIGURE: the microscope panel].** A 2×3 grid of "microscope slides," one per evidence axis (capacity
> law; Witt L2/L3 null; rank-reduction null; budget-sharing null; repulsion null; PTE bounded-p family),
> each showing "what glassy structure would look like" (a correlated/frozen pattern) vs "what was measured"
> (Poisson gas + isolated bounded defect) — visually, every slide reads anti-glass.*

> **Conjecture 10.1 = C1 (No-glass property / arithmetic self-averaging). [CONJECTURE]**
> Via `R_X=\mathrm{Var}(X)/\mathbb{E}[X]^2→0`: over the prime disorder ensemble (quenched=annealed) the
> worst-case list count on the block-free stratum below the melting curve is self-averaging — **primes
> are interchangeable disorder, up to a classified sparse family of exceptional primes with bounded
> effect.** Equivalently: the worked crystal has **no glass phase**.

*Composition:* the entropy ledger (F4) says the residual is a counting statement; the defect theory (F5)
says the defects are classified and bounded; the measurement corpus says every collective mechanism is a
null. **The anti-glass reading [definitional alignment, `glass_reading_of_self_averaging.md`]:** failure
of self-averaging is the *defining* signature of a glass phase (replica-symmetry-breaking); the conjecture
asserts *no glass* — and every evidence row below is anti-glass evidence in that vocabulary. Evidence-style
precedent: the **Kim–Chan supersolid arc** (bulk signal → artifact + bounded defect residue) [external
physics, cited as methodological precedent per the analogy discipline].

**Multi-axis evidence table [MEASURED].**

| probe | what glassy structure would look like | what was measured | verdict |
|---|---|---|---|
| capacity law (`gas_death_...`) | quenched-death ≠ annealed-death | equal to Poisson accuracy every cell; ratio `(1+\log_2 n)/(2H)≈3` = the one `\log n` | quenched=annealed |
| Witt carries L2/L3 (`witt_level3_...`) | a fibre-uniform confinement syzygy per level | exact equivariance null through deg 8; excess fibre-specific + section-dependent | tower collectively inert |
| rank-reduction (Yuan–Zhu) | low-rank collective fuel on `μ_n` | forbidden profiles = coset indicators; members in general position | no fuel (Local-Profile Genericity) |
| budget-sharing (`budget_sharing_...`) | co-colliding pairs below solo saturation | identical per-pair saturation at matched `(p,k)`; shared budget ill-posed | no sharing; content = the count |
| repulsion / hyperuniformity | sub-random clustering of defects | conditioning → 11% surplus; annealed-vs-quenched artifact | no repulsion |
| PTE family (`pte_discriminator_...`) | unbounded-`p` correlated defect family | bounded-p, extinguishing; predictive; sole invariant = resultant | isolated bounded defects |

*Amendment [MEASURED-forced]:* primes are not perfectly interchangeable, but deviations are classified
(monoprime resultants) and bounded (`Λ_{\max}=2`) — stronger, not weaker.

> **⟨SDP-3⟩ FLAG (landing spot) — every claim about the *provability* of C1 is pending the level-3 SDP
> read-out.** The degree-6 character-truncation Lasserre count SDP is a validated relaxation; levels 1–2
> validated-vacuous/death-blind; **level 3 — the only level that can decide drop vs no-drop, the last
> unexcluded collective (positivity) mechanism — is measured-pending** (`sos6_sdp_levels12_vacuous.md`). A
> drop revives a collective bound (surviving an `n=32` re-run, closes the fluid strip); a null closes the
> strongest template-fair real degree-6 channel and leaves the `O(1)`-vs-`\mathrm{poly}` separation open.

> **⟨P(12)⟩ FLAG (landing spot) — the defect census is complete only through `k≤10`.** The `k≥11/m≥12`
> configurations (the defect-spectrum edge `P(12)`), permitted by the heights ceiling to `p~10^5`, are a
> pending measurement (`pte_discriminator_predictive_tests.md` §5). Whether the exceptional family
> persists or extinguishes there is open.

**10.6 Methodology — what the collective mechanism is NOT (named exclusions, stated as results).** X1
(Witt tower collectively inert), X2 (Local-Profile Genericity), X3 (no budget-sharing law), X4 (PTE
per-pair), X5 (no measured repulsion), X6 (classical BCH captures no `f`-gain), X7 (SOS levels 1–2
vacuous; level-3 pending ⟨SDP-3⟩). *(`paper_scoping.md` §1C.)*

> **[FIGURE: the tool map (body or appendix)].** A grid of standard techniques — slice-rank/CLP,
> hypergraph containers, Hooley-Δ, Manin–Mumford, RMT universality, ×2-ergodic, Strassen spectra,
> MacWilliams enumerator, min-entropy chain rule, entropy/Shearer — each **crossed out** with a one-line
> reason; **heights/resultant highlighted** as the one tool that sees the answer. The visual argument for
> why the mechanism is arithmetic.*

### 11. Comparative crystallography

*Three crystal families, three defect physics — the input to Crystaline's domain choice.*

> **[FIGURE: three crystals side by side].** multiplicative `μ_n` (subgroup on a circle; defects = the
> classified structured part only); circle/norm-one torus (`|C|=p+1`; Frobenius arrow present but labeled
> "free/inert"; structured part squared); additive/binary-tower (`𝔽_2`-linear subspace lattice; a BKR
> defect drawn *native* to it).*

| crystal | disorder | defect physics | verdict |
|---|---|---|---|
| **multiplicative** `μ_n⊂𝔽_p` | trivial at `f=1` | provably hosts **only** the classified structured part | the worked crystal |
| **circle** `|C|=p+1` | nontrivial (order-2) **but inert** | recovered element = complex conjugation, free over `ℤ`; effective gap `γ/2`, structured part **squared** | neutral on gas, **worse** on structure [THM+MEASURED, `circle_domain_frobenius.md`] |
| **additive / binary-tower** (Binius) | no multiplicative subgroup | **hosts the only known super-poly list blow-up (BKR subspace polynomials)** — defects native | proved-list result does **not** transfer [VERIFIED at source, `condenser_lower_bound_verdict.md`] |

**The load-bearing asymmetry [VERIFIED at source + DERIV].** BKR (the only worst-case super-polynomial
RS list, additive, whole-field, rate→0) transported to `μ_n` produces exactly the block-full binomials
`X^{d_0}-c=Λ_0=O(1)` — **not** a blow-up. Defects live on additive crystals; the multiplicative crystal
admits a *proved* worst-case classification. Guard-rail: this does not say Binius is insecure — its
codes/domains differ; it records a real asymmetry that feeds Part III's "multiplicative, pure 2-power
domain" decision.

---

# PART III — CRYSTALINE, THE ENGINEERED CRYSTAL

*The funnel endpoint: a concrete STARK carrying every transferable lesson from the theory. Its soundness
statement cites T1–T5 + C1 explicitly and **never a refuted-family conjecture** (the anti-drift product
rule). Sources: `deployed_field_design_and_ledger.md`, `field_property_desiderata.md`, `pq_security_lens.md`,
`ca_transfer_covered_cells.md`, `cluster_count_covered_cells_degree_stratified.md`.*

> **[FIGURE: phase diagram, Part III version (spine ×3)].** The §P1.3 diagram with **deployed points**
> plotted (BabyBear/KoalaBear/M31 in the empty region; Goldilocks in the crystal phase; the ~2^128 and
> ~2^200 witnesses) and the **ledger numbers** annotated on the Goldilocks crystal band (26 queries saved
> / +15.5 bits at `n=2^{20}`), with the Crystaline instance marked as a star.*

### 12. The lessons-transfer table

| # | theory lesson (source) | design decision for Crystaline |
|---|---|---|
| 1 | **base-vs-extension lever** [VERIFIED at source]: base `p` governs `Λ_{\max}`/`γ^*`/whole phase; extension `p^f` governs only `n/|𝔽_e|` | **choose the base prime for the proved strip; widen the extension only to lower the union term** (they don't substitute) |
| 2 | covered strips = radii where soundness is [THM] (T1) | **deploy in the crystal phase** `γ∈(γ^*,γ_J)`, not at Johnson and never at refuted capacity |
| 3 | field ladder (`deployed_..._ledger.md` §3) | **Goldilocks cells now → `21·2^{124}+1` native (`v_2=124`) for full coverage at `n=2^{24}` → `~2^{200}` witnesses for the prize box** |
| 4 | pure 2-power domains only (mixed radix admits `μ_q`-coset cube-triple structured parts the fold cannot kill) | **evaluation domain = a pure `2^v` multiplicative subgroup** |
| 5 | structural defense: in covered cells the bad list = the FRI folding fibres, enumerable [THM Lean `CharZeroGeneral`] | **poly(n) coset-monitor side-check + one transverse (extra-fold/DEEP) constraint collapses `Λ_{\max}=Λ_0→1`** |
| 6 | fold lines are low-degree → the T4 [THM] sector covers deployed folding | **use fold lines (`f_2=r_o`); if a descent caps `\deg r_o` at child rate, L4 is unconditional** — the `e_2`-dial cap is the one **[DERIV]** design assumption (§14, design around it if unavailable) |
| 7 | PQ column [DERIV+MEASURED, `pq_security_lens.md`]: arithmetic core is a count, not a search target — no quantum discount | **PQ migration = double grinding, size digests for Grover, widen the challenge field; touch nothing arithmetic** |
| 8 | exceptional-prime hygiene negligible at deployed `n` (density `~n^3/p^2<2^{-10}`) [MEASURED] | **no exceptional-prime screening step** — a lesson too: no useless machinery |
| 9 | linter GREEN-rigidity verdict (`stark_lint.py`) | **ship the certificate**: for `(field,n,ρ,δ)` in the strip, print `Λ_{\max}=Λ_0=C(n/d_0,m/d_0)` + the T1 past-Johnson proof |
| 10 | anti-drift: soundness must never cite a refuted-family conjecture | **Crystaline's soundness statement cites T1–T5 + C1 explicitly** — the product rule |

### 13. The soundness ledger and the PQ column

- **13.1 Query/list accounting [DERIV from THM, EXECUTED].** `λ=t\log_2(1/(1-δ))-\log_2 Λ_{\max}`. In a
  covered cell `Λ_{\max}=Λ_0`, so the proved radius `δ^*=1-ρ-γ^*` deploys where Johnson-only cannot. At
  Goldilocks `n=2^{20},ρ=½,λ=100`: **26 fewer FRI queries (13%) / +15.5 bits** vs Johnson — the first
  nonzero deployed-parameter number. **CONDITIONAL on the list→proximity-gap transfer at `δ^*`** = one
  named lemma with in-phase numeric support (§14.1).
- **13.2 The PQ column [DERIV+MEASURED, `pq_security_lens.md`].** Soundness splits into a **quantum-immune
  arithmetic core** (base-governed `Λ_{\max}`, `δ^*`, query soundness — a *count*, no discount) and a
  **quantum-exposed shell** (extension/hash/grinding — the cheap lever: grinding `ζ→ζ/2`, digest `→2λ`).
  The 26-query saving is preserved **exactly** post-quantum; its proof-size value is unchanged (Grover) to
  1.5× larger (BHT).

**Deployed-fields comparison [MEASURED = computed].**

| field | `\log_2 p` | crystal phase (proved) `@n=2^{20}` | verdict |
|---|---|---|---|
| BabyBear/KoalaBear/M31 | ~31 | empty (`γ^*=0.339>γ_J`) | performance king, proves nothing past Johnson |
| **Goldilocks** `2^{64}-2^{32}+1` | 64 | `(0.164,0.207)` | now-deployable |
| `21·2^{124}+1` native | 128 | `(0.082,0.207)` | full coverage, ~1 order slower prover |
| `~2^{200}`, `p≡1\bmod 2^{41}` | 200 | prize-box scale (`δ^*=0.418`) | the Proximity Prize instance |

### 14. THE CRYSTALINE PARAMETER CARDS

> **[FIGURE: the Crystaline ID card].** An identity-card layout: header "Crystaline — an information-crystal
> STARK", a portrait slot showing the crystal (F1), and fields for field/domain/rate/radius/queries, with
> a soundness-ledger table whose every row carries a `[THM]`/`[CONJ]`/`[shell]` stamp. Two cards: the
> now-deployable Goldilocks instance and the prize-box witness.*

**CARD 1 — the now-deployable instance (Goldilocks).**

| parameter | value | source / tag |
|---|---|---|
| base field `𝔽_p` | Goldilocks `p=2^{64}-2^{32}+1` (`\log_2 p=64`, `v_2(p-1)=32`) | [VERIFIED at source] |
| challenge extension | `𝔽_{p^2}≈2^{128}` (widen to `≥2^{2λ}` for PQ) | [VERIFIED at source] |
| domain | `μ_n⊂𝔽_p^×`, `n=2^{20}` (`v_2=32≥20` ✓; pure 2-power — lesson 4) | [design] |
| rate / dimension | `ρ=½`, `k=2^{19}` | [design] |
| proximity radius | `δ^*=0.336` (gap `γ^*=0.164`), **past Johnson** `δ_J=0.293` | [THM T1 licenses `δ^*`] |
| crystallization certificate | `\log_2 p=64=(1+\log_2 n)/(2γ^*)`, `γ^*=21/128` — on the melting curve | [THM T1] |
| structured params | `d_0=2^{18}`, `B=4`, `Λ_{\max}=Λ_0=C(4,2)=6` (`\log_2=2.58`) | [THM T1; literal since `d_0\mid m`] |
| FRI query count | `t^*=174` (vs `t_J=200` Johnson-only) | [DERIV from THM] |

*Soundness ledger (line by line, each stamped):*

| # | term | value | tag |
|---|---|---|---|
| L1 | query soundness `174·\log_2(1/(1-0.336))=174·0.591` | `+102.8` | **[THM T1** licenses `δ^*`**]** + [DERIV: FRI `(1-δ^*)^t`] |
| L2 | list subtraction `-\log_2 Λ_{\max}=-\log_2 Λ_0` | `-2.58` | **[THM audited T1]** |
| L3 | **net IOP soundness** | **`≈100.2`** | **CONDITIONAL** on list→proximity-gap transfer at `δ^*` = one named lemma (§14.1) |
| L4 | MCA / message-binding `ε_{\mathrm{mca}}≤\mathrm{poly}(n)/|𝔽_e|` | `<2^{-100}` | **[THM T4]** for fold-line/low-degree/scalar/near-codeword generators; **[CONJ C1]** (self-averaging) for high-degree generic lines ⟨SDP-3⟩ |
| L5 | commit/union floor `n/|𝔽_e|=2^{20}/2^{128}` | `2^{-108}` | [VERIFIED at source: 680 Thm 4.9; extension-governed] |
| L6 | Merkle digest (PQ Grover preimage) | `2λ=200`-bit | [shell; VERIFIED at source: CMS/DFMS QROM] |
| L7 | Fiat–Shamir grinding `ζ` | `20`→`40` PQ | [shell, PQ] |

**Bottom line, Card 1.** `≈100`-bit soundness, **classical and post-quantum identically** for the
arithmetic core (L1–L2 base-governed, quantum-immune), at **26 fewer FRI queries than Johnson-only**. Two
named open dependencies, both flagged in-line: (a) the list→proximity-gap transfer (L3, §14.1); (b)
self-averaging for high-degree lines (L4) — but Crystaline uses **fold lines**, whose generator is `r_o`;
if a descent caps `\deg r_o` at child rate (lesson 6, the `e_2`-dial [DERIV]) the fold sector is in the
[THM T4] low-degree sector and L4 is unconditional. **No line cites a refuted capacity conjecture.** ⟨SDP-3⟩

**CARD 2 — the prize-box witness instance.**

| parameter | value | source / tag |
|---|---|---|
| base field `𝔽_p` | `p≈2^{199.9}`, `p≡1\bmod 2^{41}` (audit witness, sympy-certified) | [MEASURED = computed] |
| domain / rate | `n=2^{41}`, `ρ=½` (also `¼,⅛,1/16` at `n=2^{42..44}`) | [design] |
| box | smooth `L`, `k≤2^{40}`, `|𝔽|<2^{256}`, `ε^*=2^{-128}` | [VERIFIED at source: 680] |
| proved radius `δ^*` | `0.418/0.667/0.792/0.853` (per rate) — **past Johnson** at every rate | [THM audited T1] |
| base LIST margin | `|Λ|≤ε^*|𝔽|` holds, 22–25-bit ε*-budget margin (81–84-bit mid-strip to `2^{256}`) | [THM audited + THM Lean + VERIFIED dictionary] |
| MCA (free interleaving) | reaches base `δ^*=0.418`; field need `≈210–213` bits, **inside `2^{256}` (≈43–46-bit margin)** | [THM T4; 680 Thm 4.7 RECALLED] |
| failure side | `ε_{\mathrm{mca}}/|Λ|>ε^*` for all `δ≥δ_{LDC}=0.495/0.746/0.872/0.936` | [DERIV + VERIFIED: Crites–Stewart] |
| residual (open) | `δ∈(δ^*,δ_{LDC})` — the fluid strip, one factor `\log n` = C1 | ⟨SDP-3⟩ |

### 15. The prize map (Proximity Prize)

The two boxed grand challenges (680; quoted in `paper_scoping.md` §4.1), summarized by Card 2:
base-code past-Johnson LIST (`δ^*=0.418..0.853`, in-box with margin); grand-challenge failure
(`δ_{LDC}`, unconditional); interleaved LIST inside `2^{256}` to `0.375..0.750` (erased at ρ=1/16);
free-interleaving MCA reaching base `δ^*`; the open residual `(γ_{sat},γ^*)` = C1. ⟨SDP-3⟩

*Cover-letter note (separate from the paper body): the prize's monetary/eligibility rules live at
proximityprize.org, not in 680; the submission points at Card 2's base-code LIST + free-interleaving MCA
as the concrete, proved, in-box past-Johnson statement.*

### 16. Novelty, prior-art gate, blocking list

*(Full text `paper_scoping.md` §3, §5; summarized so Part III is self-contained.)*

- **Honest novelty statement.** The char-0 mechanism and height machinery are established number theory,
  used without extension; the four novel contributions (T1 crystallization with audited constants; T3
  opacity=residue-degree delineation; T4 first in-box past-Johnson MCA; C1 no-glass=arithmetic
  self-averaging) each have no classical analogue, confirmed by `lit_sweep25`'s four NOT-FOUNDs; the
  comparative-crystallography asymmetry (BKR-on-additive; circle-neutral-to-worse) is a novel positioning.
- **Prior-art gate.** `lit_sweep25` clears the number-theory flank. Outstanding: G1 (coding-side
  Charpin-lineage sweep on coset-weight maxima), G2 (proof-systems interleaving-transfer confirm), G3
  (source re-audit of RECALLED dictionary/Lemma 2.10/Thm 4.7), G4 (⟨SDP-3⟩ decides C1's provability).
- **Blocking list.** (1) ⟨SDP-3⟩ level-3 SDP read-out; (2) ⟨P(12)⟩ defect-spectrum edge; (3) RECALLED
  source re-audits (G3); (4) prior-art sweeps G1/G2; (5) Lean gaps (Lemma 2.10/Thm 4.7 literature-only;
  T4 bigger-code step not Lean'd); (6) `Λ_{\max}=Λ_0` literal only when `d_0\mid m`; (7) the L3 transfer
  at scale (§14.1); (8) `w=2` degenerate corner.

**14.1 The one lemma behind L3 [`ca_transfer_covered_cells.md`].** The list→MCA/proximity-gap transfer in
covered cells reduces to the **cluster-count/line-rigidity lemma**: the fixed-word half is T1; the line
half has in-phase numeric support (`n=16,k=5,m=8,p=10337`: `\bar N=O(1)`, `ε_{\mathrm{mca}}=O(n)/|𝔽|`, gas
killed vs the `p=97` control) [MEASURED, exhaustive]. Falsifiable, scale-testable; the FRI fold-line-only
version is strictly easier and all deployed FRI needs.

---

## 17. Discussion and open problems

- The fluid strip `(γ_{sat},γ^*)` = the no-glass property C1. ⟨SDP-3⟩
- The two decisive measurements: the level-3 SDP read-out ⟨SDP-3⟩ and the defect-spectrum edge ⟨P(12)⟩.
- The L3 list→proximity-gap transfer at scale — the open protocol deliverable.
- Comparative crystallography as a program: is there a crystal family with a *provably* glassy defect
  physics? BKR says additive; every multiplicative measurement says no.

---

## Appendices (planned)

- **A.** Heights apparatus (Mahler, resultant, Parseval/AM–GM; `f=1` `v_p=v_𝔭`; Bombieri–Gubler).
- **B.** Full audited constants for T1 (per-rung `A_r`; absorption `K≤w^3/54`; exact `w=2^a,3·2^a`).
- **C.** The line-decoding bridge (Lean): `LineDecoding.lean`, carve-outs, the `LineKernel` hypothesis
  discharged for the low-degree sector.
- **D.** Numeric record (MITM cells, census, discriminator factorisations, capacity-law fits, the P1.6
  micro-example computation).
- **E.** External-consistency table vs 680 §3.2 and Table 1.
- **F.** Comparative-crystallography measurements (circle rank/counts; BKR-on-`μ_n`).
- **G. Exclusion table** (the named negatives X1–X7 as a reference grid).
- **H. Terminology minimap** (the crystal⟷code dictionary; the settled translation table).
- **I. Analogy ledger** (each metaphor stamped **exact** vs **expository** — corpus discipline made
  visible; see the table below).

### Appendix I preview — the analogy ledger (each metaphor stamped)

| metaphor | reading | stamp |
|---|---|---|
| `μ_n` = a 1-D crystal / lattice; FFT = Bloch–Fourier | literal | **EXACT** |
| char-0 classification = crystallographic restriction (only regular forms, exact counts `C(t+u,t)`) | literal | **EXACT** |
| the rigidity threshold = a melting/freezing curve | the curve is computed & audited; "freezing" as a *process* is not (no dynamics/temperature/Hamiltonian) | **curve EXACT / process EXPOSITORY** |
| exceptional collisions = lattice defects | classified, bounded, monoprime-saturated | **EXACT** |
| self-averaging fails ⟺ glass phase | alignment of definitions (quenched≠annealed ⟺ RSB) | **EXACT (definitional)** |
| `p` = the disorder ensemble | `p` is a parameter, not a history | **EXPOSITORY** |
| opacity ("perfect crystals are opaque") | the delineation theorem's narrative form | **EXACT (=T3)** |
| Kim–Chan supersolid arc | evidence-style precedent, not a mechanism transfer | **EXPOSITORY (methodological)** |
| Ring-LWE structure-vs-hardness | question-level parallel only | **EXPOSITORY** |

---

## Figure / table inventory (binding) — §F

**Figures.** phase diagram ×3 (P1.3 cartoon / body annotated / Part III deployed+ledger); the crystal
(F1); the prism (F2); the two meters (F3); the entropy-ledger bars (F4); the defect/discriminator (F5);
the descent ladder (§6→T1); the microscope panel (§10→C1); the three crystals (§11); the tool map
(§10/App.); the Crystaline ID card (§14, two cards).

**Tables.** theorem summary T1–T5+C1 (P1.5); multi-axis evidence (§10); defect-family (F5 / App.D);
deployed-fields comparison (§13); the soundness ledger with PQ column (§13–14). Appendices: exclusion
table (G), terminology minimap (H), analogy ledger (I).

---

## Per-section content pointers (corpus map)

| section | primary notes |
|---|---|
| P1 miniature | `NAME_v2_assessment.md`, `paper_terminology_policy.md`, `glass_reading_of_self_averaging.md`, `sos6_sdp_levels12_vacuous.md` (micro-example ground truth) |
| F1 crystal | `glass_reading_of_self_averaging.md` §2, `paper_terminology_policy.md` §2c |
| F2 prism | `THE_ROOT.md`, `condenser_lower_bound_verdict.md` §5 |
| F3 two budgets | `audit_norm_per_rung_PROMOTED.md` §1 |
| F4 entropy ledger | `it_lens_for_fri_starks.md` |
| F5 defects | `blockfree_census_B4.md`, `pte_bridge_and_pure_products.md` |
| §6 T1 | `audit_norm_per_rung_PROMOTED.md` |
| §7 T2 | `witt_level3_and_fold_interlock.md` §1 |
| §8 T3 | `incomplete_splitting_delineation.md` |
| §9 T4/T5 | `cluster_count_covered_cells_degree_stratified.md`, `union_tightening_and_z0_emptiness.md` |
| §10 C1 | `gas_death_capacity_law.md`, `budget_sharing_no_law.md`, `pte_discriminator_predictive_tests.md`, `blockfree_census_B4.md`, `witt_level3_and_fold_interlock.md` §2, `sos6_sdp_levels12_vacuous.md`, `glass_reading_of_self_averaging.md` |
| §11 comparative | `circle_domain_frobenius.md`, `condenser_lower_bound_verdict.md`, `field_property_desiderata.md` A.5 |
| §12–15 Crystaline | `deployed_field_design_and_ledger.md`, `field_property_desiderata.md`, `pq_security_lens.md`, `ca_transfer_covered_cells.md`, `cluster_count_covered_cells_degree_stratified.md` §6, `prize_claim_envelopes_in_phase.md` |
| §16 novelty/gate | `lit_sweep25_Sinnott_Weber_BakerYu.md`, `paper_scoping.md` |

*Everything marked ⟨SDP-3⟩ is contingent on the level-3 SDP read-out; ⟨P(12)⟩ on the defect-spectrum-edge
measurement. Part III's cards are written so every soundness line carries its own tag; the only non-theorem
citations are the L3 lemma and the L4 high-degree self-averaging, both flagged in place.*
