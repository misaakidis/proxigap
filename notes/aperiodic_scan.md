# Scan: Ammann–Beenker / silver ratio / Pell numbers /
# quasicrystals + aperiodic tiling

Scanner batch (2026-08-04), transcribed verbatim by the
orchestrator from the read-only scanner's report (raw curl +
HTML-strip, no truncation; five pages fetched). Feeds R217 with
notes/aperiodic_energy_rounds.md §R217.

## 1. Ammann–Beenker tiling

- CONSTRUCTION, found: "generated either by an aperiodic set of
  prototiles as done by Robert Ammann in the 1970s, or by the
  cut-and-project method as done independently by F. P. M.
  Beenker." 4D route explicit: "The tesseractic honeycomb has an
  eightfold rotational symmetry... We can then obtain an
  Ammann–Beenker tiling by projecting a slab of hypercubes along
  either the first two or the last two of the new coordinates."
  Alternative: two square lattices overlaid at 45°.
- DIFFRACTION/8-FOLD, found: "They are quasicrystalline:
  implemented as a physical structure an Ammann–Beenker tiling
  will produce Bragg diffraction; the diffractogram reveals both
  the underlying eightfold symmetry and the long-range order."
- SILVER RATIO/PELL — CONFIRMED with a DEDICATED SECTION "Pell
  and silver ratio features": "The Ammann–Beenker tilings are
  closely related to the silver ratio (1+√2) and the Pell
  numbers... the substitution scheme R→RrR; r→R introduces the
  ratio as a scaling factor: its matrix is the Pell substitution
  matrix, and the series of words produced by the substitution
  have the property that the number of r's and R's are equal to
  successive Pell numbers... the eigenvalues of the substitution
  matrix are 1+√2 and 1−√2." Also: "the long edges have 1+√2
  times longer sides than the short edges"; Ammann bars form
  "Pell ordered grids."
- 1987: "Wang, Chen and Kuo announced the discovery of a
  quasicrystal with octagonal symmetry" (physical realization).
- 408/577: ABSENT from this page.

## 2. Silver ratio

- DEFINITION, found: "the silver ratio is a geometrical
  proportion with exact value 1 + √2, the positive solution of
  the equation x² = 2x + 1." Notations σ, δ_S, σ_Ag all cited.
- CONTINUED FRACTION, found: "σ¹ = [2;2,2,2,2,...]" (the literal
  form).
- PELL CONNECTION, found: "These numbers are related to the
  silver ratio as the Fibonacci numbers and Lucas numbers are to
  the golden ratio... P_n = 2P_{n−1}+P_{n−2}... 0, 1, 2, 5, 12,
  29, 70, 169,... The limit ratio of consecutive terms is the
  silver mean."
- OCTAGON, found (dedicated section): studied "because of its
  connections to the square root of 2, almost-isosceles
  Pythagorean triples, square triangular numbers, Pell numbers,
  the octagon, and six polyhedra with octahedral symmetry";
  paper-folding construction: "the creases coincide with
  diagonal sections of a regular octagon."
- AMMANN–BEENKER SECTION on this page — closes the prior
  vocab gap (this page DOES say "octagonal"): "The silver ratio
  appears prominently in the Ammann–Beenker tiling, a
  non-periodic tiling of the plane with octagonal symmetry...
  If the squares are cut into two triangles, the inflation
  factor for Ammann A5-tiles is σ², the dominant eigenvalue of
  substitution matrix M=[[3,2],[4,3]]."
- 408/577: ABSENT from this page.

## 3. Pell number

- RECURRENCE + FIRST TERMS, found: "0, 1, 2, 5, 12, 29, 70,
  169, 408, 985, 2378, 5741, 13860, … (A000129)". Indexing
  confirmed: **P₈ = 408**.
