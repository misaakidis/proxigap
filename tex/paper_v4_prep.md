# Preparation dossier for `information_crystals.tex` (paper v4)

*Paper-writer preparation phase, 2026-07-22. Reading/collection complete; this dossier is the
plan to be approved before any `.tex` body is written. Title is exactly **"Information Crystals"**
(no subtitle; user directive). Binding inputs: `notes/paper_terminology_policy.md` (Amendments
1--6, all read; Amendment 6 retires "rung"), `notes/paper_scoping.md`, `notes/general_crystal_theorems_G1-G4.md`,
the theorem source notes, and the user-approved section specification. This file is prep, not
paper prose.*

---

## 0. Terminology locks applied throughout (from the policy + amendments)

- Sole in-text coinage: **arithmetic self-averaging**. "Information crystal" is a title-level /
  defined term (defined in the abstract's first sentence, then used descriptively).
- Physics winners (Amendment 4): **two-fluid decomposition / condensate / gas** (structured vs
  residual), **melting curve / freezing threshold**, **defect / defect spectrum**, **quenched /
  annealed**, **systematic-absence lemma** (the old "core-invisibility").
- **Amendment 6 (binding):** "rung" is retired. One fold $\mu_m\to\mu_{m/2}$ = **decimation
  step**; a committed tower level = **layer**; an interactive challenge/commit = **round**. T1 is
  the **norm rigidity theorem**, stated so that *each decimation step contributes a full factor
  $\log p$*. "A Diamantane per rung" $\to$ "a Diamantane emitted per layer".
- Exceptional/forced dichotomy replaces forced/accidental; "accident/sporadic" never appear in the
  paper. Exceptional primes = the classified conspiracy family.
- KEEPs: defining set, syndrome, fibre, error-locator polynomial, $\Lambda_{\max}$, block-free
  stratum, reduced configuration, 680 vocabulary wholesale (proximity gaps, CA/MCA, line-decodable,
  agreement set, $\varepsilon_{\mathrm{pg}}\le\varepsilon_{\mathrm{ca}}\le\varepsilon_{\mathrm{mca}}$,
  IRS interleaving, the two grand challenges).
- Artifacts (Amendment 5): **Diamantane** (compressor), **Crystalline** (STARK). Canonical relation
  sentence verbatim: *"Crystalline is Diamantane iterated along the canonical renormalization flow,
  together with challenges and commitment."*

---

## 1. Narrative spine (user-approved)

A constructive **journey**, classical register (Shannon/Turing/Erdos/Newton/Einstein): measured
declarative prose, no marketing, no bullet body text, analogies only where they carry content.
Begin at full generality (a bare finite field, a plain RS code, the list question); introduce
smoothness, the two-power domain $\mu_n$, and every concept only when the construction needs it.
The term **"information crystal" is NOT in the opening** --- it is *named mid-paper* (end of
Section 2), once the smooth domain + folding + coset structure have been assembled and the object
has earned the name. No failure catalogue anywhere; dead ends appear only in Appendix C as neutral
structural lemmas (facts about the object), never as "we tried X".

Two pending-measurement flags, each placed at exactly one cite:
**\sdpthree** (level-3 SDP read-out; gates the *provability* of C1) in Section 8;
**\P(12)** (the $k\ge11$/$m\ge12$ defect-spectrum edge) in Section 5. Both phrased "measurement in
progress".

---

## 2. Section-by-section outline with content assignments

Numbering follows the user's binding section list. Primary source notes named per section.

**1. Introduction.**
Conjecture-drift hook (three capacity conjectures refuted: Crites--Stewart 2025/2046, KKH 2026/782,
Diamond--Gruen 2025/2010). The deployed object: RS on a two-power multiplicative subgroup
$\mu_n\subset\mathbb{F}_p^\times$, the FFT domain. $\Lambda_{\max}$ as the worst-case list size /
coset weight-distribution maximum (Charpin lineage). The Johnson-to-capacity gap as the arena. The
four result groups previewed. Honesty-of-status paragraph (proved / measured / derived / verified /
conjectured). *Sources:* `NAME_v2_assessment.md`, `paper_scoping.md` (novelty statement),
`it_lens_for_fri_starks.md` (framing), 680.

**2. The construction (bare field $\to$ RS code $\to$ folding $\to$ smooth domain).**
Definitions introduced by necessity: $\mathbb{F}_p$; $C=\mathrm{RS}[\mathbb{F}_p,L,k]$, rate,
proximity radius, agreement $m=(1-\delta)n$, excess $w=m-k$; the syndrome map
$E_w:M\mapsto(S_1,\dots,S_w)$ and its fibres = cosets of the narrow-sense BCH code with defining
set $\{\zeta^1,\dots,\zeta^w\}$; worst-case list size $\Lambda_{\max}=\max_z|E_w^{-1}(z)|$. Why
efficiency forces a *smooth* domain: the FFT wants $L=\mu_n$, $n=2^v$, $n\mid p-1$. The folding /
decimation map $x\mapsto x^2$ and the field-norm identity
$\sigma_M(X)\sigma_M(-X)(-1)^m=\sigma_{M^2}(X^2)$ with $S_{2j'}(f)=2S_{j'}(\bar f)$
--- this is **G4**, the canonical decimation / renormalization flow, introduced here as the
tower down which everything descends. The coset structure $\mu_{d_0}$, $d_0$ = least two-power
$>w$, $B=n/d_0$; the **structured part** $\Lambda_0=C(B,m/d_0)$ (condensate) and the **block-free
stratum**. **Name the object here:** "$\mu_n$ is literally a one-dimensional lattice on the circle,
the FFT is its Bloch--Fourier theory; a code carried by such a lattice is an *information crystal*."
*Sources:* `general_crystal_theorems_G1-G4.md` (G4 verbatim), `audit_norm_per_rung_PROMOTED.md` §1
(norm identity), `glass_reading_of_self_averaging.md` §2, `paper_terminology_policy.md` §2.

**3. The characteristic-zero classification (rigidity).**
THE ROOT: $n\mid p-1 \Leftrightarrow p$ splits completely in $\mathbb{Q}(\zeta_n)\Leftrightarrow$
Frobenius trivial on $\mu_n$ (Neukirch). A collision is a **vanishing sum of roots of unity**
(Mann; Conway--Jones; Lam--Leung); its $\varphi(n)$ Galois conjugates are independent constraints
in char 0, and complete splitting collapses the rank to 1 --- the price of FFT-friendliness. The
mod-$\mathfrak p$ dichotomy as a *pair*: Dvornicich--Zannier (mod-$\ell$) + Voloch / Derksen--Masser
(mod-$\mathfrak p$). **G1 (crystallographic restriction):** the char-0 form-set is exactly the
windowed Lam--Leung cone; on a two-power domain it collapses to complete $\mu_{d_0}$-coset
exchanges, count $\Lambda_0$; pure-two-power restriction is *forced* (mixed-radix cube-triples are
richer, measured). **G3 (symmetry classification):** the fibre symmetry group is exactly the
dilation group $\mu_n$ (order $n$) with the order-2 complement duality; Galois breaks the window;
$\mathrm{Aut}(\mathbb{F}_p)=1$; reduction mod $p$ cannot enlarge the group --- hence orbit-events
are the correct statistical unit, and the systematic-absence (extinction) lemma. The heights
apparatus (the two budgets): $N(f_D)=\mathrm{Res}(\Phi_n,f_D)\in\mathbb{Z}$, archimedean ceiling
$|N|\le(2k_\Delta)^{n/4}$ vs $\mathfrak p$-adic floor $v_p(N)\ge\lceil w/2\rceil$. Then the three
rigidity theorems: **T1 norm rigidity theorem** (threshold $(1/2\gamma)(1+\log_2 K)$ under
$K\le w^3/54$; unconditional $(3/4\gamma)$; exact per-decimation-step $A_r$; each decimation step
contributes a full factor $\log p$); **T2 v=1 half-threshold law** (fold$\times$Witt, exactly half
the T1 threshold; polynomial phase $p>n^{\Theta(1/\gamma)}$, *not* $Cn$); **T3 delineation**
(Frobenius forcing, true defining set = $p$-cyclotomic-coset closure $\bar U$, $|\bar U|\approx
(2/3)wf$, melting $\propto1/(f\gamma)$; the missing $\log n$ = residue degree $f$). *Sources:*
`THE_ROOT`, `condenser_lower_bound_verdict.md` §5 (DZ pair), `general_crystal_theorems_G1-G4.md`
(G1,G3), `audit_norm_per_rung_PROMOTED.md`, `witt_level3_and_fold_interlock.md` §1,
`incomplete_splitting_delineation.md`.

**4. The melting curve.**
Read the T1 threshold as a curve in the $(\delta,\log_2 p)$ plane: the melting/freezing boundary.
Above the curve the crystal is frozen: $\Lambda_{\max}=\Lambda_0$ exactly (char-0 value; literal
$=C(B,m/d_0)$ when $d_0\mid m$, else $C(B,\lfloor B/2\rfloor)$) --- the structured part is the
*entire* list, and the encoding of a configuration is **lossless** (this is the hook into
Diamantane, forward-referenced). The phase diagram (spine figure) with bands: broken / classical /
crystal phase / conjectural strip / capacity. Deployed points overlaid (field ladder table:
BabyBear/KoalaBear/M31 empty; Goldilocks nonempty; native $\sim2^{128}$; prize-box $\sim2^{200}$).
The field ladder is now backed by an **exhaustive** search (`field_search_artifacts.md`, landed
after v1 of this dossier): among 827 NTT-friendly primes with $v_2\ge27$, **BabyBear is the unique
$\le31$-bit prime** and **Goldilocks the unique clean-Solinas 64-bit prime** ($\gamma^*$ depends
only on $\log_2 p$, so no 64-bit prime improves coverage); a new datapoint, the 34-bit Solinas prime
$129\cdot2^{27}+1=2^{34}+2^{27}+1$, is the minimal admissible base at the largest deployment point
$(n,w)=(2^{24},2^{12})$, where BabyBear sits below the melting minimum. State the
**coverage-vs-security caveat** here: a smaller base minimizes Diamantane's output but its flat-$k$
proved-coverage strip is empty; only a *larger base* (not any extension) buys the wide strip.
G4 reprise: the melting curve and the classification are two readings of one flow ($s=\sqrt p$ the
RG fixed point). *Sources:* `audit_norm_per_rung_PROMOTED.md` §4, `deployed_field_design_and_ledger.md`
§2--3, `field_search_artifacts.md`, `gas_death_capacity_law.md` §3.

**5. Disorder and opacity.**
The exceptional primes: defects surviving crystallization with no char-0 explanation. The **defect
spectrum** / resultant discriminator $N=\pm2^a p^{\lceil w/2\rceil}$ (monoprime-saturated);
ordinary excesses are char-0-structural ($N=0$) or prime-shared. The classified bounded family
$\{1217,1249,2113,2273,2657\}$ at $n=32$ ($\Lambda_{\max}$ stays 2). **\P(12)** flag placed here
(defect census complete only through $k\le10$; the $k\ge11$ edge is a measurement in progress).
The **opacity principle** ("perfect crystals are informationally opaque") = the narrative form of
T3: provability scales with the disorder parameter $f$; the deployed $f=1$ domain is maximally
opaque. **G2 comparative defect dichotomy:** multiplicative $\mu_n$ hosts $O(1)$ structured forms;
additive (binary-tower / Binius) hosts $N^{\Theta(m)}$ (BKR subspace polynomials) --- defects are
native to additive crystals; BKR transported to $\mu_n$ yields exactly the block-full binomials
$=\Lambda_0=O(1)$. Guard-rail: not a Binius security claim. The **piezoelectric selection rule**
belongs to the analogy ledger but is previewed here: $-1\in\mu_n$ makes the crystal
centrosymmetric. **A deployed instance of the delineation, placed here as a remark:** the NIST
CRYSTALS lattice schemes operate in power-of-two cyclotomic rings $\mathbb Z_q[x]/(x^N+1)$ ---
exactly the pure-two-power multiplicative crystals of this paper --- and **Kyber's "incomplete NTT"
is a literal instance of incomplete splitting at residue degree $f=2$** ($q=3329$, $v_2(q-1)=8<9$,
so $\mu_{256}\subset\mathbb F_q^\times$ but $\mu_{512}\not\subset$, and $x^{256}+1$ factors into 128
quadratics), whereas Dilithium and Falcon are perfect crystals ($f=1$, complete NTT). This is the
delineation identity, not a metaphor (`pq_crystals_connections.md` §1, [verified at source]). The
comparative table gains a **fourth family slot reserved for the circle / ECFFT domains study now in
flight** (`circle_ecfft_domains.md`, pending; working hypothesis: circle $=$ our crystal in the
quadratic extension, THE ROOT mirrored to $n\mid p+1$; ECFFT $=$ an isogeny-chain flow with the
disorder ensemble shifting from primes to curves). *Sources:* `blockfree_census_B4.md` (+ addendum),
`pte_bridge_and_pure_products.md`, `pte_discriminator_predictive_tests.md`,
`incomplete_splitting_delineation.md`, `general_crystal_theorems_G1-G4.md` (G2),
`circle_domain_frobenius.md`, `pq_crystals_connections.md`, `circle_ecfft_domains.md` (pending).

**6. Lines: correlated agreement and proximity gaps.**
Adopt 680 vocabulary wholesale: line $\mathcal F=\{f_1+\gamma f_2\}$, line-decodable
$(\delta,\alpha,\beta)$, correlated agreement (CA), mutual correlated agreement (MCA), agreement
set $S$, the chain $\varepsilon_{\mathrm{pg}}\le\varepsilon_{\mathrm{ca}}\le\varepsilon_{\mathrm{mca}}$
(680 Fact 4.5), IRS interleaving. **T4 degree-stratified cluster theorem:** cluster count $\bar N$
splits by generator degree $d_2$; low-degree sector ($d_2<t$, augmented code in-phase) gives
$\bar N\le(d_0'-w')C(B',\lfloor B'/2\rfloor)=\mathrm{poly}(n)$; composed with the machine-checked
line-decoding bridge ($\varepsilon_{\mathrm{mca}}\le(\bar N\lfloor n/(t+1)\rfloor+n\bar L+1)/|\mathbb F|$)
and the scalar/near-codeword carve-outs (the naive lemma is FALSE on raw lines --- carve-outs
load-bearing), yields unconditional $\varepsilon_{\mathrm{mca}}(C,\delta^*)\le O(n^2)/|\mathbb F|$.
High-degree residual IS C1. Prize envelopes: base-code past-Johnson LIST
$\delta^*=0.418/0.667/0.792/0.853$; grand-challenge failure $\delta_{LDC}=0.495/0.746/0.872/0.936$;
free-interleaving MCA reaches base $\delta^*$ (680 Thm 4.7), field need $\approx210$--$213$ bits
inside $2^{256}$ ($\approx43$--$46$-bit margin). The **challenge box with corrected margins**
(smooth $L$, $k\le2^{40}$, $|\mathbb F|<2^{256}$, $\varepsilon^*=2^{-128}$): mid-strip need
$\approx172$--$175$ bits, **margins $\approx81$--$84$ bits** (the CORRECTED in-body numbers ---
supersede the old $\sim119$/$137$-bit figures). *Sources:*
`cluster_count_covered_cells_degree_stratified.md`, `ca_transfer_covered_cells.md`,
`union_tightening_and_z0_emptiness.md`, `prize_claim_envelopes_in_phase.md`,
`eprint680_quantifier_and_box.md` (CORRECTED block), `audit_norm_per_rung_PROMOTED.md` §4.

**7. Below the melting curve (the gas phase).**
The residual (block-free) collisions as a Poisson gas; **T5 the $O(d_0)$ agreement-level union**
(disjoint partition by exact agreement + dyadic square-rooting $\Rightarrow n\to O(d_0)$; $O(B)$
refuted as a counting bound); companion $E_w(M)=0\Rightarrow$ block-full (char-0), and small-$p$
$G_{bf}(0)=0$ is capacity not obstruction (336 block-free $z=0$ sets when super-critical). The
**capacity law:** gas death = uniform event-floor crossing 1; quenched death = annealed death to
Poisson accuracy; the proved/measured distance is the ratio $(1+\log_2 n)/(2H)\approx3$ = the one
factor $\log n$. *Sources:* `union_tightening_and_z0_emptiness.md`, `gas_death_capacity_law.md`,
`blockfree_census_B4.md`.

**8. Arithmetic self-averaging.**
**C1** in final amended form: over the prime disorder ensemble the worst-case list count on the
block-free stratum below the melting curve is self-averaging (quenched = annealed up to
$\mathrm{poly}(n)$), anchored to $R_X=\mathrm{Var}(X)/\mathbb E[X]^2\to0$; *primes are
interchangeable disorder, up to a classified sparse family of exceptional primes with bounded
effect.* The glass reading: failure of self-averaging is the defining signature of a glass phase;
the conjecture asserts no glass. Equivalence to the T4 high-degree residual / the self-similar
coset convolution / the barred joint-moment count. **\sdpthree** flag placed here (level-3 SDP is
the last unexcluded collective mechanism; measurement in progress; a null closes the strongest
template-fair real degree-6 channel and leaves the $O(1)$-vs-$\mathrm{poly}$ separation open). The
multi-axis anti-glass evidence table is deferred to Appendix A but summarized. *Sources:*
`NAME_v2_assessment.md`, `glass_reading_of_self_averaging.md`, `gas_death_capacity_law.md`,
`sos6_sdp_levels12_vacuous.md`, `pte_discriminator_predictive_tests.md`.

**9. Artifacts.**
**9.1 Diamantane** (compressor): $M\mapsto E_w(M)+O(1)$ condensate index; $O(n\log n)$ via FFT;
lossless above the melting curve; overhead ratio $\approx\log n/2H$. **The optimality claim must be
stated honestly (dialogue-settled, `SESSION_2026-07-22_dialogue_captures.md` §1):** Diamantane does
**not** beat entropy/arithmetic coders on *raw* position-only sparse sets --- there the floor is
$\log_2 C(n,w)$ and enumerative coding meets it to $O(1)$, while Diamantane pays a constant factor
$\approx2\log_2 p/\log_2(n/w)$ (measured $5$--$11\times$ at deployment points). The optimality lives
in a **different source class**: a $w$-sparse *vector* over $\mathbb F_p$ (positions and values),
entropy $\approx w\log_2 p$ in the melting regime $\log p\gg\log n$, where the ratio is
$\approx2$ and the route from $2$ toward $1$ (half the syndrome budget sufficing) is the v=1 law's
half-threshold separation, conditional on C1 --- that is the content of "**Shannon-optimal
$\Leftrightarrow$ C1**". The class advantages no entropy coder has: **linear** ($O(\log n)$ update
per edit vs full re-encode), **robust** (it *is* a decoder --- corruption below the melting curve is
corrected for free), **composable** (its outputs are the layers Crystalline commits). Paper-ready
line: entropy coders reach the floor but produce opaque, fragile, non-composable bits; Diamantane
pays the opacity price $\approx\log n/2H$ and buys linearity, robustness, and verifiability --- and
C1 is precisely the statement that no further price is owed. The **free-excitations framing**
(`crystal_lessons_optimality.md` lesson 1) belongs beside this optimality discussion: ground state
$=$ $O(1)$ description; each defect costs exactly its entropy with no interaction terms left
uncompressed; residual interactions beyond $\mathrm{poly}(n)$ would contradict C1. A diamondoid is a
finite self-contained fragment of the diamond lattice (chemistry reading, stated once).
**Overhead-ratio table** (`field_search_artifacts.md` §2): output $D=w\log_2 p+\log_2\Lambda_0$;
ratio $<1$ vs the sparse-source optimum, $2.6$--$3.4\times$ vs position-only, and a smaller base is
strictly better ($1.85$--$2.05\times$ smaller $D$ than Goldilocks). **9.2 Crystalline** (STARK):
soundness cites only T1--T5 + C1 (the anti-drift rule); *= Diamantane iterated along the canonical
renormalization flow of G4, plus challenges and commitment* (canonical relation sentence).
Lessons-transfer table (theory lesson $\to$ design decision), the base-vs-extension lever (**one
permitted image, used once: the crystal is grown in the smallest field that sustains it; the probes
that interrogate it live in the extension --- bulk and instrument, one lattice**), pure-two-power
domain, PQ column (arithmetic core takes no quantum discount), two parameter cards (Goldilocks
now-deployable; prize-box witness). Two disjoint base fields per artifact are **forbidden by
composition** (Crystalline's layers *are* Diamantane outputs; a field crossing needs a
non-arithmetic bridge that destroys the linearity making layers syndromes) --- nested fields, not
disjoint ones (`SESSION_2026-07-22_dialogue_captures.md` §2, `field_search_artifacts.md` §3).
One guarantee read twice: statically losslessness (Diamantane), interactively soundness
(Crystalline). Equivalence display: **Diamantane Shannon-optimal $\Leftrightarrow$ arithmetic
self-averaging $\Leftrightarrow$ Crystalline sound at capacity radii.** Prize map subsection (Card 2
= the in-box witness). The §9 figure `fig_artifacts_diamantane_crystalline.svg`. *Sources:*
`deployed_field_design_and_ledger.md`, `field_property_desiderata.md`, `pq_security_lens.md`,
`it_lens_for_fri_starks.md`, `cluster_count_...md` §6, `prize_claim_envelopes_in_phase.md`.

