# R299 — THE MOST ELEGANT DESCRIPTION OF THE SPORADICS, AND ITS FOUR PLACES

Brief: `notes/BRIEF_R299_sporadics_across_places.md`, committed **before** the round at ad0fb2f.
Verification: `experiments/r299_sporadic_description.py`, transcript `..._out.txt`
(exit 0, 39 checks, zero inconsistent). Every number below is re-derived from scratch (R289);
nothing crosses the round boundary.

---

## THE DESCRIPTION

> **A SPORADIC IS A NONZERO POINT OF AN INDEX-p LATTICE WHOSE CHARACTERISTIC-ZERO
> COUNTERPART IS THE ORIGIN.**

That is the whole object. It is not new — it is the banked THM
`THE.SPORADIC.SOLUTION.IS.A.NONZERO.SHORT.LATTICE.VECTOR.AND.THE.TWO.CONDITIONS.LIVE.IN.DIMENSIONS.SIXTEEN.AND.EIGHT`,
whose own note already puts it in one sentence: *"the entire distinction the corpus calls
sporadic-versus-crystalline is the distinction between the origin and its short neighbours in
an index-p sublattice."* The round's contribution is not to mint it but to **find it**, show it
is the only description that composes, and grade the faces that hang off it.

Unpacked once, each clause load-bearing:

- the band's vanishing conditions are **linear conditions mod p** on small integer vectors, so
  their solution sets are **lattices**:
  Λ₁ = {c ∈ Z¹⁶ : Σ c_r ζ^r ≡ 0 mod p}, index p, covolume p;
  Λ₂ = {b ∈ Z⁸ : Σ b_s η^s ≡ 0 mod p}, index p, covolume p;
- **characteristic-zero vanishing is exactly the zero vector** (p₁ = 0 over Q iff c = 0;
  p₂ = 0 over Q iff b = 0);
- so *crystalline / systematic / block* = **the origin** — re-derived here as Λ₀ = 28, and
  verified to be **exactly** the unions of two μ₄-cosets, C(8,2) = 28;
- and *sporadic* = a **nonzero** point of the lattice short enough to be a legal configuration:
  a vector that reduces to the origin without being it.

The two notions the corpus calls "sporadic" are the same notion. For a single configuration S
the char-0 origin is "union of antipodal pairs"; for a collision **pair** the difference δ has
char-0 vanishing iff δ is σ-even, i.e. a **block**. Both read: *mod-p vanishing strictly exceeds
characteristic-zero vanishing, and a sporadic is a witness of the excess.*

---

## THE FOUR PLACES — ONE SENTENCE READ FOUR TIMES

### 1. Arithmetic place (the prime) — **THE PRIME IS THE COVOLUME**

The prime enters in exactly one way: it sets the lattice's volume budget. Index p, covolume p,
in both dimensions. Hence the Gaussian expectation box/p, and hence the **dimension asymmetry
is the binding fact**: same covolume, half the dimension. Re-derived at p = 1153 —
3¹⁶ = 43,046,721 gives ≈ 37,335 short vectors in Λ₁, while 5⁸ = 390,625 gives ≈ 339 in Λ₂.
**p₂ binds.** (16 = φ(32), 8 = φ(16); at n = 2^v these are 2^{v−1} and 2^{v−2}.)

**GRADE: THM** for the lattice description (items 1–2 of the owning row are exact). The
short-vector counts are **box-volume-over-covolume heuristics**, fenced as such by their own row
— *"they say how many points to EXPECT, which is precisely the annealed reading and carries no
bound."* Quoted here as expectations only.

**Refinement, MEASURED**: the *lattice* depends on p, the *count* does not. Re-derived over the
complete window: 23 primes ≡ 1 mod 32 in [1024, 4096]; N_sp ∈ {0,1} throughout; hot at exactly
**1153, 1217, 1249, 1409, 2113, 2689, 3457, 4001**; fibre 60 at each hot prime and 28 at each
cold one. The families at 1153 and 1217 are **disjoint, intersection exactly zero**, with
representatives (0,1,5,6,13,24,25,30) and (0,1,9,19,22,24,27,30) — reproduced verbatim.

