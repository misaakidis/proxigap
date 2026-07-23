<!-- Authoritative map, 2026-07-23. Produced by an 8-way exhaustive corpus sweep (532 notes + Lean + experiments) -> dedup -> adversarial tag-verification -> completeness critic -> synthesis (workflow wz5li5yk1). Orchestrator-verified the Lean sorry-status correction at source before commit. -->

# Everything That Lands on C1, and Every Way We Bounded It

*Authoritative consolidated note. Every line is tagged `[THM]/[LEAN]/[DERIV]/[REDUCED]/[MEASURED]/[CONJECTURE]/[OPEN]/[RETRACTION]/[ANALOGY]`. Retractions are first-class. The annealed benchmark is never allowed to pose as a worst-case bound.*

---

## 1. Framing (honest)

**C1 — the arithmetic self-averaging conjecture — is the single irreducible gate.** Over the disorder (the prime `p` and/or the generator `f2`), the worst-case list size `Lambda_max = max_z G(z)` — equivalently the cluster count `N-bar`, equivalently the residual ground-state entropy `ln Lambda_max` — equals the annealed/typical value up to a sparse, classified, bounded exceptional family ("no glass phase"), **past the Johnson radius**. It is "the one factor `log n`."

Roughly **three dozen distinct directions** — combinatorial, algebraic-geometric, coding-theoretic, cryptographic, statistical-mechanical, information-theoretic — all converge on the *same* object: the max-over-`z` of a syndrome-fibre count, equivalently `|Gamma| <= poly`, equivalently `Sum_j N_{4j}(z)*C(...) <= Lambda_0`. **Everything unconditional stops at the frozen strip.** Above the injectivity/rigidity threshold the object is a theorem; the deployed prize box is (as of the 2026-07-23 resolution) *above* that threshold for the fixed word, so the genuine residual is now localized to the **high-degree line / out-of-phase augmented sector** and, equivalently, the below-threshold endpoint `gamma ~ 1/log n`.

C1 is **bounded and constrained** in many ways (Map B) but **not closed**. The doubt is located precisely at the `max_z` step over `~p^2` fibres: concentration collapses the *mean* (which is the annealed value B8 already owns), and recovering the *max* costs a `>= log p` union bound = the one factor `log n`. Affirmative evidence is real but honestly thin — annealed, fixed-word, or small-`n` — and the open high-in-both-coordinates family has **no measurement at a scale that separates `poly(n)` from `O(1)`.**

---

## 2. MAP A — Directions that land on C1

`R` = PROVED reduction (route provably terminates at the C1 object). `≈` = rhyme/analogy/restatement (names or reframes C1, transports no proof). Ordered by group.

### Group A — Combinatorial / algebraic core reduction chain (one object)

| Route | What it is | Exact object it lands on | R/≈ | Tag |
|---|---|---|---|---|
| Convolution / seed-count residual | Exact fibre decomposition `G(z)=Σ C(n/4-τ(S),·)`; pigeonhole `τ≥j+1`; log-concavity `m≤n/2` | `Σ_{j≥1} N_{4j}(z)·C(n/4-j-1,m/4-j) ≤ Lambda_0` | R | [DERIV reduction=THM; sub-claim OPEN=C1] |
| High-degree line `\|Gamma\|≤poly` | Degree-independent union `N-bar≤\|Gamma\|·Lambda_0` + coset-dictionary + degree-stratified T4 | `\|Gamma\|={γ: ∃c∈C, agr(c,f1+γf2)≥a}≤poly(n)`; deg f2 a red herring | R | [DERIV reduction=THM; endpoint OPEN=C1] (low-deg sector [THM]) |
| Restricted RS list-decoding `Lambda_S` | List decoding on a fixed adversarial agreement set beyond Johnson | `Lambda_S(t)=Lambda_max=max_z G(z)` verbatim | R | [DERIV: `Lambda_S` **IS** the C1 object] + [NOT FOUND] |
| Nt_attack coset-count Lemma A2 | `N_t=#{wt≤n-t in a coset of D=RS+⟨f2⟩}`; RS-locator/Prony-Hankel | `N_t≤poly·max(1,max_B A_B(t))`; A1+ OBSTRUCTED mid-window | R | [DERIV; A1+ OBSTRUCTED, A2 OPEN=C1] |
| LIST⇒MCA / Boneh line-decoding | Boneh line-count above Johnson fed to MCA via relation theorem (Lean) | one number whose max-fiber face is `Lambda_max` | R | [DERIV proved reduction, both directions] |
| Circle / Stwo covered-strip transfer (M31) | Multiplicative strip carried to M31 circle via f=2 decimation, x-line↔RS transport | list-size transfers [THM]; soundness lands on **same C1 gate** (inherited) | R | [DERIV list-size; soundness=C1] |
| FRI_TRANSFER (list size = residual entropy) | `λ = t·log(1/(1-δ)) - log2 Lambda_max`; fold a→a² is the bijection | `log2 Lambda_max` subtracted bit-for-bit; bulk rounds = open gas | R | [DERIV exact transfer; bulk-round residual=C1] |
| FRI fold-line e2-dial degree descent | Attempt to cap fold generator degree into the low-degree [THM] sector | `r_o` high in BOTH coords → lands irreducibly on C1, no shortcut | R | **[RETRACTION: e2-dial not turnable; lands on C1]** |

### Group B — Norm/heights → frozen strip; residual = one factor `log n`