**Appendix A --- Evidence inventory.** Numerical experiments, censuses, the predictive
discriminator tests: the multi-axis anti-glass table (capacity law; Witt L2/L3 null; rank-reduction
null; budget-sharing null; repulsion null; PTE bounded-$p$ family), the MITM cells, the
discriminator factorizations, the capacity-law fits, the $n=16,p=17,w=3,m=6$ micro-example (worst
fibre $\Lambda=5$).

**Appendix B --- Analogy ledger.** The physics dictionary, each metaphor stamped exact vs
expository (crystal/lattice EXACT; crystallographic restriction EXACT; melting *curve* EXACT /
*process* EXPOSITORY; defects EXACT; self-averaging$\leftrightarrow$glass EXACT-definitional;
opacity=T3 EXACT; $p$-as-disorder-ensemble EXPOSITORY; Kim--Chan supersolid arc EXPOSITORY-
methodological; Ring-LWE structure-vs-hardness EXPOSITORY). Includes the **piezoelectric selection
rule**: $-1\in\mu_n$ makes the crystal centrosymmetric, forbidding odd cross-response; genuine
piezoelectricity only on mixed-radix cube-triples.

**Appendix C --- Structural lemmas (neutral).** X1--X7 stated as facts about the object, never as
attempts: Witt-carry axis inert through level 3; local-profile genericity (rank reduction
re-derives the block dichotomy); no budget-sharing law (content is the count); PTE bridge is
per-pair (Erdos--Szekeres floor $O(1)$ for spread exponents); no measured repulsion
(conditioning $\to$ surplus); classical BCH/HT/Roos capture no $f$-gain; SOS degree-6 levels 1--2
validated-vacuous (level 3 pending, cross-referenced to \sdpthree). *Sources:*
`jet_witt_carry_axis.md`, `witt_level3_and_fold_interlock.md` §2, `yuan_zhu_local_profile_exclusion.md`,
`budget_sharing_no_law.md`, `pte_bridge_and_pure_products.md`, `gcd_subspace_triage.md`,
`condenser_lower_bound_verdict.md`, `sos6_sdp_levels12_vacuous.md`.