So the brief's clause **"at a particular prime" is CORRECT**, and sharper than the brief knew:
it is right about *membership* and wrong about *count*, and the corpus has measured which is
which. This is quenched-versus-annealed in its simplest form.

### 2. Angular place — **THE NORM IS QUANTISED AND THE ANGLE IS FREE**

Every sporadic nucleus is the minimal vector of Λ₁ times a root of unity, optionally times the
ramified prime: c = ζ^a λ₁ (Σc² = 4) or c = ζ^a(i−1)λ₁ (Σc² = 8). **Eight for eight, no other
form.** Since (1−ζ⁸) = (1−ζ)⁸ and |1−i|_σ = √2 at *every* archimedean place, the multiplier
doubles the squared norm exactly: Q₂ ∈ {128, 256} and nothing between. The angle ζ^a is the
**free** rotation — re-derived here: one dilation orbit of size 32 with **trivial stabiliser**
at every hot prime, never two orbits of 16. All 32 angles occur; none is preferred.

**GRADE: MEASURED**, exact at 8 of 8 hot primes, at one (n,m), with its row's scaling fence
intact (at prize parameters N_sp never vanishes, so there is no hot/cold distinction for this
description to attach to).

### 3. Geometric place — **THE MAP IS THE SYNDROME AND ITS FIBRES ARE COSETS**

The brief asked *which map, exactly, and is its non-injectivity the same non-injectivity in
each face?* Named: S ↦ (Ŝ(1), Ŝ(2)) mod p, equivalently δ ↦ (δ̂(r))_{r<D}. "Cannot separate"
= same fibre. **Yes, it is the same non-injectivity in every face, because it is the same map**,
and the bridge is the fibre identity max_z N₈(z) = Λ₀ + n·N_sp — re-derived: 28 + 32·1 = 60,
matching the measured fibre at every hot prime.

**GRADE: THM** for the lattice/fibre description; **MEASURED** for the sizes.

### 4. Topological place — **EMPTY, AND EMPTY BY A THEOREM**

The brief asked whether there is a face here at all, or a costume, and said an empty face named
is worth more than a face invented. It is a costume, and it is closed twice over:

1. The only integer that ever looked topological, **1408** — of which **1384 (98.3%) is
   sporadic** — is a **graph's first Betti number**. Its owning row is explicit: *"IT IS NOT A
   SPATIAL WRAPPING, NOT A GENUS, NOT A HANDLE COUNT AND NOT A WORMHOLE."* And the base never
   wraps: the fold tower has **cycle rank 0** at v = 2..6 and at the prize, because a tree has
   no cycles. So the wrapping is a property of **the observer's quotient** — the identification
   of configurations sharing a syndrome — and not of the object.
2. **R126 proves no ε-invariant quantity can see the sporadics** — a theorem about the *space of
   invariants*, consolidated at R241. There is no invariant out of which a topological face
   could be built.

**GRADE: ABSENT — by theorem plus measurement.** This is the strongest of the four gradings.

### The place the brief did not list, where 2 and 4 meet — **ULTRAMETRIC**

The 2-adic tree on Z/32 **is** the fold tower: level 3 is the blocks, level 4 the antipodal
pairs, and Q₂ = n·Σc_r² *literally counts* the unbalanced level-4 nodes. The tension tower and
the tree-level imbalance profile are the same object. **The ultrametric fixes the energy and not
the position**: the ladder is exact (128, 256), the position is the free rotation, and the
conflicts are *generic* in the tree.

**GRADE: MEASURED**, with its row's fence intact — *"'No systematic bias' is what is shown;
'no structure' is NOT."*

### VERDICT: THE FACES COMPOSE

Four readings of one sentence. The prime is the **covolume**; the syndrome is the **map**; the
norm is **quantised** and the position **free**; and there is nothing topological because no
invariant can see it. The empty face is part of the composition, not a gap in it.

---

## THE BRIEF'S CENTRAL CLAIM IS FALSE — AND BOTH HORNS OF ITS FORCED CHOICE ARE

