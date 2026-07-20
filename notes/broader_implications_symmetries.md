# Broader implications: FRI/STARK design, and the symmetries of MCA/list decoding in wider science

*2026-07-21, coordinator synthesis. Tags: [GROUNDED] = follows from banked theorems/measurements;
[DESIGN] = actionable engineering consequence; [ANALOGY] = structurally exact correspondence,
transfer unproved; [SPEC] = speculative direction. Companion: `seventh_projection_synthesis.md`,
`layer2_discussion_log_2026-07-20.md` §3, `anchored_ladder_field_design.md`.*

## 1. FRI / STARK design consequences

| axis | consequence | tag |
|---|---|---|
| **capacity** | Three-zone map final: Johnson proved (BCIKS); boundary strip 1/log n provably unsafe (KKH); interior now upgraded from "measured" to "averaged theorem-candidate at annealed scale" (excess pole 1/4: `excess_measure_coefficients.md`). Never parameterize into the strip; interior aggressiveness is backed by average-case near-theorem, worst-case conjecture. | [GROUNDED] |
| **security** | The residue of the whole prize is a max-vs-mean gap over the FIELD choice. Design lever: **field-sampling FRI** — sample/rotate the FFT prime (or run two fields) and the soundness story rests on the *averaged* statement (near-theorem) instead of worst-case (conjecture). A fixed famous prime could in principle be an "accident prime"; measured accident impact is O(n²) ≪ n³ even when hit, so the exposure is quantitatively tiny — but sampling removes it in principle. | [DESIGN] |
| **field ranking** | Goldilocks is structurally worst (2-part = √p exactly: anchor-less, permanently critical); BabyBear anchored above 2^24; provable-domain candidates 3·2^30+1, 3·2^36+1, 9·2^33+1 make every deployed domain provable via B2_weak/annulus theorems. | [GROUNDED/DESIGN] |
| **succinctness/speed** | In the proven dense zone (domain ≥ p^{3/4}, extended conditionally to p^{2/3}) the Johnson 2×-query penalty is avoidable with *proofs*, not conjectures: query counts set by theorems. Small-p + extension-field sampling is a strictly good trade (LIST object stays base-field). | [GROUNDED/DESIGN] |
| **proof size / preprocessing** | Per-prime FFT certificates (bad-frequency enumeration, one length-p FFT per coset ray) are cheap offline artifacts: a "field certificate" shipped once per ecosystem, converting conjectural margins into audited constants for THAT field. | [DESIGN] |
| **parallelization/circuitry** | FRI pipelines *because* the fold is a renormalization fixed point (exact self-similarity; log §4). The two-fluid split gives a soundness monitor: the only structured adversary class is the antipodal condensate — a cheap circuit test (antipodal-symmetry detector on received words) flags the entire enumerable attack surface; everything else is provably gas-like (Cramér). | [GROUNDED→DESIGN] |
| **polynomials/curves** | The wall is domain-agnostic (support √p in a p-point group = Fourier fixed point): circle STARKs (M31 torus) and ECFFT face the same critical object with THINNER literature (circle-Layer-2 never written). But char-0 layers differ: 2-power multiplicative domains have the cleanest condensate (Lam–Leung antipodality) — a genuine argument FOR classic 2-adic domains over circle/EC domains in provability terms. | [GROUNDED] |
| **coding theory** | Above-Johnson list behavior of structured algebraic codes decomposes as (exactly enumerable symmetry-locked condensate) + (Cramér-density gas): proved here for RS on μ_{2^v} at the moment level. Conjecturally the *general* shape for algebraic codes — the right generalization target for MCA beyond RS (folded codes, multiplicity codes, AG codes). | [GROUNDED for RS/μ_{2^v}; SPEC beyond] |
| **crypto beyond STARKs** | (i) Any IOP/PCP using proximity gaps inherits the three-zone map. (ii) Code-based hardness: our results say structured (FFT) domains are NOT weaker than random on average — relevant to attacks conjectured to exploit smooth domains (none exist below capacity; KKH only at boundary). (iii) The mixed subgroup sums W(η,ν) with power saving p^{−1/54}→measured p^{−0.2} are hidden-number-problem-adjacent tools (Diffie–Hellman bit security over subgroups). | [GROUNDED/SPEC] |

## 2. The deep symmetries (what MCA/list decoding "is" in broader science)

