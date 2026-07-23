# C1 as replica-overlap self-averaging: the structural connection between the arithmetic and spin-glass corpora

*2026-07-23, synthesis agent. Charge: bank ONLY what survived adversarial verification of the three
load-bearing connection-claims between C1 (arithmetic self-averaging of the worst-case list size) and
the spin-glass / replica corpus. Every claim was independently graded; all three came back DOWNGRADED
from their asserted "tight identity" framing. This note keeps the surviving kernels, correctly qualified,
and fences the overclaims. Reconciled against: `our_hamiltonian.md`, `johnson_landauer_residual_entropy.md`,
`self_averaging_gate_after_two_tracks.md`, `magnetism_and_information.md`,
`natural_crystal_self_averaging_conjecture.md`, `exponent_race.md`, `condensate_rigidity.md`,
`nonlocalisation_theorem.md`, `sos_status_narrowed.md`, `sos6_sdp_levels12_vacuous.md`,
`layer2_what_we_know.md`. Every line tagged. Retractions first-class. No existing note modified; no Lean touched.*

Notation: `G(z) = #{M ⊆ μ_n, |M|=m : (Σx,Σx²)=z}`; `Λ_max = max_z G(z)`; `δ = 1_M − 1_M'` a collision;
`H(δ) = Σ_{j≤w} |S_j(δ)|²` the difference Hamiltonian (circulant, syndrome-blind); `H_z(M) = |S(M)−z|²`
the pinning Hamiltonian; `q = |M ∩ M'|` the overlap magnitude; `P(q)` the overlap-shape distribution.
C1 = "for a fixed adversarial disorder (one prime `p`, one generator `f₂`) the worst-case `Λ_max` equals
the annealed value up to a classified sparse bounded exceptional family."

---

## 0. VERDICT BOX — read first

> **NET: the connection is a SHARP ANALOGY with a TIGHT algebraic kernel, not an identity. C1 stays
> `[OPEN]`. Nothing here proves C1 and nothing here claims C1 is unprovable.** All three connection-claims
> were graded DOWNGRADED: each has a genuine tight sub-identity wrapped in an overclaiming
> "tightly / same fact / predicts" shell. The blanket qualifiers "tightly (not by analogy)", "the SAME
> fact", and "the connection PREDICTS" are `[RETRACTION]`. What survives is (i) a lossless quadratic-form
> re-encoding `[DERIV]`, (ii) one genuinely sharp order-parameter analogy `[ANALOGY, sharp]`, and (iii) a
> method-class boundary that is `[DERIV]` on the arithmetic side and matches a `[PHYSICS, cited]` shape.
> The two-Johnsons guard and the no-literal-heat guard carry over unchanged.

---

## 1. The six faces of Λ_max (one line)

`[DERIV]` / `[ANALOGY, sharp]` (banked in prior notes; restated for anchor)
`Λ_max = max_z G(z)` = worst-case list size = ground-state degeneracy of the circulant Hamiltonian
`H(δ)` = min-entropy `H_∞` = security bits = residual entropy `S₀ = k_B ln Λ_max` — an identity chain
`[DERIV]` (our_hamiltonian.md, johnson_landauer_residual_entropy.md), with `S₀` the entropy face carrying
the no-literal-heat guard (§4).

---

## 2. Collision = replica overlap — the tight version

**What is TIGHT `[DERIV, VERIFIED]`:**
- A syndrome collision is exactly a zero-energy configuration of the *difference* Hamiltonian
  `H(δ) = Σ_{j≤w}|S_j(δ)|²`: a same-fibre pair `M,M' ∈ G(z)` forces `δ = 1_M − 1_M'` to be such a
  ground state. This is a lossless algebraic re-encoding (Sourlas 1989: decoding = spin-Hamiltonian
  ground state), verified in `our_hamiltonian.md`. `[DERIV, VERIFIED]`
- In the fixed-weight `|M|=|M'|=m` sector the overlap magnitude `q = |M∩M'| = m − ½·wt(δ)` is a
  deterministic function of `δ`, and equals the inner product `⟨1_M, 1_M'⟩` — a legitimate "overlap".
  `[DERIV]`
