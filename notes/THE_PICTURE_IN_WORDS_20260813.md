# THE PICTURE IN WORDS
**2026-08-13.** The intuition round: the whole problem described without mathematical symbols,
every image anchored to a result already proved or measured in this repo (anchors table at the
end). No new claims; no tests — this is the mental model the tests have been drawing, written
down. HANDOFF untouched per instruction.

---

## 1. The stage: a ring of lamps with two ideas of "near"

Picture a ring of about a million lamps, perfectly evenly spaced. That is the evaluation domain.

The ring carries two utterly different geometries at once, and the entire problem lives in their
disagreement.

The first is the ring's own: neighbors are adjacent lamps, distance is arc length, a "ball" is an
arc. The second comes from folding. Because the number of lamps is a power of two, the ring folds
exactly in half: every lamp has a partner directly across the circle, and the folding map lands
each lamp and its antipode on the same lamp of a half-size ring. Fold again, and again — twenty
times — down to a single point. Under the fold's idea of nearness, the *closest* companion of a
lamp is the one diametrically opposite (they merge on the very first fold), and the *farthest*
strangers are its immediate ring-neighbors, which stay separate until the last fold. A "cluster"
in the fold geometry is a picket of evenly spread lamps — what the ring geometry would call
maximal dispersion.

So: **the clusters of one geometry are the spreads of the other.** Neighbors on the ring are
strangers on the tree; siblings on the tree are opposites on the ring. Everything called
"transversality" in the technical notes is this one picture.

## 2. The code: bandlimited melodies, and the tube

A wave on the ring winds around it some whole number of times — that winding number is its
frequency. A codeword of the Reed–Solomon code is a melody using only the slow windings: the
lowest half of them (rate one-half), or the lowest quarter, and so on. "Close to the code" means:
after silencing a small number of corrupted lamps, what remains is such a melody. Around each
melody sits its tube — the cloud of lamp-value assignments differing in few positions. The code
is a vast, perfectly regular constellation of flats in the space of all assignments, each flat
wearing its tube.

The prize's question, in its native language: take a handful of words and form the pencil of
their blends. If almost every blend lands in some tube, must the original words already share one
common agreement core? A **conflict** is a pencil that hugs the tubes — many blends each close to
the code — while the words share no core. The prize asks for the largest tube radius at which
conflicts are rarer than one in an astronomical number of blends, on every admissible screen.

## 3. The reduction: darkness in a window, gratings, and moiré

All of that bookkeeping compresses into one question about light. Light some subset of the lamps.
The lit pattern has a diffraction picture: a brightness at every winding number. The conflicts
correspond exactly to patterns whose diffraction is **perfectly dark across a window of the
slowest windings** — a band of silence just above the central beam.

There is one family of patterns that is dark for honest geometric reasons: the **gratings** —
patterns that repeat perfectly around the ring, unions of evenly spaced pickets. A grating's
diffraction is a comb of sharp Bragg peaks with true zeros in between; its silence in the window
is a fact of geometry, valid before any arithmetic enters. These are the crystals. They exist on
every screen, they can be counted exactly, and they are the floor: the known conflicts (the coset
ladder that beats the naive expectations below capacity) are precisely pencils threading
gratings — periodicity lets each blend agree on a *different rotation* of the same picket, big
individual agreements with an empty common core. That is *when* an RS code creates a conflict,
and, as far as anything measured knows, the only when.

