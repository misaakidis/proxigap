# Literature sourcing sweep: N(p,ω) as a Korobov-lattice / power-generator object

**Scope.** This is a pure literature-sourcing sweep for the object
`N(p,ω) = #{ v ∈ {0,±1}^m \ {0} : Σ_{j<m} v_j ω^j ≡ 0 (mod p) }`, freshly identified
as the classical Korobov/power-generator figure of merit `R(z,p)` for the rank-1
lattice rule with generator `z=(1,ω,...,ω^{m-1})`. Goal: find any published bound
`poly(m)·(1+3^m/p)` on `N(p,ω)` valid for EVERY admissible `(p,ω)` (not just on
average), or a counterexample, or an adaptable technique. Nothing here re-derives
the already-closed baseline (average-case first moment, trivial Cauchy–Schwarz
`3^{m/2}/√p` bound, BGK vacuity, Ehrhart/Minkowski-threshold miss, pairwise-resultant
local bound) — that is treated as given.

## Executive summary

**No usable uniform bound exists in the literature.** Every body of work that
touches this object — QMC lattice-rule theory, Shparlinski-school exponential
sums for the power generator, small-solutions-of-congruences theory, Ring-LWE/NTRU
ideal-lattice regularity theory, and finite-field Furstenberg-style transversality —
either (a) proves only an *average-over-generator* or *average-over-prime*
statement, or (b) proves a genuine per-instance (fixed generator) bound but one
that provably requires the multiplicative order of the generator to be a positive
power of `p` (order `≥ p^{c}`, `c>0`), which is vacuous for us since `ord(ω)=2m =
O(log p)`. Two independent literatures (geometry-of-numbers/Ehrhart, already known
to the program, and cryptographic ideal-lattice "regularity" theory, newly found
here) hit the *exact same* `p^{1/m}` Minkowski threshold as the boundary of what
smoothing/averaging techniques can reach — a reassuring cross-validation that this
threshold is a structural fact about the problem, not an artifact of one proof
method. The single most promising concrete lead is thread 5: the binary-recurrence
primitive-divisor theorems (Zsygmondy → Bilu–Hanrot–Voutier → Bugeaud–Corvaja–Zannier,
the last via Schmidt's Subspace Theorem) are a **complete, sharp result for the
2-term case** of exactly this "shared large prime factor" question, and — as far as
this sweep could determine — have **never been generalized to m-term / cyclotomic
norm forms**. That gap looks like the most natural target for new work, since the
underlying machinery (Subspace Theorem applied to S-unit / norm-form equations) is
mature and in principle m-term-capable.

---

## Thread 1 — QMC / Korobov lattice rules

**What exists.** The classical theory (Korobov 1959–63; Hua & Wang, *Applications
of Number Theory to Numerical Analysis*, Springer 1981; Niederreiter, *Quasi-Monte
Carlo methods and pseudo-random numbers*, Bull. AMS 84 (1978) 957–1041; Niederreiter,
*Random Number Generation and Quasi-Monte Carlo Methods*, SIAM CBMS 63, 1992; Sloan
& Joe, *Lattice Methods for Multiple Integration*, Oxford UP, 1994; Dick, Kritzer &
Pillichshammer, *Lattice Rules*, Springer SSCM 58, 2022) studies exactly the
generating vector `z=(1,a,a²,…,a^{s-1}) mod n` and its figure of merit `R(z,n)`
(equivalently `P_α`, the spectral test `ρ`). The dominant paradigm throughout this
literature, confirmed repeatedly in this sweep, is the **existence theorem**: "there
exists `a ∈ [1,n)` with `R(z,n) = O(n^{-1}(log n)^s)`", proved by averaging `R` over
all `a` and pigeonholing — structurally identical to the program's own already-closed
average-case bound. The component-by-component (CBC) construction literature
(Dick–Pillichshammer, Kuo, Wang, Nuyens) builds explicit *good* `a` by a greedy
search validated against the averaged bound, but offers no *a priori* guarantee for
an *externally given* `a` (here `a=ω` is forced by the number-theoretic constraint
`ord(ω)=2m`, not chosen for lattice quality). Web search on "good extensible Korobov
rules," "randomised lattice rule algorithm... pre-determined generating vector"
independently confirms: "although proofs remain non-constructive in showing
existence... the ambient search space collapses... but the proof relies on
concentration results and is therefore non-constructive" — i.e. still an averaging
statement.

**A genuine per-fixed-generator result — but vacuous here.** Bhakta & Shparlinski,
*Exponential Sums with Sparse Polynomials and Distribution of the Power Generator*,
arXiv:2412.07989 (Dec 2024), Theorem 2.9: for `ϑ` of multiplicative order `T mod p`
and `τ` the period of `u_n = e^n ϑ`, for any FIXED `s≥1` and `N≤τ`,
`D_{e,ϑ,s}(p,N) ≤ N^{-1/2} p^{1/2-0.5ρ_{2s}+o(1)}`, where `ρ_r=κ_r(3/92)` is a small
saving coming from their sparse-exponential-sum induction (Theorems 2.1/2.3, itself
built on Cochrane–Pinner and Shkredov bounds). This is a bound for a **fixed** `e`
(not averaged) — but the authors state explicitly it is "nontrivial [only] for
`τ ≥ N ≥ p^{1-ρ_{2s}+ε}`" i.e. it requires the generator's order to be within a
`p^{o(1)}` factor of `p` itself. Here `ord(ω)=2m` is `O(log p)`, i.e. `p^{o(1)}` in
the *wrong direction* — this result, the most modern per-generator bound findable,
is exactly as vacuous as the already-known BGK bound, for the same structural reason
(order too small).

**Wikipedia.** Checked in full: "Low-discrepancy sequence" and "Quasi-Monte Carlo
method" — neither mentions Korobov, lattice rules, rank-1 lattice rules, or figure
of merit at all (confirmed by reading the complete pages, including See-also/
references). No dedicated "Korobov sequence" or "Rank-1 lattice rule" Wikipedia page
exists (404). "Spectral test" **does** exist and is directly on-topic for the
*concept* (Marsaglia 1968; Knuth 1981, vol. 2; L'Ecuyer 1991/1999; Steele & Vigna
2020) but is scoped to linear congruential generators, is a diagnostic/construction
tool not a uniform theorem, and its "See also" trail does not lead to any per-generator
bound either.

**Adjacent named result worth flagging:** Zaremba's conjecture (bounded partial
quotients ⇒ good 2-D lattice generators) is the one place in this literature where
*explicit, non-averaged* "good generator" statements are pursued and partially proven
(Bourgain–Kontorovich and others) — but it is intrinsically 2-dimensional (continued
fractions), with no known path to `m≈128` dimensions.

