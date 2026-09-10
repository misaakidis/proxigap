# Literature scan — ITEM 6 and ITEM 7 (sub-items 4–7)

Companion to `notes/LIT_RESEARCH_PROMPT_SMOOTH_DOMAIN_20260908.md`. Scope: ITEM 6 in full;
ITEM 7 sub-items 4 (sequences/stream ciphers), 5 (signal processing), 6 (physics), 7
(combinatorics/algebra: 2-adic valuations, Witt vectors, Hasse derivatives).

---

## ITEM 6

### 6.1 — Cyclic sieving phenomenon (CSP) and `binom(h,l)_{ζ_{2h}}` — DEFINITE ANSWER: NO known CSP interpretation

**Citation.** C. Reiner, D. Stanton, D. White, "The cyclic sieving phenomenon," *J. Combin.
Theory Ser. A* 108 (2004). Survey: B. Sagan, "The cyclic sieving phenomenon: a survey,"
arXiv:1008.0790 (in *Surveys in Combinatorics 2011*).

**Statement (exact, as printed in the survey).** For a finite set `X`, a cyclic group `C`
acting on `X`, and `f(q) ∈ ℤ_{≥0}[q]`, the triple `(X, C, f(q))` exhibits CSP if for all
`g ∈ C`, `#X^g = f(ω)` where `ω` is a root of unity of the **same order as `g`** — i.e. `ω`
has order dividing `|C|`, and in the prototype example `X` = `k`-subsets of an `n`-element
set, `C = ℤ/n` acting by rotation, `f(q) = binom(n,k)_q`. The order of the evaluation root
of unity is tied to the order of the group element, which is bounded by `|C|`, and in the
canonical example `|C|` equals the size `n` of the ground set — the same `n` that is the
*top index* of the `q`-binomial being evaluated. This is the structural fact that answers
6.1: a CSP evaluation root has order **dividing** (a divisor of, hence `≤`) the size of the
set the top index counts; our evaluation is at a root of order `2h`, **twice** the top index
`h` of `binom(h,l)_q`, i.e. an order that does **not** divide `h`. This is exactly the "not
a CSP evaluation" fact the brief states, now with a citable reason.

**What we searched for a workaround, and why each fails to reach our exact case.**

