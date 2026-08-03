# Is every fold a new curve snapshot? — yes, on the elliptic lift,
# and the instrument can film it

Orchestrator note (2026-08-03, user: "is every fold(?) a new curve
'snapshot' then? queue tomographer to capture the curves").
Companion to notes/elliptic_curves.md; the instrument feeds R178's
adjudication as data. Not banked.

## 1. The answer, fenced

On the crystal itself (𝔾_m side) every fold lands on the SAME kind
of object — μ_{n/2^l}, a smaller cusp; nothing new to photograph.
But on the ELLIPTIC LIFT (the 2-isogeny costume, elliptic_curves.md
§3) each fold step is a 2-isogeny E_l → E_{l+1}, and a 2-isogeny
generically lands on a genuinely NEW curve — a new j-invariant.
**Yes: in the elliptic costume, fold-time is a walk in the moduli
space of curves, and each step is a snapshot — the j-invariant of
the moment.** The crystal's own tower is the degenerate limit of
this walk (every frame at the cusp j = ∞); the interior walk is
what the instrument can actually film.

Known shape worth measuring rather than asserting: the 2-isogeny
graph of ordinary curves is a VOLCANO — a rim carrying CYCLES
(periodic walks — the closed time the crystal lacks, per the R178
brief's absent-with-reason verdict) and descending trees that
TERMINATE at a floor in finitely many steps (the terminating arrow,
the crystal's own signature). One graph containing both time
signatures — the film should show which one a generic walk sees.

## 2. The instrument (tomographer spec): THE CURVE FILM

Goal: film fold-time as a j-invariant trajectory, and measure the
graph it walks on, at admissible-shaped primes.

BUILD (pure Python, exact 𝔽_p arithmetic, experiments/curve_film.py
+ experiments/curve_film_out.txt + notes/curve_film.md):
1. For each prime p in a sweep chosen to VARY v₂(p−1) — include
   admissible-type primes 97, 193, 257, 577, 769 and low-2-adicity
   controls (e.g. 103, 199, 263) — build the full 2-isogeny graph
   on j-invariants: nodes = j ∈ 𝔽_p, edges j — j' iff
   Φ₂(j, j') = 0, using the classical modular polynomial Φ₂
   (explicit integer coefficients; reduce mod p; for each j find
   the roots of Φ₂(j, Y)). Sanity: edge count vs theory; symmetry
   of the relation; flag the special j = 0, 1728 multiplicities.
2. Classify components: ordinary volcanoes vs supersingular
   cluster (supersingular j's can be detected via a₍p₎ = 0 by
   point-count on one model, or by component shape — state the
   method used). Record per volcano: rim length (cycle size),
   depth (rim-to-floor distance), sizes.
3. THE FILM: from a sample of starting curves, walk descending
   paths to the floor, one frame per step, frame = the current j.
   Render the trajectories (the waterfall idiom from the fall
   film). Record termination depth distributions.
4. THE PRE-REGISTERED QUESTION (either answer is the result):
   how do MAX VOLCANO DEPTH and RIM-CYCLE statistics vary with
   v₂(p−1) across the prime sweep? Admissible primes are exactly
   those with deep 2-power roots of unity rational; does the
   curve side see that depth? Report the correlation table
   neutrally — no interpretation beyond the table.
5. Optional if cheap: per prime, the count of rational 2-torsion
   towers (curves admitting length-k chains of rational
   2-isogenies) vs k — the elliptic "shell occupancy" curve.

FENCES: this is an ANALOGUE instrument on the elliptic side of the
R178 brief — label every output "elliptic lift", never "the
crystal"; the volcano/rim/floor vocabulary is used descriptively
(own-knowledge names allowed in the note but marked as such, since
no scan round has run); no corpus/ROUTES/DEEP edits; the data
feeds R178's adjudication of the volcano resemblance
(named-not-identified in the brief — your table is what pricing it
needs). Standard commit rules (explicit pathspecs, trailer, no
model-ID strings).
