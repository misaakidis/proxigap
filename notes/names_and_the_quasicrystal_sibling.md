# Two rulings: the artifact names, and whether the algebraic von Neumann is the quasicrystal

*2026-07-23, machine-algebra thread, answering the user's double question. Part A is
corpus-internal (judged-benchmark grounded); Part B's new physics/chemistry claims
carry a citation pass (strings per the verification agent). Tags as usual.*

---

## PART A — Are the names Diamantane and Crystalline still relevant?

**Yes — both. And Diamantane's name got MORE accurate when its benchmark got worse.**

- **Diamantane [KEEP; gloss shift proposed].** The molecule diamantane (C₁₄H₂₀, two
  face-fused adamantane cages) is a DIAMONDOID: precisely NOT bulk diamond, but the
  smallest complete rigid cage of the diamond lattice — molecular diamond. Post-judged-
  benchmark, the artifact is precisely NOT a compressor (it loses on size 4–16× above
  entropy and on decode time ~100–1900×) but IS the smallest rigid record: a syndrome
  sketch of ≈2w field elements, size independent of n, exactly determining the sparse
  structure within the unique-decoding radius — the filed diffractogram
  (diamantane_and_the_hologram.md). A diamondoid is to diamond what the sketch is to
  the crystal: the minimal rigid fragment, not the pressed bulk. The name now fits
  BETTER than the role-gloss did. **Proposed gloss amendment [user to ratify]:**
  "Diamantane (the rigid fragment: syndrome sketch/diffractogram)" — retiring
  "compressor" as its role-gloss, per the benchmark's own verdict that its distinction
  "is not compression at all."