**Verdict: AVERAGES OVER GENERATOR** (the entire classical/CBC paradigm), plus one
**TRUE UNIFORM (per-fixed-generator) BOUND reported exactly above (Bhakta–Shparlinski
2024, Thm 2.9)** that is vacuous in our order regime.

---

## Thread 2 — Power-generator exponential sums / pseudorandomness (Shparlinski school)

**What exists.** A large, active body of work: Friedlander & Shparlinski, *On the
distribution of the power generator*, Math. Comp. 70 (2001) 1575–1589; Friedlander,
Hansen & Shparlinski, *On character sums with exponential functions*, Mathematika
47 (2000) 75–85; Friedlander, Pomerance & Shparlinski, *Period of the power generator
and small values of Carmichael's function*, Math. Comp. 70 (2001) 1591–1605; Ostafe &
Shparlinski, *On the power generator and its multivariate analogue*, J. Complexity 28
(2012) 238–249; Kurlberg & Pomerance, *On the period of the linear congruential and
power generators*, Acta Arith. 119 (2005) 149–169; Ostafe, Shparlinski & Voloch,
*Weil sums over small subgroups*, Math. Proc. Camb. Phil. Soc. 176 (2023) 39–53; and
the Bhakta–Shparlinski 2024 paper already discussed under Thread 1.