- 577 IN TWO ROLES: (a) half-companion H₈ (table row "8 / 577 /
  408"; powers table "577 + 408√2 = 1153.99913…"); (b) a
  Pell–Lucas prime ("The Pell–Lucas primes are 3, 7, 17, 41,
  239, 577, …" A086395).
- CORRECTION to the commission's framing: 577 is NOT an NSW
  number on this page — NSW numbers are the DIFFERENT sequence
  P_{2n}+P_{2n+1} = 1, 7, 41, 239, 1393, … (A002315). 577 is
  half-companion Pell and Pell–Lucas prime.
- THE POWER FORMULA, found literal: "(1+√2)^n = H_n + P_n√2" and
  "(1−√2)^n = H_n − P_n√2"; H_n = [(1+√2)^n + (1−√2)^n]/2;
  companion Q_n = (1+√2)^n + (1−√2)^n distinct from H_n.
- √2 APPROXIMATION, found: "√2 ≈ 577/408... known to Indian
  mathematicians in the third or fourth century BCE";
  "[1;2,2,2,2,2,2,2] = 577/408"; octagon vertex-coordinate
  approximations (Knuth 1994) also noted.

## 4. Quasicrystal (primary; Aperiodic tiling supplementary)

- DEFINITION, found: "A quasiperiodic crystal, or quasicrystal,
  is a structure that is ordered but not periodic. A
  quasicrystalline pattern can continuously fill all available
  space, but it lacks translational symmetry."
- DIFFRACTION, found: "While crystals, according to the
  classical crystallographic restriction theorem, can possess
  only two-, three-, four-, and six-fold rotational symmetries,
  the Bragg diffraction pattern of quasicrystals shows sharp
  peaks with other symmetry orders."
- CUT AND PROJECT, found (Bohr → de Bruijn): "quasiperiodic
  functions arise as restrictions of high-dimensional periodic
  functions to an irrational slice... and discussed their
  Fourier point spectrum"; "Penrose tilings can be viewed as
  two-dimensional slices of five-dimensional hypercubic
  structures; similarly, icosahedral quasicrystals in three
  dimensions are projected from a six-dimensional hypercubic
  lattice... the Fourier transform of such a quasicrystal is
  nonzero only at a dense set of points spanned by integer
  multiples of a finite set of basis vectors."
- "PURE POINT SPECTRUM" AS EXACT PHRASE: CONFIRMED ABSENT from
  both pages — the page's term is "Fourier point spectrum"
  (vocab-near-miss; "pure point" is the standard literature term
  per the Baake–Grimm textbook cited in Aperiodic tiling's
  references — encyclopedia-absent, not literature-absent).
- OCTAGONAL CLASS, found: "Two types of quasicrystals are known.
  The first type, polygonal (dihedral) quasicrystals, have an
  axis of 8-, 10-, or 12-fold local symmetry (octagonal,
  decagonal, or dodecagonal quasicrystals, respectively). They
  are periodic along this axis or two-dimensional, and
  quasiperiodic in planes normal to it." Plus: Ammann's tiles
  producing eightfold symmetry; "eightfold diffraction patterns
  were recorded in V-Ni-Si and Cr-Ni-Si alloys."
- Shechtman history extensive (1982; 2011 Nobel).
- Aperiodic tiling supplement: its cut-and-project section
  ("projection of higher-dimensional structures"); Meyer sets
  ("the cut-and-project method of N.G. de Bruijn for Penrose
  tilings eventually turned out to be an instance of the theory
  of Meyer sets"); Baake & Grimm's Aperiodic Order textbook and
  Socolar 1989 "Simple octagonal and dodecagonal quasicrystals"
  in the references.
- 408/577: ABSENT from both pages.

## Consolidated flags

- 408 appears ONLY on the Pell page (as P₈); 577 ONLY there (two
  roles). The inflation-factor ↔ Pell/silver link is sourced on
  BOTH the Ammann–Beenker and Silver-ratio pages
  (cross-consistent: eigenvalue 1+√2; A5 inflation σ²).
- The scanner's NSW correction stands as a commission-framing
  fix.

## Scanner's three-line digest (verbatim)

1. All four core targets were fully confirmed with rich verbatim
detail: the Ammann–Beenker page has a dedicated "Pell and silver
ratio features" section naming 1+√2 explicitly as the
substitution-matrix eigenvalue/scaling factor plus a full
cut-and-project construction from the 4D tesseract/hypercube;
the Silver ratio page independently confirms the same inflation
factor (as σ²) and, notably, is the page that actually uses the
word "octagonal" to describe Ammann–Beenker tiling symmetry;
the Pell number page fully confirms 408=P₈, 577 (in two distinct
named roles, with a needed correction to the "NSW" framing), the
literal (1+√2)^n=H_n+P_n√2 formula, and the classical 577/408
√2-approximation with its continued-fraction derivation.
2. For item 4, the Quasicrystal page was judged richer and used
as primary — the exact "ordered but not periodic" definition, a
Bohr/de Bruijn cut-and-project exposition with "Fourier point
spectrum" language, full Shechtman history, and the explicit
"octagonal, decagonal, or dodecagonal" classification; Aperiodic
tiling retained as supplementary for its cut-and-project section
and Meyer-set/Baake–Grimm citation trail.
3. Two clean absences confirmed rather than papered over: the
exact phrase "pure point spectrum" does not appear verbatim on
either page (encyclopedia-absent, not literature-absent), and
408/577 appear exclusively on the Pell number page.