- `G(z)` is exactly the zero-energy ground-state manifold of the *pinning* Hamiltonian `H_z(M)=|S(M)−z|²`
  (one source term per `z`, a fixed-magnetization sector). `[DERIV]`
- The norm/height/rigidity machinery really does act on exactly these `δ`'s: in-phase (large `p`)
  rigidity pins the structured collisions to the coset-exchange condensate (no gas) at a FIXED prime.
  `[THM]` (fixed-`p` structure only)

**The exact qualification — fibre-SIZE self-averaging vs P(q)-SHAPE self-averaging:**
`Λ_max` is a fibre-SIZE / extremal-count functional; `P(q)` is the overlap-SHAPE distribution. These are
DIFFERENT functionals. The corpus's own grading tags `Λ_max ↔ P(q)` as `[HEURISTIC]` (explicitly
downgraded from `[THM]`, non-load-bearing: self_averaging_gate_after_two_tracks.md §Layer-2) and
`[ANALOGY, aligns]` (johnson_landauer). So:

> "C1 = the overlap distribution P(q) self-averages over the arithmetic disorder": `[HEURISTIC]`, NOT a
> tight identity. C1 is literally about `Λ_max` (fibre size / max-over-z), and remains `[OPEN]`.

**Why the "tightly (not by analogy)" framing FAILS `[RETRACTION]`:**
- `H(δ)` is syndrome-BLIND (a function of `δ` alone), so its ground-state manifold is same-syndrome pairs
  pooled over ALL `z`, not a fixed-`z` fibre; a single `δ` fixes only `M△M`, leaving the common core
  `M∩M'` free. So `H`'s ground states are NOT in bijection with same-fibre pairs, and "at a fixed z"
  secretly swaps in the different Hamiltonian `H_z`. The claim pairs two DISTINCT Hamiltonians.
- The words "replica / P(q) / overlap distribution" carry specific spin-glass meaning (two Gibbs-measure
  samples of ONE disordered Hamiltonian; `P(q)` as Parisi order parameter). Our setting has no
  temperature and no Gibbs weight (magnetism_and_information.md §4.5 fences exactly this).
- "self-averages over the disorder" mislocates C1: C1's teeth are the max-over-`z` profile for a SINGLE
  fixed prime (mean→max, the ~`log p` union-bound wall, exponent_race.md), which is orthogonal to
  cross-prime concentration. The P(q)-self-averaging phrasing names the easy (concentration) axis.
- The condensate = `Λ_max` identity is WITHDRAWN at `A ≳ 1` (condensate_rigidity.md header:
  argmax ≠ 0 in 7/15 rows; `Λ_max > X_00` at (24,4),(36,4)), so a deterministic condensate does not even
  control `max_z`, let alone imply self-averaging.

**Tags for this claim:** collision = zero-energy state of `H(δ)`, and `q = m − ½wt(δ)`:
`[DERIV, VERIFIED]`. `G(z)` = ground-state manifold of `H_z`: `[DERIV]`. "Two list elements = two
replicas; `|M∩M'|` = the overlap": `[ANALOGY, sharp]` (needs a stipulated flat measure and two distinct
Hamiltonians; no Gibbs/temperature). "Norm/height/rigidity IS spin-glass overlap analysis": `[ANALOGY,
sharp]` framing resting on the `[DERIV]` that the machinery does act on the `δ`'s. "Crystal not glass":
`[ANALOGY, sharp]`. The blanket "tightly (not by analogy)" over the whole sentence: `[RETRACTION]`.

*Citations (corpus-cited at source, not re-verified this session):* Sourlas 1989 (Nature 339, 693);
Pastur–Shcherbina 1991 (J. Stat. Phys. 62, 1 — free energy self-averages, P(q) does NOT); MPV 1987
(P(q) as Parisi order parameter); de Almeida–Thouless 1978 (J. Phys. A 11, 983 — RS↔RSB boundary).

---

