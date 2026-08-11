# Literature sourcing sweep: Gauss periods, cyclotomic unit traces, and the period-unit formula

**Scope.** Second sweep, re-targeted on the NEW object from Theorem 73
(`notes/ORCH_the_period_unit.md`): `p·(N(p,ω)+1) = 3^m + u·Tr_{F/ℚ}(η)` with
`η = ∏_{j<m}(1+ζ_p^{ω^j}+ζ_p^{−ω^j})` a unit of the Gauss-period field `F` of degree
`(p−1)/u`, `u=2m`, conjugates `σ_c(η) = ∏_{j<m}(1+2cos(2π cω^j/p))` — products of `m`
factors in `[−1,3]`, one conjugate per coset. The wall: `|Tr_{F/ℚ}(η)|` is never
abnormally large, uniformly in admissible `p`. Five threads plus one short flag.

**A structural identification made during this sweep, used below.** Since
`Gal(ℚ(ζ_p)/F) = ⟨ω⟩` has order `u=2m` and `ω^m = −1` makes the `j` and `j+m`
factors of the full `⟨ω⟩`-product coincide, `η² = N_{ℚ(ζ_p)/F}(1+ζ_p+ζ_p^{−1})`:
**η is (up to sign) the square root of the relative norm, from ℚ(ζ_p) down to the
Gauss-period field, of the classical cyclotomic 3-unit.** This is the exact search
key for thread 3, and it returned nothing published (see below).

## Executive summary

