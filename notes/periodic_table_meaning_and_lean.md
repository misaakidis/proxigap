# What the periodic table IS, how it fits the storyline, and the Lean program

*2026-07-23, machine-algebra thread, answering the user: "what is this periodic table,
how does it fit our storyline? make suggestions, brainstorm… obviously Lean theorems
matter." Round run with two Opus verification agents (splitting-chart + deployed
fields; Lean/Mathlib survey at the pinned commit). Companion:
periodic_table_information_crystals.md (the judged table itself). No HTML this round.*

## 0. RETHINK (2026-07-24) — chart first, table as alias

The banner "periodic table of information crystals" over-sells *discovery of a
clustering of primes* and under-sells *what the chart does for crystals*.

**Classical (not ours):** columns = `p mod 2^k`; densities = Chebotarev = Dirichlet;
`f = ord_{2^k}(p)`; complete split iff `p ≡ 1`; STARK/crypto "FFT-friendly" /
2-adicity already names the noble `p ≡ 1` column (Circle STARKs the `p ≡ −1` side).

**Ours (the atlas):** fingerprint `(ε,t)` = closed-form trajectory of `f` up the
whole tower; chemistry vs mass (G-class / fold / NTT-vs-circle fixed by cell;
`log p` only for melting margins); noble-column trichotomy as one structure
(ε=1 → NTT; ε=3 → circle; interior → ECFFT); exceptional primes as in-column
anomalies (placed, not explained); isotope reading (`p=17` and BabyBear = same
element, different mass).

**Punchline:** *The table is not a new clustering of primes; it is the atlas that
turns classical Frobenius classes into information-crystal chemistry.*