| Route | What it is | Exact object it lands on | R/≈ | Tag |
|---|---|---|---|---|
| Norm/heights per-rung rigidity | "Fifth source" height mechanism run per decimation rung | Forces `Lambda_max=Lambda_0` above injectivity threshold; below = C1 | R | [DERIV proved reduction; residual=C1] |
| Per-pair height / exponent-race | Rung economy; per-pair exponent caps at `(1/γ)log n` vs truth `H/γ` | Reaching truth needs a collective union-bound over `2^Θ(n)` pairs = C1 | R | [DERIV/computed — pins C1 as one factor `log n` in exponent of p] |
| Incomplete-splitting delineation `f=ord_n(p)` (T3) | Frobenius forcing; defining set = p-cyclotomic-coset closure `Ū` | Missing `log n` **is** the residue degree; `f=1` (the prize) is the hard locus | R | [THM Frobenius forcing + DERIV: `log n`=residue degree] |
| G4 canonical RG flow | Norm-tower map (=FRI decimation x→x²) as the flow; fixed set = Lambda_0 | Restates T1 melting curve as per-rung propagator handing to C1 | ≈ | [DERIV organizational — no new bound] |
| v=1 law / fold×Witt jet axis (T2) | Depth-2 Witt accident; level-3 carry probe as candidate collective revival | Collective jet axis worth `log n` **REFUTED** through level 3 | R | **[RETRACTION: collective route failed; sharpens rigidity only]** |

### Group C — Reductions to analytic / arithmetic-geometry objects

| Route | What it is | Exact object it lands on | R/≈ | Tag |
|---|---|---|---|---|
| Littlewood-Offord / anticoncentration | `Lambda_max` = anticoncentration of moment-curve walk on `μ_n` at capacity | Analytic LO **excluded** (vacuous <√p); inverse LO insufficient | R | [DERIV dictionary + named exclusion] |
| Swap-the-assembler: w-dim Halász | Feed diagonal-exact `R_w` into w-dim Halász instead of Cauchy-Schwarz | Low-dim bounded-height count on dual RS code; **THM for fixed w**, `p^w` prefactor kills constant gap | R | [DERIV reduction + THM fixed w; scope-limited] |
| **Katz big-monodromy (Layer-2)** ⟵ *critic upgrade* | Kummer-twisted power-sum variety; w-uniform joint monodromy on `μ_s` | **Diagonal [2]-descent half now [THM]** (A0(5)+V_minus1 distinctness, Katz-Tiep identification verified); JOINT/Layer-2 OPEN | R | **[DERIV reduction; DIAGONAL half [THM]; JOINT OPEN; MEASURED cxl~1]** |
| Energy / power-sum moment kernel | `Σ_z X_z^{2r} ≤ poly·max(1,A)^{2r}·q^w`; subgroup Vinogradov (V) | r=1,w=1 PROVED (HBK/Gauss); general (r,w) OPEN kernel | R | [REDUCED: moment bound ⇒ C1; general OPEN] |
| Fold factorization `R_3=E_3⁺×LO` / `δ_N` | Squaring fold separates moments into cubic energy × signed-√ LO | Reduces excess to single `δ_N` (aggregate LO anticoncentration); character route circular | R | [DERIV reduction to `δ_N`; factors OPEN; **char route RETRACTED circular**] |
| Polynomial method / Stepanov dim≥2 | Derandomiser for algebraic point counts | `#(V_{m,w}∩μ_n^r)≤n^{dim-δ}`, dim≥2, uniform = C1 at fixed m + m-uniformity | R | [DERIV **surviving vehicle** — lands on C1; OPEN] |
| Divisors of `Xⁿ-1` in short intervals | Function-field Erdős `H(x,y,z)` reframing (Keating-Rudnick) | max-over-intervals divisor-count `≤poly(n)` at codim `γn` | ≈ | [ANALOGY / external reframing — no bound] |
| **Semaev summation-polynomials** ⟵ *critic addition* | EC index-calculus genericity-gap cross-check | Same direction mismatch as restricted sumsets (typical/lower vs worst/upper); fenced no-transfer | ≈ | **[ANALOGY, explicitly fenced; no bound]** |

### Group D — Condenser / information-theory lens

| Route | What it is | Exact object it lands on | R/≈ | Tag |
|---|---|---|---|---|
| Lossless-condenser correspondence | RS syndrome map = seedless lossless condenser / vertex-expander | (R*) ⟺ "RS on `μ_n` is a good lossless condenser" — **exact restatement** | R | [DERIV exact restatement — same quantity two ways] |
| Kahale `d/2` spectral barrier | Spectral methods can't certify expansion beyond `d/2` | Same wall as the corpus `ℓ²` exclusion (`≥2^{n/4}` vs `O(1)`); GUV state equivalence verbatim | R | **[VERIFIED at source (TR06-134) + THM(repo)]** |
| GUV Parvaresh-Vardy technique | Dissection of GUV Lemma 6.6; the missing external relation | Corpus lacks the PV relation (h-ary digit uniqueness); needs `μ_n`-arithmetic replacement | R | [DERIV from source — gap reduced, missing ingredient named] |
| BKR subspace-polynomial landscape | The only worst-case ℓ=1 super-poly RS list; transported to `μ_n` | Its mult. analogue `X^{d0}-c` = block-**full** condensate `Lambda_0=O(1)`, never super-poly | R | **[VERIFIED at source (BKR) + DERIV bridge]** |
| Information-theory lens (min-entropy/extraction) | Chain rule, Shearer/Han, leftover-hash framing | Names the object + **PROVES IT delimits but cannot decide** the interior (C1) | R | [THM impossibility + DERIV framing] |
| MDL two-part / Kolmogorov structure-function | Rissanen two-part code; Vereshchagin-Vitányi landscape | "no intermediate plateau; all remaining bits random" **is** C1 | ≈ | [ANALOGY / expository typing — no lever] |

### Group E — Physics / spin-glass

