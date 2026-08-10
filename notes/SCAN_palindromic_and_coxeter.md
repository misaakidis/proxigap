# SONNET SCANNER report — palindromic numbers, Coxeter groups, vanishing sums, centrosymmetry

Status: **scanner's work, not vouched**. This is a raw fetch-and-report pass. No claims below have
been checked against the program's own definitions or connected to any prize argument — that
integration is left to the calling agent/user. Where a page did not say what was asked, that is
stated plainly rather than smoothed over. One flagged discrepancy up front:

> **A118031 is NOT a counting sequence.** See item 1 — it does not count anything of the kind implied
> by the task framing. Full verbatim data below.

---

## 1. OEIS A118031

Fetched directly via `curl` against `https://oeis.org/A118031` (WebFetch tool got HTTP 403 from OEIS;
raw HTTP request via Bash succeeded, 200 OK, page dated "Last modified August 10 08:29 EDT 2026").

**NAME (verbatim):**
> Decimal expansion of the sum of the reciprocals of the palindromic numbers A002113.

This is **not** a counting sequence at all — it is a real-number constant (the value of
Σ 1/p over all decimal palindromes p), given digit by digit. It does **not** count inversion-symmetric
subsets, roots of unity, or anything combinatorial. Flag: if the program expected A118031 to be a
counting sequence for some structure, that expectation is wrong per the OEIS record itself.

**OFFSET:** 1,1

**First terms (data, S/T/U lines concatenated):**
```
3, 3, 7, 0, 2, 8, 3, 2, 5, 9, 4, 9, 7, 3, 7, 3, 3, 2, 0, 4, 9, 2, 1, 5, 7, 2, 9, 8, 5, 0, 5, 5, 3, 1,
1, 2, 3, 0, 7, 1, 4, 5, 7, 7, 7, 9, 4, 5, 2, 7, 7, 8, 4, 9, 1, 3, 3, 5, 0, 6, 8, 9, 2, 5, 9, 8, 2, 5,
1, 9, 7, 6, 0, 3, 4, 9, 4, 7, 6, 7, 5, 8, 9, 7, 0, 3, 0, 1
```
i.e. the constant begins 3.3702832594973733204921572985...

**COMMENTS (verbatim):**
> The sum using all palindromic numbers < 10^8 is 3.37000183240... Extrapolating using Wynn's epsilon
> method gives a value near 3.37018... - Eric W. Weisstein, May 14 2006

**FORMULA (verbatim, both lines):**
> a(n) = Sum_{palindromes p>0} 1/p.
> a(n) = Sum_{n>=2} 1/A002113(n).

No generating function is stated anywhere on the page. There is none listed.

**CROSSREFS (verbatim):**
> Cf. A002113.
> Similar sequences: A118064, A194097, A244162.

(A002113 = "Palindromes in base 10." A118064 = sum of reciprocals of palindromic primes [Honaker's
constant]. A194097 = sum of reciprocals of A016041, primes that are binary palindromes. A244162 =
sum of reciprocals of binary palindromic numbers.)

**LINKS (verbatim list):**
- Joseph Myers, Table of n, a(n) for n = 1..1001
- Joseph Myers, "Polynomial-time algorithm" (seqfan mailing list link, archived)
- Michael Penn, "Does this series converge??", YouTube video, 2021
- Radovan Potůček, "Formulas for the Sums of the Series of Reciprocals of the Polynomial of Degree
  Two with Non-zero Integer Roots", Algorithms as a Basis of Modern Applied Mathematics (2021),
  363-382
- Eric Weisstein's World of Mathematics, "Palindromic Number"

**KEYWORD:** cons,base,nonn
**AUTHOR:** Martin Renner, May 11 2006
**EXTENSIONS:** corrected/extended by Eric W. Weisstein (2006), Robert G. Wilson v (2010), Joseph
Myers (2014).

No comment, formula, or crossref on this page has any connection to counting subsets of roots of
unity, inversion-symmetric sets, or Z/n. It counts nothing — it is a constant's decimal expansion.

---

## 2. Wikipedia — Palindromic number — counting content

Fetched `https://en.wikipedia.org/wiki/Palindromic_number` (raw wikitext, confirmed via direct grep
of the article source, not just a summarizer).