Now the screen. The brightnesses are not real numbers; they are residues on a prime screen — a
detector that wraps around with the prime as its period. Darkness *on the screen* means the true
integer brightness is a multiple of the prime: either genuinely zero (grating) or an accidental
multiple — a **moiré fringe** between the pattern's integer diffraction and the screen's
wrap-around. The strip question, in one sentence: *on an enormous screen, can a non-repeating
lamp pattern produce moiré darkness across the entire window at once?* In characteristic zero the
answer is no and it is a theorem (only gratings are dark — Laurent's rigidity, computed exactly).
On a finite screen, each dark winding is one divisibility demand; the window makes tens of
thousands of simultaneous demands; and the certificate of all of them together is a single
enormous integer — the pattern's norm — which must be divisible by the prime raised to the
window's width, while its size is capped by how bright a bounded pattern can possibly be. Below
one radius the cap is smaller than the demand: impossible, and that flank is closed. Above
another radius accidental darkness is so cheap that random patterns supply it in exactly the
average quantity — measured to uncanny precision, astronomically below even statistical
fluctuation — and that flank is closed too. Between the two lies the strip.

## 4. Primes as screens, and how one code co-relates with itself across fields

A pattern's certificate integer is fixed once and for all, before any field is chosen. The
pattern is a conflict at exactly the primes dividing its certificate. So the conflicts of the
entire family of admissible fields are **not independent experiments — they are the prime
factorizations of one fixed catalogue of integers.** The same code over two different primes is
the same book read at two different pages.

At toy sizes we factored the whole catalogue and closed a cell completely: its largest prime
factor is about seventy thousand, so beyond that the cell is empty at every prime, forever, while
the naive average keeps predicting conflicts indefinitely. The rate at which the catalogue's
supply runs dry followed the classical statistics of largest prime factors to within a few
percent. At prize sizes the catalogue's entries have millions of digits and their prime factors
reach far beyond any admissible field — the supply never exhausts, and every field must be
handled by structure rather than by inventory.

Some screens are special. On a Fermat-type screen the lamps land exactly on the powers of two:
the ring acquires a perfect integer model, every brightness is a signed sum of distinct powers of
two smaller than the screen, and accidental darkness becomes *impossible* — uniqueness of binary
digits — while pair-coincidences become *common* — binary carries. One cause, both signs: those
screens have zero moiré in the silence statistics and extra moiré in the energy statistics, and
the cells over them are solved exactly, the answer being precisely the gratings. The general
screen has no such registration with the powers of two, and that absence — no faithful integer
model of the lamps — is the exact shape of the hardness.

## 5. The tower: a wavelet stack, a fixed point, and a freeze front

Fold the lit pattern once: it splits into a symmetric part, which descends intact to the
half-ring, and an imbalance — the difference between each lamp and its antipode — which stays
behind as that level's detail. Iterate: the pattern becomes a stack of details, one per level, a
multiresolution of the constellation. The darkness demands split the same way, cleanly: even
windings descend with the symmetric part; odd windings interrogate only that level's imbalance.
The conditions are *diagonal* in the fold — each level answers only to its own share of the
window.

Two facts about this stack shape everything. First, **the window is a fixed point of folding**:
half the window's demands descend to half the ring — the same shape at every scale, giving every
level the same small fraction of its capacity. The problem is self-similar; descending never
reveals a simpler core; that is why every descent-based attack returns the same problem in a
smaller coat.

Second, each level sits in one of **two phases**. On shallow levels, the cheapest way to satisfy
the demands is to *be symmetric* — the demands cost structure, not chance, and the population is
crystal. On deep levels symmetry is too expensive and darkness is bought by chance — each demand
costs one factor of the prime, and the population is gas. At the inner edge of the strip the
whole tower is crystal; at the outer edge the whole tower is gas; and **the strip is exactly the
range of radii over which the freeze front sweeps through the tower's interior**. Mid-strip the
tower is half solid and half liquid — a mushy zone — and every argument the program owns is a
single-phase argument. The two flanks re-emerge from this picture alone, to three decimal places,
though they were first derived by unrelated routes.

## 6. Curves, cones, beads: the center-of-mass picture

Thread each lamp onto the moment curve: a lamp becomes a bead whose coordinates are its first
several powers. The lit pattern is a bundle of beads, and the darkness window says exactly this:
**the bundle's center of mass sits at the origin**, coordinate by coordinate, through the
window's depth. Gratings are the bead constellations that balance by symmetry — regular
sub-polygons whose center of mass vanishes for the same reason a wheel's does. An accidental
conflict would be a lopsided bundle whose center of mass lands on the origin only because the
screen wraps. The smallest cells of this picture are the classical curves: three beads balancing
is a point on a Fermat-type curve, and that lowest cell is the one place where the classical
machinery of the literature genuinely bites.

The same picture in discrete geometry: constellations are the vertices of a cube of dimension a
million; the demands cut a flat slice of codimension tens of thousands; conflicts are cube
vertices lying on the slice. Over the integers the slice meets the vertex cloud only along flats
(the grating lattice). On a prime screen the slice becomes periodic in the ambient space — the
wrap-around tiles it — and a vertex may land on a translate. Moiré again, now as incidence
geometry.

## 7. Matrices, tensors, machines

The one matrix in the story is the wave table: rows are windings, columns are lamps. The window
picks a few rows; the conflicts are the cube vertices annihilated by them. The certificate
integer is the determinant of a small structured matrix built from the pattern — its size capped
by total brightness, its divisibility carrying the arithmetic.

The count itself factors like a tensor network: read the constellation one picket at a time, and
a small machine carrying an arithmetic state — the running remainders — consumes it; conflicts
are the accepting runs. For the tree-shaped window the machine's state stays tiny and the model
solves in closed form; for the true window the state space is the prime raised to the window
width. The machine is not hard because our analysis is clumsy; the machine itself is the
hardness, and its two special cases — tiny state (solvable) and full state (the prize) — bracket
the strip.

One more quantization: rotations act freely on non-periodic conflicts, so accidental conflicts
never arrive singly — each drags its full orbit of rotations, and the extended symmetries
(negation, complement, dilation) multiply further. Measured counts of accidental families come in
exact powers of two. Even the gas is grainy.

## 8. Where the shapes kiss

- **Zero kisses infinity.** The domain owns the point zero: two-adically, all its lamps huddle
  at one fat point, and the fold tower is the geometry of that huddle. The code owns the point
  at infinity: a conflict's polynomial hugs infinity to high order — its top coefficients are
  the silent ones. A conflict is a configuration osculating both ends of the line at once; the
  moment curve is where the two tangencies meet.
- **Every fold is a kiss of opposites.** The first fold presses each lamp onto its antipode —
  the ring's farthest pairs, the tree's closest. Twenty kisses take the ring to a point.
- **The staircase kisses the smooth curve at rate one-half.** The crystal ceiling (a staircase —
  the ladder's rungs) and the entropy ceiling (a smooth curve) touch at the half-rate point,
  missing by a dozen grid steps in a million: the prize's own parameters sit on the phase
  boundary between grating-limited and entropy-limited.
- **The two balls touch only at the bottom.** The window is a ball of the ring's geometry (an
  arc of frequencies); the solvable model is a ball of the tree's geometry (a subtree). An arc
  can never fill a subtree — its share of every level is the same thin sliver — so the solvable
  world and the real one meet only in the smallest cells.
- **The freeze front is itself a kissing locus**: at each radius inside the strip, solid and
  liquid phases meet along one moving level of the tower.

## 9. What is actually causing the problem

Five causes, one picture each:

1. **Two transverse geometries.** The window is an arc; the rigidity is a tree. Every exact tool
   lives on the tree; the object of interest lives on the arc; their overlap is a sliver at
   every scale, by the fixed-point property — so no exact tool ever gets purchase on more than a
   fraction of the demands.
2. **The truth is between two absolutes.** The structured floor (gratings) is astronomically
   above the statistical average, and astronomically below the trivial count. Every mechanism
   the program owns computes an absolute — "impossible" or "average" — while the needed
   statement is relative: *everything is a grating, or else rare*. Absolute tools bracket the
   truth from both sides and cannot meet in the middle; the gap between the brackets is
   essentially the entire entropy of the configuration space.
3. **Self-similarity.** The problem is its own fold. Recursion, descent, and renormalization —
   the natural moves — are exactly the moves the window is invariant under.
4. **The mushy zone.** Mid-strip, the tower is genuinely in two phases at once. Single-phase
   arguments (all-height or all-entropy) each cover their half and fail on the other; the
   splice between the phases is precisely the un-modelled piece.
5. **The certificate asymmetry.** Exhibiting a conflict is one divisibility of one integer.
   Excluding all conflicts is a statement about the non-divisibility, by one chosen prime, of a
   catalogue of integers vastly outnumbering all primes below the ceiling — so exhaustive
   inventory, which closes toy cells exactly, can never close a prize cell. Only structure can.

## 10. What a solution would have to look like

A reader — a procedure with a proof attached — that takes any dark pattern and either extracts
its period or produces a witness of extreme atypicality, with the total supply of possible
witnesses countable within budget. Over the integers such a reader exists and is exact. On a
general screen the missing ingredient is a **partial integer model** of the lamps: enough
faithful lifting from the screen back to true integers to run the exact reader on part of the
tower, with the statistical tools finishing the gas half. Where an accident of the screen
provides that model (the Fermat registrations), the strip closes completely and the answer is
exactly the gratings — a proof of concept that the reader exists when the lifting exists. The
prize, in the end, is the price of a single fact: *a generic prime screen shows the ring's
shadow perfectly and its integers not at all.*

---

## Anchors (image → banked result)

| image | source |
|---|---|
| two transverse geometries, arc vs tree | `GAPSHAPE_FREQUENCIES` §4 (two metrics, fixed point, saturation) |
| darkness window, conditions diagonal per level | `TOWER_MASSGAP` (Theorem T) |
| gratings only, over the integers | Theorem A; per-level rigidity (`TOWER_MASSGAP` §1) |
| certificate integer, cap vs demand | Theorems B/S; `MISSING_MECHANISM` §2 |
| average exact on the gas flank | `FLATWEIGHT` §1; `DEVIATION_REGIME` §2 |
| catalogue across primes, exhaustion, largest-factor statistics | `DEVIATION_REGIME` §3–4 |
| Fermat registration, both signs, cells solved | `LEVEL_DOBROWOLSKI` §3 (dyadic rigidity) |
| fixed point of folding, constant sliver per level | `GAPSHAPE_FREQUENCIES` §4 |
| two phases, freeze front sweeping the strip | `SAMELEVEL_CORRELATION` §4 |
| flanks re-emerging from level bookkeeping | `SAMELEVEL_CORRELATION` §4 (consistency check) |
| center of mass on the moment curve; three beads = curve | `UNIFICATION`; `PROOFCHAIN_elementary` §3 |
| cube vertices on an arithmetic slice | `MISSING_MECHANISM` §1; S-B″ history |
| small machine vs full-state machine | ball DP (`BALLPLUS`); coset/tree automaton (`FLATWEIGHT` §2) |
| conflicts arrive in orbits; powers of two | Theorem Q (Burnside); quantized excess (`LEVEL_DOBROWOLSKI` §5) |
| staircase kisses smooth curve at rate one-half | `DELTA_SANDWICH` phase table |
| ladder = pencils threading gratings, no common core | L1 (coset ladder), `THEOREM_B_norm_descent` |
| zero/infinity kiss | `SHAPES_kiss` (parallel session), `CLASSIFICATION_and_geometry` |
| relative classification as the missing mechanism | `MISSING_MECHANISM` §1, §5 |

**Fences.** Synthesis only: every image above corresponds to a proved theorem, an exact count, or
a measured law already banked in the cited notes; where a picture compresses a caveat (model-case
restrictions, almost-all-fields caveats, heuristic constants), the cited note carries the exact
fence. Nothing in this note is new evidence. The strip remains open. HANDOFF untouched.
