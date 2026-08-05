# Scan: do the sporadic-prime conditions have standard names in the literature?

Sourced fetches only. Names, verbatim definitions, key theorems, URLs, confidence tag per
item. No interpretation, no connection to our model — the reasoner does that.

**Headline result (one line per target, detail below):**

1. YES — "Proth primes" (for the form k·2^m+1); "NTT-friendly primes" / "totally split primes" in the computational literature. Density is Dirichlet-standard.
2. YES — standard textbook material, but with no single proper-noun name; it is the structure theorem for (ℤ/2^k ℤ)^×, due to Gauss.
3. YES — **"the set of prime divisors of a polynomial", S(P)**, is the exact framework; "primitive prime divisor"/Zsigmondy is a *different* (sequence-indexed) notion.
4. YES — rich standard vocabulary: irregular / Wieferich / Wall–Sun–Sun / Mirimanoff primes; the governing phrase is "conjectured, on a heuristic of uniform distribution, to have density ~log log x".
5. YES — "bad reduction" (arithmetic geometry) and "exceptional primes" (Serre, Galois representations); both denote a finite exceptional set.
6. **MOSTLY NEGATIVE** — no standard "collision prime" in Reed–Solomon / proximity-testing / AG-code literature was found. The closest named analogue is from *sparse polynomial interpolation*: "good prime" / "ok prime" / "bad prime", with terms that "collide".

---

## Target 1. Primes p ≡ 1 (mod 2^v) — primes with a high power of 2 dividing p−1

### Name (a): Proth prime — for the *form* k·2^n+1
Source: https://en.wikipedia.org/wiki/Proth_prime (raw wikitext via
`https://en.wikipedia.org/w/index.php?title=Proth_prime&action=raw`)

> "A '''Proth number''' is a [[natural number]] ''N'' of the form <math>N = k \times
> 2^n+1</math> where ''k'' and ''n'' are positive [[integer]]s, ''k'' is [[parity
> (mathematics)|odd]] and <math>2^n > k</math>. A '''Proth prime''' is a Proth number
> that is [[Prime number|prime]]. They are named after the French mathematician
> [[François Proth]]."

Note the extra condition 2^n > k, which is part of the standard definition:
> "Without the condition that <math> 2^n > k</math>, all odd integers larger than 1 would
> be Proth numbers."

Openness and largest known:
> "It is still an open question whether an infinite number of Proth primes exist."
> "{{as of|2022}}, the largest known Proth prime is <math>10223 \times 2^{31172165} +
> 1</math>.  It is 9,383,761 digits long." (found by Szabolcs Peter, PrimeGrid,
> announced 6 November 2016; "also the third largest known non-[[Mersenne prime]]")

Also recorded there: "Fermat numbers are a special case of Proth numbers, wherein
{{math|''k''{{=}}1}}."

confidence: fetched-verbatim

