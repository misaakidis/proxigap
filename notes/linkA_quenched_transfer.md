# Link A: the quenched transfer (spectrum → worst-case list)

*Working note, 2026-07-17. Status tags as in CORPUS. This is the missing
link between the μ_s relation-spectrum program (§A of the submission) and
the prize object: a worst-case-over-received-words list bound that takes
the relation spectrum as input.*

## 1. The object, reformulated

RS code: evaluations of deg \(<m\) polynomials on the smooth domain
\(D=\mu_n\subset\mathbb{F}_p^\times\), agreement threshold \(a=(1-\delta)n\).
Near capacity write \(a=m+g\) with **excess** \(g\ge1\) (the prize regime is
\(g\asymp n/\log n\)).

**[DERIV] Interpolation bijection.** For \(a\ge m\), every \(c\in\Lambda_a(r)\)
is determined by any \(m\) points of its agreement set, so

\[
\Lambda_a(r)\;\longleftrightarrow\;
\{(m{+}g)\text{-subsets }S\subseteq\mu_n:\ r|_S\text{ lies on a deg}<m\text{ curve}\}
\]

(up to the standard subset/codeword multiplicity). The list problem **is**
an excess-collinearity count. Johnson is the pairwise shadow of this
statement; KKH/antipodal constructions are its equality cases.

**[DERIV] Syndrome form.** \(r|_S\) lies on a deg \(<m\) curve iff the \(g\)
divided differences of order \(\ge m\) vanish:
\[
\mathrm{Syn}_j(S):=\sum_{x\in S}\frac{r(x)\,x^{j}}{\prod_{y\in S\setminus\{x\}}(x-y)}=0,
\qquad j=0,\dots,g-1 .
\]
On the **full** smooth domain the Lagrange weight is a monomial:
\(\prod_{y\in\mu_n\setminus\{x\}}(x-y)=n\,x^{n-1}\) (derivative of
\(x^n-1\)); for proper subsets the weight is that monomial divided by the
complementary chord product \(\prod_{y\notin S}(x-y)\) — **cyclotomic chord
products**, i.e. exactly the multiplicative objects of the §A.5.3
resonance/census program. This is where the smooth-domain arithmetic
enters the list count, and only here.

## 2. Candidate statements

**T1 (rigid-tuple relation extraction) [CONJ, proof target].**
Let \(c_1,c_2,c_3\in\Lambda_a(r)\) be distinct and suppose the pairwise
differences \(q_{ij}=c_i-c_j\) are *split over* \(\mu_n\) (all roots in
\(\mu_n\); automatic when co-agreement \(=\deg q_{ij}\)). From
\(q_{12}+q_{23}+q_{31}=0\), each coefficient index \(t\) yields
\[
\lambda_{12}e_t(R_{12})+\lambda_{23}e_t(R_{23})+\lambda_{31}e_t(R_{31})=0,
\]
\(R_{ij}\subset\mu_n\) the root sets, \(e_t\) elementary symmetric
functions: bounded-weight vanishing sums of \(\mu_n\)-elements with three
scalar coefficients. Claim: unless the triple is condensate-structured
(antipodal-compatible), at least one of these is a **non-forced** relation
of weight \(\le 3(m-1)\). *Kill criterion:* a split triple over a prime
with empty non-forced spectrum at weight \(\le3(m-1)\).

### T1 at submission rigor [CONJ — precise statement]

**Setup.** Fix \(n=2^v\ge8\), prime \(p\equiv1\pmod n\), domain
\(D=\mu_n\subset\mathbb{F}_p^\times\), RS evaluation code of dimension
\(m\) (polynomials of degree \(<m\)), agreement threshold \(a=m+g\) with
excess \(g\ge1\). Write \(\Lambda_a(r)\) for the list of codewords
agreeing with a received word \(r:D\to\mathbb{F}_p\) on at least \(a\)
points. Identify codewords with coefficient tuples
\(c=(c_0,\ldots,c_{m-1})\in\mathbb{F}_p^m\).

**Hypotheses.** Let \(c_1,c_2,c_3\in\Lambda_a(r)\) be pairwise distinct.
Set \(q_{ij}:=c_i-c_j\in\mathbb{F}_p[x]_{\deg<m}\) (as polynomials) and
write \(d_{ij}:=\deg q_{ij}\) (so \(1\le d_{ij}\le m-1\)). Assume each
\(q_{ij}\) is **split over** \(\mu_n\): it has \(d_{ij}\) distinct roots
in \(\mu_n\). Write \(R_{ij}\subset\mu_n\) for the root set
(\(|R_{ij}|=d_{ij}\)). (Split is automatic whenever the co-agreement
\(|\{x\in\mu_n:c_i(x)=c_j(x)\}|\) equals \(d_{ij}\), since those
co-agreement points are exactly the roots.)

