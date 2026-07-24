# The periodic table of information crystals

*2026-07-23, machine-algebra thread, answering the user: "i am particularly interested in
a potential information crystals 'periodic table'." Produced by an 8-agent workflow
(wf_a790e0ad-b75): 6 Opus research clusters (prior art, tenfold way, arithmetic table,
materials table, ordering invariant, Mendeleev criteria) + 2 adversarial judges. Fact
judge: PASS — every arithmetic claim independently recomputed, 0 mismatches. Design
judge: approved only after corrections; all applied below and marked ⊳. Rendered
companion: tex/periodic_table_information_crystals.html.*

## 0. The verdict up front

> **RETHINK (2026-07-24).** There is exactly ONE exact **splitting chart** in this
> project — Part I's arithmetic chart of μ_n ⊂ F_p^×, n = 2^k — and "**periodic
> table of information crystals**" is a pedagogical **alias** for that chart, not a
> claim that we discovered a new clustering of primes. Columns / densities / `f` are
> classical Chebotarev–Dirichlet (+ STARK "FFT-friendly" folklore for the noble
> columns). What the chart *adds* is the chemistry atlas: `(ε,t)` fingerprint,
> chemistry-vs-mass, noble trichotomy as one structure, exceptional placement,
> isotope reading. See `periodic_table_meaning_and_lean.md` §0.

The chart passes the two load-bearing Mendeleev *criteria* — an exact ordering
invariant and an exact recurrence law — as theorems, not observations (Artin
reciprocity of an abelian tower). That does **not** make it a new Mendeleev table of
primes. The crystalware side does NOT get a periodic table: ⊳ it ships as "the
crystalware organ grid" (a licensed catalog in Mendeleev FORMAT), because the scorecard
(§5) shows it fails both load-bearing criteria, and calling it a periodic table would be
the layout-gimmick move its own prior-art report documents (Constable 2019).

⊳ And the punchline survives judging only in corrected form: **neither side has a
Moseley Z.** Both carry an exact discrete classifier plus partial continuous orders.
The one real asymmetry: the arithmetic classifier is DERIVED (a theorem forced by
(ℤ/2^k)^×), the materials taxonomy is IMPOSED (empirically licensed). "The exact
classifier is a theorem in arithmetic and only a taxonomy in materials."

## 1. Three senses of "periodic" (pun guard, mandatory ⊳)

(i) **The object is periodic**: μ_n is literally a cyclic group of periods — the
crystal's translation lattice. Movement I's subject, not a table property.
(ii) **The law is periodic** [THM]: every symmetry property of the crystal recurs as an
exact function of p with period 2^k. This — and only this — is the Mendeleev-law analog.
(iii) **The format is Mendeleev's**: rows/columns/gaps as organization. All that Part II
borrows, at [ANALOGY] grade.
These are different facts; merging them silently is the gimmick failure mode. Template
for keeping them apart: the tenfold-way NO-BRIDGE (§6) — shared powers-of-two clocks are
coincidence, not a bridge.

## 2. Table A — the exact periodic table [THM/EXACT/MEASURED throughout]

**Axes.** Element = residue class of p mod 2^k (column); row = k; isotope = an
individual prime in the class; abundance = Dirichlet density 1/φ(2^k) = 1/2^(k−1) per
odd class [THM Dirichlet] (measured: p≡1 mod 128 → 0.01522 vs 1/64 = 0.01562).

**Periodic law [EXACT].** f = ord_{2^k}(p) (the spine), the G1–G4 class, and the
C_n→D_n dihedral twist at p ≡ −1 depend on the residue class ALONE. Size enters only
melting-curve constants via log p — the isotope-mass analogy (same class = same crystal
symmetry; different size = different melting temperature).

**Fingerprint theorem [THM] ⊳ (renamed from "atomic-number theorem").** For k ≥ 3,
(ℤ/2^k)^× ≅ ℤ/2 × ℤ/2^(k−2) = ⟨−1⟩ × ⟨5⟩. For odd p let a = v₂(p−1), t = v₂(p²−1),
ε = p mod 4. Then

    ord_{2^k}(p) = 1 if k ≤ a,  else 2^max(1, k−t+1).

