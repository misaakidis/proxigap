# What the tomographer says about the phase problem

Orchestrator note (2026-08-03, user question after the tomographer
landed at 50a6142). Reads the instrument's measured findings against
the banked phase-problem material (R98/R99 homometry; "phase is the
angular," d659371; harith = uniqueness of incomplete tomography,
R144 as landed). Assessment note; one optional extension registered,
not dispatched. Not banked.

## 1. The headline: the verifier does NOT have the phase problem —
##    it has the complementary deficit

The crystallographic phase problem is: measure EVERYWHERE in
frequency, but only INTENSITIES |ĉ(r)|² — complete coverage,
phaseless. The tomographer shows the verifier's measurements are the
opposite projection: every datum it takes is PHASE-COMPLETE (opened
positions give full field values; the bound Diamantane syndromes are
full complex Fourier coefficients S_s = m·c_{−s}, phases included;
the final layer arrives whole) — but coverage is 0.62% of the state
bits. **The spectroscopist loses the angular half of complete data;
the verifier keeps whole samples of an incomplete set.** Two
orthogonal deficits on a (coverage × phase) plane:

- diffraction/Patterson probe: DENSE × PHASELESS — the classic phase
  problem;
- the STARK verifier: SPARSE × PHASED — pure incompleteness, no
  phase loss anywhere in the instrument;
- harith's syndrome probe: WINDOWED × PHASED — full phased values on
  q rows only — a third point, between the two.

All three are non-quorums (the tomography scan's sourced term), and
harith is the uniqueness question for the third. The tomographer is
the first in-repo instrument that MEASURES a non-quorum's size
(0.098% → 100% down the tower) rather than naming it.

## 2. The chi-square finding IS the Patterson lesson, measured in a
##    STARK

The tomographer found opened VALUES statistically uniform (chi-square
18.4 honest vs 18.3 corrupt, both under the 25.0 critical value):
single phased samples carry no distributional signature of
crystallinity — all discriminating information lives in RELATIONS
(fold-consistency pairs, syndromes), none in marginals. That is
crystallography's oldest lesson in new clothing: the Patterson (the
autocorrelation — pairwise relations) carries what no marginal does.
The instrument reproduces the lesson from the opposite corner of the
deficit plane: even WITH phases, pointwise data is worthless until it
is relational.

## 3. The fold channel's blindness is the surface-layer theorem,
##    priced in bits

The fold-consistency channel scored +12,857 bits FOR crystal on the
corrupted word — provably blind to any faithfully folded bad object,
with the terminal and spectral channels doing the rejecting. That is
R140's obstruction (fold-only verifiers see the buried bulk, never
the surface) as a measured likelihood decomposition; and the 65,171
fold pairs with neither element opened — "each a p-element fibre" —
are the untomographed degenerate sector: the fibre degeneracy
(harith's Λ, the phase-problem's in-model avatar) counted inside a
deployed-style verifier's actual view.

## 4. One sentence

**The tomographer says the phase problem is not one problem but one
AXIS of a two-axis deficit: the classic probe is complete and
phaseless, the verifier is phased and incomplete, and harith's probe
sits between — and on the evidence it measured, phases without
coverage buy nothing pointwise (uniform marginals), because in every
corner of the plane the information is relational.**

## Registered (not dispatched): the intensity-mode extension

An optional third mode for the tomographer: give the verifier only
INTENSITIES (|values|² at openings, |syndrome|² per row) and re-run
the estimator suite — placing the classic phase problem INSIDE the
instrument and measuring exactly how many bits of discrimination the
phases were worth (predicted: the syndrome channel's forced-zero
probes survive, the splice detectors weaken). Builder-sized;
register for after the current batches; pre-registration discipline
would apply to the bit-cost prediction.
