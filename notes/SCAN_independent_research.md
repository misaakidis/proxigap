# SCAN: Independent Literature Reconnaissance on the Code Crystal

*Sonnet Scanner report. This document is NOT vouched — it is raw literature reconnaissance against
`notes/SPEC_the_code_crystal.md`. Every claim below is either a verbatim quote with citation, or
explicitly marked as my own paraphrase/inference. Nothing here has been checked against the corpus's
own proof ledger; treat it as external input only.*

---

## CONTRADICTS-FLAG (read this first)

**No source found contradicts anything tagged `[P]` or `[M]` in the spec.** The all-or-nothing identity
(§5.3), the zero-sum count (§5.8), the spectral/window identities, and every other `[P]`/`[M]` claim I
checked are either confirmed, unaddressed in the literature, or concern a different (related) object.

However, one finding is close enough to the spec's territory that it belongs up front rather than
buried in Q6:

> **Krachun, Kazanin, Haböck (sketch) / Kambiré (write-up), "Proximity Gaps Conjecture Fails Near
> Capacity over Prime Fields," arXiv:2604.09724 (April 2026), building on eprint 2026/782** construct,
> for `Fp` prime, `n = 2^t` a power of `2` dividing `p−1`, `D = μ_n ⊆ Fp*` — **exactly the spec's smooth
> evaluation domain, restricted to prime fields** — an explicit counterexample to the BCIKS20
> correlated-agreement conjecture at distance `η = Θ(1/log n)` below capacity: a line `f + z·g` with at
> least `n^C` values of `z` individually close to the code, while the pair `[f,g]` is **not** close to
> the interleaved code (no correlated agreement).

This is **not** a contradiction of the spec's `[P]`/`[M]` claims — it concerns the *correlated
agreement / MCA* property (Prize Challenge 1), not the list-size quantity `Λ` that the spec's Q6 prize
(Challenge 2) is about, and the spec itself only lists the prize as `[OPEN]`. But it is directly on the
spec's object (smooth domain, `n` a power of `2`, prime field) and is the single most relevant external
result found. Full detail in Q6.

