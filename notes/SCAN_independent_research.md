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
