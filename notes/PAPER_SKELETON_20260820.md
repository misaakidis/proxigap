# The whole proof chain, one line per item — the essence, no formulas

**2026-08-20.** Every definition, lemma and step of the paper in a single line each, in logical
order, so the shape can be judged at a glance: is it cohesive, correct, sufficient, necessary,
non-vacuous? Status tags: **[P]** proved · **[M]** machine-checked · **[O]** open · **[C]** clerical.

---

## Part 1 — true for every evaluation domain

1. **Code** [def] — the evaluations of all low-degree polynomials at a fixed list of distinct points.
2. **Radius** [def] — the fraction of positions at which a word is allowed to differ from a codeword.
3. **Line** [def] — the family of words obtained by mixing two fixed words with a varying scalar.
4. **Challenge** [def] — one such scalar; it is *bad* when its word is close to the code.
5. **Witness** [def] — a set of positions on which a word agrees exactly with some codeword.
6. **Correlated agreement** [def] — a single set of positions on which *both* fixed words agree with codewords at once.
7. **Syndrome** [def] — what remains of a word after forgetting which codeword it is near.
8. **Window subspace** [def] — the syndromes of all words that vanish outside one fixed set of positions.
9. **Rung** [def] — the excess of the witness size over the code's dimension; equivalently the codimension of the window subspace.
10. **Distance lemma** [P] — a nonzero codeword cannot vanish at more positions than its degree permits.
11. **Subtraction lemma** [P] — two objects certified by the same witness differ by a codeword with too many zeros, hence coincide; *this is the only lemma in the paper, and every later step is an instance of it*.
12. **Syndrome dictionary** [P] — a word is close via a set exactly when its syndrome lies in that set's window subspace.
13. **Containment = correlation** [P] — the pair is correlated on a set exactly when the whole line lies inside that set's window subspace; correlated agreement is containment of a line in a subspace, nothing more.
14. **Certificate map** [P] — each witness determines at most one challenge, so bad challenges are values of a map defined on witnesses.
15. **Collapse** [M] — consequently the proximity-gap error equals the correlated-agreement error whenever the witness count is below the field size.
16. **Rank stratification** [P] — challenges are graded by the rank of a two-column matrix read off the witness: rank zero is correlation, rank one is a lone certificate, rank two certifies nothing.
17. **Geometry of the radius** [P] — a line always meets a codimension-one subspace but generically misses a codimension-two one.
18. **The answer point** [P] — hence safety is conceivable only from the first radius whose window subspaces have codimension two; one step above, every witness fires.
19. **Attack** [P] — explicit words realise that one-step-above radius at every rate on the menu, so the capacity cannot exceed the answer point; unconditional, and domain-free.
20. **Pigeonhole is vacuous** [P] — at the answer point the witnesses vastly outnumber the allowance, so counting witnesses alone proves nothing; structure is mandatory.
21. **Overlap counting is vacuous** [P] — and at every rate: non-correlation bounds the overlap of two agreement sets only by the witness size, while the classical double count needs a far smaller bound, so no design-theoretic argument can ever finish; the proof must be algebraic.

## Part 2 — what a smooth domain adds