The article gives **specific worked counts for base 10 only**, not a general formula in base b:

> "There are 1099 palindromic numbers smaller than 10^5 and for other exponents of 10^n we have:
> 1999, 10999, 19999, 109999, 199999, 1099999, ..." (citing OEIS A070199)

The "9 choices ... 10 choices" rule-of-product exposition for two/three/four-digit decimal palindromes
that the earlier automated fetch reported (via WebFetch, before the 403 issue was worked around) is
present in the rendered article, illustrating the counting method by example rather than stating a
formula.

**No general formula for the count of base-b palindromes of length n is stated anywhere on this
page.** No closed-form expression such as "number of palindromes of length n in base b = ..." appears
in the article text. The article's counting content is confined to decimal (base-10) worked examples
and a link out to OEIS A070199 for the cumulative counts below powers of 10. This is stated plainly:
the page does **not** contain a base-b palindrome-counting formula.

---

## 3. Search for OEIS sequences on the two specific objects

### 3(a) — Inversion-symmetric / self-negative subsets of Z/n by size and sum

Searched the OEIS search box (via direct HTTP GET to `oeis.org/search?q=...&fmt=text`) with the
following queries, checking the `%N` (name) lines of all hits:

- "self-negative subsets Z/n S=-S size prescribed sum"
- "inversion-symmetric subsets roots of unity"
- "subsets S of Z/n with S = -S"
- "subsets symmetric about 0 modulo n"
- "number of subsets of Zn invariant under negation"
- "antipodal subsets cyclic group"
- "palindromic subsets of Z_n"
- "number of ways to choose centrally symmetric subset"
- "self-conjugate subsets of n-th roots of unity"
- "subsets of Z_n closed under x->-x"
- "number of m-subsets of cyclic group fixed by inversion"
- "T(n,k) number of subsets of size k of Z_n invariant under negation"