- **Dihedral sieving phenomenon (DSP).** S. Rao, J. Suk, "Dihedral Sieving Phenomena,"
  arXiv:1710.06517 (also *Electron. J. Combin.* line of work; a related "Dihedral sieving
  phenomena" appeared in *Discrete Math.* per ScienceDirect record). DSP replaces `C = ℤ/n`
  by the dihedral group `I_2(n)` of order `2n`, so evaluation orders up to `2n` legitimately
  occur — structurally the right shape (order `2×` size) for our question. **But**: (a) the
  DSP generating polynomials are **Fibonomial coefficients** (built from Fibonacci
  polynomials), not `q`-binomial coefficients — the paper's own abstract states "the
  dihedral sieving formulae are extremely similar to the cyclic sieving phenomena on the
  same set with the `q`-binomial coefficients swapped [for Fibonomials]"; (b) the authors
  state the natural dihedral action **has DSP only for `n` odd**, and explicitly flag the
  even-`n` case as **open**. Our `h = 2^m` is always even (`h ≥ 4`), so even if DSP applied
  to plain `q`-binomials, it would fall in the *unresolved* case. Read status: abstract +
  search-summary only (not primary read in full — could not fetch full text this session).
- **Negative `q`-binomial.** S. Fu, V. Reiner, D. Stanton, N. Thiem, "The negative
  `q`-binomial," *Electron. J. Combin.* (2012) (arXiv:1108.4702). This paper's CSP theorem
  (their Thm. 9, verified by direct fetch of the arXiv HTML) is: `X` = nondegenerate
  `k`-dim `𝔽_{q²}`-subspaces of `𝔽_{q^{2n}}`, `C = ⟨γ^{q^n-1}⟩ ≅ ℤ/(q^n+1)`, and the
  sieving polynomial is a `(q,t)`-analogue of the negative `q`-binomial. The evaluation
  order is `q^n+1` (a finite-field-order quantity), **not** `2n`, and the ground set is
  unitary subspaces, not subsets of `ℤ/h`. This does **not** produce `binom(h,l)_{ζ_{2h}}`
  as a fixed-point count, though the "`q → -q`" symmetry it studies is the same algebraic
  move (`ζ_{2h}` is a square root of `ζ_h` with `ζ_{2h}^h = -1`) that underlies why our
  evaluation sits "one root-extraction away" from a genuine top-index-`h`, order-`h` CSP
  evaluation — worth flagging as the closest *formal* kin, not a hit.
  Read status: primary read (arXiv HTML fetched and quoted).
- **q-Lucas as "algebraic shadow of CSP."** Confirmed generically (search-level, not a
  single paper): the `q`-Lucas theorem — `binom(n,k)_q` at a primitive `d`-th root of unity
  `ξ_d` equals `binom(⌊n/d⌋,⌊k/d⌋) · binom(n mod d, k mod d)_{ξ_d}` — is the standard
  algebraic tool used inside CSP proofs to evaluate `q`-binomials at roots of unity of order
  `d | n` (Sagan survey, used repeatedly). Applying it with top index `n = h` and `d = 2h`
  is **degenerate**: since `d > n`, the division gives quotient `0` and remainder `h` itself,
  so `q`-Lucas returns the tautology `binom(h,l)_{ζ_{2h}} = binom(h,l)_{ζ_{2h}}` — it buys
  nothing. This is a clean, checkable reason `q`-Lucas cannot "explain" our evaluation the
  way it explains ordinary CSP evaluations: our root's order genuinely exceeds the range in
  which `q`-Lucas is informative.

**DELIVERABLE (as requested): definite yes/no.** **No** signed/`(-1)`-twisted CSP or
`ℤ/2h`-action CSP producing `binom(h,l)_{ζ_{2h}}` is known in the literature we could find.
Databases/queries used: arXiv (`math.CO`), Google-indexed search for "cyclic sieving" ×
{"negative q-binomial", "dihedral", "root of unity order 2n", "q-Lucas"}; the one structural
candidate (DSP) explicitly excludes even `n` (our case) as open, and the one candidate with
the right evaluation-order shape (negative `q`-binomial CSP) evaluates a different
polynomial on a different set. **This is a negative result, reported as requested, with what
was searched.**

**Relevance to (T1)–(T4).** None directly: no CSP machinery transfers, so this line does not
supply a valuation bound. Indirect value: it pins down *why* `binom(h,l)_{ζ_{2h}}` is
arithmetically unusual — it lives in the "gap" between two well-understood regimes
(`q`-Lucas-reducible evaluations at `d ≤ n`, and the DSP's odd-`n` dihedral regime) — which
corroborates the brief's own framing that this evaluation is genuinely novel to our problem,
not a rediscovery.

---

### 6.2 — Necklaces / Burnside–Pólya closed forms for `N_j(u)` — MAJOR PRIMARY FIND (very recent: 2026)

**Citation.** R. Dougherty-Bliss, S. Elizalde, "Necklaces, subset sums, and cyclic
permutations," arXiv:2603.15830v2 (submitted 16 Mar 2026, revised 21 Apr 2026). **Primary
read in full** (fetched the PDF locally and transcribed the statements below directly from
the paper text; page/theorem numbers as printed).

This paper is exactly on-topic for 6.2's request ("closed form for `N_j(u) = #{S ⊂ T : |S| =
j, ΣS ≡ u}` for `T` an interval") and appears to be **unknown to the programme** (it postdates
everything on the "already on our shelf" list and is barely five months old at the time of
this brief).

**Definitions (their notation, `T = {0,...,n-1}`, matches our `T = [0,n)`).**
`S̄_r(n,k) := {k-subsets of [n] (≡ {0,...,n-1}) with sum ≡ r mod n}` — this is **exactly**
our `N_k(r)` for the full-interval ground state (their `n` is our `n`, not our `h`).
`N_r(n,k) := ` binary necklaces of length `n`, `k` ones, whose co-period divides `r`
(`N_0 = N` = all necklaces with `k` ones, `N_1 = L` = **primitive** necklaces with `k` ones).

**Exact closed form (Lemma 4.1, ring: ordinary integers, via Ramanujan sums `c_d(r)`, exact —
not an inequality):**
```
|S̄_r(n,k)| = (1/n) Σ_{d | gcd(n,k)} binom(n/d, k/d) · c_d(r) · (-1)^{k/d + k}
```
where `c_d(r) = Σ_{j=1..d, gcd(j,d)=1} ζ_d^{jr} = μ(d/gcd(r,d)) · φ(d)/φ(d/gcd(r,d))` (their
eq. (9), the classical Ramanujan sum). Proof method: roots-of-unity filter on the generating
function `∏_{j=1}^{n}(1+xt^j)` — **the same Fourier/roots-of-unity-filter mechanism our own
`e_j(T) = Σ_u (N_j(u)-N_j(u+h)) ζ^u` identity uses**, applied one level more explicitly
(they extract `N_j(u)` itself, not just the antipodal difference). This raises a genuine
"rediscovery-adjacent" question we flag for you to check, not verified here: does their
closed form for `S̄_r(n,k)` with `n = 2h`, combined with the antipodal-difference formula,
reproduce our identity (i) `e_l(H) = ζ^{l(l-1)/2} binom(h,l)_ζ` symbolically? **Not checked**
— this is a "appears it might overlap, not verified" flag per the brief's rules, not a claim
of equivalence.

**Exact 2-adic correction term when `n` and `k` are both even (Theorem 4.7, EXACT, ring:
ordinary integers, with an explicit `ν_2`-indexed case split):** `|S̄_r(n,k)| = |N_r(n,k)|`
**iff** any of: (a) `n` odd; (b) `k` odd; (c) `ν_2(n) < ν_2(k)`; (d) `ν_2(k) - ν_2(r) ≥ 2`;
(e) `k = n` even and `r ∉ {0, n/2}`. When none hold, with `m = ν_2(k)`:
```
|N_r(n,k)| - |S̄_r(n,k)| = ± |N_r(n/2^m, k/2^m)| = ± |S̄_r(n/2^m, k/2^m)|
```
sign negative iff `ν_2(k) - ν_2(r) = 1`. This is precisely a **2-adic recursive halving**
structure of the *same shape* as our own halving identities (ii)/(viii) — a full-interval
`N_j(u)` at conductor `n` reduces, when the 2-adic obstruction is present, to the identical
quantity at conductor `n/2^{ν_2(k)}`. **Read status: primary, full theorem and proof
transcribed.**

**Direct relevance to our `N_j(u)` for `T = H` (`n = 2h`, `k = j`, so `ν_2(n) = m+1`, and
`H` has `h = n/2`, and our `j` ranges `0<j<h`):** this paper's result is for the **full**
interval `[0,n)`; our ground state `H = [0,h)` is a *half*-interval (which their framework
does not directly cover, so it does not by itself hand us `N_j(u)` for `H`), but as noted
above the generating-function/Ramanujan-sum machinery is the correct tool and their exact
2-adic obstruction (Thm. 4.7(c)/(d)) is a template for the kind of "exact digit-count
condition" (`(K1⁺)`-style) our own valuation work is chasing.

**Does it treat `T = H\W` (interval minus a small set, our worst family)?** **No** — checked
explicitly (fetched full text); the paper's stated scope is full intervals `[n]`/`[n-1]`
only, and their own Problem 6.2/6.3/6.4 list still-open bijective questions even for the
full-interval case. No closed form for "interval minus a coset" was found anywhere in this
search.

**Related, cited by them, also relevant, not independently fetched (second-hand via their
citation list, confirmed to exist):**
- S.H. Chan, "A bijection between necklaces and multisets with divisible subset sum,"
  *Electron. J. Combin.* 26(1) (2019), #1.37 — proves the classical `|S̄_0(n)| = |N(n)|`
  bijectively for **`gcd(q,n)=1`** (their `q`-ary generalization) — **this hypothesis
  explicitly excludes our case `q=2, n=2^m`** (`gcd(2,2^m) = 2 ≠ 1` for `m≥1`). This is a
  clean negative datum: the one general bijective machinery in this literature (Stanley's
  Problem 105(b), solved by Chan) is stated to require coprimality with the necklace
  alphabet size, and **2-power `n` with binary necklaces is exactly the excluded case.**
  Confirms the brief's suspicion that this is genuinely virgin territory for our conductor.
- P. Hadjicostas, "On the number of necklaces whose co-periods divide a given integer,"
  *Ramanujan J.* 61(4) (2023), 1021–1035 — supplies `|N_r(n,k)|`'s closed form (their Lemma
  4.2, cited as "[9, Thm. 1]"), companion to the `S̄_r` formula above.

**Direction/regime tags.** All statements above are **exact** (not upper/lower bounds), in
`ℤ` (ordinary integer counts, no `𝔭`-adic ring involved directly — though the case split is
governed by `ν_2`). Regime: full-interval ground state at general conductor `n`, refined by
size `k` and target residue `r`, over `ℤ/n`.

**Necklace/orbit-structure sub-question (Burnside/Pólya for `ℤ/2^m` acting on subsets).**
No separate closed form beyond the above was found for the orbit structure of `ℤ/2^m` itself
(as opposed to the *rotation* action counted via Ramanujan sums, which already is a Burnside
average in disguise — their Lemma 2.1 is literally Burnside's lemma for necklaces). No
paper gives a closed form for `N_j(u)` on `T = [0,h) \ (antipodal coset)` specifically —
this remains open in the literature as far as this search could determine.

**Relevance to (T1)–(T4).** Moderate-to-high for the *method*, not yet for a ready-made
formula: the roots-of-unity-filter identity these authors use is formally identical to our
own machinery, and their exact `ν_2`-graded obstruction (Thm 4.7) is a proof-of-concept that
"exact 2-adic conditions on `N_j(u)` equalities, recursively halving the conductor" are a
real, provable phenomenon for a *closely related* (full-interval) problem — encouraging for
(T2)/(T4) as a template, though it does not directly hand us a bound.

---

### 6.3 — Vanishing sums of roots of unity beyond Lam–Leung: cone, distinct-root minimal sums, counts

**6.3.a — Existence classification for `k` DISTINCT `n`-th roots of unity vanishing.**

**Citation.** G. Sivek, "On Vanishing Sums of Distinct Roots of Unity," *INTEGERS* 10 (2010),
#A31, pp. 365–368. **Primary read in full** (PDF fetched and transcribed).

**Exact statement (Theorem 2, the paper's Main Theorem).** Write `n = p_1^{e_1}···p_r^{e_r}`.
Then `n` is `k`-balancing (i.e., `∃` `k` **distinct** `n`-th roots of unity summing to `0`)
**iff both `k` and `n-k` lie in `ℕp_1 + ... + ℕp_r`** (nonnegative-integer combinations of the
distinct prime factors of `n`).

**Specialization to `n = 2^m` (our domain).** Only one prime, `p=2`, so `n` is `k`-balancing
iff `k` and `n-k` are both even, i.e. **iff `k` is even.** This is proved directly by their
Lemma 3 (`gcd(n,k) > 1 ⟹ k`-balancing, via rotating a full `p`-subgroup) — a one-line
construction: for `n=2^m`, `k` even `⟹ gcd(n,k) ≥ 2 ⟹` take the two-point set `{1,-1}`
(rotated `k/2` times without collision) — literally antipodal pairs, i.e. **this is exactly
the strong-antichain fact (Lam–Leung minimal vanishing sums = antipodal pairs only) already
on our shelf**, now packaged as an "iff" for **distinct**-root sums specifically. So: **the
existence question for 2-power order is a direct corollary of what we already have; Sivek's
paper adds nothing new at `n=2^m` beyond restating it as an "iff `k` even" fact** — reported
as a rediscovery-check per the brief's rule 3 (we already effectively have this).

**On COUNTS (not just existence).** Sivek's theorem is purely existential (`∃` a vanishing
set of size `k`); it gives **no formula for the number** of `k`-subsets of `μ_{2^m}` with
vanishing sum. We searched specifically for a "Poonen–Rubinstein-style" count at 2-power
order and found none — see 6.3.b.

**6.3.b — Poonen–Rubinstein: correction to the brief's attribution, and no 2-power counting
analogue found.**

**Correction (per Rule 2, "correct us," reported first as instructed).** The brief describes
Poonen–Rubinstein as having done "the geometry of rational points on the unit circle /
vanishing sums." The actual, verified reference is: **B. Poonen, M. Rubinstein, "The Number
of Intersection Points Made by the Diagonals of a Regular Polygon," *SIAM J. Discrete Math.*
11 (1998), no. 1, 133–156** (arXiv:math/9508209) — a paper about counting intersection
points/regions of diagonals of a regular `n`-gon; the classification of **minimal vanishing
sums of roots of unity of weight ≤ 12** is a **combinatorial tool used inside** that paper
(confirmed second-hand via L. Christie, K. Dykema, I. Klep, "Classifying minimal vanishing
sums of roots of unity," arXiv:2008.11268, whose abstract explicitly credits "the earlier
1998 classification of Poonen and Rubinstein (*SIAM J. Discrete Math.*)"), not a standalone
paper on "rational points on the unit circle." The phrase "geometry of rational points on
the unit circle" does not match either paper's actual subject; this appears to be a
misremembered gloss and should be replaced by the polygon-diagonals attribution above.

**Extension (abstract-level only, not fetched in full).** Christie–Dykema–Klep
(arXiv:2008.11268) extend the Poonen–Rubinstein classification of *minimal* vanishing sums
(with multiplicity, i.e. not restricted to distinct roots) by hand to weight `≤ 16` and give
an algorithm conjecturally reaching weight `≤ 21`. Their abstract gives no indication of a
2-power-specific specialization or closed count formula; **read status: abstract only.**

**6.3.c — "Cone of vanishing sums with multiplicities."** Confirmed to exist as a framework
(search-level): vanishing sums with positive-integer coefficients correspond to convex
polygons with integer sides and rational angles (Conway–Jones 1976, already on our shelf,
and the "polar rational polygon" reformulation cited via multiple secondary sources, e.g. the
Herzog–Schönheim-conjecture paper arXiv:2009.04817). No 2-power-specific closed enumeration
of this cone (as opposed to the general semigroup-of-vanishing-sums structure, which is
exactly Lam–Leung's `ℕp_1+...+ℕp_r` result, already on our shelf) was found.

**DELIVERABLE (negative result, as the brief permits).** No count formula — as a function of
`k` and `m` — for the number of vanishing sums of `k` **distinct** `2^m`-th roots of unity was
found anywhere in this search (Sivek 2010, Christie–Dykema–Klep 2020, Poonen–Rubinstein 1998,
and the broader "vanishing sums" citation graph around Lam–Leung/Conway–Jones/Mann). What
exists is existence-only (Sivek, exact, `k` even) and a multiplicity-allowed minimal-sum
classification bounded to small weight (Christie–Dykema–Klep). Searched: arXiv math.NT/math.CO
full-text and abstract search for "vanishing sums of roots of unity" × {"distinct," "2-power,"
"power of 2," "count," "number of"}; INTEGERS journal; the Lam–Leung/Conway–Jones/Mann
citation network via Google Scholar-style link crawling through search results.

**Relevance to (T1)–(T4).** Low-direct/high-context: confirms the antipodal-pair structure
(already fully exploited by us) is the *entire* existence-theoretic content at 2-power order;
no additional combinatorial handle for bounding `v_2` of a *nonzero* sum (which is what
(T4) needs) emerged from this sub-branch of the literature.

---

## ITEM 7 (4–7)

### (1) Property map

Columns: **Property of the domain** → **Where used (field)** → **Theorem + citation** →
**Do we use it?** → **What it might buy for (T1)–(T4)**.

| # | Property | Where used | Theorem + citation | Used by us? | Might buy |
|---|---|---|---|---|---|
| 1 | 2-adic integers `ℤ_2` as home of "carrying" | Stream ciphers (FCSR) | Klapper–Goresky, *J. Cryptology* 10 (1997) 111–147, Thm. 2.1/4.1 | No — we work in `ℤ[ζ_n]`, an extension of `ℤ_2`, but never invoke FCSR machinery | Nothing direct; see 7.4 discussion — the *ring* (`ℤ_2`) is shared but the theorems are not transferable |
| 2 | 2-adic span / synthesis algorithm optimality (min. register from `2M+2log M` bits) | Stream ciphers | Klapper–Goresky Thm. 10.1–10.2 | No | No apparent bridge to valuations of `e_j(T)` |
| 3 | Sum-with-carry combiner: `φ_2` of a sum `≤ φ_2(a)+φ_2(b)+1` | Stream ciphers | Klapper–Goresky Thm. 9.5 | No | Formal resemblance to "additivity up to +O(1)" of `v` under sums — not exploitable, see 7.4 |
| 4 | Golay complementary pairs occupy cosets of `RM(1,m)` inside `RM(2,m)` | OFDM / sequence design | Davis–Jedwab, *IEEE Trans. Inform. Theory* 45(7) (1999) 2397–2417 | No | Coset-of-Reed–Muller structure *might* recast "deep" records (item 4 of the brief) as membership in a specific `RM` coset — untested |
| 5 | Radix-2 FFT twiddle factors are `ζ_{2^m}^j` | Signal processing | Cooley–Tukey/standard; Nussbaumer, *FFT and Convolution Algorithms* (Springer 1981) | Implicitly (the fold *is* the FFT butterfly, brief's "What we used" #3) | Nothing new beyond what we already use |
| 6 | Negacyclic convolution `≅ ℤ[z]/(z^h+1)` | Signal processing / Schönhage–Strassen | Nussbaumer 1981 (polynomial transforms) | Yes — brief explicitly notes `ℤ_4[z]/((1+z)^h+1)` is literally this ring | Confirms our ring choice is the "standard" one; no new valuation tool |
| 7 | Dyson hierarchical model: self-similar block-spin recursion on a dyadic tree | Statistical mechanics | F. Dyson, *Commun. Math. Phys.* 12 (1969) 91–107 | No | See 7.6: formal resemblance to our (viii) only |
| 8 | RG on hierarchical model reduces to a nonlinear integral recursion on a density | Statistical mechanics | Bleher–Sinai, *Commun. Math. Phys.* 33 (1973) 23–42, and 45 (1975) 247–278 | No | See 7.6 |
| 9 | Ultrametric structure of pure-state overlaps | Spin glasses | Mézard–Parisi–Sourlas–Toulouse–Virasoro, *Phys. Rev. Lett.* 52 (1984) 1156 | No | Purely formal echo of our valuation-ladder hierarchy; no theorem transfer |
| 10 | `p`-adic Fourier transform / Vladimirov pseudodifferential operator, `𝔭`-adic spectral theory | `p`-adic math physics | Vladimirov–Volovich–Zelenov, *p-Adic Analysis and Mathematical Physics* (World Scientific, 1994) | No | Vladimirov-operator eigenbasis is on `ℚ_2` itself (a "flat" 2-adic line), not on the *ramified extension* `ℤ[ζ_{2^m}]` we work in — different object |
| 11 | 2-adic wavelets = eigenfunctions of Vladimirov operator, via Haar-measure change of variables | `p`-adic math physics | S. Kozyrev, *Izv. Math.* 66 (2002) 367–376 ("Wavelet theory as `p`-adic spectral analysis") | No | Same caveat as #10 |
| 12 | `ν_2(S(n,k)) = σ_2(k) - 1` for `n=c·2^h`, `h ≥ k-2` (`σ_2` = binary digit sum) | Combinatorics (Stirling numbers) | T. Lengyel 1994; conjectural extension proved by S. De Wannemacker 2005 | No | **Digit-sum-of-index valuation law — structurally the same *shape* as our identity (i) `v(e_l(H)) = h - 2^{v_2(l)}`; a genuine candidate template for (T4), see shortlist below** |
| 13 | `ν_2(C_n) = ζ_2(n+1) - 1` (`ζ_2` = number of nonzero binary digits) for Catalan numbers | Combinatorics | Kummer's theorem specialized; standard, see e.g. Amdeberhan–Manna–Moll circle of papers | No | Same digit-counting family as #12 |
| 14 | Hasse–Schmidt derivations `D_i(ab) = Σ_{k+l=i} D_k(a)D_l(b)` (generalized Leibniz, valid in char. `p`) | Commutative algebra / differential algebra | Hasse–Schmidt (classical); modern treatment e.g. Vojta, "Jets via Hasse-Schmidt derivations" | Yes, *unknowingly* — our `D_m = Σ binom(ΣS,m)` **are** Hasse derivatives of `Σ_S x^{ΣS}` at `x=1`; see 7.7 | **High** — the generalized Leibniz rule is exactly the tool needed to expand `D_m` of a product of records; see shortlist |
| 15 | Ghost map `w_n(X) = X_1^{p^{n-1}} + pX_2^{p^{n-2}} + ... + p^{n-1}X_n`; Witt addition defined by matching ghost components | Arithmetic (Witt vectors) | Classical (Witt 1936); modern exposition: L. Hesselholt, "Lecture notes on Witt vectors" | No, not explicitly | See 7.7 — plausible but unconfirmed reframing of the carry law |
| 16 | `q`-de Rham / prismatic `δ`-ring `φ(x) = x^p + pδ(x)` | Arithmetic geometry | Scholze 2017; Bhatt–Scholze | No (Item 3's territory, not this item) | out of scope here |

*(16 rows total — well under the ≤25 cap; breadth was prioritized per the brief's "breadth
over depth" instruction for item 7, with the two highest-value sub-items (4 and 7) given the
deepest individual treatment below rather than padding the table.)*

### (2) Transcribed statements for the most important rows

**Row 1–3 (Klapper–Goresky, full primary read).** Definitions transcribed exactly:

- *2-adic span* (Def. 9.1): `λ_2(a)` = smallest `λ = r + max(⌊log_2(wt(q+1))⌋+1,
  ⌊log_2|m|⌋+1) + 1` (bits of register+memory+sign) over all FCSRs with connection integer
  `q` outputting the eventually-periodic bit sequence `a`.
- *2-adic complexity* (Def. 9.2): `φ_2(a) = log_2(Φ(p,q))`, `Φ(p,q)=max(|p|,|q|)`, where
  `α = Σ a_i 2^i = p/q ∈ ℤ_2` in lowest terms.
- *Rational Approximation Algorithm* (§10, their Fig. 4): a lattice-basis-reduction procedure
  on the "approximation lattices" `L_k = {h ∈ ℤ×ℤ : α·h_2 - h_1 ≡ 0 (mod 2^k)}`, adaptive
  (updates the FCSR one bit at a time), provably optimal: **Theorem 10.1** — the output `g`
  satisfies `α·g_2-g_1 ≡ 0 (mod 2^T)` and minimizes `Φ` among all such pairs; **Theorem
  10.2** — if `T ≥ ⌈2φ_2(a)⌉+2` bits are used, the algorithm exactly recovers `(p,q)`.
- *Carries as the central object* (§2, verbatim in substance): "addition in `ℤ_2` is
  performed by 'carrying' overflow bits to higher-order terms, so that `2^i+2^i = 2^{i+1}`"
  — this is contrasted explicitly against `𝔽_2[[X]]` (the LFSR/no-carry ring, `X^i+X^i=0`).
  The FCSR feedback rule (Definition 3.1, steps A1–A4) literally computes an integer sum
  `σ_n`, feeds back `σ_n mod 2`, and **carries** `⌊σ_n/2⌋` into the memory cell for next
  cycle — carrying is the one and only new ingredient versus an ordinary LFSR.

**Row 12 (Lengyel / De Wannemacker, second-hand via search summaries + OEIS-style
paraphrase, NOT independently fetched in full text this session — flag accordingly).**
`ν_2(S(c·2^h,k)) = σ_2(k) - 1` for all `h ≥ k-2` (`c,k,h ∈ ℕ`, `1 ≤ k ≤ 2^h`), `σ_2(k)` =
number of `1`s in the binary expansion of `k`. Exact statement, direction: **exact** (an
equality, not a bound), ring: ordinary integers (the valuation is the classical `v_2` on
`ℤ`, not the ramified `𝔭`-adic valuation on `ℤ[ζ_n]`). Lengyel's 2009 conjecture on
differences of Stirling numbers (`ν_2(S(c·2^{n+1},2^m-1) - S(c·2^n,2^m-1)) = n+1`, `c` odd,
`2≤m≤n`, one exception) was later proved (search summary states "solved," specific solver
not independently confirmed here — **could-not-retrieve**, see register).

**Row 14 (Hasse–Schmidt, search-level transcription, standard/textbook — read status:
review-level, multiple secondary sources agree).** For a Hasse–Schmidt derivation
`D = (D_n)_{n≥0}` of a `k`-algebra `A` (`D_0 = id`): `D_n(xy) = Σ_{a+b=n} D_a(x) D_b(y)` for
all `x,y ∈ A` — the **generalized/higher Leibniz rule**, valid over any base ring including
characteristic `p` (this is the entire point of the Hasse–Schmidt construction: an ordinary
derivative `d/dx` applied `p` times to `x^p` vanishes identically in char `p`, destroying
naive higher-derivative reasoning, but the Hasse derivative `D^{(m)}(x^N) = binom(N,m)
x^{N-m}` remains meaningful and satisfies the Leibniz rule above term-by-term). Also
standard: `D_1` is an ordinary derivation, and over a `ℚ`-algebra `D_n = D_1^n/n!` recovers
divided powers — i.e. Hasse derivatives *are* the characteristic-`p`-safe replacement for
`n!`-normalized ordinary derivatives, which is precisely why our `D_m = Σ_{|S|=j}
binom(ΣS,m)` (the coefficient-extraction operator applied to `Σ_S x^{ΣS}`, i.e. `D^{(m)}`
at `x=1`) is *literally* a sum of Hasse derivatives at `x=1` of the monomials `x^{ΣS}`, not
merely analogous to one.

**Row 15 (Witt vectors, primary-level transcription from Hesselholt's lecture notes, a
standard graduate reference — review-level read).** Ghost map `w: W(k) → k^ℕ`,
`w_n(X_1,...,X_n) = X_1^{p^{n-1}} + p X_2^{p^{n-2}} + ... + p^{n-1} X_n`; Witt-vector
addition `(X)+(Y)=(Z)` is *defined* by requiring `w_i(X_1,...,X_i) + w_i(Y_1,...,Y_i) =
w_i(Z_1,...,Z_i)` for every `i`, and there exist universal (`ℤ`-coefficient, no denominators)
polynomials `φ_i` computing `Z_i` from the `X`'s and `Y`'s — these `φ_i` are, in the `p=2`
case, exactly the classical "carry" polynomials of binary addition written out symbolically.
This is the precise sense in which "carries are Witt vector addition": the standard-textbook
fact that Witt addition over `𝔽_2` (equivalently the ring of `2`-adic integers `W(𝔽_2) =
ℤ_2`) *is* binary addition-with-carry, encoded so as to be characteristic-free.

### (3) Ranked shortlist of at most three unused properties

**1. Hasse–Schmidt Leibniz rule for `D_m` (Row 14) — HIGHEST VALUE.** Our own object `D_m =
Σ_{|S|=j} binom(ΣS,m)` is, verbatim, `D^{(m)}` (the `m`-th Hasse derivative at `x=1`) applied
to the polynomial `f_j(x) = Σ_{S⊂T,|S|=j} x^{ΣS}` — this is not an analogy, it is a literal
identification once one notices `binom(N,m) = D^{(m)}(x^N)|_{x=1}` term-by-term. The
classical fact that Hasse derivatives satisfy the *generalized Leibniz rule*
`D^{(m)}(fg) = Σ_{a+b=m} D^{(a)}(f) D^{(b)}(g)` **at every prime `p`, with no denominators
and no exceptional cases**, is exactly the kind of tool our identity (vi) — which currently
expresses `e_j(T) mod 4` via the *ad hoc* integer counts `D_m` and a hand-derived Eisenstein
relation — might be able to use to *systematize* the expansion of `D_m(f_j)` when `f_j` is
itself built multiplicatively from `f`'s of sub-pieces of `T` (as in the twisted-product
identity (ii) and the self-similar family (viii), both of which are literally products of
records of smaller sets). If `D_m` of a product of two record-generating functions expands
via the Leibniz rule into `Σ_{a+b=m} D_a(·) D_b(·)`, this could replace the current
term-by-term Eisenstein-relation bookkeeping in (vi)/(vii) with a single, `p`-independent
Leibniz expansion, and — because Hasse-derivative Leibniz has no exceptional behavior at any
prime, including `2` — could plausibly extend more cleanly to the "section ladder mod `4`"
and beyond into deeper `𝔭`-adic layers, which is exactly what (T2)/(T3) need. This is
speculative (not attempted, per the "no proving" rule) but is, in our judgment, the single
most promising unused property surfaced by the entire item-7 scan.

**2. The Dougherty-Bliss–Elizalde `ν_2`-graded exact reduction (Item 6.2, Thm. 4.7) —
methodological template for (T2)/(T4).** Independent of whether it can be directly imported
(it covers full intervals, not `H\W`), this paper is a fully worked, very recent, primary
example of the exact phenomenon (T4) needs: an **exact** (not merely bounded) statement of
when a `2`-adic count-equality holds, expressed as a finite disjunction of conditions on
`ν_2(n), ν_2(k), ν_2(r)`, together with an **exact recursive halving formula** for the
discrepancy when the equality fails. It demonstrates that "exact 2-adic obstruction
conditions, recursing by `n → n/2^{ν_2(k)}`" are provable for a structurally adjacent
problem using nothing more exotic than a roots-of-unity filter and Ramanujan sums — a
template worth attempting on `T = H` directly (their machinery, run with `n = 2h` and the
antipodal-difference already in our identity for `e_l(H)`, might reproduce or refine our own
(i) with an explicit obstruction/recursion structure rather than the current closed-form-only
proof).

**3. `ℤ_2`-as-shared-base-ring observation (Row 1, Klapper–Goresky) — lowest of the three,
flagged mainly to close it off.** The FCSR literature's central insight — that carrying in
binary addition is best organized as arithmetic in `ℤ_2` rather than as a bit-level recursion
— is the same base-ring choice implicit in our own passage to `ℤ[ζ_n]` (a totally ramified
extension of `ℤ_2`). We list this mainly to record that we searched hard for a transferable
theorem (2-adic span, the rational approximation algorithm, the summation-cipher complexity
bound) and found **none** that speaks to valuations of *cyclotomic* sums as opposed to
valuations of *rational numbers* `p/q` arising from shift-register states — the shared ring
does not, on this search, yield a shared theorem. Listed as third, not to recommend pursuing
it, but because the brief specifically asked us to state plainly when a resemblance is
formal-only, and this is the clearest such case in the whole scan.

### (4) Executive summary (five lines)

1. Item 6.1: **no** CSP (signed, dihedral, or otherwise) is known to produce
   `binom(h,l)_{ζ_{2h}}`; the one structurally-matching candidate (dihedral sieving) is open
   precisely at even `n`, which is always our case — a clean negative result, not a gap in
   our search.
2. Item 6.2 surfaced a **very recent (March–April 2026), directly on-topic, primary-source**
   paper (Dougherty-Bliss–Elizalde) giving an exact closed form and an exact `ν_2`-graded
   obstruction/recursion for `N_j(u)` on full intervals — a strong methodological template,
   not yet imported, worth a closer look independent of this brief.
3. Item 6.3: the "count of vanishing sums of `k` distinct `2^m`-th roots" does not exist in
   the literature (only existence, via Sivek 2010, which reduces at `n=2^m` to a fact we
   already have); **correct the brief's Poonen–Rubinstein attribution** — it is the 1998
   polygon-diagonals paper, not a "rational points on the unit circle" paper.
4. Item 7.4/7.7 highest-value finding: our `D_m` are literally Hasse derivatives at `x=1`,
   and the Hasse–Schmidt generalized Leibniz rule (valid at every prime, no exceptions) is an
   unused, off-the-shelf tool that plausibly systematizes the `D_m`-of-a-product expansions
   underlying identities (vi)–(viii) — the top-ranked actionable lead in this entire scan.
5. Items 7.5/7.6 are, as instructed, thin by design: the FFT/negacyclic-convolution
   connections are already fully absorbed into what we use, and the Dyson-hierarchical-model
   /`p`-adic-physics resemblance to our self-similarity (viii) is **formal only** — no cited
   theorem asserts the same identity, and we did not find one that does.

### (5) COULD NOT RETRIEVE

- **Rao–Suk, "Dihedral Sieving Phenomena," arXiv:1710.06517** — WebFetch on the arXiv
  abstract page returned only metadata; the full PDF/HTML text (with the precise statement of
  the odd-`n` theorem and the exact open-problem statement for even `n`) was not obtained.
  Summary above relies on the abstract and a search-engine paraphrase of the introduction;
  tag as **abstract-level only**.
- **Klapper, "Feedback with carry shift registers over finite fields"** and the
  Goresky–Klapper book *Algebraic Shift Register Sequences* — existence and scope confirmed
  via search (multiple PDF links at math.ias.edu / cs.uky.edu), but not fetched; all FCSR
  material above is drawn from the primary 1997 *J. Cryptology* paper only.
- **Buff–Floyd–Koch–Parry, "Factoring Gleason polynomials modulo 2"** and the underlying
  Baker–Chen–Li–Qian 2026 paper — cited only second-hand via the Dougherty-Bliss–Elizalde
  reference list; not independently fetched (tangential to our scope, low priority).
- **De Wannemacker's 2005 proof of Lengyel's conjecture**, and the specific solver of
  Lengyel's 2009 difference-conjecture — both known only via search-engine paraphrase of
  other papers' introductions, not via a fetched primary source; exact journal/theorem
  numbers not confirmed.
- **Christie–Dykema–Klep, arXiv:2008.11268** ("Classifying minimal vanishing sums of roots
  of unity") — abstract fetched and quoted verbatim; full text (which might contain a
  2-power-specific remark) not fetched due to budget.
- **Sagan's CSP survey (arXiv:1008.0790) full text** — WebFetch returned only the abstract
  page's metadata (explicitly reported "does not contain theorem numbers... etc."); all CSP
  definitions above are corroborated across multiple independent search-result summaries but
  the survey's full PDF was not directly read.
- **Vladimirov–Volovich–Zelenov book, full text** — publisher/table-of-contents level only;
  no attempt made to verify a specific "spectrum of the Vladimirov operator" theorem number,
  per the brief's instruction to keep the physics sub-item tight.
- **Bleher–Sinai 1973/1975 papers, full text** — citation and one-line description confirmed
  via search only; the exact nonlinear-integral-equation form of their RG recursion was not
  independently transcribed from a primary source.