## 3. C1's hardness has the SHAPE of an RSB-detection problem

**The one genuinely sharp leg `[ANALOGY, sharp]`:** "free energy self-averages, the order parameter
`P(q)` does not" is a theorem of the field (Guerra–Toninelli 2002 and Pastur–Shcherbina 1991 for the
self-averaging free energy; MPSTV 1984 + Pastur–Shcherbina 1991 for the non-self-averaging of `P(q)`).
Our `Λ_max = max_z G` is genuinely an EXTREMAL / order-parameter functional, not a free-energy
functional, so it inherits exactly the observable physics identifies as non-self-averaging. `[ANALOGY, sharp]`

**Two honest rhymes `[ANALOGY]` (NOT identities):**
- "per-pair fails → 2-replica insufficient": exponent_race's per-pair object is a first-moment
  height/counting economy over `2^Θ(n)` codeword-difference pairs; the correspondence to a 2-replica
  overlap is a shape-match, not the same computation (a replica Hessian). `[ANALOGY]`
- "needs Ω(n) moments → needs the full k-replica hierarchy": bounded moments = annealed/RS,
  unboundedly-many-needed = quenched/extremal is the right SHAPE, but `Ω(n)` (a large-deviation / tail
  count scaling with system size) is not literally the Parisi RSB-step count (an `n→0`, `R→∞`
  hierarchy). `[ANALOGY]`

**What survives, precisely:** the GENERIC concentration / second-moment / per-pair-first-moment toolkit
controls only the mean (annealed) value of the list-size profile and cannot reach the worst-case `max_z G`;
recovering `max_z` costs a `≥ log p` union bound over `~p²` syndrome fibres — the one factor `log n` of
exponent_race §2. `[DERIV]` This has the same SHAPE as the physics fact that these same tools reach only
the annealed/RS bound and that the non-self-averaging signature lives in the order parameter, not the
free energy. `[ANALOGY, sharp]` for the correspondence.

**DIRECTION correction (mandatory) `[PHYSICS, cited]`:** "RSB is invisible to 2-replica methods" is WRONG
for onset. The ONSET of RSB IS 2-replica-visible: the AT line is a replica-symmetric-saddle stability
(replicon) calculation, and the spin-glass susceptibility `χ_SG = (1/N)Σ_ij[⟨S_iS_j⟩_c]²` diverging is a
4-spin / 2-replica diagnostic (de Almeida–Thouless 1978). What genuinely needs the full Parisi hierarchy
is the RSB SOLUTION — the correct quenched free energy, the continuous `q(x)`, ultrametricity (Parisi
1979/1980; MPV 1987; rigorous: Guerra 2003, Talagrand 2006, Panchenko 2013). The corpus states this
correctly at natural_crystal_self_averaging_conjecture.md §1.1–1.2; the "invisible to 2-replica" phrasing
flattened it into a false crude version — `[RETRACTION]` of that phrasing.

**"SAME fact" over-binds `[RETRACTION]`:** the arithmetic obstructions are proved by counting/union-bound
facts (first-moment exponent economy; a `Θ(p)` McDiarmid vacuity; a `log p` fibre union) whose PROOFS
have nothing to do with replica Hessians. Only the Track-2 / P(q) leg is a tight correspondence; the
other two are rhymes.

**Deeper direction `[ANALOGY, sharp]`:** our object is a CRYSTAL, not a glass — deterministic circulant
(Dirichlet-kernel) couplings on an unfrustrated bipartite `2^k` ring (our_hamiltonian.md; natural_crystal
§1.5). There is NO actual RSB present to "detect"; C1 conjectures its ABSENCE (the no-RSB / self-averaging,
Bayes-optimal-side direction). What is shared is the SHAPE of the method-failure (mean controllable,
extremum not), not that we are literally detecting a glass. So "C1's hardness IS an RSB-detection problem"
is itself loose. Note (magnetism_and_information §4.2): the Nishimori no-RSB principle does NOT supply the
worst-case statement.