**Identity.** Coefficient-wise,
\[
q_{12}+q_{23}+q_{31}=0\quad\text{in }\mathbb{F}_p[x].
\]
Expanding each \(q_{ij}\) via Vieta in terms of elementary symmetric
functions of its roots: if
\(q_{ij}(x)=\lambda_{ij}\prod_{\rho\in R_{ij}}(x-\rho)\) with leading
coefficient \(\lambda_{ij}\neq0\), then for each index
\(t=0,\ldots,m-1\) the degree-\(t\) coefficient of the identity gives
\[
\sum_{\{i,j\}\in\{\{1,2\},\{2,3\},\{3,1\}\}}
\lambda_{ij}\,(-1)^{d_{ij}-t}\,e_{d_{ij}-t}(R_{ij})\;=\;0,
\]
where \(e_k(R)=0\) for \(k\notin\{0,\ldots,|R|\}\) and \(e_0\equiv1\).
In particular, for each \(t\) one obtains a **weighted vanishing sum**
of \(\mu_n\)-elements (the \(e_k(R_{ij})\) expand as sums of products of
\(k\) roots) with at most three nonzero scalar weights \(\lambda_{ij}\).

**Conclusion.** Unless the triple \(\{c_1,c_2,c_3\}\) is
**condensate-structured** — meaning the root sets \(R_{ij}\) are
compatible with an antipodal or quarter pairing on \(\mu_n\)-cosets in
the sense of the fiber census (T-A: profiles built from \(\{x,-x\}\) and
\(\{x,ix\}\) pairs; equality cases matching the maximizing lists of
§3) — at least one of the coefficient identities is a **non-forced**
relation of weight \(w\le 3(m-1)\). Here “non-forced” means not in the
Lam–Leung / trivial vanishing-sum class of the §A energy program
(equivalently: the corresponding cyclotomic norm is not a forced
\(\Gamma\)-orbit).

**Kill criterion.** If \(p\equiv1\pmod n\) has empty non-forced spectrum
at all weights \(w\le 3(m-1)\) (i.e.
\(T^{(w)}_{\mathrm{acc}}(\mu_n,p)=0\) for those \(w\)), then no
non-condensate split triple can exist in any \(\Lambda_a(r)\). Combined
with a condensate-structure classification (T-A/T-C), this kills all
split triples outside the Cond equality cases.

**Equality / census tie-in [FACT-C].** At \((n,m,g)=(16,5,1)\),
maximizing fiber and even words have elevated split-fractions
(\(\approx0.20\) vs \(\approx0.10\) random; §3 P-B), and their list-pair
differences are organized by the antipodal/quarter pair catalogue of
T-A — the condensate-structured equality case of the statement above.

#### Lean sketch (notes-only; no `Proxigap/*.lean` edits) [OPEN]

Comment-block sketch in the flavor of `EnergyIdentity.lean`
(Finset root-sets, Vieta / `esymm`, coefficient-wise sum):

```lean
/-
  T1 sketch (NOT a compiled module — do not place under Proxigap/).

  import Mathlib.Data.Finset.Basic
  import Mathlib.RingTheory.Polynomial.Basic
  import Mathlib.Data.Polynomial.Coeff

  variable {F : Type*} [Field F] [DecidableEq F]
  variable (μ : Finset F)  -- μ_n ⊂ Fˣ
  variable (m : ℕ)

  /-- Coefficient tuple of a deg < m polynomial. -/
  abbrev Codeword := Fin m → F

  /-- Difference polynomial as a function Fin m → F (coeff vector). -/
  def diff (c₁ c₂ : Codeword m) : Fin m → F := fun t => c₁ t - c₂ t

  /-- Root set of a coeff-vector q inside μ, assuming split of degree d. -/
  def rootSet (q : Fin m → F) (d : ℕ) (μ : Finset F) : Finset F :=
    μ.filter fun x =>
      -- eval (∑ q_t x^t) = 0; degree bookkeeping omitted
      True  -- placeholder: Polynomial.eval

  /-- Elementary symmetric e_k of a Finset. -/
  def esymm (k : ℕ) (R : Finset F) : F :=
    ∑ s ∈ R.powersetCard k, s.prod id

  /-- Coefficient identity from q₁₂ + q₂₃ + q₃₁ = 0 at index t. -/
  def vietaIdentity
      (λ₁₂ λ₂₃ λ₃₁ : F)
      (R₁₂ R₂₃ R₃₁ : Finset F) (t : ℕ) : Prop :=
    λ₁₂ * esymm t R₁₂ + λ₂₃ * esymm t R₂₃ + λ₃₁ * esymm t R₃₁ = 0

  /-- Condensate-structured triple: root sets arise from antipodal /
      quarter pairings on μ-cosets (T-A catalogue). -/
  def CondensateStructured
      (R₁₂ R₂₃ R₃₁ : Finset F) (μ : Finset F) : Prop :=
    True  -- placeholder: pair-type predicate

  /-- T1 claim: split triple ⇒ non-forced Vieta relation of weight
      ≤ 3(m-1), unless condensate-structured. -/
  theorem T1_split_triple_relation
      {c₁ c₂ c₃ : Codeword m}
      (hdist : c₁ ≠ c₂ ∧ c₂ ≠ c₃ ∧ c₃ ≠ c₁)
      (hsplit : True /- each diff splits over μ -/)
      (R₁₂ R₂₃ R₃₁ : Finset F) (λ₁₂ λ₂₃ λ₃₁ : F)
      (hV : ∀ t, vietaIdentity λ₁₂ λ₂₃ λ₃₁ R₁₂ R₂₃ R₃₁ t)
      (hNotCond : ¬ CondensateStructured R₁₂ R₂₃ R₃₁ μ) :
      ∃ t w : ℕ, w ≤ 3 * (m - 1) ∧
        True /- the t-identity is a non-forced weight-w relation -/ := by
    sorry
-/
```