| Route | What it is | Exact object it lands on | R/≈ | Tag |
|---|---|---|---|---|
| Spin-glass self-averaging toolkit | Test Guerra-Toninelli, McDiarmid, Ghirlanda-Guerra, KP | **NO TRANSFER**: O1 no product measure, O2 McDiarmid vacuous, O3 `max_z` is order-parameter not free-energy | R | **[RETRACTION/DERIV two-route obstruction; downgraded THM→DERIV+HEURISTIC]** |
| `Lambda_max` = order parameter `P(q)` | Identify with Parisi overlap distribution | C1 ⟺ P(q) self-averaging / no RSB on the prime axis | ≈ | [HEURISTIC/ANALOGY — names the observable] |
| Hamiltonian ground-state degeneracy | `H=Σ\|S_j\|²`, diluted spin-1 chain on `μ_n`; H=0 = collisions | `Lambda_max` = worst-case ground-state degeneracy; melting curve = `Lambda_max(γ)` | R | [DERIV VERIFIED re-encoding — reframes, no bound] |
| Residual ground-state entropy / third law | `ln Lambda_max = S_0` (Pauling/spin-ice); Landauer erasure cost | C1 ⟺ `S_0` sub-extensive `O(log n)` past melting (Nernst signature) | R | [DERIV for `S_0`; ANALOGY-sharp for sub-extensive restatement] |
| Fiat-Shamir quench Q1 | FS splits attack into Q1 (worst word) + Q2 (grind) | Q1 governed by `Lambda_max`; but worst-case-over-states ≠ typical-over-samples | ≈ | [ANALOGY-precise — no technique transported] |
| Roton softening → Kotecký-Preiss | Super-poly ⟺ Bragg peak; `γ_c~1/log n` = roton softening | Reduces to KP convergence on cumulants; `κ_6` first term = the wall | R | [DERIV identification; KP-satisfiable OPEN; **RETRACTION for structured (i)**] |
| `k` = inverse temperature | `Z(k)=Σ G(z)^k`; `Lambda_max`=ground state (T→0) | Any `k<k*≈log2 n` provably computes the annealed value | R | [DERIV + **RETRACTION of freezing-transition reading**] |
| Natural-crystal / Sourlas-Nishimori / Anderson SC | Three fenced physical rhymes of the C1 shape | ALL explicitly fenced as NOT reductions, NOT evidence | ≈ | [ANALOGY, explicitly fenced — no bound] |
| Glass-processor input-axis analogue | zkVM behavioral cert; C1-analogue on the **input** axis | ORTHOGONAL axis; must NOT be merged with arithmetic C1 | ≈ | [ANALOGY orthogonal axis] |

### Group F — Quenched transfer

| Route | What it is | Exact object it lands on | R/≈ | Tag |
|---|---|---|---|---|
| Link A quenched transfer | Interpolation makes `Lambda_a(r)` an excess-collinearity count | T3 quenched ceiling = C1 on the list side (condensate + certified gas) | R | [DERIV reduction; T1/T2/T3 CONJECTURE] + [MEASURED two-fluid] |

### Group H — Local half of the global/local pincer (critic addition)

| Route | What it is | Exact object it lands on | R/≈ | Tag |
|---|---|---|---|---|
| **Non-localisation theorem** ⟵ *critic addition* | Every nonzero combination `Σc_i p_i` supported on `≥n-w=n(1-γ)` points | Positive proved obstruction: no sub-domain argument reaches C1; computes the localisation-degree threshold | R | **[THM, verified two ways]** |

---

## 3. MAP B — Ways we bounded it

Ordered strongest-first: **unconditional [THM]/[LEAN]** → **[REDUCED]** → **[MEASURED]** → **[annealed, NOT worst-case]** → **[RETRACTED]**.

### B.1 — Unconditional [THM] / [LEAN]

