# How our research relates to holograms

*2026-07-22, orchestrator. A structural connection, exact at the code level, with one
image strong enough for the paper. Tags per admissibility rule.*

## 1. A Reed-Solomon codeword IS a digital hologram [structurally exact]
The hologram's defining property: information is DELOCALIZED — every fragment contains
the whole scene at reduced resolution (cut it in half, the full image survives, blurrier).
That is precisely the low-degree-extension property: encoding spreads the message over
the whole domain so ANY sufficiently large subset of evaluations determines the entire
polynomial; more samples = higher confidence. A hologram is an ANALOG erasure code; an RS
codeword is a DIGITAL hologram. Mechanism identity: both encode in a transform domain by
superposition against a known reference — the hologram interferes the object beam with a
reference beam and records fringes; our encoding "interferes" the message with the
CHARACTER BASIS (the reference wave) and records the coefficients (the fringes). The NTT
is the taking of the hologram; decoding is reconstruction; Bragg/orthogonality selects
the page.

## 2. LIST DECODING = GHOST IMAGES; Lambda_max = the ghost count [the paper-grade image]
Damage a hologram beyond a threshold and reconstruction is no longer unique: multiple
consistent scenes appear (ghosts). Exactly our structure: within the unique-decoding
radius one reconstruction exists (lossless, above the melting curve); beyond it, the LIST
is the set of ghost reconstructions; Lambda_max is the number of ghosts; the melting
curve is the resolution threshold at which ghosts first appear; proximity gaps say ghosts
appear ABRUPTLY, not gradually; the exceptional primes are illumination wavelengths with
anomalous ghosting; and C1 says the ghost count is generic across wavelengths up to a
classified family. THE PAPER IN ONE HOLOGRAPHIC SENTENCE: we bound the number of ghosts a
damaged digital hologram can cast on smooth domains — worst case, any damage pattern.
[Candidate intro/Appendix-B image; user decides.]

## 3. DAS = holographic verification [deployed]
Sampling a few points to certify the whole (data availability sampling, FRIDA) is exactly
"inspect a fragment, trust the scene" — the fragment-carries-the-whole property used as a
VERIFICATION primitive. The swarm holds a distributed hologram of the data.

## 4. The physics holographic principle is literally error correction [VERIFIED field]
AdS/CFT holography is established to BE a quantum error-correcting code (Almheiri-Dong-
Harlow: bulk operators are redundantly encoded on the boundary; any sufficiently large
boundary region reconstructs the bulk — erasure coding). So "boundary determines bulk" and
"fragment determines scene" and "samples determine codeword" are one structural idea at
three scales. The citable bridge is the shared **RS/MDS** backbone (perfect tensors ← AME ←
MDS); holography uses the erasure/unique-decoding half, Part I the list/`Λ_max` half past
Johnson (`ads_cft_connection.md`; cite pack `RESEARCH_ads_cft_bridge_citepack.md`). Do **not**
identify AdS wedges with ghost lists (erasure ≠ error). NO AdS claims as theorems; optical
ghosts remain the image for *our* list decoding.

## 5. Machine tie-ins (already placed)
Photorefractive holographic processors = the approximate associative-memory module; the
4f correlator's filter plane is a Fourier hologram (the weight glass); volume-hologram
storage = the erasure-coded archive. The hologram is the GLASS-side memory of the machine;
the codeword is the CRYSTAL-side hologram — delocalized encoding appears on both sides of
the phase split, analog and exact.

## Honest fence
The connection is exact at the CODE level (delocalization, reconstruction radii, ghosts)
and analogical at the OPTICS level (fringes, beams). Our theorems are not about light;
they are about how many reconstructions survive damage — which is the hologram's deepest
question, asked exactly.

## Verified pedigree + title assessment (user proposal: "Information Crystals and Holographic Computing")

VERIFIED AT SOURCE: "holographic proofs" is the ORIGINAL NAME OF PCPs. Babai-Fortnow-
Levin-Szegedy ("Checking computations in polylogarithmic time", 1991) called their systems
holographic (also transparent) proofs; the model was later renamed PCP by Arora-Safra.
Polishchuk-Spielman, "Nearly-linear size holographic proofs" (STOC 1994) — the bivariate-
testing lineage DIRECTLY upstream of STARK soundness — carries the name in its title.
So our ghost-image reading has first-rate pedigree: the founders saw the same picture and
named the field for it.