**UPDATE, this round (Q9 below):** spec §9a carries a follow-on claim tagged `[M-agent, to be
re-verified]` — that the Kambiré construction "collapses to triviality as `ρ→1/2`" — which I produced
myself in the prior round (Q8§3) and which the corpus explicitly flagged as needing re-checking. I
re-checked it by direct computation this round and it is **FALSE**: the formula it was derived from
(`|H^(+r)| = C(s/2,r)`, stated as an exact equality in Kambiré's paper) does not hold — verified
trivially at `r=1` and exactly, at five data points (`s=2,4,8,16,32`), at `r=s/2`, where the true value
follows `(3^(s/2)+1)/2` and is exponentially large, not `1`. This is not a contradiction of a `[P]`/`[M]`
tag (the tag was already marked provisional), but it reverses the direction of the reasoning in spec
§9a's "Consequence A" and "Consequence B," so it is flagged here as the most important correction this
round produces. Full detail, method, and the honest scope of what remains unresolved is in **Q9**.

---

## Q1 — Is the all-or-nothing character-sum identity (§5.3) known/named?

**Searched:** "character sum over dual code", "shortened dual code character sum", "syndrome character
sum", "coset weight distribution character sum", "Delsarte dual character", "orthogonality relation
dual code shortened code character sum lemma", "Fourier analysis finite fields coding theory
orthogonality of characters subgroup indicator".

**Found:** No source states the identity in the spec's exact form — sum over `y ∈ C⊥` with `y|_T = 0`
of `χ(y·f)`, equal to `|C⊥(T)|` times the indicator that some `e ∈ f+C` has support in `T`. What the
literature *does* confirm repeatedly is the generic ingredient it is built from: the standard
orthogonality-of-characters fact for a finite abelian group / `𝔽_q`-subspace, e.g. paraphrased from a
web summary of coding-theory character-sum usage: *"a fundamental result used in proofs involving dual
code properties"* stating that a sum of `χ_c(e−e′)` over a code equals `|C|` if `e−e′ ∈ C⊥` and `0`
otherwise — the same two-valued (never-oscillating) character-sum-over-a-subgroup phenomenon, just
without the coordinate-restriction to `T`. This is treated everywhere as elementary/folklore — it
underlies the standard proof of the MacWilliams identities (Delsarte's approach via the Fourier
transform on `𝔽_q^n`) — but I could not find a paper that isolates and names the *punctured/shortened*
version with the existential "some error in `f+C` supported on `T`" conclusion.

I checked Linial–Samorodnitsky, *"Linear Codes and Character Sums"* (cs.huji.ac.il preprint) by title
and search snippet only — the PDF would not render as text for me, so I could not confirm or deny a
matching lemma there; flagging as **inconclusive, not verified** rather than a negative result.

**Verdict: NOT FOUND** (exact statement with citation) / the *underlying mechanism* (character-sum
orthogonality on a subgroup is two-valued, never oscillatory) is **FOUND as folklore**, ubiquitous in
Delsarte-style MacWilliams-identity derivations, but un-named and un-cited as a standalone lemma
anywhere I could locate. Consistent with the spec's own framing that the proof is "one line."

---

## Q2 — Best known upper bounds for constant-weight codes at weight ~n/2, relative distance ~1/128

**Searched:** "constant weight codes upper bounds semidefinite Schrijver Levenshtein", "Agrell Vardy
Zeger upper bounds constant weight codes table", asymptotic MRRW/Levenshtein at high rate small
relative distance, "linear programming bound constant weight codes asymptotic small distance regime".

**Found:**
- Agrell, Vardy, Zeger, *"Upper bounds for constant-weight codes,"* IEEE Trans. Inform. Theory
  46(7):2373–2395 (Nov 2000), and the follow-up *"A table of upper bounds for binary codes,"* IEEE
  Trans. Inform. Theory 47(7):3004–3006 (2001), maintained online (codes.se/bounds, and A. E. Brouwer's
  mirror at aeb.win.tue.nl/codes/Andw.html). These tables are **finite tables**, covering lengths up to
  roughly `n ≤ 28`–`~300` depending on the source (`"A New Table of Constant Weight Codes of Length
  Greater than 28"`, Electronic J. Combinatorics). None reach anywhere near `n = 2^20`.
- Schrijver's semidefinite programming bound (via the Terwilliger algebra) and its refinements
  (Gijswijt–Schrijver–Tanaka; a "quadruple bound" adaptation to constant-weight codes) give sharper
  **finite** values, e.g. `A(22,8,10)=616`, `A(22,8,11)=672` — again small `n`.
- The general fact stated in search summaries: *"The MRRW bound is tighter than all other bounds for
  relative distance `0.273 < δ < 0.5`"* (unrestricted binary codes). Our target relative distance is
  `~1/128 ≈ 0.0078`, **well outside** MRRW's known domain of superiority. I found no source claiming an
  asymptotic improvement over the Johnson/Elias-type bound specifically in the high-rate
  (weight `≈ n/2`), very-small-relative-distance regime for constant-weight codes.
- One tangential 2026 hit, *"Sharper upper bounds for `q`-ary and constant-weight `B₂` codes"*
  (arXiv:2603.27639) — but `B₂`-codes there means Sidon-type (sumset) codes, a different constraint
  from minimum-distance constant-weight codes; not applicable.

**Verdict: NOT FOUND.** No published bound — tabulated or asymptotic — beats Johnson/MRRW-type bounds
in the spec's exact regime (`n` in the millions, weight `≈ n/2`, relative distance `≈1/128`). All
finite tables stop many orders of magnitude short of `n = 2^20`; the only applicable statements are the
asymptotic ones the spec already uses, and I found no newer asymptotic result covering this specific
tiny-relative-distance corner.

---

## Q3 — Incidence of a point with secant spans of the rational normal curve (arcs / MDS literature)

**Searched:** "secant variety rational normal curve finite field", "arcs in PG(n,q)", "normal rational
curve arcs", "MDS codes and arcs", Segre's theorem, Ball's MDS-conjecture survey work.

**Found:** A substantial, active literature on **arcs** — Ball & Lavrauw, *"Arcs in Finite Projective
Spaces,"* EMS Surveys in Mathematical Sciences 6(1–2):133–172 (2019), arXiv:1908.10772; Ball & Lavrauw,
*"Arcs and Tensors"* (web.mat.upc.edu preprint); and the classical MDS conjecture, stated (per search
summary) as *"an arc in a projective space over a finite field cannot have more points than a normal
rational curve (ignoring a couple of well-understood special cases)."* This whole body of work studies
**how many points an arc can have** (i.e., how large `n` can be relative to `q` and dimension for the
rational-normal-curve/MDS-code object to exist) — Segre's theorem, Segre's lemma of tangents, the proof
of the MDS conjecture over prime fields, etc.

I found **no source** addressing the spec's actual question: given a *fixed* `n`-point rational normal
curve, **how many of its `C(n,d)` `d`-secant spans pass through a given fixed point** of the ambient
space (equivalently, the max-over-`f` list size `Λ`). The arc/MDS-conjecture literature is about
existence/size of the point-set itself, not about the incidence structure of secant spans with an
external point. These are genuinely different questions about the same underlying object (rational
normal curve = MDS code = our `𝒞`), and the "how large can the arc be" question is the one the
literature has answered (Segre, Ball); the "how many secant spans hit one point" question is,
functionally, exactly the Reed–Solomon list-decoding question (see Q5) recast geometrically, and I
found no paper making that translation explicit or importing arc-theory tools into it.

**Verdict: FOUND RELATED** (arcs / MDS-conjecture literature is about the same curve, but a different
question — arc size, not point-incidence-with-secant-spans) — **the specific question is NOT FOUND**
anywhere in the arc/finite-geometry literature I could locate.

---

## Q4 — Is "the extremal configuration is symmetric" a known general principle?

**Searched:** "symmetrization extremal configuration averaging automorphism group", "Cohn-Elkies
symmetric", "list decoding worst-case received word structure", "Cohn Kumar universal optimality",
"symmetric extremizer combinatorial optimization group action counterexample".

**Found:**
- Cohn & Elkies (2003) linear-programming bound for sphere packing, and its sharp instances: **Cohn,
  Kumar, Miller, Radchenko, Viazovska**, *"Universal optimality of the `E₈` and Leech lattices and
  interpolation formulas,"* Annals of Mathematics 196(3), arXiv:1902.05438. Per search summary: *"The
  `E₈` root lattice and the Leech lattice are universally optimal among point configurations in
  Euclidean spaces of dimensions eight and twenty-four... they minimize energy for every potential
  function that is a completely monotonic function of squared distance."* This is a genuine theorem
  that an LP bound is *tight at* a highly symmetric configuration — but it is a **specific,
  dimension-8/24 phenomenon proved via modular forms and explicit interpolation formulas**, not an
  instance of a general "symmetrization" meta-theorem. Nothing in what I found suggests the argument
  generalizes to "the extremizer is always fixed by a large automorphism subgroup" outside these very
  special dimensions.
- A directly relevant **negative** data point: *"Submodular functions in additive combinatorics
  problems for group actions and representations"* (arXiv:2210.08845) explicitly constructs
  counterexamples showing that Kneser-type theorems — which have a symmetrization flavor — **fail** to
  extend to general group-action settings.
- No paper titled or evidently about "symmetrization extremal configuration" as a general list-decoding
  or extremal-combinatorics technique for "the max is attained at a symmetric point" turned up.

**Verdict: NOT FOUND** as a general theorem. **FOUND RELATED**: Cohn–Kumar universal optimality is a
real (and famous) instance of an LP bound being sharp at a maximally-symmetric configuration, but it is
special to dimensions 8 and 24 and proved by highly specific means (interpolation formulas from modular
forms), not by any general symmetrization argument that would transfer to the code-crystal setting. I
found no evidence either for or against the spec's own dihedral conjecture (§10) as a special case of
some larger recognized phenomenon — worth noting the spec's own `[R]` list already records a closely
related conjecture ("the extremal word has maximal torus stabiliser") as **retracted internally**
(failing at `(q, d=3)` for every characteristic but 3), which is itself a caution against assuming any
version of this principle holds unconditionally.

---

## Q5 — List size of Reed–Solomon codes beyond Johnson: what's actually known

**Searched and read (abstracts/theorem statements) for:** Ben-Sasson–Kopparty–Radhakrishnan,
Guruswami–Rudra, Shangguan–Tamo (full PDF read), Goldberg–Shangguan–Tamo, Rudra–Wootters.

### Guruswami–Rudra, "Limits to List Decoding Reed–Solomon Codes," IEEE Trans. Inform. Theory 52(8):3642–3649 (Aug 2006)
Per search summary: shows that for the *polynomial reconstruction* problem generalizing RS
list-decoding, **no algorithm** (of the Guruswami–Sudan type) can tolerate more error than the Johnson
bound — an **algorithmic**, not combinatorial, limitation at the Johnson/`1−√R` radius.

### Ben-Sasson, Kopparty, Radhakrishnan, "Subspace Polynomials and Limits to List Decoding of Reed–Solomon Codes," IEEE Trans. Inform. Theory 56(1):113–120 (2010)
Per search summary, for `F_N` with `|F_N| = N`, `δ ∈ (0,1)`, `K = Nδ`:
> "(1) Existence: there exists a received word `w_N : F_N → F_N` that agrees with a super-polynomial
> number of distinct degree-`K` polynomials on `≈ N√δ` points each; (2) Explicit: there exists a
> polynomial-time constructible received word that agrees with a super-polynomial number of distinct
> degree-`K` polynomials on `≈ 2√(log N)·K` points each."
This is a combinatorial (not just algorithmic) obstruction: **super-polynomial** list sizes exist right
around the Johnson-radius regime, for a *generic* evaluation domain (not tied to a multiplicative
subgroup).

### Shangguan & Tamo, "Combinatorial list-decoding of Reed-Solomon codes beyond the Johnson radius," STOC 2020, arXiv:1911.01502 (full text read)
Exact theorem statements (verbatim from the PDF):

> **Theorem 1.2 (Generalized Singleton bound).** If `C ⊆ Q^n` is an `(r,L)` list-decodable code, then
> `|C| ≤ L·q^(n−⌊(L+1)rn/L⌋)`. Moreover, if `C` is a linear code over `F_q` with `q > L`, then
> `|C| ≤ q^(n−⌊(L+1)rn/L⌋)`.

> **Conjecture 1.5.** For any `R, ε > 0`, there exist RS codes with rate `R` over a large enough finite
> field, that are list-decodable from radius `1−R−ε` and list size at most `(1−R−ε)/ε`.

> **Theorem 1.6 (existence).** Let `n > k`, `c = 2^(3n) k² + n²`; then all but at most `c·q^(n−1)`
> vectors of `F_q^n` define a `(2/3·(1−R), 2)` list-decodable `[n,k]`-RS code.

> **Theorem 1.9.** (analogous existence result for list size `3`, radius `3/4·(1−R)`.)

This is the critical comparison point for the spec's construction formula. Shangguan–Tamo prove (for
`L=2,3`, conjecture in general) that **for almost all (generic, randomly-evaluated) RS codes**, the
worst-case list size at radius `1−R−ε` (i.e. `ε = 1/u` in the spec's notation) is only `O(1/ε) = O(u)`
— **linear** in `u`, not exponential. Their Theorem 1.2 shows this is essentially the best any linear
code can hope for (a matching lower-bound-on-`L`/necessary-condition, `L ≳ u`).

### Goldberg, Shangguan, Tamo, "List-decoding and list-recovery of Reed-Solomon codes beyond the Johnson radius for any rate," arXiv:2105.14754
Per search summary, resolves Shangguan–Tamo's Conjecture 1.4 in a weaker form: *"with high probability,
a random Reed-Solomon code of rate `R` over an exponentially large field is list decodable from radius
`1−R−ε` with list size `L = O(1/ε)`"* — again **linear** in `1/ε`, for **random/generic** evaluation
points.

### Rudra & Wootters, "Every list-decodable code for high noise has abundant near-optimal rate puncturings," and the earlier Rudra–Wootters result establishing (via high-dimensional probability) that most RS codes beat the Johnson radius: rate `Ω(ε/(log q · log⁵(1/ε)))`, radius `1−ε`, list size `O(1/ε)` — same regime, same conclusion (small, `O(1/ε)`, list sizes for generic codes).

### Comparison to the spec's construction
The spec's construction (§6) gives `Λ^rot_u = C(u/2−1, u/4)`, **exponential** in `u` (`≈ 2^(u/2)`), at
radius `1−ρ−1/u`, for the spec's specific **roots-of-unity (smooth, multiplicative-subgroup)**
evaluation domain. Every list-decoding-beyond-Johnson result found above (Shangguan–Tamo,
Goldberg–Shangguan–Tamo, Rudra–Wootters) is about **generic/random** evaluation points and gives list
sizes only **linear** in `u` at the same distance from capacity — dramatically smaller than
`C(u/2−1,u/4)`. I found **no paper stating the spec's exact binomial formula** `C(u/2−1,u/4)` (or an
equivalent closed form) anywhere in the RS list-decoding literature.