| Statement | Regime | Tag | Note |
|---|---|---|---|
| **T1 norm-per-rung rigidity: `Lambda_max=Lambda_0`** if `log2 p > (3/4γ)(1+log2 K)` [or `(1/2γ)(1+log2 K)` if `K≤w³/54`]; each rung contributes a full factor `log p` | n=2^v, p=1 mod n, **above** injectivity threshold; uniform in m,z | **[THM audited PAPER-PROOF]**; Lean: Rigidity/PowerSumRigidity **[LEAN 0]**, but **NormPerRung.lean is `proof_wanted` (statement-only, NOT machine-proved)** — *critic correction: the "[LEAN 1]" citation must not connote machine-verification* | audit_norm_per_rung_PROMOTED §1; NormPerRung.lean |
| **Fixed-word `Lambda_max=Lambda_0` at the prize box is UNCONDITIONAL** — deployed prime ~2^199.9 is above BOTH injectivity (~146 bits) AND list-size (~172-175 bits) thresholds; T1+Pascal close it. C1's genuine residual is ONLY the high-degree line / out-of-phase augmented sector | deployed prize box, in-phase fixed word | **[THM + computed] (RESOLVED 2026-07-23 — biggest status shift)** | audit_norm_per_rung §4; STATUS_convolution §6; FLAGSHIP §6 |
| **Frozen-strip closure of the reduced C1 sub-claim** — above threshold `Σ_{j≥1} N_{4j}(z)·C(B-j-1,a-j) ≤ Σ C(B-j-1,a-j) = C(B-1,a-1) < Lambda_0` (hockey-stick). Sub-claim is T1+binomial, C1-open ONLY below threshold | in-phase above full block-free injectivity threshold | **[THM] (RESOLVED 2026-07-23)** | STATUS_convolution §6 addendum |
| Block-free `E_w`-injectivity ⇒ `N_{4j}(z)≤1` above threshold (threshold ∝`(1+log2 min(8j,n))`) | above injectivity threshold | [THM] | STATUS_convolution §6 |
| Exact fibre decomposition (T2): `G(z)=Σ_{seeds} C(n/4-τ(S),·)` bijection + coset lemma (T1) | n=2^v, 4\|m, in-phase | [THM] | STATUS_convolution §0 |
| Pigeonhole (T3): `τ(S)≥j+1` + log-concavity boundary (T4): `m≤n/2 ⇒ Lambda_0=C(n/4,m/4)` dominates term-by-term | in-phase; `m≤n/2` boundary is prize-relevant | [THM] | STATUS_convolution §0 |
| **`N-bar ≤ \|Gamma\|·Lambda_0` degree-independent reduction (T1)** via exact identity `\|Lambda(C+⟨f2⟩,≥a,f1)\|=Σ_γ\|Lambda(C,≥a,f1-γf2)\|`; deg f2 drops out. Measured near-tight | in-phase base code, high-degree f2 | [THM] | STATUS_high_degree §T1; FLAGSHIP T4 |
| Degree-stratified cluster bound (low-degree sector): `N-bar≤(d0'-w')·C(B',⌊B'/2⌋)=poly(n)`; composed bridge `ε_mca≤O(n²)/\|F\|`. Band `d2≲0.8t` | covered cell, low-degree generator | [THM] (bridge [LEAN 0]) | cluster_count_covered_cells §2.3,§6 |
| T2 v=1 law: level-2 exactness at **half** the rigidity threshold (`v_p(N1)≥2⌈w1/2⌉`) | rung-1 locus (general via fold iteration) | [THM rung-1; DERIV general] | witt_level3 §1,§4 |
| T3 delineation: `v_p(R')=\|Ū\|` exactly (0 slack, 27200 diffs); death ∝`1/(fγ)`; `f=1` (prize) minimizes `\|Ū\|=w` | `f=ord_n(p)≥3`; verified F_81 (0/271960) | [THM computed / DERIV+MEASURED] | incomplete_splitting §1-4 |
| Add-a-point (Sidon one-constraint): `Lambda_max≤C(n,m-1)/m`; does NOT recurse | all m,w | [THM] | PROOF_STRATEGY §2 |
| Intersection-packing (B12/B13): `N-bar≤C(M,m2+1)/C(a,m2+1)`; **exponential** past Johnson — proves the purely-combinatorial route cannot deliver poly; arithmetic mandatory | t>m2; exp. in whole prize band | [THM — honest limit] | cluster_count §2.2; Nt_attack §A.1 |
| T4 A2.a family-emptiness: `a>m2 ⇒ ≤1 challenge per a-set ⇒ no multi-γ family` | `δ2>δ` (incl. 680 template, deployed FRI fold) | [THM] | STATUS_high_degree §T4 |
| Monotonicity `Lambda_max(m,w+1)≤Lambda_max(m,w)`; perfect Sidon `B_2[1]` all odd p ⇒ arithmetic-free `≤2C(n,m)/((n-m+1)(n-m+2))`; `N_sp≤(n-3)/12`; m↔n-m duality | worst-case all p | [THM] | SESSION_CLOSURES §1 |
| Determinism / sub-domain Johnson: `Lambda_max≤2^{n-d0}` and `≤2^{(B-k)d0}·poly(n)` (the "fifth source") | open window; exp-to-exp | [THM] | HANDOFF_2026-07-21 §3a |
| G1 char-0 classification / crystallographic restriction: `Lambda_0=C(B,m/d0)≤2^{1/γ}=O(1)` at constant gap; pure-2-power FORCED (mixed-radix `Θ(n)`) | char 0, n=2^v, constant gap | [THM Lean + audited] | general_crystal G1; RESIDUE_FINAL_FORM §2 |
| G2 comparative dichotomy: mult. crystal `O(1)` structured forms vs additive BKR `N^{Θ(m)}` | worst-case ℓ=1 | [THM lit BKR + DERIV] | general_crystal G2 |
| `G_bf(0)=0` member-heights threshold: `log2 p>(n-1)log2 n/(2w)` ⇒ empty; char-0 converse | char-0 exact; mod-p sufficient | [THM] + [MEASURED capacity-not-obstruction] | union_tightening §2 |
| Persistent list `L-bar≤(d0-w0)·C(B,⌊B/2⌋)=O(n/B)` (dyadic decay); reduces bridge to N-bar alone. O(B) REFUTED | rigid regime, covered cells | [THM]; O(B) [refuted] | union_tightening §1 |
| Fold structural: split w→⌊w/2⌋ exact IDENTITY (48/48); `S_max=C(2κ,κ)` ⇒ no pointwise-MAX proof; Newton triviality ⇒ (V)-content at κ>w | structural, all n | [THM] + [MEASURED] + [RETRACTION char route] | fold_moment_recursion §1,§4,§11.1 |
| **Halász / swap-the-assembler (fixed w): `Lambda_max≤C_{w,ρ}(p^w/s)max(1,A)`**; input is ONLY diagonal-exact `R_2=2s²-s`, no Weil, no √p. Lean 0-sorry. VACUOUS at constant gap (`p^w` super-poly at w=Θ(s)) | fixed w≥2, ρ const, p=poly(s); top sliver below KKH | [THM unconditional, partly Lean]; not constant gap | halasz_w2_proof; lens_ag §5.5 |
| **`3^{s/2}` subset-sum law ⇒ unconditional near-capacity list blow-up** — distinct subset sums of order-`s=2^k` subgroup = EXACTLY `3^{s/2}`; de-conjectures BCIKS admissibility; near-capacity list exp in s *(critic addition — anchors where the glass phase genuinely IS, past the melting curve; a LOWER bound)* | 2-power subgroups, `3^{s/2}<\|F\|`; AT/beyond capacity | **[THM + LEAN 0 + MEASURED (s=4,8,16→9,81,6561)]** | subset-sum-law.md; KKH.lean |
| **Non-localisation: syndrome combinations supported on `≥n-w` points; none fits a single block** *(critic addition — the LOCAL half of the global/local pincer)* | all n,w | **[THM, elementary + verified two ways]** | nonlocalisation_theorem.md |
| **Diagonal [2]-descent big-monodromy: A0(5) distinctness [THM] (was MEASURED), V_minus1 distinctness [THM], Katz-Tiep identification verified (1.1e-14)** ⇒ `[2]_*F_j` preserves big monodromy *(critic addition — proved diagonal half of the sole crossable-gas AG vehicle)* | w=2 base sheaf; JOINT/Layer-2 OPEN | **[THM diagonal]; JOINT [OPEN]** | a0_distinctness_theorem.md; V_minus1_distinctness_theorem.md |
| Min-entropy chain rule impossibility: `H_∞(M\|Z)≥log A` gives only `Lambda_max≥A` (LOWER); no info-profile inequality gives an upper bound | all regimes | [THM new impossibility] | INFORMATION_THEORY_LENS §2 |
| `ℓ²`/spectral (Shkredov `T^g`/Kahale `d/2`) hard floor `≥2^{n/4}`; measured loss 3.9x→138x vs `O(1)` truth | all regimes; ℓ^∞ object | [THM + MEASURED, excluded class] | signed_layer_R8 §5; LOSSLESS_CONDENSER §3 |
| Weil+Newton interior bound: `X_z≤A+C(w√p+m-1,m)`, poly·A only in deep interior | deep interior only; Lean modulo named `hWeil` | [THM/LEAN 0 — interior only] | InteriorBound.lean; majorization.md |
| Condensate vanishing+count+converse (Lean): `E_w=0` on `μ_d`-invariant (d>w); `X(0)≥C(s/d0,j/d0)`; converse 2-power ONLY (general-s FALSE, s=30) | char 0 or >w; equality 2-power | [LEAN 0] | Condensate.lean; Converse.lean |
| Rigidity twist symmetry `X_z=X_{ζ⋆z}` (Lean); Vandermonde `C(a,b)²≤C(2a,2b)` | any field, invariant domain | [LEAN 0] | Rigidity.lean |
| Line-decoding soundness bridge `ε_mca≤(N-bar·⌊n/(t+1)⌋+n·L-bar+1)/\|F\|` + scalar (`1/\|F\|`) & near-codeword (`0`) carve-outs (**load-bearing**, naive lemma FALSE on raw lines) | unconditional composition | [LEAN 0] | LineDecoding.lean |
| `R_w` diagonal-exact energy `R_2=2s²-s` (mathlib Newton+Vieta, 0 sorry) | char 0 or >w, all fixed w | [THM+LEAN+MEASURED] | halasz_w2_proof |
| GUV Thm 6.9: the RS condenser is provably LOSSY (NOT "`Lambda_max` super-poly"); PV gives the lossless one | the specific GUV RS map | [VERIFIED at source (TR06-134)] | lit_sweep31; condenser_lower_bound_verdict |
| BKR on `μ_n` lands on block-full condensate `Lambda_0=O(1)` | multiplicative crystal | [VERIFIED (BKR) + DERIV bridge] | condenser_lower_bound_verdict |
| HBK/MRSS additive energy (w=1 endpoint): `E_2≪\|Γ\|^{5/2}` | small subgroups `≤√p`; w=1 | [THM (source), transferable w=1] | lit_sweep7 Q1 |
| Mudgal quadratic Vinogradov (w=2): `J_s≪\|A\|^{2s-2-1/9}` | small subgroup `≪√p`; w=2 | [THM (source), closest w=2] | lit_sweep7 Q2 |
| Halász-over-F_p (FJLS) sign-layer: `ρ≤1/p+C·R_k/(...)+e^{-M}` | any F_p coeffs; annealed when `R_k` near-random | [THM (source)] — partial, off structured sets | lit_sweep10 item 1 |
| Log-n gap = log(BCH floor) internal impossibility; RH √-wall intrinsic (`p^{w/2}` overshoot; no single-sum method crosses) | height-cert template; all single-sum methods | [DERIV internal impossibility / excluded class] | floor_irreducibility §1-2; lens_ag §1.2 |