**Appendix D --- Terminology table.** The crystal$\leftrightarrow$code dictionary and the settled
translation table (corpus term $\to$ paper term), including the Amendment-6 replacements.

---

## 3. Theorem-number mapping (corpus ad-hoc label $\to$ paper number)

The paper renumbers coherently (auto-numbered by section) and references only its own numbers. A
mapping comment sits at the top of `information_crystals.tex`. Proposed labels:

| corpus label | paper environment / label | short name in paper | status |
|---|---|---|---|
| G4 | Prop/Thm `thm:flow` (Sec. 2) | canonical decimation (renormalization) flow | [proved]/organizational |
| ROOT | stated inline (Sec. 3) | $n\mid p-1\Leftrightarrow$ Frobenius trivial | textbook |
| G1 | Thm `thm:classification` (Sec. 3) | crystallographic restriction (char-0 forms) | [proved]/[Lean binary case] |
| G3 | Thm `thm:symmetry` (Sec. 3) | symmetry classification (dilation group) | [proved audited] |
| T1 | Thm `thm:normrigidity` (Sec. 3) | **the norm rigidity theorem** | [proved audited] |
| T2 | Thm `thm:vone` (Sec. 3) | the v=1 half-threshold law | [proved this-session/derived] |
| T3 | Thm `thm:delineation` (Sec. 3) | the delineation (opacity) theorem | [proved] |
| G2 | Thm `thm:dichotomy` (Sec. 5) | comparative defect dichotomy | [proved lit. + derived] |
| T4 | Thm `thm:cluster` (Sec. 6) | degree-stratified cluster theorem | [proved this-session] |
| T5 | Thm `thm:union` (Sec. 7) | the $O(d_0)$ agreement-level union | [proved] |
| C1 | Conj `conj:selfaveraging` (Sec. 8) | arithmetic self-averaging | [conjecture] \sdpthree |
| X1--X7 | Lemmas `lem:x1`..`lem:x7` (App. C) | structural lemmas (neutral) | [measured]/[derived] |