**Konyagin / Bourgain–Glibichuk–Konyagin (BGK) and successors.** The foundational
tool for exponential sums over multiplicative subgroups (Konyagin, *Bounds of
exponential sums over subgroups and Gauss sums*, Proc. 4th Intern. Conf. Modern
Problems of Number Theory, Moscow, 2002, 86–114; the BGK line; Shkredov's papers on
"exponential sums over multiplicative subgroups of medium size," Finite Fields Appl.
30 (2014); "additive shifts of multiplicative (almost-)subgroups," Bourgain–Glibichuk
2011/2015) is uniformly built around subgroups of size `≥ p^δ` for some fixed `δ>0`
— i.e. the sum-product/incidence machinery genuinely needs a subgroup that is a
positive power of `p`. This sweep found no refinement, digit-structured or
otherwise, that reaches subgroup size `O(log p) = p^{o(1)}`. This directly confirms
(from an independent literature, not just the program's own analysis) that the
BGK-vacuity finding is not an artifact of the program's specific formulation — it is
the known hard floor of this entire technique class. "Weil sums over small subgroups"
(Ostafe–Shparlinski–Voloch 2023), despite its title, is consistent with this floor
(its "small" is still `p^ε`-scale, per the paper's abstract and its position in the
Bhakta–Shparlinski reference list alongside the other `p^δ`-regime papers); this
sweep did not find any stated regime below `p^{o(1)}` order handled by this line of
work.

**Sparse/digital polynomials (Ostafe–Shparlinski).** Their broader "sparse
polynomials modulo p" program (feeding into the Bhakta–Shparlinski bounds above)
targets bounds that hold uniformly in the *degrees* of a sparse polynomial's
monomials, not in the size of the ambient group — this is a different axis of
generality from what we need (subgroup order) and does not relax the order
requirement.

**Verdict: AVERAGES OVER GENERATOR / requires polynomial-in-p subgroup order** — no
result found giving a nontrivial bound for a fixed generator of order `p^{o(1)}`
(here `2m`). Searched: Shparlinski's full manuscript list (web.maths.unsw.edu.au/
~igorshparlinski/Publ.html), BGK and its refinements, Ostafe–Shparlinski(–Voloch)
sparse/small-subgroup papers, Kurlberg–Pomerance period results.

---

## Thread 3 — Small solutions of congruences (Heath-Brown, DFI, Fouvry)

**What exists.** Heath-Brown's ternary quadratic congruence work: for an integral
ternary quadratic form `Q` with `gcd(det Q,q)=1`, there is a nontrivial solution to
`Q≡0 (mod q)` of height `≪ q^{5/8+ε}`; Heath-Brown conjectured height `≪ q^{1/2+ε}`
is achievable, proven by Cochrane in the fixed-form/`q→∞` case with exponent exactly
`1/2` (Cochrane, cited via the "Small solutions of generic ternary quadratic
congruences to general moduli" line of papers, arXiv:2408.15360 and predecessors);
Heath-Brown also gave examples with `gcd(det Q,q)>1` where no solution of height `≪
q^{2/3-ε}` exists, showing the coprimality hypothesis is load-bearing. Duke–
Friedlander–Iwaniec-style work and the classical two-variable linear congruence
`ax≡y (mod p)` (solvable with `|x|,|y| ≪ √p` via continued fractions, essentially
folklore/pigeonhole) is the base case of this whole area. Also checked: Ana Zumalacárregui,
Ognian Trifonov, and the "Small Solutions to Linear Congruences and Hecke
Equidistribution" (math.ias.edu/~akshay/research/andreas.pdf) line, and "Short
Solutions to Homogeneous Linear..." (arXiv:2409.14375).

**Regime mismatch — this is the key finding.** Every result found in this thread
is about a **small, fixed number of variables (2–4)** with a box side that is a
**fractional power of the modulus** (`q^{1/2}`, `q^{5/8}`, `q^{2/3}`). Our problem is
the opposite: `m≈128` variables with box side **fixed at O(1)** (ternary,
independent of `p`). None of the circle-method / Weil-bound techniques underlying
this literature are built to reach a regime with box side `O(1)` in `m→∞` dimensions;
they are fundamentally few-variable results whose whole content is squeezing the box
side *down* from `q^{1}` (trivial) toward `q^{1/2}` — i.e., a different asymptotic
axis than the one we need (many variables, box side already far below any such
threshold). No paper found that extrapolates this machinery to `m`-many variables
with `O(1)` box side.

**Verdict: NOTHING FOUND applicable** — searched Heath-Brown ternary quadratic
congruences and its `[gcd(det Q,q)]` counterexample, Cochrane's improvement, Duke–
Friedlander–Iwaniec/Fouvry bilinear-form literature, "small solutions of linear
congruences" search terms broadly. Regime mismatch (few dimensions / large box vs.
our many dimensions / O(1) box) is the honest reason, not a gap in search effort.