### B.2 — [REDUCED] to a smaller sub-claim

| Statement | Regime | Tag | Note |
|---|---|---|---|
| **Convolution residual reduction to C1 (corrected):** `Lambda_max=Lambda_0 ⟸ Σ_{j≥1} N_{4j}(z)·C(n/4-j-1,m/4-j)≤Lambda_0`; `m≤n/2` collapses to `Σ_j N_{4j}(z)≤(n/4-m/4+1)/(m/4)` | n=2^v, 4\|m, m≤n/2, in-phase | [REDUCED — reduction [THM]; sub-claim OPEN=C1] | STATUS_convolution §3 |
| Energy/power-sum moment kernel ⇒ C1: `Σ_z X_z^{2r}≤poly·max(1,A)^{2r}·q^w`; subgroup Vinogradov (V) empirically tight | w≥2, w=Θ(s); load-bearing open input | [REDUCED; general (r,w) OPEN] | lit_sweep7; properties_of_V |
| Link A quenched ceiling T3: `Lambda_a(r)≤Cond(n,m,a)+G(Σ T^{(w)}_acc)` for every received word | worst-case-over-words; list-side C1 | [DERIV reduction; T1/T2/T3 = restatement of C1] | linkA_quenched_transfer §2,§5 |
| Fold moment recursion per-rung `≤1.13·2^κ·R_κ(2,μ_{n/2})`, tower `n^{0.176}` (poly, inside (V) slack); `δ_N≤0` at all 7 enumerated points (≤10^10 pairs) | measured κ≤5, w=2, h≤32; prize band UNREACHABLE | [MEASURED 36+ pts exact] + [DERIV reduction] | fold_moment_recursion §13.5,§18 |
| Collar bound (collective, non-moment): `Lambda(z)≤Lambda_0·∏max(1,p^{s*_r+1})`; poly only in a collar just below rigidity boundary; VACUOUS at endpoint `γ~1/log n` | collective; not the endpoint | [DERIV — UNVERIFIED; adjacent to, not on, C1] | collar_bound §1 |

### B.3 — [MEASURED] evidence (positive-for-C1)

