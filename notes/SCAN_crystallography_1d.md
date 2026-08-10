# SCAN: Crystallography claims (1D counts, restriction theorem, absences, centring, crystal momentum, Ewald/Kikuchi, stereographic projection, quasicrystals)

Scanner run. Fetched Wikipedia pages verbatim via WebFetch. Not vouched — this is a raw fetch-and-report pass, not analysis or adjudication.

---

## A. One-dimensional crystallography counts

**Assertion checked:** in dimension 1 there is exactly ONE crystal system, ONE Bravais lattice class, TWO point groups (trivial, and inversion/mirror — which coincide in 1D), and TWO space groups.

### `Space_group` (Wikipedia)
Contains a table titled "Classification in small dimensions" with a row for dimension 1:

| Dimension | Crystal families | Crystal systems | Bravais lattices | Point groups | Crystal classes | Arithmetic classes | Affine space groups | Space group types |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 2 | 2 | 2 | 2 | 2 |

Footnote on the two dimension-1 groups (this footnote is attached to the space-group count, i.e. describes the two abstract *space* groups, not the point groups):
> "One is the group of integers and the other is the infinite dihedral group; see symmetry groups in one dimension."

Elsewhere the page notes, under a general formula for subperiodic groups:
> "(1,1): One-dimensional line groups"

No Hermann-Mauguin symbols are given anywhere on this page for the 1D case. No further 1D detail (tables, symbol lists) appears.

### `Crystal_system` (Wikipedia)
**Silent on dimension 1.** The page discusses 3 dimensions (the seven crystal systems: triclinic, monoclinic, orthorhombic, tetragonal, trigonal, hexagonal, cubic), 2 dimensions (four crystal families), and 4 dimensions (23 crystal families / 33 crystal systems / 33 lattice systems). It contains no section, table, or mention of 1D crystal systems, 1D Bravais lattices, or 1D point groups.

### `Line_group` (Wikipedia)
States: **"There are 2 one-dimensional line groups."** Gives a table (columns: "Intl" [international/Hermann-Mauguin], "Orbifold," "Coxeter," "P.G." [point group]) with two rows:

- **p1** — Intl `p1`, Orbifold `∞∞`, Coxeter `[∞]+`, P.G. **C∞**, description "Translations. Abstract group Z, the integers under addition"
- **p1m** — Intl `p1m`, Orbifold `*∞∞`, Coxeter `[∞]`, P.G. **D∞**, description "Reflections. Abstract group Dih∞, the infinite dihedral group"

**Discrepancy to flag:** the point groups listed here are **C∞ and D∞** (continuous, infinite-order groups), not a 2-element point group. This is because the `Line_group` article's "one-dimensional" section formalism is for *line groups* — symmetry groups of objects periodic along one direction but embedded in 3‑space (e.g. rod groups for polymers/nanotubes), which permit continuous rotation about the line axis. This does **not** match a naive "trivial group / order-2 group" picture of an abstract 1D crystallographic point group acting purely within a 1-dimensional space. The abstract space-group count (2, matching Z and Dih∞) is consistent between `Space_group` and `Line_group`, but no source fetched gives simple Hermann-Mauguin symbols ("1" and "m" or "1" and "-1") for an order-1/order-2 abstract 1D point group specifically — only p1/p1m (space-group-level Intl symbols) and C∞/D∞ (point groups in the rod/line-group embedding sense) are given.

### `List_of_space_groups` (Wikipedia)
**Silent on dimension 1.** Opens with "There are 230 space groups in three dimensions" and is organized entirely around the seven 3D crystal systems. No mention of 1D.

