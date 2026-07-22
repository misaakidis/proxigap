# Ethereum as a single crystal — ranked novel directions (workflow brainstorm)

*2026-07-22, orchestrator workflow (ranker → three adversarial judges → writer). This note is
the writer-stage synthesis of a brainstorm that takes the thought experiment "**Ethereum is one
single crystal** — one canonical chain, no grain boundaries, the EVM its only interface" and
mines it for research directions that transfer the corpus's crystallography/condensed-matter
frame onto Ethereum's protocol objects. Twelve seeded directions were scored by three judges: a
**grounding judge** (physics/corpus-fact correctness, corrects the grounding tags), a **novelty
judge** (locates prior art), and an **actionability judge** (sharpens or rejects the next step).
The ranking below is POST-JUDGMENT (survivors first); each direction keeps its seed number Dk
so nothing is silently reordered away, and every judge issue is folded in as a downgrade or an
annotation — none dropped. Canon terms per `paper_terminology_policy.md` Amendments 1–6:
**decimation step / layer / round**, **melting curve / freezing threshold**, **exceptional prime
/ defect / defect spectrum**, **Diamantane** (compressor), **Crystalline** (STARK/prover),
**norm rigidity theorem**, **systematic-absence lemma** (orthogonality extinction) vs **selection
rule G3** (Neumann centrosymmetry), **defining set** (never "window"), **condensate/gas** =
structured/residual, **Λ_max** worst-case list size, **reserve** = H_q(ρ)−ρ, **arithmetic
self-averaging**, **C1** (classified sparse defect population, bounded effect). The word "rung"
is retired (Amendment 6) and does not appear.*

*Tag key: **[VERIFIED source]** confirmed against literature; **[VERIFIED, corpus]** re-used from
an in-repo audit; **[THM audited]** in-repo promoted theorem; **[in-session]** fresh computation,
labeled where uncorroborated; **[HEURISTIC]** admissible analogy, no theorem; **[PARTLY METAPHOR]**
physics exact, the Ethereum/economic map is the modeling step.*

---

## Top-12 ranked table (front-loaded)

| # | seed | direction | grounding tag (corrected by judges) | prior art (novelty judge) | actionability |
|---|---|---|---|---|---|
| 1 | D5 | **Sayre's equation for information crystals** — idempotent-support reconstruction orthogonal to Prony/BM | **[in-session, self-verifying]** 0/1 support is exactly idempotent ⟹ exact Sayre relation Ŝ=(1/n)Ŝ∗Ŝ, provable without the corpus; grounding CLEAN | Sayre 1952; Hauptman–Karle; Prony/BM/compressed-sensing 2w floor; turnpike; Fienup | **ACTIONABLE now** (harden convergence rule + baselines) |
| 2 | D8 | **Is EIP-1559's congestion transition first-order?** — spinodal/hysteresis in the fee market | **[VERIFIED source]** exact rule is linear-multiplicative P·(1+(g−g*)/(8g*)); the exp form is the continuous approximation, not "exact" | Leonardos et al. AFT 2021 (stability + chaos already proved); Roughgarden EC 2021 | **ACTIONABLE now** (pre-register hysteresis metric; name g(P)) |
| 3 | D11 | **Fair ordering is centrosymmetric ordering** — a Neumann selection rule for MEV | **[VERIFIED source, exact]** parity vanishing exact; nonzero in 20 of 21 non-centrosymmetric classes (432/O the lone exception); economic map = model | Aequitas (Kelkar 2020); Themis (2023); Budish–Cramton–Shim 2015; CoW batch auctions | **PARTLY** — proves the free half; the load-bearing "fairness = inversion" lemma must come first |
| 4 | D12 | **A Landauer floor for the EVM opcode schedule** — underpriced-irreversibility DoS audit | **[HEURISTIC, corpus-flagged]** literal Landauer joule floor ~20 orders below any gas cost; only relative monotonicity is defensible — "demands a floor" retracted | Perez–Livshits "Broken Metre" NDSS 2020; EIP-150/1884/2929/3529; Buterin–Chen 2019 | **ACTIONABLE** as a de-circularized monotonicity audit |
| 5 | D7 | **The finality front as a Mullins–Sekerka solidification interface** — a single-crystal throughput ceiling | **[VERIFIED source; PARTLY METAPHOR]** M–S/Tiller exact; V↔inclusion, D↔gossip, capillarity↔branch cost are the modeling hypothesis | GHOST (Sompolinsky–Zohar 2013); Gasper 2020; Neu–Tas–Tse ebb-and-flow / three attacks FC 2022 | **HALF** — dispersion relation actionable; the mainnet test is gated on an unbuilt calibration |
| 6 | D2 | **Homometry as the observer's collision object** — is the Patterson-ambiguity locus the defect set? | **[in-session, uncorroborated]** the μ_16 Patterson-uniqueness claim is NOT in the corpus; comparison must be type-matched (p-free locus vs p-fixed collisions) | Patterson; Rosenblatt–Seymour cyclic homometric sets; turnpike/beltway; Fienup | **FEASIBLE only if scoped** to n=16,32 and fixed weight 2w (not "all supports") |
| 7 | D10 | **The rollup polycrystal** — Read–Shockley grain-boundary energy as the price of modularity | **[VERIFIED source; PARTLY METAPHOR]** γ(θ)=E₀θ(A−lnθ) is a LOW-angle law; invalid across the full θ∈[0,1] range; value-concentration map is economic | Drake based rollups 2023; Buterin "Endgame" 2021; Espresso/Astria; Obadia et al. cross-domain MEV 2021 | **UNDERPOWERED** — ~10 boundary pairs can't distinguish the 2-param form; report as illustrative |
| 8 | D4 | **The work-hardening integrity test** — proving-hardness exponent as a single-crystal health check | **[THM audited, but SOUNDNESS not runtime]** norm rigidity is a cheating-cost theorem (R1 ledger), not a prover-compute law; whisker/Taylor metallurgy real | IVC (Valiant 2008); Nova; Plonky3 recursion cost | **CATEGORY ERROR** — measure soundness bits/layer (linear ✓), not wall-clock (decays geometrically) |
| 9 | D6 | **DAS as space-time surface-code decoding** — two thresholds and a churn-corrected security parameter | **[error model corrected]** unavailability is ERASURE (~50% threshold), not Pauli (~10.9%); 2w is a COUNT, code-capacity a RATE — convert before comparing | **FRIDA** (Hall-Andersen–Simkin–Wagner, CRYPTO 2024) + Foundations of DAS (CiC 2025) already own this | **BLOCKED** until the syndrome map is shown to BE a stabilizer/CSS code |
| 10 | D1 | **Zone-refining the decimation flow** — a per-step segregation coefficient | **[STALE]** its OPEN target is already CLOSED as **BROKEN** (`field_staircase.md`); segregation is orthogonal to the real gap (cross-characteristic fold-consistency); exceptional-prime status is p-fixed | STIR (Arnon 2024) / WHIR for per-layer rate re-tuning; BGV modulus switching 2011 | **ILL-TYPED as stated** — salvage as a within-field defect-density question |
| 11 | D9 | **Anderson's theorem as a post-quantum selection rule** — pair-breaking vs gap-protected | **[VERIFIED source physics; classification = heuristic]** pair-breaking suppresses the gap continuously (gapless SC before closure), does not cleanly "halve"; the 2× = Grover coincidence, not a derived identity | Grover discount; QROM soundness (Chiesa–Manohar–Spooner); post-quantum FRI/FS analyses | **NOT ACTIONABLE as a proof** — no Hamiltonian/gap exists to prove; ship the Grover κ→2κ accounting instead |
| 12 | D3 | **Extinction opens the gap** — bounding the piezoelectric channel with gap = 2\|U_G\| | **[CATEGORY ERROR]** gap = 2\|U_G\| is band-structure; the reopened channel is a property tensor (G3/Neumann) — the numeric identity is retracted; "most directly provable" downgraded | nearly-free-electron gap (band theory); Rosenblatt–Seymour / turnpike for D2's magnitude-only observer | **NOT ACTIONABLE as stated** — nothing named is defined on μ_n; salvage as: compute the reappearing odd-frequency character sum |