22. **Smooth domain** [def] — the points are the roots of a binomial (a coset of a multiplicative group), of two-power order, with the code's dimension a matching power of two.
23. **Cell** [def] — a pair of antipodal domain points; the fold collapses each cell to one point of the half-size domain.
24. **Fold** [def] — the invertible map splitting a word into its even and odd halves, carrying the code onto the half-size code and each codeword onto a codeword pair.
25. **Tower** [def] — the sequence of domains produced by folding repeatedly, each again smooth, ending on a trivial one.
26. **Dust** [def] — after subtracting the certified codewords, both words of a correlated line are supported on fewer positions than the radius allows.
27. **Master identity** [P] — for *every* domain the entire family of witness polynomials has one closed-form generating function, and the domain enters only through its vanishing polynomial.
28. **Smoothness is sparsity** [P] — the family's moments carry exactly as many terms as that polynomial; for a smooth domain each moment is a single term, so all sums over witnesses become closed forms; *this is what "smooth" buys, and it replaces any appeal to equidistribution*.
29. **Group structure** [P] — the domain being a group, the witness family is one orbit, the certificate map is equivariant, and the bad set is a union of orbits.
30. **Stabiliser classification** [P] — the domain's projective symmetries form a dihedral group: one fold and a family of reflections.
31. **Sporadics are torsion** [P] — a configuration has a short orbit exactly when a reflection fixes it, so what earlier looked like a sporadic residue is the fixed-point locus of the symmetries.
32. **Voted channel** [P] — the zero codeword can certify at most as many challenges as the dust has positions.
33. **Vote cap** [P] — only a small bounded number of challenges can share one nonzero codeword.
34. **Window determinant** [P] — solvability on a witness is the vanishing of one determinant, which localises to the dust support and sees the line only through its minors.
35. **Separation** [P] — the witness's free positions act independently, each through its own simple factor.
36. **Cylinders are votes** [P] — if solvability held for all values of two free positions, every minor would vanish; so the degenerate locus is exactly the locus where the two words are proportional along the support.
37. **Vote kill** [P] — such a witness can only certify the zero codeword, so it adds nothing beyond the voted channel.
38. **Routing** [P] — every surviving stray's codeword is itself close to its own member word, moving the count from witnesses to single words.
39. **Norm identity** [P] — a word multiplied by its antipodal reflection is a function of the folded variable, and it vanishes identically exactly when the support never uses both points of a cell.
40. **The two species** [P] — hence exactly two kinds of configuration: pair-free supports (the *scheduled* family) and all the rest.
41. **Pair-free automatics** [P] — a pair-free dust word automatically has enough zeros, and is determined by its support alone, so its census loses all field values and becomes a question about sets.
42. **Case B is determined** [P] — a non-pair-free word has enough joint zeros that the fold pins its image one level down.
43. **Squared alphabet** [P] — a folded codeword pair is one word over a squared alphabet in an interleaved code of the same distance, so one witness still determines one object.
44. **Window currency** [P] — a witness certifying a pair certifies each half, so a pair costs exactly what a single costs and no squaring can enter the recursion.
45. **Rung halving** [P] — each fold halves the rung, rounded up, and unmatched positions spend it, so the descent may be repeated.
46. **No support-level cylinders** [P] — the solvability conditions can never hold identically as the free positions move, and the quantity that forbids it is exactly the rung.
47. **Rigidity** [P] — hence every solvable configuration is isolated: move one free position and it stops being solvable.
48. **Spectral criterion** [P] — solvability is exactly a gap in the spectrum of one product of the direction with the witness polynomial; the trivial case is that product vanishing.
49. **Symmetry halves the conditions** [P] — a reflection reflects that spectrum, so a symmetric configuration satisfies half its conditions for free; this is the mechanism that makes the scheduled family large, and it explains the classical middle-vanishing.
50. **Four faces of one integer** [P] — the rung is simultaneously the codimension, the spectral gap, the number of untouched cells, and half the rank of the incidence form.
51. **Keystone** [O] — *the scheduled family cannot produce many distinct bad challenges*; known exactly and attained for the most symmetric line, with more than twenty bits of slack in the target.

## Part 3 — the field, the instance, the theorems

52. **Admissible field** [def] — one large enough to carry the domain and to make the stated allowance meaningful.
53. **Accident** [def] — a bad challenge that exists modulo the prime but not in characteristic zero.
54. **Reduction principle** [P] — the bad set is the faithful reduction of a characteristic-zero object determined by the domain alone, together with accidents; so the capacity is a domain invariant whenever accidents are absent.
55. **Accidents are short vectors** [P] — an accident is precisely a short sign-vector lying inside the prime ideal of the cyclotomic ring: a shortest-vector question about one ideal lattice.
56. **Weight floor** [P] — orthogonality of the canonical embedding plus the mean inequality force any such vector to be heavy, so above an explicit size threshold no accident can exist at all.
57. **Flatness dichotomy** [P] — sharpening the same inequality, an accident would have to be spectrally flat, the classical perfect-sequence regime.
58. **Almost all primes** [P] — a counting argument over primes gives the bound outside an explicit thin exceptional set.
59. **Descent assembly** [P] — two folds suffice: the census is the voted channel, plus the scheduled family, plus a bounded multiple of the raw count two levels down.
60. **The number** [P] — the assembled census sits comfortably below the allowance, with margin.
61. **Theorem A** [P] — capacity at most the answer point, for every admissible field and every rate; unconditional.
62. **Theorem B** [P, modulo 51] — above the size threshold, the safety half holds with no exceptional set and no arithmetic input.
63. **Theorem C** [P, modulo 51 and 64] — at the instance, the capacity equals the answer point exactly.
64. **Dirt condition** [O] — the instance's own prime admits no short sign-vector in its ideal; measured true everywhere tested, provable above the threshold, and reducible to a finite certificate.
65. **Bookkeeping** [C] — compose the two routing branches once, level-uniformly, with no double counting.
66. **Formalisation** [C] — the averaging obligation and the certificate; the collapse is already machine-checked.

---

## The audit, in five lines

* **Cohesive** — one lemma (subtraction) drives every reduction; one map (the fold) drives every descent; two identities name the only two exceptional species; one integer (the rung) appears in four guises; nothing else is used anywhere.
* **Correct** — every item above is proved except two, both named; two claims were retracted this session when writing them out exposed their inputs, and both retractions are recorded in place.
* **Sufficient** — items 1–50 and 52–60 are proved, and together with 51 and 64 they give Theorem C; Theorem A needs nothing open at all.
* **Necessary** — the answer point is forced from both sides (one step above, every witness fires); each domain axiom breaks a named step if dropped; the two open items are not decoration but the only inputs the chain does not supply itself.
* **Non-vacuous** — the pigeonhole is provably vacuous and overlap counting provably vacuous at every rate, so the theorem is not a repackaged triviality; the radius is attained by an explicit attack; the scheduled family is nonempty and its count is attained; the exceptional prime set is thin and the margin is real.

**The prize is not proved** — items 51 and 64 are open.