Exactly one of v₂(p−1), v₂(p+1) equals 1; ε picks the heavy side (a = t−1 if ε=1,
a = 1 if ε=3). So (ε, t) fixes ord_{2^k}(p) for EVERY k — the whole column trajectory.
Proof: lifting-the-exponent for 2 — v₂(p^(2^j)−1) = t + j − 1 for j ≥ 1. Verified 0
mismatches, all odd p < 10^5, k = 3..20; fact judge independently recomputed (p < 10^4,
k ≤ 16, plus trajectory uniqueness on 23 (ε,t)-classes), 0 mismatches.
⊳ (ε,t) is an exact CLASSIFIER, not an atomic number: non-injective (168 primes < 10^5
share (1,3)). The total order ("mass axis") is p itself.

**Row descent = column bifurcation [EXACT].** Each class mod 2^k splits into two mod
2^(k+1) — the table's columns form a binary tree, structure Mendeleev never had. Rules
(0 mismatches, p < 10^5, k = 3..19; judge re-verified):
- Per prime: f doubles from row k to k+1 iff k ≥ τ, τ = t−1 (ε=1) or t (ε=3). The
  naive rule τ = max(v₂(p−1), t−1) is WRONG — 12,500 counterexamples.
- The f=1 class always splits into one f=1 child and one f=2 child: the deployed FFT
  column perpetually sheds a circle child.
- An f≥4 class: both children double. An f=2 class: both children equal — either the
  terminal doubler (→ two f=4) or the p ≡ −1 survivor (f=2 forever).

**The two noble columns + anomaly rule.** P(t ≥ T) = 2^(3−T), E[t] = 4 (measured
E[t] = 3.997 over 9591 primes). The two extreme columns are exactly the ones hosting a
native evaluation crystal: p ≡ 1 mod 2^k (f=1, deployed FFT/NTT domain, C_n) and
p ≡ −1 mod 2^k (f=2, circle domain in F_{p²}, dihedral twist). Hosting μ_{2^k}
multiplicatively REQUIRES the p≡1 column, so large-t/ε=1 is NECESSARY for an
exceptional-prime candidate; the flagship n=32 family {1217, 1249, 2113, 2273, 2657}
are all p ≡ 1 mod 32, t = 6–7, deep in the hosting column. [NO-BRIDGE] "large t =
exceptional" is false as an iff — exceptionality is a further resultant condition.
⊳ Scorecard grade: the exceptional primes are PLACED by the table, NOT YET EXPLAINED
from the invariant (the honest gap vs Moseley explaining Te/I).

**A genuine Mendeleev anomaly [MEASURED].** Size-order misranks chemistry: p=17
(tower height 4) precedes p=19 (height 1); likewise 5<7, 41<43. The fingerprint
resolves these exactly as Z resolved Ar/K, Co/Ni, Te/I.

## 3. The atomic-number problem (both sides, honestly)