| Statement | Regime | Tag | Note |
|---|---|---|---|
| `Lambda_max=Lambda_0` measured EXACTLY in-phase in every gas-dead cell (n=16 m≤12; n=32 m=8 to p~2^45); anchor m=8,p=769: `Lambda_max=6`, `max_{z≠0}G=2`, mean→max gap ~600x & widening. Out-of-phase FAILS (a phase statement) | in-phase, small n (consistency scale) | [MEASURED exact — scope-limited] | STATUS_convolution §4 |
| `Lambda_max=2` at every exceptional prime `{1217,1249,2113,2273,2657}` (non-compounding); `Lambda_max=O(1)` across whole strip; `E_4`-injective p≥2593; `E_4`-injectivity FAILS at 1249 yet `Lambda_max` stays 2 | n=32, w∈{4,5}, 46 primes | [MEASURED] | adversarial_parameter_mining; blockfree_census_B4 |
| Max-in-deep-sector holds all-strata (38/38 dense cells incl m=n/2) — reduces C1 to deep-sector tower. **BUT block-free is 99.98% BULK, `G_bf(0)=0`** — REFUTES reduction on the block-free stratum | n=16,32; w∈{3,5}; small n | [MEASURED holds all-strata] + **[MEASURED refutation block-free]** | gas_death_capacity_law §4-5 |
| Gas dies at capacity `log2 p~H(μ)/γ`; distance to proved threshold `(1+log2 n)/(2H)` = 3.0-3.7x (21-23 bits) = the one-factor-`log n` gap | n=32, w∈{3,4,5} | [MEASURED + DERIV from MEASURED] | gas_death_capacity_law |
| Disguise/archimedean ceiling `log2 p_max=(n/4⌈w/2⌉)log2(2n)`; BabyBear/Goldilocks provably safe at n=32; family extinct by 2657 (heights PERMIT to ~11585, arithmetic supplies none) | n=32, w=4, genuine defects | [COMPUTED + MEASURED] | adversarial_parameter_mining; pte_bridge |
| Resultant discriminator `N=±2^a p^{⌈w/2⌉}` monoprime (5/5); m=8→10 exact block-free padding; no congruence on p constant on family (membership is existence over configs) | n=32, w=4 | [MEASURED/VERIFIED] | pte_bridge; pte_discriminator_predictive_tests |
| No norm-budget sharing: `u_odd` exact, ZERO multiplicity dependence (corr +0.05); collisions `Θ(m)` deep, structureless; collective content is the barred COUNT | n=32,64; w∈{2,3,5} | [MEASURED + DERIV] | budget_sharing_no_law; sieber_richter |
| Crystallization bounded: `A≤1 ⇒ Lambda_max=Lambda_0` exact; interior max ≤1.75× Poisson, no runaway; 0 asymmetric collisions n=16 w=4 to 2^50, n=32 w=8 | n=32 w=2; n=16 w=4 to 2^50 | [MEASURED] | crystallization_measured |
| Open-family `\|Gamma\|∈{1,2}`, `N-bar∈{0,1}`, FLAT across n=16,32,64; condensate `X(0)=s/4` p-independent; condensate DOUBLES per s-step vs gas-max ~log at fixed A~0.2 | open family; **n≤64 CANNOT separate poly from O(1)** (binding caveat) | [MEASURED exact, scope-limited — NOT a proof, no falsification] | open_family_gamma_computation |
| Circle 62-bit budget + `z^{-a}` Hamming isometry onto literal RS ⇒ `Lambda_max≤Lambda_0(K)`; twin-coset `Lambda_0` transfers (p=31/127) | M31/Stwo; list-size only | [THM + THM-grade + MEASURED; base case OPEN, coupling-elim REFUTED] | circle_covered_strip_transfer |
| Link A p-independent quenched max (two-fluid at list level): fiber-x⁴ max exactly 122 at p=97,193,241 | n=16, m=5, g=1 | [MEASURED exact] | linkA_quenched_transfer §3 |
| Residual entropy = `log2 n = O(log n)` bounds DEGENERACY not `log Lambda_max`; `Lambda_0=O(1)` at constant gap — condensate cannot be the difficulty; gas carries `Θ(n)` DOF | constant γ; exact n=16,32 | [MEASURED + DERIV VERIFIED] | ENTROPY_ROUND2_CORRECTIONS; ROTON_SOFTENING |
| Extreme-value: moment ladder needs `k*=6..22` when A≫1, NEVER converges (k*>128) when A≤1 — the constant-gap regime C1 lives in | w=2; n=16..64 | [MEASURED — moment methods cannot close C1] | rem_extreme_value |
| FS glass diagnostic: condensate ~4x glassier at fixed n; n-sweep does NOT separate asymptotically | far-word ensembles, n≤256 | [MEASURED, suggestive — NOT asymptotic] | fiat_shamir_quench §5 |
| Exceptional-prime family CLASSIFIED (monoprime-saturated) + BOUNDED (`Lambda_max=2`); capacity law quenched=annealed to Poisson accuracy | measured, n=32 | [MEASURED — annealed/measured, thinner than headline] | NAME_v2_assessment §1 |
| In-phase prize residual strip: LIST bound proved `δ≤δ*` (past Johnson); attack proved `δ≥δ_LDC`; residual open strip `γ∈(0.005,0.082)` = one factor `log n` | in-phase witness p~2^199.9, n=2^41 | [THM (bound) + VERIFIED (attack); residual OPEN] | prize_claim_envelopes_in_phase |

### B.4 — [Annealed, NOT worst-case]

| Statement | Regime | Tag | Note |
|---|---|---|---|
| **B8 annealed benchmark:** `E_{f2}[off-γ cluster count]≤A(a)=C(n,a)q^{k+1-a}≪1`; `card_agree_ge_le`. Gas dead **in expectation**; the gap to worst-case-f2 is exactly C1 | in-phase, annealed over generators | **[THM, LEAN — annealed, NOT worst-case]** | LineDecoding.lean; Moments.lean |
| Grinding energy barrier (Q2, INDEPENDENT of C1): `ε_FS≤B·ε_RBR+3(B²+1)/2^κ`; loss `log2 B` bits, measured 0.92/doubling | Fiat-Shamir Q2 | [VERIFIED→PROP + MEASURED — Q2 not Q1] | fiat_shamir_quench §3 |