---

## Thread 4 — Ideal lattices / Ring-LWE / NTRU

**What exists — and a striking cross-validation of the Minkowski-threshold finding.**
Stehlé & Steinfeld, *Making NTRU as Secure as Worst-Case Problems over Ideal
Lattices*, EUROCRYPT 2011 (full version at perso.ens-lyon.fr/damien.stehle/downloads/
ntruenc.pdf), Theorem 2 / Lemma 9–10, works in **exactly our ring family**: `n=2^j`,
`Φ=x^n+1` splitting into `n` linear factors mod prime `q` (their `q` is our `p`).
Their "regularity" result bounds the probability that a discrete-Gaussian-sampled
element (of width `σ`) lands inside one prime ideal factor `I=(q,Φ_k)` of `R_q`
(exactly our prime ideal `(p,x−ω)`): the bound `Pr[f≡0 mod I] ≤ 1/q + 2δ` is only
established for sampling width `σ ≥ poly(n)·q^{1/n+ε}` — i.e. **at or above the
Minkowski bound `q^{1/n}=p^{1/m}`**, matching, digit for digit, the exact threshold
the program already identified independently via Ehrhart/geometry-of-numbers theory.
The paper is explicit about *why* smaller widths fail: `R_q` contains `n` proper
prime ideals of index `q` (density `1/q` each), and for `m` ring elements sampled
from a *narrower* distribution, "the probability `≈ n/q^m` that all of the `a_i`'s
fall into one such ideal... is non-negligible for small `m`" — i.e. below the
Minkowski/regularity threshold, landing in a fixed prime ideal is *not* a rare event
the theory can rule out; it is exactly the phenomenon under study here, independently
recognized (without reference to the proximity-gap problem) by an unrelated
cryptography paper. This is not a new bound for us, but it is strong evidence the
`p^{1/m}` wall is a genuine, technique-independent barrier, not an artifact of one
proof strategy.

**The Gaussian heuristic: assumed, not proved, in exactly the small-radius regime.**
Cryptographic security estimates for Ring-LWE/NTRU/Ideal-SVP routinely assume the
"Gaussian heuristic" — that the number of ideal-lattice points of norm `≤ r` is
`≈ vol(ball)/covolume` — for radii *below* the proven regularity/smoothing threshold;
this is flagged in the literature as heuristic (e.g., discussions around "Mildly
Short Vectors in Cyclotomic Ideal Lattices in Quantum Polynomial Time," Cramer–Ducas–
Peikert–Wesolowski, JACM 2021 / arXiv, and "On the Shortness of Vectors to be found
by the Ideal-SVP Quantum Algorithm," eprint 2019/234) but is not proved at radii
this small — no theorem found closing this gap for `{0,±1}`-coefficient (or any
fixed bounded-coefficient) elements specifically.

**Known counterexample-adjacent precedent, same ring family.** Cramer, Ducas,
Peikert & Regev, *Recovering Short Generators of Principal Ideals in Cyclotomic
Rings*, EUROCRYPT 2016 (eprint 2015/313): for **prime-power (including power-of-2)
cyclotomic rings**, principal ideals with an unusually short generator have that
generator recoverable in polynomial (quantum: fully poly) time via the log-unit
lattice — i.e. a concrete, structured family in *our exact ring family* where the
naive "independence/Gaussian-heuristic" picture for ideal lattices is provably beaten
by exploiting extra algebraic structure (units, not just the ideal itself). This is
about a *single* distinguished generator, not the *count* of bounded-coefficient
elements in the ideal, so it is not literally a counterexample to a `N(p,ω)` bound —
but it is the closest thing found in the literature to a documented case of "special
structure in power-of-2-cyclotomic ideal lattices defeats a naive heuristic," and is
worth the program's attention as a precedent/technique source.

**Verdict: PARTIAL** — no proved uniform bound on `N(p,ω)`-type counts, but a
genuine cross-validation of the Minkowski/`p^{1/m}` threshold from an independent
literature, plus one documented "heuristic-defeating structure" precedent (CDPR) in
the identical ring family.

---

## Thread 5 — Primitive divisors and gcd bounds for recurrence/norm forms

**The binary case is completely and sharply resolved.** Zsygmondy's theorem (1892;
also Birkhoff & Vandiver 1904 for integers): `a^n − b^n` has a primitive prime
divisor for every `n>6` (finitely many small exceptions, fully classified).
Bilu, Hanrot & Voutier, *Existence of primitive divisors of Lucas and Lehmer
numbers*, J. reine angew. Math. 539 (2001) 75–122 (with an appendix by Mignotte) —
the BHV theorem — extends this completely to Lucas and Lehmer sequences (`α,β` roots
of a quadratic): every `n>30` term has a primitive divisor, with the full finite list
of exceptions for `n≤30` given (combining BHV with earlier Voutier/Abouzaid work).
This is the sharp, fully effective, all-`n` binary-recurrence analogue of exactly our
"how many large primes can two given vectors share" question, and it is why the
program's own pairwise-resultant local bound (≤3, empirically 1) is *believable*: it
sits in the same family as a completely solved classical problem.