Note: the two "companion" facts (char-0 converse $E_w(M)=0\Rightarrow$ block-full; the systematic-
absence/orthogonality lemma) will be stated as short propositions/lemmas inside Sec. 3/7, not given
top-level T-numbers.

---

## 4. Figures and tables intended

**Figures.**
1. Phase-diagram spine (recurs $\times3$: Sec. 4 cartoon, Sec. 6/annotated, Sec. 9 deployed+ledger).
   Rendered as a compact self-contained diagram; if no drawing package is available it degrades to a
   labelled table.
2. `figures/fig_artifacts_diamantane_crystalline.svg` in Sec. 9, via
   `\IfFileExists{...pdf}{\includegraphics}{framed placeholder naming the SVG}` --- guarded so the
   build never breaks with no SVG$\to$PDF converter present. Caption states the source is SVG.
3. (Optional, only if it clarifies) the descent-ladder / decimation cartoon for Sec. 3; the crystal
   (lattice + coset-exchange) for Sec. 2. Kept minimal.

**Tables.**
- Theorem-summary table (Sec. 1 or 4).
- Field-ladder / deployed-fields comparison (Sec. 4 / Sec. 9): BabyBear/KoalaBear/M31 (empty),
  Goldilocks $(0.164,0.207)$@$2^{20}$, $21\cdot2^{124}+1$ native $(0.082,0.207)$, $\sim2^{200}$
  prize-box.