The brief predicted that R297's eight p-independent reflection pairs falsify "at a particular
prime", and demanded a choice: *counterexample to the spine, or the spine's sharpest internal
distinction.* **Neither. The eight are off the object.**

First, R297 is **confirmed**. Re-derived from scratch in exact Z[ζ₁₆], sharing no code with
R297's implementation: 1820 configurations, 116 translation orbits, 44 reflection-paired,
and exactly **8** satisfy σ(z) = ζ^k z — **the same eight pairs and the same k-list**
(26,65)/3, (27,61)/0, (30,40)/7, (35,64)/6, (36,60)/3, (75,79)/2, (90,101)/2, (111,114)/1.
I expected only the k-multiset to survive an independent indexing and got the labels too.
R297c's own recorded sentinel bug re-checked: k = 0 does fail at A = {0,1,2,4}. So this is an
argument about **scope**, not correctness — the row is right and the brief pointed it at the
wrong object.

**R296's SEPARATOR PROMPT, run as the brief itself instructed.**
Predicate A: *is one of the eight reflection-paired translation orbits of 4-subsets of Z/16
with σ(z) = ζ^k z.* Predicate B: *is a subset S ⊂ Z/n with Ŝ(1) ≡ Ŝ(2) ≡ 0 mod p, not vanishing
in characteristic zero.* Three independent separations:

1. **THE CELL.** `experiments/reflection_coincidence.py` line 193: `N, T = 16, 4`. The sporadic
   sector rows are at (n, m) = (32, 8). Different ground group, different subset size, different
   field — Q(ζ₁₆) against Q(ζ₃₂).
2. **THE OBJECT.** R297's eight are *pairs of orbit indices*, ledger object `the fold`. The
   sporadic rows carry object `syndrome`/`harith` and their members are 8-subsets. The two
   "eights" are a collision of the **numeral**: R297's is 8 of 44 orbit pairs; the sporadic
   thread's is 8 of 23 **primes**. Neither eight counts sporadics.
3. **THE DECISIVE ONE.** ρ_A = −Ŝ_A(2)/Ŝ_A(1) is a **ratio**, and a sporadic is exactly where it
   is **0/0**. The reflection-coincidence class is therefore defined on precisely the
   *complement* of the sporadic locus. This is not an inference — lines **276, 428 and 478** of
   R297's source each read `if S[i, 1] == 0 or S[i, 2] == 0: continue`. **The population from
   which R297's eight are drawn has had the sporadic locus deleted from it by an explicit
   `continue`, three times over.**

**The separating object, exhibited**: S = (0,1,5,6,13,24,25,30), the sporadic representative at
p = 1153 — satisfies B, and is not even in A's universe. And the converse direction is banked
and re-derived: **at n = 16 the m = 8 sporadic sector is EMPTY at all fifteen primes of the
window.** R297 lives at n = 16.

R296's prompt fires. **The composition is FORBIDDEN**; no banked bridge exists and the brief
cites none.

---

## THE OVER-MERGING CONTROL (R297d), APPLIED PROPERLY

The brief instructed the control be run on its own spine, on the ground that *"this brief's
spine covers all 44 by construction"* — itself the conflation above. Applied to the description
that survives: **the class** is the sporadic sector, covered exactly (8 nuclei of 8, two forms,
no other form). **The natural superset** is the whole z = 0 fibre — add the 28 char-0 vanishing
sets. **Re-measure**: those 28 are *exactly the origin*. Enlarging to all 60 does not fit
no-worse; it **destroys the distinction the description is about**, since the description's
entire content is origin-versus-neighbours. **The control passes: the class is exactly as large
as its evidence.**

---

## THE EXPULSIONS — the silhouette

