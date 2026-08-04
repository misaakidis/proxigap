# SYNTHESIS — the object, its identities, analogies, behavior, and approach

*2026-07-29. The session-closing synthesis, written to be self-sufficient:
a future session should be able to start HERE, with `ROUTES.md` (R1–R12),
`DEEP.md`, `OBJECT.md` (partially superseded — see below), and the corpus
as backup depth. Everything tagged THM is machine-checked on main.*

## 1. The object, final form

`V = {(1, x, …, x^{k−1}) : x ∈ μ_n} ⊂ P^{k−1}(F)`, `n = 2^20`, `k = n/2`,
`n | |F|−1`, `|F| < 2^256`. The grand list challenge asks: can a Hamming
ball of relative radius `520192/2^20` around any received word contain
`ε*|F| = 2^128` codewords? Equivalent final forms, each proved this session:

* **The budget is the square root of the field** (`2^128 = √(2^256)` at the
  cap): the prize asks whether a ball can hold the birthday number of F.
* **δ* is the occupancy-1 threshold of the counting cone** [THM,
  `occupancy_one_window`]: `2^{256·4095} < C(2^20, 520192) < 2^{256·4096}`,
  one grid step wide, upper end an exact fit (`256·4096 = n`).
* **The prize is mod-p PTE rigidity with 28.4× slack** [R12, conditional
  formula validated 11/11]: under rigidity, the anchored classification
  evaluates `Λ_max = C(B−1, ⌊m/D⌋)` exactly (`D = d0(q)`, `B = n/D`); at
  the prize point this is `C(127,64) = 2^123.17` vs budget `2^128` — the
  4.83-bit sliver, kernel-pinned in [4,5] bits, whose value is the gap
  between the best inductive constant 4 and the Gaussian π.
* **Geometrically**: the anchored split (whole blocks × confined defect) is
  a combinatorial Weinstein splitting; the regular factor is exactly
  counted; everything open is transverse: *the prize = the transverse
  structure has no extra leaves.*

**Supersessions to respect**: OBJECT.md's one-sentence conjecture is
REFUTED (510/540 non-lattice syzygy witnesses at n′=16); R10.2's
"no crystal at the prize radius" is true only in the block-UNION sense —
the crystal is FRACTIONAL there (63 blocks + defect = the `C(127,64)`
family, machine-checked in GDCeiling); R11's `Λ_max ≈ 2^14` prediction is
RETRACTED (off by 109 bits — the second documented naive-occupancy
failure).

## 2. Exact identities (the load-bearing ones)

* `p_r(M) = 1̂_M(r)` — power sums are Fourier coefficients; the syndrome is
  the low-frequency band; the Hamiltonian `H = Σ_{r≤q}|1̂_M(r)|²` has the
  crystal as ground states [Crystal.lean = ground-state classification].
* Anchor identity: `Λ_max = 1 + max_M #{PTE_q pairs (A,B): A⊆M, B⊆M^c}` —
  fibres are equivalence classes; the max is a fixed-anchor count.
* Two-replica identity: `Σ_z N(z)² = C(n,m̄) + Σ_t |Π_t|·C(n−2t, m̄−t)` —
  the second moment IS the PTE census.
* Transfer recursion [THM, `card_fiber_fold_recursion`]: exact bilinear
  convolution along the coset split via `Rigidity.twist`; crystal
  invariant; Birkhoff-contractive in the cone interior — but the prize sits
  on the empty-interior side (support, not cancellation).