**Meta (novelty judge).** No direction touches **verkle** — so the note makes no verkle claim
(and verkle is being superseded by binary/Poseidon-STARK commitments in current roadmap thinking,
which aligns with the corpus's STARK posture). Two directions (D5, D6) plus the entire
`ethereum_crystal_spec.md` R5 clause rest on "FRI/STARK-style transparent DAS replacing KZG",
which is **one settled result — FRIDA (CRYPTO 2024)**; citing it once up front closes most of the
DAS-novelty exposure. The honest register throughout is the corpus's own STIR/WHIR self-assessment:
*for the Ethereum-facing directions the analogy classifies existing systems rather than inventing
one*; the genuinely new content lives in the internal-math directions on the μ_n object (D5, D2, D3).

---

## D5 (rank 1) — Sayre's equation for information crystals

**Description.** Diamantane recovers a w-sparse support from 2w complex syndromes via
Prony/Berlekamp–Massey — a linear-algebra route. Direct methods (crystallography) offer an
orthogonal route: for equal resolved atoms ρ²≈ρ gives Sayre's convolution constraint on structure
factors (the tangent-formula basis of the Hauptman–Karle Nobel). A μ_n support is a 0/1 indicator,
hence **exactly** idempotent, so its DFT satisfies the exact Sayre relation Ŝ = (1/n)·Ŝ∗Ŝ. This
is a genuine nonlinear system coupling the syndromes, independent of the Prony/BM route. A Sayre
solver that converges from fewer than 2w seeded syndromes, or degrades gracefully under erasures
where BM fails catastrophically, would be a new light-client/DAS reconstruction primitive.

**Grounding (corrected).** [in-session, self-verifying] The grounding judge confirms this one
checks out with no correction: ρ²=ρ for a 0/1 support is exact, and the cyclic convolution theorem
makes Ŝ = (1/n)·Ŝ∗Ŝ provably true **independent of the corpus** — a few-line fact, not a claim
needing corroboration. Sayre (1952) and direct methods / tangent formula (Hauptman–Karle, Nobel
1985) are correctly attributed; Diamantane = Prony/BM at 2w is corpus-grounded
(`inverter_and_helium.md` L17–20, "the melting curve at 2w is the algebraic Nyquist rate for
sparsity"). *Annotation:* the phrase "verified in-session" has no separate corpus record, but the
relation is trivially re-checkable, so this is not a corroboration gap.

**Prior art (novelty judge).** Sayre 1952; Hauptman–Karle direct methods; the 2w floor is
Prony (1795) → Berlekamp–Massey → compressed sensing (Candès–Tao/Donoho); magnitude-only support
recovery is the turnpike/beltway problem (Skiena–Smith–Lemke) and Fienup phase retrieval —
NP-hard in general, so sub-2w recovery is not a free lunch. *Downgrade:* the speculation that a
Sayre solver "converges from fewer than 2w samples" must **not** be sold as beating the sparsity
Nyquist rate. 2w is information-theoretically tight for a general w-sparse *vector* (w positions +
w values); a 0/1 support fixes the values, halving the unknowns to w positions — a strictly stronger
prior that can legitimately lower the sample requirement. Frame any sub-2w result as "the 0/1 prior
beats the generic-sparse floor," never "beats the Nyquist rate."

**Next step (sharpened).** Run it, with three hardening additions. (1) First re-verify Ŝ=(1/n)Ŝ∗Ŝ
on a random 0/1 μ_n support to machine precision (cheap; closes the uncorroborated-premise gap).
(2) Iterate the fixed point Ŝ ← (1/n)·Ŝ∗Ŝ seeded with a subset of true syndromes plus random phases
on the rest; define convergence operationally — support recovered AND residual below tolerance within
a capped iteration count, everything else classified as stagnation/divergence (Sayre iteration is
known to land in false minima, so "minimum seeds" is only well-defined against a fixed stopping rule),
and take the minimum seed count as the smallest with reproducible convergence over many random-phase
restarts. (3) Benchmark against the Prony/BM baseline (Diamantane at exactly 2w) and a standard
phase-retrieval iteration, so "beats 2w via the 0/1 prior" or "degrades gracefully under erasures"
is a controlled comparison, not one lucky run.

## D8 (rank 2) — Is EIP-1559's congestion transition first-order?

**Description.** Transfer the corpus's first-order "no half-crystal" character from compression to
economics. Treat base fee P as the control field (chemical potential conjugate to gas), block
fullness g as the order parameter, and the multiplicative controller as nonequilibrium relaxation.
Derive the block's isothermal compressibility from the demand curve, locate the saddle-node/spinodal
where the linearized map crosses stability, and predict a hysteresis loop in the (base fee, inclusion
delay) plane across a demand shock — telling you whether the 2× elasticity buffer (limit = 2× target)
is a smooth compressibility or a genuine coexistence gap. Absorbs the "fees as latent heat of
crystallization" seed.

**Grounding (corrected).** [VERIFIED source] The 2× elasticity buffer is correct. *Correction:* the
formula the seed writes, P_{t+1}=P_t·exp((1/8)(g−g*)/g*), is the **continuous-time approximation**,
not the exact protocol rule. The actual EIP-1559 base-fee update is linear-multiplicative,
P_{t+1}=P_t·(1+(g−g*)/(8g*)) with BASE_FEE_MAX_CHANGE_DENOMINATOR=8; the exp form is 1+x≈eˣ, fine
for linearized stability analysis but the label "exact" must attach to the linear-multiplicative form.
This does not affect the spinodal/hysteresis program.

**Prior art (novelty judge).** Largely **Leonardos, Monnot, Reijsbergen, Skoulakis & Piliouras**,
"Dynamical Analysis of the EIP-1559 Ethereum Fee Market" (AFT 2021, arXiv 2102.10567) — which the
seed already cites — has **already** linearized the multiplicative update, given a Lyapunov
global-convergence bound on the 1/8 step, and proved phase transitions/bifurcations and formal
Li–Yorke chaos past the stable range. The stability-boundary result is done. The mechanism-design
backbone (base fee as posted price, the 2× buffer) is **Roughgarden** (EC 2021, arXiv 2012.00854);
see also Diamandis et al. / multidimensional EIP-1559. *Downgrade:* narrow the novelty claim to the
one untested slice — the **first-order / coexistence-gap** characterization and an empirically
measured hysteresis loop — and present it as an *extension of* Leonardos et al., not a fresh
dynamical analysis.

**Next step (sharpened).** Fully actionable now. (1) Linearize the (linear-multiplicative) base-fee
map around its fixed point for an **explicitly stated** parametric elastic demand g(P) (e.g.
constant-elasticity), locate the stability boundary and any saddle-node, and report how the
first-order-vs-smooth verdict moves as elasticity varies — so the conclusion is tied to a named,
varyable assumption rather than smuggled in. (2) **Pre-register** the hysteresis metric (e.g.
non-zero enclosed area in the (base fee, inclusion-delay) plane across a shock, above a bootstrap
null) *before* touching the 2021–2024 base-fee series, then replay across known demand shocks (NFT
mints, airdrops) to avoid post-hoc pattern-finding.

## D11 (rank 3) — Fair ordering is centrosymmetric ordering

**Description.** Extend the corpus's centrosymmetry lemma from killing odd soundness channels to
ordering fairness. Model a block-ordering rule as a response tensor mapping the "stress" of mempool
imbalance to a "polarization" = directional extractable value (MEV). By Neumann's principle every
property tensor is invariant under the ordering rule's symmetry group, and by the exact parity
argument that forbids piezoelectricity in centrosymmetric crystals, any odd-rank MEV response must
vanish for an inversion-symmetric ordering rule: extractable directional MEV requires a
non-centrosymmetric (inversion-breaking) rule; a rule with an inversion center is MEV-free **by
symmetry**, not by economic assumption. Merges the "MEV as piezoelectricity" seed with the fair-
ordering direction.

**Grounding (corrected).** [VERIFIED source, exact] Grounding is clean and unusually precise:
Neumann's principle is correct, the odd-rank sign-flip-under-inversion argument is exactly true, and
the count "nonzero in 20 of 21 non-centrosymmetric classes" is precisely right — the sole
non-centrosymmetric class *without* piezoelectricity is 432/O. The corpus anchor (selection rule G3,
`crystal_lessons_security.md` #4) is real; the MEV-as-polarization identification is honestly the
model. *Annotation:* the theorem it can rigorously deliver is "odd-rank MEV response vanishes under
an inversion-symmetric ordering rule"; the **converse** (inversion-breaking ⟹ extractable MEV) holds
for 20 of 21 classes but has the 432-analogue exception, so any "inversion-breaking implies MEV"
statement must carry that one-class caveat and must not be stated as an iff.

**Prior art (novelty judge).** This is a physics re-encoding of established results. Order-fairness:
**Aequitas** (Kelkar–Zhang–Goldfeder–Juels, "Order-Fairness for Byzantine Consensus", CRYPTO 2020)
and **Themis** (Kelkar et al., CCS 2023) formalize ordering rules that suppress reordering MEV and
prove the **Condorcet-paradox impossibility** that blocks a *perfectly* symmetric rule — exactly the
obstruction the "odd-rank vanishing" must confront. "Symmetry kills ordering MEV" is literally
frequent batch auctions: **Budish–Cramton–Shim** (QJE 2015), deployed as CoW Protocol. Baseline MEV:
Daian et al. "Flash Boys 2.0"; PBS/MEV-Boost. *Downgrade:* sell the Neumann/parity argument as a
compact *reformulation*, and address the Condorcet obstruction head-on rather than presenting
inversion-symmetry as a clean new sufficiency theorem.

**Next step (sharpened).** Reorder the plan — the seed proves the free half (any odd-rank tensor
vanishes under an inversion center: this *is* the G3 selection rule, true but vacuous) and presupposes
the load-bearing half. The genuine **first** lemma: define the response-tensor argument space (what
does σ_jk index — signed order-imbalance per asset?) and **prove** that a specific, named fairness
axiom acts on it as inversion — e.g. show buy/sell replay symmetry sends σ→−σ so a fair rule must be
even in σ. That is a real, checkable claim on a toy sequencing model. Only after that map is
established does "directional MEV vanishes by symmetry" carry information; until then the parity
theorem is decorative.

## D12 (rank 4) — A Landauer floor for the EVM opcode schedule

**Description.** With the EVM as the only interface, every logically irreversible operation — SSTORE
overwrite, memory clobber, SELFDESTRUCT — merges computational histories, while reversible ops (stack
shuffles, discard-free arithmetic) do not. Make the corpus's proof-query Landauer ledger concrete at
the opcode level: define each opcode's worst-case irreversibly-erased bit count ΔH and check the
monotonicity gas(op) ≥ c·ΔH across the schedule. EIP-3529's storage-clearing refund is not a
counterexample — clearing moves the crystal toward its ground state, so the test is monotonicity in
irreversible bits, not an absolute joule value. Any opcode violating the floor is a concrete
underpriced-irreversibility DoS surface.

**Grounding (corrected).** [HEURISTIC, corpus-flagged] Landauer (≥ kT·ln2 per erased bit) and
EIP-3529 are cited correctly, and the corpus already tags the Landauer framing HEURISTIC
(`machine_fluids_and_water.md` L28). *Correction/downgrade:* the literal Landauer floor is ~2.9e−21
J/bit at room temperature — ~20 orders of magnitude below the energy any gas unit represents — so it
is trivially satisfied by any nonzero gas cost and **cannot** "demand a strictly positive gas floor."
Gas encodes node CPU/storage/bandwidth, not thermodynamic erasure. Strike "demands"; the only
defensible content is the relative monotonicity heuristic, and the erased-bit→gas mapping is a
modeling assumption, not a derivation.

**Prior art (novelty judge).** The deliverable is the **mispriced-resource-metering DoS audit**
already performed empirically by **Perez & Livshits, "Broken Metre: Attacking Resource Metering in
EVM" (NDSS 2020, arXiv 1909.07220)**, which shows gas correlates poorly with real CPU/memory/IO and
builds DoS from the gap. The repricing history operationalizes the same story: EIP-150 (2016 IO-DoS
repricing), EIP-1884, EIP-2929 (Berlin), EIP-3529. The principled frame is Buterin & Chen,
"Blockchain Resource Pricing" (2019); see also multidimensional-gas work. *Downgrade:* position the
Landauer bit-floor as one theoretical lower-bound heuristic feeding an existing audit methodology,
not a new discovery of underpricing.

**Next step (sharpened).** Reframe as a monotonicity audit and de-circularize. (1) Give each opcode a
precise, defended worst-case irreversibly-erased-bit count (SSTORE overwrite up to 256 bits;
MSTORE/memory clobber; SELFDESTRUCT; EIP-3529 clears move toward ground state, so the test is
monotonicity in irreversible bits). (2) Do **not** fit a rate c to all data and then flag against the
same fit (that is circular outlier-detection with a free knob); take c as the **minimum** observed
gas-per-erased-bit over a clean reference subset (or a pre-registered value), and flag every opcode
whose gas falls below c·(erased bits) as a candidate underpriced-irreversibility DoS surface. Drop the
joule-floor language; the deliverable is the monotonicity table.

## D7 (rank 5) — The finality front as a Mullins–Sekerka solidification interface

**Description.** Model the finalization frontier as a solid–liquid interface advancing at velocity V
(block/data-inclusion rate) into a melt of unfinalized blocks. Identify reorg pressure with rejected
solute, gossip/attestation propagation with solute diffusivity D, and the economic cost of a competing
branch with capillarity (surface tension). The constitutional-supercooling / Mullins–Sekerka criterion
then says the front stays planar (one canonical chain = single crystal) iff G/V exceeds a critical
ratio; above it the front goes dendritic = persistent forking. This yields a computable maximum-
throughput ceiling V_max for single-crystal growth and reframes "no grain boundaries" as a
morphological-stability condition. Absorbs the pure-metaphor "consensus as growth front" seed by
giving it a quantitative law.

**Grounding (corrected).** [VERIFIED source; PARTLY METAPHOR] No physics error: Mullins–Sekerka
(1964) morphological stability and the Tiller constitutional-supercooling criterion G/V ≥ ΔT₀/D are
correctly stated, and the parameter identifications (reorg pressure↔solute, gossip/attestation↔D,
branch cost↔capillarity) are explicitly and correctly flagged as the modeling hypothesis. The corpus
anchor (sharp phase boundary / no half-crystal, `crystal_lessons_optimality.md` #2) is real.
*Annotation:* the only load-bearing risk is empirical — present V_max as a predicted ceiling to be
validated, not an established bound.

**Prior art (novelty judge).** The core mechanism — higher inclusion velocity into fixed propagation
drives the front from planar (single chain) to dendritic (forking), yielding a throughput ceiling —
is the classical throughput-vs-forking-under-latency tradeoff from **Sompolinsky–Zohar GHOST (2013)**
and Decker–Wattenhofer propagation analysis, and in PoS the fork-choice/reorg-safety analyses:
**Gasper** (Buterin et al. 2020), **Neu–Tas–Tse** ebb-and-flow / "Three Attacks on PoS Ethereum"
(FC 2022), and reorg-resilience work (Goldfish; proposer boost; single-slot finality). "No grain
boundaries = one canonical chain" is the availability–finality / reorg-safety boundary already
characterized as a function of block time vs attestation-propagation delay. *Downgrade:* frame
Mullins–Sekerka as a morphological *restatement* whose value is only realized if its predicted marginal
wavelength matches the already-measured reorg-depth-vs-block-time boundary.

**Next step (sharpened).** Deliver the actionable half, scope the other. **Actionable now:** write the
linear-stability dispersion relation ω(λ; V, D, G, capillarity) for a perturbed finality front, solve
ω=0 for the marginal wavelength, and extract the dimensionless stability group (the G/V ≥ ΔT₀/D
analogue) — a clean, self-contained result. **Do not** run the mainnet prediction: the parameter
identifications are asserted, not derived, and there is no unit-consistent rule to convert block time
or propagation delay into a diffusivity D or a surface tension. Instead state precisely which
measurable quantity would have to map to each of V, D, G, and surface tension, with units, and flag
that deriving that calibration (rather than asserting it) is an open modeling problem — the empirical
boundary test is gated on it.

## D2 (rank 6) — Homometry as the observer's collision object

**Description.** The corpus's collisions live at full-syndrome resolution (amplitude and phase in the
code coset). The Patterson autocorrelation keeps only magnitudes (the difference multiset in the
cyclic group), inducing an equivalence strictly coarser than the syndrome coset — the view of a light
client or MEV observer reading squared commitments / aggregate order flow, not phased state.
Homometric structures are distinct supports with identical Patterson (the turnpike/beltway problem).
Since a generic 2-power support was checked unique up to translation+inversion, homometric mates are
exceptional — so the computable question is whether the homometric locus coincides with the collision
set, giving the resultant discriminator a second, independent crystallographic characterization.

**Grounding (corrected).** [in-session, uncorroborated] The crystallography is real (Patterson keeps
the difference multiset; homometric = distinct supports with identical Patterson; turnpike;
Rosenblatt–Seymour cyclic homometric sets), and the Patterson equivalence is correctly noted as
strictly coarser than the syndrome coset. **Two gaps.** (1) The "verified in-session" claim that a
generic μ_16 support has a single Patterson class up to translation+inversion is **not recorded in the
corpus** — the only "Patterson" in the notes is Heath-Brown–Patterson (Kummer sums), unrelated to the
crystallographic Patterson function; mark it provisional or record the computation. (2) *Type
correction:* the homometric locus (supports over ℤ/n with a homometric mate) is combinatorial and
**p-independent** at fixed n; the exceptional-prime defect set is **p-dependent** (the discriminator
N=Res(Φ_n,f_D)=2^a·p^{⌈w/2⌉} explicitly involves p). Asking whether a p-free set "coincides" with a
p-indexed set is ill-posed. Homometry cannot, by itself, characterize which *primes* are exceptional.

**Prior art (novelty judge).** Turnpike/beltway reconstruction (Skiena–Smith–Lemke), Patterson,
Rosenblatt–Seymour cyclic homometric sets, Fienup phase retrieval. Low reinvention risk against the
Ethereum literature — but the "light-client/MEV observer reads magnitudes" hook, if kept, must be
cited as **phase retrieval / turnpike** (per D5's fix), and collides with the order-fairness prior art
(D11) if it implies a new light-client model. *Downgrade:* keep D2 as an internal result with no
novelty claim against Ethereum research.

**Next step (sharpened).** Constrain to what computes. The seed's "enumerate, for n=2^v up to v=8, all
supports…" is 2²⁵⁶ subsets at v=8 — infeasible; and "tabulate against the discriminator value"
repeats the type error (the discriminator is per-f_D, not a per-configuration scalar). Restrict to
**n=16 and n=32** (n=32 is exactly where collision classes and the discriminator are defined, at w=4)
and **fix support weight to 2w, block-free** — then homometric-mate enumeration is a finite loop
directly comparable to the block-free census already built (`experiments/adversarial_value.py`
memmaps). Replace "the discriminator value" with the correct object — the colliding-fibre classes —
and pose the decidable question: do the weight-2w homometric mates on μ_32 coincide with the
block-free colliding configurations at the exceptional primes (p fixed)?

## D10 (rank 7) — The rollup polycrystal

**Description.** The thought experiment demands one crystal with no grain boundaries; the rollup
roadmap is the opposite — a polycrystal where each L2 is a grain and bridges are grain boundaries
carrying excess free energy (bridge TVL risk, fragmented liquidity, cross-domain MEV), empirically
where the largest exploits concentrate. Read–Shockley low-angle boundary energy γ(θ)=E₀θ(A−lnθ)
predicts how boundary attack-surface/cost scales with rollup misorientation θ. The single-crystal
endgame — based rollups, shared sequencing, one EVM facet — is literally θ→0, γ→0. Realizes the "no
grain boundaries" clause with a real-data regression test; merges the epitaxial-layers/bridges seed
with the grain-boundary-security directions.

**Grounding (corrected).** [VERIFIED source; PARTLY METAPHOR] γ(θ)=E₀θ(A−lnθ) is correct, θ→0⟹γ→0 is
right, and the value-concentration map is honestly flagged. *Physics caveat:* Read–Shockley is a
**LOW-angle** law (θ ≲ 15°, dislocation-array regime); it is invalid for high-angle boundaries, where
energy saturates. The proposed regressor θ = 1 − shared-bytecode fraction ranges over [0,1], deep into
the high-angle regime where the formula does not hold. *Annotation:* restrict to low misorientation
(near-identical rollups, θ small) or switch to a saturating high-angle model for large θ — and note
that the clean θ→0⟹γ→0 endgame (based rollups, shared sequencing) is exactly the regime where
Read–Shockley is valid, so the low-angle restriction strengthens the "price of modularity" story.

**Prior art (novelty judge).** The substantive claims are standard modular-Ethereum results: **based
rollups** (Justin Drake, ethresear.ch 2023); the **single-crystal endgame** (Buterin, "Endgame",
2021); **shared sequencing** (Espresso/Astria); cross-domain/bridge MEV and its centralization
externalities (**Obadia et al.**, "Unity is Strength", 2021); bridge-exploit concentration and
liquidity fragmentation are documented L2 economics. The Read–Shockley functional form is the only new
element. *Downgrade:* present Read–Shockley only as a candidate empirical scaling to *test*, explicitly
PARTLY METAPHOR, not as the source of the "bridges are the attack surface" insight.

**Next step (sharpened).** The regression runs but is not falsifiable as designed: fitting a 2-parameter
γ(θ)=E₀θ(A−lnθ) to ~10 pairwise boundaries — a monotone-with-upturn family fits essentially any
increasing noisy data, and nothing derives *this* form over a plain power law, so a "good fit" proves
nothing. Pin definitions first: **one** operational θ (commit to "1 − shared-bytecode fraction" OR
gas-schedule cosine distance, not "or") and **one** definition of boundary attack surface (bridge
TVL-at-risk, or realized exploit loss). Then test only what sparse data supports: the directional
prediction (attack surface increases monotonically with θ) and the qualitative low-angle signature (an
upturn as θ→0 from the −θlnθ term). State explicitly that distinguishing Read–Shockley from a generic
monotone alternative needs far more boundary pairs than exist — report the functional-form regression
as illustrative, not confirmatory.

## D4 (rank 8) — The work-hardening integrity test

**Description.** A dislocation-free single crystal (a whisker) does not work-harden — it deforms at
near-constant low stress, unlike a real crystal where Taylor flow stress ~√ρ rises with dislocation
density. Norm rigidity says each decimation step pays a full, fixed log p. This makes a
hardness-vs-depth exponent a candidate integrity test for the single-crystal premise: the whisker
(linear) signature vs the Taylor (√ρ) signature, deployable as a standing prover health monitor.

**Grounding (corrected).** [THM audited, but SOUNDNESS not runtime] The metallurgy is correct (Taylor
τ~√ρ; dislocation-free whiskers deform at near-theoretical strength with no work-hardening), and norm
rigidity does give a per-step cost of a full log p, hence linear-in-depth. **Category mismatch:** norm
rigidity is a **soundness/cheating-cost** theorem — `crystal_lessons_security.md` #1 ("any deviation
pays a full log p at every decimation step"), on the R1 soundness ledger — it bounds the *adversary's*
deviation cost, not honest prover/verifier compute. The seed's next step instruments honest per-layer
compute, which in a decimation tower **decays geometrically** (each layer is half the domain), so it
would *not* track the linear prediction. *Downgrade:* the "linear vs √ρ" dichotomy applies only to the
soundness observable; the √ρ alternative has no corpus basis, so this is a consistency check, not a
falsifiable two-hypothesis test. Also "committed-history depth" is not a prover knob — in
`rust/crystalline/src/fri.rs` the number of layers is log₂(n), fixed by domain size.

**Prior art (novelty judge).** The "linear-in-depth as the success condition" expectation is the
defining efficiency target of **incrementally verifiable computation** (Valiant 2008) and modern
folding/recursion (Nova; Plonky2/3 recursive STARKs), where O(1)-per-step amortized cost is the whole
point and super-linear blowup signals broken recursion. *Downgrade:* present the norm-rigidity "full
log p per step" result as a *proof* that Crystalline meets that known target, and the health-monitor as
an instrumentation idea, not a new scaling law.

**Next step (sharpened).** Separate two honest, non-metaphorical measurements. (a) **Soundness
accounting:** confirm from the norm-rigidity ledger that soundness bits per layer is the constant log p
— a consistency check on the accounting, not an exponent fit. (b) **Runtime:** report per-layer
prover/verifier wall-clock in `rust/crystalline` as a function of domain size, descriptively (FRI
per-layer cost halves with the domain — a known engineering fact). Drop the "linear vs √ρ" framing;
neither measurement is predicted by any crystal-plasticity law, and there is no "committed-history
depth" axis to sweep in this single-codeword prover.

## D6 (rank 9) — DAS as space-time surface-code decoding

**Description.** The melting curve (lossless above 2w, fails below) is structurally the QEC threshold
theorem, and Diamantane already is a syndrome decoder. Real DAS is not one-shot — continuous
high-churn sampling (R5). QEC handles exactly this with **space-time decoding**: repeated stabilizer
rounds yield a 2+1D syndrome history where genuine data errors must be told from measurement errors.
Map sampler-queries-over-time to the syndrome history, genuine unavailability to data errors, sampler
churn/offline to measurement errors — separating two thresholds the corpus conflates (perfect-
measurement code-capacity vs the lower phenomenological threshold under sampler noise) and turning the
DAS security parameter from a static rate into a churn-corrected operational one.

**Grounding (corrected).** The cited QEC numbers are real (surface-code code-capacity ~10.9% =
Nishimori point; phenomenological ~3% with measurement errors; 2+1D decoding). **Two mapping
corrections.** (1) DAS unavailability is an **erasure** — the sampler knows *which* sample is missing
— not a Pauli/data error; erasure and depolarizing thresholds differ ~5×: the surface code tolerates
~50% erasures (bond-percolation limit) vs ~10.9% depolarizing. Use the **erasure** threshold; reserve
the ~10.9%/~3% split for sampler **measurement** noise (churn/offline), which genuinely is unlocated.
(2) The melting curve "at 2w" is a **sample-count** threshold (`inverter_and_helium.md`: "the algebraic
Nyquist rate for sparsity", need ≥2w syndromes), whereas code-capacity is an **error-rate** — convert
2w to an erasure fraction (n−2w)/n before comparing; do not equate a count with a percentage.

**Prior art (novelty judge).** "Diamantane-as-DAS" is the exact thesis of **FRIDA: Data Availability
Sampling from FRI** (Hall-Andersen–Simkin–Wagner, CRYPTO 2024, eprint 2024/248), which proves any IOPP
meeting a consistency criterion becomes a trustless transparent DAS scheme and shows FRI qualifies —
"FRI-based transparent DAS beating KZG" is a settled 2024 result. The two-threshold framing is the same
authors' "Foundations of Data Availability Sampling" (IACR CiC 2025). See also Al-Bassam–Sonnino–Buterin
(2018), 2D-RS Danksharding/PeerDAS, ZODA. *Downgrade:* frame Diamantane as an *instance* of the FRIDA
erasure-code-commitment paradigm, and present the surface-code space-time map strictly as an analogy for
the already-known code-capacity-vs-phenomenological gap, not a new security parameter.

**Next step (sharpened).** Split into buildable steps; the seed's "check whether the melting curve at
2w equals the code-capacity threshold" compares a count to a rate and presumes a stabilizer code that
is never constructed. **Step 1 (lemma, first):** exhibit whether Diamantane's syndrome map is a linear
code with an explicit parity-check matrix over F_p and, if so, whether it is CSS/stabilizer — a finite
algebra check, not a simulation. **Step 2 (matched model):** define the DAS erasure channel properly
(each honest sample reveals one syndrome coordinate; unavailability = erasure), Monte-Carlo the
reconstruction-success curve vs erasure fraction to get an erasure threshold as a rate, and compare
rate to rate — does the 2w-of-n boundary, expressed as (n−2w)/n, sit at the erasure threshold? Only
after a 2D code capacity exists does the 2+1D measurement-error (churn) extension become a second
experiment.

## D1 (rank 10) — Zone-refining the decimation flow

**Description.** Treat each decimation step μ_n→μ_{n/2} as one zone-refining pass and the exceptional
collisions / defect configurations as the impurity. Define a segregation coefficient k = (defect
density among survivors after the fold)/(before). A systematic k<1 would upgrade the corpus's static
"sparse classified defect population" (C1) into a dynamical purification law along the flow: deep layers
provably carry fewer defects.

**Grounding (corrected).** [STALE] Individual citations are real (norm rigidity [THM];
`crystal_lessons_optimality.md` #6 does call each decimation step an exact renormalization step; the
family {1217,1249,2113,2273,2657} is real, 5/5 monoprime-VERIFIED). **But the target is closed.** The
seed cites the modulus-switch field-staircase as "[OPEN, promising]" from
`SESSION_2026-07-22_dialogue_captures.md` §3, whereas the dedicated follow-up `field_staircase.md`
(2026-07-22) has already **RESOLVED it as BROKEN**: modulus switching specifically fails for reasons
unrelated to defects — syndromes are exact algebraic identities with no noise budget to absorb rounding,
and roots of unity in F_p vs F_p' are unrelated integers; the whole staircase is net-negative, and the
only residual gap is a **cross-characteristic fold-consistency lemma** which G4 says cannot be algebraic.
A defect-segregation coefficient is orthogonal to whether roots of unity map across characteristics, so
it **cannot** "underwrite the missing staircase soundness proof." *Two further corrections:* (a) the
decimation flow μ_n→μ_{n/2} is internal to one field (the G4 norm map), whereas modulus-switch is the
cross-field step — a within-field purity bound cannot underwrite a cross-field crossing; (b) exceptional-
prime status is a **fixed property of the prime p** (constant down a single-field tower), so "deep layers
provably carry fewer defects" misreads the taxonomy — what shrinks with depth is the archimedean ceiling
p_max=(2n_r)^{n_r/(2w_r)}, already quantified, not a new zone-refining law.

**Prior art (novelty judge).** The *architectural* framing (deep layers over-provisioned, shrink log₂p
with depth) is owned by **STIR** ("Shift To Improve Rate", Arnon–Chiesa–Fenzi–Yogev 2024) and WHIR for
per-layer rate re-tuning down the tower, and by **BGV modulus switching** (Brakerski–Gentry–Vaikuntanathan
2011) for shedding over-provisioned bits mid-computation — both already referenced in the corpus. Only
the segregation-coefficient purification device is a new internal-math idea.

**Next step (sharpened).** The seed's "compute the discriminator value for the five primes at consecutive
decimation depths" is ill-typed twice: the discriminator N=Res(Φ_n,f_D) attaches to a difference f_D, not
to a prime (exceptionality is a boolean), and decimation halves the domain, so the exceptional set changes
with n — "the five primes at consecutive depths" conflates folding the domain with indexing a fixed prime.
**Recast** using existing machinery: fix ONE prime with a populated collision set (p=1249: 608 colliding
size-2 fibres at m=8, `experiments/adversarial_value.py`), define the defect population as the colliding
block-free configurations f_D on μ_32, apply the actual decimation/aliasing map μ_32→μ_16 (folding is
aliasing; fibres are alias classes) to those configurations, and measure k = (colliding survivors on
μ_16)/(colliding on μ_32); repeat μ_16→μ_8. A systematic k<1 is the first real, **within-field** evidence
of zone-refining — a re-description of the known ceiling shrinkage, explicitly not the cross-field crossing.

## D9 (rank 11) — Anderson's theorem as a post-quantum selection rule

**Description.** The corpus's PQ posture is a bulk/surface split (hash shell takes the Grover discount,
κ=2×; the arithmetic core is a quantum-immune counting fact) but gives no principle for which
perturbations land where. The soundness margin is an energy gap; Anderson's theorem says an s-wave gap
is robust to nonmagnetic, time-reversal-preserving disorder, while magnetic (Abrikosov–Gorkov)
perturbations suppress it. The proposal: Grover on the hash shell is a pair-breaking perturbation; the
arithmetic core is Anderson-protected because no quantum operator couples to a counting fact.

**Grounding (corrected).** [VERIFIED source physics; classification = heuristic] Physics facts correct
(BCS excitations cost ≥ 2Δ; Anderson's theorem; Abrikosov–Gorkov pair-breaking), corpus anchors real
(R2 sets κ=2×; bulk/surface #6). **Two overstatements downgraded.** (1) Pair-breaking does not cleanly
**halve** the gap — it suppresses it continuously to zero at a critical scattering rate, passing through
a gapless-superconductivity regime; the "2×" match to Grover's exponent-halving is a numerical
coincidence, not a physical correspondence. (2) The claim to a "provable classification criterion" and
to "prove the arithmetic core is Anderson-protected" is downgraded to "a symmetry-flavored heuristic for
PQ budgeting": Anderson's theorem is a specific BCS-gap statement, and "no quantum operator couples to a
counting fact" is an analogy, not a physics-derived proof. The core's quantum-immunity already rests on
its being an information-theoretic counting fact (`pq_security_lens.md`, `inverter_and_helium.md`), which
needs no Anderson analogy to stand.

**Prior art (novelty judge).** The classification it seeks — which perturbations halve the soundness gap
vs which are protected — is the settled content of hash-based-proof quantum security: the Grover
square-root discount and QROM soundness of FRI/Fiat–Shamir (Chiesa–Manohar–Spooner, "Succinct Arguments
in the QROM"; post-quantum STARK analyses). Anderson adds vocabulary, not a new classification result.

**Next step (sharpened).** Not actionable as a proof — the corpus has no Hamiltonian, no energy gap in
the QM sense, and no quantum operator on the syndrome map, so "derive the time-reversal condition" has
no object. State the existing argument precisely instead: the 2w-syndrome lower bound bounds the number
of distinct fibres (distinct-support injectivity above the melting curve), and no oracle — classical or
quantum — can manufacture fibres that do not exist, so quantum-immunity of the arithmetic core is already
unconditional. The one genuinely new and provable sub-question is standard: verify that Grover's quadratic
speedup on the hash shell yields exactly the κ→2κ factor R2 already prescribes — a Grover query-count
accounting, unrelated to Anderson's theorem. Ship that; retire the Anderson proof framing to a mnemonic.

## D3 (rank 12) — Extinction opens the gap

**Description.** The systematic-absence lemma (centrosymmetry annihilates odd cross-response by
orthogonality) is a crystallographic extinction rule. Nearly-free-electron band theory adds that the
band gap at a zone boundary equals 2|U_G|, the magnitude of the G-th Fourier component; when a
structure-factor extinction forces U_G=0 the gap closes and a channel reappears. The seed proposed to
bound the corpus's open non-centrosymmetric (cube-triple) piezoelectric channel by predicting the
reappearing odd cross-response equals the previously-extinguished Fourier component.

**Grounding (corrected).** [CATEGORY ERROR] The physics facts are individually correct (NFE gap = 2|U_G|;
gap closes when a structure-factor extinction sets U_G=0). **The splice is the error.** The channel being
reopened is the odd cross-response killed by centrosymmetry — a **piezoelectric/property-tensor** effect
governed by Neumann's principle (selection rule **G3**, exact). The gap = 2|U_G| formula is about the
**electronic band spectrum** — a different observable. No theorem equates a piezoelectric coefficient (or
any odd-rank response tensor) to the NFE gap; they vanish for the same symmetry reason (inversion) but
their **magnitudes are unrelated**. So "the reappearing odd cross-response equals the extinguished Fourier
component" has no physical basis — retract the numeric identity. *Two secondary fixes:* (i) the
centrosymmetry-kills-odd-response fact is the **selection rule G3**, not the "systematic-absence lemma"
(which in the corpus, Amendment 4, denotes the orthogonality vanishing of full-coset power sums — a
different lemma); (ii) "reserve = H_q(ρ)−ρ" is the list-decoding capacity gap (Crites–Stewart), unrelated
to a soundness cross-response channel — drop it here as a non-sequitur. "Most directly provable" is
downgraded to "a bounding problem, mechanism unspecified."

**Prior art (novelty judge).** The nearly-free-electron gap 2|U_G| is textbook band theory; the
magnitude-only observer hook (shared with D2) is phase retrieval / turnpike (Rosenblatt–Seymour, Fienup)
— cite it there, not as a new light-client model. Low Ethereum-reinvention risk as internal math; the
thin Ethereum framing should be dropped.

**Next step (sharpened).** Not actionable as stated — nothing named (band structure, zone boundary, U_G)
is defined on the μ_n object, so "test whether it equals 2|U_G|" has nothing to compare. The actionable
first lemma is prior to it: generalize the exact resultant machinery (`res_cyclo` in
`experiments/adversarial_mining.py`, currently Φ over 2-power cyclotomics) to the mixed-radix
decimation-by-3 (cube-triple, G1) fold, and **compute** the odd-frequency character sum that centrosymmetry
(G3, −1∈μ_n) forces to exactly zero in the 2-power case; measure its actual magnitude for the
non-centrosymmetric fold. That produces, for the first time, a *defined* "reappearing channel" number.
Only once that magnitude exists can any hypothesized bound be posed — and it should be tested against a
corpus quantity, not an undefined U_G.

---

## The single-crystal doctrine

The frame that organizes all twelve directions is a single premise: **treat Ethereum as one crystal —
one canonical chain, no grain boundaries, the EVM as the only lattice interface — and read its protocol
objects as condensed-matter objects.** Under that reading the transfers sort into two honest registers.
The **Ethereum-facing** directions (fee markets D8, MEV fair-ordering D11, DAS D6/D5-as-primitive,
finality D7, rollups D10, opcode pricing D12, PQ posture D9) mostly *classify existing systems rather
than invent them* — the corpus's own STIR/WHIR self-assessment applied outward: Mullins–Sekerka restates
GHOST-under-latency, Neumann-parity restates batch auctions and the Condorcet obstruction, the DAS story
is FRIDA, the Landauer audit is Broken Metre, the rollup polycrystal is modular-Ethereum discourse, and
the fee-market spinodal extends Leonardos et al. Their value is a compact physical *vocabulary* and, where
a dimensionless group or a symmetry theorem survives judging, a sharper *statement* of a known boundary —
never a new security claim. The genuinely novel content lives in the **internal-math** directions on the
μ_n object itself — Sayre's idempotent-support reconstruction (D5, self-verifying and orthogonal to
Prony/BM), the homometry/collision coincidence question (D2), and the reappearing-channel computation for
non-centrosymmetric folds (D3) — where the crystal is not a metaphor for Ethereum but the actual algebraic
object the corpus already owns. The doctrine's discipline is the corpus's anti-drift rule: a single-crystal
claim is admissible only when it cites a numbered theorem or C1, and the crystallographic vocabulary
(defect, melting curve, extinction, condensate/gas, self-averaging) is imported standard terminology, not
a second coinage. One crystal, no grain boundaries, one interface — and every transfer either lands on a
theorem or is flagged as the analogy it is.