- Corrected prize-box strip table (Sec. 6): per-rate $\gamma^*$, Johnson gap, strip, mid-strip need
  $\approx172$--$175$ bits, margin $\approx81$--$84$ bits.
- Prize envelopes (Sec. 6): $\delta^*$, $\delta_{LDC}$, residual per rate.
- Multi-axis anti-glass evidence table (App. A).
- Defect-family table (App. A): the five exceptional primes, resultant, $v_p$.
- Two Crystalline parameter cards (Sec. 9).
- Terminology / analogy-ledger tables (App. B, D).

Design investment will be calibrated with the `artifact-design` skill only if an HTML/visual
artifact is ever requested; the paper itself is LaTeX and needs no such skill.

---

## 5. Contradictions between sources and proposed resolutions

Resolution rule (user-set): favor later-dated notes and in-body CORRECTED blocks.

1. **Prize-box margins.** `eprint680_quantifier_and_box.md` §3 (older) gives $\sim119$-bit margin /
   $\sim137$-bit need; its own CORRECTED block and `audit_norm_per_rung_PROMOTED.md` §4 give the true
   figures. **Resolve:** use the CORRECTED numbers --- mid-strip need $\approx172$--$175$ bits,
   **margins $\approx81$--$84$ bits** (per-rate $84.4/83.4/82.4/81.4$), $\gamma^*\approx0.082$--$0.084$.
   The base-code phase-edge $\varepsilon^*$-budget need is $175$--$178$ bits with $22$--$25$-bit
   spare to the $2^{200}$ witness (`prize_claim_envelopes_in_phase.md` §1); the $81$--$84$ figures
   are the *mid-strip* margins to the $2^{256}$ ceiling. Paper states both cleanly, labelling which
   is which; the headline "corrected margins 81--84 bits" is the mid-strip $2^{256}$ figure per the
   binding spec.