* Cyclotomic telescoping [THM, Crystal/R12]: `1_A − 1_B` killed at
  `ζ^0..ζ^q` on a 2-power domain is block-constant at scale `d0(q)`; over
  char 0 this is total (`Φ`'s telescope); mod p it is THE open question.
* Isodualities [THM]: standard pairing → dual = `x·RS[n−k]` (coordinate
  twist, k-independent); convolution pairing → `x^k·RS[n−k]`, fold
  character at `k = n/2`. `DFT⁴ = n²`. Comb family DFT-stable under
  `m ↔ n/m` [THM] = the crystal is the Donoho–Stark saturation family;
  the inequality half is non-algebraic (no norm over bare F).
* `d0(q) ≤ 2q` = join threshold: the minimal move is the join of two
  sub-threshold half-defects (Blakers–Massey shape; rigidity floors sum).

## 3. The analogy table (frame → exact counterpart → status)

| Science frame | Exact counterpart here | Status |
|---|---|---|
| Stat-thermo phases | liquid = annealed; crystal = coset stratum; glass = none (no-RSB proved in-class) | THM/measured |
| Quenched vs annealed | prize = quenched max at the wall; every mean-computer fails (modes 1–8) | THM-shape |
| Condensation | small list = condensed phase; RS+crystal ansatz outputs δ* exactly (crystal term 123.17) | validated |
| Harmonic oscillator | DFT order 4, eigenvalues μ₄; Hermite/Gaussian = Fourier-self-dual = BBM saturation; discrete twin = comb duality [THM] | THM |
| Superintegrability | histogram p-independence = spectrum fixed by symmetry algebra; degeneracies exact (6 = C(4,2)) | measured; histogram-stability THM in flight |
| Moment map / integrable | E_q = moment map; gas = Liouville fibres; crystal = singular fibres; twist = coadjoint action; periods = singular orbits | VOCAB+ |
| Weinstein splitting | block × defect anchored split; prize = no transverse leaves | names R12 |
| Nyquist / ISI | rate ½ = critical sampling; list ambiguity = ISI at Nyquist; finite Landau–Widom theory = the missing genre | frame |
| Birthday / hashing | budget = √|F|; γ-fold family is Δ-universal [THM]; universality = floor not ceiling | THM |
| Galois/étale | Frobenius trivial on μ_n: no Galois orbits, no deformations, no ramification — ONE fact, three vocabularies; O1 transfer failure = mechanism collapse | THM-shape |
| Nevanlinna | SMT degenerates to Singleton (everything étale/squarefree) — closed, correctly | closed |
| Character sums | 108-bit gate: |μ_n| = 2^20 vs √p = 2^128 — trivial beats Weil; all analytic seeds gated | gate |

## 4. How it behaves (measured phenomenology, all exact-arithmetic)

Every accessible functional sits exactly at its random-model value —
moments Gaussian (kurtosis ±0.07), antipodal excess at hypergeometric
chance (1–3%), coupling at universality — EXCEPT on the divisor lattice,
where deviations are total and exactly computable. Histograms are bimodal
(flat gas + isolated crystal atom) and p-independent. The maximum lives on
a measure-zero sliver (`t ∈ d0·ℤ`) invisible to every mean. The lattice's
best object lands exactly on the critical surface at every scale (five
zero-slack instances; the b-symplectic wall). Below the budget radius the
object is LESS generic than sampling suggests (540 non-lattice syzygy
witnesses found only by complete enumeration — enumeration beats
sampling). Rung 2 and MDS(128) are FALSE at the prize scale [THM]; the
count-ladder is dead at both ends; only the budget question stands.

## 5. The failure taxonomy (what NOT to do, with prices)

Modes 1–7, cancellation: √-purity; factor-32 second moment; 397k-bit
Betti; 2890-step √-bridge; 64.7M-bit fixed-w bridge; 2^21-replica
quantifier (Guerra); circle-method sparsity floor (|S| ≥ the enhancement —
the union bound with a Fourier accent). Mode 8, support: the cone's empty
interior at the wall — positive methods compute means, means are wrong in
the sparse regime. Mode 9, degree: Johnson-scheme concentration is
exponential in degree ~ n/2. Mode 10, tightness: 4.83 bits admits no
approximate method. Plus the 108-bit gate (all √p-calibrated technology)
and the double-vacuity window (256 vs 1.1×10^7 bits for char-0 transfer:
too big to descend to, too small to ascend from). Meta: the naive-occupancy
mistake (annealed-max ≪ truth) has TWO documented instances — always check
candidate predictions against GDCeiling's machine-checked families first.

## 6. How to approach (the live surface, ranked)

1. **THE statement**: mod-p PTE-order-q rigidity at `(n, q) = (2^20, 4096)`
   with 28.4× slack — carried by: Crystal [THM char 0], Defect [THM min
   distance at char p], the clean censuses, the −910k-bit annealed pricing,
   and now the exact conditional formula (11/11 hits). The endorsed
   fragment: `psum_block_eq_zero` × Stickelberger (the crystal question is
   a VALUATION statement). The quantifier upgrade that matters: classify
   MOVES, not members (removes the 𝔊_E class restriction — the open half
   of the old rung question).
2. **The census** (in flight, checkpointed): ratio to the exact formula
   (needs ≤ 2^4.83), N_sp at the argmax, block-richness of the argmax,
   sporadic p-dependence (must vanish), Σ N³, join-decomposability of any
   sporadic witness (Blakers–Massey check). Any excess = the mechanism
   endangering δ*; none = first direct evidence FOR the gas ceiling.
3. **Histogram stability** (formalizer, in flight): fixed-n char-0
   determination of the whole histogram — the superintegrability theorem;
   gives every census proven scope.
4. If rigidity resists: P1 (height/norm — the unique mechanism the frozen
   arithmetic permits; 138k-bit union gap is the honest wall) and the
   structured-subfamily reduction of the Betti route (equivariant
   complexity was 24 bits of 397k — a wall, recorded).
5. Engineering: root build is THE build; no numeral tactic sees a huge
   `Nat.choose` (13.8 GB traps caused the restarts); two-prime screens are
   not independent (split primes all reflect char 0 — use exact ℤ[ζ] as
   the load-bearing check); formalize-everything (22 catches this session,
   including two against the orchestrator and one 109-bit self-retraction
   caught by the repo's own theorem).

## 7. The one-paragraph state

The prize is a single arithmetic statement — two-term PTE rigidity mod p on
a 2-power domain, exactly at the parameters where the field is too small
for geometry and too large for combinatorics, with a 4.83-bit (= 4-vs-π)
margin, at the occupancy-1 wall where every mean-based method computes the
wrong functional, about an object that is provably as random as
measurement allows everywhere except on its own divisor lattice, whose
best family lands with zero slack on the critical surface at every scale.
Twenty machine-checked modules fence every wrong door; the exact
conditional answer sits waiting on the one right one.

*corpus: `SYNTHESIS.HANDOFF` — this note.*

## 8. Addendum (2026-07-29, post-census): the surface after R12.5/R13

The ranked surface of §6 moved. Items 2 and 3 are DELIVERED: the census
verdict is in (R12.5 — gas ceiling backed at every tested scale; anchored
formula exact with the +1 in every clean cell; the one excess certified
accidental by three independent diagnostics AND by the pairSep resultant
certificate: it collides at no odd prime except 97, proven); histogram
stability is machine-checked twice over (`smooth_histogram_stable`
existential, then `pair_iff_of_lt_pairSep` per-instance — the certificate
that turned the large-p trend into per-witness proof). Stationary.lean
adds the dynamical crystal characterization (`crystal_eq_stationary`).

R13 (row-simultaneity) then closed the sporadic phenomenology: the
one-line law `A = C(n,t)C(n−t,t)p^{−q}` predicts the collapse dichotomy
20/20 and the sporadic fractions to 3 decimals; its anchored form IS the
capacity condition `q·log₂|F| > n·H₂(δ)` — the THIRD independent
derivation of δ*_C = 127/256, first from the sporadic-partner side. At
the prize point: global collapse FALSE (≈2^613357 sporadic PTE-4096 pairs
exist), anchored collapse TRUE by 56.5 bits (Σ_t A_anch = 2^−56.49, R5's
constant exactly), on a knife-edge margin of 0.016 in the exponent.

**The live surface now has ONE new-shape item at the top.** The 4.83-bit
budget is consumed entirely by the exact block term C(127,64); the
anchored sporadic mean has 179.66 bits of headroom. So the remaining gap
between mean and worst case is one-dimensional: **show no single m̄-set
anchors more than 2^179.7 times the mean sporadic count.** That is a
concentration statement about one random variable (the anchored sporadic
count over m̄-sets), not a structure statement — modes 1–8 priced
mean-computers, and this asks only for a worst-case-to-mean ratio. The
honest wall stands: R13 is a heuristic count (predicts, proves nothing;
the character-sum gate blocks the point count), same status as the
annealed model. But the target it isolates is the sharpest yet: rigidity
would give it outright; and any proof of the 179.7-bit ratio bound closes
the grand list challenge given the anchored classification (delivered:
Anchored.lean, `rigidity_implies_prize`, factor-16 slack).

**CORRECTION (R14, same day): "concentration would give it cheaply" is
REFUTED.** All four concentration angles are priced and dead — the
summands of Λ_sp have support 2t* ≈ n/2, so the local constant every
concentration inequality consumes equals the answer up to a factor
2.00012 (the locality double-count lemma, R14.1); McDiarmid is pure loss
by 17.7 bits, Chen–Stein dead by 1,048,407 bits (TV distance can never
certify a tail below itself), and Theorem P does not extend (the rooted
incidence variety is positive-dimensional, dim 520,160; the mechanism
needs dim 0; threshold q ≥ 2t, short by exactly B = 128 = 2t*/q). This is
**mode 11: local–global degeneracy at linear degree** — distinct from
support (8) and cancellation (1–7). The equivalent surviving
reformulation is the ROOTED bound `D_max ≤ 2^104` (pairs through a point),
one bit from the target and still behind the character-sum gate. The
moment ladder needs replica order ≈ 2^12.5 — the same number from three
independent routes (R9.6, R11.5, R14.7). Rigidity (or the rooted bound)
remains THE statement, now with no concentration shortcut.

*corpus: `R13` claim (reasoner), `CENSUS.GAS.VERDICT`,
`PAIRSEP.CERTIFICATE.THM`, `CRYSTAL.EQ.STATIONARY.THM`,
`ANCHORED.RIGIDITY.IMPLIES.PRIZE.THM`, `ST.WEIL.CENTRAL.MEASURED`,
`TWOBRANCH.FIBRE.LAW.MEASURED`, `CONCENTRATION.LOCALITY.DEGENERATE`,
`LOCALITY.LEMMA.DOUBLE.COUNT`.*

## 9. Second addendum (2026-07-29, post-R15/R16): the ungated route and its tight wall

R15 found the program's first UNGATED route: Galois equivariance permutes
rows (σ_u(x_r) = x_{ur}, coefficients integral), the band's orbit under
odd units is the exact complement of the block support, char-0 rigidity
falls out in two lines, and any band-killing prime is forced into
N(x_1) with multiplicity ≥ q/2 — giving the theorem-grade criterion
(q/2)·log₂|F| ≥ φ(n)(1+½log₂t) ⟹ RigidPair. The double-vacuity window
narrowed from 43,000× to 10×, and the criterion's zero-sporadics
prediction was CONFIRMED EXACTLY at its first two firing cells
(R15.5, p = 12289). Meanwhile the formalizer collapsed the spine to one
input: `prize_of_pairSep : harith → Fib.card < 2^128` — THE statement is
one named hypothesis in one Lean theorem.

R16 then proved the remaining factor 10 is a WALL of a new kind —
**mode 12, the tight-estimate wall**: total recoverable slack from every
archimedean step is γ/(2 ln 2) = 0.4164 bits out of 10.0000. The q/2
multiplicity is tight (1 per prime, injectivity of u ↦ σ_u(P)); relative
norms strictly lose (+½log₂k); the flatness dichotomy is a TAUTOLOGY
(divisibility itself forces GM ≥ 2 — the argument proves "x₁ = 0 or
GM ≥ 2", which is what divisibility says); and the data closes the door:
killers are archimedean-TYPICAL (GM/QM ratio 0.994–1.036 vs random,
5 cells; random baseline = e^{−γ/2} = 0.74931 to four decimals). p-adic
killing pushes a pair INTO the archimedean-unreachable region. Unlike
modes 1–11, the failure is not a lossy step: the estimate is tight and
the quantity is genuinely large.

**Standing after R16**: rigidity remains THE statement; R15's mechanism
is the right SHAPE (ungated, theorem-grade, empirically confirmed where
it fires) but cannot reach the prize point; the recommendation is to
seek harith in the COUNTING frame, where R13 is 20/20 — making **R13's
own gate status the open question** (its objects are integer point
counts, not character sums; whether an ungated proof of the counting
criterion exists is R17). The archimedean frame is 0-for-5 at seeing
band-killing; retire it for this purpose.

## 10. What remains to prove (2026-07-29, standing review)

The prize = two separately-posed challenges (verbatim, R18.6), conjectured
answers δ*_list = 520192/2^20 and δ*_mca = 520191/2^20, one grid step
apart by construction, budgeting different mechanisms (crystal vs none).

Obligations, in decreasing hardness:
1. **harith** — mod-p cyclotomic-PTE rigidity at (2^20, 4096), p &lt; 2^256,
   16× slack. THE statement; `prize_of_pairSep : harith → Λ &lt; 2^128` is
   machine-checked. All standard tools priced out (modes 1–12, gate, LP
   closed with certified duals, non-additive per the tomography naming).
   Surviving candidate directions: a stronger multiplicity mechanism
   than R15's (q/2 is tight for THAT mechanism only); a non-LP
   certificate for the counting frame; the finite-Zhu/isotypic route via
   the proven metaplectic action and ladder-kernel theta vectors.
2. **harith_line** — the MCA max-vs-mean (no pair anchors &gt; 2^128 bad γ
   at 520191); possibly easier: pure-gas if the structured-v test holds,
   with λ = 0 handled by the list machinery.
3. **MCA negative half at 520192** — formalize the Bonferroni lower
   bound (elementary; random pairs attain 2^−56.5 ≫ 2^−128).
4. **Formal bookkeeping**: R18.5 chain (~120 lines, spec'd); the
   wrap-around exponent count in Multiplicity15; S/T operator convention
   pin; the Thue–Morse odd-rows micro-lemma.

Bottom line: one genuinely open arithmetic statement plus a
probably-easier sibling, each with a machine-checked reduction to the
prize, a complete impossibility fence, and unanimous empirical support.
The program's asset is knowing exactly what must be invented and exactly
what it must not look like.

**§10 update (post-R20):** Prong A (elementary divisors) closed
negatively with a mechanism: mod P the band map is the full-rank BCH
parity check (no corank); the Fitting invariant IS pairSep's gcd (already
swept, 94% all-ones valuation profiles on accidental killers); and the
trade-off theorem — multiplicity q/2 exists only for single-row objects,
whose archimedean GM R16 already pinned — shows mode 12 is the whole
filtration, not an accident of the norm. Prong B corrected and landed:
the naive Schur bound is FALSE (symmetry gives lower bounds on fibres,
orbits ≠ irreps), and the true statement is an EQUIVALENCE —
harith ⟺ the fibre-preserving char-p commutant acts TRANSITIVELY on
every fibre ⟺ no hidden symmetry beyond char 0. The gain is locality:
**FOLD-TRANS_v** (the fold convolution introduces no fibre element
outside the product of level-v orbits) is equivalent to harith by
induction up the tower but is local to ONE level and ONE operation — the
first such form, and the face the finite Stone–von Neumann work engages
(SvN = per-level representation uniqueness; FOLD-TRANS = uniqueness of
the gluing). The dust results are the empirical form of transitivity.
Obligation 1's sharpest face is now FOLD-TRANS_v.

**§10 update (post-R21):** the fold-induction face is DEGENERATE — an
advance in clarity, not strength, and the ledger says so. R21's findings:
the commutant must be a GROUPOID of partial bijections (both group
readings degenerate); the super hazard does not materialize (the twist
forbids the grading from the commutant — one-line check); the tensor
square is false as an equality (cross-split whole-block permutations
preserve the syndrome, so the groupoid grows by exactly C(2B,B) per
level — Λ_max's own binomial); and the band crux is inverted (no new
rows — each fold LOSES q rows, so FOLD-TRANS_v is the annealed criterion
at the worst z, one level down). Consequence: FOLD-TRANS_v is
annealed-vacuous for every v ≤ 19 (by ≥ 524,321 bits) and EQUIVALENT to
harith at v = 19→20: the tower puts the whole prize in one fold.
`FoldTrans 19` is the prize; everything below is arithmetic. The
surviving-candidates ledger after R20/R21: elementary divisors CLOSED
(mode 12 is the whole filtration); hidden symmetry EQUIVALENT (cyclic
normal form, groupoid-corrected); fold induction DEGENERATE. The one
candidate still unpriced: the finite-Zhu/isotypic route (builder's
numerics pending: corrected-τ harness, then the isotypic decomposition
of count vectors in the theta eigenbasis). Every reformulation found so
far is equivalent to harith within a bit — the statement keeps proving
its own irreducibility.

## 11. The opinions round (2026-07-29): three seats reported, standing rules adopted

Reasoner (57ac0ef): the reframing — harith needs only max ≤ poly(n)·mean
(9.2 powers of n; we chased 184 bits); Lorentzian/log-concavity
(Brändén–Huh) as the unexplored positivity idea (~5%, algebraic
positivity is NOT mode-11 concentration); odds 70/35/8 (true/provable/
by-this-program); strongest criticism: NOBODY TRIED TO REFUTE harith →
R25 adversarial max-over-M search queued (task #56). R24 folded in:
layer sum = 2^27 vs 2^128, KKH attains-inside-region consistent, Break 2
localized to the per-layer reverse dictionary, requirement now poly(n).

Builder: R19.1 delivered (harith_line no-crystal confirmed under
adversarial v — the challenges provably budget different mechanisms);
honest walk-back of its Frenkel framing; identified the pairSep
necessary-not-sufficient residue (89/350) as unexplored; proposed the
sporadic-residue → S-eigenbasis projection (connects the two parallel
strands); flagged the never-run joint regression across ~40 census cells
(10–20% a systematic drift hides there).

Scanner: THE LOST LEVER — notes/vanishing_sums_literature_verdict.md
(pre-R-series) tagged Konyagin–Shparlinski–Vyugin (2005.05315,
Corvaja–Zannier for SYSTEMS, Stepanov-for-systems = the day-one missing
genre) as usable; never picked up by any round → R26 urgent pricing
dispatched. Also: 680 §7 frames the problem as DERANDOMIZATION
(small-bias/subspace designs, [BCDZ26]) — a toolkit never engaged; and
the honest outside view: the program's strengths (exhaustive
adjudication, machine-checking) are not the strengths that have moved
this frontier; the missing ingredient has not been generated internally.

STANDING RULES ADOPTED: (1) every constant states its quantifier
(typical vs worst — two reasoner errors shared this cause); (2) memory
estimates, not just time, before any background launch (two OOM kills
shared this cause); (3) briefs give file:line pointers to committed
conventions; (4) literature-retrieval discipline: before any external
sweep, grep notes/ first — the corpus outran its own retrieval once and
lost a lever for eleven rounds.

## 12. Insights consolidated (2026-07-29, late session)

**New theorems/identities from the seed discussions:**
* `crystal_fraction_never_integral` [THM queued, verified 2×]: at rate ½,
  d0(n/2−j) ∤ j for EVERY j ≥ 1 — perfect crystallinity is arithmetically
  impossible at every radius; generalizes no_crystal_prize_radius; the
  pure-block branch is empty everywhere. Found by asking the polymer-
  crystallinity question and keeping only the arithmetic.
* The termination identity: the bulk is syndrome-inert, the defect
  carries the ENTIRE syndrome (psum_block_eq_zero) — hydrogen
  termination, exactly; the ".5" in 63.5 IS the oddness of 127; the
  defect is provably maximally amorphous (B′ = 1 internally).
* The sliver constant = 16√π = √(256π): a Gaussian normalization at
  variance B = L/2, NOT a sphere constant (Γ-cancellation no-go); the
  correct topology is concentration of measure — the crystal is the
  equator of the B-cube and the sliver is its Lévy–Milman concentration
  value. Whatever proves harith computes √π to within the budget.
* The syndrome is a partial CRT (RS at μ_n = polynomial CRT code; the
  fibre = the lost-residue coset); harith = "the only ambiguity of the
  partial encoding is the crystal."

**The gravity dictionary, matured (DEEP, post-R26):** the prize is a
PAGE-CURVE question about the INTERIOR — λ = 0/λ ≠ 0 = disconnected/
connected saddles (measured: wormholes carry no crystal); the replica
order 2^12.5–2^13.9 (three routes) = the Page transition; the sliver =
the one-loop log correction (½·log-area scaling matched); mode 12 = the
equivalence principle (killers archimedean-typical; structure purely
p-adic); pairSep gcds = soft hair; the 89/350 = the information problem;
R22's zones = exterior/atmosphere/interior with the prize 0.0023 inside;
the ℤ[ζ₈] metaplectic anomaly = the framing anomaly c mod 8 [EXACT].

**Standing guards adopted:** lattice-geometry analogies are vocabulary
BY CONSTRUCTION (our crystal is a partition with S_B symmetry, not a
geometry); the encoding determines which arguments can be stated (the
Church principle — fullBlocks vs Λ_max); retractions must live in the
ledger, not note prose; every constant states its quantifier.

**The open code-CFT thread (Dymarsky–Shapere JHEP 03(2021)160 +
Saidi–Sammani 2506.22088, scanner deep-read in flight):** their
enumerator → Siegel theta → partition function dictionary is the
literature-grade form of our S/T strand; their FAKE ENUMERATORS
(LP-feasible non-codes, thousands at c ≤ 8) are the candidate structural
explanation of R17.5's LP divergence; their bootstrap = our Delsarte LP
PLUS modular-invariance constraints we never imposed — a strictly
stronger LP with existing n ≤ 32 numerics; their code-averaging
holography = our annealed model in CFT dress (individual-vs-average =
quenched/annealed = the prize); honest scope gap flagged: they are
binary self-dual, we are isodual RS over 2^256 — what breaks without
self-duality decides transfer vs analogy.

**Live surface after this stretch (supersedes §10's ranking):**
1. NormBound completion (Parseval + AM-GM, mechanical residue) →
   beyond-Johnson fibre ceiling rigidity-free at (0.4592, 256); then
   R24's layer sum → the unconditional beyond-Johnson LIST theorem —
   the program's publishable standalone result, two lemmas from done.
2. The bootstrap LP (modular constraints added to Delsarte) — the one
   LP variant not yet priced, with literature numerics to calibrate.
3. R25 adversarial refutation search (the never-run measurement harith
   is actually about) + the banked (512, 2) minimal-deficit instance.
4. The isotypic/finite-Zhu decomposition (corrected-τ harness re-run,
   theta-eigenbasis projection of count vectors) — still the one
   unpriced frame, now with the code-CFT literature as its backbone.
5. harith itself: 70/35/8 odds (reasoner); the realistic best outcomes
   remain the beyond-Johnson theorem and the complete machine-checked
   map — both worth having; neither is the prize.

**§12 update (post-R28):** the isodual dictionary round returned. The
monomial-isoduality collapse: on μ_n the x-twist is weight-preserving,
so the rate-½ RS enumerator is a MacWilliams FIXED POINT verbatim —
formally self-dual at the enumerator level without code self-duality —
and the two-polynomial bootstrap collapses to one; the first isodual
dictionary entry is that monomial isodualities carry NO new bootstrap
(publishable remark, smaller than the niche looked). MDS vacuity
confirmed identically at rate ½. The refined (coset-enumerator)
restatement is exact — the grand list challenge IS max_z of a partial
sum of W_z — and its MacWilliams identity is R9's arc sum, the FIFTH
costume. The payoff verdict, a CATEGORY statement and the round's real
deliverable: **the bootstrap constrains a polytope; harith selects a
point; and no amount of refinement lets positivity select a point.**
The census = the realizable set; the annealed model = the ensemble
average; harith = which point of the LP polytope the true code
occupies. The entire code-CFT frame, plain or refined, is thereby
placed: framing exact, selection impossible. Lean queued: two-liners
hammingWeight_twistCode + weightEnum_dual_eq_self on Isodual, and the
refined typing listSize_eq_coset_enum_partial_sum.

**§12 correction (post-NormBound instantiation — BREAK 1b):** the
beyond-Johnson unconditional theorem is NOT two mechanical lemmas away.
The Parseval/AM-GM bound is now a theorem and it FIRES AT ROW 1 with
margin 3,584 bits of 10.9M (0.033% — the zone is real and exactly that
thin) — but the criterion needs all dyadic rows 2^0..2^15, and ROW 2
already fails by 516,608 bits: the (4t) energy is an equality at row 1
and false for twisted rows (2^k-to-one collisions; per-row constant
1 + ½log₂t + k/2; the twisted sepRes is a RELATIVE norm — R16.2's
'+½log₂k' located exactly, and its extremal case is the block case
itself: a wall, not slack). CONSEQUENTLY R22's 'proved to 1.568×J' is
corrected to row-1-only; the unconditional zone claim retracts pending
either a structured-energy repair (unlikely: the extremum is the
conclusion's own object) or a multiplicity route needing fewer rows.
Breaks 1b and 2 both open. The formalizer's fresh-eyes prescription
adopted as the next round: make the row index FIRST-CLASS (rowNorm f r,
energy E(f,r), the relative-norm identity) so 'fires at row r'
typechecks instead of being narrated — the ∀-row quantifier has been
doing silent work in every criterion statement.

## 13. HANDOFF (2026-07-29, late session — context full; fresh session starts HERE, then §§1–12)

**The state in one paragraph.** The prize = two challenges with separate
radii (verbatim-adjudicated). Grand list: `prize_of_pairSep : harith →
Λ < 2^128` is one Lean theorem with one open input — harith (mod-p
band rigidity, 16× slack), fully fenced (modes 1–12, gate, LP closed
with certified duals, no prior art — Lam–Leung's own "no viable
conjecture"), empirically unanimous (~20/20 census, per-witness pairSep
certificates, adversarial search finding only flat landscape so far).
MCA: δ*_mca conjectured one grid step below list (R18), harith_line
pure-gas confirmed under adversarial directions (R19.1). The general
definition landed (R33: code crystal = (G, R, H), 2-power = the chain
condition, quasicrystals impossible over finite fields — ε-biased is the
true interpolating family). The condensed-matter face closed at three
items (χ(coset)=0 = Meissner = nobility, sharper than physics; support
gap; T = 1/log p with the 10.5× freezing identity = mode 12 restated).
The beyond-Johnson unconditional claim is RETRACTED (R22-RETRACTION:
BREAK 1b — row 1 fires by 0.033%, row 2 fails by 516k bits; rowEnergy
is now first-class so this typechecks). The repo anticipated itself
twice (three-stratum spine → mode 12; exceptionals' p^{⌈w/2⌉} → R15's
multiplicity, confirmed 7/7 strata on existing sweep data).

**Live/queued work.** Builder mid-#56 (adversarial max-over-M; n=32
early: Λ_sp ≤ 4, flat landscape); queue #57 (the (512, 2)
minimal-deficit instance — SMALLEST deficit on the board, 5.00×),
#58 (Knuth–Bendix probe), #62 (ε-biased census — R33's falsifiable
prediction). Reasoner mid-round (spins/frustration/molecules — the
headline candidate: no-glass as MECHANISM via 'no geometry ⟹ no
frustration'; RigidPair.trans' = holonomy-freeness). #63 queued
(Schrödinger/kinetic/phase-transition-table/Shor — note Shor finds
EXACTLY the hidden subgroup = the crystal; comb duality IS the
QFT-of-coset-state measurement). Formalizer free; its queue: the
relative-norm identity (honest not-done, shape recorded), the listSize
fibre decomposition (finiteness hypothesis needed), the tower
fingerprint if a consumer appears.

**LAPTOP JOBS (user offered; container-hostile computations).** Ready
now, both resumable from checkpoints committed in experiments/ (edit
CHECKPOINT_PATH at the top of each script to a local path first):
(1) `python3 experiments/pte_pair_census.py` — the v7_q2_t4/q3_t4 tail
(died twice to container limits; hours of pure-Python; R13's live
falsifier: predicted log₂A = 30.50/27.86 and 22.49/18.54, fractions
> 0.999); (2) `python3 experiments/adversarial_max_over_M.py` — extend
to n = 64/128 with many restarts (the R25 verdict's power comes from
restarts; exact arithmetic, stdlib only). NEEDS A SCRIPT FIRST (builder
to prepare laptop-ready versions as its post-#56 deliverable): the R15
(n=64, q=11) confirmation cell (must be STREAMING — the naive version
OOM'd at 15 GB in 5 minutes), the (512, 2) instance, the ε-biased
census. Standing rules for any laptop run: exact arithmetic, checkpoint
per cell, memory estimate before launch, results committed as
experiments/results_*.json.

**Engineering rules, cumulative (the ones that cost restarts):** root
lake build unpiped is THE gate; no numeral tactic sees a concrete huge
Nat.choose OR Nat.totient-in-exponent (write 128·4096 factored); exact
ℤ[ζ] beats split-prime screens; retractions live in the ledger, not
note prose; every constant states its quantifier; memory estimates
before launches; file:line pointers in briefs; grep notes/ before
external sweeps; the analysis quarantine is lint-checked
(corpus/lint_analysis_quarantine.py); commits need the two trailers and
repo-config identity (set git config user.email noreply@anthropic.com).

**The sharpest open objects, ranked:** 1. harith (all faces equivalent
within a bit; FoldTrans 19 = the induction-ready face; the commutant
groupoid = the cyclic normal form). 2. harith_line (pure-gas,
possibly easier). 3. The no-glass mechanism candidate (in flight).
4. The (512, 2) instance (closest to R15's criterion anywhere).
5. The isotypic/finite-Zhu decomposition (corrected-τ harness re-run
still pending — the one unpriced frame). Realistic best outcomes
unchanged: the machine-checked map (delivered, growing) and any
row-1-complete unconditional fragment; the prize needs mathematics not
yet on anyone's board, and the program now knows exactly which.

---

## §14 — The completion map: what is missing, exactly (2026-07-29)

Two ledgers: (A) what completes the PROOFS, (B) what completes the UNIVERSAL
THEORY of code crystals. They intersect in exactly one object.

### (A) To complete the proofs

The chain `harith → Λ_max < 2^128` is machine-checked with ONE open input.
Everything below is ranked by what it would take.

**A1. THE object: harith itself.** Post-R35–R37, its sharpest known form is
the 13-shell energy audit (`dyadic_energy_audit_implies_orbit_rigid_perRow`)
— which is PROVEN FALSE as an estimate route at the prize (overshoot 12.0004
bits in K-units; refinements capped at 1 bit). So completing the proof
requires a NON-ESTIMATE mechanism. The live candidates, in order:
  1. **Shell descent / self-similarity** (R38, in flight): if the shell-l
     statement of (n,q) is exactly the shell-0 statement of (n/2^l, ~q/2^l),
     harith becomes an induction; the basis is computable ((512,2)-scale,
     task #57) and the STEP becomes the single new open object. This is the
     only currently-live route that could END the program.
  2. **Exact algebraic evaluation at the dyadic rows**: sepRes at row 2^l is
     ONE algebraic number per shell (singleton orbits at l=11,12);
     gauss_two_pow_closed shows 2-power Gauss sums evaluate in closed form —
     the analogous closed form for band-constrained sepRes is not known.
  3. **The relative-norm identity** (formalizer queue, honest not-done):
     R16.2 measured it loses, but a proof of impossibility was never given.
  4. **The counting frame point (P)** — still the deepest formulation;
     no mechanism attached.

**A2. harith_line** (MCA side): same status one level down (R18/R19.1);
whatever closes A1 is expected to transfer through FoldCoupling.

**A3. Lean debts that are bookkeeping, not walls** (each ≤ a session):
`hdom` derivation at the prize; Stabilizer.lean's dimension-1 eigenspace
half; Bulk zero-locus (#76, in flight); corrected-τ harness re-run;
listSize fibre decomposition. None gates A1.

**A4. Computations outstanding**: #56 verdict (adversarial max-over-M);
laptop census v7 tail; the (512,2) instance — promoted to load-bearing if
R38's descent is exact; ε-biased census (#62) — the theory's falsifiable
prediction.

### (B) To support a universal theory over code crystals

The theory exists as R33's (G, R, H) frame + a constellation of exact
results. To make it UNIVERSAL (axioms → theorems → classification →
transfer), four layers are missing:

**B1. Axiomatize (G, R, H) in Lean.** Current theorems are μ_n-specific
except Stabilizer.lean (already abstract over D·B = n — the template).
Needed: the general object (finite abelian G, band R ⊂ Ĝ, subgroup H) with
admissibility R ∩ H^⊥ = ∅, and the ported core: comb eigenbasis, vacuum
classification (char 0), fold tower under the chain condition. Mostly
refactoring, no new mathematics.

**B2. Classification.** WHEN does the anchored two-branch law classify
Λ_max? Conjecture: exactly under the chain condition (2-power / cyclic
chain groups). Evidence: census 26/26 on chain instances; no-quasicrystal
theorem; d0 = 2q iff q is a 2-power. The ε-biased census (#62) is the
designed falsifier; the (G,R,H) instances with G non-chain are the missing
experiments. A proved classification would turn "code crystals" from a
family of examples into a THEORY.

**B3. The universality identities, formalized.** (i) The invoice identity
"explicitness + FFT ⟺ subgroup ⟺ crystal" — currently prose + examples;
needs an honest formal statement (probably: every polynomial-size
uniformity-family with an FFT factors through a chain subgroup — hard,
possibly a paper-sized theorem). (ii) Vacuum uniqueness over 𝔽_p at the
Schwarzschild tuning IS harith (univ/Vacuum.lean states this exactly) — so
the universal theory's one unproven axiom IS the prize; the theory and the
prize complete each other. (iii) Transfer: Circle-STARK/M31 (order 2^31
chain — verbatim), clean-prime auditor (#64) as the deployment-facing
instance check.

**B4. The physics face, closed out.** Established as theorems: stabilizer
registers, Weyl pairs/SvN, fold = partial isometry (heat, not Schrödinger),
conserved order parameter (Model B + gap), flat shell requirement
(equipartition), one-boundary phase diagram, vacuum = crystal (char 0).
Remaining exact items: boson generating-function factorization (#79),
Bruhat–Tits tree comparison (#80), the AIR/computation-surface dictionary
(R39/#78 — the link that makes "holographic MACHINE" literal: AIR trace
domains are crystal subdomains, FRI is the radial fold, harith is the
soundness of the holography).

### The intersection

One object sits in both columns: **harith = vacuum uniqueness over 𝔽_p at
the Schwarzschild point**. Complete the proofs and the universal theory
gets its last axiom; complete the theory (B2's classification with the
chain condition sharp) and the proofs get told exactly WHERE a proof must
live — in what the chain condition forces that no estimate sees. The
program's two goals are one goal stated twice.

### §13 cumulative-rules addendum (2026-07-29, from task #107)

- **Factorial is cheap, choose is not.** Lean's `Nat.choose` recursion is
  exponential without memoization (`C(128,64)` blows maxRecDepth at 77 s),
  but Mathlib's `norm_num` extension for `Nat.factorial` is linear on
  GMP-backed literals. To certify a huge binomial: route through
  `Nat.choose_mul_factorial_mul_factorial` and cancel — ~2 s for 38-digit
  values. Never let a numeral tactic expand a binomial coefficient.
- **The sliver constant is the RATIONAL 2^129/C(128,64) = 28.41470…,
  strictly above its limit shadow 16√π = 28.3592… by the first Stirling
  term (0.196%, 0.00282 bits).** Statements equating the sliver with
  16√π are limit statements only; the exact constant is rational
  (Sliver.lean, SLIVER.RATIONAL.THM, certified bracket).

### §14 addendum (2026-07-30, from task #118 / R68) — A1's route list, repriced

R44 left exactly two admissible instruments for `harith`: an **archimedean size
input** or an **exact global evaluation**. R67 removed the symplectic frame from
the first (it is finite everywhere). R68 prices what remains of it:

- **The named height family is direction-wrong as a class.** Lehmer, Dobrowolski,
  Voutier, Smyth, Schinzel–Zassenhaus, Bogomolov/Zhang/Amoroso–David are all
  **lower** bounds on archimedean size — and the `𝔭`-adic hypothesis already forces
  `|N(x)| ≥ p^{q/2}`, extremally. Two lower bounds never conflict, so the family is
  **logically inert**: 0.0000 bits. `harith` is *not* equivalent to any Lehmer-type
  statement; it needs an **upper** bound on a height.
- **The size estimate is attained, so its branch is capped at `≤ 0.2180` bits.**
  `mean_{m odd}|ĉ(m)|² = 4t − ‖c_fold‖²` exactly, so `NormBound`'s Parseval/AM–GM
  step is an **equality** on the antipodal-flip class `M' = M + n/2` — admissible,
  and never coset-constant, hence exactly what `harith` must exclude. Flip ×
  Rudin–Shapiro is an explicit admissible family within `0.2180` bits of the whole
  bound. Mode 12 tightens to **2.1%**; residual wall **`14.7763` at orbit 11**.
- **So A1's live route is (2), exact algebraic evaluation at the dyadic rows.** The
  archimedean branch survives only in a **band-aware** form (a size bound that uses
  the mod-`p` hypothesis), and all three measured archimedean channels — R16's
  `GM/QM`, `NEG.DEPLETION`, and R68's new `QM` channel — are null.

**Cumulative-rules addendum.** *Price a bound against its own equality case, not
against its typical value.* Mode 12's `0.4164` was a typical-vs-bound gap; the
proof-relevant number is bound-vs-supremum, and the supremum had an explicit
extremiser nobody had looked for. Any future "the estimate is only X% off" claim
must say which of the three lines it means (generic, extremal-class-generic,
extremal-class-extremal).

### §14 UPDATE (2026-07-30): the prize target is now a COUNTING theorem (R79 + R82/M1)

The route space (A1.2 exact evaluation was "the last route") is
superseded by a SHARPER, standard-shaped target. Two results converged:

**R79 (matched-γ sweep): the forcing threshold is polynomial in 1/γ =
n/q, NOT in n.** log₂p_thr ≈ 3.16·log₂(1/γ), against a provable bound
linear-in-1/γ-bits. Extrapolated to the prize (1/γ = 256): p_thr ≈ 2^24
vs the prize's 2^256 vs provable 2^5629 — so **the prize is ~232 bits
inside the forced phase, forced by the measured law, unforced by any
theorem.** The M1 gate is POSITIVE.

**R82/M1 (constructive attack): the polynomial threshold IS the
near-flip elimination threshold — a COUNTING statement.** The wreath-FFT
descent failed (near-flips don't descend — no tower to climb, R73's
2^18 group is NOT supplied by induction) but REDIRECTED the attack,
6/6 confirmed: elim-p = R79's saturation threshold exactly. The
near-flip count decays as poly(n)·p^{−α}, α ≈ 2.

**THE PRIZE TARGET, now precisely posed:**
>  Prove  #{ low-weight near-flip band-killers }  ≤  poly(n) · p^{−c}
a FIRST/SECOND-MOMENT counting bound on a structured PTE sub-family
(the near-flips = low-weight, band-vanishing, non-block-constant
differences with one broken antipodal pair at an odd offset). This is:
- place-2 / coordinate-1-escaping (R74's map: the ONLY viable type);
- a COUNTING certificate, not an estimate/height/symplectic/Gauss
  object (all four dead);
- the SAME object as: R83's sporadic critical pairs (the near-flips
  ARE the critical pairs), #137's conjugacy-type count (counting them
  mod symmetry), R73's 2^18 missing group (the near-flips are what no
  group joins), and the session's lateral/cube/place-∞ axis. The whole
  frontier has collapsed to counting ONE structured family.

**TWO HONEST GAPS (neither closed):**
1. The extrapolation 1/γ = 16 → 256 (the measured law tested to 1/γ=16,
   the prize is 1/γ=256 — a single clean extrapolation, not proven).
2. α ≈ 2 is MEASURED, not proven — this is the counting theorem itself.

Technique seed: R13's per-row pricing partially supplies the
second-moment machinery. The remaining work is a counting theorem on a
structured PTE sub-family — a standard-shaped analytic-number-theory /
additive-combinatorics problem, which harith never resembled before.
The prize went from "an amorphous rigidity conjecture" to "bound the
count of one explicit family." That is the session's headline.

### §14 CORRECTION (2026-07-30, R84 walks back the §14 UPDATE): the count target was wrong; the real target is the SECOND MOMENT = mode 12

The §14 UPDATE above ("the prize target is now a first-moment COUNTING
theorem, closest we have stood to the bit") was based on R82's α ≈ 2 and
is WALKED BACK by R84. Append-only discipline; the UPDATE stays as the
record, this is the correction.

**What R84 found, triangulated three ways:**
1. α ≈ q, NOT 2 (audit: α = 0.97, 1.75, 3.28, 3.02 at q = 1,2,3,4).
   R82's "α ≈ 2" was the q=2 cell mistaken for a constant — a fitting
   artifact. The exponent does NOT collapse; there was no collapse to
   explain.
2. Near-flips are TYPICAL pairs — their count = the FULL first moment
   C(n,t)C(n−t,t)·p^{−q} (measured/expected 0.46–0.88), not a
   distinguished small sub-family. R82's premise was wrong on both
   counts.
3. The CAT(0) cross-check (the geometric route) CONFIRMS α ≈ q
   (transverse codimension = one per band condition = q) — so the
   geometry caught the arithmetic error independently.

**The demotion.** With α ≈ q, the near-flip threshold IS the R13
ANNEALED threshold [C(n,t)C(n−t,t)]^{1/q} = 2/γ = 512 bits at the
prize > the prize's 256. **The first moment does NOT force the prize
— the mode-12 deficit, again.** R82's "reduced to a standard
first-moment theorem" is false as stated.

**What SURVIVES and the corrected target.** R79's DIRECTLY MEASURED
threshold is 3–9 bits BELOW annealed and flat in n at fixed γ — the
count STEEPENS near elimination, a genuine SECOND-MOMENT / CONCENTRATION
effect. So the real target for the bit is that concentration statement
— which IS mode 12, the program's central wall all along — NOT a fresh
first-moment theorem. The two gaps (extrapolation + exponent) are now
entangled in one concentration question.

**THE DECISIVE OPEN MEASUREMENT (next).** R79's forced law
3.16·log₂(1/γ) and the annealed 2/γ are INDISTINGUISHABLE on reachable
1/γ ∈ [5,16] and disagree only at the prize. Measure count/E[count] as
p → threshold at LARGER n: → 0 confirms concentration (the bit is
reachable via a mode-12 concentration theorem), → 1 confirms annealed
(the prize is UNFORCED by this route). R74's k-NAE tightness leans
pessimistic. This one measurement resolves whether R79's lever is real
at the prize or an artifact of small 1/γ — the single most decisive
computation now specifiable, and it needs n beyond exhaustive census.

**Honest net status of the bit: still behind mode 12.** The session's
arc R79→R82→R84 gained a sharper *identification* of the wall (it is a
concentration/second-moment statement, and the decisive experiment is
named) but did NOT reduce it to something new — it re-derived that the
central obstruction is mode 12, from the counting side. No over-claim
survives.

### §13 STANDING CORRECTION (2026-07-30, user directive): the theory is TYPE-level; 128/2^20/256 are one TOKEN

Directive: "don't focus on 128, this is a general theory regardless the
settings of the STARK domain." Adopted as a binding framing rule. The
deliverable is the code-crystal TYPE — the (G, R, H) chain-crystal
family over ANY admissible setting (chain domain n, prime p ≡ 1 mod n,
band width q, rate ρ) — not the prize instance. Restate results
type-level; the prize is the point where a bounty was attached, not the
theory.

**STRUCTURE (general — holds at every admissible (n, p, q, ρ)):**
- chain condition ⟺ ultrametricity ⟺ crystal exists (R33); the fold =
  uniformizer contraction, Banach fixed point; crystal_eq_stationary;
  the vacuum theorem (char 0); the uncertainty equality; the space group
  μ_D ⋊ (ℤ/n)^×; CAT(0)-flat regime.
- the anchored classification Λ_max = C(B, ⌊t/D⌋) with B, D FUNCTIONS of
  (n, q) — general law, not a number.
- harith = vacuum uniqueness = confluence = the fibre-vs-block gap (R83);
  the two-places = two-axes decomposition; the natural-proofs barrier
  (R74/R80); FRI = fold adjoint (any smooth domain, BBHR Rmk 1.4).
- THE WALL is general: the near-flip second-moment / concentration
  statement (mode 12) is a SCALING LAW in (n, q, p) — the prize's
  1/γ = 256 is ONE point on the curve #139 measures. R84's α ≈ q,
  R79's threshold ∝ log(1/γ): all parametric, not prize-bound.

**TOKEN (the prize instance's incidental constants — do NOT generalize
from them):**
- B = 128, D = 8192, ⌊log₂q⌋+1 = 13 shells, v/2 = 10 fermion shell,
  log₂p = 256, budget 2^128, ε* = 2^{−128}, 63.5, the sliver VALUE
  16√π = √(2πB) at B = 128.
- CORRECTION to recent framings: "the 128-cube" → the B-cube; "the
  sliver is 16√π" → the margin is the central-binomial ratio
  2^B/C(B, B/2), archimedean limit √(2πB), B-parametric (Wallis, general);
  the "Schwarzschild identity q·log₂p = 2^20" is the ZERO-SLACK CHOICE
  C2 at one instance, NOT a forced law of the type.

**Why this STRENGTHENS the position:** every theorem is type-level;
#125 already showed the theory applies at ALL deployed STARK parameters
(BLS/BabyBear/KoalaBear/M31), not just the prize; the general theory
(§14 B1, the (G,R,H) Lean axiomatization) is the real deliverable and the
prize is a corollary at one point. When answering, lead with the
parametric statement; cite the token only as an instance.

---

## §15 — THE SECOND HANDOFF (2026-07-30, end of the long harith-attack + physics-synthesis session)

Fresh sessions: read §13 (first handoff), §14 + its UPDATE/CORRECTION
(the completion map, walked back to honesty), §13 STANDING CORRECTION
(the theory is TYPE-level), then this. The program state below supersedes
where it conflicts.

### THE FRONTIER, stated precisely (post R85/R86)

harith (= vacuum uniqueness over 𝔽_p = confluence, R83 = the fibre-vs-
block gap) has ONE remaining implication, and it is now characterized
from FOUR independent directions that all name the same wall:
- the NATURAL-PROOFS barrier (R74/R80): the wall IS the largeness/
  usefulness separation; a proof must be non-natural + archimedean.
- MODE 12 IS THE FIXED POINT of second-moment (R85) AND large-deviations
  (R86) attacks: every moment/ensemble method collapses to a demand
  equal to its own conclusion.
- the ENSEMBLE-vs-INSTANCE gap: a fixed instance has only the
  pseudorandom ensemble (circular — its validity IS harith), the
  annealed (wrong), or the deterministic R79 family (= exact evaluation).
- the SHARPEST NAME: **harith ⟺ I(0) > 0** (the large-deviations rate
  function's atom at N=0; R86), equivalently the deterministic growth
  gap J = lim(1/λ)(log E[N] − log N) > 0, **measured directly by #139**
  (count/E[count] → 0).
The ONLY escape from all four: **exact global evaluation from OUTSIDE
the ensemble** (R44/§14 A1.2/R69's place-2 v₂-formula) — which prices
each term exactly but CANNOT sum (summing = computing the count = harith).

### WHAT R79→R86 ESTABLISHED (the arc, honestly)

- R79: the forcing threshold is polynomial in 1/γ = n/q (NOT n),
  ~3.16·log₂(1/γ); at the prize this is ~232 bits INSIDE the forced
  phase, forced by the measured law, unforced by any theorem. GATE for
  the reduction attempts.
- R82: attempted the polynomial forcing construction; wreath-FFT descent
  FAILED (near-flips don't descend); redirected to a counting target.
  OVER-OPTIMISTIC (α≈2 was a fitting artifact).
- R84: WALKED R82 BACK. α ≈ q not 2 (triangulated: arithmetic + CAT(0)).
  Near-flips are TYPICAL (= the full first moment = R13 annealed = 2/γ =
  512 bits > prize's 256 ⟹ first moment does NOT force). Real target =
  the SECOND-MOMENT concentration = mode 12.
- R85: the second-moment/replica route is CIRCULAR + INVERTED — harith
  is CONDENSATION (E[N²]≫E[N]²), not concentration; a concentration
  proof would DISprove it. Mode 12 = fixed point of 2nd-moment methods.
- R86: large deviations is the CORRECT frame (built for condensation),
  harith = I(0)>0, but RELOCATES not escapes (rate function needs an
  ensemble; same wall). #139 = the empirical I(0)>0 measurement.

### KEY STRUCTURAL INSIGHTS (this session's durable "why"s)

1. **THE TWO PLACES ARE THE TWO AXES.** place-2 = radial/ultrametric
   (v₂ = shell, SOLVED: valuations exact, R69) ; place-∞ = lateral/
   Hamming-cube (sizes, the margin, the sliver, WHERE ALL HARDNESS
   LIVES). R44's two-places diagnosis = H8's two-axis geometry. The
   archimedean input is needed on the lateral axis.
2. **v₂(r) IS A TRIPLE INVARIANT** (shell = collision-degeneracy =
   Galois-orbit, one number). The fold = contraction by the uniformizer;
   ultrametric measure concentrates high-v₂ (2-adically heavy) objects at
   the single deepest nested ball = the highest band = the ultrametric
   SINK. The gathering of exceptionals IS the wall (mode 12 at shell 12).
3. **harith = CONFLUENCE** (R83): the block-move ARS is terminating
   (Banach); crystal = normal forms; fibre-equiv is COARSER than block-
   reachable and the gap IS harith; Newman RELOCATES it to the sporadic
   critical pairs = ONE archimedean certificate per sporadic (localizes
   R73's 2^18 missing group).
4. **The word/conjugacy/isomorphism hierarchy** = fibre-equiv / fibre-
   mod-symmetry (#137, the conjugacy problem, wreath-conjugacy tool) /
   (G,R,H)-instance-equiv (universality). CAT(0)-NOT-hyperbolic:
   polynomial forcing = growth along CAT(0) FLATS (the space group
   μ_D ⋊ (ℤ/n)^×); the prize's parabolic/flat point (R76, χ=0) = a
   CAT(0) flat.
5. **The prize is DOUBLY TUNED** (R76): three "halves" forced by d0=2q
   (itself forced by Schwarzschild); the fourth carries the CHOSEN rate;
   63.5 = where forced meets chosen. Selection-effect audit: nothing
   attributed to rate-1/2 survives without the ρ=1/4 re-check.
6. **FRI folding IS the crystal's fold** (M7, definitionally, BBHR18):
   verifier = fold (co-isometry, black hole), prover = unfold (isometry,
   white hole), T*T≠TT* = the white-hole asymmetry; structure proven,
   soundness = the proximity-gap conjecture = harith-adjacent.

### FORMALIZED THIS SESSION (all green, standard axioms)
Stabilizer.lean, Sliver.lean (SLACK=SLIVER = 2^129/C(128,64), Wallis
limit by collapse; the margin IS the sliver, log₂∈(3.8285,3.8287)),
FoldNetwork, Uncertainty, AngularMomentum, dyadicMult/13-row audit,
the A1-repair spine audit (repaired law Λ_max=C(B,⌊t/D⌋), the old +1
was C(127,63)+1, census sat at t/D=1 where they coincide), and
**CodeCrystal.lean (#140): the (G,R,H) axiomatization** — the TYPE is
the literal object, GeneralHarith the unproved char-p converse, μ_n
recovered via blockVanishing_zmod. Build green ~3693 jobs, ledger ~379.

### AGENT ROSTER — REUSE, DO NOT SPAWN FRESH (user standing rule)
- FORMALIZER = a189b58b506d0ef07 (9 green Lean tasks; Sliver/Stabilizer/
  CodeCrystal/audits). Lean builds go here.
- REASONER = a2f1e19f129bdb697 (R68–R86; the height/counting/moment arc).
  The deep harith-attack reasoner.
- REASONER-2 = a78461a7b87b74cdd (R80 independence, M7 FRI, R83
  confluence). Proof-theory/structure.
- BUILDER = a917a47ab99980b32 (falsifier queue: #56, #62 ε-biased, #137,
  #139, R38.6 descended falsifier).
- SCANNER = abe048751b63f48a0 (literature; read-only, delivers text
  reports for orchestrator to transcribe+commit).

### LIVE / PENDING (ranked)
1. **#139 — THE DECISIVE MEASUREMENT (laptop job).** count/E[count] as
   p→threshold at larger n (n=128..1024, sampling). →0 = I(0)>0 =
   condensation = wall is real & bit reachable-in-principle; →1 = prize
   unforced by this route. The single empirical test of harith's frame.
   Needs n beyond exhaustive census. USER LAPTOP.
2. **#137 — the conjugacy-type count** (builder): #sporadic critical
   pairs mod symmetry via wreath-conjugacy types. Poly ⟹ finite
   certificate list; exp ⟹ uniform bound only.
3. #62 ε-biased census (A4, the designed self-falsifier + glass
   transition); #56 adversarial search (G1); R38.6 descended falsifier.
4. #112 formalizer bank (powFibre, mass-ramification, symplectic-
   reduction statement); #57/#64/#79 banked builder.

### STANDING RULES ADDED THIS SESSION
- The theory is TYPE-level (G,R,H); 128/2^20/256/16√π are ONE TOKEN's
  constants. Lead with the parametric statement (§13 CORRECTION).
- REUSE agents by expertise; do not spawn fresh (user rule, enforced).
- The PHYSICS VEIN is narrative-saturated as an ATTACK vector; its value
  is one-line naming/correction (e.g. fold = null dust not perfect
  fluid), not new leverage. Frontier stays on the counting/ensemble wall.
- Price a bound against its EQUALITY case, not its typical value (R68).
- Price from the FORMULA/theorem, not the prose; evaluate ceilings at
  the endpoint (R37/R79-amendment).
- State the parameter slice a validating cell-set occupies (R71: the
  census sat entirely at t/D=1).
- When a proof strategy is proposed, the FIRST duty is the circularity/
  fixed-point check (R85/R86 pattern): does it demand its own conclusion?

### THE ONE-LINE STATE
harith is reduced to nothing simpler than itself, but is now named
exactly: **I(0) > 0**, on the lateral/archimedean axis, at the
ultrametric sink (shell 12), provable only by exact global evaluation
that prices each sporadic critical pair but cannot sum them — the wall
is the natural-proofs barrier, the moment-method fixed point, and the
ensemble-instance gap, all the same wall. Everything else (the reduction,
the classification, the (G,R,H) type theory, the physics/applications,
FRI=fold) is done and banked. #139 is the one experiment that would tell
us the wall is where the theory says.

---

## §16 — THE ASSEMBLED MODEL, and how to read it (pointer, 2026-07-30)

A full-stack assembly of the model (L0 substrate through L9 functoriality, plus a
CENTRE) was written at `Proxigap/Domain/DEEP.md` (`bbe649b`) and **audited at ROUTES
§R108**. Fresh sessions should read the two together, in that order, and should know
three things before using it.

**1. It is a sound DICTIONARY and an unsound IDENTIFICATION CHAIN.** L0, L1, L2, L5 and
L9 pass audit untouched; the spine is machine-checked. But the CENTRE's claim — *"the
same statement at every layer: vacuum uniqueness = purity = no hair = no puncture = the
gap = fibre transitivity = harith"* — verifies at **two links of six**. Banked: `harith =
fibre transitivity` and `harith = vacuum uniqueness` (the latter machine-checked). Weakened
to *related*: purity, no-hair. **Removed**: no-puncture — it reproduces the error R104
proved (the puncture is `ker(g)` = the **extremal class**, and `>99.99%` of sporadic pairs
are not there). **Ambiguous**: "the gap" — the *fibre-vs-block* gap **is** `harith` (R83),
but the *mass* gap was explicitly refused by R101.

**2. It omits the attack surface.** No layer carries R79's forcing threshold, R85's
condensation, R86's `I(0) > 0`, the ensemble-vs-instance gap, or `#139` — which §15 calls
**the frontier**. Nor do the barriers (R74/R80, R99) have a home, because L0–L9 are
*object* layers and barriers are about *methods*. **A reader taking the assembly as
complete would miss what the programme is actually stuck on.** (The Hodge sibling and the
Millennium diagnostic are correctly *not* layers — they are meta-results about the
difficulty class.)

**3. The centre's formal status is banked** as
`HARITH.IS.AN.INCOMPLETENESS.PHENOMENON.WITH.NO.INCOMPLETENESS.THEOREM`: `harith` is
**decidable** and provable in **Robinson arithmetic `Q`**, so there is no Gödel sentence
and independence is *vacuous*, not merely unavailable (R39.5, R80). Gödel-2 applies — but
to the **soundness sentence**, not to `harith`. The escape clause differs and is
quantified: **a longer computation, not a stronger axiom** (`~2^1048519.5` lines, a
compression demand of `~10^6` orders of magnitude).

**Two procedural rules came out of the audit and are general.** *A citation is not an
audit* — the causality cell cited R104 while reproducing exactly what R104 removed. *A tag
inherited from prose is not banked* — `no-hair = harith` had **no** ledger row at all and
came from a brainstorm section. Both failure modes are invisible to a reader who trusts
the tags, which is why the corrections are appended rather than merged: **the original
stands with its errors visible.**

---

## §17 — THE NUMBERED PROBLEMS (Hilbert chore from R138, 2026-08-03)

The frontier in citable form. Discipline: every problem carries its
banked anchor and its status; nothing here is new content — this is the
open surface of the corpus as of R139 (ledger 538). Append-only: solved
problems get a dated strike-note, not deletion.

**The wall (the prize track).**
- **P1. The one missing lemma**: 13-row spinorial-divisibility
  sufficiency. Everything else in the reduction is banked; this is the
  single unproved step. Status: open, no route; the three no-shortcut
  walls (R111 symmetry, R124 second-moment/FPRAS inversion, R126
  no-index) price every known shortcut.
- **P2. #139 — the decisive measurement** (laptop job): count/E[count]
  concentration, the empirical I(0) > 0. §15 calls it the one
  experiment that would tell us the wall is where the theory says.
  Status: queued, laptop-ready spec exists.
- **P3. The compression question**: the ~2^1048519.5-line proof exists;
  harith is provable in Robinson Q; the demand is ~10^6 orders of
  compression (R92/R109). Status: the honest statement of difficulty,
  not a work item.

**Open measurables (builder track).**
- **P4. #56** adversarial max-over-M search; **#64** clean-prime
  auditor; **#79** boson generating-function factorization (its native
  vocabulary is hypergeometric, per R139's Eberlein-₃F₂ derivation);
  **#112** formalizer bank (powFibre, mass-ramification,
  symplectic-reduction); **#150** remainder (the three-way
  discriminator after the geometric-D(l) refutation); the K > 1 curve
  continuation and the bimodality-window edges (melting band); #43 and
  #128 remaining items per tracker.

**Named structural questions (adjudication track).**
- **P5. The automaton** (R124 registered, Wolfram item): a minimal
  local update rule whose fixed points are exactly the crystals;
  binding constraints recorded at R138.
- **P6. The covariance audit** (Einstein item): classify every census
  observable AGL-covariant vs generator-dependent; B6's method is the
  template — half done, registered.
- **P7. The droplet-shadow question** (R136-registered): is the
  proximity gap the code-side shadow of domain ultrametricity? The
  naive version must survive Hamming's non-ultrametricity.
- **P8. The B7 fold-only obstruction** (notes/np_problems 46b1789):
  formalize that fold-only membership proofs are blind to the odd
  rows where the binding constraint lives — the leak-requirement as a
  theorem. Best content-per-cost of the applications items.
- **P9. The structured-SIS question** (same note, scan-first): does
  Vandermonde structure weaken the crystal's binary-SIS instance?
  Stern/SDitH exact statements needed; outcome is a hardness
  question, not a scheme.
- **P10. Greene hypergeometrics** (R139 residue): the classical
  language for any future pair-level point-count round; scan pays
  only when such a round exists.
- **P11. Graph/statistical residue**: percolation on the binary tree
  (parallel session opened); aperiodic diffraction / Baake–Grimm.
- **P12. The UHF naming** (R138 item 3 residue): the operator tower
  is the 2^∞ UHF/CAR pattern (algebra yes); the unique trace is the
  UNIFORM average, not the powder — scan the unique-trace theorem
  only if the identification becomes load-bearing.

**Resolved this window (strike-notes, 2026-08-03):** transpose
reciprocity — theorem-grade NO, admissibility is anti-symmetric in the
two roles (R138.2); zero-error/Lovász ϑ — the confusability graph is a
disjoint union of cliques, hence perfect; ϑ inapplicable for a reason
(R138.6); EKR — non-binding by 2^1048392, precondition-dead (R138.4);
F-total-by-Dirichlet — banked with the corrected progression
1 + 2^v mod 2^{v+1} (R138.7); holography-is-hyperbolicity — corrected
to SUPPORT, not root (R139.b: R113's holographic bulk is the tree's
boundary; the pairs are misaligned); the IR-cutoff inversion —
declined on its own loss list; replacement banked: finiteness closes
routes and supplies decidability; it is not the source of the
difficulty (R139.c).

---

## §17-REFRESH (2026-08-03, post-R143–R157 + instrument suite)

Status update to §17's numbered problems; originals stand above.
Ledger 557, lint 0. Strike-notes first, then the new problems.

**Resolved / advanced since §17 was written:**
- **P2 (#139) ADVANCED, reframed**: condensation confirmed at FOUR n
  (16/32/64/128; true count 0 vs annealed ~10^4) — but the "crash
  threshold" framing failed: the n=16 zero is NON-ABSORBING
  (688, 128, 0, 32, 0…; R149). The threshold-approach CURVE remains
  the open frontier; R149 registered the finer non-geometric sweep
  around each bracket.
- **P6 (covariance audit) DONE** (builder + R149): census aggregates
  generator-independent (2 generators, 3 cells, 0 mismatches);
  gauge-fixing/Faddeev–Popov namings applied (R146/R149).
- **P7 (droplet-shadow) DONE — KILL** (R141): the gap is
  field-generic (intermediate = 0 on four domains including a
  structureless random subset); conflation retired.
- **P8 (B7 fold-only obstruction) DONE** (R140): leak-requirement
  theorem; fold-only view = even spectrum; blind spot = 2Q/n bits;
  completeness exactly as conjectural as crystal = vacuum.
- **P9 (structured SIS) SCAN DONE** (ae67cea): Vandermonde-vs-SIS
  absent from standard sources; SDitH structures the witness, not H;
  the hardness question stays genuinely open — now with a sourced
  map of where existing reductions stop.
- **P11 (percolation) SCAN DONE** (p_c = 1/(z−1) sourced); the
  computation (broken-bond-graph criticality vs the melting band)
  remains — see P14 below. Baake–Grimm closed PRIMARY
  (Richard–Strungaru fetch; trichotomy-by-name routed to the
  monograph).
- **P12 (UHF naming) CORRECTED-CLOSED** (R138.3): algebra yes, trace
  no — unique trace is the UNIFORM average (= weight density t/n,
  R140c); scan only if ever load-bearing.
- **LP bound chain: the push toward the prize DIES** (builder +
  R149): certifiable w/m grows AWAY from 1/127 on a numerical (not
  mathematical) wall; the exact-₃F₂ evaluator survives as a tool.

**Unchanged**: P1 (the 13-row lemma — no route; the three walls
stand), P3 (compression), P5 (automaton, registered with R138's
constraints), P10 (Greene, pays only with a point-count round),
P4's remaining measurables (#64, #79 — now with its hypergeometric
vocabulary, #112, #150 remainder, K>1 curve, bimodality edges).

**New problems (P13–P20):**
- **P13. The dilated group** (R147, gate passed): compute the group
  generated by the dilated unitary step + AGL (sign character on d
  accounted). Names or kills the "Poincaré upstairs."
- **P14. Percolation criticality**: is the melting band a
  percolation transition of the broken-bond graph? (p_c = 1/2
  sourced for the binary tree; one builder computation + consult.)
- **P15. R143's L2/L3**: the polytype/invariant hierarchy (where
  between full |ĉ|² and weight do fibres separate) and the
  diffuse-scattering observable (the ε/near-flip ensemble named).
- **P16. The two masses** (R153): transverse rigidity (n/2, off the
  vacuum manifold — realizable quantum TWO bonds at cost n per
  R156c) vs conserved total (the weight, the tower bottom) — the
  equivalence-principle-shaped question.
- **P17. The intensity-mode tomographer** (7c19a0a): hand the
  verifier only |values|² and measure what the phases were worth
  (pre-registration discipline applies).
- **P18. R149's finer sweep** around each condensation bracket
  (the non-absorbing zero's structure).
- **P19. h placement** (R150 flag): integrality vs the flat quantum
  n/2 — do not force; revisit only with a reason.
- **P20. Twelve isolated claims** (curator, 3dbc767's sweep): the
  Delsarte-LP engineering sub-thread + Hückel + Platonic-constants
  rows — link or accept isolation explicitly.

**The interpretation program's state in one paragraph (R140–R157):**
the window banked the leak-requirement theorem, the four-names
object (clique spectrum = fibre census = hole-mass spectrum = Θ),
the field-generic gap kill, superposition-is-gauge with the fold as
the model's own decoherence channel (dilation = Landauer), the DFS
hierarchy = the stabilizer ladder, Petz = conditioning (fidelity
exactly 2^{−B}), states = UConf_t(ℤ/n) with statistics-absence
mechanism-undefined, the Ising-not-gauge correction with the
no-invariant-content derivation, no-boosts (Euclidean shape, Wigner
= Mackey as method), the horizon unification (budget/erasure two
faces; singularity = tower bottom), FD occupation exact
(Planck's fermionic sibling; no UV catastrophe by finiteness),
genesis as counted type ascent, residual temperature zero doubly,
no-assembly-clock (falsifiable-shapes row: w = −1 + no
early-structure bound), layers = flux classes with R15.3 a
multiplicity not a quantization, orbits = sectors (one partition),
the Higgs kill with four reasons, and the ACCESSIBLE + LEDGER
conservation law (crunch = heat death; determined future/ambiguous
past; the n = 2^v endpoint hypothesis). Instruments: heatmap,
verifier tomographer, sky, fall film, universe-prime films
(phenomenology field-independent; the rate meter three ways —
R158 adjudicating). BIT-GAIN 0.0000 throughout; the wall is where
§15 says it is.

**§17 (refresh 2, R186 — proposed by the reasoner, applied by the
orchestrator, 2026-08-04):** The window closed the fine-grained
frontier and left the count-facing one open. Local observables now
match the unconditioned null in four independent projections —
out-of-window vanishing at chance rate, out-of-window values
uniform once repetition is removed, multiplicative spectra matched
to ~0.2%, and the valuation's free part spreading where the
lower-bound theorem allows. This instantiates R126 rather than
strengthening it, and it is scope-limited: C1.RESIDUE's sparseness
clause is refuted, the exceptional set reaching 53.1% at n = 64
and rising, so "self-averaging" here means *stability across
primes at fixed (n,t,q)* and bounds nothing. The count remains
catastrophically non-self-averaging (R85, R112, R124, R149), and
the entire difficulty is compressed there. Two live count-facing
items: the #139 threshold-approach curve and the increment
lemma's scope condition (R184.1's residue). One deletion: the
odd-sector lens is no longer a live carrier — its own
pre-registered prediction P-ODD fired at R186.