Materials side: no single invariant is total AND meaningful — and the reason is
structural, our own group/idempotent dichotomy. Landauer multiples are ill-defined
(boundary-dependent: DRAM cell vs access differ 10³; temperature-frame-dependent: the
RSFQ rank vs room-T devices FLIPS between the 4.2 K and 300 K floors). Barrier Δ in kT
is the cleanest storage invariant (Δ=40 → ~7.5 yr; Flash's 3.1 eV ≈ 120 kT) but is
undefined for DRAM (hence 64 ms refresh) and for every reversible organ; coherence time
covers only quantum memories; Q/loss covers only the group organs. Every candidate
covers exactly one lobe of the dichotomy. ⊳ Weak-sourced figures dropped per judges
(flash pJ/bit from a news site; unverified STT-MRAM fJ numbers — soften to "tens of fJ
at 77 K, simulated-only at 300 K" if ever needed).

Arithmetic side: the (ε,t) classifier is exact and chemistry-determining for the
2-tower [THM], but scale-blind (class (1,3) spans p = 5 to 69997 — identical chemistry,
melting scales apart) and non-injective. So the arithmetic side ALSO has a mass/Z split:
p orders, (ε,t) classifies, neither alone is a Moseley Z.

⊳ Corrected punchline (design judge, adopting the atomic-number report's closing form):
both sides are symmetric in KIND (exact discrete classifier + partial continuous
orders); the asymmetry is EPISTEMIC — derived theorem vs imposed taxonomy.

## 4. Part II — the crystalware organ grid ⊳ (never "periodic table")

Rows = state variable (mechanical/acoustic, spin, superconducting flux, atomic
transition, structural phase, charge, photon) — ⊳ row order is CONVENTION, not law (the
atomic row alone spans ~5 decades of quantum energy; no monotone energy axis exists).
Columns = 9 organs (transduce, clock, route, source/detect, compute-analog,
compute-digital, store-volatile, store-nonvolatile, certify). All 28 catalog specimens
placed; policy: one state variable per specimen, primary organ bold, secondary ghosted.

**The weak law, measured across the grid.** Store-nonvolatile, route, clock re-populate
in ≥5 rows (real recurrence). Store-volatile is a catalog-sampling gap, not a law
failure (EDSAC's mercury delay line 1949 and the photonic recirculating loop are
volatile stores). The one column that fails to re-populate BY LICENSE is certify.

**⊳ Licensed-out cells are LICENSES, not theorems (blocking correction).** The five
certify cells: certification is DEFINED as deciding exact F_p equality; analog readout
is finite-precision and probabilistic, so no analog substrate meets the definition — an
engineering/definitional license. ("Undecidable" deleted — misused computability term.)
RSFQ is exact-digital → its certify cell is EKA (buildable, unbuilt), not licensed out:
the certify organ runs wherever exact arithmetic runs. The photon×nonvolatile cell
carries [CONJECTURE/ANALOGY]: no rest frame → no static persistent bit; slow
light/cavities are bounded delay (volatile column); conversion to atomic excitation
EXITS the row — which is exactly why the atomic row hosts the quantum memories.

**⊳ Storage thesis, tag split (minor correction).** Monoid statement [EXACT, textbook]:
a symmetry group with no proper idempotent supports no write. Physical three-disjunct
thesis (broken symmetry | defect | barrier metastability) — catalog-grade empirical:
the structural-phase row realizes ALL THREE clauses at once (FeRAM broken inversion,
GST quenched barrier, RRAM/5D-silica defect); DRAM is the proof-case exception; in the
atomic row the classical law degrades honestly to host-only (defect site, coherence-
limited state: NV 63(2) s, Eu:YSO ~6 h).

**Eka cells (closest lab attempt each):** EDSAC mercury store (Wilkes 1949); spin-torque
nano-oscillator (Kiselev et al., Nature 425, 380 (2003)); SQUID / Josephson volt
standard / flux annealer; EIT router; VO₂ oscillator; frequency comb (Hall/Hänsch);
recirculating optical buffer; GMR/TMR head; and the one forward-looking certify cell:
an RSFQ exact-digital prover [CONJECTURE].

## 5. The scorecard (criteria from the verified history)

Criteria: (1) ordering invariant (mass → Moseley's Z, 1913); (2) periodic law;
(3) predictive gaps — calibration: eka-Si → Ge (Winkler 1886; predicted 72 / 5.5 /
chloride bp <100 °C vs measured 72.63 / 5.32 / 86.5 °C), eka-Al → Ga (1875; ⊳ predicted
density 5.9–6.0, sources disagree; impure sample 4.7 flagged by Mendeleev, remeasured
5.91), eka-B → Sc (1879); (4) licensed anomalies (Te/I, Ar/K, Co/Ni resolved by Z);
(5) extension with principled revision (noble gases added 1894–98; ⊳ radon: discovered
Dorn 1900, isolated/characterized Ramsay–Whytlaw-Gray 1910; Seaborg's 1945 actinide
concept WAS a structural revision — allowed because same law, new predictions);
(6) deferred grounding (Bohr/Pauli/Madelung, with ~20 aufbau exceptions like Cr, Cu
that the theory licenses). Criteria 1–2 are load-bearing; a gimmick can decorate 3–6
but cannot fake 1–2.

Scores — Table A: 1 STRONG (p total order + exact classifier; no single Moseley
integer), 2 EXACT, ⊳ 3 "completeness, not vindication" (a new prime's cell is a theorem
entailment, unfalsifiable; the risky layer is C1 self-averaging [CONJECTURE] + the
exceptional census), ⊳ 4 "placed, not yet explained", 5 untested, 6 inverted (theory
arrives with the table — a strength). Organ grid: 1 FAILS (decisive), 2 weak, 3 mostly
retrospective, 4 its best axis (licensing), 5 trivial, 6 split. Verdict as §0.

## 6. The exemplar and the fence

**Tenfold way** — the one rigorous periodic table in condensed-matter information
physics: 3 discrete symmetries (T, C, S; T², C² = ±1) → exactly 10 AZ classes (PRB 55,
1142 (1997)) = Cartan's symmetric spaces; entries Z/Z₂/2Z/0 forced by K-theory; real
block periodic mod 8 (Bott), complex mod 2; a 0-cell is a proven no-go (Kitaev, AIP
1134, 22 (2009); Schnyder–Ryu–Furusaki–Ludwig PRB 78, 195125 (2008)); ⊳ diagonal-map
attribution: Kennedy–Zirnbauer (arXiv:1412.4808), building on Kitaev. It became a
search engine: TQC (Bradlyn et al., Nature 547, 298 (2017)) + symmetry indicators
(Po–Vishwanath–Watanabe) scanned 26,938 ICSD materials → 7,385 topological (>27%)
(Vergniory et al., Nature 566, 480 (2019)). Design lessons: few symmetry-derived axes;
recurrence as a theorem; one forced invariant per cell; empty cells are theorems; a
real table screens. [NO-BRIDGE] Bott periodicity (homotopy of Lie groups) vs our
2-adic multiplicative order: no functor, no shared invariant; the common powers-of-two
clock is coincidence — consistent with the corpus's retracted 2^k pun.

**Prior-art fence** (scope stamp: English web + abstracts; search-negatives, not
proofs). Nearest in subject: IRDS Beyond CMOS nano-information-processing taxonomy —
layered taxonomy by state variable, no grid, no organ index, no reversibility axis;
Nikonov–Young benchmarking (Proc. IEEE 2013, arXiv:1302.0244) — one FoM set, no table.
Nearest in method: topological-materials catalogues (symmetry-indexed, exhaustive,
wrong axis). Nearest genuine computing table: Idreos et al., "The Periodic Table of
Data Structures" (IEEE Data Eng. Bull. 41(3), 2018) + Data Calculator — generative and
predictive, abstract layouts not crystals. Also real: Fano-variety "periodic table of
shapes" (Coates–Corti–Kasprzyk); the finite-simple-groups table; Error Correction Zoo
(a zoo, explicitly not a grid). Gimmick test (Constable, ChemRxiv 2019): generative
axes / empty-cell prediction / position⇒properties. Verdict: no antecedent found in
our search for crystals × organ × reversibility × licensing.

## 7. Open questions (banked from the round)

- Mixed-radix n: is there a clean multi-prime analogue of (ε,t) (one fingerprint per
  prime q | n via CRT), and does the table extend or fragment?
- Exceptional-prime density WITHIN the hosting column (the census the table places but
  does not compute) — the "explain, don't just place" gap of scorecard criterion 4.
- A per-cell quantitative melting law: minimal log p for past-Johnson list decoding as
  a function of (ε, t, k) — would make the isotope-mass analogy quantitative.
- E[t] = 4 as "expected atomic weight": partition-function/entropy reading of
  P(t=T) = 2^(2−T) — [ANALOGY not yet bridged], flagged, not claimed.
- A temperature-invariant energy figure (entropy per bit in units of ln 2?) that would
  cure the RSFQ rank-flip and give materials a cross-temperature order.
- Can the materials organ classifier be DERIVED rather than imposed (a measurable
  invariant forcing group/idempotent membership)? That is the actual gap between the
  two sides.

## 8. Judge ledger (corrections applied, ⊳ throughout)

Design (blocking → fixed): forbidden→licensed cells, "undecidable" deleted; fingerprint
≠ atomic number (classifier; p is the order); three-senses paragraph mandatory; Part II
retitled organ grid; storage-thesis tag split; criterion 3 = completeness, criterion 4
= placed-not-explained; row order = convention; weak-sourced energy rows dropped.
Facts (all minor/medium → fixed): Kennedy–Zirnbauer attribution; Ga predicted density
5.9–6.0 (sources disagree); radon Dorn 1900 / Ramsay isolated 1910; STT-MRAM figures
softened/unverified; NV 3.7 K needs body-check (63(2) s confirmed); Si:P 35.6 s cite
Muhonen et al., Nat. Nanotech. 9, 986 (2014).

## References introduced (beyond corpus)

Kitaev, AIP Conf. Proc. 1134, 22 (2009) · Altland–Zirnbauer, PRB 55, 1142 (1997) ·
Schnyder–Ryu–Furusaki–Ludwig, PRB 78, 195125 (2008) · Kennedy–Zirnbauer,
arXiv:1412.4808 · Bradlyn et al., Nature 547, 298 (2017) · Po–Vishwanath–Watanabe,
Nat. Commun. 8, 50 (2017) · Vergniory et al., Nature 566, 480 (2019) · Idreos et al.,
IEEE Data Eng. Bull. 41(3), 64 (2018) · Constable, ChemRxiv (2019) · Nikonov–Young,
arXiv:1302.0244 · Kiselev et al., Nature 425, 380 (2003) · Muhonen et al., Nat.
Nanotech. 9, 986 (2014) · Moseley (1913) via NIST (2024) · Mendeleev predicted
elements (Ga/Sc/Ge predicted-vs-measured) · Seaborg actinide concept (1944/45) ·
Landauer, IBM J. Res. Dev. 5, 183 (1961) · Horowitz, ISSCC 2014 · corpus:
crystalware_catalog.md, von_neumann_algebra_map.md, general_crystal_theorems_G1-G4.md,
circle_ecfft_domains.md, FLAGSHIP_PROOF_LEDGER.md, storyline_three_movements.md.

## CORRECTION (2026-07-23, same day, measured): exceptionality is a TWO-noble-column phenomenon

§2's anomaly rule stated: "hosting μ_{2^k} multiplicatively REQUIRES the p≡1 column,
so large-t/ε=1 is NECESSARY to be an exceptional-prime candidate." This CONFLATED
multiplicative hosting (f=1) with exceptionality. The f≥2 check (experiments/
f2_exceptional_check.py, workflow wf_2a690104-61b, judge-verified with independent
reproduction) found exceptional conspiracies in the CIRCLE column too: at n=32, w=4,
f=2 primes q ∈ {17, 31, 113} carry conspiracy events with the DOUBLED valuation
signature odd(N) = q⁴ (= f·⌈w/2⌉ = 4; the f=2 analog of the f=1 family's p²), e.g.
N = 2⁷·31⁴, 2²·113⁴ — the census's original "all exceptionals are p≡1 mod 32" was a
CONSTRUCTION ARTIFACT (it mined only where μ_32 ⊂ F_p). Corrected statement: the
necessary condition is NOBILITY (p ≡ ±1 mod 2^k — either extreme column, each
hosting the crystal in F_{p^f}), and each noble column carries its own sporadic
exceptional family, the f=2 one more valuation-rigid (q⁴) and hence confined to
smaller primes. [NO-BRIDGE] on the iff is unchanged. Ceiling note (judge-corrected):
the archimedean ceiling at k=|supp f_D|≤16 is 32⁸ = 2⁴⁰ (an earlier 2³² figure is
empirically falsified — measured |R| up to ~2^34.9), so the f=2 window is q ≤ 1024;
exhaustive to 260, completion sweep of (260,1024] in
experiments/f2_ceiling_window_completion.py. Deployment safety unchanged: M31
(2³¹−1) sits far above the window at measured k. Scale fence: k ≤ 8 (m = 8) only;
nothing asymptotic.