### Name (b): "NTT-friendly prime" / totally split prime — in the computational literature
Source: WebSearch over the NTT / lattice-cryptography literature (results included
https://arxiv.org/pdf/2211.13546, https://eprint.iacr.org/2024/585.pdf,
https://crypto.ethz.ch/publications/files/Seiler18.pdf,
https://www.nayuki.io/page/number-theoretic-transform-integer-dft)

As reported by the search: "NTT can be used only for the p = 1 (mod 2n) case where p is a
prime integer. These are called 'NTT-friendly primes'." Equivalent characterization
reported: "An odd prime p is totally split in R = ℤ[x]/(x^n+1) if the cyclotomic
polynomial x^n + 1 splits into p distinct linear factors modulo p. This is equivalent to
p ≡ 1 (mod 2n)." And in Ring-LWE schemes: "q must verify q ≡ 1 mod 2n."

confidence: paraphrased-from-fetch (these are WebSearch-summarized statements; no single
source PDF was fetched and quoted verbatim for the phrase "NTT-friendly prime". The term
is clearly in wide informal/applied use, but a canonical textbook definition with a
citable numbered statement was NOT located in this scan.)

### Density
Source: https://en.wikipedia.org/wiki/Dirichlet%27s_theorem_on_arithmetic_progressions
(raw wikitext)

> "In [[number theory]], '''Dirichlet's theorem''', also called the '''Dirichlet prime
> number theorem''', states that for any two positive [[coprime]] [[integer]]s ''a'' and
> ''d'', there are infinitely many [[prime number|primes]] of the form ''a'' + ''nd'',
> where ''n'' is also a [[Natural number|positive integer]]."

and the equidistribution (density) form:

> "Stronger forms of Dirichlet's theorem state that for any such arithmetic progression,
> the sum of the [[multiplicative inverse|reciprocals]] of the prime numbers in the
> progression diverges and that different such arithmetic progressions with the same
> modulus have approximately the same proportions of primes. Equivalently, the primes are
> evenly distributed (asymptotically) among the congruence classes modulo ''d''
> containing ''a'' coprime to ''d''."

confidence: fetched-verbatim (for the two quoted statements)

**On the specific figure 1/2^(v−1):** the fetched text gives equidistribution among the
φ(d) coprime classes, i.e. relative density 1/φ(d). For d = 2^v one has φ(2^v) = 2^(v−1),
giving 1/2^(v−1). The general equidistribution statement is fetched-verbatim; the
arithmetic specialization to 1/2^(v−1) is an application of φ(2^v)=2^(v−1) and was NOT
found stated in that exact form in the fetched text.
confidence for the specific "1/2^(v−1)" figure: paraphrased-from-fetch (it is the standard
1/φ(d) specialized; flagged rather than asserted as directly quoted)

Also recorded from the same page (relevant to how sharp such statements can be made):
> "[[Linnik's theorem]] (1944) concerns the size of the smallest prime in a given
> arithmetic progression. Linnik proved that the progression ''a'' + ''nd'' (as ''n''
> ranges through the positive integers) contains a prime of magnitude at most ''cd<sup>L
> </sup>'' for absolute constants ''c'' and ''L''. Subsequent researchers have reduced
> ''L'' to 5."
confidence: fetched-verbatim

---

## Target 2. ord_n(p) | 2^k ⟺ p ≡ ±1 (mod 2^(v−k)); structure of (ℤ/2^v)^*

### Name: there is NO standard proper-noun name for this specific equivalence.
The underlying fact is standard textbook material and is the **structure theorem for the
multiplicative group modulo a power of 2**, attributed to Gauss. "2-adic unit group
structure theorem" was NOT found as a term in the fetched sources.

Source: https://en.wikipedia.org/wiki/Multiplicative_group_of_integers_modulo_n (raw wikitext)

Canonical statement (verbatim):
> "The pattern shown by 8 and 16 holds{{sfn|Gauss|1986|loc=arts. 90–91}} for higher powers
> 2<sup>''k''</sup>, {{nowrap|''k'' > 2}}: <math>\{\pm 1, 2^{k-1} \pm 1\}\cong \mathrm{C}_2
> \times \mathrm{C}_2,</math> is the 2-torsion subgroup, so <math>(\mathbb{Z}/2^k
> \mathbb{Z})^\times </math> cannot be cyclic, and the powers of 3 are a cyclic subgroup of
> order {{nowrap|1=2<sup>''k'' &minus; 2</sup>}}, so:
> <blockquote><math>(\mathbb{Z}/2^k\mathbb{Z})^\times \cong \mathrm{C}_2 \times
> \mathrm{C}_{2^{k-2}}.</math></blockquote>"

Note this fetched statement gives exactly the ⟨−1⟩ × ⟨3⟩ decomposition referenced in the
commission: the C_2 factor is the {±1} part and the C_{2^(k−2)} factor is generated by 3.

Supporting verbatim statement on cyclicity (which is why the 2-power case is special):
> "The group <math>(\mathbb{Z}/n\mathbb{Z})^\times</math> is [[cyclic group|cyclic]] if and
> only if ''n'' is 1, 2, 4, ''p''<sup>''k''</sup> or 2''p''<sup>''k''</sup>, where ''p'' is
> an odd prime and {{nowrap|''k'' > 0}}. For all other values of ''n'' the group is not
> cyclic."
> "This was first proved by [[Carl Friedrich Gauss|Gauss]].{{sfn|Gauss|1986|loc=arts.
> 52–56, 82–891}}"

And:
> "For powers of 2 the factor <math>(\mathbb{Z}/{2^{k}}\mathbb{Z})^\times</math> is not
> cyclic unless ''k'' = 0, 1, 2, but factors into cyclic groups as described above."

confidence: fetched-verbatim (all quotes above)

**Canonical primary citation** (as cited by the article for this result): Gauss,
*Disquisitiones Arithmeticae*, arts. 90–91 (and arts. 52–56, 82–89 for the cyclic case).
confidence: fetched-verbatim (the citation markers are in the fetched wikitext)

**The equivalence "ord_{2^v}(p) | 2^k ⟺ p ≡ ±1 (mod 2^(v−k))" itself was NOT found stated
in that form in any fetched source.** It follows from the C_2 × C_{2^(k−2)} decomposition
above, but no fetched source states it as a named or displayed proposition.
confidence for the equivalence as a *named* result: UNSOURCED (no name found; the
group-structure input is fetched-verbatim, the packaged equivalence is not)

---

## Target 3. THE MOST IMPORTANT ONE — primes dividing some value of a fixed set of algebraic integers

### Name: **"the set of prime divisors of a polynomial", written S(P)** — this is the exact standard framework.

Source: Olli Järviniemi, "On the Common Prime Divisors of Polynomials",
arXiv:2006.00941v1 [math.NT], 1 June 2020. https://arxiv.org/abs/2006.00941
(text extracted verbatim from the PDF at https://arxiv.org/pdf/2006.00941)

**Verbatim definition:**
> "Let P be a polynomial with integer coefficients. A prime p is said to be a prime divisor
> of P if p divides P(n) for some integer n."

**Verbatim, from the abstract:**
> "The prime divisors of a polynomial P with integer coefficients are those primes p for
> which P(x) ≡ 0 (mod p) is solvable. Our main result is that the common prime divisors of
> any several polynomials are exactly the prime divisors of some single polynomial. By
> combining this result with a theorem of Ax we get that for any system F of multivariate
> polynomial equations with integer coefficients, the set of primes p for which F is
> solvable modulo p is the set of prime divisors of some univariate polynomial. In
> addition, we prove results on the densities of the prime divisors of polynomials."

**Verbatim, infinitude + positive density:**
> "By an elementary argument one can prove that the set of prime divisors of P, denoted by
> S(P), is infinite for non-constant P (see [12], Theorem 2 for a proof). Much more is
> true. The celebrated Chebotarev density theorem (or the weaker Frobenius density theorem)
> proves that the density of S(P) with respect to the set of prime numbers is in fact
> positive (see [10])."

**Verbatim, the crucial negative — no explicit description in general:**
> "For linear polynomials P(x) = ax + b one easily sees that p ∈ S(P) for all p except for
> those which divide a and not b. For polynomials P of degree two there also exists an
> explicit description of the set S(P), which can be proven by applying theory of quadratic
> residues. For example, the set S(x²+1) consists of all primes p congruent to 1 (mod 4),
> and in addition the prime p = 2. **In the general case of an arbitrary P no explicit
> description of the set S(P) is known.** The characterization of S(P) by congruence
> conditions has been considered in [15]. See [4] for discussion on the general case."
> (emphasis added here for locating the sentence; the source has no emphasis)

**Verbatim, on intersections (directly relevant to a FINITE LIST):**
> "One may then ask about the characterization of other similarly defined sets. For example,
> what does S(A) ∩ S(B) look like for polynomials A and B? It has been proved by Nagell that
> S(A) ∩ S(B) is infinite for any non-constant A and B ([12], Theorem 3), and the proof
> generalizes for an arbitrary number of polynomials. In ([6], Theorem 10) it has been
> proved that for many types of A and B there exists such a D ∈ Z[x] that S(A) ∩ S(B) =
> S(D). Our main result is that in fact for any A and B there exists such a D."

confidence (all Target-3 quotes above): fetched-verbatim (extracted from the arXiv PDF via
pdftotext; text is the author's own)

### Contrast: "primitive prime divisor" / Zsigmondy is a DIFFERENT notion
Source: https://en.wikipedia.org/wiki/Zsigmondy%27s_theorem (raw wikitext)

> "In [[number theory]], '''Zsigmondy's theorem''', named after [[Karl Zsigmondy]], states
> that if <math>a>b>0</math> are [[coprime]] [[integer]]s, then for any integer <math>n \ge
> 1</math>, there is a [[prime number]] ''p'' (called a ''primitive prime divisor'') that
> divides <math>a^n-b^n</math> and does not divide <math>a^k-b^k</math> for any positive
> integer <math>k<n</math>, with the following exceptions:
> *<math>n=1</math>, <math>a-b=1</math>; then <math>a^n-b^n=1</math> which has no prime divisors
> *<math>n=2</math>, <math>a+b</math> a [[power of two]] ...
> *<math>n=6</math>, <math>a=2</math>, <math>b=1</math>; then <math>a^6-b^6=63=3^2\times 7
> =(a^2-b^2)^2 (a^3-b^3)</math>"

> "This generalizes Bang's theorem, which states that if <math>n>1</math> and <math>n</math>
> is not equal to 6, then <math>2^n-1</math> has a prime divisor not dividing any
> <math>2^k-1</math> with <math>k<n</math>."

Zsigmondy set (the relevant named object):
> "Let <math>(a_n)_{n\ge1}</math> be a [[sequence]] of nonzero integers. The '''Zsigmondy
> set''' associated to the sequence is the [[set (mathematics)|set]]
> :<math>\mathcal{Z}(a_n) = \{n \ge 1 : a_n \text{ has no primitive prime divisors}\}.</math>
> i.e., the set of indices <math>n</math> such that every prime dividing <math>a_n</math>
> also divides some <math>a_m</math> for some <math>m < n</math>."

Also recorded verbatim: "Thus Zsigmondy's theorem implies that
<math>\mathcal{Z}(a^n-b^n)\subset\{1,2,6\}</math>, and [[Carmichael's theorem]] says that
the Zsigmondy set of the [[Fibonacci sequence]] is <math>\{1,2,6,12\}</math>, and that of
the [[Pell sequence]] is <math>\{1\}</math>." And, for Lucas/Lehmer sequences (Bilu, Hanrot,
Voutier 2001): "<math>\mathcal{Z}(a_n) \subseteq \{ 1 \le n \le 30 \}</math>".
Bibliographic: Y. Bilu, G. Hanrot, P.M. Voutier, "Existence of primitive divisors of Lucas
and Lehmer numbers", J. Reine Angew. Math. 539 (2001), 75-122.

confidence: fetched-verbatim

**Textual observation (not interpretation of our model):** the Zsigmondy/primitive-prime-
divisor framework is indexed by a *sequence position n* and asks which primes are new at
index n. The S(P) framework is indexed by a *polynomial* and asks which primes divide some
value at all. These are distinct notions in the sources; the fetched texts do not identify
them.

### "Primes represented by a norm form"
Source: WebSearch results (including
https://sites.uml.edu/daniel-glasscock/files/2021/06/normforms.pdf, "NORM FORMS REPRESENT
FEW INTEGERS BUT RELATIVELY MANY PRIMES"; and
https://en.wikipedia.org/wiki/Chebotarev_density_theorem)

Reported by search: "A prime p is represented as (p) = (x² − dy²) for some integers x,y if
and only if (p) splits completely in the corresponding extension." And from Chebotarev:
"the prime numbers that completely split in K have density 1/n among all primes" for K
Galois over ℚ of degree n.

confidence: paraphrased-from-fetch (WebSearch summaries; the Glasscock notes PDF and the
Chebotarev article were NOT fetched and quoted verbatim in this scan)

### Direct answer to the commission's question
The framework covering "the primes dividing at least one member of an explicitly given
FINITE list of nonzero algebraic integers" is, per the fetched sources, the **prime-divisor
set S(·)**, and the finite-list case is exactly the *union* of the S(P_i) (or, dually,
Järviniemi's theorem concerns *intersections* S(A) ∩ S(B) = S(D)). **No fetched source
gives a special name for the union over a finite list**, nor for the ℤ[ζ_n]-valued case
specifically.
confidence: the S(P) framework identification is fetched-verbatim; the statement that no
special name exists for the finite-list-union / ℤ[ζ_n] case is a **negative finding from
this scan** — absence of evidence in the sources fetched, tagged UNSOURCED as a claim about
the literature as a whole.

---

## Target 4. Primes defined by exceptional divisibility with no known governing pattern

This is the target with the richest standard vocabulary. All four requested classes exist
and are named.

### (a) Irregular primes (Kummer)
Source: https://en.wikipedia.org/wiki/Regular_prime (the "Irregular primes" section; raw
wikitext) — note "Irregular prime" redirects to `regular prime#Irregular primes`.

> "An odd prime that is not regular is an '''irregular prime''' (or Bernoulli irregular or
> B-irregular to distinguish from other types of irregularity discussed below)."

Irregular pair (the standard bookkeeping device):
> "If <math>p</math> is an irregular prime and <math>p</math> divides the numerator of the
> Bernoulli number <math>B_{2k}</math> for <math>0<2k<p-1</math>, then <math>(p,2k)</math>
> is called an '''irregular pair'''. In other words, an irregular pair is a bookkeeping
> device to record, for an irregular prime <math>p</math>, the particular indices of the
> Bernoulli numbers at which regularity fails."

**Density — Siegel's conjecture (verbatim):**
> "It has been [[conjecture]]d that there are [[Infinite set|infinitely]] many regular
> primes. More precisely [[Carl Ludwig Siegel]]{{sfnp|Siegel|1964}} conjectured that
> <math>e^{-1/2}</math>, or about 60.65%, of all prime numbers are regular, in the
> [[Asymptotic analysis|asymptotic]] sense of [[natural density]]."

and the article's open-problem banner:
> "{{unsolved|mathematics|Are there infinitely many regular primes, and if so, is their
> relative density <math>e^{-1/2}</math>?}}"

**Note on the commission's figure:** the commission stated irregular primes have
conjectural density 1 − e^(−1/2). The fetched source states the *regular* primes have
conjectural density e^(−1/2) ≈ 0.606531 (≈60.65%); the irregular density is therefore the
complement 1 − e^(−1/2) ≈ 0.3935. The complement form was NOT stated verbatim in the
fetched text.
confidence: fetched-verbatim for e^(−1/2) regular; the 1 − e^(−1/2) irregular figure is
paraphrased-from-fetch (complement of the quoted statement)

**Proven infinitude of IRREGULAR primes (verbatim) — note this is proven, unlike the regular case:**
> "[[Kaj Løchte Jensen|K. L. Jensen]] (a student of [[Niels Nielsen (mathematician)|Niels
> Nielsen]]) proved in 1915 that there are infinitely many irregular primes of the form
> <math>4n+3</math>."
> "In 1954 [[Leonard Carlitz|Carlitz]] gave a simple proof of the weaker result that there
> are in general infinitely many irregular primes."
> "Metsänkylä proved in 1971 that for any integer <math>T>6</math>, there are infinitely
> many irregular primes not of the form <math>mT\pm1</math>, and later generalized this."

Historical / FLT connection:
> "In 1850, Kummer proved that [[Fermat's Last Theorem]] is true for a prime exponent
> <math>p</math> if <math>p</math> is regular. This focused attention on the irregular
> primes."

confidence: fetched-verbatim

### (b) Wieferich primes
Source: https://en.wikipedia.org/wiki/Wieferich_prime (raw wikitext)

> "In [[number theory]], a '''Wieferich prime''' is a [[prime number]] ''p'' such that
> ''p''<sup>2</sup> divides {{math|1=2<sup>''p'' &minus; 1</sup> &minus; 1}}, therefore
> connecting these primes with [[Fermat's little theorem]], which states that every odd
> prime ''p'' divides {{math|1=2<sup>''p'' &minus; 1</sup> &minus; 1}}. Wieferich primes
> were first described by [[Arthur Wieferich]] in 1909 in works pertaining to [[Fermat's
> Last Theorem]]"

Known members (from the article infobox): first terms 1093, 3511; largest known term 3511;
OEIS A001220.

**THE KEY DENSITY HEURISTIC — this is exactly the standard vocabulary requested for
"these occur, we cannot predict which, and we conjecture they behave randomly" (verbatim):**
> "It has been conjectured (as for [[Wilson prime]]s) that infinitely many Wieferich primes
> exist, and that the number of Wieferich primes below ''x'' is approximately
> log(log(''x'')), which is a [[heuristic argument|heuristic result]] that follows from the
> plausible assumption that for a prime ''p'', the {{math|1=(''p'' &minus; 1)-th}} degree
> [[roots of unity]] modulo ''p''<sup>2</sup> are [[uniform distribution
> (discrete)|uniformly distributed]] in the [[multiplicative group of integers modulo
> n|multiplicative group of integers modulo ''p''<sup>2</sup>]]."

Complementary set / abc connection (verbatim):
> "A non-Wieferich prime is a prime ''p'' satisfying <math>2^{p-1}\not\equiv
> 1\bmod{p^2}</math>. [[Joseph H. Silverman|J. H. Silverman]] showed in 1988 that if the
> [[abc conjecture|''abc'' conjecture]] holds, then there exist infinitely many
> non-Wieferich primes."
> "Numerical evidence suggests that very few of the prime numbers in a given interval are
> Wieferich primes. The set of Wieferich primes and the set of non-Wieferich primes,
> sometimes denoted by ''W<sub>2</sub>'' and ''W<sub>2</sub><sup>c</sup>'' respectively, are
> [[Complement (set theory)|complementary sets]], so if one of them is shown to be finite,
> the other one would necessarily have to be infinite."

confidence: fetched-verbatim

### (c) Wall–Sun–Sun primes (= Fibonacci–Wieferich primes)
Source: https://en.wikipedia.org/wiki/Wall%E2%80%93Sun%E2%80%93Sun_prime (raw wikitext)

> "In [[number theory]], a '''Wall–Sun–Sun prime''' or '''Fibonacci–Wieferich prime''' is a
> certain kind of [[prime number]] which is conjectured to exist, although none are known."

Definition (verbatim):
> "Let <math>p</math> be a prime number. When each term in the sequence of [[Fibonacci
> numbers]] <math>F_n</math> is reduced [[modulo operation|modulo]] <math>p</math> ... the
> result is a [[periodic sequence]]. The (minimal) period length of this sequence is called
> the [[Pisano period]] and denoted <math>\pi(p)</math>. Since <math>F_0 = 0</math>, it
> follows that ''p'' [[divides]] <math>F_{\pi(p)}</math>. A prime ''p'' such that
> ''p''<sup>2</sup> divides <math>F_{\pi(p)}</math> is called a '''Wall–Sun–Sun prime'''."

Conjecture and FLT link (verbatim):
> "It has since been conjectured that there are infinitely many Wall–Sun–Sun primes."
> "Z. H. Sun and Z. W. Sun showed in 1992 that if the first case of [[Fermat's Last
> Theorem]] was false for a certain prime ''p'', then ''p'' would have to be a Wall–Sun–Sun
> prime. As a result, prior to [[Wiles's proof of Fermat's Last Theorem]], the search for
> Wall–Sun–Sun primes was also the search for a potential [[counterexample]] to this
> centuries-old [[conjecture]]."
> "It is conjectured that for every [[Discriminant#Fundamental discriminants|fundamental
> discriminant]] ''D'' not equal to 1, there are infinitely many Wall–Sun–Sun primes with
> discriminant ''D''."

**Historically notable framing of exactly the "sporadic, unpredictable" phenomenon
(verbatim block quote in the article, from Wall 1960):**
> "The most perplexing problem we have met in this study concerns the hypothesis
> <math>k(p^2) \neq k(p)</math>. We have run a test on digital computer which shows that
> <math>k(p^2) \neq k(p)</math> for all <math>p</math> up to <math>10000</math>; however,
> we cannot prove that <math>k(p^2) = k(p)</math> is impossible. The question is closely
> related to another one, 'can a number <math>x</math> have the same order mod <math>p</math>
> and mod <math>p^2</math>?', for which rare cases give an affirmative answer (e.g.,
> <math>x=3, p=11</math>; <math>x=2, p=1093</math>); hence, one might conjecture that
> equality may hold for some **exceptional** <math>p</math>."
(emphasis added here to locate the word "exceptional"; the source has no emphasis.
Citation in the article: D. D. Wall, "Fibonacci Series Modulo m", American Mathematical
Monthly 67(6) (1960), 525–532.)

Related named variants recorded verbatim in the same article: "tribonacci–Wieferich prime"
("No tribonacci–Wieferich prime exists below 10^11"), "Pell–Wieferich prime" ("13, 31, and
1546463 are Pell–Wieferich primes, and no others below 10^9"), and "Lucas–Wieferich prime"
("a Lucas–Wieferich prime ''p'' associated with (''P'', ''Q'') is a Wieferich prime to base
''Q'' and a Wall–Sun–Sun prime with discriminant ''D'' = ''P''<sup>2</sup> − 4''Q''").

confidence: fetched-verbatim

### (d) Mirimanoff primes
Source: https://en.wikipedia.org/wiki/Mirimanoff%27s_congruence (raw wikitext)

> "If the first case of Fermat's Last Theorem fails for the prime ''p'', then
> 3<sup>''p''-1</sup> ≡ 1 (mod ''p''<sup>2</sup>). A [[prime number]] with this property is
> sometimes called a ''Mirimanoff prime'', in analogy to a [[Wieferich prime]] which is a
> prime such that 2<sup>''p''-1</sup> ≡ 1 (mod ''p''<sup>2</sup>)."

Note the hedge in the source ("sometimes called"), and the article's own explanation:
> "the first instance of a Mirimanoff prime is so small that it was already known before
> Mirimanoff formulated the connection to FLT in 1910, which fact may explain the
> reluctance of some writers to use the name."

Also verbatim, the Bernoulli-numerator criterion (connecting back to (a)):
> "If an odd prime ''p'' does not divide one of the numerators of the [[Bernoulli number]]s
> ''B''<sub>''p''-3</sub>, ''B''<sub>''p''-5</sub>, ''B''<sub>''p''-7</sub> or
> ''B''<sub>''p''-9</sub>, then the first case of Fermat's Last Theorem, where ''p'' does
> not divide ''X'', ''Y'' or ''Z'' in the equation ''X''<sup>''p''</sup>+''Y''<sup>''p''
> </sup>+''Z''<sup>''p''</sup>=0, holds."

confidence: fetched-verbatim

### (e) Structural characterization?
**None of (b), (c), (d) has a proven structural characterization in the fetched sources.**
Wieferich: only two known (1093, 3511), infinitude conjectural on a uniform-distribution
heuristic. Wall–Sun–Sun: *none known at all*, existence itself conjectural. Mirimanoff:
name itself contested. Only the irregular primes (a) have a proven infinitude result
(Jensen 1915 / Carlitz 1954), and even there the *density* is conjectural (Siegel).
confidence: paraphrased-from-fetch (a summary of the individually-quoted statements above;
each underlying statement is fetched-verbatim in its subsection)

### The standard vocabulary requested
The phrase pattern the literature uses for "these occur, we cannot predict which, and we
conjecture they behave randomly" is, per the fetched sources: **"conjectured … the number
of X below x is approximately log(log(x)), which is a heuristic result that follows from
the plausible assumption that [the relevant residues] are uniformly distributed in [the
relevant group]"**. The word carrying the "we can't predict which" load is **"exceptional"**
(Wall 1960, quoted above) and **"irregular"** (Kummer).
confidence: fetched-verbatim (the quoted phrase patterns), assembled here without
interpretation.

---

## Target 5. Exceptional / bad primes in arithmetic geometry

### Name (a): "bad reduction" / "good reduction"
Source: https://en.wikipedia.org/wiki/Glossary_of_arithmetic_and_diophantine_geometry
(raw wikitext) — note "Good reduction" redirects here, to the `#G` section.

> "{{term|Bad reduction}} {{defn|1=See ''good reduction''.}}"

Good reduction (verbatim, with the crucial finite-exceptional-set sentence):
> "Fundamental to [[local analysis]] in arithmetic problems is to ''reduce'' ''[[modular
> arithmetic|modulo]]'' all prime numbers ''p'' or, more generally, [[prime ideal]]s. In
> the typical situation this presents little difficulty for [[almost all]] ''p''; ...
> ''Good reduction'' refers to the reduced variety having the same properties as the
> original, for example, an [[algebraic curve]] having the same [[genus of a curve|genus]],
> or a [[smooth variety]] remaining smooth. **In general there will be a finite set ''S''
> of primes for a given variety ''V'', assumed smooth, such that there is otherwise a
> smooth reduced ''V''<sub>''p''</sub> over '''Z'''/''p'''''Z'''.** For [[abelian
> varieties]], good reduction is connected with [[Ramification (mathematics)|ramification]]
> in the field of [[division point]]s by the [[Néron–Ogg–Shafarevich criterion]]."
(emphasis added here to locate the finite-set sentence; the source has no emphasis)

Primary citation given there: Serre, Jean-Pierre; Tate, John, "Good reduction of abelian
varieties", The Annals of Mathematics, Second series, 88(3), November 1968, pp. 492–517,
doi:10.2307/1970722.

confidence: fetched-verbatim

### Name (b): "exceptional primes" for a Galois representation (Serre)
Source: WebSearch results, including
https://math.mit.edu/~drew/vantage/SrinivasanSlides.pdf ("Computing exceptional primes
associated to Galois [representations]"), https://arxiv.org/pdf/1601.02863 ("Modular forms
of arbitrary even weight with no exceptional primes"),
https://pi.math.cornell.edu/~zywina/papers/PossibleImages/PossibleImages.pdf,
https://arxiv.org/pdf/0901.2513

As reported by the search: "A prime number ℓ is exceptional (relative to a pair consisting
of an elliptic curve E and a number field K) if the Galois representation map is not
surjective." And: "Serre showed that the Galois representation is surjective for all
sufficiently large primes; the other primes are termed exceptional." And: "For elliptic
curves without complex multiplication, Serre's Open Image theorem implies that for all but
finitely many primes ℓ, the mod-ℓ representation is surjective."

confidence: paraphrased-from-fetch (WebSearch-summarized; none of the listed PDFs was
fetched and quoted verbatim in this scan. Note the title of arXiv:1601.02863, "Modular
forms of arbitrary even weight with no exceptional primes", is itself direct evidence the
term is standard in titles.)

### Direct answer
**YES**, there is standard terminology for "a finite set of primes where a generic property
fails": **"bad reduction"** (geometric side, finite set S) and **"exceptional primes"**
(representation-theoretic side, Serre). The generic phrase used throughout is **"for all
but finitely many primes"** / **"for almost all p"**.
confidence: fetched-verbatim for the bad-reduction half; paraphrased-from-fetch for the
exceptional-primes half.

---

## Target 6. Collision primes in coding theory / cryptography — LARGELY A CLEAN NEGATIVE

### Result: NO standard term "collision prime" was found in the Reed–Solomon /
### proximity-testing / algebraic-geometry-code literature.

Searches run over that literature returned the expected RS/proximity-gap corpus
(https://eprint.iacr.org/2024/1586.pdf WHIR; https://dl.acm.org/doi/full/10.1145/3614423
and https://www.math.toronto.edu/swastik/rs-proximity-gaps-2025.pdf Proximity Gaps for
Reed–Solomon Codes; https://drops.dagstuhl.de/storage/00lipics/lipics-vol107-icalp2018/LIPIcs.ICALP.2018.14/LIPIcs.ICALP.2018.14.pdf
FRI) with **no occurrence of "collision prime" or "bad prime" as a named notion for primes
at which codeword separation degenerates.**

confidence: this negative is paraphrased-from-fetch — it reports what a bounded set of
WebSearch queries did and did not surface. It is **not** a proof of non-existence in the
literature; tagged as a scan-scoped negative.

### Closest named analogue found — from SPARSE POLYNOMIAL INTERPOLATION, not coding theory
Source: Andrew Arnold, Mark Giesbrecht, Daniel S. Roche, "Faster sparse interpolation of
straight-line programs", arXiv:1304.3483. https://arxiv.org/abs/1304.3483
(text extracted verbatim from https://arxiv.org/pdf/1304.3483 via pdftotext)

**"good prime" and "collide" (verbatim):**
> "Their algorithm first finds a good prime: a prime p for which the terms of f remain
> distinct when reduced modulo z^p − 1. We call such an image f mod (z^p − 1) a good image.
> Such an image gives us the values e_i mod p and hence χ(y) mod p."

> "Example 2. For f = z^33 + z^3, 5 is not a good prime because f mod (z^5 − 1) = 2z^3. We
> say z^33 and z^3 collide modulo z^5 − 1. 7 is a good prime, as the image f(z) mod (z^7 − 1)
> = z^5 + z^3 has as many terms as f(z) does."

**"bad prime" (verbatim):**
> "A good prime will be a prime p for which the image f mod (z^p − 1) has maximally many
> terms, which will be exactly t. Once we know we have a good image we can discard the
> images f mod (z^q − 1) for bad primes q, i.e. images with fewer than t terms."

**"ok prime" and the formal collision definition (verbatim):**
> "To interpolate a polynomial g, the sparse interpolation algorithm described by Giesbrecht
> and Roche (2011) requires a good prime p which keeps the exponents of g distinct modulo p.
> That is, g mod (z^p − 1) has the same number of terms as g. We define a weaker notion of a
> good prime, an ok prime, which separates most of the terms of g. To that end we measure,
> for fixed g and prime p, how well p separates the terms of g."

> "Definition 6. Fix a polynomial g = Σ_{i=1}^t c_i z^{e_i} ∈ R[z] with non-zero c_1, ..., c_t
> ∈ R, where e_i < e_j for i < j, we say c_i z^{e_i} and c_j z^{e_j}, i ≠ j, collide modulo
> z^p − 1 if e_i ≡ e_j mod p. We call any term c_i z^{e_i} of f which collides with any other
> term of f a colliding term of f modulo z^p − 1. We let C_g(p) ∈ [0, t] denote the number of
> colliding terms of g modulo z^p − 1."

> "Example 7. For the polynomial g = 1 + z^5 + z^7 + z^10, C_g(2) = 4, since 1 collides with
> z^10 and z^5 collides with z^7 modulo z^2 − 1. Similarly, C_g(5) = 2, since z^5 collides
> with z^10 modulo z^5 − 1."

**Density/probability of a good prime (verbatim):**
> "Fact 3 (Giesbrecht and Roche, 2011). Let f ∈ R[z] be a polynomial with at most T terms and
> degree at most D. Let λ = max(21, ⌈(3/5) T(T − 1) log D⌉). A prime p chosen at random in the
> range [λ, 2λ] is a good prime for f(z) with probability at least 1/2."

confidence: fetched-verbatim (extracted from the arXiv PDF via pdftotext)

**Textual note:** this "good/ok/bad prime" vocabulary is from the sparse-interpolation /
computer-algebra literature, NOT from coding theory. The fetched sources do not connect it
to Reed–Solomon separation or AG codes.

---

## Bibliographic references (as sourced above)

1. Proth primes — https://en.wikipedia.org/wiki/Proth_prime ; largest-known cited to
   Caldwell, "The Top Twenty: Proth", The Prime Pages, http://primes.utm.edu/top20/page.php?id=66
2. Dirichlet's theorem — https://en.wikipedia.org/wiki/Dirichlet%27s_theorem_on_arithmetic_progressions
   ; Selberg, "An Elementary Proof of Dirichlet's Theorem About Primes in an Arithmetic
   Progression", Annals of Mathematics 50(2) (1949), 297–304, doi:10.2307/1969454.
3. (ℤ/2^k ℤ)^× structure — https://en.wikipedia.org/wiki/Multiplicative_group_of_integers_modulo_n
   ; primary: Gauss, Disquisitiones Arithmeticae, arts. 90–91.
4. Järviniemi, Olli, "On the Common Prime Divisors of Polynomials", arXiv:2006.00941v1
   [math.NT], 1 June 2020. https://arxiv.org/abs/2006.00941
5. Zsigmondy's theorem — https://en.wikipedia.org/wiki/Zsigmondy%27s_theorem ; K. Zsigmondy,
   "Zur Theorie der Potenzreste", Monatshefte für Mathematik 3(1) (1892); A. S. Bang,
   "Taltheoretiske Undersøgelser", Tidsskrift for Mathematik 4 (1886), 70–80, 130–137;
   Bilu–Hanrot–Voutier, J. Reine Angew. Math. 539 (2001), 75–122.
6. Regular/irregular primes — https://en.wikipedia.org/wiki/Regular_prime ; Siegel (1964)
   for the e^(−1/2) conjecture; Jensen (1915); Carlitz, Proc. AMS 5(2) (1954), 329–331;
   Buhler–Crandall–Ernvall–Metsänkylä, Math. Comp. 61(203) (1993), 151–153.
7. Wieferich primes — https://en.wikipedia.org/wiki/Wieferich_prime ; Meissner (1913);
   Silverman, "Wieferich's criterion and the abc-conjecture", J. Number Theory 30(2) (1988),
   226–237.
8. Wall–Sun–Sun primes — https://en.wikipedia.org/wiki/Wall%E2%80%93Sun%E2%80%93Sun_prime ;
   D. D. Wall, "Fibonacci Series Modulo m", Amer. Math. Monthly 67(6) (1960), 525–532;
   Z.-H. Sun and Z.-W. Sun, "Fibonacci numbers and Fermat's last theorem", Acta Arith. 60(4)
   (1992), 371–388.
9. Mirimanoff primes — https://en.wikipedia.org/wiki/Mirimanoff%27s_congruence
10. Good/bad reduction — https://en.wikipedia.org/wiki/Glossary_of_arithmetic_and_diophantine_geometry
    ; Serre & Tate, "Good reduction of abelian varieties", Ann. of Math. (2) 88(3) (1968),
    492–517.
11. Arnold, Giesbrecht, Roche, "Faster sparse interpolation of straight-line programs",
    arXiv:1304.3483. https://arxiv.org/abs/1304.3483