Read together with Q6's finding (Krachun–Kazanin–Haböck/Kambiré: the multiplicative-subgroup structure
specifically breaks correlated agreement near capacity), this is a coherent — though *my own
inference, not a literature claim* — picture: **the smooth/roots-of-unity evaluation domain appears to
be exactly the kind of non-generic structure the "generic RS codes are nearly optimally list-decodable"
literature excludes**, and the spec's large (`exponential-in-u`) worst-case list size may simply be the
combinatorial list-decoding shadow of that same structural non-genericity. This is *not* a statement I
found made explicitly anywhere; flagging it as inference for the corpus to evaluate, not as a sourced
finding.

**Verdict:**
- Is the spec's `C(u/2−1,u/4)` construction in the literature? **NOT FOUND** anywhere, under any name.
- Is anything *larger* known at radius `1−ρ−1/u`? Not for RS codes specifically that I could find —
  BSKR give super-polynomial list sizes but at essentially the Johnson radius, not `u` general;
  no paper gives an explicit binomial/exponential construction at `1−ρ−1/u` for `u` general.
- Is a *smaller* (i.e. better/near-optimal) list size known to be achievable? **FOUND**, decisively:
  yes, `O(u)` (linear), by Shangguan–Tamo (conjectured, proved for `L=2,3`) and Goldberg–Shangguan–Tamo
  (proved, with high probability) — but only for **generic/random** evaluation-point RS codes, not for
  the spec's structured roots-of-unity domain. This is the most load-bearing Q5 finding: it strongly
  suggests the spec's object is far from list-decoding-optimal among RS codes in general, and that its
  bad behavior is a symmetry artifact, consistent with Q6's counterexample.

---

## Q6 — The Ethereum Foundation Proximity Prize: current public state

**Searched and fetched:** proximityprize.org, eprint.iacr.org/2026/680, arXiv:2604.09724 (full PDF read),
eprint 2026/782 (abstract), eprint 2020/654 (BCIKS20, abstract).

### The prize itself
**Ethereum Foundation, "The Proximity Prize"** (proximityprize.org), **$1,000,000** total, "to advance
the foundations of modern zkVMs." Two challenges, both verbatim from the site:

> **Challenge 1 (Grand MCA Challenge).** "We are given a Reed–Solomon code `𝒞 := RS[𝔽, ℒ, k]` defined
> over some smooth evaluation domain `ℒ ⊆ 𝔽`. The code has constant rate, and in particular the rate
> `ρ(𝒞) := k/|ℒ|` is one of `{1/2, 1/4, 1/8, 1/16}`. For a given `ε*`, say `ε* = 2^−128`, determine the
> largest `δ*_𝒞 ∈ [0,1]` such that `ε_mca(𝒞, δ*_𝒞) ≤ ε*`."

> **Challenge 2 (Grand List Decoding Challenge).** "We are given a Reed–Solomon code `𝒞` as in the grand
> MCA challenge. For a given `ε*`, say `ε* = 2^−128`, and a constant `m`, determine the largest
> `δ*_𝒞 ∈ [0,1]` such that `|Λ(𝒞^≡m, δ*_𝒞)| ≤ ε*·|𝔽|`."

This confirms the spec's evaluation domain (**"smooth evaluation domain"**, explicitly named as such on
the prize page) is exactly the object targeted by both challenges, and matches spec's Q6 framing
directly. Note the bound is `Λ ≤ ε*·|𝔽|`, relative to field size — reconciling with the spec's "budget
`2^128`" (§11) requires `|𝔽| ≈ 2^256`, matching the spec's stated `q < 2^256`.

Full problem statement is hosted at **eprint.iacr.org/2026/680**, Arnon, Boneh, Fenzi, *"Open Problems
in List Decoding and Correlated Agreement"* — I could only retrieve the abstract (*"reviews open
problems relevant to the Ethereum Foundation's Proximity Prize, focusing on list decoding bounds,
proximity gaps, correlated agreement, and mutual correlated agreement"*); the full PDF returned 403/404
to my fetch attempts, so the detailed open-problem list within it is **not verified** beyond what the
prize page itself states.

### The base result and what's known up to Johnson
**Ben-Sasson, Carmon, Ishai, Kopparty, Saraf, "Proximity Gaps for Reed-Solomon Codes,"** Cryptology
ePrint Archive 2020/654 (BCIKS20). Abstract (verbatim, partial): *"A collection of sets displays a
proximity gap with respect to some property if for every set in the collection, either (i) all members
are `δ`-close to the property in relative Hamming distance or (ii) only a tiny fraction of members are
`δ`-close to the property."* Per multiple search summaries, BCIKS20 establish proximity gaps
**provably up to the Johnson bound**, and pose (their **Conjecture 8.4**, not independently confirmed
verbatim here — full text not retrieved) that they extend "optimistically... all the way to the Shannon
capacity bound."