### Verdict on A
- Crystal systems = 1, Bravais lattices = 1, point groups = 2, space groups = 2 in dimension 1: **CONFIRMED** by the `Space_group` classification table (crystal families=1, crystal systems=1, Bravais lattices=1, point groups=2, space group types=2).
- "Two point groups (trivial, and inversion/mirror — which coincide in 1D)": the *count* of 2 is confirmed, but no fetched source states this description or gives HM symbols "1"/"m" for them — **NOT ADDRESSED** at the symbol/description level.
- "Two space groups" with HM symbols: **PARTIALLY ADDRESSED** — `Line_group` gives Intl symbols p1 and p1m for the two space groups (matching Z and Dih∞ per `Space_group`'s footnote), but `Space_group` itself gives no symbols, only the abstract-group description.
- `Crystal_system` and `List_of_space_groups`: **SILENT** on dimension 1, confirmed explicitly.

---

## B. Crystallographic restriction theorem, general-dimension form

**Assertion checked:** a lattice in R^d admits a rotation of order n only if φ(n) ≤ d.

`Crystallographic_restriction_theorem` (Wikipedia) does give a general-dimension form, phrased via a function ψ rather than φ directly:

> "Ord_N_ consists of those positive integers _m_ such that ψ(_m_) ≤ _N_."

where ψ is defined so that ψ(p^k) = φ(p^k) = p^k − p^(k−1) for odd primes p and positive integer k, with special cases ψ(2) = ψ(1) = 0 (i.e., ψ agrees with Euler's totient φ except at powers of 2, where it is set to 0 instead of φ's value of 1). So the source's general statement is **ψ(n) ≤ N**, not literally **φ(n) ≤ N**, though ψ is built from φ and equals φ off powers of 2.

For 2D/3D specifically, the article states:
> "all isometries of finite order are of order 1, 2, 3, 4 or 6."

On cyclotomic lattices/Z[ζₙ]: **not mentioned**. The fetch reports the article does not reference Z[ζₙ], cyclotomic integers, or cyclotomic lattices; it discusses higher-dimensional lattices such as A₄ and F₄ as examples permitting higher-order rotations, but no cyclotomic-integer framing was found.

### Verdict on B
**CORRECTED.** The article's general-dimension statement uses ψ(m) ≤ N, not φ(m) ≤ N verbatim — ψ equals φ except that ψ(2)=ψ(1)=0 where φ(2)=φ(1)=1. This is a real difference at n=1,2 (trivially both ≤ any d ≥ 0 either way, but the functions are not identical). The 1,2,3,4,6 restriction for d=2,3 is confirmed verbatim. Z[ζₙ]/cyclotomic-lattice framing is **NOT ADDRESSED** by this article per the fetch (A₄/F₄ mentioned instead).

---

## C. Systematic absences

**Assertion checked:** systematic absences/extinctions arise from centring, glide planes and screw axes.

`Systematic_absence` **redirects to** `Structure_factor` (confirmed by fetch: "Redirected from Systematic absence"). The `Structure_factor` article's only definitional statement on the topic:

> "A zero diffracted intensity for a group of diffracted beams (here, h, k, ℓ of mixed parity) is called a systematic absence."

This is given in the context of the FCC (face-centered cubic) worked example, i.e. illustrates a **centring-type** cause (mixed-parity hkl vanishing is the FCC centring condition) but does **not name or discuss glide planes or screw axes anywhere** in the fetched content, and does not give a general statement enumerating "centring, glide planes, screw axes" as the three causes. Other worked examples on the page are BCC, diamond, zincblende, cesium chloride, HCP — all centring/basis examples, not glide/screw examples.

### Verdict on C
**PARTIALLY ADDRESSED / NOT CONFIRMED AS STATED.** The source illustrates one cause (lattice centring, via the FCC/BCC mixed-parity examples) but does not mention glide planes or screw axes at all, and gives no general causal statement grouping "centring, glide planes and screw axes" together. Your assertion is broader than what this source supports — it is not contradicted, but two of the three named causes (glide planes, screw axes) are simply absent from the page.

---

## D. Centring vs point-group operations

**Assertion checked:** a centring translation (e.g. body-centring) is a TRANSLATION belonging to the lattice, not a point-group operation, and space group = translations extended by point group.

`Space_group` (Wikipedia), lead/structure section:
> "A space group is thus some combination of the translational symmetry of a unit cell (including lattice centering), the point group symmetry operations of reflection, rotation and improper rotation (also called rotoinversion), and the screw axis and glide plane symmetry operations."

and:
> "The action of any element of a given space group can be expressed as the action of an element of the appropriate point group followed optionally by a translation."

with the general formula y = M·x + D (M = point-group matrix, D = translation vector).

`Bravais_lattice` (Wikipedia):
> "an infinite array of discrete points generated by a set of discrete translation operations described in three dimensional space by R = n₁a₁ + n₂a₂ + n₃a₃"

and centring types (body-centred I, face-centred F, base-centred S) are defined purely as extra lattice points ("additional point at the center of..."), i.e. as part of the translation set generating the lattice, not as symmetry operations distinct from translation.

### Verdict on D
**CONFIRMED.** `Space_group` explicitly places "lattice centering" under "translational symmetry of a unit cell," separate from "the point group symmetry operations" — directly supporting that centring is a translation, not a point-group operation. It also explicitly frames the space group as translation-plus-point-group ("action of an element of the appropriate point group followed optionally by a translation").

---

## E. Crystal momentum and umklapp

**Assertion checked:** crystal momentum is defined only modulo a reciprocal lattice vector; umklapp processes are those where momentum is conserved only modulo a reciprocal lattice vector.

`Crystal_momentum` (Wikipedia):
> "while regular momentum is completely conserved, crystal momentum is only conserved to within a lattice vector."

> "an electron can be described not only by the wave vector k, but also with any other wave vector k′ such that k′ = k + K, where K is an arbitrary reciprocal lattice vector."

**Umklapp:** per the fetch, the article **does not discuss umklapp processes or umklapp scattering at all.** It mentions electron scattering generally (defects, surfaces, thermal vibrations) but nothing specific to umklapp momentum-conservation.

**Reduced-zone scheme / band index:** per the fetch, **not discussed.** Band structure/curvature is mentioned but no treatment of zone-folding or band indexing.

### Verdict on E
- Crystal momentum defined/conserved only modulo a reciprocal lattice vector: **CONFIRMED** verbatim.
- Umklapp processes as momentum-conserved-mod-reciprocal-lattice-vector: **NOT ADDRESSED** — the term "umklapp" does not appear in the fetched content at all.
- Reduced-zone scheme / band index: **NOT ADDRESSED.**

---

## F. Ewald sphere and Kikuchi lines

### `Ewald's_sphere` (Wikipedia)
It is "a geometric construction used in electron, neutron, and x-ray diffraction which shows the relationship between" the incident/diffracted beam wavevectors, diffraction angles, and the crystal's reciprocal lattice.

On fixed wavelength: **yes, required.**
> "The energy of the waves (electron, neutron or x-ray) depends upon the magnitude of the wavevector, so if there is no change in energy (elastic scattering) these have the same magnitude, that is they must all lie on the Ewald sphere."

Inputs: the incident wavevector k₀ (fixed magnitude/wavelength), the crystal's reciprocal lattice points, and the assumption of elastic scattering. The sphere's radius is set by the incident beam's wavelength/energy.

### `Kikuchi_lines_(physics)` (Wikipedia)
> "Kikuchi lines are patterns of electrons formed by scattering. They pair up to form bands in electron diffraction from single crystal specimens, there to serve as 'roads in orientation-space' for microscopists uncertain of what they are looking at."

Mechanism: diffuse (inelastic) electron scattering — "diffusely scattered electrons, e.g. as a result of thermal atom vibrations" — followed by Bragg diffraction of the diffusely-scattered electrons off lattice planes; requires "multiple scattering" in a sufficiently thick specimen (>~100 nm) and a transmission electron microscope. "The dynamical theory of diffuse inelastic scattering is needed to understand them quantitatively," though Kikuchi's 1928 elastic treatment captures the basic geometry. The x-ray analogue is Kossel lines.

### Verdict on F
Both **CONFIRMED as faithfully described** per the fetch (no assertion of yours to check beyond "does Ewald require fixed wavelength," which is **CONFIRMED**: yes, elastic/fixed-energy incident beam is required for the sphere construction to be well-defined). Kikuchi lines additionally require a real single-crystal specimen, a TEM, and diffuse/multiple scattering — a distinct physical mechanism from the elastic single-scattering Ewald construction.

---

## G. Stereographic projection in crystallography

`Stereographic_projection` (Wikipedia) states that in crystallography "the orientations of crystal axes and faces in three-dimensional space are a central geometric concern, for example in the interpretation of X-ray and electron diffraction patterns." These orientations are plotted as **pole figures**: "crystal axes and poles to crystal planes are intersected with the northern hemisphere and then plotted using stereographic projection." It further connects this to electron diffraction practice, noting that "Kikuchi line pairs appear as bands decorating the intersection between lattice plane traces," giving experimental access to a crystal's stereographic projection in TEM orientation work.

### Verdict on G
Reported as requested (descriptive item, no assertion to confirm/correct).

---

## H. Quasicrystals and cut-and-project

### `Miller_index` (Wikipedia), "Non-integer Miller indices" section — verbatim

Rational case (lattice planes):
> "If a, b and c have rational ratios, then the same family of planes can be written in terms of integer indices (hkl) by scaling a, b and c appropriately."

> "The reason why planes where the components (in the reciprocal-lattice basis) have rational ratios are of special interest is that these are the lattice planes: they are the only planes whose intersections with the crystal are 2d-periodic."

Irrational case (quasicrystals):
> "For a plane (abc) where a, b and c have irrational ratios, on the other hand, the intersection of the plane with the crystal is not periodic. It forms an aperiodic pattern known as a quasicrystal."

Cut-and-project connection:
> "This construction corresponds precisely to the standard 'cut-and-project' method of defining a quasicrystal, using a plane with irrational-ratio Miller indices."

### `Quasicrystal` (Wikipedia), cut-and-project
> "One definition, the 'cut and project' construction, is based on the work of Harald Bohr (mathematician brother of Niels Bohr)."

> "Bohr showed that quasiperiodic functions arise as restrictions of high-dimensional periodic functions to an irrational slice"

Penrose tilings are noted as an example: two-dimensional slices of five-dimensional hypercubic structures via this technique, with the slice chosen to avoid lattice planes of the higher-dimensional lattice.

### Verdict on H
Reported verbatim as requested (descriptive item). No assertion of yours to confirm/correct here beyond accurate transcription, which is provided above.

---

## Notes on method
- All content above comes from live WebFetch of the English Wikipedia pages named in the prompt, on 2026-08-10.
- Two "not addressed" findings are load-bearing for anything downstream: (1) `Crystal_momentum` never mentions umklapp; (2) `Systematic_absence`→`Structure_factor` never mentions glide planes or screw axes as absence causes — only a centring-type (mixed-parity) example is given.
- One symbol-level gap: no fetched source gives plain Hermann-Mauguin symbols ("1", "m"/"-1") for the two abstract 1D point groups; `Line_group`'s point-group column gives C∞/D∞, which belongs to a different (rod-group/3D-embedding) formalism than bare 1D crystallography.
- One wording gap: `Crystallographic_restriction_theorem`'s general-dimension bound is stated with a function ψ, not literally φ — ψ = φ except ψ(2) = ψ(1) = 0.

This is scanner output only — fetched and transcribed, not adjudicated against the prize claims.