TITLE ASSESSMENT (decision = user's):
- FOR: the term is native to our exact field (not an import!), and the image is exact.
- AGAINST: (1) "holographic proof" is a SUPERSEDED synonym for PCPs GENERALLY — titling
  our paper "Holographic Computing" claims/renames the whole PCP-IOP field rather than
  naming our contribution (smooth-domain soundness + the machine); (2) hard collision:
  "holographic computing" is Microsoft's marketing term for HoloLens/mixed reality;
  (3) AdS/CFT misread risk in physics-adjacent audiences.
- RECOMMENDATION: keep "Information Crystals and Crystallic Machines" as the title; put
  holography INSIDE the paper as the cited lineage + intro image: "our subject is the
  soundness theory of what the founders called holographic proofs — we bound their
  ghosts" (cite BFLS 1991; Polishchuk-Spielman 1994). One sentence in the abstract is
  also defensible. The pedigree is stronger as a citation than as a title claim.

## CORRECTION to §4 (per ads_cft_connection.md, erasure-vs-error): the entanglement wedge
is an ERASURE threshold — unique isometric recovery inside, secret-shared inaccessibility
outside; below threshold you get NOTHING, not ghosts. Holography's non-uniqueness is many
boundary representations of ONE bulk operator (redundancy) — the OPPOSITE of our one
corrupted word -> many candidate messages (list ambiguity). §4's closing line ("how many
bulk reconstructions a corrupted boundary admits — the ghost question") is RETRACTED as an
erasure/error category slip. The real bridge is elsewhere and stronger: the AME/MDS/RS
chain (see ads_cft_connection.md) — RS codes build the perfect tensors that build the
HaPPY holographic models. They meet our crystals at the same code, on opposite sides of
the melting curve: holography uses the MDS erasure guarantee WITHIN unique decoding; our
theorems govern the same code BEYOND it.

## Title reassessment (user: "holographic machines is more accurate, it works with holograms")
The user is RIGHT that it works with holograms [EXACT at code level]: the codeword IS a
digital hologram (delocalization), verification IS holographic (fragment->whole; BFLS
pedigree). And the user's implicit insight DISSOLVES my earlier "mixes two metaphor-wells"
objection: in real holography the hologram is RECORDED IN A CRYSTAL (photorefractive plate).
Our hologram (the codeword) is recorded ON our crystal (mu_n, the evaluation domain). So
"Information Crystals [the medium] and Holographic Machines [that record/read holograms in
them]" is a COHERENT physical pairing, not a clash — the hologram lives in the crystal.
This is a real point and upgrades "holographic machines" from "rejected" to "genuine
contender."

The honest level distinction (both accurate):
- CRYSTAL = the OBJECT / medium. mu_n and the RS/cyclotomic lattice are crystals in the
  EXACT algebraic-lattice sense (the mapping verdict). What the machine is MADE OF.
- HOLOGRAPHIC = the BEHAVIOR / function. Delocalized encoding + certify-by-sampling. What
  the machine DOES. Field-native name (BFLS). A PROPERTY of the crystal-code, stored ON
  the crystal.
So the title choice is EMPHASIS: the object we discovered (crystal) vs the function it
performs (holographic). Part I is unambiguously the object ("Information Crystals").

Remaining honest cons of "holographic" (weaker than I first said, not zero):
- Branding: "holographic" -> HoloLens/AR/3-D-display in the popular ear (real, overloaded).
- "Holographic proof" = superseded name for PCPs GENERALLY -> mild "renames the field"
  risk (weaker for "machines" than for "computing").
- AdS/CFT misread in physics-adjacent readers.
Pros of "holographic": accurate to FUNCTION; field pedigree; coherent with crystals
(hologram-in-crystal).

REVISED RECOMMENDATION (naming = user's): both titles are now defensible.
- "Information Crystals and Crystallic Machines" = object-consistent, avoids HoloLens,
  one object-family. (slight lean, for coherence + branding.)
- "Information Crystals and Holographic Machines" = emphasizes function + the founding
  holographic-proofs pedigree; coherent because holograms live in crystals. NO LONGER
  strongly objected to. Would pair with a §that states the codeword=digital-hologram
  identity and the BFLS citation up front.
Third option if undecided: title "Information Crystals", subtitle or Part II title carries
"holographic". The machine's function is holographic either way; only the banner word
differs. User decides.