**Result: no OEIS sequence was found by any of these queries that names or describes counting
self-negative (S = -S) subsets of Z/n by cardinality, with or without an additional subset-sum
condition.** Several queries returned zero hits at all; the others returned only generic/unrelated
top matches (Fibonacci numbers, Bell numbers, Catalan numbers, etc. — OEIS's fuzzy-match fallback for
queries it can't parse as a real search). A general web search (WebSearch tool) for the same concept
also failed to surface a dedicated OEIS entry; it returned tangential academic papers (Alon–Dubiner on
zero-sum sets, symmetric complete sum-free sets in Z_n, zero-sum-free sequences) but no OEIS ID.

Plainly: **I did not find any OEIS sequence for this object.** This should not be read as proof none
exists (OEIS's free-text search is not exhaustive/semantic), only that these searches did not surface
one.

### 3(b) — Subsets of the n-th (specifically 2^s-th) roots of unity with a prescribed sum

This search **did** succeed. Two directly relevant, cross-referenced OEIS sequences exist for the
*vanishing-sum* (sum = 0) case, both by Wouter Meeussen (2005):

**A103314** — "Total number of subsets of the n-th roots of 1 that add to zero."
Data: 1, 1, 2, 2, 4, 2, 10, 2, 16, 8, 34, 2, 100, 2, 130, 38, 256, 2, ...
Key comments (verbatim):
> "The term a(0) = 1 counts the single zero-sum subset of the (by convention) empty set of zeroth
> roots of 1."
> "**Lam and Leung's paper, though interesting, does not apply directly to this sequence because it
> allows repetitions of the roots in the sums.**" — this comment is on the OEIS page itself.
> "Observe that 2^n=a(n) (mod n). Sequence A107847 is the quotient (2^n-a(n))/n." — T. D. Noe
Formula given for powers of 2 specifically (relevant to "2^s-th roots of unity"):
> "a(2^n) = 2^(2^(n-1))." — Dan Asimov and Gareth McCaughan

Crossrefs (verbatim): "Cf. A070925, A107753 (number of primitive subsets of the n-th roots of unity
summing to zero), A107754 (number of subsets of the n-th roots of unity summing to one), A107861
(number of distinct values in the sums of all subsets of the n-th roots of unity)." Also linked to
A103306 (row sums) and A322366.

**A103306** — "Triangle read by rows: T(n,k) = number of k-subsets of the n-th roots of 1 that add to
zero (0 <= k <= n)." This is the size-refined (cardinality-prescribed) version, directly matching the
"prescribed cardinality" half of what was asked, restricted to sum = 0.
Comment (verbatim): "Observe that T(n,k) = binomial(n,k) (mod n). Because the sum of the n n-th roots
of unity is 0 for n>1, each row is symmetric for n>1." — T. D. Noe, Jan 16 2008
Row sums give A103314.

**Important caveat directly stated by OEIS, flagged per instructions rather than smoothed over:**
A103314's own comment says the Lam–Leung theorem (see item below) is about vanishing sums *with
repetitions of roots allowed* (i.e. weighted/multiset sums, as in the paper's own group-ring
formulation using ℕG), whereas A103314/A103306 count **subsets** (no repetition). These are related
but not identical combinatorial objects, and OEIS explicitly disclaims that Lam–Leung "does not apply
directly" to the subset-counting sequence. No OEIS sequence restricting A103306 further by a
*prescribed sum value* (beyond sum = 0) was found in these searches.

### Lam–Leung "On vanishing sums of roots of unity" (J. Algebra, 2000) — theorem check

I obtained the full text (via the arXiv preprint `math/9511209`, "On Vanishing Sums of Roots of Unity"
by T. Y. Lam and K. H. Leung — this is the pre-publication version of the paper that appeared as
*J. Algebra* **224** (2000), 91–109; the arXiv abstract-page metadata title reads "for" instead of "of"
but the PDF's actual title page reads **"ON VANISHING SUMS OF ROOTS OF UNITY"**, matching the
published title exactly, same authors, same content through the Main Theorem). I read all 18 pages.

**Setting.** For a cyclic group G = ⟨z⟩ of order m and a primitive m-th root of unity ζ, the paper
studies φ: ℤG → ℤ[ζ], φ(z) = ζ, and the semiring intersection ℕG ∩ ker(φ) — i.e. non-negative-integer
("N-") combinations of group elements that map to 0, which correspond exactly to vanishing sums of
m-th roots of unity **with repetition allowed**.

**Abstract (verbatim):**
> "Consider the m-th roots of unity in C, where m > 0 is an integer. We address the following
> question: For what values of n can one find n such m-th roots of unity (with repetitions allowed)
> adding up to zero? We prove that the answer is exactly the set of linear combinations with
> non-negative integer coefficients of the prime factors of m."

**Main Theorem (stated in the Introduction, verbatim):**
> "Main Theorem. For any m = p1^a1 ··· pr^ar as above, the weight set W(m) is exactly given by
> ℕp1 + ··· + ℕpr."
This general (arbitrary number of prime factors r) result is proved as **Theorem 5.2** in Section 5
("The Main Theorem"), verbatim: "Theorem 5.2. Keep the notations in (4.8), and let x ∈ ℕG ∩ ker(φ).
Then ε(x) ∈ Σ_{i=1}^r ℕp_i. In other words, W(m) = Σ_{i=1}^r ℕp_i."

**The prime-power case (m = p^s, i.e. r = 1) — this is the case relevant to "2^s-th roots of unity" —
is proved earlier, in Section 3, as Theorem 3.3(1), verbatim:**
> "Theorem 3.3. Keep the notations of Theorem 3.1, and let P_i denote the unique subgroup of order
> p_i in G. (1) If r = 1, ℕG ∩ ker(φ) = ℕ · σ(P1)."
where σ(P1) = 1 + ζ_p + ζ_p^2 + ... + ζ_p^{p-1} is exactly the sum over the full p-element subgroup
(the "full p-element sum"). So: **for prime-power order p^s, the vanishing sums (with repetition) are
exactly the non-negative-integer multiples of the single full p-element sum** — this is Theorem
3.3(1) in **Section 3** ("Results on ℕG ∩ ker(φ)"), not Section 5 and not Section 5.6.

**On the user's flagged prior mis-citation:** I read Section 5 in full, including Lemma 5.1, Theorem
5.2 (Main Theorem), Remark 5.3, and Corollary 5.6. **Corollary 5.6 verbatim:**
> "Corollary 5.6. Let m be an even integer. Then W(m) is 2ℕ when m is a 2-power, and is
> {0, 2, 4, 6, ···, p−1, p, p+1, ···} when m is not a 2-power and p is the smallest odd prime dividing
> m."
This is the only content of "Section 5.6" (numbered as Corollary 5.6, there is no separately-numbered
subsection "§5.6" as such — the paper's sections are §1–§7, with results inside them numbered
Lemma/Theorem/Corollary N.k). **No statement anywhere in this paper's Section 5 (or anywhere in the
paper at all, as far as I read across all 18 pages) involves a condition "gcd(p-1,m)=1".** That
phrase/condition does not appear in the paper's text. So: the prime-power ℕ·σ(P1) result the user
described is correctly located in **Section 3** (Theorem 3.3(1)) as the user now believes; and I found
**no gcd(p−1,m)=1 result anywhere in this paper**, in Section 5.6 or elsewhere — if such a condition
is needed for the program, it is not sourced to this Lam–Leung paper as read.

