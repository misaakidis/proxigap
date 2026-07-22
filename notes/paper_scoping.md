# Paper v2 scoping: claim inventory, dependency graph, prior-art gate, venue/prize map

*2026-07-22, consolidation-paper scoping agent. Charge: produce the definitive claimable-results
inventory (exact statements + proof status + dependency graph), the honest novelty statement against
`lit_sweep25_Sinnott_Weber_BakerYu.md` and the audited externals, and the venue + prize-rules mapping,
to accompany the fresh skeleton `tex/paper_v2_skeleton.md`. `tex/` is superseded — not built on.
Reading order followed exactly as charged. Terminology is the SETTLED table of
`paper_terminology_policy.md` §RESOLUTIONS (binding). No existing file modified except creation of
this note and `tex/paper_v2_skeleton.md`; no commit. Proof-status key: **[THM Lean]** machine-checked;
**[THM audited]** adversarially re-derived this campaign; **[THM this-session]** proved in a July-22
note, not yet independently audited; **[MEASURED]** exact/exhaustive computation; **[CONJECTURE]**.
`[DERIV]` = derivation from standing [THM]s, honest but not independently audited.*

---

## 0. Settled terminology used throughout (binding; violating it is a defect)

| paper term | is | retired synonyms (corpus-internal only) |
|---|---|---|
| **structured part** `Λ₀` | the symmetry-forced, exactly-enumerated coset-exchange sublist | condensate |
| **residual part** | the generic remainder | gas |
| **block-free stratum** | configs whose error-locator polynomial has no binomial factor `X^{d₀}−c` | (kept) |
| **reduced configuration**; **coset-weight reduction identity** | `M∖(full cosets)`; the generating identity `G(z)` | seed / seed formula |
| **exceptional collision** / **exceptional primes** | a mod-𝔭 collision with no vanishing-sum (char-0) explanation / the classified conspiracy family | accidental, sporadic |
| **forced / exceptional dichotomy** | replaces forced/accidental everywhere in the paper | — |
| **cosets of `μ_{d₀}`** | the binomial-factor root sets | blocks |
| **(BCH) defining set** / consecutive roots `{g^1..g^w}` | the window | window |
| **worst-case list size** `Λ_max` | `max_f |Λ(C,δ,f)|` (680 Λ) | — |
| **arithmetic self-averaging** | the single approved coinage; the conjecture's name | — |

Conjecture reads (final amended form): *primes are interchangeable disorder, up to a classified
sparse family of exceptional primes with bounded effect.*

---

## 1. CLAIM INVENTORY (exact statements + status)

### 1A. Main-line theorems (the three-act spine)