A follow-up, **Ben-Sasson, Carmon, Haböck, Kopparty, Saraf, "On Proximity Gaps for Reed–Solomon Codes,"
ECCC Report 169 (2025) / eprint 2025/2055** (Nov 2025), pushes this further; I could not retrieve its
full text (403 on fetch) so cannot quote its exact new results.

### The counterexample near capacity — the most important find of this scan
**Krachun (Princeton), Kazanin (Stanford), Haböck (StarkWare), personal communication, sketch; fleshed
out by Antonio Kambiré, "Proximity Gaps Conjecture Fails Near Capacity over Prime Fields,"
arXiv:2604.09724v1 [cs.IT], April 9–14 2026**, and its companion, **eprint 2026/782, "Failure of
proximity gaps close to capacity"** (abstract, per WebFetch): *"We give a simple counterexample which
shows that, for Reed–Solomon codes over multiplicative subgroups of prime fields, proximity gaps do not
hold near capacity, at least not as conjectured by Ben-Sasson, et al., in BCIKS20."*

Kambiré's paper (full text obtained and read), verbatim main theorem:

> **Theorem 1.** For every constant `C > 0` and rate `ρ ∈ (0, 1/2)`, there exist infinitely many block
> lengths `n`, dimensions `k`, such that with `δ = (1−k/n) − Ω(1/log n)`, the following hold: there
> exists a prime `p < n^A` with `p ≡ 1 (mod n)`, for some constant `A = A(ρ,C)`. Let `ω` be a primitive
> `n`-th root of unity in `F_p*`, set `D = ⟨ω⟩`, and `C = RS[F_p, D, k]`. Then there exist
> `f, g ∈ F_p^D` such that `|{z ∈ F_p : Δ(f+zg, C) ≤ δ}| ≥ n^C`, `Δ([f,g], C²) > δ`.

Key details verified by reading the construction: the block-length parameters `s = 2^α` and
`m = 2^(2^α/K − α)` are both explicitly constructed as powers of `2`, so `n = s·m` **is a power of
`2`** — i.e. this construction lives in **exactly** the spec's parameter family: `n` a power of `2`,
`ω` a primitive `n`-th root of unity, evaluation domain `D = μ_n ⊆ 𝔽_p*` for `p` **prime**. This is the
smooth domain of the spec, restricted to the prime-field case.

Caveats found in the text, both worth flagging precisely:
- The theorem is stated for **rate `ρ ∈ (0, 1/2)` (open interval)** — the spec's prize instance uses
  `ρ = 1/2` exactly; whether the construction extends to (or degenerates at) `ρ = 1/2` is **not stated**
  in what I read.
