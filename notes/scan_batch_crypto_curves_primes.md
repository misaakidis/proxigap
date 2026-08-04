# Scan batch: crypto attacks, sketches, DAS, volcanoes, Thabit,
# Pierpont

Scanner batch (2026-08-04; delivered read-only, transcribed by
the orchestrator). Six items; RESOLVED/UNRESOLVED per item;
primary-vs-secondary sourcing flagged per the R159 discipline.

## 1. Sidelnikov–Shestakov — RESOLVED (secondary-sourced)

V.M. Sidelnikov, S.O. Shestakov, "On insecurity of cryptosystems
based on generalized Reed-Solomon codes," Discrete Mathematics
and Applications, 1992 [SS92]. Breaks GRS-based
McEliece/Niederreiter variants (both framings, dual-equivalent);
efficient (polynomial-time) structural recovery, not a
distinguisher. Mechanism (secondary quote): "for MDS codes it is
easy to find minimal-weight codewords with a given support…; the
ratio between two minimal-weight codewords of a GRS code whose
supports differ in only two coordinates gives a rational function
of degree one." Literature consensus: plain/GRS-RS variants
definitively broken — the standard reason Classic McEliece uses
Goppa codes. NOT primary-fetched (1992 Russian journal); rests on
WCC2013 + arXiv survey citations — flagged secondary.

## 2. Minisketch / Erlay / PinSketch — RESOLVED

PinSketch primary-attributed: Dodis, Ostrovsky, Reyzin, Smith,
"Fuzzy Extractors…," SIAM J. Computing 38(1) 97–139, 2008;
eprint.iacr.org/2003/235. Exact quote: "The 'PinSketch'
construction is the most efficient and flexible of the secure
sketch schemes presented in the paper, and it is linear over
GF(2)… BCH codes can be decoded in time polynomial in the weight
of the received corrupted word." Confirms
syndrome-of-characteristic-vector over GF(2) with BCH decoding —
a BCH syndrome is a vector of power-sum evaluations of the
support at roots of unity, confirming the expected algebraic
form. Erlay: NOT yet deployed in Bitcoin Core mainline (active
review; issues #28646, #30249; claimed ~40% relay-bandwidth
reduction). Sub-gap: Minisketch's own README verbatim
power-sum line not independently re-fetched this round.

## 3. Data Availability Sampling — PARTIALLY RESOLVED

Design CONFIRMED: danksharding uses RS erasure coding 2D
(256×256 → 512×512 cells; 2D KZG; ≥75% availability target, ~75
fixed samples) with random sampling. The specific ask —
an explicit citation of proximity-gaps literature inside
Ethereum's own specs/ethresear.ch — UNRESOLVED: not found this
round, and NOT exhaustively searched (consensus-specs repo and
ethresear.ch not directly swept). The only found link between
"proximity gaps" and Ethereum DAS is a third-party blog about
this program's own prize subject — not independent. Flagged as
genuine-unresolved, not confirmed-absent.

## 4. Volcano / Kohel + Pizer — RESOLVED (with sub-gaps)

Sutherland, "Isogeny volcanoes," arXiv:1208.5370,
ANTS X (2012) 507–530, DOI 10.2140/obs.2013.1.507 —
bibliographically PRIMARY-verified (abstract fetched). Structure
theorem via secondary synthesis: Kohel's theorem — ordinary
ℓ-isogeny components avoiding j = 0, 1728 are ℓ-volcanoes;
vertices per level share an endomorphism ring; the maximal order
has index ℓ^i in the level-i order; level = valuation of the
conductor f (terminology from Fouquet–Morain, who coined
"volcano" — not Kohel's own term). SUB-GAPS: the full-PDF
verbatim theorem text and the specific ℓ = 2 depth formula not
independently re-confirmed. Pizer RESOLVED: "Ramanujan graphs
and Hecke operators," Bull. AMS, 1990 (+ [Piz98]); supersingular
isogeny graphs shown Ramanujan via quaternion algebras /
Eichler / Jacquet–Langlands; graphs first considered by Mestre.

## 5. Thabit number (Wikipedia) — RESOLVED, primary-fetched

Definition: 3·2^n − 1. Second kind (base 2): 3·2^n + 1.
Amicable rule, exact: "When both n and n−1 yield Thabit primes
(of the first kind), and 9·2^(2n−1)−1 is also prime, a pair of
amicable numbers can be calculated as follows:
2^n(3·2^(n−1)−1)(3·2^n−1) and 2^n(9·2^(2n−1)−1)."
**n = 408 CONFIRMED PRESENT** in the page's Thabit-II prime list:
"1, 2, 5, 6, 8, 12, 18, 30, 36, 41, 66, 189, 201, 209, 276,
353, 408, 438, 534…" — the universe prime's exponent sits in a
published table.

## 6. Pierpont prime (Wikipedia) — RESOLVED, primary-fetched

Definition: 2^u·3^v + 1; equivalently p − 1 is 3-smooth.
Constructibility (Gleason): regular m-gon constructible with
compass, straightedge and angle trisector (or paper
folding/conics) iff m = 2^a·3^b·ρ with ρ a product of distinct
Pierpont primes; "the primes N for which Pierpont's construction
works are exactly the Pierpont primes." Density: Gleason
conjectured ~9n Pierpont primes up to 10^n; Θ(log N) heuristic
vs O(log log N) for Mersenne. 577 CONFIRMED PRESENT in the
first-terms table. 3·2^408+1 ABSENT from the page's tables —
but algebraically of Pierpont form (u = 408, v = 1), and its
primality is confirmed independently by item 5's list; the
absence is a table-size artifact (~123-digit number), not a
mathematical exclusion. Flagged as the precise cross-connection
for R191, not a contradiction.

## Summary lines

1 RESOLVED (secondary) · 2 RESOLVED (PinSketch primary; minor
sub-gap) · 3 PARTIALLY RESOLVED (design yes; proximity-gap
citation unresolved-not-absent) · 4 RESOLVED (bibliographic
primary; theorem-text sub-gaps; Pizer venue found) · 5 RESOLVED
primary, n = 408 LISTED · 6 RESOLVED primary, 577 listed,
p* absent-by-table-size.
