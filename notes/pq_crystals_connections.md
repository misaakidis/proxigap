# Information crystals and the NIST CRYSTALS suite: what connects, what only rhymes

*2026-07-22, PQ-CRYSTALS connections agent. Charge: investigate the connections between our theory
of information crystals and the NIST post-quantum CRYSTALS suite (CRYSTALS-Kyber / ML-KEM,
CRYSTALS-Dilithium / ML-DSA), verify against primary sources, and write a rigorous note. Seed:
`crystal_lessons_security.md` lesson 5 ("self-averaging IS the worst-case-to-average-case
reduction"). Companions read: `paper_terminology_policy.md` (Amendments 1–6), `pq_security_lens.md`,
`glass_reading_of_self_averaging.md`, `pte_bridge_and_pure_products.md`,
`pte_discriminator_predictive_tests.md`, `general_crystal_theorems_G1-G4.md`. Canon terms per
Amendments 5–6 (decimation step, layer, round, melting curve, condensate, exceptional primes,
quenched/annealed). Scope discipline: notes/ only. All external claims tagged; throwaway arithmetic
in scratchpad, not experiments/.*

*Tag key: **[VERIFIED source]** = fetched/confirmed against a spec or the primary literature this
session; **[COMPUTED]** = sympy/arithmetic this session (scratchpad); **[ANALOGY]** = a structural
correspondence, not a theorem on both sides; **[OPEN]** = flagged gap or unverified conjecture.*

---

## 0. VERDICT (read this first)

**The name collision is real and, unusually, load-bearing — but the deepest technical link is NOT
the one the name suggests.** Ranked:

**The three strongest confirmed connections.**

1. **Their NTT domains ARE our smooth 2-power domains μ_n ⊂ F_q^×, and Kyber's famous "incomplete
   NTT" IS our incomplete-splitting / residue-degree-f>1 phenomenon — exactly.** [VERIFIED source]
   + [COMPUTED] Kyber works in Z_q[x]/(x^256+1) = Z_q[ζ]/(Φ_512) with q=3329, and 3329−1 = 2^8·13
   has two-adicity **8 < 9**, so F_q contains μ_256 but not μ_512: x^256+1 factors into **128
   quadratics** (residue degree **f=2**), the incomplete NTT. Dilithium (q=8380417, v_2=13) and
   Falcon (q=12289, v_2=12) have enough two-adicity for **complete** splitting (256 and 512 linear
   factors, f=1). This is our delineation/splitting-degree axis (THE ROOT: `n | p−1` ⟺ complete
   splitting ⟺ Frobenius trivial on μ_n) instantiated in deployed cryptography. Kyber sits one
   decimation step short of a perfect crystal; Dilithium and Falcon are perfect crystals.

2. **Lesson 5 is a genuine structural alignment, and the ELOS/Peikert "provably weak
   instantiations" story is the missing half that makes it precise: their weak instances are their
   exceptional primes / defects.** [VERIFIED source] Ajtai/Regev worst-case-to-average-case
   reduction = self-averaging of the lattice ensemble; Elias–Lauter–Ozman–Stange (CRYPTO 2015)
   exhibit *provably weak* Ring-LWE instances whose weakness depends on the modulus q and the
   splitting/error geometry; Peikert (SCN 2016) proves that any instance satisfying the worst-case
   hardness hypotheses is immune, so the rings are not the culprit. In our vocabulary: **the
   worst-case reduction is self-averaging with a classified sparse family of exceptions
   (defects/exceptional primes); the weak instances are precisely the defects that fall outside the
   reduction's hypotheses.** This is C1's exact shape — quenched ≈ annealed up to a bounded,
   classified exceptional family — realized as a *theorem* on their side and a *conjecture* on ours.

3. **CRYSTALS = "Cryptographic Suite for Algebraic Lattices"; the collision with "information
   crystals" is meaningful, not coincidental — both names encode *lattice order + self-averaging*.**
   [VERIFIED source] Kyber is named for the Star Wars kyber crystal, Dilithium for the Star Trek
   dilithium crystal; the suite acronym is about algebraic lattices. Our crystal frame
   (`glass_reading_of_self_averaging.md`: μ_n is literally a 1-D lattice, the char-0 classification
   is a crystallographic restriction, self-averaging = no glass phase) and theirs both name the
   same two ideas. The paper should acknowledge the collision explicitly (§5 below; naming is the
   user's call).

**The honest gaps.**

- **The self-averaging analogy is a theorem THERE and a conjecture HERE, and the two ensembles are
  different objects.** [OPEN] Their reduction is between *lattice* problems (worst-case ideal/SVP →
  average-case Ring-LWE/SIS over a *fixed* ring, randomness = the LWE secret + error sample). Our
  C1 is over a *prime ensemble* (randomness = the prime 𝔭 at which the char-0 crystal is reduced).
  These are not the same disorder. A formal bridge would need their splitting-of-q dependence to
  interact with our splitting-of-p dependence — which the ELOS/Peikert axis shows it does
  qualitatively, but no theorem ties them (§3).

- **The exceptional-prime / resultant-discriminator machinery is scale-specific (n=32, w=4) and
  their primes sit outside its measured range or above its ceiling.** [COMPUTED] All three NIST
  primes are ≡ 1 mod 32 (split for μ_32), but Kyber's 3329 and Falcon's 12289 were in the census
  band [97, 20000] and measured **inert** (non-exceptional), and Dilithium's 8380417 is far above
  the n=32 heights ceiling (~11585), hence provably inert at that scale. Our exceptional-prime
  theory does not flag any of their primes as defective *at the scale we can compute*; at their own
  scale (n=256/512) the census is not run (§2).

- **Fiat–Shamir-as-quenching (lesson 7) stays out of the body.** No theorem stands under it; it is
  suggestive only, and this note does not upgrade it.

**Actionable.**

- **For the paper (related work):** cite CRYSTALS-Kyber/Dilithium as the deployed realization of
  "algebraic-lattice order + worst-case self-averaging," note that Kyber's incomplete NTT is a
  live example of our residue-degree-f>1 delineation, and position lesson 5 with the ELOS/Peikert
  refinement (self-averaging up to classified exceptions), not as a bare slogan. Draft language in §5.
- **For the Rust setup inspection (`rust/`, other agent's territory — flagged only):** the
  crystal-frame "run the resultant discriminator on the chosen prime at setup" (lesson 3) has a
  clean cryptographic precedent in the ELOS/Peikert hygiene rule. But the honest lesson from their
  literature is that the decisive hygiene is the *error geometry + worst-case hypotheses*, not the
  splitting type per se (§4). A discriminator-style NTT-prime check is a reasonable belt-and-braces
  addition, not a security-critical one.

---

## 1. STRUCTURAL: their rings, our domains, and Kyber's incomplete NTT = our f>1 delineation

### 1.1 The rings and their two-power domains [VERIFIED source] + [COMPUTED]

| scheme | ring | q | q−1 factorization | v_2(q−1) | largest μ_{2^v} ⊂ F_q^× |
|---|---|---|---|---|---|
| Kyber / ML-KEM | Z_q[x]/(x^256+1) = Z_q[ζ_512] | 3329 | 2^8·13 | **8** | μ_256 |
| Dilithium / ML-DSA | Z_q[x]/(x^256+1) = Z_q[ζ_512] | 8380417 | 2^13·3·11·31 | **13** | μ_8192 |
| Falcon | Z_q[x]/(x^512+1) = Z_q[ζ_1024] | 12289 | 2^12·3 | **12** | μ_4096 |

All three are prime moduli, all three primes verified prime [COMPUTED, sympy]. The defining
polynomial x^N+1 is the cyclotomic Φ_{2N} (Φ_512 for N=256, Φ_1024 for N=512): a **power-of-two
cyclotomic**, i.e. exactly the `n = 2^v` single-prime crystal of G1(b) where the Lam–Leung cone
collapses to the antipodal generator. Their rings are our purest crystals — no odd prime divides
the conductor, so there are **no mixed-radix (cube-triple) forms** of G1(c). [COMPUTED/derived from
G1]

The NTT is the Bloch–Fourier / DFT theory of that lattice (`glass_reading` §2): a scheme "commits
on a crystal by definition of a smooth domain." Their fast multiplication is our fold/decimation
structure read in the forward direction.

### 1.2 Complete vs incomplete NTT = complete vs incomplete splitting = f=1 vs f>1 [VERIFIED source]

The NTT is complete (splits x^N+1 into N **linear** factors) iff F_q contains a primitive 2N-th
root of unity, i.e. iff **2N | q−1**, i.e. v_2(q−1) ≥ v_2(2N).

- **Kyber: incomplete, f=2.** Needs 512 | q−1 (v_2 ≥ 9), has v_2 = 8. So μ_256 ⊂ F_q^× but μ_512
  ⊄ F_q^×: x^256+1 factors into **128 polynomials of degree 2** modulo q, and the NTT is a vector
  of 128 degree-1 polynomials. First primitive 256th root ζ = 17. [VERIFIED source: Kyber
  specification; the factorization x^256+1 = ∏_{i=0}^{127}(x^2 − ζ^{2i+1}) with ζ a primitive 256th
  root is the documented "incomplete NTT."] In our language the primes 𝔭 = (each degree-2 factor)
  have **residue degree f = 2**: the crystal is *incompletely delineated*, one decimation step short
  of full splitting. This is precisely our residue-degree-f>1 / incomplete-splitting object (THE
  ROOT §1; the delineation theorem's narrative form).

- **Dilithium: complete, f=1.** v_2 = 13 ≥ 9, so 512 | q−1; x^256+1 splits into **256 linear
  factors** x − ζ^{2i+1}, ζ = 1753 a primitive 512th root; a fully-splitting 8-layer NTT (log_2 256
  = 8 decimation steps). [VERIFIED source: FIPS 204 / Dilithium spec.]

- **Falcon: complete, f=1.** v_2 = 12 ≥ 10 (need 1024 | q−1), so x^512+1 splits into **512 linear
  factors**. [VERIFIED source: Falcon parameters; q=12289, N=512.]

**The mapping onto our objects is exact.** "Number of NTT layers actually available" = "number of
decimation steps to full splitting" = log_2(order of the 2-power group present). Kyber deliberately
stops one step short (8 available layers = μ_256, vs the 9 that μ_512 would give) — a *perfect
crystal minus one decimation step*, and correspondingly its bad-locality lives in degree-2 residue
fields rather than in F_q. Dilithium and Falcon are *perfect crystals* (complete splitting = trivial
Frobenius on the domain = the maximally-difficult, disorder-free regime of THE ROOT). [ANALOGY→exact:
the identification f>1 ⟺ incomplete NTT is a literal equality of the same arithmetic object, not a
metaphor.]

**Why Kyber does this (their reason, our reading).** Their reason is engineering: a smaller q (3329
fits in 12 bits) with only 256th roots still gives fast base-multiplication of degree-1 remainders,
and the choice was later shown not to require 2N | q−1 at all. [VERIFIED source: Kyber spec /
implementation literature.] Our reading: the incomplete NTT trades one decimation step of the melting
tower (G4) for a smaller modulus; the arithmetic core still lives on a 2-power crystal, just one
that is delineated to depth 8, not 9.

---

## 2. DEFECT/EXCEPTIONAL: do their primes register as defects under our inspection?

### 2.1 Cyclotomic pair-resultants at 2-power level carry NO odd prime [COMPUTED]

The exceptional-prime signature is the monoprime-saturated resultant N = Res(Φ_n, f_D) = ±2^a·p^{⌈w/2⌉}
with p the sole odd factor (`pte_bridge_and_pure_products.md` §2). The *odd* prime in that pattern
must come from a nontrivial block-free ±1 configuration f_D — it does **not** come from the
cyclotomic lattice itself. Verified directly [COMPUTED, sympy]:

| resultant | value factorization |
|---|---|
| Res(Φ_512, Φ_256) | 2^128 |
| Res(Φ_512, Φ_128) | 2^64 |
| Res(Φ_1024, Φ_512) | 2^256 |
| Res(Φ_512, Φ_32) | 2^16 |

All 2-power cyclotomic pair-resultants are **pure powers of 2** — no odd prime appears. So the NIST
primes q (all odd) **cannot** arise as anomalous divisors of cyclotomic pair-resultants; the "N =
2^a·p^k monoprime pattern" question is entirely a question about block-free configurations f_D on
their domain, not about the ring's cyclotomic arithmetic. Their primes are also **unramified** in
Q(ζ_512)/Q(ζ_1024) (they do not divide the conductor 512/1024, which is a power of 2) — no
ramification defect. [COMPUTED/derived]

### 2.2 Where the NIST primes sit relative to our (n=32, w=4) census [COMPUTED]

Our exceptional-prime family {1217, 1249, 2113, 2273, 2657} is an n=32, w=4 phenomenon, and the
census (`pte_discriminator_predictive_tests.md`) showed it is **bounded-p**: extinct beyond ~3169
(m=10), with the heights ceiling |Res| ≤ (2k)^{n/4} = 16^8 permitting conspiracy primes only up to
~8192–11585. All three NIST primes are split for μ_32 (≡ 1 mod 32), so they are *admissible*
candidates, and:

| scheme | q | q mod 32 | in census band [97,20000]? | census/ceiling verdict at n=32,w=4 |
|---|---|---|---|---|
| Kyber | 3329 | 1 | yes | **inert** (band measured all-diagonal; no fresh colliders) |
| Falcon | 12289 | 1 | yes | **inert** (measured; also above m=10 extinction 3169) |
| Dilithium | 8380417 | 1 | no (beyond band) | **provably inert** (≫ ceiling ~11585) |

[COMPUTED, residues + ceiling this session; census results from `pte_discriminator_predictive_tests.md`
§1, MEASURED there.] So **none of the standardized primes is an exceptional prime at the one scale we
can inspect.** Note 3329 sits just above the m=10 extinction (3169) and inside the permitted-but-empty
zone — a nice illustration that "admissible by the ceiling" ≠ "defective," which is the census's
central bounded-p finding.

### 2.3 What "exceptional prime" would even MEAN in their setting [OPEN] + [ANALOGY]

Two honest statements:

1. **At their own scale (n=256 for Kyber/Dilithium, n=512 for Falcon), the census is not run** and
   is not cheaply runnable (the block-free enumeration is exponential in n). So we cannot assert
   they are non-exceptional *at their scale*; we can only say the machinery finds nothing at n=32
   and that the cyclotomic ring itself contributes no odd-prime defect (§2.1). [OPEN]

2. **Their operative notion of a "weak prime" is NOT our resultant defect — it is the ELOS/Peikert
   error-geometry defect (§3).** Our exceptional prime = a prime admitting a monoprime-saturated
   char-0 collision (a list-decoding / worst-case-list defect). Their weak instance = a
   (ring, q, error-distribution) triple where the RLWE error is skewed enough in a splitting-adapted
   basis to leak the secret. These are *different defect physics* on the same kind of object; the
   shared abstraction is "sparse, classified family of setups where the generic guarantee fails."
   [ANALOGY] The paper should not claim their primes pass *our* inspection (it is the wrong
   inspection for their threat model); it should claim the *structure* of "generic-hardness + a
   classified thin exceptional family" is shared.

---

## 3. SELF-AVERAGING: making lesson 5 precise and honest

### 3.1 What is a theorem on their side [VERIFIED source]

- **Ajtai (1996):** worst-case (approximate SVP/SIVP on any lattice) → average-case SIS. **Regev
  (2005):** worst-case lattice problems → average-case LWE (quantum reduction). **Lyubashevsky–
  Peikert–Regev (2010):** worst-case *ideal* lattice problems → average-case **Ring-LWE** over
  cyclotomic rings. These are the reductions "PQ cryptography is built on" (lesson 5), and Kyber's
  Module-LWE / Dilithium's Module-LWE+SIS inherit the flavor. [VERIFIED source: standard; LPR is the
  cyclotomic Ring-LWE hardness theorem.] The disorder ensemble is the *average-case instance*
  (secret + error over a fixed ring); the theorem says the *hardest* worst-case lattice is no harder
  than a *random* average-case instance — i.e. the average instance is as hard as the worst
  **lattice**. In self-averaging vocabulary: the average-case value controls the worst-case value.

- **The classified-exception structure is also a theorem there.** ELOS (CRYPTO 2015): explicit
  families of number fields + moduli q giving *provably weak* Decision-Ring-LWE, attack time linear
  in q, exploiting a splitting-adapted skew of the error distribution. [VERIFIED source: arXiv
  1502.03708 / eprint 2015/106.] **Peikert (SCN 2016, "How (Not) to Instantiate Ring-LWE"):** any
  instantiation satisfying (or nearly satisfying) the worst-case-hardness hypotheses is *provably
  immune* — running-time/advantage exponential in the ring degree, for the ring of integers of any
  number field; "the rings themselves are not the source of insecurity." [VERIFIED source: eprint
  2016/351.] Together: **generic Ring-LWE is self-averaging (worst ≈ average via the reduction), and
  the failures are a thin, *characterized* family that lies outside the reduction's hypotheses.**

### 3.2 What is a conjecture on our side, and the exact mismatch [OPEN]

Our C1 (arithmetic self-averaging, `glass_reading` + `crystal_lessons_security.md` lesson 5): over
the **prime ensemble** {𝔭 : n | Np−1}, the quenched worst-case list max equals the annealed
prediction, up to a bounded, classified family of **exceptional primes**. This is a **conjecture**
(strongly supported by the bounded-p census, which shows the family *extinguishing* not amplifying —
`pte_discriminator_predictive_tests.md` §5), not a theorem.

The mismatch, stated precisely:

| | lattice crypto (theorem) | information crystals (conjecture) |
|---|---|---|
| disorder ensemble | average-case instance (secret+error) over a **fixed ring** | the **prime 𝔭** at which the char-0 crystal reduces |
| what is averaged | hardness of a random instance | worst-case list max Λ_max(𝔭) |
| the reduction | worst **lattice** → average **instance** (Ajtai/Regev/LPR) | worst **prime** ≈ average **prime** (C1) |
| exceptions | weak instances outside the hardness hypotheses (ELOS), provably immune otherwise (Peikert) | exceptional primes (monoprime resultant defects), bounded + classified |
| status | **THEOREM** (both the reduction and the exception characterization) | **CONJECTURE** (reduction) + **MEASURED** (exceptions bounded) |

So lesson 5's slogan "self-averaging IS the worst-case-to-average-case reduction" is right in
*shape* but the two live over **different disorder variables** — theirs over instances at fixed
ring, ours over primes. They are analogous, not identical. [ANALOGY, honest]

### 3.3 What a formal bridge would require, and the one place the two axes actually touch [OPEN]

A formal bridge would need the *splitting behavior of the modulus* to be the shared hinge. It nearly
is:

- **Their side:** the ELOS weak instances and the whole PLWE-vs-RLWE distortion literature are
  **splitting-of-q dependent** — how q factors in the ring (and how that interacts with the error
  basis) is exactly what separates weak from strong instances. The Peikert immunity result says the
  *canonical embedding* error geometry (the one the worst-case reduction produces) neutralizes the
  splitting-adapted skew. [VERIFIED source]

- **Our side:** the entire theory is **splitting-of-p dependent** — complete splitting `n | p−1`
  (THE ROOT) is what collapses the char-0 Galois rank φ(n) → 1 and permits mod-𝔭 collisions;
  exceptional primes are split primes admitting a monoprime resultant. [THM audited, corpus]

**The touching point:** both theories say *"complete/structured splitting of the modulus is where
the generic guarantee is most stressed, and a thin classified family within the split primes is where
it actually fails."* For a theorem, one would need to (i) express Λ_max(𝔭) as a hardness proxy for a
lattice problem over the *residue* structure of 𝔭 (not currently available — our object is a
combinatorial list count, information-theoretic, not a lattice-reduction hardness), and (ii) show the
exceptional-prime family maps to (a subset of) the ELOS-type weak family. Neither step is done; (i)
is likely the true obstruction, since our Λ_max is an *unbounded-prover* combinatorial quantity
(`pq_security_lens.md` §1.1) with no computational-assumption content, whereas Ring-LWE hardness is a
*bounded-prover* reduction. **These are different security types (information-theoretic vs
computational), and that type gap is the deepest reason the bridge is an analogy, not a theorem.**
[OPEN — this is the sharpest honest statement in the note.]

### 3.4 The Peikert lesson sharpens our conjecture's evidence framing [ANALOGY]

`glass_reading` reads C1 as "no glass phase" (self-averaging failure = glassiness). Peikert's result
is the crypto-world instance of exactly that: the weak instances are a **measure-zero-in-the-good-
family** set (they violate the hypotheses), and everything satisfying the hypotheses is uniformly
hard — a crystal (uniform), not a glass (sample-dependent). The ELOS→Peikert arc (a claimed weakness,
then a proof it only touches a characterized non-standard family) is a **precedent for our evidence
style**: the same shape as the Kim–Chan supersolid arc cited in `glass_reading` §4 (bulk signal →
artifact + defect residue). The paper's conjecture section could cite the ELOS→Peikert arc as a
second, cryptographic instance of "apparent disorder resolves into a classified thin defect family."

---

## 4. TRANSFER: toolbox both directions

### 4.1 Their tools → our melting curve / norm rigidity [ANALOGY, mostly]

- **Smoothing parameter η_ε(Λ).** The lattice quantity above which a discrete Gaussian is
  statistically ≈ uniform mod the lattice (decorrelation threshold). This is **structurally our
  freezing threshold s = √p**: below it the object is rigid/structured, above it generic/smooth. Both
  are *thresholds separating a rigidity regime from a decorrelated regime*, and both are the hinge of
  their respective "self-averaging" statements (theirs: above smoothing the reduction's Gaussian
  behaves ideally; ours: above freezing quenched = annealed, the melting curve of T1). [ANALOGY] The
  correspondence is at the level of *role in the proof* (a threshold that unlocks the averaging), not
  a shared formula — theirs is a Gaussian-measure quantity, ours is the RG fixed point s = √p of the
  x ↦ x^2 tower (G4). No theorem crosses over; it is a suggestive structural parallel that could
  motivate looking for a "Gaussian-measure" reading of the melting curve. [OPEN, low priority]

- **Modulus switching.** Rounding LWE from modulus q to q′ without destroying hardness — i.e.
  *the modulus is fungible within a range*. This is the crypto instance of **prime fungibility =
  self-averaging**: it says (roughly) the ensemble does not depend sharply on the modulus, exactly
  the annealed-over-primes intuition of C1. [ANALOGY] It is weaker than our conjecture (it moves q by
  rounding within one instance; C1 quantifies over all split primes) but it is real evidence that
  "the modulus is not a fragile choice" is a workable principle in the lattice world.

- **Gaussian measures over lattices generally.** These do not obviously inform our **norm rigidity
  theorem** ("each decimation step contributes a full factor log p," `crystal_lessons_security.md`
  lesson 1 / Amendment 6), which is an archimedean-resultant height statement (Mahler measure /
  Res(Φ_n, f_D)), not a Gaussian-lattice statement. No transfer found here. [OPEN — negative]

### 4.2 Our theory → their parameter hygiene [ANALOGY] + one actionable

- **A discriminator-style setup check for NTT-friendly moduli (lesson 3, "inspect at setup").** Our
  resultant discriminator (is there a block-free f_D with Res(Φ_n, f_D) = 2^a·p^{⌈w/2⌉}, monoprime?)
  is a *cheap setup-time certificate* on the chosen prime. Transported to their world it would be a
  "does q admit an anomalous monoprime collision configuration on the NTT domain" check. **Two honest
  caveats:** (a) §2.1 shows the *cyclotomic ring itself* contributes no odd-prime defect, so the
  check is really about block-free configs, which at their n=256/512 is an uncomputed census; (b)
  more importantly, the ELOS/Peikert story says their **real** hygiene lever is the **error geometry
  + worst-case hypotheses**, not the splitting/resultant type — a prime can have perfectly ordinary
  splitting and still give a weak instance under a bad (non-canonical) error basis, and conversely
  the canonical embedding immunizes even structured splitting. [VERIFIED source] So a resultant-style
  NTT-prime check is a reasonable **belt-and-braces** hygiene item (it would flag pathological
  coincidences), but it is **not** the security-critical check their literature identifies. Present it
  as such, not as a novel attack surface.

- **The unramified / pure-2-power observation (§2.1) is a positive hygiene statement about their
  choices.** Their power-of-two cyclotomics are single-prime crystals: no mixed-radix cube-triple
  forms (G1(c)), no odd-prime pair-resultant divisors, unramified moduli. In our comparative
  crystallography (G2/G1(c)) the pure-2-power domain is the one with the *smallest* structured list
  floor — so, from our theory, **their domain choice is the low-defect one**, and this is a clean
  point of agreement worth stating: the crystallographic-restriction reason we prefer pure 2-power
  domains (Crystaline lesson 4) is the same reason their rings avoid a class of structure. [ANALOGY,
  supportive]

---

## 5. NAMING: the collision, and how the paper might acknowledge CRYSTALS

**The facts.** [VERIFIED source]

- **CRYSTALS = "Cryptographic Suite for Algebraic Lattices."** Kyber (KEM, → FIPS 203 ML-KEM) named
  for the Star Wars *kyber crystal*; Dilithium (signatures, → FIPS 204 ML-DSA) named for the Star
  Trek *dilithium crystal*. The suite name is a backronym around "algebraic lattices."
- **Our "information crystal"** (`paper_terminology_policy.md` Amendment, title-level): a code whose
  redundancy is organized by a lattice domain μ_n; the crystal frame is grounded in
  `glass_reading_of_self_averaging.md` (lattice order + self-averaging + no glass phase).

**Why the collision is meaningful, not accidental.** Both names simultaneously encode the *same two
ideas*: (i) **lattice order** — theirs the algebraic (module/ideal) lattice, ours the multiplicative
lattice μ_n on the circle; (ii) **self-averaging robustness** — theirs the worst-case-to-average-case
reduction, ours arithmetic self-averaging (C1). The word "crystal" is doing the same conceptual work
in both: a hard, ordered object whose global rigidity is the source of the guarantee. This is a rare
case where a name collision is a genuine conceptual convergence.

**Proposed acknowledgment (the user decides — this is a candidate, not a decision).** A short
related-work paragraph, roughly:

> *The name "information crystal" deliberately echoes NIST's CRYSTALS suite (Cryptographic Suite for
> Algebraic Lattices; CRYSTALS-Kyber = ML-KEM, CRYSTALS-Dilithium = ML-DSA), and the echo is
> substantive. Both frameworks name a lattice-ordered object whose security is a form of
> self-averaging: in lattice cryptography, the worst-case-to-average-case reductions of Ajtai,
> Regev, and Lyubashevsky–Peikert–Regev; here, the arithmetic self-averaging of the prime ensemble.
> The connection is more than nominal at the ring level — Kyber, Dilithium, and Falcon all operate
> in power-of-two cyclotomic rings Z_q[x]/(x^N+1), i.e. on the pure-2-power multiplicative crystals
> of this paper, and Kyber's "incomplete NTT" (q=3329, with only 256th roots of unity available) is
> a deployed instance of incomplete splitting / residue degree f=2. We stress the differences: the
> lattice-crypto reductions are computational and hold over a fixed ring with the instance as
> disorder, whereas our self-averaging is information-theoretic and takes the prime as disorder; and
> the "provably weak instantiations" studied by Elias–Lauter–Ozman–Stange and immunized by Peikert
> are the cryptographic analogue of our classified exceptional primes.*

Candidate placements: (a) a related-work subsection; (b) a footnote at the first use of "information
crystal"; (c) a remark in the comparative-crystallography section (§11) alongside the additive-vs-
multiplicative dichotomy (G2). **Recommendation (non-binding): (c)**, because it sits naturally next
to the existing crystal-family comparison and lets the incomplete-NTT / residue-degree point (§1.2)
be made where the paper already discusses splitting.

---

## 6. Source ledger

| # | claim | tag |
|---|---|---|
| 1 | Kyber Z_q[x]/(x^256+1), q=3329, q−1=2^8·13, v_2=8; incomplete NTT, 128 quadratics, ζ=17, f=2 | [VERIFIED source: Kyber spec] + [COMPUTED] |
| 2 | Dilithium q=8380417, q−1 has v_2=13; complete NTT, 256 linear factors, ζ=1753, f=1 | [VERIFIED source: FIPS 204] + [COMPUTED] |
| 3 | Falcon q=12289, q−1=2^12·3, v_2=12; complete NTT, 512 linear factors, f=1 | [VERIFIED source] + [COMPUTED] |
| 4 | complete NTT ⟺ 2N | q−1 ⟺ complete splitting ⟺ our f=1 (THE ROOT); Kyber = perfect crystal − 1 decimation step | [ANALOGY→exact identity] |
| 5 | 2-power cyclotomic pair-resultants are pure 2-powers (no odd prime); NIST primes unramified | [COMPUTED, sympy] |
| 6 | 3329, 12289 ≡ 1 mod 32, in census band, measured inert; 8380417 ≡ 1 mod 32 but ≫ n=32 ceiling ~11585, provably inert | [COMPUTED] + [MEASURED, corpus `pte_discriminator_predictive_tests.md`] |
| 7 | Ajtai/Regev/LPR worst-case→average-case reductions; Module-LWE basis of Kyber/Dilithium | [VERIFIED source: standard] |
| 8 | ELOS CRYPTO 2015 provably weak Ring-LWE instances, splitting/error-geometry dependent, attack O(q) | [VERIFIED source: arXiv 1502.03708] |
| 9 | Peikert SCN 2016: worst-case-hypothesis instances provably immune; rings not the culprit | [VERIFIED source: eprint 2016/351] |
| 10 | lesson-5 analogy: their reduction is a theorem over instances-at-fixed-ring; C1 is a conjecture over the prime ensemble — different disorder, IT vs computational security type | [ANALOGY] + [OPEN] |
| 11 | smoothing parameter ≈ freezing threshold s=√p (role-in-proof parallel); modulus switching ≈ prime fungibility | [ANALOGY] |
| 12 | resultant discriminator as NTT-prime hygiene = belt-and-braces, NOT the ELOS/Peikert security-critical lever (error geometry) | [ANALOGY] + [VERIFIED source] |
| 13 | CRYSTALS = "Cryptographic Suite for Algebraic Lattices"; Kyber (Star Wars), Dilithium (Star Trek); name collision = lattice order + self-averaging | [VERIFIED source] |

## 7. Honest gaps / followups

- **Their-scale census is not run** (§2.3): we cannot assert their primes are non-exceptional at
  n=256/512, only at n=32. Cheap-ish followup: a *targeted* (not exhaustive) search for monoprime
  block-free configs on μ_256 at their q would strengthen the "no defect" claim — but the threat
  model mismatch (§2.3(2)) means this is not the security-relevant check anyway.
- **The IT-vs-computational type gap** (§3.3) is the real barrier to a formal self-averaging bridge;
  it is the same barrier `pq_security_lens.md` §1.1 identifies (our objects are unbounded-prover
  combinatorial counts, no computational assumption). This is a *feature* for the paper's honesty,
  not a bug to hide.
- **Fiat–Shamir-as-quenching (lesson 7)** remains heuristic; not upgraded here; stays out of the
  paper body per `crystal_lessons_security.md`.
- **Not touched (other agents' territory):** rust/ (the Crystalline setup inspection — flagged in §0
  as a candidate hygiene item only), tex/, experiments/field_search_artifacts.py.