### B.5 — [RETRACTED] bounds / withdrawn claims (first-class)

| Statement | Regime | Tag | Note |
|---|---|---|---|
| **Naive convolution inequality (i) is FALSE**: `Σ C(n/4,·)≤Lambda_0` over-counts (condensate reoccupies touched cosets). Witnesses n=16,m=12,p=1153: LHS=15>Lambda_0=4, true G=1. Reduced-domain repair also false. Found by 3 independent angles | all; overcount flips even in-phase | **[RETRACTION]/[THM exact]** | STATUS_convolution §0,§2,§5 |
| **"`t` load-bearing beyond block-free floor" FALSE** — artifact of the impossible floor `t≥s/4`; honest floor `t≥⌈s/3⌉` does not overshoot; finer geometry buys nothing | in-phase | **[RETRACTION]/[THM negative]** | STATUS_convolution §2 |
| **Track-3 growth law `N-bar=n+2` as evidence FOR C1 WITHDRAWN** — the DEFINED N-bar is `Θ(p)` (=p+1); n+2 was a sub-count discarding the ~p-member γ-family; adv680 is a near-codeword CARVE-OUT, wrong object | adv680, n∈{8..256} | **[RETRACTION]** — removes affirmative evidence | self_averaging_gate §0,§1,§3 |
| **Variance relvar `n^{-0.915}` / parity law / √p-wall RETRACTED** — relvar was a densest-11% sampling artifact (Θ(1)-ish); parity law carried by one Fermat prime; √p "wall cleared" false (suppression factor 1 at boundary) | various | **[RETRACTION ×3]** | variance_of_excess §0,§4; fold_moment_recursion §16.2 |
| **Plotkin sharpening (0 bits); `G(0)=Lambda_0+n·N_sp` FALSE m≥6; naive cluster lemma FALSE on raw lines** (N-bar=\|F\| without carve-outs) | Johnson; m≥6; raw lines | **[RETRACTION]** | THE_RESIDUE §1,§3; cluster_count §4 |
| **Syndrome-repulsion null artifact (16x units-inflated → 2.5-3.5σ, becomes surplus under conditioning); MacWilliams/sign-layer/signed-layer=R8 overstatements** | various measured | **[RETRACTION / few-σ residue]** | sieber_richter; signed_layer_R8 |
| **Spin-glass no-transfer THM→DERIV+HEURISTIC; "GUV change the code" corrected (lossy-vs-lossless); Le Anh Vinh ref NOT FOUND** | toolkit; condenser; ref | **[GRADE CORRECTION / RETRACTION / NOT FOUND]** | self_averaging_gate §1,§6 |
| **Two-constraint spectral lemma / dense-zone Proposition WITHDRAWN** — `S=Σ\|P(t,u)\|^6=o(n^6)` NOT provable by Shkredov-adaptation; claimed range empty for the method (extremality result); annulus_R3 "scaffold transfers" retracted *(critic addition)* | dense zone `p^{2/3+ε}<n<p^{3/4}` | **[RETRACTION + THM extremality]** | spectral_lemma_two_constraint.md; annulus_R3_extension.md |
| **STALE: FLAGSHIP §7 sorry-audit** claims 16 files carry a sorry; direct grep returns ZERO real sorries/admits/axioms — repo genuinely sorry-free (native_decide only elevated-trust tactic) | current HEAD | **[MEASURED honesty correction — actual = 0]** | grep vs FLAGSHIP §7 |

### B.6 — Dead route-classes (proved no-gos, first-class)

| Statement | Regime | Tag | Note |
|---|---|---|---|
| Induction/recursion/descent as a CLASS: every parameter-reducing map's fibres are counting-generic ⇒ reproduces the trivial count. "One theorem about the class" | all descent | [THM negative / RETRACTION] | PROOF_STRATEGY §1-2 |
| Fold/RG descent non-contraction: `Σ log2 C_u≈n/p^γ` (pigeonhole-tight) ⇒ needs `γ log2 p≳log2 n` vs truth `≳1` — off by `#rungs=log2 n`; weakest at self-dual m=n/2 | all m; vacuous at m=n/2 | [DERIV + MEASURED negative] | fold_descent_contraction §5,§7 |
| Second-moment/bounded-order concentration PROVED IMPOSSIBLE: loss `q^{(n-a+1)/r}` exp for bounded r; poly needs `r=Ω(n)`. Moment CIRCULARITY at k~8-16 | | [THM negative — DEAD/circular] | STATUS_high_degree §T3; SESSION_CLOSURES |
| RS-locator/resultant (Prony-Hankel): VACUOUS past UD (Hankel minor fits window IFF `a≥`UD radius); works only where `\|Gamma\|≤1` already covers | list regime = whole prize | [THM negative — stronger ingredient, vacuous] | STATUS_high_degree §T2 |
| Random self-reduction CLOSED: RSR structurally absent [THM] (no transitive group); distinguished-locus fallback is a strictly HARDER problem | | [RETRACTION — THM structurally absent] | SESSION_CLOSURES §2 |
| Global Fourier/equidistribution VACUOUS in the window (needs `γ<1/√p` while `p>n`; short by `≥√n/log n`, ~2350x) | open window | [RETRACTION — vacuous; structural certainty] | HANDOFF §3a; THE_ROOT |
| Deployment-reachability / multi-round amortization: NO RESCUE — FRI soundness = UNION of per-round gaps; one unprovable fold-sector summand breaks it (first fold) | protocol level | [RETRACTION of rescue-hope; DERIV on verified src] | deployment_reachability_amortization |
| T5 e2-axis middle gap `δ2∈(γ_c,δ]` past UD where NEITHER THM sector applies = the C1-residual sub-interval | past UD = whole deployed regime | [DERIV, exact geometry] | STATUS_high_degree §T5 |