- **Crystalline [KEEP; strengthened].** This session only deepened it: Crystalline lays
  the trace on the temporal lattice, takes the hologram (LDE), quenches it into the
  casing (the machine's inscriber), folds by decimation, answers diffraction queries.
  Its product is the certified crystal record — the artifact is named for its product,
  not its casing (the casing is the glass; the crystal-then-glass sequence is the
  design, not an irony).
- **The pair's corrected reading** (replacing "press + prover"): **one syndrome read
  twice** — Diamantane files the diffractogram (static losslessness), Crystalline runs
  the diffraction experiment live (interactive soundness). The names survive; the
  division of labor is sharper than when they were christened.

---

## PART B — Back on the algebraic von Neumann: is this the quasicrystal?

**Not "is" — "sibling." The algebraic von Neumann machine and the quasicrystal are the
two shadows of the same parent, at different places. And each shadow carries its own
screw and its own non-invertible endomorphism.**

### B1. Where each object lives [EXACT framing; standard ANT]

The parent ℤ[ζ_n] has PLACES: archimedean (complex embeddings) and finite (primes).
Each place casts a shadow:
- at the archimedean places (one embedding physical, the Galois conjugates internal):
  the cut-and-project QUASICRYSTAL (Ammann–Beenker at n = 8);
- at a finite place (a prime above p): μ_n ⊂ F_{p^f} — the MACHINE'S DOMAIN, full at
  f = 1.
The algebraic von Neumann structure (von_neumann_algebra_map.md) is written over the
parent's group data — translations ℤ_n, the twist ⟨p⟩ or the rotation, the extension —
and specializes to each shadow. So the machine is not the quasicrystal; both are
children of one algebra. The question "is this the quasicrystal?" has the same answer
as "is μ_n the Ammann–Beenker tiling?": no — same parent, different place.

### B2. The correspondence, row by row

| parent level | geometric shadow (quasicrystal) | arithmetic shadow (the machine) | status |
|---|---|---|---|
| superspace group of the parent (aperiodic crystals ARE classified by (d+d')-dim superspace groups, de Wolff–Janner–Janssen; nonsymmorphic superspace ops exist) | quasicrystal symmetry in the superspace description; PHASON = internal translation of the section | the machine's extension structure; the f-screw g in ℤ_n ⋊ ⟨p⟩ with pitch (p^f−1)/(p−1) [MEASURED] | [VERIFIED lit] for superspace crystallography; the machine column is our dictionary [FRAMING] |
| the parent's self-similarity | INFLATION: substitution with factor the silver ratio 1+√2 — the fundamental unit of ℤ[√2] ⊂ ℤ[ζ_8], norm −1, Pisot [VERIFIED]. CORRECTED against our draft: recognizability makes AB inflation INVERTIBLE on the hull (unique deflation — a homeomorphism); the genuine finite-to-one behavior lives in the torus/cut-and-project parametrization on singular strata, not in the substitution | THE FOLD: x ↦ x², the norm-map decimation μ_n → μ_{n/2}, genuinely 2-to-1 [THM, G4] | an ASYMMETRY, not a sibling pair: both shadows carry a canonical self-similarity RG, but the geometric one REMEMBERS (recognizable, reversible) while the arithmetic one FORGETS (2-to-1). The certifying organ's non-invertibility is a property of the arithmetic place, not inherited from the parent's geometry [FRAMING] |
| what symmetry cannot do | a perfect quasicrystal cannot store either — model-set symmetry has no proper idempotents; and (per the correction) not even inflation supplies non-invertibility on the hull | the machine's writes (KR flip-flops) live outside the symmetry; its native non-invertible operations are quench and fold | the §6 line of von_neumann_algebra_map.md, now sharpened: the machine's forgetting is its own [FRAMING] |

### B3. The crisp point (worth keeping)

The crystallographic restriction constrains EMBEDDINGS into GL(d,ℤ) — spatial
realizations — not abstract groups. The algebraic von Neumann machine needs no space:
it computes with the parent's symmetry directly, restriction-free. Only its RENDERINGS
must choose: periodic-but-low-symmetry (the ring, the butterfly on silicon) or
symmetric-but-aperiodic (the quasicrystal). One line:

> **The algebraic von Neumann machine is what the quasicrystal's symmetry does when
> freed from space.** In space, 2^k-fold order must go aperiodic (Shechtman matter);
> in algebra, it runs as a machine. Same parent; the quasicrystal is the machine's
> archimedean sibling, not the machine.

### B4. Fences and one issued correction

- The sibling correspondence transfers NO theorems (the shadow-crossing fence,
  physical_crystal_of_the_domain.md addendum, applies between these shadows too).
- The inflation↔fold comparison is an ASYMMETRY finding, not a rhyme (B2 row 2): do
  not present the fold as "the machine's inflation" — inflation is invertible on the
  hull, the fold is not.
- CORRECTION ISSUED to von_neumann_algebra_map.md §3: its list of non-invertible
  crystal-side carriers included "quasicrystal substitution/inflation semigroups" —
  wrong for recognizable primitive aperiodic substitutions (AB included); the
  correction block there rescopes it to the torus-parametrization's finite-to-one
  singular strata.
- The KR/idempotent half of the machine algebra has no carrier in EITHER shadow's
  symmetry — unchanged, and now strictly stronger (even inflation fails to supply one).

## References introduced by this note (all agent-verified)

de Wolff, Acta Cryst. A 30, 777–785 (1974) · Janner & Janssen, PRB 15, 643–651 (1977)
· Janssen–Chapuis–de Boissieu, *Aperiodic Crystals: From Modulated Phases to
Quasicrystals*, IUCr Monographs 20, OUP 2007/2018; van Smaalen, *Incommensurate
Crystallography*, IUCr Monographs 21, OUP 2012 [(3+d)-dim superspace groups;
nonsymmorphic superspace ops standard; Stokes–Campbell–van Smaalen, Acta Cryst. A 67,
45 (2011) tables] · Tilings Encyclopedia (Ammann–Beenker) + Baake & Grimm (2013)
[inflation factor = silver mean 1+√2; fundamental unit of ℤ[√2], norm −1, Pisot;
recognizability ⇒ inflation invertible on the hull] · Dahl–Liu–Carlson, Science 299,
96–99 (2003) [higher diamondoids as nanometer diamond molecules; diamantane C₁₄H₂₀
basics from standard chemistry sources] · phason = internal-space translation of the
section [Janssen et al.; confirmed] · plus corpus: diamantane_prior_art_and_benchmark.md
(judged), diamantane_and_the_hologram.md, von_neumann_algebra_map.md,
physical_crystal_of_the_domain.md, G4.