**Tag:** `[ANALOGY]` overall (Track-2 / "free energy SA, P(q) not" leg specifically `[ANALOGY, sharp]`);
underlying physics facts `[PHYSICS, cited]` only when stated with the AT-line correction. Matches corpus
grade `[DERIV]` (obstruction ledger) + `[HEURISTIC]` (P(q) order-parameter analogy). NOT `[THM]`, NOT
"the same fact / identity."

**MANDATORY FENCE — no unprovability is implied `[FENCE]`:** correctly stated, this bounds a METHOD CLASS
(concentration / 2nd-moment / per-pair first-moment), not decidability. The physics precedent cuts the
OTHER way: the analogous "needs the full hierarchy" barrier was itself made RIGOROUS by a collective
interpolation argument (Guerra bound; Talagrand's Parisi-formula proof; Panchenko ultrametricity) — 2nd-
moment failure did not make the Parisi free energy unprovable, it forced a better tool. The arithmetic
escapes the generic hardness for three named reasons: (1) crystal not glass — deterministic unfrustrated
couplings, so the genuine physics hardness (frustrated random couplings / real RSB) does not even apply,
and the ground-state degeneracy is an algebraic quantity; (2) exact algebraic tools with no spin-glass
analogue — the char-0 condensate enumerated exactly by `C(t+u,t)`, norm-rigidity `[THM]`, and T1
frozen-strip + Pascal (the fixed-word half is already a THEOREM at prize scale); (3) the named live routes
are precisely the collective, stratum-level, union-bound-shaped arguments exponent_race §3 identifies as
required — the analogy only says the GENERIC concentration toolkit falls one `log n` short ("relabels the
wall, does not remove it"), and says nothing against a bespoke arithmetic collective argument.

*Citations `[PHYSICS, cited]`:* de Almeida–Thouless, J. Phys. A 11, 983 (1978); Parisi, PRL 43, 1754
(1979) and J. Phys. A 13, L115 (1980); MPSTV, J. Physique 45, 843 (1984); MPV, *Spin Glass Theory and
Beyond* (1987); Pastur–Shcherbina, J. Stat. Phys. 62, 1 (1991); Guerra–Toninelli, CMP 230, 71 (2002);
Guerra, CMP 233, 1 (2003); Talagrand, Ann. Math 163, 221 (2006); Panchenko, Ann. Math 177, 383 (2013);
Mézard–Montanari, *Information, Physics, and Computation* (2009), ch. 5.

---

## 4. The surviving-routes correspondence (stated as defensibly as verification allows)

**Two tight cores `[DERIV]` / `[PHYSICS, cited]`:**
- SOS/Lasserre at level `t` is by definition optimization over pseudo-moments up to degree `2t`, so
  "captures correlations up to its degree" is definitional (Lasserre 2001; Parrilo 2000). `[DERIV]`
  Degree-6 IS a genuine higher-hierarchy step beyond 2nd moment IN THIS CORPUS: the Delsarte LP is
  ~level 2 and proven vacuous below `γ ~ 1/8` by the non-localisation `[THM]` (nonlocalisation_theorem.md
  §1,3); level 3 / degree 6 (B=4) is the first "enabling" level where 3-fold constraint products reach
  block-localisation degree `(B−1)d₀`. `[THM]` for the enabling level.
- Big-monodromy genuinely IS an all-order tool: for monodromy group `G`, Deligne/Katz–Sarnak
  equidistribution makes the `2k`-th trace moment converge to the dimension of `G`-invariants in the
  `2k`-th tensor power, so "the group is big" controls ALL joint moments at once; Layer 2's
  `κ`-uniform mixing is exactly control of all these moments uniformly (layer2_what_we_know §1.3, §2c).
  `[DERIV]` (AG machinery)

**The defensible selection statement `[DERIV]`:** independently of any spin-glass analogy, exponent_race.md
§3 / self_averaging_gate §5 establish that the residual gap is a single COLLECTIVE (stratum-level) factor
`log n`, and that per-pair height arguments provably cap at `(1/γ)log n` while bounded-moment methods
(second moment, Efron–Stein, McDiarmid) are vacuous (`Var ~ O(n p²)`, needs `Ω(n)` moments). The two
surviving candidate routes are precisely the two whose native currency is all-order/collective rather than
bounded-order: (i) SOS/Lasserre — a whole-fibre pseudo-measure, so the moment-impossibility wall provably
does not reach it (sos_status_narrowed §5); (ii) big-monodromy Layer 2 — all joint trace moments
controlled simultaneously (a Fouvry–Kowalski–Michel joint-independence statement, not single-sheaf
largeness). Both tools ARE correctly shaped for the collective/all-order gap. This is a consistent
SHAPE-MATCH grounded in the `[DERIV]` exponent_race wall — the honest kernel.

**Three overclaims fenced:**
- `[RETRACTION]` "captures all-order correlations / the FULL hierarchy": a FIXED degree-6 relaxation
  captures order-≤6 correlations (~3 replicas — the LOW end of the RSB regime, not "many"). Accessing the
  full hierarchy needs degree → `~1/γ ~ log n` at the residue endpoint (quasipolynomial, PROOF-ONLY:
  sos_status_narrowed §3, nonlocalisation §3 caveat ii); degree-6 is the enabling level only for the
  degenerate `n=16, w=3` cell.
- `[RETRACTION]` "the connection PREDICTS the surviving routes": inverts the epistemic order. The SOS
  route was located by the non-localisation `[THM]` (arithmetic/algebraic); Layer 2 by FKM/Katz AG
  machinery — both predate and stand independently of the 2026-07-23 spin-glass connection, which is
  explicitly `[HEURISTIC]/[ANALOGY]` and fenced as non-load-bearing (self_averaging_gate §1) and "does
  NOT give C1 and is NOT evidence for C1" (magnetism_and_information Fence §4.2). The routes were found
  first; the analogy rationalizes their SHAPE post hoc.
- `[RETRACTION]` "the two live routes to close C1" (implying they will/can): both are `[OPEN]` with
  negative-leaning status. The degree-6 character-SDP is MEASURED vacuous at levels 1–2 and death-blind,
  level 3 PENDING with a stated prior of NO-DROP (sos6_sdp_levels12_vacuous.md §2,4); Layer 2 is open,
  obstructed on both the additive and AG faces, zero measured slack (`KEY = |NP|/(d⁴ p^{7/2}) = O(1)`,
  `δ=0` boundary, sign-flipping). "Survived" is accurate; "predicted" and "close" are not.

**Tags:** "connection PREDICTS" framing + "full-hierarchy / all-order / many-replica" gloss: `[ANALOGY]`
(shape-match, non-load-bearing, post-hoc). The surviving-route SELECTION: `[DERIV]` (exponent_race
collective-vs-per-pair wall; nonlocalisation `[THM]` fixes the SOS enabling level). Both routes' ability
to close C1: `[OPEN]`. NOT `[THM]`, NOT a genuine prediction.

*Citations:* Lasserre, SIAM J. Optim. 11 (2001); Parrilo, PhD thesis (2000); Kunisky–Bandeira,
arXiv:1907.11686 (degree-4 SOS lower bound for SK); Montanari, arXiv:1812.10897 (SK optimization achieves
Parisi value); Deligne Weil II; Katz–Sarnak, *Random Matrices, Frobenius Eigenvalues, and Monodromy*
(1999); Fouvry–Kowalski–Michel algebraic-twist papers.

---

## 5. FENCE — what is tight, what is analogy, what is cited, and what is NOT claimed

**TIGHT `[DERIV]` (lossless, verified):**
- Collision `δ` = zero-energy state of the difference Hamiltonian `H(δ) = Σ|S_j(δ)|²`; a same-fibre pair
  forces its difference to be a ground state. (our_hamiltonian.md, `[DERIV, VERIFIED]`)
- Overlap magnitude `q = |M∩M'| = m − ½wt(δ) = ⟨1_M,1_M'⟩` in the fixed-weight sector.
- `G(z)` = ground-state manifold of the pinning Hamiltonian `H_z(M) = |S(M)−z|²`.
- The six-face chain of §1.
- The residual-gap = single collective factor `log n`; per-pair caps at `(1/γ)log n`; bounded-moment
  methods vacuous (`Var ~ O(np²)`). (exponent_race §3)
- SOS level-`t` = pseudo-moments to degree `2t` (definitional); degree-6 = enabling level via the
  non-localisation `[THM]`.
- Big-monodromy = simultaneous control of all joint trace moments (Deligne/Katz–Sarnak).

**SHARP ANALOGY `[ANALOGY, sharp]` (real correspondence, not identity):**
- "Two list elements = two replicas; `|M∩M'|` = the overlap" — needs a stipulated flat measure and two
  distinct Hamiltonians; no Gibbs weight, no temperature.
- "Norm/height/rigidity IS spin-glass overlap analysis" — framing over a `[DERIV]` core.
- `Λ_max` inherits the order-parameter (non-self-averaging) observable that `P(q)` occupies in physics.
- "Crystal not glass."

**HEURISTIC `[HEURISTIC]` (corpus's own grade, non-load-bearing):**
- "C1 = P(q) self-averages over the arithmetic disorder." C1 is literally about `Λ_max`; it remains `[OPEN]`.
- `Λ_max ↔ P(q)`.

**CITED PHYSICS `[PHYSICS, cited]` (at source; AT-line direction mandatory):**
- Free energy self-averages; `P(q)` does not (Pastur–Shcherbina 1991; MPSTV 1984).
- RSB ONSET is 2-replica-visible (AT line, replicon, `χ_SG`; de Almeida–Thouless 1978). The full
  hierarchy is needed for the SOLUTION, not the detection.
- 2nd moment = annealed/RS bound, fails at condensation (Mézard–Montanari 2009).
- The "needs the full hierarchy" barrier was made RIGOROUS, not shown unprovable (Guerra, Talagrand,
  Panchenko).

**RETRACTIONS `[RETRACTION]`:**
- "tightly (not by analogy)" applied to collision=overlap — overstates a sharp analogy as an identity.
- "the SAME fact" binding all three method-failures — only the Track-2/P(q) leg is tight.
- "RSB is invisible to 2-replica methods" — wrong for onset.
- "the connection PREDICTS the surviving routes" — inverts the discovery order; the analogy is post hoc.
- "the two live routes to close C1" — both `[OPEN]`, negative-leaning; "survived" ≠ "will close."

**NO IMPOSSIBILITY IS CLAIMED `[FENCE]`:** every barrier here bounds a METHOD CLASS, not decidability.
A physics fact ("RSB is hard to detect", "P(q) does not self-average") is never allowed to become "C1 is
unprovable." The precedent runs the other way (§3 fence). C1 is `[OPEN]`; the arithmetic structure
(crystal, exact algebraic tools, collective stratum-level routes) is precisely why the generic hardness
does not transfer.

**GUARDS THAT CARRY OVER `[FENCE]`:**
- *Two-Johnsons guard:* the two Johnson objects (the list-decoding Johnson radius vs the entropy/security
  reading) are kept distinct; the `S₀ = k_B ln Λ_max` face is the residual-entropy reading, not a second
  decoding bound.
- *No-literal-heat guard:* `S₀ = k_B ln Λ_max` is an entropy IDENTITY, not a thermodynamic claim — there
  is no temperature, no Gibbs weight, no literal heat in the arithmetic object (magnetism_and_information
  §4.5). "Ground state / order parameter / crystal" are structural names, not physical dynamics.

---

*Provenance: this note contains ONLY the surviving kernels of three connection-claims graded DOWNGRADED
under adversarial verification (2026-07-23). It banks no new physics citation as load-bearing; the
downgrades follow from the corpus's own `[HEURISTIC]/[ANALOGY]` grades in
self_averaging_gate_after_two_tracks.md and johnson_landauer_residual_entropy.md, plus the withdrawn
condensate = `Λ_max` identity in condensate_rigidity.md. C1 status: unchanged, `[OPEN]`.*