### B.7 — Surviving live provability vehicle

| Statement | Regime | Tag | Note |
|---|---|---|---|
| **Degree-6 character-SDP / SOS positivity (SDP-3/X7/G4)** — last unexcluded COLLECTIVE mechanism; union-bound-shaped over block-free stratum; levels 1-2 validated-vacuous, level-3 read-out is the single blocking item; PARKED (env-limited, resumable) | provability gate | **[OPEN live route — SDP-3 gate; PARKED]** | paper_scoping (X7/G4); sos_status_narrowed |

---

## 4. The single object

**All directions reduce to one sub-claim. State it once:**

> **(R\*) — the C1 gate.** For every `z`, uniformly in `m`, at the deployed endpoint `γ ~ 1/log n` (equivalently: below the injectivity threshold / on the high-degree line / in the out-of-phase augmented code):
> `#{ M ⊆ μ_n : σ_M has no binomial factor X^{d0}-c, E_w(M)=z } ≤ poly(n)`.

Provably-equivalent faces of this one object:
- the max-over-`z` seed-count `Σ_{j≥1} N_{4j}(z)·C(n/4-j-1,m/4-j) ≤ Lambda_0`;
- `|Gamma| = #{γ : ∃c∈C, agr(c,f1+γf2)≥a} ≤ poly(n)` (deg f2 irrelevant);
- the ternary near-min split-BCH codeword count;
- restricted RS list-decoding `Lambda_S(t)` past Johnson;
- "is RS on `μ_n` a lossless condenser (up to poly)?";
- worst-case ground-state degeneracy of the diluted spin-1 chain = sub-extensive residual entropy `S_0=O(log n)`.

**Everything unconditional stops at the frozen strip. Past it, (R\*) is the only missing piece.**

**Ranked live routes to close it:**

1. **Degree-6 character-SDP / SOS positivity (SDP-3).** [OPEN, PARKED] The last unexcluded *collective* mechanism; has exactly the union-bound shape `exponent_race` proves is required; level-3 read-out is the single blocking item. Provability flag, environment-limited but resumable.
2. **Big geometric monodromy (Layer-2 / w-uniform joint).** [DERIV reduction; DIAGONAL half now THM] The diagonal `[2]`-descent big-monodromy and A0(5)/V_minus1 distinctness are *proved*, with a verified Katz-Tiep identification — genuine partial progress. The remaining open half is the *joint* w-uniform monodromy; one of only three live collective vehicles.
3. **Correctly-defined `N-bar` / `|Gamma|` measured at native scale.** [MEASURED, scope-limited] The object is exactly measurable, but `n≤64` provably cannot separate `poly(n)` from `O(1)` — the two bracketing walls *are* the finding. Needs a separating-scale computation on the open high-in-both-coordinates family.
4. **Subgroup Vinogradov (V) / joint power-sum equidistribution `R_k`.** [OPEN, empirically tight k=1..7] Would supply the load-bearing analytic input to the moment kernel; general `(r,w≥2)` is the classical open subgroup-sum problem.
5. **Polynomial method / Stepanov in dim≥2.** [OPEN surviving vehicle] `#(V_{m,w}∩μ_n^r)≤n^{dim-δ}` uniform = C1 at fixed m; a named open AG problem (higher-dim Corvaja-Zannier).

---

## 5. Meta-reading

**What the convergence means.** Three dozen structurally independent routes — a combinatorial fibre decomposition, a coding-theoretic union bound, an arithmetic-geometry monodromy computation, an information-theoretic condenser question, a statistical-mechanics ground-state degeneracy, a cryptographic soundness-bit accounting — all funnel into the *same* `max_z`-of-a-syndrome-count object, and each independently pinpoints the loss at the *same* place: the `max`-vs-`mean` gap costing one factor `log n` (`≥log p` union over `~p²` fibres; per-pair height cap `(1/γ)log n` vs truth `H/γ`; moment order `k*≈log2 n`; the `n/p^γ` descent non-contraction). That so many disparate formalisms locate an identical irreducible core, and that every attempt to route *around* it (descent as a class, spectral/`ℓ²`, global Fourier, second-moment, RSR, spin-glass concentration, the Witt collective jet) returns a *proved* no-go landing back on it, is strong evidence that C1 is the true and only core — not an artifact of one framing.

**Balanced against the honestly-thin affirmative side.** The evidence that C1 is *true* is real but qualified: it is **annealed** (B8: dead in expectation, never a worst-case bound), **fixed-word** (the prize-box `Lambda_max=Lambda_0` theorem, which is exactly why C1's residual relocated to the high-degree/out-of-phase sector), or **small-`n`** (`Lambda_max=Lambda_0` exact in every in-phase gas-dead cell, but only at consistency scale). The one place C1 genuinely bites — the open family that is high in **both** degree and weight, maximally far from the code — has `|Gamma|∈{1,2}` flat across `n=16,32,64`, **with no measurement at a scale that can distinguish `poly(n)` from `O(1)`.** The lean is mildly toward C1 TRUE (no attack found across the whole corpus; every counterexample-hunt returns clean-negative = positive-for-C1; the exceptional family is classified, bounded, and extinguishing). But the affirmative column is annealed / fixed-word / small-`n`, and the gate has not moved: **C1 remains the single OPEN gate, its doubt located precisely at the `max_z` step over `~p²` fibres.**

*Lean status footnote: the repo is genuinely sorry-, admit-, and axiom-free (`native_decide` is the only elevated-trust tactic); the FLAGSHIP §7 sorry-audit claiming 16 files with sorries is STALE (actual = 0). T1's `NormPerRung.lean` is `proof_wanted` — statement-only, not machine-proved — so T1's [THM] status rests on the audited paper proof, and the two headline 2026-07-23 closures (frozen-strip sub-claim; fixed-word prize-box `Lambda_max=Lambda_0`) inherit that "audited paper theorem, not Lean-checked" caveat.*