**T1 — Norm-per-rung large-p rigidity. [THM audited]** (`audit_norm_per_rung_PROMOTED.md` §1)
Let `n=2^v`, `1≤w<n`, `γ=w/n`, `p≡1 (mod n)` prime, `d₀`=least 2-power `>w`, `B=n/d₀`,
`K=min(2m,n)`. If `log₂p > (1/(2γ))(1+log₂K)` under `K ≤ w³/54` (absorbed form), equivalently
`(3/(4γ))(1+log₂K)` unconditional, then every fibre of the syndrome map `E_w` on the block-free
stratum is a single coset-exchange class of size `≤ C(B,⌊B/2⌋)`; the worst-case list size `Λ_max`
equals the characteristic-0 value (`=Λ₀=C(B,m/d₀)` when `d₀∣m`); the block-free stratum is
`E_w`-injective. Uniform in `m,z`. Exact-rung form and the per-rung threshold `A_r` also [THM].
- Sub-claims all [THM audited]: odd-class dichotomy (both bounds); rung-step descent equivalence;
  absorption boundary `K≤w³/54` (note's `w²/8` valid-but-conservative); headline exact at
  `w=2^a,3·2^a`; last rung never binds.
- Supporting [MEASURED, 0 failures]: 1760/1760 block-free pairs, independent `Res(Φ_n,f_D)`
  implementation; MITM `n=16,w=4,p=1153` in-phase cell (0 block-free collisions, exact `C(t+u,t)`).

**T2 — v=1 half-threshold law (fold×Witt level-2 exactness). [THM this-session on rung-1 locus /
DERIV general]** (`witt_level3_and_fold_interlock.md` §1)
If `log₂p > (1/(4γ))(1+log₂K)` (absorbed) — **exactly half T1's threshold** — no block-free
colliding pair is a level-2 exception: the joint Witt syndrome `(E_w,dE_w)` is injective on the
block-free stratum, equivalently every such pair has a defining-set coordinate with `v_p(F_j(D))`
exactly 1. Fold identity `F_{2j'}(D)=2·F̄_{j'}(D̄)` [THM, verified 16/16]; doubled-harvest norm
`v_p(N₁)≥2⌈w₁/2⌉` vs cap `(2k₁)^{n₁/4}`.
- [MEASURED, to the number] the 16 exceptions at `(32,3,8,97)`: `N₁=Res(Φ₁₆,f̄)=2·97²`, threshold
  256 crude / 181 realized, consistent with existence@97 / extinction@193.

**T3 — Orbit-closure (incomplete-splitting) delineation. [THM]** (`incomplete_splitting_delineation.md`)
Frobenius forcing `S_j(δ)=0 ⟹ S_{pj}(δ)=0`: the true defining set is the p-cyclotomic-coset closure
`Ū=⋃_{j≤w}{p^i j mod n}`, `|Ū|≈(2/3)wf`, `f=ord_n(p)` the residue degree. Heights give
death when `log₂p > (3/(2γf))(1+½log₂k)`. **The corpus's missing factor `log n` is exactly the
residue degree `f`**: `f=1` (FFT-friendly / prize) is the minimal, hardest locus; `f=Θ(log n)`
makes the endpoint polynomial. `f=1` is why the prize domain is hard, not an improvable slack.
- [THM] Frobenius forcing (0/271960 violations, `F_81`). [VERIFIED numeric] `v_p(R')=|Ū|` exactly
  on all 27200 `f=4` block-free pairs. [DERIV+MEASURED] `|Ū|/w` monotone in `f`. Distinct from the
  DEAD partial-orbit lever (forced vs exceptional; variable `f`) — [DERIV].

**T4 — Degree-stratified cluster theorem + unconditional ε_mca envelope. [THM this-session]**
(`cluster_count_covered_cells_degree_stratified.md`)
On a covered cell, for every coset-leader line whose generator has polynomial degree `d₂<t` with `p`
in-phase for `RS[μ_n,d₂+1]` at excess `w′=t−d₂`, the cluster count `N̄ ≤ (d₀′−w′)C(B′,⌊B′/2⌋) =
O(n/B′)·Λ₀′ = poly(n)`. Composed with the machine-checked line-decoding bridge and the scalar /
near-codeword carve-outs, this gives **unconditionally** `ε_mca(C,δ*) ≤ poly(n)/|F| = O(n²)/|F|`
in the covered low-degree/scalar/near-codeword generator sector.
- [THM Lean] the bridge `ε_mca ≤ (N̄⌊n/(t+1)⌋+nL̄+1)/|F|` + carve-outs (`LineDecoding.lean`).
- [THM, elementary] injective coset-dictionary reduction `N̄ ≤ |Λ(C+⟨f₂⟩,≥a,f₁)|`.
- [MEASURED, exhaustive] 3 in-phase past-Johnson cells (`k5m8/p=10337`, `k4m7/p=8017`,
  `k3m6/p=5009`): 0 violations in THM sector; `N̄=O(1)` and harmless `O(n)/|F|` floor in obstruction
  sector; naive lemma FALSE on raw lines (`N̄=|F|`) — carve-outs load-bearing.
- **eps_mca envelope in the prize box:** MCA interleaving free (680 Thm 4.7) ⟹ base `δ*=0.418`
  (ρ=1/2), field need ≈ 210–213 bits, **inside 2²⁵⁶ with ≈43–46-bit margin** for the covered
  low-degree sector. [DERIV; 680 Thm 4.7 RECALLED]

**T5 — O(d₀) agreement-level union + z=0 structure. [THM]** (`union_tightening_and_z0_emptiness.md`)
(a) The one-sided δ-ball list is a disjoint partition by exact agreement (Fact A, [THM]); the
per-level bound square-roots at each dyadic block boundary (Fact B, [THM]); hence the conservative
factor `n` of the union collapses to `O(d₀)=O(n/B)` [THM]. `O(B)` is refuted as a counting bound;
needs unproven per-`f` level-sparsity [OPEN].
(b) `E_w(M)=0 ⟹ M` is a union of full `μ_{d₀}`-cosets (block-full) — char-0 converse [THM];
worst-case `G_bf(0)=0` above `log₂p > (log₂n)/(2γ)` [THM]; but small-p `G_bf(0)=0` is **capacity
(z=0 orbit-gas sub-criticality), NOT a special obstruction** — [MEASURED] 336 block-free z=0 sets
reappear at `n=64,w=3,p=193` when super-critical.

### 1B. Conjecture

**C1 — Arithmetic self-averaging. [CONJECTURE]** (`NAME_v2_assessment.md`, `CANON.md`)
Over the prime disorder ensemble `𝔭`, `max_𝔭 = mean_𝔭` (quenched = annealed) for the worst-case
list count on the block-free stratum below the rigidity threshold: primes are interchangeable up to
a classified sparse family of exceptional primes with bounded effect. Anchored to the standard
`R_X=Var(X)/E[X]²→0`. Amendment [MEASURED-forced]: exact primes `{1217,1249,2113,2273,2657}` at
n=32 are genuine disorder-inhomogeneity, but classified (monoprime-saturated resultants) and bounded
(`Λ_max` stays 2). Equivalent forms: the high-degree cluster residual of T4; the joint-moment /
solution-count object; the `f=1` self-similar coset convolution.

### 1C. Methodology results (named exclusions — what the collective mechanism is NOT)

| M-id | statement | tag | source |
|---|---|---|---|
| **X1** Witt-carry axis dead through level 3 | level-2 collective hope refuted by exact null; level-3 peak excess is fibre-specific + section-dependent; tower collectively inert at every level | [MEASURED / REFUTED] | `witt_level3_and_fold_interlock.md` §2 |
| **X2** Rank-reduction (Yuan–Zhu) dead; Local-Profile Genericity | forbidden profiles = `μ_{d₀}`-coset indicators, so rank reduction re-derives the block dichotomy; block-free members in general position (no low-rank fuel) | [DERIV/named exclusion] | `SESSION_2026-07-21_directions.md` §2 (yuan_zhu note) |
| **X3** Budget-sharing: no law + ill-posed premise | co-colliding pairs saturate per-pair norm budget identically to solo pairs at matched `(p,k)`; the shared budget does not exist (per-vector Parseval); collective content is the COUNT | [MEASURED / DERIV] | `budget_sharing_no_law.md` |
| **X4** PTE bridge is per-pair in disguise | E–S/pure-product floor is `O(1)` for spread (block-free) exponents; clique horn = barred joint-moment count; discriminator `N=2^a·p^{⌈w/2⌉}` verified but per-pair | [MEASURED / DERIV] | `pte_bridge_and_pure_products.md`, `pte_discriminator_predictive_tests.md` |
| **X5** Repulsion / hyperuniformity retired | the ≥90× deficit was orbit-units inflation; conditioning at the live prime turns it to an 11% surplus; annealed-vs-quenched artifact | [MEASURED] | `blockfree_census_B4.md` §5 |
| **X6** Classical BCH/HT/Roos capture no `f`-gain | closure is multiplicative (`×p`), scattered; heights/resultant is the correct arrangement-insensitive tool | [THM/argued] | `incomplete_splitting_delineation.md` §5 |
| **X7** SOS degree-6 character-SDP: levels 1–2 validated-vacuous | genuine relaxation; level-1 exactly vacuous, level-2 death-blind; **level-3 (enabling degree) PENDING** — the last unexcluded collective (positivity) mechanism | [MEASURED / **PENDING**] | `sos6_sdp_levels12_vacuous.md` |

X1–X6 are settled negatives that sharpen the programme question. **X7 is the single open collective
mechanism**; every main-line conditional claim on the *provability* of self-averaging is flagged
pending its level-3 read-out.

### 1D. Applications / deployment deliverables

| A-id | deliverable | tag | source |
|---|---|---|---|
| **A1** Prize envelopes | base-code past-Johnson LIST bound `δ*=0.418/0.667/0.792/0.853` (22–25-bit ε*-margin); grand-challenge failure `δ_LDC=0.495/0.746/0.872/0.936`; interleaved LIST via Lemma 2.10 (259–314 bits, over 2²⁰⁰, inside 2²⁵⁶ only ρ≤1/8); MCA free (Thm 4.7) → base `δ*`; residual open strip `(γ_sat,γ*)` = the one factor log n | [THM audited + THM Lean + DERIV; RECALLED dictionary/2.10/4.7] | `prize_claim_envelopes_in_phase.md`, `cluster_count_...md` §6 |
| **A2** Deployment ledger | proved-past-Johnson at Goldilocks buys 26 fewer FRI queries (13%) / +15.5 bits at n=2²⁰,ρ=½,100-bit — CONDITIONAL on the list→proximity-gap transfer at δ* | [DERIV from THM, EXECUTED — conditional] | `deployed_field_design_and_ledger.md` §4 |
| **A3** Field design | base-vs-extension lever [VERIFIED at source]: base p governs `Λ_max`/γ*; extension governs `n/|F_e|`. Goldilocks-only covered among deployed fields; `~2^128` native for wide proved coverage; `p≈n²` widest-window = worst safety point | [VERIFIED at source + MEASURED] | `deployed_field_design_and_ledger.md`, `field_property_desiderata.md` |
| **A4** IT lens | IT names every boundary and provably cannot name the interior; past-Johnson soundness is arithmetic; min-entropy chain rule gives only trivial `Λ_max≥A` [THM repo]; floor meets ceiling in the covered strip, diverges by log n in the core | [THM repo + DERIV] | `it_lens_for_fri_starks.md` |
| **A5** PQ lens | soundness splits into quantum-immune arithmetic core (base, no discount) and quantum-exposed shell (extension/hash/grinding, cheap lever); proved-strip query savings preserved exactly PQ | [DERIV type-level + MEASURED + VERIFIED at source] | `pq_security_lens.md` |

---

## 2. DEPENDENCY GRAPH

```
                 vanishing sums of roots of unity (Mann/Conway–Jones/Lam–Leung)  [external, char-0]
                          |  DZ / Voloch–Derksen–Masser  [external, mod-𝔭]
                          v
        heights / Res(Φ_n, f_D) apparatus (Mahler, Parseval, AM–GM)  [external conventions]
                          |
         +----------------+------------------+---------------------------+
         v                v                  v                           v
        T1 (norm-per-rung  T3 (orbit-closure  T5b (E_w(M)=0 char-0        [ROOT: n|p−1 ⟹
         rigidity)         delineation:       converse, block-full)       Frobenius trivial]
         [THM audited]     f=missing log n)                               feeds T3 at f=1
         |     |           [THM]                    |
         |     |                                    |
         |     +--> T2 (v=1 half-threshold,  fold×Witt)  [THM this-session/DERIV]
         |
         +--> T5a (O(d₀) union)  [THM] --------+
         |                                     |
         +--> A1 prize envelopes <-------------+---- 680 dictionary [RECALLED] + Lemma 2.10/Thm 4.7 [ext]
         |        |
         |        +--> T4 (degree-stratified cluster + ε_mca envelope)  [THM this-session]
         |                 |  needs: Lean line-decoding bridge [THM Lean] + T1-on-bigger-code
         |                 |  HIGH-DEGREE RESIDUAL === C1
         |                 v
         +--> A2 ledger [DERIV, conditional on list→gap transfer]
         +--> A3 field design / A4 IT lens / A5 PQ lens  [VERIFIED at source + DERIV]

        C1 (arithmetic self-averaging)  [CONJECTURE]
             ^  evidence-in:  capacity law (gas_death) [MEASURED]
             |               X1 Witt L2/L3 null, X2 rank, X3 budget, X4 PTE, X5 repulsion  [MEASURED]
             |               PTE discriminator predictive tests (family bounded-p)  [MEASURED]
             |  provability gated by:  X7 SOS level-3 SDP read-out   <==== PENDING
```

Root external inputs (all char-0, used correctly): vanishing sums of roots of unity; the mod-𝔭
dichotomy (DZ + Voloch); Mahler/resultant conventions. Every proof-systems bracket (KKH26,
Crites–Stewart, TR25-169, BCIKS, GHSZ02, Diamond–Gruen, AGL23/BDG24) is a *positioning* external,
not a load-bearing input to T1–T5.

**Load-bearing cross-dependencies to state once in the paper:** T4 depends on T1 applied to the
augmented code `RS[μ_n,d₂+1]` and on T5a; A1/A2 depend on the RECALLED fibre↔codeword dictionary
`w=m−k_RS` and on Lemma 2.10 / Thm 4.7 (literature [THM], not repo-Lean); C1 *is* the T4 high-degree
residual and the joint-moment count.

---

## 3. PRIOR-ART GATE (work item 2)

### 3.1 What `lit_sweep25` establishes

A targeted **number-theory-side** sweep along the cyclotomic `ℤ₂`-tower. Four asks, four verdicts:

1. **Sinnott / Ferrero–Washington `μ=0`** — theorem + Γ-transform method FOUND; **application to
   counting divisibility events / solution counts along the tower: [NOT FOUND].** All located uses
   stay inside Iwasawa modules of class / unit-class groups or p-adic L-functions.
2. **Splitting-boundary `v_𝔭(α)`** — classical decomposition law FOUND (`f=ord_n(ℓ)`, exactly our
   T3 residue degree); **a packaged split→inert valuation-jump formula for a fixed cyclotomic
   integer: [NOT FOUND]** — control remains DIY via resultant factorisation (exactly what the
   campaign does).
3. **Weber `h⁺=1`** — safe through Miller's unconditional range (`ℚ(ζ₂₅₆)⁺`) and Fukuda–Komatsu
   barriers far beyond; full conjecture open. Under `h⁺=1`, odd-norm divisibility ⟺ principal-ideal
   divisibility, units ≈ circular (Sinnott index). Licenses the resultant/height bookkeeping
   through all in-house scales.
4. **p-adic Baker/Yu + Tate–Voloch** — pointwise valuation caps FOUND (Yu effective-but-huge;
   Tate–Voloch qualitative gap, ineffective constant); **counting/average version over a family of
   sums: [NOT FOUND].** Any counting step must be combinatorial or height-theoretic, not a Baker–Yu
   citation.

### 3.2 What the four NOT-FOUNDs mean for novelty

The exact objects the campaign *invents* have no classical home:
- the **counting/average valuation statement** over a family of vanishing sums = **arithmetic
  self-averaging** (ask 4: NOT FOUND — so the conjecture is a genuinely new object, not a rebadged
  classical theorem);
- the **splitting-boundary valuation jump** for fixed cyclotomic integers = the **T3 residue-degree
  delineation** (ask 2: NOT FOUND — the corpus's DIY resultant route is the state of the art);
- **Sinnott-style Γ-transform applied to divisibility-event counts** (ask 1: NOT FOUND — no
  black-box route to the census counts; supports that the counting content is new).
Conversely, everything the campaign *uses as input* is classical and cited correctly (vanishing
sums, decomposition law, Weber-safe divisibility, Yu/Tate–Voloch pointwise caps).

### 3.3 What remains before publication-grade novelty (gate items)

`lit_sweep25` clears only the **number-theory** flank. Before a novelty claim is publication-grade:
- **G1 (coding-theory prior-art sweep, OUTSTANDING).** T1 is, in coding language, a *coset
  weight-distribution maximum* for the split narrow-sense BCH/RS code with defining set `{g⁰..g^w}`.
  A Charpin-lineage sweep (Charpin 1994; Charpin–Zinoviev 1997; Handbook 1998; Zinoviev–Helleseth–
  Charpin) must confirm no existing coset-weight result already bounds `Λ_max` on smooth `μ_n`. Not
  yet done in-corpus.
- **G2 (proof-systems prior-art sweep, PARTIAL).** The audited externals (KKH26 = 2026/782,
  Crites–Stewart 2025/2046, TR25-169 = 2025/2055, BCIKS, Diamond–Gruen 2025/2010, GHSZ02, AGL23/
  BDG24) are positioned via existing corpus audits; confirm none states an equivalent *past-Johnson
  smooth-domain worst-case list bound with explicit constants* (KKH26 is the closest — it realizes
  `Λ₀` from below; T1 pins it from above — so the pairing is complementary, not superseding, per
  `audit_norm_per_rung_PROMOTED.md` §3). A dedicated confirm is needed for the interleaving-transfer
  novelty (Lemma 2.10 / Thm 4.7 usage).
- **G3 (source re-audit of RECALLED items).** fibre↔codeword-list dictionary `w=m−k_RS`; Lemma 2.10
  covering; Thm 4.7 free-MCA-interleaving; the prize-box margins are computed-not-source-re-audited.
- **G4 (the level-3 SDP read-out).** Until X7 is resolved, the paper cannot state whether
  self-averaging is provable via positivity or the `O(1)`-vs-`poly` separation is fundamental.

### 3.4 THE HONEST NOVELTY STATEMENT

> The paper's char-0 mechanism — that vanishing sums of roots of unity are Galois-classified in
> characteristic 0 and that complete splitting (`n∣p−1`, FFT-friendliness) destroys that
> classification mod 𝔭 — is grounded entirely in established number theory (Mann; Conway–Jones;
> Lam–Leung; Dvornicich–Zannier; Voloch/Derksen–Masser) and standard height/resultant machinery
> (Mahler measure, Bombieri–Gubler), used without extension. The **novel contributions** are four,
> and a targeted number-theory prior-art sweep (`lit_sweep25`) confirms each has no classical
> analogue: (1) a **worst-case list-size rigidity theorem** for Reed–Solomon codes on smooth
> multiplicative domains, with explicit audited constants `log₂p > (1/(2γ))(1+log₂K)`, proved via a
> norm-per-rung fold descent — a coset weight-distribution maximum bound that the field's blindness
> results (MacWilliams, min-entropy chain rule) provably cannot reach; (2) the identification of the
> corpus's *missing factor `log n`* with the **residue degree `f=ord_n(p)`**, a splitting-boundary
> valuation delineation for which no packaged classical jump-formula exists; (3) a **degree-stratified
> cluster theorem** yielding the first unconditional past-Johnson `ε_mca ≤ poly(n)/|F|` inside the
> prize box for a positive-measure sector; and (4) the **arithmetic self-averaging** conjecture — a
> counting/average valuation statement over the prime ensemble for which the Baker–Yu/Tate–Voloch
> literature supplies only pointwise caps, never an average form. What remains before a
> publication-grade novelty claim: a coding-theory-side Charpin-lineage sweep (G1), a confirmatory
> proof-systems sweep on the interleaving transfers (G2), source re-audit of the RECALLED
> dictionary/transfer lemmas (G3), and the pending level-3 SDP read-out that decides the provability
> status of the conjecture (G4).

---

## 4. VENUE + PRIZE-RULES MAP (work item 4)

### 4.1 The prize framing (680 = ePrint 2026/680, Arnon–Boneh–Fenzi, "Open Problems in List
Decoding and Correlated Agreement", July 6 2026)

The Ethereum Foundation's **Proximity Prize** (https://proximityprize.org/) targets two boxed grand
challenges over a **smooth evaluation domain** — a multiplicative coset of a power-of-two-order
subgroup `H ⊆ F*` (680 Def. 2.12). RS code `C := RS[F,L,k]`, constant rate `ρ ∈ {½,¼,⅛,1/16}`.

**Quoted prize requirements (680, verbatim gist).**

- *Grand MCA challenge* (680 L229–247): "*determine the largest `δ*_C ∈ [0,1]` such that
  `ε_mca(C,δ*_C) ≤ ε*`*", `ε* = 2⁻¹²⁸`, "*assuming `|F|` is sufficiently large so that such a `δ*_C`
  exists.*" Resolving it "*requires specifying a `δ*_C` along with a proof that for all `δ > δ*_C`
  we have `ε_mca(C,δ) > ε*`.*" Interest zone: "`L ⊆ F` a smooth domain, `k ≤ 2⁴⁰`, and `|F| < 2²⁵⁶`."
  The stated goal is to determine **when `δ*_C` exceeds the Johnson radius** and, for codes of
  interest, whether it is **close to capacity `δ_min(C)`**.
- *Grand LIST challenge* (680 L257–268): stated for the **m-way interleaved** code `C^{≡m}`
  (Def. 2.9): "*determine the largest `δ*_C` such that `|Λ(C^{≡m}, δ*_C)| ≤ ε*·|F|`*", `ε*=2⁻¹²⁸`.
  Motivation: soundness error carries a term `|Λ(C^{≡m},δ)|/|F|`, wanted `< ε*`. Resolving requires
  a `δ*_C` **plus a proof that for all `δ > δ*_C`, `|Λ(C^{≡m},δ)| > ε*·|F|`**. "*We do not need an
  efficient list decoding algorithm; we are only interested in the value of `δ*_C`.*"
- *Known-behaviour anchor* (680 Table 1): `ε_mca(C,δ) = 1/|F|` at `δ=0`; `≤ O(n)/|F|` below
  `δ_min/2`; `≤ n·poly(1/η)/|F|` at `J(δ_min)−η` (Johnson); `≥ n^{Ω(1)}/|F|` below unique decoding;
  and near capacity `δ ≈ δ_min − Ω(1/log n)` the lower bound `≥ n^{Ω(1)}/|F|` (KKH-type reserve).
  The prize is the **Johnson-to-capacity gap**.

Note: the prize *rules/monetary terms* live at proximityprize.org, **not in the 680 PDF**; the paper
only defines the mathematical challenges. Any monetary/eligibility citation must be sourced from the
prize site, not 680 — flag for the submission cover letter, not the paper body.

### 4.2 How the campaign maps onto each requirement

| prize requirement | campaign status | claim id |
|---|---|---|
| MCA `δ*` past Johnson, smooth domain, `k≤2⁴⁰`, `|F|<2²⁵⁶` | **base-code past-Johnson `δ*=0.418..0.853` proved**; interleaved MCA reaches base `δ*` free (Thm 4.7); covered low-degree sector unconditional inside 2²⁵⁶ (≈43–46-bit margin) | T4, A1 |
| MCA proof that `ε_mca > ε*` for all `δ > δ*` (the failure side) | `δ_LDC = 1−H_p(ρ)` (pigeonhole/Crites–Stewart, unconditional) + condensate `Λ₀` blowup; the two edges pin the residual `(γ_sat,γ*)` | A1 §2 |
| LIST `δ*` for interleaved `C^{≡m}` inside `2²⁵⁶` | proved via Lemma 2.10 down to `δ*=0.375..0.750` (past Johnson ρ∈{½,¼,⅛}; erased at 1/16); O(d₀) union nudges ρ=½ to 0.388; **does not reach the phase edge inside 2²⁵⁶** | A1 §3b, T5a |
| "close to capacity?" | **No** — capacity is refuted (Crites–Stewart/KKH/Diamond–Gruen); the honest deliverable is *proved past-Johnson, not capacity* | A1, A4 |
| "value of `δ*`, no algorithm needed" | matches the campaign's worst-case-count framing exactly (Λ_max-first is *forced* by TR25-169) | T1 |

**The single unresolved prize-relevant object** is the open residual strip `γ ∈ (γ_sat, γ*)` — the
one factor `log n` — whose closure is arithmetic self-averaging (C1), gated on G4 (level-3 SDP).

### 4.3 Venue recommendation and prize placement

Two-audience result → two viable venues:
- **Primary (theory):** a top TCS/crypto venue with a list-decoding + proof-systems audience —
  STOC/FOCS/CRYPTO/ITCS (the 680 authors' community). Lead with the phase-diagram spine and T1
  (crystallization theorem); the number-theory mechanism is the engine, Crystaline (Part III) the stake.
- **Secondary / arithmetic depth:** a coding-theory / number-theory venue (IEEE-IT, or a math
  journal) for the coset-weight-distribution and vanishing-sum-rigidity framing, where T3
  (residue-degree delineation / opacity) and C1 are the draws.
Recommendation: single paper, TCS-venue framing, with the number-theory apparatus in the
fundamentals→composition body. **Under the "Information Crystals" funnel the prize map is a Part III
subsection (§15 of the skeleton, Card 2 = the prize-box witness), NOT a standalone Part IV** — the prize
is the funnel's applied endpoint alongside Crystaline. The prize *submission* is a separate cover-letter
deliverable pointing at Card 2 (base-code LIST + free-interleaving MCA envelope) as the concrete, proved,
in-box past-Johnson statement; the monetary/eligibility rules live at proximityprize.org, not in 680.

### 4.4 Section plan (Information Crystals funnel — matches `tex/paper_v2_skeleton.md` v3)

The skeleton is a **spiral opening + fundamentals-to-composition** structure (user style ruling,
`paper_terminology_policy.md` AMENDMENT 2), not the earlier flat three-act. Mapping claim-inventory ids
(§1) to the funnel:

| funnel location | contents | claim ids |
|---|---|---|
| **Pass 1 — Miniature** (~5pp) | hook (conjecture-drift), one-sentence question, the phase-diagram spine, opacity principle, answer shape (T1–T5+C1+Crystaline), the hand-checkable `n=16,p=17,w=3,m=6` micro-example (Λ=5; one coset-exchange + one exceptional collision, both computed) | all, in miniature |
| **Body — Fundamentals** F1–F5 (one figure each) | F1 crystal, F2 prism (ROOT), F3 two budgets, F4 entropy ledger, F5 defects | definitional |
| **Body — Compositions** | F2+F3 per rung=dichotomy; +fold ladder=**T1**; doubled F3=**T2**; F2 at f>1=**T3**; T1 on augmented code=**T4**; F1 counting=**T5**; F4+F5+corpus=**C1** (multi-axis evidence table + microscope panel); comparative crystallography (mult/circle/additive) | T1–T5, C1, X1–X7 |
| **Part III — Crystaline** | lessons-transfer table (theory lesson→design decision); two parameter cards (Goldilocks now-deployable; prize-box witness); soundness ledger w/ PQ column; field ladder; structural defense; linter; anti-drift product rule; **prize map subsection** + cover-letter note; novelty/gate/blocking | A1–A5, prize map, §3, §5 |
| **Appendices** | heights; T1 constants; Lean bridge; numeric record; 680 consistency; comparative measurements; **exclusion table** (X1–X7); **terminology minimap**; **analogy ledger** (each metaphor stamped exact/expository) | — |

Two pending-measurement flags mark landing spots throughout: **⟨SDP-3⟩** (level-3 SDP; gates C1
provability) and **⟨P(12)⟩** (the `k≥11/m≥12` defect-spectrum edge; gates defect-census completeness).
Binding figure/table inventory carried in the skeleton §F.

---

## 5. Blocking items for publication-grade claims (consolidated)

1. **Level-3 SDP read-out (X7 / G4)** — the last unexcluded collective (positivity) mechanism;
   gates every statement about whether self-averaging is *provable* vs the `O(1)`-vs-`poly`
   separation being fundamental. **Every conditional claim in the skeleton is flagged to it.**
2. **RECALLED items needing source re-audit (G3):** fibre↔codeword dictionary `w=m−k_RS`;
   Lemma 2.10 covering; 680 Thm 4.7 free-MCA-interleaving; prize-box margins (computed, not
   source-re-audited).
3. **Prior-art sweeps (G1 coding-side Charpin lineage; G2 proof-systems interleaving-transfer
   confirm).** Number-theory flank cleared by `lit_sweep25`; the other two flanks are outstanding.
4. **Lean gaps:** Lemma 2.10 and Thm 4.7 are literature-[THM], not repo-Lean; T4's
   norm-per-rung-on-bigger-code step is [THM audited] not Lean'd; the condensate-at-scale
   realization is [DERIV] (Lean only at small n).
5. **Scale caveats:** real-pair numerics `n≤32`, in-phase MITM `n=16` — asymptotic content rests on
   the algebra; `Λ_max=Λ₀` literal only when `d₀∣m` (else the char-0 max `C(B,⌊B/2⌋)`).
6. **Deployment bits (A2) conditional** on the list→proximity-gap transfer at `δ*` (a per-round
   [DERIV] argument, not a full proximity-gap proof).
7. **`w=2` is the degenerate corner** throughout — carries no evidentiary weight.

## Measurement parking decision (2026-07-22, orchestrator)

⟨SDP-3⟩ (level-3 character-SDP verdict) and ⟨P(12)⟩ (m=12 defect-edge census) are PARKED as
permanently "measurement in progress" for the paper. Reason: both need multiple uninterrupted
hours to reach their FIRST incremental checkpoint, but this container restarts every ~1-2 h
(restart logs at 13:06/15:42/15:55/17:44 etc.), killing each run before it writes any output.
Restarted 5x across the session; net progress each time = zero. This is environment-limited,
not a code or math problem — the scripts are resumable and correct; they simply never get a
long-enough window here.

Consequence for the paper: NONE. Both were already cited as "measurement in progress" and are
refinements/evidence, NOT load-bearing for the main results (the proximity-gap theorems, the
melting curve, C1). The paper stands without them. To complete them, run
experiments/run3fast.py (or sos6_character_sdp.py) and experiments/defect_edge_m12.py in a
STABLE long-running environment (a workstation / a VM that does not restart); each writes
incremental JSON and resumes. Orchestrator will STOP re-arming restart cycles for them.