Other results read in full for completeness: Theorem 2.2 ("The Rédei–de Bruijn–Schoenberg Theorem",
§2) gives ker(φ) = Σ ℤG·σ(P_i) over ℤ (not restricted to ℕ); Theorem 3.1 and 3.3(2) (r=2 case);
Lower Bound Theorem 4.8; Uniqueness Theorem 6.5; and an application to character theory of finite
groups, Theorem 7.1, in §7.

---

## 4. Wikipedia — Coxeter group

Fetched raw wikitext directly (`action=raw`) and grep'd for "invariant", "degree", "I_2", "dihedral".

**On I_2(n) as the dihedral group (verbatim):**
> "In two dimensions, the dihedral groups, which are the symmetry groups of regular polygons, form
> the series I_2(p), for p ≥ 3."

Also, in the classification-of-finite-Coxeter-groups passage: "...a one-parameter family of dimension
two (I_2(p) for p ≥ 5)..." with a footnote noting low-p exceptional isomorphisms: "I_2(3) ≅ A_2,
I_2(4) ≅ B_2, D_2 ≅ I_2(2) ≅ A_1×A_1, H_2 ≅ I_2(5)." (I.e. the article treats I_2(p) for p ≥ 5 as the
"generic" family member and notes small-p cases coincide with other named groups — both statements
consistent, not contradictory: p≥3 defines the series as dihedral groups generally, p≥5 is where it's
"new"/non-exceptional relative to other families.)

**On the ring of invariants / fundamental invariants / degrees of basic invariants: this page
contains NONE of this.** Confirmed by direct grep of the raw article source for "invariant" and
"degree" — the only hit for "invariant" in the entire article is a bibliographic citation in a further-
reading/references list: "Kane, Richard. *Reflection Groups and Invariant Theory*. Springer, 2001." —
i.e. a book title, not article content. There is no discussion in the article body of invariant rings,
fundamental/basic invariants, or their degrees, for Coxeter groups in general or for I_2(n) in
particular. **The claim that basic invariants for I_2(n) have degrees 2 and n cannot be confirmed or
sourced from this Wikipedia page — it simply is not there.**

---

## 5. Wikipedia — Point reflection (incl. §Inversion centers in crystals and molecules)

Fetched raw wikitext; confirmed section exists as `==Inversion centers in crystals and molecules==`.

**Lead/intro statement on centrosymmetry (verbatim, from the article body above that section):**
> "An object that is invariant under a point reflection is said to possess point symmetry (also called
> inversion symmetry or central symmetry). A point group including a point reflection among its
> symmetries is called centrosymmetric. Inversion symmetry is found in many crystal structures and
> molecules, and has a major effect upon their physical properties."

**From the "Inversion centers in crystals and molecules" section, verbatim, on physical consequences:**

Optical properties / dipole moment (verbatim):
> "The presence or absence of an inversion center has a strong influence on the optical properties;
> for instance molecules without inversion symmetry have a dipole moment and can directly interact
> with photons, while those with inversion have no dipole moment and only interact via Raman
> scattering. The [latter] is named after C. V. Raman who was awarded the 1930 Nobel Prize in Physics
> for his discovery."