- The distance-from-capacity achieved is `η = Θ(1/log n)` — for `n = 2^20`, `1/log₂n = 1/20 = 0.05`,
  which is **larger** (i.e., *further* from capacity) than the spec's prize instance `Δ = 1/256 ≈
  0.0039`. The paper does not claim its counterexample reaches `Δ = 1/256`; it is `NOT FOUND` whether
  the same technique reaches that much closer to capacity. **This is not evidence either way about the
  spec's specific prize instance** — it only establishes failure of the correlated-agreement conjecture
  at a *coarser* distance-to-capacity than the prize's own target.
- The construction proves failure of **correlated agreement / MCA** (Challenge 1's object), not
  directly of the **list-size bound** `Λ` (Challenge 2's object, which is what the spec's Q6/§10 prize
  is about). A large `z`-set with each `f+zg` individually close to the code does not, by itself, imply
  a large `Λ(𝒞,δ,f')` for any single `f'` — that would require many of the `n^C` values of `z` to share
  a common nearby codeword, which the paper does not claim.

**Verdict: FOUND — highly relevant, not a direct contradiction.** This is real, recent (2026), reviewed
public work directly on the spec's evaluation-domain family (smooth, `n` a power of `2`, prime field),
showing the *companion* conjecture (correlated agreement / MCA, up to capacity) is **false** in that
setting at distance `Θ(1/log n)` from capacity. It does not resolve, prove, or disprove the spec's
Challenge-2/`Λ`-based prize statement, and does not reach the spec's specific `Δ=1/256` instance. It is
the single strongest piece of external evidence found in this whole scan that the "smooth,
prime-field, roots-of-unity" object is unusually badly behaved near capacity compared to generic RS
codes — consistent with, and independent confirmation of, the spirit of the whole proxigap program.

---

## Q7 — Two OEIS cross-checks

### (a) Zero-sum `m`-subsets of `μ_{2^s}`: spec claims `C(2^(s−1), m/2)` for `m` even, `0` odd

Fetched **OEIS A103306** directly (JSON API + b-file, `oeis.org/A103306`, `b103306.txt`, "Rows n=0..43
of triangle, flattened," Wouter Meeussen & T. D. Noe). Definition (verbatim): *"T(n,k) = number of
k-subsets of the n-th roots of 1 that add to zero (0 ≤ k ≤ n)."*

Extracted rows and compared to the spec's closed form `C(2^(s−1), m/2)`:

| `n=2^s` | OEIS A103306 row (`k=0..n`) | spec's `C(2^(s−1),m/2)` (even `m` only) | match |
|---|---|---|---|
| `n=8` (`s=3`) | `1,0,4,0,6,0,4,0,1` | `C(4,0..4)=1,4,6,4,1` | **exact** |
| `n=16` (`s=4`) | `1,0,8,0,28,0,56,0,70,0,56,0,28,0,8,0,1` | `C(8,0..8)=1,8,28,56,70,56,28,8,1` | **exact** |
| `n=32` (`s=5`) | `1,0,16,0,120,0,560,0,1820,0,4368,0,8008,0,11440,0,12870,0,11440,0,8008,0,4368,0,1820,0,560,0,120,0,16,0,1` | `C(16,0..16)` — same sequence | **exact** |

Odd-index entries are all `0` in every row, matching the spec exactly. (OEIS also records the identity
`T(n,k) = C(n,k) mod n`, a congruence, as a comment — a different, incidental fact about the same
triangle, not used above.)

**Verdict: FOUND EXACTLY.** Spec §5.8's formula matches OEIS A103306 term-for-term at `n=8,16,32`. The
"cross-check outstanding" note in the spec can be closed as confirmed.

### (b) Is `2, 6, 70, 12870` (the dihedral construction `2·C(u/4−1,u/8)` at `u=8,16,32,64`) in OEIS?

Confirmed by hand: `2·C(1,1)=2`, `2·C(3,2)=6`, `2·C(7,4)=70`, `2·C(15,8)=12870` — matches spec.

OEIS search for `2,6,70,12870` (via API) returns exactly one match:

> **A037293**: `a(n) = Sum_{i=0..2^(n−1)} C(2^(n−1), i)²`. Data: `1, 2, 6, 70, 12870, 601080390, ...`
> (offset 0). Formula (verbatim, per contributor Martin Renner): *"a(n) = A000984(2^(n−1)) =
> binomial(2^n, 2^(n−1)) ... for n > 0."* Comment (Aniruddha Biswas, 2024): *"For n ≥ 1, a(n) is the
> number of n-variable balanced Boolean functions."*

By Vandermonde's identity, `Σᵢ C(m,i)² = C(2m,m)`, so `A037293(n) = C(2^n, 2^(n−1))`, the central
binomial coefficient at `2^n`. Checked: `C(2,1)=2, C(4,2)=6, C(8,4)=70, C(16,8)=12870` — this **is**
literally `2, 6, 70, 12870` at `n=1,2,3,4`.

Algebraically, this is not a coincidence: `2·C(u/4−1, u/8) = C(u/4, u/8)` is exactly the standard
"central binomial doubling" identity `C(2m,m) = 2·C(2m−1,m−1)` with `m = u/8`. OEIS also lists
**A069954**: `a(n) = C(2^(n+1)−1, 2^n)/2 = C(2^(n+1)−1, 2^n−1)`, with the explicit cross-reference
*"a(n) = A037293(n+1)/2"* — i.e. A069954 **is** the half-sequence `C(u/4−1,u/8)` itself
(`1, 3, 35, 6435, ...`), one level closer to the spec's raw formula than A037293.

**Verdict: FOUND EXACTLY**, but with a mildly deflationary reading: the dihedral construction count is,
term for term, simply the central binomial coefficient `C(2^n, 2^(n−1))` (OEIS A037293), equivalently
twice OEIS A069954. It is a well-known integer sequence — not something combinatorially new to the
code-crystal object — its appearance here is a restatement of a standard binomial-coefficient identity,
not evidence of a novel structure.

---

## Q8 — Follow-up: reading arXiv:2604.09724 (Kambiré) properly, in full

*Requested by the coordinator after adjudication in `notes/ORCH_the_companion_conjecture_falls.md`
(commit c632f9c). This section supersedes the Q6 summary of this paper with the full text, now
obtained cleanly via the arXiv HTML/LaTeXML rendering (`arxiv.org/html/2604.09724v1`), which resolved
correctly where the earlier `pdftotext` extraction was garbled on the math. The eprint 2026/782 PDF
remained inaccessible (HTTP 403 on both WebFetch and direct `curl`, including with a browser
user-agent — Cloudflare challenge page returned instead of content); only its abstract (already
quoted in Q6) could be retrieved. The `eprint.iacr.org/2026/532.pdf` ("S-two whitepaper," see item 4
below) was likewise 403-blocked in full; only its abstract came through.*

**VERDICT UP FRONT, plainly, as requested:**

- **(1a) YES, confirmed exactly as predicted.** The near-codeword agreement sets *are* unions of cosets
  of a `μ_m ≤ μ_n` subgroup, `m` a power of `2` — the construction is built directly on the 2-power
  subgroup tower.
- **(2) Exponential, not polynomial — the qualitative shape of the coordinator's prediction is
  CONFIRMED** (their exact count is a binomial coefficient, `a = C(s/2, r)`), but the **specific
  formula does not match** `(1/2)C(u/2,u/4)`: it is a two-parameter family `C(u, 2ρu+2)` (`u = 1/η`,
  `ρ` the code's rate, free in `(0,1/2)`), not fixed by `u` alone. See the full derivation below,
  including a discrepancy in the paper's own text I could not resolve and am flagging rather than
  silently accepting.
- **(3) Rate is NOT fixed at `1/2`.** More importantly: I computed that the construction's yield
  **degenerates to triviality exactly as `ρ → 1/2`** — the spec's own target rate. This is a
  substantive finding, not just an open-interval technicality; numbers below.
- **(4) The paper does NOT cite or discuss eprint 2026/680** (the Grand-Challenge problem list) at all.
  It does, however, cite a *different* paper — the "S-two whitepaper," eprint 2026/532 — as using this
  result to formalize a list/curve-decodability conjecture, which I could only partially chase down
  (abstract only; full appendix inaccessible).
- **(5) Priority:** the *idea* is attributed to Krachun & Kazanin, "personal communications, 2026"
  (undated beyond the year). Kambiré's arXiv write-up (`arXiv:2604.09724v1`, submitted **9 Apr 2026**)
  is the earlier of the two *public* documents. The original authors' own formal report — with a third
  co-author, Haböck, added — appeared **later**, as eprint 2026/782 (submitted 20 Apr 2026, revised 24
  Apr 2026).

### 1. The construction, in full, verbatim

From the theorem statement (`arxiv.org/html/2604.09724v1`, Section 2):

> **Theorem 1.** For every constant `C>0` and rate `ρ∈(0,1/2)`, there exist infinitely many block
> lengths `n`, dimensions `k`, such that with `δ=(1−k/n)−Ω(1/log n)`, the following hold: There exists
> a prime `p<n^A` with `p≡1 (mod n)`, for some constant `A=A(ρ,C)`. Let `ω` be a primitive `n`-th root
> of unity in `F_p^×`, set `D=⟨ω⟩`, and `C=RS[F_p,D,k]`. Then there exist `f,g∈F_p^D` such that
> `|{z∈F_p : Δ(f+zg, C)≤δ}|≥n^C`, `Δ([f,g],C²)>δ`.

Parameter construction (verbatim, Section 2, "Setting parameters"):
> `ρ := u/2^v ∈ (0,1/2)` for `u,v ∈ Z≥0` with `u < 2^(v−1)`, chosen to be the rate of the code.
> `s := 2^α` for `α` large enough (with divisibility conditions ensuring `K | 2^α`).
> `r := ρs+2 = u·2^(α−v)+2`.
> `m := 2^(2^α/K−α)`, also a power of `2`.
> `n := sm`, `k := (r−2)m`.
> `δ := 1−r/s`, giving `η := (1−ρ)−δ = 2/s ∈ Ω(1/log n)`.

**Both `s` and `m` are explicitly constructed as powers of `2`, hence `n = sm` is a power of `2`.**

The counterexample line itself, verbatim:
> "Let `ξ` be a primitive `s`-th root of unity in `F_p^×` and denote `H := ⟨ξ⟩ ⊂ D`. We define the set
> of the different sums that we can get by adding exactly `r` elements from `H` as follows:
> `H^(+r) = {Σᵢ₌₁ʳ eᵢ | e₁,…,eᵣ ∈ H are distinct}`. Now, for `f := X^(rm)` and `g = X^((r−1)m)`, consider
> the following line in `F_p^D`: `L := {f+λ·g | λ∈F_p} ⊂ F_p^D`."

**(1a) — the subgroup-tower confirmation, verbatim, with the key identification spelled out.** The
paper defines, for each `λ = ξ₁+⋯+ξᵣ ∈ H^(+r)`:
> "the number of cosets of `H` in `D` is `|D|/|H| = n/s = m`. Then, we can pick `r` of these cosets:
> for `j=1,…,r`, `Hⱼ := {a∈D | a^m = ξⱼ}`."

`Hⱼ = {a ∈ D : a^m = ξⱼ}` is *exactly* a coset of `ker(x ↦ x^m) = μ_m ≤ D = μ_n` — the `m`-power map on
the cyclic group `D` of order `n = sm` has kernel of order `gcd(n,m) = m` (since `m | n`), and `Hⱼ` is
the fiber over `ξⱼ`, i.e. one coset of that kernel. Since `m` is constructed as a power of `2`
throughout, **this is precisely the spec's `μ_h ≤ μ_n` fold-subgroup structure (§3 of the spec)**: the
agreement set `H₁∪⋯∪Hᵣ` on which `f+λg` matches a low-degree polynomial is a union of `r` cosets of the
2-power subgroup `μ_m`. The rest of the construction (verbatim): `f+λg = X^(rm)−λX^((r−1)m)+R(X)` where
`R(X) = ∏ⱼ(X^m−ξⱼ) − (X^(rm)−λX^((r−1)m))` has degree `≤ (r−2)m = k`, vanishing exactly on
`H₁∪⋯∪Hᵣ`, a set of size `rm = (1−δ)n` — giving `Δ(f+λg, C) ≤ δ`. The non-correlated-agreement half
follows because `X^((r−1)m)` alone would need to agree with a degree-`≤k` polynomial on any
`(1−δ)n`-size subset for correlated agreement to hold, which is impossible by a degree/root-count
argument (`|D′| ≤ k = (r−2)m < rm = |D′|` required, contradiction).

**(1b/1c) — the exact count formula, verbatim, and a flagged discrepancy.** After a Linnik's-theorem
argument to find a "good" prime `p` (one avoiding sum-collisions among `r`-subsets of `H`), the paper
states:

> "for which we have a number of different sums given by: `a := |H^(+r)| = C(s/2, r) ≥ (s/(2r))^r`.
> Rewriting `r = ρs+2`, we get: `a ≥ (s/(2(ρs+2)))^r = (1/(2(ρ+2/s)))^r ≈ (1/(2ρ))^(ρs+2) =
> (1/(2ρ))^(ρK log n + 2) = n^(ρK log(1/(2ρ))) · (1/(2ρ))^2`. Since `K > C/(ρ log(1/(2ρ)))` and
> `1/(2ρ) > 1` as defined above, we get `a > n^C` as needed. ∎"

So the paper's own claimed **exact** value (not just the lower bound used for the asymptotic estimate)
is `a = C(s/2, r)` — a genuine binomial coefficient, confirming the coordinator's qualitative prediction
that the count is central-binomial-*shaped* (exponential, not polynomial, in the relevant parameter).

**Flagging a discrepancy I could not resolve, exactly as instructed rather than guessing:** in the
immediately preceding paragraph of the same proof, the collision-counting step bounds the number of
"bad" `(prime, r-tuple-pair)` triples as `B·C(s,r)² ≤ log₄(s)(2^s)² ≪ T`, where `C(s,r)` (not
`C(s/2,r)`) is explicitly used as the count of `r`-element subsets of the full `s`-element set `H`
(`R₁, R₂` range over "all pairs of `r`-tuples" from `H`). The next line then asserts the exact value of
`a = |H^(+r)|` as `C(s/2,r)`, with no intervening derivation of why the count of *distinct sums* should
be `C(s/2,r)` rather than (a subset of) `C(s,r)`. I read the full surrounding text twice and could not
locate a stated reason for the `s → s/2` change (e.g. a conjugate-pair symmetry `ξʲ ↔ ξ^(s−j)` that
would halve the subset count is plausible but is not spelled out in the visible proof). **I am
reporting this exactly as found, not resolving it** — it may be entirely correct via an omitted
argument, or it may be a slip; either way it is worth independent verification before anyone treats
`a = C(s/2,r)` as load-bearing.

### 2. Coordinator's prediction — checked directly

Substituting the paper's own variables: `u := 1/η = s/2` (since `η = 2/s`), so `s = 2u`. The exact
count becomes `a = C(s/2, r) = C(u, r)` with `r = ρs+2 = 2ρu+2`. This is **not** `(1/2)C(u/2,u/4)` for
any fixed relationship — it is a **family indexed by the free rate parameter `ρ`**, giving `C(u, 2ρu)`
up to the `+2`. There is no single `ρ` at which this literally reduces to the spec's
`(1/2)C(u/2,u/4)` or `C(u/4,u/8)` forms; the two constructions are built from genuinely different
combinatorial templates (the spec's dihedral/rotation constructions come from a fixed-rate palindromic
symmetry; Kambiré's comes from an `r`-out-of-`H` sumset collision-avoidance argument with `r` tied to
`ρ`, not to a fixed fraction of `u`). **Verdict on the prediction: the qualitative half (exponential,
central-binomial-shaped, not polynomial) is CONFIRMED; the specific closed form is REFUTED** — it is a
different binomial family, not `(1/2)C(u/2,u/4)`.

### 3. The rate — and why `ρ=1/2` specifically is not reached

`ρ ∈ (0, 1/2)` is required throughout (open interval; also required for `1/(2ρ) > 1`, used explicitly
in the final bound). I computed the actual behavior of the exact formula `a = C(s/2, r)` as `ρ → 1/2`
at fixed `s`: since `r = ρs+2 → s/2` as `ρ → 1/2`, the binomial coefficient `C(s/2, r) → C(s/2, s/2) =
1` — **the counterexample's yield collapses to triviality exactly at the spec's own target rate.**
Numerically (`s=1024`, computed directly, not from the paper):

| `ρ` | `r = round(ρs)+2` | `C(s/2, r)` |
|---|---|---|
| 0.10 | 104 | `2^368.3` |
| 0.20 | 207 | `2^493.6` |
| 0.30 | 309 | `2^491.3` |
| 0.40 | 412 | `2^360.3` |
| 0.45 | 463 | `2^229.0` |
| 0.49 | 504 | `2^56.6` |
| → 0.50 | → 512 | `→ 1` |

**This is a substantive, quantitative finding, not a technicality**: this specific counterexample
technique is strongest at low rates and provably vanishes at `ρ=1/2`. It does **not** threaten the
spec's `ρ=1/2` prize instance by direct substitution — a genuinely different construction (or the same
template with a fundamentally different sumset) would be needed to say anything about `ρ=1/2` via this
method.

### 4. What the paper says about the list-decoding challenge / eprint 2026/680

**eprint 2026/680 (Arnon–Boneh–Fenzi, the Grand-Challenge problem list) is neither cited nor mentioned
anywhere in this paper.** The reference list has exactly four entries: `[1]` BCIKS "On Proximity Gaps
for Reed–Solomon Codes," ECCC Report 169 (2025); `[2]` BCIKS20, eprint 2020/654; `[3]` Carmon,
Goldberg, Haböck, Lerer, Lesokhin, Papini, Samocha, "S-two whitepaper," eprint 2026/532 (2026); `[4]`
Krachun & Kazanin, "Failure of the proximity gap conjecture for Reed-Solomon code close to the capacity
regime," personal communications (2026) — this is the informal sketch this paper formalizes.

The one connection to list-decoding *is* stated, verbatim (Introduction):
> "In concurrent work, Appendix A.5 of [3] used this result to formalize a conjecture on list- and
> curve-decodability properties of Reed-Solomon codes over prime fields, up to the information-theoretic
> limit."

I attempted to retrieve Appendix A.5 of `[3]` (eprint 2026/532, the "S-two whitepaper") directly —
**both WebFetch and direct `curl` (including with a browser user-agent) returned HTTP 403** (a
Cloudflare "Just a moment..." challenge page, not the PDF) for `eprint.iacr.org/2026/532.pdf`; the
abstract page did render partially via WebFetch and yields one more sentence, quoted as reported to me
(not independently re-verified against the source HTML): the paper *"discusses two plausible
conjectures on the list-decodability and line-decodability of Reed-Solomon codes."* **I could not
retrieve the actual conjecture statement, its relation to `Λ(C,δ,f)`, or any numeric parameters from
Appendix A.5 — this is explicitly NOT FOUND / inaccessible**, not confirmed. This is a live lead the
corpus may want to chase again later if `eprint.iacr.org` access improves.

### 5. Priority and attribution

- **Original idea:** Dmitry Krachun (Princeton) and Stepan Kazanin (Stanford), cited by Kambiré as
  "personal communications, 2026" — no arXiv/eprint number given for this original sketch inside
  Kambiré's own reference list; it appears to have circulated informally before either write-up.
- **First public write-up:** Antonio Kambiré, `arXiv:2604.09724v1 [cs.IT]`, submitted **9 Apr 2026**
  (in-document date "April 1st 2026"), the paper this section analyzes. Explicitly self-described
  (Abstract): *"In this report we flesh out a sketch by Krachun and Kazanin to prove that for a certain
  family of Reed–Solomon codes, proximity gaps fail..."*
- **The original authors' own formal write-up, with a third co-author added:** Krachun, Kazanin,
  **Haböck** (StarkWare), eprint 2026/782, "Failure of proximity gaps close to capacity," submitted
  **20 Apr 2026**, revised **24 Apr 2026** — i.e. **eleven days after** Kambiré's arXiv posting. Its
  abstract (already quoted in Q6 above) credits "a simple counterexample" without further attribution
  language visible to me (full text still 403-blocked).
- No source found (in either paper's visible text) attributes the underlying idea to anyone earlier
  than Krachun and Kazanin.

---

## Q9 — Independent verification of Kambiré's formula `|H^(+r)| = C(s/2,r)`: FALSE, with a corrected exact value

*Self-directed follow-up, open round, no question posed by the coordinator. This resolves the
`[M-agent, to be re-verified]` tag spec §9a placed on my own Q8 finding, and it changes the direction
of both "Consequence A" and "Consequence B" of that section — this is the headline of this round's
report, placed first as instructed since it revises reasoning built on a claim I had not
independently checked.*

**VERDICT UP FRONT: the paper's exact formula is FALSE, verified by direct computation, not by
literature — this is a measurement, not a citation.** The true quantity does not collapse toward
`ρ=1/2` as I previously inferred; if anything, it grows fastest right at `ρ→1/2`. Both directional
claims in spec §9a built on the erroneous formula should be treated as unsupported pending a redone
proof.

### What was checked and how

Kambiré's paper (`arXiv:2604.09724`, analyzed fully in Q8) defines, for `H = μ_s ⊂ D`, `s = 2^α`:
`H^(+r) = {Σᵢ₌₁ʳ eᵢ : e₁,…,eᵣ ∈ H distinct}`, and states as an exact equality (quoted in full in Q8):
`a := |H^(+r)| = C(s/2, r) ≥ (s/(2r))^r`.

This is a purely combinatorial-algebraic quantity — the number of distinct values taken by the sum of
`r` distinct `s`-th roots of unity — independent of any prime `p`; it can be computed directly by
brute force for small `s` and checked against the claimed closed form.

**Method:** exact enumeration in `Python`/`cmath` for `s = 2, 4, 8, 16` (full `2^s`-scale enumeration
of all `C(s,r)` subsets, complex sums deduplicated by rounding to `1e-6`/`1e-7` precision — feasible
directly for `s ≤ 16`, since `C(16,8) = 12870`). For `s = 32` at `r = 16` (the case that would require
enumerating `C(32,16) = 601,080,390` subsets directly, infeasible), I instead used the **exact** coset
decomposition `μ_32 = μ_16 ⊔ ζ·μ_16` (`ζ` a primitive `32`nd root generating `μ_32/μ_16`): precomputed
the exact deduplicated sum-sets `S_a` (`a = 0..16`) for `μ_16` directly (from the exhaustive `s=16`
run), then formed `⋃ₐ (S_a + ζ·S_{16−a})` and deduplicated the ~`6.8×10⁷`-pair union. This is still an
**exact** computation (not sampling) — it reduces the search space by exploiting the group structure,
not by approximation. Full script output preserved.

### The two clean discrepancies

**(1) Trivial, no computation needed beyond arithmetic:** at `r = 1`, `|H^(+1)| = s` by definition (a
single element of an `s`-element set is trivially "distinct" from nothing; all `s` roots give `s`
distinct one-term sums). The paper's formula gives `C(s/2, 1) = s/2` — **exactly half the true value**,
for every `s`. This alone falsifies the claimed equality; it requires no asymptotics, no floating
point, no tolerance issues.

**(2) At `r = s/2` (the case relevant to `ρ → 1/2`, since `r = ρs+2 → s/2` as `ρ → 1/2`), computed
exactly:**

| `s` | `r = s/2` | computed `\|H^(+r)\|` (exact) | paper's `C(s/2,r)` | `(3^(s/2)+1)/2` |
|---|---|---|---|---|
| 2 | 1 | **2** | `C(1,1) = 1` | `(3¹+1)/2 = 2` |
| 4 | 2 | **5** | `C(2,2) = 1` | `(3²+1)/2 = 5` |
| 8 | 4 | **41** | `C(4,4) = 1` | `(3⁴+1)/2 = 41` |
| 16 | 8 | **3281** | `C(8,8) = 1` | `(3⁸+1)/2 = 3281` |
| 32 | 16 | **21523361** | `C(16,16) = 1` | `(3¹⁶+1)/2 = 21523361` |

The paper's formula is off by many orders of magnitude at every point (`C(s/2,s/2) = 1` always, since
the two arguments coincide — a formula that necessarily degenerates to `1` at `r=s/2` for *any* `s`,
which by itself should have been a red flag).

### The corrected closed form — a genuine, but MY OWN, computational finding

The exact computed sequence `2, 5, 41, 3281, 21523361` (at `s=2,4,8,16,32`) matches, term for term, **5
out of 5 points**, the closed form `(3^(s/2)+1)/2`. I checked this against **OEIS A059917**:
`a(n) = (3^(2^n)+1)/2`, data `2, 5, 41, 3281, 21523361, 926510094425921, ...` (offset 0), with the
documented recursion (Vladeta Jovovic / Daniel Forgues, verbatim): *"a(0) = 2; a(n) = ((2·a(n−1) −
1)² + 1)/2, n ≥ 1."* I verified this recursion reproduces all `5` computed values exactly from `a(0)=2`
(`5, 41, 3281, 21523361` each check out to the last digit).

**This connection between roots-of-unity subset sums and generalized-Fermat-number ratios does NOT
appear anywhere in OEIS A059917's own definition, comments, or cross-references** — its stated meaning
is about ratios of products of generalized Fermat numbers `3^(2ⁿ)+1` (A059919) and a continued-fraction
recursion, with no mention of roots of unity or subset sums anywhere in the entry. I also searched the
web directly for any paper connecting `3^(2^n)` / generalized Fermat numbers to subset sums of roots of
unity and **found nothing** (search terms: `"3^(2^n)" OR "generalized Fermat" subset sums roots of
unity distinct values count`; `number of distinct subset sums of nth roots of unity combinatorics`). I
also searched OEIS directly for the full triangle rows (`1,8,25,40,41` and `113,464,1233,2256,3025,
3280,3281`) and got **zero matches** — the "number of distinct `r`-subset sums of the `s`-th roots of
unity" triangle does not appear to be a named OEIS sequence at all, only its `r=s/2` diagonal happens
to coincide numerically with a sequence about something else entirely.

**I am reporting this as my own verified computation matched against OEIS by numeric search, NOT as an
externally sourced identity.** The match at 5 independent, exactly-computed points, combined with an
independently-documented recursion that reproduces all of them, is very strong evidence the closed form
is correct and not a coincidence — but I have not proved it, and no source I could find states it. This
should be labeled a **measurement**, exactly as the corpus labels its own `[M]` claims, not a `[S]`
sourced fact.

### What this changes

- **My own Q8 §3 claim — "the construction's yield collapses to triviality exactly as `ρ→1/2`" — is
  REFUTED by this computation.** That claim was derived by taking the paper's `C(s/2,r)` formula at
  face value and observing `C(s/2, s/2)=1`. The corrected exact value at `r=s/2` is `(3^(s/2)+1)/2`,
  which is **exponentially large** (`≈ 2^{0.7925·s}`, since `log₂3 ≈ 1.585`), not `1`. Spec §9a's
  "Consequence A: the `ρ=1/2` prize instance is safe from that technique" was built directly on my
  refuted claim and should no longer be treated as supported.
- **The direction of Consequence B also looks backwards under the corrected numbers.** The full
  computed row at `s=16` (`r=0..16`): `1, 16, 113, 464, 1233, 2256, 3025, 3280, 3281, 3280, 3025, 2256,
  1233, 464, 113, 16, 1` is **monotonically increasing from `r=0` to the center `r=s/2`, then
  symmetric** (the symmetry is exact: sum of all `s` roots is `0`, so an `r`-subset's sum is the
  negative of its complement's sum, giving a bijection between the `r` and `s−r` distinct-sum sets).
  Spec §9a worried the family "strengthens as `ρ` falls," putting `ρ=1/4,1/8,1/16` at greater risk than
  `ρ=1/2`. **The corrected, exactly-computed data shows the opposite trend**: the raw count of distinct
  sums *grows* toward the center `r=s/2` (i.e. toward `ρ=1/2`), not away from it.
- **Neither of these observations is a proof that the `ρ=1/2` prize IS threatened.** The paper's actual
  theorem needs more than a large `|H^(+r)|` — it needs the number-theoretic "good prime" argument
  (quantitative Linnik + a resultant-based collision bound, both keyed to the *claimed* `C(s/2,r)`
  scale) to go through, and a larger true combinatorial universe of sums plausibly makes the
  collision-avoidance step **harder**, not easier, since there are more pairs to keep separated modulo
  `p`. Redoing that part of the argument with the corrected count is a proving task, squarely outside
  this scan's scope. **What I can respinsibly assert is only: the specific reasoning chain in spec §9a
  that concluded "`ρ=1/2` is safe, smaller `ρ` is at risk" rested on an arithmetic claim I have now
  shown is false, in the specific and directionally opposite way described above.** The correct
  qualitative statement is: it is now unclear from this scan alone whether either rate regime is more
  or less at risk; the honest state is **open, pending a redone proof**, not "safe" or "at risk" in
  either direction.
- **The general-`r` (i.e. general-`ρ`) closed form remains unknown.** I have an exact, high-confidence
  closed form only at the single point `r=s/2`. The paper needs the count at general `r=ρs+2` for
  arbitrary `ρ∈(0,1/2)`; I did not find (and did not attempt to derive) a general closed form for
  `|H^(+r)|` at `r≠s/2`. The `s=16` row above is the only general-`r` data point set computed exactly;
  I did not find it, or anything resembling it, in OEIS or elsewhere.

**Verdict: FOUND (by direct computation, not literature) — an exact refutation of a formula stated as
an equality in a recently-posted (2026) paper the corpus is actively tracking, with a corrected closed
form at the one point (`r=s/2`) checked, itself unattested in the literature. This directly reverses
the polarity of `[M-agent, to be re-verified]` reasoning in spec §9a and should replace it.**

---

## Summary table

| Q | Verdict |
|---|---|
| Q1 | Exact statement: NOT FOUND. Underlying mechanism (character orthogonality on subgroup, two-valued): FOUND as folklore, unnamed. |
| Q2 | NOT FOUND — no bound (tabulated or asymptotic) beats Johnson/MRRW in the spec's regime; tables don't reach anywhere near this `n`. |
| Q3 | FOUND RELATED (arcs/MDS-conjecture literature, same object) but the specific incidence-with-secant-spans question is NOT FOUND. |
| Q4 | NOT FOUND as a general theorem. FOUND RELATED: Cohn–Kumar universal optimality (dims 8,24 only, not general); also found an explicit failure of a symmetrization-flavored theorem (Kneser) under group actions. |
| Q5 | Spec's exact construction formula: NOT FOUND in literature. Smaller (linear-in-`u`) list sizes: FOUND, proven/conjectured for generic RS codes (Shangguan–Tamo, Goldberg–Shangguan–Tamo, Rudra–Wootters) — strongly suggesting the spec's exponential list size is a non-genericity artifact of the smooth domain. |
| Q6 | FOUND — real, current ($1M) Ethereum Foundation prize, precisely matching spec's object ("smooth evaluation domain," `ρ∈{1/2,1/4,1/8,1/16}`, `ε*=2^-128`). Directly relevant and recent (2026) counterexample to the *companion* correlated-agreement conjecture on exactly this domain family (prime field case) — does not resolve the spec's own `Λ`-based prize question. |
| Q7(a) | FOUND EXACTLY — spec's zero-sum formula matches OEIS A103306 term-for-term at `n=8,16,32`. |
| Q7(b) | FOUND EXACTLY — `2,6,70,12870` is OEIS A037293 (central binomial coefficients `C(2^n,2^(n-1))`), equivalently `2×`A069954; a standard identity, not novel. |
| Q8(1a) | CONFIRMED — agreement sets are unions of cosets of a 2-power subgroup `μ_m ≤ μ_n`, verified from the construction's own definitions. |
| Q8(2) | Coordinator's prediction PARTIALLY CONFIRMED: exact count is a binomial coefficient (exponential, central-binomial-shaped) as predicted, but the specific formula `C(s/2,r)=C(u,2ρu+2)` is a different two-parameter family, not `(1/2)C(u/2,u/4)`. A possible internal discrepancy in the source paper (`C(s,r)` vs `C(s/2,r)`) is flagged, unresolved. |
| Q8(3) | **SUPERSEDED BY Q9.** Rate `ρ∈(0,1/2)` open interval; I computed (from the paper's own stated formula) that the yield `→ 1` as `ρ→1/2` — Q9 shows that formula is false and the true value does not collapse. |
| Q8(4) | eprint 2026/680 NOT cited/mentioned. A different paper (S-two whitepaper, eprint 2026/532, Appendix A.5) is cited as formalizing a list/curve-decodability conjecture from this result — full text NOT FOUND (403-blocked), only a one-sentence abstract fragment retrieved. |
| Q8(5) | Idea: Krachun & Kazanin (personal communication, undated). First public write-up: Kambiré, arXiv:2604.09724, submitted 9 Apr 2026. Original authors' own formal report (+Haböck): eprint 2026/782, submitted 20 Apr 2026 — eleven days later. |
| Q9 | **Independent computation (not literature): Kambiré's exact formula `\|H^(+r)\|=C(s/2,r)` is FALSE**, verified trivially at `r=1` and exactly at `r=s/2` for `s=2,4,8,16,32`. Corrected exact value at `r=s/2` is `(3^(s/2)+1)/2` (matches OEIS A059917 numerically at 5/5 points; the connection is my own finding, undocumented anywhere I could find). This refutes my own Q8§3 claim and reverses the direction of spec §9a's "Consequence A/B" reasoning — true state is now OPEN, not "safe" or "at risk" in either direction. |
