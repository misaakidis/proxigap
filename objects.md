# Objects and relations: canonical glossary

*2026-07-18. Purpose: one page fixing the program's object system — canonical
names, deprecated aliases, the field each object lives over, and the proved
edges between them. Written after a self-audit found that unclear field
bookkeeping had produced a wrong conjecture statement (correction #3). This
file is also the synchronization artifact for the parallel track: any new
object or edge should land here first. Levels: WORD (one received word),
RUNG (one fold step), LINE (one challenge line), NOTION (agreement
definitions), PROTOCOL (soundness statements).*

## Objects

| Canonical name | Deprecated aliases | Level | Lives over | Defined in | Status |
|---|---|---|---|---|---|
| Λ(𝒞,δ,f), Λ(𝒞,δ) | list | WORD | any | 680 Def. 2.8 | external |
| grand list / MCA challenges | "faces" | NOTION | ε*·\|𝔽\| — state which 𝔽; Lemma 2.21 converts | 680 p. 5 | external |
| E_w max-fiber Λ_max | core object | WORD | base | `notes/core_object.md` | reparameterization of the list face [exact] |
| structured sublist Λ_struct | condensate | WORD | char-0 relations; realized over base/subfields | KKH26 / 680 App. C; `notes/` | exactly countable [proved instances] |
| generic remainder | gas | WORD | field-specific | `notes/` two-fluid | average-controlled; quenched = kernel |
| rung identity, S-sector | fold identity | RUNG | base | `notes/rung_theorem.md` | [THEOREM] |
| windowed S-census T(s₀) | kernel form B | RUNG | base | `notes/rung_theorem.md` kernel-equivalence | open kernel (rung form) |
| line {f₁+γf₂}; Z; P(c); spor_γ(c) | pencil (retired) | LINE | 𝒞's field; γ from same field — extension use needs 𝒞_𝔽 via Def. 2.20 | `dichotomy_lemma.md` | [THEOREM] |
| power curve {∑ⱼ γʲfⱼ}; ℱ_curves | — | CURVE | 𝒞's field | `Proxigap/CurveDichotomy.lean`, `CurveAgreement.lean`, `CurveProtocol.lean` | pointwise dichotomy + challenge cap (≤ℓ) [Lean]; **unique-decoding band closed** (ε_ca = ε_pg = ℓ(⌊δn⌋+1)/q at (ℓ+2)δ<δ_min, sharp; attack ≥ℓ/q) [Lean]; above UD, B1–B10 lift + cluster count open |
| persistent sector; L_pers(θ) | part of "Inv" | LINE | as line | `bridging_lemma.md` | [proved]: supported on Z; = symmetry locus on FRI lines (Thm 2) |
| degenerate class; collinear γ-families | q-families | WITNESS | as line | `dichotomy_lemma.md`; census | [proved]: = Def. 4.21's collinear witnesses; Poisson-priced empirically |
| cluster count N_t | — | LINE | as line; **benchmark must be subfield-aware** (B7) | `bridging_lemma.md` | **THE open object**: constant-rate high-band \(B_*\) + \(W>\tau\). B21–B22 close mid-band / bounded-\(k\) \(W=2\) |
| MDS-coset slices B11–B22 | — | LINE | \(D=\mathrm{RS}_k+\langle f_2\rangle\); e₂=0 ⇒ MDS | `bridging_lemma.md` B11–B22; `experiments/verify_B22.py` | B11–B22 **[THEOREM]**; \(W=2\) annealed edge poly for \(k=O(1)\) (B22). Open: constant-rate high-band + \(W>\tau\) |
| excess coset agreement e₂ = m₂ − k | — | LINE | as line | B4 regime caveat | the above-Johnson line invariant; conjecture not yet e₂-stratified |
| ε_ll (line-annealed list error) | pencil-annealed | LINE | as line | `addressing_680.md` §6 | secondary object — see fork below |
| line decodability (δ,α,β); relation theorem | — | NOTION | witness U: 𝔽→𝒞 | GG25 Def. 3.1 / 680 Def. 4.21, Thm 4.22 | external; valid at all δ; curves need dn+1 |
| floor, cliff, minting inequality | reserve | WORD/PROTOCOL | base field & 𝒞^{≡e} form via Lemma 2.21 | `notes/audit_rsmca_unsafe.md`; `linter/` | [audited] |
| persistent-sector list problem | — | WORD (restricted domain) | RS on adversarial \(Z_v=\mathrm{Agr}(f_2,v)\) (certification game) | `bridging_lemma.md` (post-B10); sweep #3; commit `5d170f6`; `experiments/persistent_sector_game.py` | **half-settled**: fiber-aligned \(Z\) **[THEOREM]** bad. **Primary open** = leader genericity (lists on non-aligned \(Z_v\) vs annealed). ∩-exceptionals secondary. Certification = proof strategy, not a third equal open object |

## Proved edges

- Pointwise dichotomy → agreement profile → challenge caps (`dichotomy_lemma.md` Thm 1, Lem 2).
- Fold factorization: rung S-condition = product of two pointwise line conditions; persistent S ⟺ antipodal-symmetry locus (Thm 2) — the WORD↔RUNG↔LINE weld.
- B1/B2: N_{t+1} + L_pers (+ scalar-line automorphism) → collinear witness → (δ,α,(n+1)/q)-line decodability.
- B3: + 680 Thm 4.22 → ε_mca ≤ (n+1)(N̄+L̄+L+1)/q at any δ.
- Lean composite [proved, standard axioms]: `Proxigap/LineDecoding.lean` — `LineKernel` (the kernel as a named Prop) → `MCAErrorLE` with sharp B1 constants (`mcaErrorLE_of_lineKernel_sharp`; coarse form as corollary); sporadic challenge cap `card_sporChallenges_le` = dichotomy Lemma 2; B2 strengthened (`mcaBadFrac_le_of_scalar`: scalar lines ≤ 1/q unconditionally); B3-faithful `mcaErrorLE_of_lineKernel_nonscalar` (kernel only on non-degenerate lines); constant families suffice (0 ∈ C).
- B4 [Lean: `slope_agrees_on_inter`, `card_inter_le_of_distinct_challenges`, `challenge_eq_of_two_clusters`]: distinct-challenge clusters share ≤ m₂ points; concentration regime δ < (1−ρ)/2 only (m₂ ≥ k — the interpolation floor explains the classical half-distance barrier).
- B5 [Lean: `same_challenge_inter_le`, `collinear_of_triple`; RS instantiation via Bracket's `RSCode_agreement_le`]: k-subset at 3 distinct challenges ⟹ one collinear family; ≤ 2 sporadic clusters per k-subset.
- B7 (domination): N_t ≥ \|Λ(𝒞, 1−t/n, f)\| for every word — cluster bound ⟹ list challenge at reduced radius. Forces the subfield-aware benchmark.
- **Unification (§7½)**: cluster count + persistent-sector list = ONE subset-restricted RS list problem (the two translate-spectrum ends). c ≈ 0.68 = the derivable annealed-cutoff constant (base-field cutoff t≈1,116,050 = floor a₀±4), NOT a calibration.
- B8 (half-quenched moment) [Lean core: `card_agree_ge_le` (annealed benchmark C(n,m)q^{n−m} as a theorem), `card_agreeOn_eq`, `card_generators_cluster_le` (per-(c,γ) generator count ≤ benchmark)]: for every f₁, E_{f₂}[off-zero cluster count] ≤ A(t+1); B7 tight up to annealed slack for all but q^{−s} of generators; kernel = census of the exceptional generator set. (FULLY Lean now: `sum_generators_cluster_le` — Σ over all generators of the off-γ=0 cluster class ≤ |Cs|·(q−1)·A(t+1), the complete half-quenched moment; per-(c,γ) count and benchmark also machine-checked.)
- B9 (two-tier decomposition, any extension degree) [Lean core: `twotier_components` in `Proxigap/TwoTier.lean` — the componentwise split c₀ = β₁+g₀β₂, cⱼ = gⱼβ₂ over a systematic 𝔹-basis, pure linear-independence]: extension-challenge clusters of base-valued lines = (base cluster) × (generator-list member), affine families; proves the subfield stratification of correction #3. RS collapse (>k ⟹ one slope) is now Lean too: `twotier_collapse` (`Proxigap/TwoTierCollapse.lean`) — two base RS codewords agreeing with the same word on ≥k points are equal, via `RSCode_agreement_le`. B9 fully machine-checked (components + collapse).
- B3 sharpened (via Lean B2): ε_mca ≤ (N̄⌊n/(t+1)⌋ + nL̄ + 1)/q — the L input is deleted; two inputs only.
- B2⁺ (near-codeword generator stability) [THEOREM elementary; Lean; verified `near_codeword_generator.py`]: f₂ = v+e, v∈𝒞, wt(e)=w ⟹ ε_mca = 0 at proximity loss w/n (pair agrees with (c−γv, v) on S∖supp(e)). Directly handles B8's exceptional set (near-code = large e₂ = small w) — the RIGHT tool there; class-bound kernel needed only in the moderate-distance structured MIDDLE band. [LEAN, std axioms: `mca_pairAgree_of_near_codeword` (pair upgrade) + `mcaBadFracProx_eq_zero_of_near_codeword` (HEADLINE: the two-radius `mcaBadFracProx` = 0 at loss w/n) in LineDecoding.lean].
- B10 (translation invariance) [Lean]: mcaBadFrac invariant under codeword translation of either word; LineKernel-over-all-lines is UNSUPPLYABLE (near-codeword generators carry a harmless q-family). Translation and the B2 scaling automorphism are INDEPENDENT repairs (neither covers the other's regime); the supply-ready capstone is `mcaErrorLE_of_lineKernel_main`: scalar lines 1/q unconditionally + class bounds at some translate of every non-scalar line — the exact supply target of the conjecture.
- B11–B13, B14.a–b, B14.i [THEOREM]: weak/seed cluster bounds; relative seeds; line-meets-code ⇒ \(N_t=1\).
- B15–B22 [THEOREM]: MDS coset spectrum for \(W\le\tau\) (B21); **B22** \(W=2\Rightarrow N_{k+2}\le 1+\binom{n-2}{k-1}\) (poly if \(k=O(1)\)). Open: constant-rate high-band + \(W>\tau\).
- Restriction proposition (persistent sector, commit `5d170f6`) [THEOREM]: C.6 / KKH mechanism survives fiber-aligned \(Z\supseteq\psi^{-1}(Q)\); structured branch of persistent-sector dichotomy settled constructively. Open half = game-form genericity over coset representatives \(Z_v=\mathrm{Agr}(f_2,v)\).
- Kernel-equivalence (rung track): E_w-form ⟺ windowed S-form, the useful direction by rung induction (`notes/rung_theorem.md`).

**Namespace note.** MCA ladder = **B1–B10** (line→MCA). MDS-coset / seed slices = **B11–B22** (`bridging_lemma.md`). Do not collide these series in prose.

## List-track objects and edges (added 2026-07-19)

*The sections above are the MCA/line-track object system (2026-07-18). The LIST
track has since acquired its own objects; registered here per this file's rule
that new objects and edges land here first. Synthesis: `kernel_synthesis.md`,
`properties_of_V.md`; operative plan: `plan_V.md`.*

| Canonical name | Level | Lives over | Defined in | Status |
|---|---|---|---|---|
| moment-curve energies `R_k`; diagonal `D_k`; annealed `N_k` | WORD | base | `higher_energy.md`, `properties_of_V.md` | diagonal-exact for `k ≤ w` **[THEOREM, Lean at k=2]**; `k > w` = (V) |
| **(V)** subgroup Vinogradov ⟺ big monodromy of `{P(ξ)}` | WORD | base | `higher_energy.md`, `plan_V.md` | **THE list-track residual [OPEN]**; Layer 1 [THM], Layer 2 (coset mixing) open |
| twist family `{T_j}`; twist-isotypic `F(J;J')` | WORD | base | `monodromy_w2_execution.md`, `notes/a0_monodromy_family.md` | interference mechanism (`T_0` rank 1) [THM]; per-class `≤ C p^{5/2}` [THM] |
| locator prefix `T_z`; received word `f_z = −T_z` | WORD | any domain | `locator_correspondence.md`, `Proxigap/Locator.lean` | the fiber↔list bridge **[THEOREM, Lean]** |
| tilted-Halász assembler `ρ_tilt` | WORD | base | `notes/halasz_w2_proof.md`, `fixed_w_constants.md` | fixed-`w` closure [proved on paper]; constants at the `R₂` floor |
| condensate sectors (even / quarter / mixed) | WORD | base | `properties_of_V.md` P12; `experiments/tower_detector.py` | argmax = largest structured sector, `v₂`-gated [MEASURED] |

**Proved edges (list track).**

- **Locator correspondence** [THEOREM; Lean `Proxigap/Locator.lean`]: with
  `k = m−w`, `f_z = −T_z`, the map `M ↦ σ_M − T_z` is a bijection from the fiber
  `{M : |M|=m, E_w(M)=z}` onto `{R ∈ P_{<k} : agr(R,f_z) ≥ m}`, every such `R` at
  agreement exactly `m`. Hence **`X_z = |L(f_z, δ)|` with equality both ways** —
  the max-fiber object and the RS list are the *same count*. This upgrades the
  core-object row's "reparameterization of the list face [exact]" to a
  machine-checked edge. Domain-agnostic (needs only `|D| = s` distinct points).
- **`R₂ = 2s² − s` diagonal-exactness** [THEOREM; Lean `Proxigap/DiagonalEnergy.lean`;
  general `w` in `Proxigap/PowerSumRigidity.lean`]: `w` power sums pin `w` points,
  so `R_k = D_k` exactly for `k ≤ w`. The sole arithmetic input of the fixed-`w` bound.
- **Fixed-`w` closure** [proved on paper, `notes/halasz_w2_proof.md`]:
  `Λ_max ≤ C_{w,ρ}·(p^w/s^{3/2})·max(1,A)` at fixed `w` and constant rate, via tilted
  Halász against the diagonal-exact 4th moment. Closes the sweeps-#8–11 [NOT FOUND]
  at fixed `w`; does **not** reach `w = Θ(s)` (the `p^w` prefactor).
- **Assembler thesis** [ARGUED, `notes/lens_ag_combinatorial.md`]: the `√q`/`p^{w/2}`
  wall is a wall of the **assembler** (Cauchy–Schwarz, MacWilliams), not of the
  arithmetic; the Halász large-deviation route keeps what CS discards. The same
  `~s²` gap is the floor on sharpening the fixed-`w` constants (`fixed_w_constants.md`).
- **Admissibility ≡ non-tautology** [verified, `admissibility_sweep.md`]:
  `k = κ − w ≥ 1 ⟺ κ > w ⟺` the rung carries content; `κ ≤ w` rows are Newton
  identities, not measurements.

**Non-edge.** (V) is *not* an MCA object: the protocol face deployed FRI consumes
is strictly weaker (`properties_of_V.md` P17). Do not quote (V) as gating deployed
soundness.

## Declared forks and non-edges (read before extending)

1. **ε_ll vs N_t — two consumers, one dichotomy.** N_t feeds the MCA route
   (collinearity via B1–B3). ε_ll feeds round-by-round FRI error terms
   (candidate replacement for \|Λ(𝒞^{≡2},δ)\|/\|𝔽\| in 680 Lemma 6.6-style
   bounds). ε_ll is bounded via the same dichotomy (dichotomy_lemma Thm 4)
   but is NOT needed for the MCA pipeline. Canonical: N_t primary, ε_ll
   secondary. Do not merge them in prose.
2. **Two windows, not yet one kernel.** The rung window
   [g+2, g+2+2(m₁−1)] (windowed S-census; parallel track) and the cluster
   window (k, a₀−|Z|−1] (this track) play the same role at different
   levels and are NOT formally related. Until a lemma maps fold-line
   clusters to S-census members (or declares them independent), "the
   kernel" is TWO objects. Coordinate with the parallel track before
   claiming either implies the other.
   *Input needed:* candidate map fold-line \(N_t\) ↔ S-census members, or
   independent kill criteria until FRI specialization forces a weld?
3. **Field bookkeeping is load-bearing.** Every object's field must be
   named. Known traps: budgets ε*·\|𝔽\| (which 𝔽; Lemma 2.21 converts);
   annealed benchmarks (subfield-aware max, per B7/correction #3);
   protocols with base-field words and extension-field challenges (lines
   live in 𝒞_𝔽; the B-lemmas apply to 𝒞_𝔽 verbatim since it is 𝔽-linear,
   but populations stratify by subfield).
4. **e₂-stratification unstated.** The census tested e₂ ≈ 0 only; the
   conjecture is not yet stratified by e₂, and the near-generator regime
   (large e₂; descent-shaped) is the exceptional set B8 isolates — the
   kernel's current address. (Two-tier lines: now PROVED in general, B9.)
5. **Curve arity ℓ > 2: pointwise dichotomy proved (`Proxigap/CurveDichotomy.lean`, `curve_dichotomy`), and the UNIQUE-DECODING band now closed (`Proxigap/CurveAgreement.lean`, `Proxigap/CurveProtocol.lean`, 2026-08-29).** Agreement with a degree-ℓ curve at ℓ+1 distinct challenges ⟹ higher generators vanish, value = f₀. Quantitatively: for (ℓ+2)δ < δ_min, `ε_ca^{(ℓ)}(C,δ,δ) ≤ ℓ(⌊δn⌋+1)/q` with **no proximity loss** (Lagrange interpolation in the challenge variable + an incidence double count), hence the same bound for `CurvePGErrorLE` and for curve-batched Construction 6.9 soundness, matched from below by `≥ ℓ/q`; the coarser `ℓn/q` form ([BCIKS20] Thm 1.5's shape) is kept alongside. See `notes/CURVE_UNIQUE_DECODING_20260829.md`. **UPDATE (same day): the RADIUS is now closed at `δ_min/2`** — `Proxigap/CurveUniqueDecoding.lean` / `Proxigap/CurveUDCard.lean` prove curve correlated agreement, the curve proximity gap and curve-batched Construction 6.9 soundness for every `δ < δ_min/2` and every arity, with error `((k+2)ℓ(e+1)+ℓ)/q`, `e = ⌊δn⌋`; the folding factor no longer shrinks the admissible radius, only the constant (formal Berlekamp–Welch over `𝔽[Z]`, one row short of square, squared up by a duplicated row, run at the maximum error count). See `notes/DELTA_MIN_HALF_REACHED_20260829.md`. **Still open:** the constant at the full radius — the target is `O(ℓn)` ([BCIKS20] Thm 1.5's shape), NOT the elementary `ℓ(e+1)`, which `Proxigap/CurveSharpLimit.lean` REFUTES above the elementary band (a far tuple on `μ₄ ⊆ 𝔽₉₇` at `k=2`, `δ=1/4 < δ_min/2`, with 4 good challenges against `ℓ(⌊δn⌋+1)=2`; the error position moves with the challenge). Exhaustive search shows `ℓ(e+1)` is attained exactly on `(ℓ+2)δ < δ_min` and exceeded immediately outside it; anything ABOVE unique decoding (Johnson and beyond); the curve-cluster COUNT and the dn+1 relation-theorem side (680 Q&A / GG25); [NOT FOUND] in literature (sweeps #1–3). The line-level B1–B10 are still not lifted to curves.
6. **Certification ≠ object.** True \(\varepsilon_{\mathrm{mca}}\) is translation-invariant
   (B10). Choosing a certify-friendly translate is a *proof strategy* for
   Lean supply; do not elevate the certification game to a third open
   problem co-equal with \(N_t\) or persistent lists.

## The fold is the axis: both challenges share ONE folding-invariant core

(See `fold_axis_synthesis.md`.) Though the two grand challenges are
independent as quantities (below), their two-fluid *condensates coincide*:
the LIST condensate (A with ∏_A = f(x²), verified: μ_{2^j}-cosets saturate
the value-dist bound, hierarchy tracks fold depth generic<μ₂<μ₄) and the MCA
condensate (persistent sector = antipodal-symmetry locus, Lean) are the SAME
folding-invariant sublist (x↦−x = kernel of the fold x↦x²). So the whole
prize reduces, along the fold axis, to: (1) the folding-invariant condensate
— exactly countable (Sivek/antipodal tower), boundary-confined by the reserve
law; (2) ONE folding-generic gas anti-concentration, shared by both
challenges (LIST: generic poly value-dist annealed; MCA: B8). FRI's fold
randomness attacks the gas; the condensate is what survives folding, and it
descends the tower — so the FRI kernel is the descent of one countable
object, not an amorphous band. [synthesis; condensate coincidence
verified/Lean, shared gas conj].

## The two grand challenges are INDEPENDENT (do not conflate)

680 poses two grand challenges (Boneh lecture); they are independent, and this
program's bridge relates them in ONE direction only, loosely.

- **LIST challenge** [WORD level]: Λ_max(m) = max_w |Λ(𝒞, 1−m/n, w)| = max fiber
  of E_w (`notes/core_object.md`) ≤ ε*·q. A property of single words.
- **MCA challenge** [LINE level]: ε_mca(𝒞, δ) ≤ ε* (680 Def. 4.3). A property of
  lines {f₁+γf₂}.

Relation is one-way and sufficient-not-necessary: the bridge B1–B3 gives
ε_mca ≤ (N̄·⌊n/(t+1)⌋ + n·L̄ + 1)/q, consuming the list challenge at radius
δ+t/n (L̄) AND the cluster count N̄ — so a list bound FEEDS an MCA bound. But:

1. **Λ_max ≠ N_t.** N_t is the LINE cluster count (non-collinear proximates on
   {f₁+γf₂}); Λ_max is a SINGLE-word list. B7 gives N_t ≥ single-word list at
   reduced radius (domination), NOT equality. Large N_t ⇎ large Λ_max.
2. **The N_t→ε_mca reduction is LOOSE (B2/B2⁺/B8/B10 are MCA-only).** A large
   N_t (or large fiber) need not give a large ε_mca: near-code GENERATORS carry
   N_t ≈ q yet are MCA-harmless (B2⁺/B10). So MCA can be attacked on a SMALLER
   target (the moderate-distance structured MIDDLE band), and closing MCA
   neither resolves nor refutes the list challenge.
3. **Near-code WORD vs near-code GENERATOR — different objects.** A word within
   ε of a codeword has list EXACTLY 1 (RS min distance (1−ρ)n+1 > δn in the
   band) — never a Λ_max counterexample. A near-code GENERATOR f₂ = v+e has huge
   N_t but B2⁺ makes its line MCA-safe at proximity loss w/n. Do not conflate.
4. **Both challenges are OPEN in the INTERIOR band** J < δ < capacity −
   Ω(1/log n), independently. KKH only refutes worst≈average at the BOUNDARY
   (δ = capacity − Θ(1/log n)), for both. The interior is unproven, not false
   (lit sweeps #4, #5).

*Interior-band evidence (thread 1, `experiments/interior_condensate_gas.py`
+ `interior_condensate_reserve` output).* Full exact enumeration of E_w fibers
on μ₁₆ (n=16, k=8) across the whole interior band m ∈ {9,10,11}: Λ_max is
within a small constant of the average (1.0×, 1.2×, 3.4× A — the last being a
size-3 fiber vs mean 0.89, pure Poisson), and the gas (non-antipodal) max
equals Λ_max, so the tiny excess is NOT condensate-driven. The condensate is
present (56 antipodal subsets at m=10) but produces no anomalous fiber —
because its own list C(s/2,s/4) ≈ 2^{s/2} at gap-to-capacity 1/s is O(1) at
constant (interior) gap, reaching only n^c at the Θ(1/log n) boundary and
super-poly only PAST it. So the condensate itself obeys the reserve law:
**both the condensate and the gas are poly throughout the interior**,
supporting Λ_max ≤ poly·A there, with any blowup confined to the excluded
boundary (matches sweep #5's "boundary only" [conj + exact small-scale]).

*Collision separation lemma (L1 foundation) [THEOREM, elementary; verified
exactly].* From engaging sweep #6's Q4 second-moment route: two DISTINCT
m-sets M ≠ M' with E_w(M) = E_w(M') must disagree in MORE than w positions,
|M∖M'| ≥ w+1. Proof: with T = M∩M', A = M∖M', B = M'∖M (|A|=|B|=j), the
collision means ∏_T·(∏_A − ∏_B) has vanishing coefficients in degrees
[m−w, m−1]; since deg(∏_A − ∏_B) ≤ j−1, if j ≤ w these w conditions force
e_1..e_j(A) = e_1..e_j(B) ⇒ ∏_A = ∏_B ⇒ M = M'. Verified exactly
(`experiments/collision_taxonomy.py`, μ₁₆): min j = w+1 across all 108k
colliding pairs, no exceptions; j concentrates at w+1, w+2; residual pair-
correlation ratio to annealed ≤ 1. This is what makes the L1 √q-dodge work:
colliding pairs are FAR apart, so the per-pair match is a q^{−w} coefficient
constraint counted by polynomial identities (degree ≤ w root-counting), NEVER
a character sum. The remaining L1 step: bound the gas pairs (condensate
subtracted) by poly·A² via this constraint count.

Practical split: LIST via second-moment on E_w fibers
(`notes/lit_sweep5_list_interior_maxfiber.md`, Lemma L1); MCA on the middle
band directly (B2⁺/B8 remove the near/far ends). TWO separate theorems — do
not merge into one statement.

## Prize focus (direction review 2026-07-18)

> **Scope note (2026-07-19).** This block is the **MCA/line-track** direction
> review and is current *for that track*. The **list track**'s frontier has since
> moved: its residual is **(V)** (see the list-track section above,
> `kernel_synthesis.md`, `properties_of_V.md`, `plan_V.md`), with the fixed-`w`
> case closed and the fiber↔list bridge machine-checked. Do not read the two
> must-proves below as the list track's open items.

**Must prove (prize face):**
1. Constant-rate high-band \(B_*\) at \(t=k+2\) (B22 is poly only for \(k=O(1)\)), and cosets \(W>\tau\).
2. Persistent lists on **non-aligned** leader \(Z_v\) vs annealed (genericity census).
   Attack plan: [notes/lit_sweep4_restricted_list_Z.md](notes/lit_sweep4_restricted_list_Z.md) (Lemmas P1–P2).

**Scaffolding — demote (not the challenge):**
closed B11–B22 edge/spectrum / bounded-\(k\) cases; aligned-\(Z\) settled branch;
rung↔line weld (unless FRI submission); \(\varepsilon_{ll}\). BCHKS TR25-169 = classical
Johnson floor + Thm 1.9 polarity — not an A2 ingredient.

**Risk reminder.** Cleaning isolates two leftovers; it does **not** reduce their
classical hardness. Track B (FRI-only \(N_t\)) is a valid weaker submission if
worst-case A2 stalls — say so explicitly.

**Primers:** [`notes/primer_approach_680.md`](notes/primer_approach_680.md) (MCA→\(N_t\)) → [`notes/coset_Nt_geometry_primer.md`](notes/coset_Nt_geometry_primer.md) (coset/MDS/geometry + Track B) → [`notes/Nt_attack.md`](notes/Nt_attack.md).

## Corrections ledger

1. Poisson rate of the degenerate class (`dichotomy_lemma.md` §7).
2. B4 concentration regime: below (1−ρ)/2, not above Johnson
   (`bridging_lemma.md` B4 caveat, B6 correction).
3. §7 benchmark: top-field-only form refuted by B7 + audited floor;
   subfield-aware form adopted (`bridging_lemma.md` B7).
4. Persistent-sector “leader zero set” → **game form**: \(Z_v=\mathrm{Agr}(f_2,v)\),
   supplier optimizes over the coset (`bridging_lemma.md` post-B10 probe).
   Hamming-sparsity of a leader does **not** constrain \(Z\) structure;
   sparse-root/fewnomial transfers on leaders **[BREAKS]** (type mismatch).
5. Structured branch of persistent-sector dichotomy settled (`5d170f6`);
   open = generic-representative half only.
6. Direction review: subdivision/cleaning ≠ hardness reduction on mid-window
   \(N_t\) or generic-\(Z\) lists; certification game demoted (fork #6).

## Attribution ledger (external claims scoped by lit sweeps)

- Single-word translate-by-codeword distance invariance: classical
  folklore (standard-array/coset-leader decoding) — never claim.
- B10 novelty = two-word line invariance + coset-leader supply package +
  Lean capstone ([NOT FOUND] in BCIKS/BCHKS/Hab/GG25, sweep #3).
- B8 quantifier shape ∀f₁/almost-all-f₂ on line statistics: [NOT FOUND]
  (sweep #3, Q1). Smoothed analysis also **[BREAKS]** for this quantifier —
  do not reopen from that side.
- Restriction / C.6-on-aligned-Z: internal theorem (`5d170f6`); F-slogan
  “rigidity fails on coset structure” is now a measured fact on that branch.
- 680 received a July 2026 update (KKH comparison, MCA lower bound) —
  re-check section numbering against it before any citation freeze.