| candidate face | killed by | how |
|---|---|---|
| topological / wrapping / genus | R223 | 1408 is a graph's first Betti number; the fold tower has cycle rank 0. Not a topology. |
| any invariant-based face | R126, consolidated R241 | **theorem**: no ε-invariant quantity can see the sporadics |
| TI / band-gap protection | R113 via R256 | no dispersion relation, no spectral gap, no spatial edge — no referent |
| spectroscopy frame | consultation only | **zero banked rows** — killed in consultation, never banked (Sweep 9 reachability audit) |
| S(P) / prime-class frame | R290 | **by cardinality**: our collision prime set is finite (R247 cutoff), every S(P) with non-constant P is infinite. q-free, on-object. |
| observer-side sporadic horizon | R233 via R258 | refuted and stays refuted; the sporadic horizon is **arithmetic** |
| ultrametric *locating* the conflicts | R-tree-percolation | the tree is the right geometry, but the conflicts are **generic** in it — it fixes energy, not position |
| resultant route to bounding N_sp | banked | monoprime saturation is generic; N_sp is just the annealed count |

Two of these are the brief's own list corrected: the brief named "R295 large sieve" and "R294
cofactor SIZE-ONLY" as sporadic expulsions. **R294's SIZE-ONLY verdict is about the cofactor
residual in the (16,4) ρ thread, not the sporadics** — a fourth instance of the same conflation.

---

## CITATION AUDIT OF THE BRIEF — **I LOOKED** (R298's addition)

Nine checkable citations. **Four load-bearing errors, one root cause**: the (16,4) ρ-thread
conflated with the (32,8) sporadic sector — (1) the "false for eight of them" prediction;
(2) the phase-lock offered as the sporadics' angular face (verbatim-correct quotation, wrong
object, and the *opposite kind of fact* — a lock where the sporadics have a free rotation);
(3) "the angular reading of the OTHER thirty-six", which presupposes the 44 are sporadics and
which R297d had already answered for its own object; (4) the R294 expulsion above.
**Five correct**: R296's separator prompt, R297's over-merging control, R289's re-derivation
law, R298's own addition, and the R290 S(P) expulsion.

**No rule is minted.** This is exactly what R296's SEPARATOR PROMPT was *promoted* to catch. The
detector was not missing and was not unpromoted — **it was cited by the brief itself as binding
on this round, and was not run on the brief's own central move.** That is a new fact about the
failure mode, not a new rule: R296 already says what to do. Consistent with R297e and R298e,
I decline to mint.

## MY OWN TWO ERRORS, RECORDED RATHER THAN EDITED OUT

1. I wrote that R297's exclusion appears **twice** (lines 276, 428). It appears **three** times
   — 276, 428, 478. My error *understated* the kill.
2. I checked the short-vector estimates with **floor** and got 37,334 and 338 against the row's
   37,335 and 339, and briefly read the row as wrong. **The row is right and I was wrong**:
   37,334.537 and 338.790 round up. A heuristic estimate is quoted to the nearest integer, not
   floored. I nearly logged a citation error against a correct row — which, in a round whose
   subject is citation errors, is the error worth printing.

---

## THE VIEW CORRUPTION IS STILL LIVE, AND WAS CAUGHT BEFORE COMMIT

Sweep 9 diagnosed that the MCP server holds a stale `build` module resident, and that R298's
commit consequently published `corpus/views/ATLAS.md` **stripped of typed links**. The reload
fix (e308fd5) is committed but **not in effect this session**. Confirmed by measurement rather
than taken on trust: after this round's `add_claim`/`add_link` calls the server rewrote ATLAS,
and the rewrite carries **27 edge glyphs against HEAD's 134 — 107 of 134 typed links dropped**,
including e.g. `? FENCE.PRECISION` on the *decomposition* row silently becoming `—`.

**The regenerated views were reverted and are NOT in this commit.** Only `corpus/ledger.json`,
the note and the experiment are committed. The ledger is the authority; the views under
`corpus/views/` remain at their Sweep-9-repaired state and should be regenerated by a sweep
running in a fresh process. This round queried the ledger directly throughout and never read a
generated view for typed-link structure.

## LEDGER / GATES

Counting law: a description of already-banked measurements, an exhibited separating object, and
a refuted composition supply **no constraint, no bound and no computation on harith**. Nothing
here changes N_sp, TARGET.N8, or any bound. **BIT-GAIN 0.0000. NO ROUTE MINTED.**
Rendering-map law: no rendering map invoked — every object is an integer vector, a lattice, a
subset of Z/n, or an element of Z[ζ_N].