**The `gcd` growth-rate refinement.** Bugeaud, Corvaja & Zannier, *On the residues of
certain sums of $S$-units modulo $p$* / the gcd result usually cited as Bugeaud–
Corvaja–Zannier 2003 (announced C. R. Acad. Sci. Paris; developed further in Corvaja–
Zannier, *Some new applications of the Subspace Theorem*, Compositio Math. 131 (2002)
319–340): for multiplicatively independent integers `a,b≥2` and any `ε>0`,
`log gcd(a^n−1, b^n−1) < εn` for all but finitely many `n` — i.e. `gcd(a^n−1,b^n−1)
≪_ε e^{εn}`, proved via Schmidt's Subspace Theorem applied to an S-unit equation.
This is precisely a **quantitative, uniform-in-n** version of "how much can two
values of two different exponential/recurrence sequences share," in the shape we
want (subexponential/`poly`-type saving, not just existence).

**No m-term / cyclotomic-norm-form generalization found.** This sweep searched
explicitly for a generalization of Zsygmondy/BHV/BCZ-type "primitive divisor" or
"bounded shared-factor" theorems from the *binary* case (quadratic recurrences /
2-term norm forms) to `m`-term or cyclotomic-type norm forms (our object (d):
`p | N(v) := Res(v(x), x^m+1)`, with `N(v)` up to size `m^{m/2}`). The adjacent,
well-developed literature on decomposable/norm-form equations (Evertse & Győry,
*The number of solutions of decomposable form equations*; Győry & Papp's Baker-style
effective bounds; the S-unit equation machinery surveyed in "Bounds for the solutions
of S-unit equations and decomposable form equations I/II," arXiv:1901.11289 and
sequel) answers a **different question**: it bounds the number/height of solutions
`v` to `N(v)=k` for a *fixed* target value `k` (Thue/norm-form equation theory), not
"how many large primes `p` can arise as factors of `N(v)` as `v` ranges over a box,
and how much can that set of primes be shared across different `v`." No paper found
posing or resolving the latter for `m>2`. This looks like a genuine, well-defined gap:
the tools that proved BCZ (Subspace Theorem on S-unit equations) are not intrinsically
restricted to two terms, and a direct `m`-term generalization — "for `v_1,…,v_k`
pairwise `x^m+1`-non-associate ternary vectors, `log(largest common admissible prime
factor of N(v_1),…,N(v_k))` grows at most `ε·(something in k,m)`" — was not located
anywhere in the literature, published or preprint.