**No bound on the trace (or any conjugate-sum) of this or any comparable cyclotomic
unit exists in the literature; the entire relevant corpus works with the LOGARITHM
of conjugates (geometric-mean / Mahler-measure statements), never the arithmetic
sum of the conjugates themselves.** There is, however, one live and well-developed
literature line that studies almost exactly our object with the sum and product
swapped: the Myerson → Duke → Habegger → Cornelissen–Hokken–Ringeling line on norms
of *additive* Gaussian periods (product-over-cosets of sum-along-orbit; ours is
sum-over-cosets of product-along-orbit). Its strongest result (Habegger 2018) proves
convergence of the coset log-average to a Mahler measure **with an explicit
power-of-p rate, per-prime and uniform in everything except the fixed orbit size**
— the only theorem found in either sweep that controls a period-type quantity at
every large prime rather than on average over primes. The single most promising
lead: adapt that machinery (equidistribution of the orbit `{cω^j/p}` against the
singular integrand `log(1+2cos)`, with Habegger's o-minimal/diophantine control of
near-singular cosets, or Duke's simpler `f=3` argument) to bound
`Tr(η) = Σ_c ∏_j(1+2cos(2πcω^j/p))` — the same orbit sums, exponentiated. The
Schur–Siegel–Smyth literature (Smith, Annals 2024) is relevant only as an
obstruction map: it shows pure archimedean/potential-theoretic constraints permit
very abnormal conjugate distributions, so any proof of the wall must use the
specific arithmetic of `F` and `η`, not general unit geometry.

---

## Thread 1 — Gauss period distribution (Myerson, Duke–Garcia–Lutz, moments, maxima)

**Myerson I.** G. Myerson, *A combinatorial problem in finite fields, I*, Pacific
J. Math. 82 (1979) 179–187 (read in full). Contents: for `G ⊆ F_p^*` a subgroup,
counts representations of a field element as a sum of elements one from each coset
of `G`. Exact cyclotomic evaluations for index `e = 2,3,4` (his Theorems 12–14, via
Gauss's cyclotomy: `e=3` through `4p = c²+27d²`, `e=4` through `p = s²+4t²`), a sign
result (Theorem 15: `N(0) > N` when `q,f` odd), and estimates otherwise. His famous
warm-up (Theorem 1): `±1±2±⋯±n (mod p)` is *perfectly* equidistributed off `0` —
`N(a) = (2^n − (2/p))/p` for `a≠0` — an exact evaluation of a full product of 2-term
kernels `∏(θ^k+θ^{−k})`, structurally the `{±1}`-alphabet ancestor of Step 5 of
Theorem 73. Nothing in part I bounds partial (single-orbit) products or their coset
sums.

**Myerson II** (already banked by the program for equidistribution): *A
combinatorial problem in finite fields, II*, Quart. J. Math. Oxford 31 (1980)
219–231. Contains the asymptotic `1/p·log|Δ| → m(1+X_1+X_2)` for orbit size 3
(his Lemma 21, as cited by Habegger) and **Myerson's Conjecture**: for `G` of fixed
size `f`, the log-norm of the additive Gaussian period converges to
`m(1+X_1+⋯+X_{f−1})` as `p→∞`. Also relevant: Myerson, *Period polynomials and
Gauss sums for finite fields*, Acta Arith. 39 (1981).

**Duke.** W. Duke, *A combinatorial problem related to Mahler's measure*
(math.ucla.edu/~wdduke/preprints/comb.pdf; Bull. LMS 2007) (read in full). Studies
`Δ = ∏_{ℓ∈F_p^*} Σ_{n∈S} ζ^{nℓ}` for arbitrary `S ⊂ F_p`, `|S|=3`. NOTE: with
`S = {0,±1}`, `Σ_{n∈S}ζ^{nℓ} = 1+2cos(2πℓ/p)` is exactly our factor, and Duke's `Δ`
is the *full* product over `F_p^*` — which Theorem 73's Step 5 shows is `±1` (unit
telescoping). Duke's Theorem 2: `1/p·log|Δ| = L′(−1,χ_3) + O(log w(S)/w(S))` where
`w(S)` is the affine width of `S` — vacuous precisely for our `S` (affine image of
`{0,1,2}`, width 3), consistently with `Δ=±1`. His general bound from AM–GM:
`|Δ| ≤ |S|^{p/2−1}` — the analogue at full-product level of the trivial
`3^{m/2}/√p` bound already known to the program. Duke also gave the first
convergence *rate* for Myerson's `f=3` case. Pointer he gives for further
developments: Konyagin & Shparlinski, *Character Sums with Exponential Functions
and their Applications*, CUP 1999, Chapter 10.

**Habegger — the strongest per-prime theorem found.** P. Habegger, *The norm of
Gaussian periods*, Q. J. Math (2018), arXiv:1611.07287 (read in full through §1 and
the statement structure). Theorem 1, exact statement: for `f` a FIXED ODD PRIME,
`G_p ⊆ F_p^*` the subgroup of order `f`, as `p→∞` over `p ≡ 1 (mod f)`:
`(1/(p−1))·Σ_{t=1}^{p−1} log|Σ_{g∈G_p} e^{2πi tg/p}| = m(1+X_1+⋯+X_{f−1}) +
O(p^{−1/(5(f−1)²)})` — a **power-of-p rate, holding at every sufficiently large
admissible p** (not on average over p), proved via Bombieri–Masser–Zannier unlikely
intersections plus the author's o-minimal counting of strong rational approximations
to definable sets; his appendix makes Lawton's Mahler-measure convergence theorem
quantitative. Corollary 2: only finitely many `p` make the additive Gaussian period
of fixed odd prime length a *unit* — an amusing contrast to Theorem 73, where the
multiplicative period is *always* a unit, for structural reasons. Restrictions to
note honestly: `f` an odd prime (his Corollary 21 extends to odd `f`, per the text),
`f` FIXED as `p→∞` (matches our regime: `u=2m` fixed, `p` varies along the rung),
and the statement controls the MEAN OF THE LOG of the orbit sums — the geometric
mean — not the arithmetic mean of orbit products that `Tr(η)` is.

**Ergodic-theory sibling.** Lind, Schmidt & Verbitskiy (Ergodic Th. Dynam. Sys. /
J. reine angew. Math. circa 2013–2014, "atoral polynomials"/periodic-points line):
convergence of averaged `log|P|` over finite subgroups of roots of unity for
polynomials `P` satisfying an intersection condition with the torus — the
dynamical-systems formulation of the same Mahler-measure limit (entropy = Mahler
measure, after Lind–Schmidt–Ward 1990). Same log-only limitation.

**Moments.** Garcia et al., *Moments of Gaussian periods and modified Fermat
curves*, Ramanujan J. (2025), arXiv:2112.13886: for `p−1 = dk` with `k` FIXED,
computes the **fourth absolute moments of additive Gaussian periods exactly for all
but finitely many p**, by reducing to counting points on modified Fermat curves
`ax^d+by^d = cz^d` and applying Hasse–Weil — i.e., per-prime moment evaluations
with algebraic-geometry error terms. Earlier: Duke, Garcia & Lutz, *The graphic
nature of Gaussian periods*, PAMS 143 (2015) 1849–1863 (arXiv:1212.6825, read the
theorem statements): Theorem 6.3 proves the values of cyclic supercharacters
(= Gaussian periods, orbit size `d` fixed, `d | p−1`) lie in and equidistribute
onto the image of an explicit Laurent-polynomial map `g: [0,1)^{φ(d)} → ℂ`
(pushforward of Haar measure) — the "torus law" the program already has via Myerson
II, here in supercharacter language, with follow-ups (Eischen–Garcia *A Gallery of
Gaussian periods* 2020; *Visual aspects of Gaussian periods and analogues*, IJNT
2024). **On maxima:** no paper found on maxima/large-values of Gaussian periods
over the coset space for fixed `p` (searched directly; the "large values" literature
that surfaced concerns Weyl sums and theta/Gauss sums, different objects).

**Verdict: AVERAGED (log-averages over cosets with per-prime rates; 4th moments
per-prime via point counts) — no trace/arithmetic-mean bounds, no maxima results.**
The regime (orbit size fixed, `p→∞`) matches ours exactly; the functional applied
to the orbit does not.

---

## Thread 2 — Traces and conjugate-sums of cyclotomic units

**Nothing published bounds `Tr_{F/ℚ}(ε)` for cyclotomic units.** Searched: "trace
of cyclotomic unit," "conjugates of cyclotomic units distribution," and the
signature/sign literature. What exists is about SIGNS, not sizes:

- D. L. Davis, *On the distribution of the signs of the conjugates of the
  cyclotomic units in the maximal real subfield of the qth cyclotomic field, q a
  prime*, PhD thesis, Caltech, 1969 (thesis.library.caltech.edu/9554) — the lone
  dedicated study of conjugate-sign statistics of the classical units
  `u_k = (ζ^k−ζ^{−k})/(ζ−ζ^{−1})`.
- Dummit–Kisilevsky–Voight-adjacent line: *Signature ranks of units in cyclotomic
  extensions of abelian number fields*, Pacific J. Math. 298 (2019) 285–298
  (arXiv:1809.02185), and *A note on the equivalence of the parity of class numbers
  and the signature ranks of units in cyclotomic fields*, Nagoya Math. J.
  (arXiv:1812.04973) — signature (sign-pattern) ranks of units, tied to parity of
  `h⁺`; again signs only, no magnitudes.

**Wikipedia, read whole pages.** "Cyclotomic unit": definition, generation of the
group by `(ζ^a−1)/(ζ−1)` for prime-power `n`, the index formula — index of real
cyclotomic units in all real units EQUALS `h⁺` (class number of the maximal real
subfield; Kummer for `p` prime, Sinnott in general with a `2^a` fudge factor for
composite conductor) — distribution relations, See-also: elliptic units, modular
units; references Lang, Narkiewicz, Washington. Nothing on sizes/traces.
"Gaussian period": definition via `Tr_{ℚ(ζ)/L}(ζ^j)`, Fourier duality with Gauss
sums, Ramanujan sums as the principal-character case (`c_p(n) = Tr(ζ_p^n)` — the
formula Theorem 73 generalizes), quadratic-period evaluations; no size results
beyond `|Gauss sum| = √p`.

**The index formula as an inequality-direction fact.** The only "size" statement
classical theory attaches to cyclotomic units is the REGULATOR-level identity
underlying the index formula: `[E : C] = h⁺` says the log-embedding lattice of
cyclotomic units has covolume `h⁺·Reg(F)`. This bounds the product/geometry of
`log|σ_c(ε)|` in an *aggregate* (determinant) sense and says nothing about the
archimedean sum `Σ_c σ_c(ε)`. No sharpening in the trace direction found anywhere.

**Verdict: NOTHING FOUND on trace/magnitude; only sign-distribution results (Davis
1969; signature-rank papers 2018–19) and the index/regulator formula.**

---

## Thread 3 — The specific unit `(1−ζ³)/(1−ζ)`, its norms to subfields, orbit products

**Search key (from the identification above): `η² = N_{ℚ(ζ_p)/F}(1+ζ+ζ^{−1})` — the
relative norm of the classical 3-unit down to the Gauss-period field.** Searched
directly for published evaluations or estimates of relative norms of `1+ζ+ζ^{−1}` /
`(1−ζ³)/(1−ζ)` to proper subfields of `ℚ(ζ_p)`, and for products
`∏_j(1+2cos(2πcω^j/p))` along multiplicative orbits ("products of Dirichlet
kernels along orbits", "products of cosines" variants). **Nothing found.** What the
literature does contain:

- **Full-group products** (all of `F_p^*`): classical and easy (telescoping — the
  content of Theorem 73 Step 5; Duke's `Δ` above; Myerson's Lemma 3-style
  evaluations). Known, exact, and already internalized by the program.
- **Log-averages of orbit sums** (thread 1's Mahler-measure line): the closest
  living literature, discussed above.
- **Relative traces as subfield generators**: *Gaussian periods in cyclotomic
  fields and relative traces as generators of intermediate subfields*, RACSAM 113
  (2019) (Springer s13398-018-0550-8) — constructs primitive elements of subfields
  via relative traces of `ζ`; purely algebraic-generation, no size estimates.
- **Jacobi sums / Gauss sum evaluations** (Berndt–Evans–Williams, *Gauss and Jacobi
  Sums*, Wiley 1998, ch. 10 — the standard reference Habegger cites for period
  facts): exact evaluations for small index/order, absolute values `√p` — these are
  the *additive-character* companions; no product-along-orbit objects. The
  Kloosterman/Salié evaluation literature was checked for products of Dirichlet
  kernels along multiplicative orbits: nothing of that shape found (Salié sums
  evaluate via `2√p·cos`, a different mechanism).

**Verdict: NOTHING FOUND** — the specific object (partial/orbit-restricted norm of
the 3-unit, or equivalently the coset system of products `σ_c(η)`) appears to be
unstudied. Its full-group degenerations are classical; its orbit-restricted form is
new territory. (This also means: no counterexample material here either.)

---

## Thread 4 — Small/large values of unit traces, Lehmer-flavored

**Lehmer / Schinzel–Zassenhaus / house.** V. Dimitrov, *A proof of the
Schinzel–Zassenhaus conjecture on polynomials*, arXiv:1912.12545 (2019): a monic
integer irreducible non-cyclotomic `P` of degree `n` has a root of modulus
`≥ 2^{1/(4n)}` — house `≥ 1 + (log 2)/(4n)`. Proved via the Pólya rationality
theorem and transfinite-diameter (logarithmic capacity) estimates. Direction:
LOWER bounds on the largest conjugate of a non-torsion algebraic integer/unit.
Gives nothing in the upper-trace direction: our conjugates are bounded
(`|σ_c(η)| ≤ 3^m`) automatically and the wall is about the *sum* not the *max*.
(The 1709.03771 "proof of Lehmer" preprint that surfaces in searches is not
accepted; Lehmer proper remains open — irrelevant either way to an upper trace
bound.)

**Schur–Siegel–Smyth trace problem — resolved, in the "flexibility" direction.**
A. Smith, *Algebraic integers with conjugates in a prescribed distribution*, Ann.
of Math. 200 (2024) 71–122 (arXiv:2111.12660): for a compact `Σ ⊂ ℝ` satisfying
technical conditions, gives a **necessary and sufficient condition** for a
probability measure on `Σ` to be the weak limit of conjugate-distributions of
algebraic integers with all conjugates in `Σ`; consequence: infinitely many totally
positive algebraic integers with `tr(α) < 1.89831·deg(α)`, breaking the conjectured
`2−ε` barrier (prior records: Wang–Wu–Wu 1.793145 as the proven lower bound
direction, arXiv:2401.03252 "New lower bounds for the Schur–Siegel–Smyth trace
problem" 2024 continues that side). Methods: logarithmic potential theory and a
delicate construction; see also *Limiting distributions of conjugate algebraic
integers* (arXiv:2302.02872) and *Potential energy of totally positive algebraic
integers* (arXiv:2202.05235).

**Do those methods run in the upper direction? — the honest reading.** The SSS
literature's *lower-bound* side (auxiliary polynomials, semi-infinite LP against
test polynomials `Q`: `tr(α)/deg ≥ Σ c_i log|Res(P,Q_i)|`-type inequalities) is
intrinsically a lower-bound machine for totally positive integers: it exploits
`α > 0` and arithmetic (resultant integrality) constraints. Nothing dual was found
that upper-bounds the trace of a unit of bounded house — and Smith's flexibility
theorem explains WHY nothing can exist at this level of generality: measures on
`[−1,3]` (rescale: on a `capacity ≥ 1` interval) concentrated near the right
endpoint ARE achievable as conjugate distributions of algebraic integers, provided
his conditions hold — i.e., **there is no purely archimedean/potential-theoretic
obstruction to a totally real algebraic integer of bounded house having abnormally
large trace.** A proof of the wall must therefore use what Smith's construction
does not have: the prescribed field `F` (Gauss-period field of prime conductor),
the prescribed unit `η`, and their Galois/arithmetic rigidity. Two structural
facts available in our setting that generic constructions lack: (i) the unit
constraint `Σ_c log|σ_c(η)| = 0` (norm ±1) plus the ladder of same-shape
constraints from the alphabet units; (ii) the forced congruence
`u·Tr(η) ≡ −3^m (mod p)`. Smith-type flexibility says: use them or fail.

**Verdict: NOTHING FOUND in the needed (upper) direction; the SSS/potential-theory
literature is a LOWER-bound and FLEXIBILITY (counterexample-adjacent) machine.
Reported exactly: Smith's NASC theorem and the 1.89831 record; Dimitrov's
`2^{1/(4n)}` house bound.**

---

## Thread 5 — Stickelberger / p-adic

**Gross–Koblitz.** B. Gross & N. Koblitz, Ann. of Math. 109 (1979); Wikipedia page
read in full: `τ_q(r) = −π^{s_p(r)} ∏_{0≤i<f} Γ_p(r^{(i)}/(q−1))` for `q=p^f`,
where `s_p(r)` is the base-`p` digit sum and `r^{(i)}` the digit rotations; `π` a
fixed root of `π^{p−1} = −p`. Generalizes Stickelberger's theorem (whose Wikipedia
page was also read in full: Stickelberger element `θ = (1/m)Σ a·σ_a^{−1}`,
Stickelberger ideal annihilates the class group; See-also: Gross–Koblitz,
Herbrand–Ribet, Thaine, Jacobi/Gauss sums). Applicability to `η`: Gross–Koblitz
computes **p-adic valuations of Gauss sums** (elements whose prime factorization is
concentrated above `p`). Our `η` is a **unit** — all its valuations vanish
identically, which is exactly Theorem 73's Step 5 — so Stickelberger/Gross–Koblitz
machinery has, as far as this sweep can determine, **no non-trivial purchase on η
itself**; its potential use is on the *trace's congruences* (the program's forced
congruence `u·Tr(η) ≡ −3^m (mod p)` is the degree-zero shadow; higher Stickelberger
leverage would need a second, independent congruence, and no template for that was
found in print).

**Gras conjecture / Mazur–Wiles.** Wikipedia "Gras conjecture" + "Main conjecture
of Iwasawa theory" read; Rubin's *Euler Systems* notes and Sharifi's Arizona
Winter School notes surveyed via search. The Gras conjecture (proved by Mazur &
Wiles 1984 via the Main Conjecture; simpler proof Kolyvagin/Rubin via Euler systems
of cyclotomic units, using Thaine's method) states: for each odd character `χ` of
`Gal(F/ℚ)`, `|A_χ| = |(E/C)_χ|` — the `χ`-eigenspace of the `p`-part of the class
group has the same order as the `χ`-eigenspace of units-mod-cyclotomic-units. This
is an **algebraic cardinality identity** (orders of finite modules), the
eigencomponent refinement of the index formula `[E:C]=h⁺`. **No quantitative
version bounding archimedean conjugate sums of specific cyclotomic units exists or
is plausible from this machinery** — Iwasawa theory measures `p`-adic module
lengths, which are blind to the archimedean size distribution the wall concerns.
Searched for any bridge ("quantitative Gras", "effective Main Conjecture bounds on
units"): nothing.

**Verdict: NOTHING FOUND — and a structural reason recorded: η's unit-ness makes
the entire valuation-theoretic (Stickelberger/Gross–Koblitz/Iwasawa) toolkit
degenerate on it; only its trace congruences mod p survive as p-adic content, and
the program already has the first of those.**

---

## Short flag — QMC figures of merit vs. cyclotomic units

Searched directly for any recognition in the QMC/lattice-rule literature that
`R(z,p)` (or `P_α`, or the Zaremba/Babenko index `ρ`) for Korobov power generators
is the trace of a cyclotomic unit, or any appearance of cyclotomic/circular units
in the figure-of-merit literature (Niederreiter, Sloan–Joe, Dick–Kritzer–
Pillichshammer, L'Ecuyer's LatMRG guide). **Nothing found.** The QMC literature
treats `R(z,p)` as a combinatorial/analytic quantity; the "cyclotomic" lattices
appearing in searches (Experimental Math. 4 (1995) "Computations of cyclotomic
lattices"; the ideal-lattice crypto corpus) are unrelated to figures of merit. As
far as this sweep can determine, **the identification `p(N+1) = 3^m + u·Tr(η)` has
no antecedent in the QMC literature** — Theorem 73 appears to be genuinely new
there, which also means no one has already mined the unit-trace route for a
figure-of-merit bound (in either direction: no theorem, and no known obstruction).

**Verdict: NOTHING FOUND — the connection appears novel.**

---

## Closing: ranked leads

1. **Adapt the Habegger/Duke per-prime orbit-equidistribution machinery from
   `Σ_c log|orbit sum|` to `Σ_c ∏_j(orbit factors)` (thread 1).** This is the only
   literature line that (a) works in exactly our regime — orbit size fixed, `p→∞`,
   per-prime statements with explicit power-of-`p` rates — and (b) has already
   solved its hard analytic problem (controlling the near-singular cosets, where
   `log` blows up, via o-minimal/diophantine counting in Habegger's case; via
   direct width arguments in Duke's `f=3` case). For the trace, the analogous
   danger is cosets where all `m` factors sit near the maximum 3 (the
   `near-singular` set of the function `∏(1+2cos)`); the same
   orbit-approximation-to-torus technology is the natural instrument for showing
   few cosets can be simultaneously extreme. Concretely: Theorem 73 +
   equidistribution-with-rate of `{(cω^0/p, …, c ω^{m-1}/p)}` against the (smooth,
   bounded!) integrand `∏(1+2cos 2πx_j)` — note the integrand for the TRACE is
   bounded (no log singularity), which is *easier* than what Habegger handled; the
   difficulty transfers to the exponential size `3^m` of the sup-norm against the
   number `(p−1)/u` of sample points, i.e. a sup-norm/discrepancy tradeoff, which
   is where the program's existing Fourier/first-moment control would have to be
   spliced in.
2. **Per-prime moment evaluations via point counts (thread 1, Garcia et al.
   template).** The 4th-moment-of-periods paper shows coset-space moments of
   period-type objects can be computed *exactly per prime* by counting points on
   explicit curves/varieties with Hasse–Weil error. The second moment
   `Σ_c σ_c(η)²` of our multiplicative periods is `Tr_{F/ℚ}(η²)` — by the same
   orthogonality collapse, a count of paired ternary accidents, i.e., a point
   count on an explicit variety. If low moments of `{σ_c(η)}` can be evaluated or
   Hasse–Weil-bounded per prime, Markov/Chebyshev over the coset space converts
   them into exactly the "not many conjugates simultaneously large" statement the
   wall needs. This route stays entirely inside proved technology (Weil bounds),
   with the open question being whether the relevant varieties have controllable
   geometry for `m=128`.
3. **Heed the two negative structure results found (threads 4 and 5).** Smith's
   flexibility theorem (Annals 2024) rules out purely archimedean/potential-
   theoretic proofs of the wall; η's unit-ness rules out valuation-theoretic
   (Stickelberger/Gross–Koblitz/Iwasawa) attacks on η itself. Together they sharpen
   where a proof must live: in the interplay of the SPECIFIC orbit structure
   (lead 1) or the SPECIFIC point-count arithmetic (lead 2) — not in general unit
   geometry and not in p-adic valuation theory. Programs that respect this
   triage will not waste rounds on those two dead quadrants.

**Surprise worth recording.** Duke's general-`S` object `Δ = ∏_{ℓ∈F_p^*}Σ_{n∈S}ζ^{nℓ}`
specializes at `S={0,±1}` to the full-group version of our product — and his
Theorem 2 is *vacuous precisely for our S* (affine width 3, the minimum possible),
with the vacuity being the shadow of the fact that our `Δ` is a unit (`±1`).
The program's Theorem 73 thus sits exactly in the blind spot of the one prior
theorem that came closest to touching it: the accident count lives in the
width-3/unit-degenerate corner where the additive-period literature's error terms
collapse to nothing, and the entire content moves into the coset-resolved trace
that no one has studied.