Status: statement at submission rigor [CONJ]; Lean sketch only — no proof,
no file under `Proxigap/`. Natural mechanization path: reuse Finset /
Polynomial patterns from `EnergyIdentity.lean`.

**T2 (syndrome ceiling) [CONJ].** The number of solutions \(S\) of the
syndrome system is at most the condensate count (explicit subset-sum
combinatorics; \(3^{s/2}\)-law scale) plus a gas term controlled by the
accidental spectrum \(\{T^{(w)}_{\mathrm{acc}}(\mu_n,p)\}_{w\le M(g)}\).

**T3 (quenched ceiling — the target theorem) [CONJ].** There are explicit
\(M(\delta), G(\cdot)\) such that for **every** received word \(r\):
\[
\Lambda_a(r)\;\le\;\mathrm{Cond}(n,m,a)\;+\;
G\Bigl(\textstyle\sum_{4\le w\le M}T^{(w)}_{\mathrm{acc}}(\mu_n,p)\Bigr),
\]
with equality cases exactly the KKH/antipodal words. Johnson = the
spectrum-free degeneration; the §A program supplies
\(T^{(w)}_{\mathrm{acc}}\approx0\) for certified primes; together they
would give the prize formula \(\delta^*=1-\rho-c/\log n\) with \(c\) from
condensate entropy.

## 3. Smallest checkable predictions

P-A (**landscape**): at small \((n,m,g)\), the maximum of \(\Lambda_{m+g}(r)\)
over structured word classes (fiber words \(r=f\circ x^t\), antipodal-
symmetric words) exceeds random words by an exponential factor, and the
maximizers are condensate-structured. P-B (**mechanism**): for maximizing
words, list-pair differences are (nearly) split over \(\mu_n\) — the T1
hypothesis is *typical* at the extremes, not an idealization.
P-C (**gas sensitivity**): comparing two primes \(p\equiv1\ (n)\) — one with
non-forced weight-4 relations in \(\mu_n\) (e.g. a divisor of a weight-4
norm) and one without — the small-excess list landscape shifts only at
the gas scale, not the condensate scale.

First experiment: `verify_linkA.py` (n=16, m=3, g=1; p=97 vs p=193;
exhaustive codeword enumeration \(p^3\), sampled word classes).

### First results (2026-07-17, p=97) [FACT-C]

p=97 (accident-rich at s=16: divides 128 non-forced weight-4 norms);
annealed baseline \(E[\Lambda]\approx18.8\); 300 words/class:

| class | mean \(\Lambda\) | max \(\Lambda\) | split-frac (top word) |
|---|---:|---:|---:|
| random | 17.0 | 27 | 0.276 |
| fiber \(x^4\) | **36.9** | **56** | 0.349 |
| fiber \(x^8\) | 17.9 | 18 | 0.523 |
| even \(r(-x)=r(x)\) | **37.5** | **56** | 0.339 |
| odd \(r(-x)=-r(x)\) | 17.1 | 30 | 0.271 |

**P-A: confirmed at this scale.** The condensate word classes (\(x^4\)-fiber,
antipodal-even) double the mean list and triple the max over random; the
enhancement channels are exactly the antipodal/subgroup ones, and the
*odd*-symmetric class shows no enhancement — the mechanism is condensate
alignment, not symmetry per se. **P-B: weak signal only** at \(g=1,m=3\)
(split fractions 0.34 vs 0.27): the difference polynomials have degree
\(\le2\), so the split statistic is blunt here — a sharper P-B test needs
larger \(m\) (differences of higher degree) or conditioning on
high-co-agreement pairs.

### p=193 and the two-fluid signature at the list level [FACT-C]

p=193 (annealed \(E[\Lambda]\approx9.4\)): random 9.0/16 (mean/max),
fiber-\(x^4\) **33.3/48**, even **33.1/44**, odd 8.7/21, fiber-\(x^8\)
18.0/18. Comparing the two primes:

| level | p=97 | p=193 | behavior |
|---|---:|---:|---|
| random mean (≈ annealed) | 17.0 | 9.0 | \(\propto1/p\) — **gas** |
| condensate-class mean | 36.9 | 33.3 | nearly \(p\)-independent — **condensate** |

**The two-fluid law is visible directly at the list level:** the
structured-word list plateau is set by \(n\)-combinatorics and barely moves
with \(p\), while the random-word level scales as \(1/p\). This is the
first direct (non-energy-proxy) observation of the decomposition that T3
posits. Caveat for P-C proper: both 97 and 193 turn out to hit **exactly
one** \(\Gamma\)-orbit of non-forced weight-4 relations (128 tuples
\(=s^2/2\) each; the weight-4 census over \(p\equiv1\ (16)\):
17 hits 10 orbits, 113 two, 97/193/257/337 one each, and
**241, 353, 401, 433, 449 are accident-free**). The clean gas-sensitivity
comparison is therefore one-accident (193) vs zero-accident (241) at
matched size — completed below.

### v2 algorithm, m=5, and the P-C verdict [FACT-C, `verify_linkA2.py`]