**Naming rule.** Theorems / Lean / formal prose: **splitting chart** (or "2-power
cyclotomic splitting chart"). Pedagogical alias, once: "periodic table of
information crystals" — with the three-senses guard and an explicit prior-art
sentence on FFT-friendly / 2-adicity. Do **not** claim a new Mendeleev law for
primes, nor class-group explanations of columns (session explorers: NO-BRIDGE /
KILL). Storyline: Movement I front-matter figure, not a contribution claim;
Mendeleev scorecard stays notes-hygiene, demoted in any paper-facing cut.

## 1. What the table is — three depths, now verified

**Surface.** An exact classification chart of the prime ensemble: rows = tower levels
n = 2^k, columns = residue classes; f, the G-class, and the dihedral twist are
constant per cell; size enters only as log p.

**Algebraic [VERIFIED lit] — the honest formal name: THE SPLITTING CHART OF THE
2-POWER CYCLOTOMIC TOWER.** For odd p and n = 2^k: p is unramified in Q(ζ_n) (only
p | n ramifies); (p) = 𝔭₁⋯𝔭_g with every residue degree f = ord_n(p) and
g = φ(n)/f; p splits completely iff p ≡ 1 mod n. (Statement independently confirmed
via Encyclopedia of Mathematics + PlanetMath; theorem-number Washington GTM 83
Thm 2.13 corroborated but ⚠ not read from the book this session — carry the flag;
Neukirch ANT Ch. I §10 equivalent.) Gal(Q(ζ_n)/Q) ≅ (ℤ/n)^× canonically with
Frob_p = (p mod n), so Chebotarev for this tower IS Dirichlet — density 1/φ(n) per
class = the table's abundance column. The residue-field identification that makes
"read through reduction mod p" exact: x^n − 1 is separable mod p (p ∤ n), so μ_n ⊂
Q(ζ_n) reduces isomorphically onto the n-th roots in the residue field
𝔽_{p^f} = ℤ[ζ_n]/𝔭; at f = 1 that residue field is 𝔽_p itself. Fence: "μ_n ⊂ 𝔽_p^×"
is specifically the f = 1 column; elsewhere the crystal lives in 𝔽_{p^f} — which is
exactly what the f-spine encodes. So the dictionary is:

  element = Frobenius class · isotope = prime · abundance = Chebotarev(=Dirichlet)
  density · fingerprint (ε,t) = the decomposition trajectory up the whole tower ·
  noble columns = totally split (p≡1) and its conjugate mirror (p≡−1) ·
  the table = Chebotarev made visible for the simplest infinite tower.

That is WHY it is exact where Mendeleev's was empirical: its periodic law is the
Artin reciprocity of an abelian tower, not an observed regularity.

**Corpus.** The two-shadows parentage says ℤ[ζ_n] casts a geometric shadow (the
cut-and-project quasicrystal) and an arithmetic shadow (μ_n mod p). The periodic
table is the ATLAS OF ALL ARITHMETIC SHADOWS AT ONCE — one column per way the
universal crystal ζ_n falls to earth. Movement I studies one crystal; the table
indexes the quarry.

## 2. The measured punch [MEASURED + VERIFIED lit]: industry mined the noble columns

2-adic fingerprints of the deployed proof-system fields (recomputed, 0 mismatches;
deployments sourced):

| field | p | v₂(p−1) | v₂(p+1) | column | deployment |
|---|---|---|---|---|---|
| BabyBear | 2³¹−2²⁷+1 | **27** | 1 | ε=1 noble | RISC Zero, Plonky3 ("maximal two-adicity of all primes ≤31 bits") |
| KoalaBear | 2³¹−2²⁴+1 | **24** | 1 | ε=1 noble | Plonky3 |
| Goldilocks | 2⁶⁴−2³²+1 | **32** | 1 | ε=1 noble | Plonky2 |
| Stark252 | 2²⁵¹+17·2¹⁹²+1 | **192** | 1 | ε=1 noble | StarkWare Cairo |
| BN254/BLS12-381 scalar | — | 28 / 32 | — | ε=1 noble | SNARK FFTs |
| Mersenne-31 | 2³¹−1 | 1 | **31** | ε=3 noble | Circle STARKs (ePrint 2024/278), Stwo |
| our p=17 / flagship 1217 | — | 4 / 6 | 1 | ε=1 noble (light isotopes) | this repo |

Every deployed FFT/FRI field sits in one of the two noble columns. The completion is
the TECHNOLOGY TRICHOTOMY, now verified: ε=1 noble → classical NTT; ε=3 noble →
circle FFT (the circle x²+y²=1 has order p+1; "when p+1 is divisible by a large
power of 2, this construction is as efficient as traditional STARKs and ECFFT" —
Haböck–Levit–Papini); INTERIOR columns → ECFFT (Ben-Sasson–Carmon–Kopparty–Levit,
arXiv 2107.08473: fields "with no smooth order root of unity" get elliptic-curve
domains, "subgroups of large, smooth order" from the Hasse–Weil interval; the
ecfft-bn254 implementation targets "the BN254 base field which is not FFT friendly
(two-adicity of 1)"). Sharpest illustration: THE SAME CURVE (BN254) donates a noble
scalar field (2-adicity 28) and an interior base field (2-adicity 1, served by
ECFFT).

**Two fences.** (i) Secp256k1-based systems (order 2-adicity 6) sit outside both
noble columns and use NO FFT at all — Bulletproofs/IPA sidestep the trichotomy; so
the trichotomy is complete FOR FFT/FRI-BASED SYSTEMS, not for all proof systems.
(ii) Folklore fence: "2-adicity"/"FFT-friendly" is already the community's design
vocabulary (RISC Zero, Plonky3 docs, ePrint 2022/586). The table's contribution is
NOT the parameter — it is the CHART: the exact (ε,t) → f classifier and
trajectories, the densities, the two-column dichotomy as one structure, and the
placement of interior/exceptional primes. It organizes and derives; it does not add
a performance parameter, and it places-not-explains the exceptional census.

Corollary worth saying plainly: our minimal machine (p=17, t=5) and the deployed
BabyBear (t=28) are isotopes of the same element family — same chemistry, less
mass. The minimal machine is an honest miniature of production BY THE TABLE'S LAW,
not by analogy.

## 3. Storyline fit (three movements)

- **Movement I** gains its front-matter figure: the disorder chapter stratifies the
  prime ensemble BY ELEMENT; exceptional primes become in-column anomalies
  (necessarily ε=1, large t — placed, not yet explained). Suggested sharpening of
  C1: state arithmetic self-averaging PER COLUMN (quenched = annealed within an
  element — fixed chemistry, varying mass) rather than over the undifferentiated
  ensemble. [SUGGESTION — touches C1's statement, user decides.]
- **Movement II**: parameter selection becomes a chart lookup — "choose an element,
  then an isotope heavy enough for the melting curve" is now literal; the deployed
  registers (BabyBear / M31) are the worked examples, and the trichotomy (NTT /
  circle / ECFFT) is the machine chapter's hardware note.
- **Movement III**: unchanged by this round — the organ grid is the field guide;
  the scorecard is the bridge; the table remains Part I property.

## 4. The Lean program [survey at pinned commit 81a5d25, mathlib v4.32.0]

**Environment status:** repo pins leanprover/lean4:v4.32.0 via lakefile.toml; NO
toolchain/elan and NO .lake cache exist in this container — nothing can be compiled
here. Per the repo's 0-sorry discipline (proof_wanted for statement-only), this
round commits the PLAN, not uncompilable code. All Mathlib names below were
confirmed by fetching raw files AT THE PINNED SHA unless flagged.

**What Mathlib already has (the good news):**
- LTE at 2 in computable form: `padicValNat.pow_two_sub_pow` and
  `padicValNat.pow_two_sub_one` (Mathlib/NumberTheory/Multiplicity.lean) — the
  fingerprint theorem's engine exists.
- `ZMod.orderOf_five` : orderOf (5 : ZMod (2^(n+2))) = 2^n, plus
  `ZMod.isCyclic_units_two_pow_iff` (cyclic ↔ k ≤ 2) — T1's computational core is
  already done upstream (Mathlib/RingTheory/ZMod/UnitsCyclic.lean).
- Dirichlet infinitude: `Nat.infinite_setOf_prime_and_eq_mod`
  (Mathlib/NumberTheory/LSeries/PrimesInAP.lean).

**Confirmed absent (genuine gaps):** a MulEquiv (ZMod 2^k)ˣ ≅ ZMod 2 × ZMod 2^(k−2)
and any "⟨−1,5⟩ generate" statement; ANY Dirichlet-density result (infinitude only).
Density stays cited-not-formalized; the product decomposition is the one real
assembly job (non-coprime factor orders ⇒ CRT equiv does not apply; route through
internal-direct-product/complement infrastructure — main risk item).

**Ranked plan** (statement skeletons in the agent report, repo style —
namespace Proxigap.PeriodicTable, targeted imports, never `import Mathlib`):
1. **T4 hosting** (∃ ζ : (ZMod p)ˣ, orderOf ζ = n) ↔ n ∣ p−1 — short; via
   IsCyclic + `IsCyclic.card_orderOf_eq_totient` + `orderOf_dvd_card`.
2. **T5-infinitude** — one-line instantiation of
   `Nat.infinite_setOf_prime_and_eq_mod`. (T5-density: proof_wanted only.)
3. **T2 fingerprint theorem** — real work, well-supported: pin
   v₂(p^(2^j)−1) = t+j−1 from `padicValNat.pow_two_sub_one`, then the closed form
   ord_{2^k}(p) = 1 (k ≤ a) else 2^max(1,k−t+1) via `orderOf_dvd_iff_pow_eq_one`.
   Design: ℕ + padicValNat (computable), order stated over (ZMod (2^k))ˣ.
4. **T3 corollaries** (τ rule, bifurcation) — arithmetic downstream of T2;
   proof_wanted until T2 lands.
5. **T1 product decomposition** — hardest core already in Mathlib
   (`orderOf_five`); remaining: orderOf(−1)=2, −1 ∉ ⟨5⟩ (mod-4 argument), and the
   complement-product MulEquiv (UNVERIFIED infra names — confirm with a compiler).

**Fastest deliverable — fingerprint instance cards** (no dependency on T1–T3):
kernel-checkable divisibility facts in the existing Instances/ style, e.g. for
KoalaBear (which today proves q prime, ω order 128, folding, budget — no 2-adic
content):

    theorem koala_v2_sub : 2^24 ∣ (q-1) ∧ ¬ 2^25 ∣ (q-1) := by norm_num  -- a = 24
    theorem koala_v2_add : 2^1  ∣ (q+1) ∧ ¬ 2^2  ∣ (q+1) := by norm_num  -- t = 25

and likewise BabyBear (27/28), Goldilocks (32/33), Mersenne-31 (1/31 — the
instructive a=1, ε=3 card). Phrase via explicit divisibility, NOT padicValNat under
plain decide (Nat.find does not reduce); big moduli fine at the Nat level.
[DRAFT — do not commit until compiled; no toolchain in this container.]

**Why this matters beyond hygiene:** the Proximity Prize culture is Lean-first; the
table's spine machine-checked (T2 + four instance cards) upgrades the chart's law
from [MEASURED, 0 mismatches, judge-recomputed] to [THM, kernel-checked], and the
instance cards make "industry mined the noble columns" a set of kernel-checked
certificates sitting next to the existing KoalaBear list-decoding card.

## 5. Suggestions (user's calls, collected)

1. **Name**: formal name "the splitting chart of the 2-power tower"; alias
   "periodic table of information crystals" introduced once with the three-senses
   guard. [My lean: chart formal, table as alias.]
2. **Figure**: Table A (k=3..5) + a "deployed isotopes" row (BabyBear…M31) as a
   Part I figure — the ensemble chapter's front matter.
3. **Lean green-light**: create Proxigap/PeriodicTable.lean per the ranked plan
   (start T4 + T5-inf + the four instance cards; T2 next; T1 last), in an
   environment with the toolchain (CI or local) — nothing committed uncompiled.
4. **Exceptional census experiment**: measure the exceptional fraction WITHIN the
   p ≡ 1 mod 32 column with the corpus discriminator — moves scorecard criterion 4
   from "placed" toward "explained"; also the natural stratified restatement of C1.
5. **Mixed radix**: CRT gives one fingerprint per prime q | n; the chart is a
   product of q-towers — appendix-grade note when needed, not now.
6. **Two fences to carry into any prose**: the trichotomy is FFT/FRI-scoped
   (Bulletproofs/IPA live outside it); 2-adicity is folklore, the chart is ours.

## Provenance

Two Opus agents this round: (i) splitting-chart + deployed fields — all claims
verified (Washington thm-number flagged ⚠ book-not-read; BN254/BLS 2-adicities and
secp256k1's 6 computed-certain but no verbatim vendor doc); (ii) Lean/Mathlib survey
— all names table-verified at pinned SHA except flagged UNVERIFIED complement-infra
identifiers; no toolchain in container, no code written. Fingerprints of deployed
fields recomputed in-session (0 mismatches). Corpus anchors:
periodic_table_information_crystals.md, physical_crystal_of_the_domain.md (two
shadows), storyline_three_movements.md, FLAGSHIP_PROOF_LEDGER.md.

## Addendum (same day): nature's periodic table of crystal structures — the third vertex

*User-supplied pointer: en.wikipedia.org/wiki/Periodic_table_(crystal_structure).
Fetched and folded in. This is a cousin our prior-art sweep MISSED — closer in name
than anything found (IRDS, Idreos, TQC, Fano) — and it completes a triangle.*

**What it is [VERIFIED lit, fetched].** The standard periodic table annotated by the
crystal structure each ELEMENT adopts — at STP and at melting point, elements shaded
by Bravais lattice, structures given as Strukturbericht types (A1 = fcc/Cu-type,
A2 = bcc/W-type, A3 = hcp/Mg-type, A4 = diamond cubic) with space groups and lattice
parameters. Documented trends: alkali metals bcc; Cu/Ag/Au (group 11) fcc;
lanthanides predominantly hexagonal; Si and Ge diamond cubic (our catalog's charge
row). Licensed anomalies of its own: α-Mn (58 atoms/cell, four inequivalent
environments), β-B (105 atoms/cell, ground state "not fully settled"), α-Ga
(anisotropic orthorhombic), Po — the ONLY simple-cubic element (the naive textbook
lattice realized exactly once in nature). Pervasive allotropy (α/β/γ forms under
temperature/pressure).

**The triangle of tables, with arrow directions.**
- (i) NATURE'S: Z → crystal structure — crystal structure as a (weakly) periodic
  PROPERTY of the elements. Recurrence down groups, no strict law stated (the
  article makes no formal periodicity claim), anomalies α-Mn/β-B/Po.
- (ii) OUR TABLE A: the crystal family μ_{2^k} given its OWN periodic table — the
  splitting chart, element = residue class, law EXACT (Artin reciprocity).
- (iii) OUR ORGAN GRID: information crystals → machine organ, licensed catalog.

The inversion is now one sentence: **nature's table says which crystal each element
becomes; our table says which element each crystal instance is.** The arrow reverses
— structure-as-property-of-Z versus arithmetic-class-as-element-of-a-structure.

**Scorecard placement [honest calibration].** Nature's crystal-structure table is
itself only WEAKLY periodic: structure recurs down groups but is not a strict
function of Z; grounding (packing energetics, DFT) is deferred and has hard cases
(β-B unsettled). Epistemically it sits closer to our organ grid than to our Table A.
That sharpens the round's punchline rather than weakening it: even in nature, the
crystal-structure column of the periodic table is empirical-with-trends — Table A
being EXACT is the anomaly among periodic tables, because its law is reciprocity,
not energetics.

**One light rhyme [FRAMING].** Nature's conditions axis (T, P → allotropy: α-Po →
β-Po at melting) corresponds to our tower level k (a prime's structure changes at
its threshold τ: f = 1 flat, then doubling). Same element, different structure under
different conditions — in ours, "conditions" = how far up the tower you ask.

**Fence update.** Add to the prior-art fence (supplementing
periodic_table_information_crystals.md §6, as an addendum here rather than a
rewrite of the judged note): "Periodic table (crystal structure)" (Wikipedia;
Strukturbericht/Pearson data) — crystal structure tabulated OVER the chemical
elements; scope-disjoint from both our tables (it indexes atomic matter by Z, not
information crystals by organ, and it is not a splitting chart), but it is the
canonical prior instance of "periodic table" and "crystal structure" in one object,
and our search should have surfaced it. Scope stamp of the original sweep stands
corrected by user contribution.