**Two-fluid structure [ANALOGY, structurally exact].** List size = condensate + gas is the
arithmetic Bose gas: an ordered phase locked by a ℤ/2 symmetry (antipodal x↦−x = the fold
kernel), *exactly enumerable* (Lean), plus a thermal cloud at annealed density. Our campaign
proved the analogue of "the condensate fraction is computable and the normal fluid is ideal
on average" — and the open conjecture is precisely that the normal fluid has no hidden
condensation at any prime (no accidental long-range order).

**Renormalization [ANALOGY, exact].** s = √p is a genuine RG fixed point: squaring/halving
towers are exactly neutral maps (log §4), the s↔d Fourier duality fixes the critical point,
and the measured excess scaling (pole 1/4 = annealed) says the critical theory has **no
anomalous dimension** — mean-field/free-field criticality, as at an upper critical dimension.
The seven failed tool classes are precisely the operators that are *irrelevant* at this fixed
point; a proof must be a relevant perturbation (worst-case-to-average reduction).

**Quenched vs annealed — spin glass [ANALOGY, exact].** The sign layer IS an Ising system:
spins ε ∈ {±1}^{2κ} on quenched random couplings r_i = √c_i mod 𝔭; δ_N = excess ground-state
degeneracy. Our theorem structure mirrors spin-glass theory exactly: the ANNEALED average is
solved (this week), the QUENCHED (fixed-p, worst-case) is the conjecture, and the conjecture
is literally a **self-averaging statement** — "the disorder (choice of prime) does not matter
in the thermodynamic limit." Spin-glass technology (concentration of measure, Guerra-style
interpolation between annealed and quenched) is a [SPEC] import path never tried: what is
missing is concentration for divisibility events, i.e. second-moment-over-𝔭 of the excess —
computable by our machinery, and the natural NEXT experiment (variance of excess across p).

**Pseudorandomness hierarchy [GROUNDED].** A structured set is pseudorandom exactly beyond
its symmetry-forced moments: orders 2 and 4 are algebra (Newton/Vieta rigidity — the fiber
dimension is 0), order 6 is the first arithmetic test (fiber = conic, dimension jump 0→1).
General principle for ANY algebraic code/domain: locate the first moment where the fiber
acquires positive dimension — that is where proofs end and pseudorandomness conjectures
begin. This is the clean transferable lesson of the whole program, and it is also the
2-point/6-point boundary of high-order expansion: list-decoding above Johnson is a
**higher-order expander-mixing** property (2-point mixing = classical expansion = Johnson;
6-point mixing = interior band) — connecting to high-dimensional expanders [SPEC: HDX-based
codes might import our two-fluid split as their soundness decomposition].

**Physics problems shown "random" [ANALOGY→SPEC].** The same object — signed sums of
quenched random units hitting zero — is the Littlewood–Offord problem (proved side), random-
field Ising ground states, and quantum spin-chain degeneracies. Our exact anatomy (accidents
are multiplicity-one, anatomy Type A/B, annealed density) is a rigorous instance of "physical
disorder is Cramér-random at first non-symmetric order" — usable as a benchmark model:
arithmetic disorder (primes) passing the same tests as physical disorder is evidence for the
universality class, and μ_s-on-parabola is perhaps the cleanest deterministic system whose
6th-order Gaussianity is (a) true numerically, (b) provable on average, (c) open worst-case.

**MCA as local-to-global rigidity [GROUNDED/SPEC].** Correlated agreement = "correlated local
consistency implies global algebraic structure" — a rigidity/property-testing statement whose
symmetries (translation invariance B10, two-tier stratification B9, scalar-line gauge B2) are
gauge symmetries of testing. Same shape as: rigidity percolation, low-degree testing in PCPs,
tensor-network injectivity, and sheaf-theoretic local-to-global principles. Applications
beyond proofs: distributed storage repair (batched openings), verifiable delegation, and any
setting where many noisy views must certify one algebraic object.

## 3. Honest boundaries

Everything in §2 marked [ANALOGY] is structurally exact as a *dictionary* but transfers no
theorem by itself; the two candidate imports with real teeth are (i) concentration/self-
averaging technology from disordered systems onto the excess-over-𝔭 variance (next
experiment), and (ii) HDX higher-order mixing as a home for the 6-point boundary. The design
consequences in §1 rows 1–6 are deployable today; rows 7–9 gate on the torus/EC analogues
and the general-code two-fluid conjecture, both open.