The interpolation bijection *is* the better algorithm: enumerate
\((m{+}g)\)-subsets, interpolate on \(m\) points, check the \(g\) excess
points — cost \(C(n,a)\,\mathrm{poly}(m)\) per word, independent of \(p\)
(validated against the codeword-enumeration method at \(m=3\)). Results at
\(m=5\), \(g=1\) (\(a=6\); annealed \(=C(16,6)/p\)):

| \(p\) (w4 accidents) | random mean/max | fiber-\(x^4\) mean/max | even mean/max | split-frac fiber vs random |
|---|---:|---:|---:|---:|
| \(97\) (1 orbit) | \(75.9/96\) | \(103.4/122\) | \(114.9/142\) | \(0.219\) vs \(0.113\) |
| \(193\) (1 orbit) | \(39.8/54\) | \(85.7/\mathbf{122}\) | \(85.7/110\) | \(0.195\) vs \(0.103\) |
| \(241\) (**0 orbits**) | \(31.7/46\) | \(84.1/\mathbf{122}\) | \(81.0/100\) | \(0.210\) vs \(0.100\) |

**P-B (sharpened): confirmed.** At \(m=5\) the fully-split condition
demands \(4\) roots in \(\mu_{16}\), yet condensate-word list pairs split
at twice the random rate (\(\approx0.20\) vs \(\approx0.10\)) — the T1
mechanism (list mass rides on \(\mu_n\)-split differences) is visible.

**P-C: the weight-4 accident does *not* couple to lists at \(g=1\).**
One-accident \(193\) and zero-accident \(241\) are statistically
indistinguishable after the \(1/p\) annealed rescaling (fiber means
\(85.7\) vs \(84.1\); identical maxima). Consistent with T2/T3's gas term
entering as a perturbation, not a plateau shift — and a constraint on any
future formula: the weight-4 gas coefficient at \(g=1\), \(n=16\), \(m=5\)
is below the noise floor of \(300\)-word sampling.

**A pure condensate number.** The fiber-\(x^4\) maximum is exactly
\(\mathbf{122}\) at all three primes at \(m=5\) — a \(p\)-independent
quenched maximum, i.e. a value the condensate term \(\mathrm{Cond}(16,5,6)\)
of T3 must reproduce combinatorially. Deriving \(122\) from subset-sum /
fiber counting is the smallest concrete instance of the T3 condensate
formula [OPEN, micro-target]. (At \(m=3\) the class maxima drift with
\(p\) — \(56,48,44\) — gas fluctuation atop a smaller condensate, as
expected.)

Caveat: class means are class-conditional annealed values (fiber words
have \(4\)-fold repeated values, inflating their own baseline), so the
additive condensate/gas split of the *means* needs class-conditional
baselines before quantitative use; the \(p\)-independent *maximum* is the
robust quenched observable.

### Anatomy of 122: stratified condensate [FACT-C]

Dissecting the maximizing lists at \(p=97\) and \(p=241\) gives **identical**
decompositions:
\[
122\;=\;64+48+4+6:
\]
\(6\) fiber-type words \(c_0+c_4x^4\) (lines through \(2\) of the \(4\)
points \((v,f(v))\): \(\binom42=6\) — derived); \(4\) "diagonal" words with
\(|A|=8\), profile \((2,2,2,2)\) (two agreements in *every* fiber); \(48\)
with profile \((2,2,2,0)\); \(64\) with profile \((2,2,1,1)\). Counts
\(64/48/4\) are exact and \(p\)-independent — combinatorial derivation
[OPEN, next micro-target].

**The condensate is stratified.** The within-class list-size distribution
is *quantized*: values only in \(\{70,74,78,\dots,118,122\}\) (steps of
\(4\), floor \(70\), cap \(122\)) — discrete families toggling on/off per
word \(f\). The toggles are square-root solvability conditions:
"two agreement points inside a fiber" is a quadratic over a
\(\mu_4\)-coset, and its discriminant condition resolves according to the
\(2\)-adic depth of \(p\): at \(p=97\) (\(v_2(p-1)=5\), \(\mu_{32}\subset
\mathbb{F}_p\)) the distribution concentrates near the cap
(\(15/300\) words at \(122\); mode \(114\)), while at \(p=241\)
(\(v_2(p-1)=4\)) it concentrates near the floor (mode \(78\); \(4/300\)
at \(122\)). **T3's condensate term is therefore not a single number but a
stratified count whose stratum weights are governed by the
\(\mathbb{Z}_2\)-tower depth of \(p\)** — the same tower arithmetic as the
resonance/rigidity arc (§A.5.3), now appearing on the list side. The cap
\(122\) is the all-strata-favorable value; the floor \(70\) the
all-unfavorable.

### Derivation of cap and floor: the condensate renormalizes [FACT-C + DERIV]

Fine dissection (spectral pattern of each list member + pair type of each
\(Z_v=2\) fiber: antipodal \(\{x,-x\}\) vs quarter \(\{x,ix\}\)) resolves
the families into three sectors:

**(i) Even sector — tower descent.** Even codewords \(c=q(x^2)\)
(\(\deg q\le2\)) agreeing with \(r=f\circ x^4\) on \(\ge6\) points of
\(\mu_{16}\) are *exactly* the \(\deg<3\) polynomials agreeing with the
pulled-back word \(F=f\circ\mathrm{sq}\) on \(\ge3\) points of
\(\mu_8\) — the same problem **one tower level down**, at its trivial
threshold \(a'=m'\). Slot identity (verified exactly at both words):
\[
\sum_{q}\binom{\mathrm{agr}_8(q)}{3}=\binom83=56 ,
\]
so distinct even members \(=56-3\cdot\#\{\text{four-point coincidences}\}\),
and the \(6\) fiber lines are always among the coincidences.
Cap word: \(10\) coincidences (\(6\) forced \(+\) \(4\) "diagonal")
\(\Rightarrow26\) evens; floor word: \(6\Rightarrow38\) evens.

**(ii) Mixed family** (one antipodal + two quarter pairs, profile
\((2,2,2,0)\)): **\(32\) at both words** — \(p\)-independent at both
strata (internal spectral split varies: \(32\) full-spectrum at cap;
\(28+4\) at floor).

**(iii) Quarter family** (two \(\{x,ix\}\) pairs, profile \((2,2,1,1)\),
full spectrum): **\(64\) at \(p=97\), absent at \(p=241\)** — gated by the
tower depth \(v_2(p-1)\ge5\) (existence of \(\mu_{32}\subset\mathbb{F}_p\)),
the \(i\)-rotation analogue of the antipodal mechanism.

**Exact accounting:**
\[
\Lambda_{\mathrm{cap}}=(56-3\cdot10)+32+64=122,\qquad
\Lambda_{\mathrm{floor}}=(56-3\cdot6)+32+0=70 .
\]

**Conceptual upshot: the quenched condensate has a renormalization
structure down the \(\mathbb{Z}_2\)-tower.** The even sector of the
level-\(16\) problem *is* the level-\(8\) problem; the quarter sector is
gated by the level-\(32\) arithmetic of \(p\); antipodal pairing (the
Lam–Leung condensate of the energy program) is the first rung of the same
recursion. T3's condensate term should therefore be computed by tower
recursion, not direct counting.

### Derivation of mixed 32 and quarter 64 [DERIV]

Codeword space at \(m=5\): polynomials of degree \(<5\) (affine \(5\)-space
over \(\mathbb{F}_p\)). Fibers of \(x^4:\mu_{16}\to\mu_4\) are four
\(\mu_4\)-cosets. On a fiber, a \(Z_v=2\) agreement is either an
**antipodal** pair \(\{x,-x\}\) or a **quarter** pair \(\{x,ix\}\)
(equivalently any of the four non-antipodal edges of the coset square).
Constraining \(c\) to match \(r=f\circ x^4\) on a prescribed collection
of pairs is an affine linear system in the five coefficients
(`notes/verify_linkA_pairLA.py`).

**(ii′) Mixed = 32, for every \(f\), every \(p\equiv1\pmod{16}\).**
Profile \((2,2,2,0)\), pair types \((A,Q,Q)\). Combinatorial placements:
choose the empty fiber \(e\) (\(4\) ways); the antipodal fiber is then
forced to be the fiber of \(-v_e\) (necessary for the difference system
to reach nullspace dimension \(3\)); the remaining two fibers carry
quarter pairs. Of the \(2\cdot4\cdot4=32\) candidate \((A,Q,Q)\) edge
choices on that fiber triple, exactly \(8\) are matching-compatible
(quarter edges in the two M0/M1 perfect matchings of the coset square,
coupled to the antipodal edge). Total structural placements:
\(4\cdot8=32\). Each cuts the coefficient space to a single point (affine
rank \(5\); the three value equations are independent on the
\(3\)-dimensional difference-nullspace), and the \(32\) solutions are
distinct for generic \(f\). Hence
\[
\mathrm{Mixed}(16,5,1)=32.
\]
Rare \(f\)-dependent collisions can drop the unique count (observed once
in \(80\) trials at \(p=241\): \(25\)); the mode is \(32\) and the
structural placement count is always \(32\). [FACT-C]

**(iii′) Quarter = 64 at the cap, gated by \(v_2(p-1)\ge5\).**
Profile \((2,2,1,1)\), two quarter pairs + two singletons. At
all-strata-favorable \(f\) (the cap words with \(\Lambda=122\)) the LA
yields exactly \(64\) consistent placements, each a unique codeword; the
\(Z_v=2\) fibers are restricted to the two fiber-pairs complementary to
the antipodal pairing \(\{v,-v\}\) (namely the pairing that becomes
available when \(\mu_{32}\subset\mathbb{F}_p\)). Closed form at the cap:
\[
\mathrm{Quarter}_{\mathrm{cap}}(16,5,1)=64\qquad\text{when }v_2(p-1)\ge5.
\]
Gating [FACT-C]: at \(p=97\) (\(v_2=5\)) the quarter count over random
\(f\) has support in \(\{0,4,\ldots,64\}\) with mass at \(64\); at
\(p=241\) (\(v_2=4\)) the same LA has support in \(\{0,4,\ldots,32\}\)
— **never \(64\)**. So the quarter *family at full size* requires the
level-\(32\) tower depth; partial quarter counts \(\le32\) can still
appear at \(v_2=4\).

**Nearby \((m,g)\) predictions, then checks [DERIV + FACT-C].**
| \((m,g)\) | pattern-LA Mixed | list Mixed (via `lam_set`) | pattern-LA Quarter (cap \(f\)) |
|---|---:|---:|---:|
| \((4,1)\) | \(0\) (mode; rare \(f\): few) | \(0\) (mode) | \(0\) |
| \((5,1)\) | \(32\) | \(32\) (mode) | \(64\) |
| \((6,1)\) | \(128\) | \(O(\mathrm{gas})\) only | \(\gg64\) |

Reason: the mixed pattern specifies \(6\) agreement points; at \(g=1\) one
needs \(a=m+1\), so \(m=4\Rightarrow a=5\) (system generically
overdetermined on \(4\) coeffs \(\Rightarrow0\); rare \(f\) admit a
handful), \(m=5\Rightarrow a=6\) (exact fit \(\Rightarrow32\)),
\(m=6\Rightarrow a=7>6\) (pattern solutions exist in LA but meet the
list threshold only via an accidental 7th agreement — gas, not
condensate). Confirmed by `verify_linkA_pairLA.py` against `lam_set`.

Remaining micro-targets [OPEN]: the stratification law for intermediate
list values (quanta of \(4\) — sub-block toggling of the mixed/quarter
families); statistics of the diagonal coincidence count \(X(f)\).

### Stratification law [DERIV + CONJ]

Profile classification of every list member yields a disjoint sector
decomposition [FACT-C]
\[
\Lambda(f)=\underbrace{(56-3X(f))}_{\mathrm{Even}}+\mathrm{Mixed}(f)
+\mathrm{Quarter}(f)+\mathrm{Other}(f),
\]
where \(X(f)=\#\{\text{four-point coincidences among even codewords}\}\)
(so \(\mathrm{Even}=56-3X\) whenever the slot identity is pure;
\(X\in\{6,10\}\) for almost all fiber words — \(X=6\) forced fiber lines
only, \(X=10\) adds the \(4\) diagonals), \(\mathrm{Mixed}=32\) at mode
(T-A), and \(\mathrm{Quarter}\) is a sum of z2-channel blocks of sizes in
\(\{0,4,8,16,32\}\) on the six fiber-pairs, with the **cap channel pair**
\(\{(v,-iv),(iv,-v)\}\) (indices \((0,2)\) and \((1,3)\) in the ordered
\(\mu_4\)-labeling) able to contribute \(32+32=64\) precisely when
\(v_2(p-1)\ge5\). \(\mathrm{Other}\) collects residual profiles
\((1,1,2,2)\) with types \((A,Q)\), \((1,1,1,3)\), and
\((1,2,2,2)\) — present at \(v_2=5\), often vanishing at \(v_2=4\).
Quanta of \(4\): every sector count above is a multiple of \(4\), so
\(\Lambda\in 70+4\mathbb{Z}\) except on the rare collision class
(\(\mathrm{Mixed}<32\), \(X\notin\mathbb{Z}\)) that produces the
anomalous bin \(84\).

**Floor / cap as boundary values of the same formula.**
\[
\Lambda_{\mathrm{floor}}=38+32+0+0=70\ (X=6),\qquad
\Lambda_{\mathrm{cap}}=26+32+64+0=122\ (X=10).
\]

**[CONJ — FALSIFIED at \(p=353\)] Stratum class.** At
\((n,m,g)=(16,5,1)\) the within-class histogram of \(\Lambda\) on
fiber-\(x^4\) words was conjectured to depend on \(p\) only through
\(v_2(p-1)\). Prediction below tests this at \(p=353\)
(\(v_2=5\), accident-free) against the \(p=97\) law.

#### Prediction for \(p=353\), \(NW=300\) [CONJ — written before the run]

Copied from the \(p=97\) empirical histogram (same \(v_2=5\) class;
`verify_linkA_strat.py` seed \(7\)):

| \(\Lambda\) | 70 | 84 | 86 | 94 | 98 | 102 | 106 | 110 | 114 | 118 | 122 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pred count | 8 | 14 | 24 | 46 | 22 | 58 | 26 | 27 | 41 | 20 | 14 |

Summary predictions:
- support \(\subseteq\{70,74,\ldots,122\}\cup\{84\}\);
- mode \(102\); mean \(\approx102.2\);
- \(P(\Lambda=122)\approx14/300\approx4.7\%\) (non-negligible cap mass);
- \(P(\Lambda\le78)\approx2.7\%\) (not floor-like; contrast \(p=241\): mode \(78\), \(P(\le78)\approx58\%\)).

Pass criterion: total variation distance from the predicted multinomial
\(<\ 0.12\) at \(NW=300\), and qualitative checks (mode in
\(\{94,98,102,106,110,114\}\), cap mass \(\ge8\), floor-mass
\(P(\le78)<0.15\)). Fail: headline the contradicting bins.

#### \(p=353\) measurement [FACT-C — `verify_linkA_strat.py`]

**VERDICT: FAIL.** Observed histogram at \(NW=300\), seed \(7\):

| \(\Lambda\) | 70 | 74 | 78 | 82 | 84 | 86 | 102 | 122 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| count | 107 | 23 | 80 | 6 | 3 | 42 | 34 | 5 |

- mean \(=79.55\), mode \(=70\), \(P(122)=5/300\approx1.7\%\),
  \(P(\Lambda\le78)=0.700\);
- TV vs prediction \(=0.753\gg0.12\);
- Quarter distribution \(\{0{:}205,\ 4{:}29,\ 8{:}32,\ 16{:}29,\ 64{:}5\}\)
  — mode \(0\), like \(p=241\), **not** like \(p=97\) (mode \(16\)).

**HEADLINE contradiction.** Same \(v_2=5\) as \(p=97\), yet the
within-class law is floor-like (mode at the floor \(70\),
\(70\%\) mass at \(\le78\)). The stratum-class conjecture above is
**false** as stated: \(v_2(p-1)\ge5\) enables the cap value
\(\mathrm{Quarter}=64\) (attained on \(5/300\) words) but does **not**
determine the histogram. Retrospectively consistent with the \(m=5\)
means already on record — fiber mean \(103.4\) at \(p=97\) vs
\(85.7/84.1\) at \(p=193\) (\(v_2=6\)) / \(241\) (\(v_2=4\)) — which
already marked \(p=97\) as the outlier, not the \(v_2\ge5\) archetype.
Live [OPEN]: what arithmetic of \(p\) (beyond \(v_2\)) elevates the
quarter-channel duty cycle at \(p=97\)?

The sector formula \(\Lambda=E+M+Q+O\) itself is confirmed at \(p=353\)
(\(300/300\)); Mixed mode \(32\) confirmed (\(291/300\)).

### T-C: Cond tower recursion [DERIV + FACT-C — `verify_linkA_recursion.py`]

**Candidate formula (sector form at \((n,m,g)=(16,5,1)\)).**
\[
\mathrm{Cond}(16,5,6)
=\underbrace{(56-3X)}_{\mathrm{Even}=\mathrm{Cond}_8\text{ pullback}}
+\mathrm{Mixed}+\mathbf{1}_{v_2(p-1)\ge5}\cdot\mathrm{Quarter}_{\mathrm{cap}},
\]
with \(\mathrm{Mixed}=32\), \(\mathrm{Quarter}_{\mathrm{cap}}=64\), \(X\in\{6,10\}\)
⇒ cap \(122\) / floor \(70\). This is the **only** closed Cond presently
known; it is a sector taxonomy, not yet a recursive definition of
\(\mathrm{Cond}(n,m,a)\) for general \(n\).

#### (16,5,1) — PASS [FACT-C]

Formula recovers \(122/70\). Fiber census \(NW=120\), seed \(7\):

| \(p\) | max | min | mean |
|---:|---:|---:|---:|
| \(97\) | \(122\) | \(70\) | \(101.3\) |
| \(241\) | \(122\) | \(70\) | \(82.4\) |

(Note: \(p=241\) can still hit the numerical cap \(122\) on rare words even
when the quarter *mode* is floor-like — consistent with T-B's \(v_2\)-gate
≠ histogram law.)

#### (16,3,1) — FAIL purity / gas quantified [FACT-C]

**Prediction (written before the run):** maxima must drift with \(p\);
recursion must **not** claim a single \(p\)-independent cap. Even slot
\(C(8,2)=28\).

| \(p\) | max | mean | mode | annealed \(C(16,4)/p\) |
|---:|---:|---:|---:|---:|
| \(97\) | \(52\) | \(36.9\) | \(36\) | \(18.8\) |
| \(193\) | \(52\) | \(33.0\) | \(32\) | \(9.4\) |
| \(241\) | \(48\) | \(31.6\) | \(32\) | \(7.6\) |
| \(353\) | \(44\) | \(30.7\) | \(28\) | \(5.2\) |

Gas contamination proxy: \(\max(97)-\mathrm{mode}(353)=52-28=24\).
Annealed scale \(1/p\) tracks the means. **Kill-criterion check:** the
m=3 failure is *explained by gas at the scale of the annealed term*
(gap \(24\) vs annealed \(18.8\) at \(p=97\)); do **not** pivot away from
tower recursion — instead refuse a pure \(p\)-independent Cond at small
condensate size. Live Cond must carry an explicit gas remainder when
\(\mathrm{Cond}\lesssim\mathrm{annealed}\).

#### (32, m=5..7, g=1) — Even-slot is not Cond [FACT-C]

At \(p=97\), fiber words \(r=f\circ x^{8}\). Even-slot lower bound
\(C(16,m')\) alone **underestimates** the fiber max by \(14\)–\(48\times\):

| \(m\) | even-slot | fiber max (NW) | max/slot |
|---:|---:|---:|---:|
| \(5\) | \(560\) | \(7732\) (\(5\)) | \(13.8\) |
| \(6\) | \(1820\) | \(27484\) (\(2\)) | \(15.1\) |
| \(7\) | \(1820\) | \(87868\) (\(1\)) | \(48.3\) |

**HEADLINE.** Recursion that stops at “even sector = half-level Cond”
is incomplete at \(n=32\): Mixed/Quarter (and possibly deeper tower
strata) dominate the max. Milestone M1 (general recursive Cond + one
blind prediction) remains **[OPEN]**; the \((16,5,1)\) sector formula is
a special case, not the general law.

#### n=32 sector dissection + blind fail [FACT-C — `verify_linkA_n32_sectors.py`]

Fibers of \(x^8:\mu_{32}\to\mu_4\): four fibers of size \(8\). Even codewords
(\(c_1=c_3=0\)) vs rest.

**Discovery \(p=97\), \(NW=4\), seed \(7\) (predictions P1–P3 stated in script
before the run):**

| word | \(\Lambda\) | Even | non-even | top non-even \(Z\)-profiles |
|---:|---:|---:|---:|---|
| 0 | 7584 | 440 | 7144 | \((1,1,2,2)\), \((0,1,2,3)\) |
| 1 | 7636 | 452 | 7184 | same |
| 2 | 7488 | 464 | 7024 | same |
| 3 | 7580 | 404 | 7176 | same |

- Even \(\in[404,464]\ll C(16,3)=560\) (DistinctEven corrections); **94%** of
  \(\Lambda\) is non-even.
- Dominant non-even profiles: \((1,1,2,2)\) and \((0,1,2,3)\) — **not** the
  \(n=16\) mixed \((2,2,2,0)\) / quarter \((2,2,1,1)\) shapes (8-pt fibers).

**Blind prediction P4 (written before run):** at \(p=193\) (\(v_2=6\)),
fiber max on \(NW=3\) lies in \([7000,8500]\) (condensate-like, near \(p=97\)).

**Measurement:** \(\Lambda\in\{4568,4616,4372\}\), \(\max=4616\) —
**P4 FAIL.**

| \(p\) | fiber max | annealed \(C(32,6)/p\) | max / annealed |
|---:|---:|---:|---:|
| \(97\) | \(7636\) | \(9342\) | \(0.82\) |
| \(193\) | \(4616\) | \(4695\) | \(0.98\) |

**HEADLINE.** At \((n,m,g)=(32,5,1)\) the fiber maximum tracks the
**annealed** \(1/p\) scale, not a \(p\)-independent Cond. The \(p=97\)
elevation is the outlier (same pattern as T-B / m=3 gas). Tower recursion
cannot treat \(n=32\) fiber maxima as pure condensate; Cond must carry an
explicit gas term of size \(\asymp C(n,m+g)/p\) here. Live M1 target shifts
to: closed-form count of the dominant 8-pt-fiber profiles **plus** a gas
remainder, with blind tests at accident-free primes (e.g. \(p=241\) if
\(32\mid p-1\), or \(p=353\) if available).

#### Gas-aware Cond blind @ \(p=353\) [FACT-C — `verify_linkA_gas_cond.py`]

**Model [CONJ].** \(\Lambda_{\max}(p)\approx\mathrm{Even}(p)+\theta(p)\cdot C(32,6)/p\)
with \(\mathrm{Even}=O(C(16,3))\), \(\theta\approx1\) on clean primes,
\(\theta\approx0.82\) at the \(p=97\) outlier. Aligns bookkeeping-wise with
Jo ePrint [2026/1432](https://eprint.iacr.org/2026/1432) (MCA errors
\(\mathrm{poly}(K)/q\) just past Johnson) vs KKH [2026/782](https://eprint.iacr.org/2026/782)
(condensate ceiling near capacity — different regime).

**Prediction (before run):** \(p=353\) (\(v_2=5\), T-B accident-free archetype)
has \(\mathrm{ann}=C(32,6)/353\approx2567\), \(\max\in[0.90\,\mathrm{ann},\,1.08\,\mathrm{ann}]=[2310,2772]\),
\(\mathrm{Even}\in[380,500]\).

**Measurement \(NW=3\):** \(\Lambda\in\{2748,2792,2920\}\), \(\max=2920\),
\(\theta=1.137\), Even \(\in\{476,464,464\}\).

**VERDICT: FAIL** the tight \(\theta\le1.08\) band (mild: \(+5\%\) over the
ceiling); **PASS** the qualitative claim — \(p=353\) is gas-scale
(\(\theta\sim1.14\)), **not** a \(p=97\)-style elevation (\(\theta\sim0.82\) on a
much larger absolute max). Recalibrated clean band: \(\theta\in[0.90,1.15]\).
Even sector remains \(O(560)\) and \(\sim16\%\) of \(\Lambda\).

| \(p\) | max | annealed | \(\theta\) | class |
|---:|---:|---:|---:|---|
| \(97\) | \(7636\) | \(9342\) | \(0.82\) | elevated outlier |
| \(193\) | \(4616\) | \(4695\) | \(0.98\) | clean gas |
| \(353\) | \(2920\) | \(2567\) | \(1.14\) | clean gas (mild overshoot) |

## 4. Relation to the Lean corpus

The ≥ direction of T3's equality cases is already certified
(`KKH.lean`, `Cartography.lean`, `Protocol.lean`). `Johnson.lean` is the
spectrum-free case of T3. The natural first Lean target is T1's algebra:
the coefficient identities for split triples are Finset/Vieta
manipulations of the same flavor as `EnergyIdentity.lean`. Precise T1
statement + Lean sketch: §2 above (notes-only comment block; no
`Proxigap/*.lean` edits in this program).

## 5. What would falsify the whole frame

A word \(r\) at small parameters with \(\Lambda\) strictly above the
condensate count over a prime whose non-forced spectrum is empty at all
weights \(\le M\) — that would break T2/T3 and demote the two-fluid fiber
picture from [CONJ] to wrong. The experiment in §3 searches for exactly
this at the smallest scale.