Piezoelectric effect (verbatim):
> "Crystals which do not have inversion symmetry also display the piezoelectric effect."

Broader/crystallographic statement (verbatim):
> "The presence or absence of inversion symmetry also has numerous consequences for the properties of
> solids, as does the mathematical relationships between the different crystal symmetries."

Point-group classification (verbatim):
> "Crystals are classified into thirty-two crystallographic point groups... Of these thirty-two point
> groups, eleven are centrosymmetric."

**Not found:** the article does not use the phrase "optical activity" anywhere in this section, and
does not state that centrosymmetry makes X-ray structure factors real (the "structure factors being
real" consequence you mentioned is not on this page in any form — it is not stated, correctly or
otherwise; it is simply absent). The stated consequences on this page are specifically: dipole
moment/Raman activity, piezoelectricity, and the 32-point-group centrosymmetric/non-centrosymmetric
split (11 of 32 are centrosymmetric).

---

## 6. Helicity (particle physics) and Unitary representation

### Helicity (particle physics) — behaviour under parity/reflection

Fetched raw wikitext (115 lines total). **Grepped the full raw article text for "parity", "reflect",
and "mirror" — zero matches for all three.** The article discusses helicity's conservation, its
non-invariance under Lorentz boosts, and (per the earlier summarized pass) contrasts helicity with
chirality, but **the word "parity" does not appear anywhere in this article, nor does any discussion
of behaviour under reflection/mirror transformations.** This should be stated plainly: the page simply
does not address what helicity does under parity/reflection — not that it says helicity is invariant
or non-invariant, but that the topic is entirely absent from the current article text.

### Unitary representation — decomposition into irreducibles

Fetched raw wikitext; relevant section is "==Complete reducibility==" (verbatim):
> "A unitary representation is completely reducible, in the sense that for any closed invariant
> subspace, the orthogonal complement is again a closed invariant subspace. This is at the level of an
> observation, but is a fundamental property. For example, it implies that finite-dimensional unitary
> representations are always a direct sum of irreducible representations, in the algebraic sense."

And on finite groups specifically (verbatim, same section):
> "Since unitary representations are much easier to handle than the general case, it is natural to
> consider unitarizable representations, those that become unitary on the introduction of a suitable
> complex Hilbert space structure. This works very well for finite groups, and more generally for
> compact groups, by an averaging argument applied to an arbitrary hermitian structure (more
> specifically, a new inner product defined by an averaging argument over the old one, w.r.t which the
> representation is unitary). For example, a natural proof of Maschke's theorem is by this route."

So for finite groups specifically, the page's statement is indirect: it says every representation of a
finite group can be made unitary (via averaging, citing Maschke's theorem), and that unitary
representations are completely reducible / finite-dimensional ones decompose as a direct sum of
irreducibles. It does not give a separate, finite-group-specific decomposition statement beyond this.

---

## Sources fetched (for the record)

- https://oeis.org/A118031 (raw HTTP GET, 200; WebFetch tool got 403 from OEIS)
- https://en.wikipedia.org/wiki/Palindromic_number (raw wikitext + rendered fetch)
- https://oeis.org/search?q=... (multiple queries, raw HTTP GET, 200 each) — see §3 for exact query list
- https://oeis.org/A103306 , https://oeis.org/A103314 (raw HTTP GET, 200)
- https://arxiv.org/abs/math/9511209 and https://arxiv.org/pdf/math/9511209 (18-page PDF, read in full)
- https://en.wikipedia.org/wiki/Coxeter_group (raw wikitext)
- https://en.wikipedia.org/wiki/Point_reflection (raw wikitext, incl. §Inversion centers in crystals
  and molecules)
- https://en.wikipedia.org/wiki/Helicity_(particle_physics) (raw wikitext)
- https://en.wikipedia.org/wiki/Unitary_representation (raw wikitext)
- Attempted but not reached: sciencedirect.com full text of the published J. Algebra 2000 version
  (HTTP 403); substituted with the arXiv preprint, whose title page text matches the published title
  verbatim and which appears to be the same paper pre-typesetting.