**Verdict: NOTHING FOUND for the m-term generalization** (searched Evertse–Győry
decomposable-form-equation theory, the S-unit equation bounds literature, "primitive
divisors" beyond the Lucas/Lehmer binary case, "gcd of norm form values"). The binary
case (Zsygmondy, BHV, BCZ) is a **TRUE UNIFORM (per-instance) BOUND**, reported
exactly above, that simply has no known extension to our `m`-term setting.

---

## Thread 6 — Compounding invariant (Fitting ideals / Chow forms / Arakelov)

**What exists, generally.** Gelfand, Kapranov & Zelevinsky, *Discriminants,
Resultants, and Multidimensional Determinants*, Birkhäuser, 1994 — the standard
reference for Chow forms, A-resultants, and multidimensional resultants; provides
the general machinery (Cayley–Koszul complexes, Chow polytopes) for producing
invariants of tuples of points/forms, but nothing in this sweep's search located a
statement anywhere near the specific desideratum. Also checked: Fitting ideal theory
over Dedekind domains (standard commutative algebra, e.g. the Wikipedia "Dedekind
domain" page and its structure-theorem material) and "bounded generation" literature
for Dedekind/Chevalley-group settings — these concern different notions of
boundedness (elementary generation of unit/matrix groups, or `n`-bounded ideal
functions in almost-Dedekind domains), not an invariant of a growing tuple of
elements with the required linear-height / `p^{Ω(k)}`-divisibility split.

**A meta-observation worth recording (not a citation, a reasoned verdict).** No such
invariant was found, and there is a structural reason to expect none exists as a
*separate, importable* lemma: if an invariant `I(v_1,…,v_k)` had height growing only
`O(k)` yet were divisible by `p^{Ω(k)}` whenever all `v_i` lie in the prime ideal
above `p`, then boundedness of `I`'s height directly caps `k = O(m)` — i.e. such an
invariant would **already constitute** (a version of) the sought bound on `N(p,ω)`,
not a tool imported from elsewhere to prove it. This is not a "no-go theorem" (we
did not find one, and did not attempt to prove one) but it explains *why* the
literature search here is structurally unlikely to turn up a ready-made invariant:
anyone who had such a thing would have used it to prove exactly bounds of the shape
sought in Threads 1–5, and no such general-purpose bound was found anywhere in this
sweep. The pairwise-resultant object already in the program's toolkit (`Res(v_i,v_j)`,
already used for the local ≤O(1)-shared-primes result) is precisely a `k=2` instance
of the kind of invariant being sought; the open question is whether it (or a relative,
e.g. a `k`-fold resultant / Chow form of `v_1,…,v_k` against `x^m+1`) compounds
usefully for `k>2`, and no literature answers this either way.

**Verdict: NOTHING FOUND** — searched GKZ resultant/Chow-form theory, Fitting-ideal
material over Dedekind domains, bounded-generation literature, Arakelov intersection
theory at finite places (no results specific to this question surfaced). Flagged
above is a reasoned (not literature-sourced) observation about why this thread is
likely to stay empty rather than merely under-searched.

---

## Thread 7 — Finite-field Furstenberg-style transversality (shorter effort)

**What exists.** Bergelson & Moreira, *Ergodic Theorem involving additive and
multiplicative groups of a field and `{x+y,xy}` patterns* (arXiv:1307.6242): a
"diagonal" ergodic theorem for the affine group `A_K = {ux+v : u,v∈K, u≠0}` acting
on a field `K`, with a finite-field corollary: for a finite field `F` and subsets
`E_1,E_2⊂F` with `|E_1||E_2| > 6|F|`, there exist `u,v∈F` with `u+v∈E_1, uv∈E_2`.
This is exactly a finite-field affine-group transversality statement in the right
conceptual family, but it requires `E_1,E_2` to have **density comparable to
`1/√|F|`** (i.e. polynomial, `|F|^{-1/2}`-scale density) — our shadow set `A` is far
sparser than that in the regime of interest (`|A|` on the order of `3^{m/2}` against
`p` that can be super-polynomially larger in `m`), so this result is vacuous for us
by the same "too small/sparse to engage" pattern as Threads 2 and 4.

**Multiplicative-subgroup-shift literature.** Bourgain & Glibichuk, *On additive
shifts of multiplicative subgroups*, and the Shkredov line ("On additive shifts of
multiplicative almost-subgroups in finite fields," arXiv:1507.05548; "Unlikely
intersections between additive and multiplicative structures," ScienceDirect,
J. Number Theory) give upper bounds on `|(Γ+x)∩(Γ+y)|`-type quantities for
multiplicative subgroups `Γ` — but, consistently with Thread 2, these require `|Γ|`
polynomial in `p` (their explicit example: `Γ` of order `⟨√p⟩`). No result found for
subgroup order `O(log p)`.

**No digit-restricted / sparse finite-field transversality found.** The real-number
`×2×3`-adjacent names supplied (Shmerkin, Meng Wu, Hochman) work in a completely
different (Fourier-dimension/entropy) technical setting with no located finite-field
`mod p` analogue at any density, let alone the sparse-digit-restricted density we
need.

**Verdict: NOTHING FOUND that reaches the required regime** — searched Bergelson–
Moreira affine-group ergodic/finite-field results, Bourgain–Glibichuk/Shkredov
subgroup-shift papers, and real-number `×2×3` literature for finite-field analogues.
Same vacuity pattern (density/order threshold at a positive power of `p`) recurs a
third independent time (after Threads 2 and 4), reinforcing that it is a structural
floor of essentially all of finite-field additive combinatorics, not specific to any
one paper's method.

---

## Closing: ranked leads and surprises

**Most promising leads, ranked:**

1. **Thread 5 — extend BHV/BCZ-style primitive-divisor theorems from binary
   recurrences to `m`-term cyclotomic norm forms.** This is the one thread with a
   *sharp, fully resolved theorem* in the literally analogous 2-term case, proved
   with mature, general-purpose machinery (Schmidt's Subspace Theorem on S-unit
   equations) that is not intrinsically 2-term-limited. No generalization to `m>2`
   was found anywhere; this looks like a real, well-posed open problem adjacent to
   (not solved by) existing work, and is the most concrete "go write/commission a
   new theorem" target this sweep identified.

2. **Thread 1's Bhakta–Shparlinski (2024) sparse-exponential-sum induction
   machinery.** It is the most recently active per-fixed-generator (not averaged)
   technique in the QMC/power-generator space, explicitly designed to trade
   generality for explicitness. It is vacuous as stated (needs order `≥p^{1-o(1)}`),
   but it is worth a close technical read of their induction argument (Bourgain's
   method as formalized by Garaev) to see whether the ternary-box linear-relation
   formulation of `N(p,ω)` admits a structurally similar (even if quantitatively
   much weaker) induction, since the authors are actively pushing this exact
   toolkit forward as of Dec 2024.

3. **Thread 4's Minkowski-threshold cross-validation + CDPR precedent**, taken
   together, as a methodological signal rather than a bound: the fact that
   Ehrhart theory (already known) and cryptographic ideal-lattice regularity theory
   (newly found here) independently hit the identical `p^{1/m}` wall is strong
   evidence that no *generic smoothing/averaging* technique will ever reach our
   regime — confirming the program should keep pursuing structure-exploiting,
   non-generic routes (pairwise resultants, and by extension Thread 6's
   "compounding invariant" idea) rather than hoping a stronger off-the-shelf
   analytic bound is waiting to be found. CDPR (short-generator recovery in
   power-of-2 cyclotomics) is the one documented precedent, in exactly this ring
   family, of special algebraic structure defeating a naive heuristic, and is worth
   a closer read as a template for what "the ring knows something a generic lattice
   doesn't" can look like in a proof.

**Surprising things that don't fit neatly into one thread:**

- The Stehlé–Steinfeld regularity paper's own stated reason for why small-`m`
  regularity fails — "`R_q` contains `n` proper prime ideals of index `q`, and the
  probability `≈n/q^m` that `m` random elements all land in one such ideal is
  non-negligible for small `m`" — is, read carefully, an *independent, prior,
  unconnected-to-this-program* recognition of essentially the same "narrow sample
  vs. one fixed prime ideal" phenomenon the proximity-gap reduction is fighting.
  It's a small but genuine confirmation that this is a recognized subtlety in a
  totally different community (lattice cryptography), not a purely idiosyncratic
  artifact of the RS proximity-gap reduction.
- Zaremba's conjecture (bounded-partial-quotient generators give good 2-D lattice
  discrepancy) is the one place in the QMC literature where genuinely *explicit*
  (non-averaged) good-generator results exist and are actively studied — worth
  knowing about even though its 2-dimensionality makes it inapplicable here.
- The "decomposable form equation" literature (Evertse–Győry and descendants) is
  voluminous and mature but answers a subtly different question from ours (fixed
  target norm value vs. shared-prime-factor structure across a box of inputs) —
  easy to mistake for directly relevant on a first pass; flagged here explicitly so
  the program doesn't waste time re-discovering the mismatch.