2. **Units conflation (two $k$'s, two $m$'s).** The challenge's $k\le2^{40}$ is the RS *dimension*;
   the theorem's $K=|M\triangle M'|\le\min(2m,n)$. The challenge's $m$ = interleaving degree of
   $C^{\equiv m}$; the corpus $m$ = agreement size. **Resolve:** keep both distinct with explicit
   notation ($k$ dimension / $K$ symmetric difference; $m$ agreement / interleaving spelled out).

3. **Absorption bound.** `norm_per_rung` §2.2 says $K\le w^2/8$; the audit proves $K\le w^3/54$.
   **Resolve:** state $K\le w^3/54$ (audit), note $w^2/8$ valid-but-conservative.

4. **Gas-death scale.** Upstream "$p\approx n^2/4$" vs the capacity law $N_{bf}^{2/w}$. **Resolve:**
   the capacity law; $n^2/4$ was a small-cell ($n=16,w=3$) coincidence (`blockfree_census_B4.md` §4,
   `gas_death_capacity_law.md`).

5. **Max-in-deep-sector.** Holds on *full* fibres (38 cells, zero-or-short) but the block-free
   worst case is *bulk*. **Resolve:** state the bifurcated form; the deep-sector maxima are
   condensate-carried, the block-free residue is bulk-generic (`SESSION_2026-07-21_directions.md`
   §3). Paper uses only what it needs (T5's char-0 converse; not the retired z=0 reduction claim).

6. **p=1249 "isolated" vs FAMILY.** The m=8 read said isolated; the completed m=10 census + addendum
   promote it to the family $\{1217,1249,2113,2273,2657\}$. **Resolve:** the FAMILY (later-dated).

7. **DZ provenance.** `refs/dvornicich2002.pdf` does not exist in-repo; an older note claimed "read
   at source". **Resolve:** cite the mod-$\mathfrak p$ dichotomy as a *pair* --- Dvornicich--Zannier
   (mod-$\ell$, via KKPR) + Voloch / Derksen--Masser (mod-$\mathfrak p$) --- not to a nonexistent
   local PDF (`condenser_lower_bound_verdict.md` §5).

8. **T2 threshold phrasing.** "$p>Cn$" is loose shorthand; the true statement is the polynomial
   phase $p>(2K)^{1/(4\gamma)}=n^{\Theta(1/\gamma)}$ (half the T1 exponent).
   **Resolve:** the polynomial-phase form.

9. **$\Lambda_{\max}=\Lambda_0$ literal.** Only when $d_0\mid m$; else the char-0 max
   $C(B,\lfloor B/2\rfloor)$. **Resolve:** carry the caveat wherever $\Lambda_0$ is asserted as the
   list; parameter cards choose $d_0\mid m$ instances so the literal form holds.

10. **Title.** Policy history shows "Cyclotomic rigidity..." $\to$ "Vanishing-sum rigidity..." $\to$
    (Amendment) "Information Crystals: ...subtitle". **Resolve:** per the latest user directive the
    title is exactly **"Information Crystals"** with **no subtitle**. "Vanishing-sum rigidity" and
    "arithmetic self-averaging" survive only as internal section glosses / the sole coinage.

11. **"rung" in source notes.** Every theorem source uses "rung" freely. **Resolve (Amendment 6):**
    translate on ingestion --- decimation step / layer / round; T1 = norm rigidity theorem. The
    shorthand must not leak into the paper.

Non-conflicts noted for the record: the norm-per-rung "$1/\gamma$ four ways is one object" was a
narrative unification, not a derivation (`sos_status_narrowed.md`) --- the paper will not assert a
derivation there. The two $1/\gamma$ floors bound different objects and differ by a factor 2.

---

## 6. Status ledger the paper must preserve (what is what)

- **Unconditional [proved]:** G1 (binary Lean-complete), G3, T1 (audited constants), T3, T5;
  the char-0 converse; the systematic-absence lemma; the machine-checked line-decoding bridge and
  carve-outs (Lean).
- **[proved this-session, not independently audited]:** T2, T4 (the norm-rigidity-on-the-bigger-code
  step is [proved audited] not Lean'd).
- **[measured]:** all census/discriminator/capacity-law/Witt-null rows; the micro-example; the
  336 super-critical $z=0$ sets; the exceptional-prime family.
- **[verified at source]:** 680 challenge box + Thm 4.7/4.9; deployed field parameters; the physics
  external-recognizability items.
- **[conjecture]:** C1, gated on \sdpthree for its provability.
- **RECALLED / to-re-audit (carried as caveats, never inflated):** the fibre$\leftrightarrow$codeword
  dictionary $w=m-k_{RS}$, 680 Lemma 2.10 and Thm 4.7 (literature-[proved], not repo-Lean), the
  prize-box margins (computed, not source-re-audited), the L3 list$\to$proximity-gap transfer
  (per-round [derived], conditional).
- Prior-art gate outstanding before publication-grade novelty: G1 coding-side Charpin sweep,
  G2 proof-systems interleaving-transfer confirm, G3 source re-audit, G4 = \sdpthree. Stated in the
  novelty/blocking paragraph, not hidden.

---

*End of dossier. Awaiting the go message before writing `information_crystals.tex`. The `.bib`
(`information_crystals.bib`) is drafted locally and uncommitted; it is not paper prose.*
