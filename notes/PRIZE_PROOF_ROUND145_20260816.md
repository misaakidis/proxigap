# THE PRIZE — ROUND 145: fundamentals — one ring, two reductions; the dictionary completed (GHW = code-side semistability); Laurent's theorem makes char-0 all-words safety qualitative-TRUE; reflection positivity identified; flat occupancy measured

**2026-08-16.** A reasoning round on the fundamental problem and the RS-domain connection, as
instructed. No numerics beyond one decisive measurement; five structural items, each new to the
corpus.

## 1. One ring, two reductions — the unification

Functions on `μ_n ≅ ℤ/n` form the group algebra; under convolution, **spectral-support conditions
define ideals**, so `RS_k ⊂ 𝔽_p[ℤ/n]` is an ideal (spectrum in `[0,k)`). Meanwhile
`𝔭 ⊂ ℤ[ζ_n]`. Both rings are reductions of `ℤ[x]/(x^n−1)`, and both split completely by the same
coincidence `p ≡ 1 (mod n)`. So:

> **The prize is one question asked twice: *how many sparse elements can an ideal coset
> contain?* — upstairs in `ℤ[ζ_n]` (sparse = short; the attack half) and downstairs in
> `𝔽_p[ℤ/n]` (sparse = low Hamming weight; the safety half).** The two halves are Fourier-dual
> reductions of a single object, which is why every structure found on one side has kept
> reappearing on the other.

The dictionary, with its previously-empty row now filled:

| char 0 (attack) | char `p` (safety) |
|---|---|
| `𝔭 ⊂ ℤ[ζ_n]` | `RS`-ideal `⊂ 𝔽_p[ℤ/n]` |
| certificate `‖β‖² ≥ p^{2/64}` (product formula) | BCH/Singleton `wt ≥ n−k+1` (Vandermonde) |
| kissing `= 512` (unit rigidity, A–D) | `#`min-weight words (MDS count) |
| theta `ρ_σ(𝔭)` | coset weight enumerator / list size |
| Banaszczyk | coset domination (R135 Lemma A) |
| **semistability (132-A: `det(M)^{1/j} ≥ det^{1/h}` for all sublattices)** | **the generalized Hamming weight hierarchy `d_j = n−k+j`: every `j`-dim subcode has support `≥ n−k+j` — MDS = the flattest slope profile = Harder–Narasimhan-extremality for codes** (Randriambololona's HN theory for codes is the named framework) |
| RSD conjecture (stable lattices, `ℤ^n` extremal) | **the missing safety input: an "extremal-coset conjecture for GHW-extremal codes"** — not yet stated by anyone, and R135/R144 measured that its *statistical* shadows are too weak: it must be an algebraic statement |

## 2. Laurent's theorem: char-0 all-words safety is qualitatively a THEOREM

The R125 criterion writes list membership as polynomial conditions on tuples of domain points —
points of `𝔾_m^N` that are **torsion**. Laurent's theorem (the `𝔾_m` case of Manin–Mumford /
unlikely intersections): *a subvariety of `𝔾_m^N` contains only finitely many maximal torsion
cosets*. Torsion cosets in our coordinates are exactly the `μ_d`-coset structures — **the crystal
and its relatives**. Hence, in characteristic zero:

> **every list is a union of boundedly-many crystal-type families — "nothing beats the coset
> structures" is a theorem over `ℂ`**, with bounds uniform in the word (the varieties' degrees do
> not depend on `w`). This is also the structural explanation of the PTE folklore ("ideal
> solutions are symmetric", [GGG16]) that the corpus flagged in R130.

The two gaps between this and the prize, stated exactly: (i) **quantitative** — the effective
counts (Evertse–Schlickewei–Schmidt / Aliev–Smyth) are `deg^{poly(N³)}`-sized, astronomically
above `2^{127}`; (ii) **transfer** — mod-`p` extra solutions force `p | resultant(w)`, but the
resultants depend on `w` and the union over `p^{256}` words destroys the 143-A-style density
argument. The prize's all-words half is thereby *placed*: it is a **quantitative unlikely-
intersections problem with a uniformity-in-`w` requirement** — Zannier's field, at constants it
has never produced. New math would be: ESS-type coset counts that are polynomial in degree for
*interval-spectrum* varieties.

## 3. The GHW-refined hierarchy, and the flat-occupancy measurement

GHW improves Lemma 144-B's constant ceiling: `r` list elements whose differences span `j`
dimensions share agreement `≤ n − d_j = k − j` — **decaying** in `j`. The refined hierarchy is
still void in the generic-position regime (the convexity side decays geometrically in `r`, the
ceiling only linearly), but it isolates the true mechanism: **flat occupancy** — how many list
elements can lie in a `j`-dimensional affine flat. This is exactly the genericity that powers the
modern capacity proofs (BGM/GZ/AGL), so where `μ_n` violates it is where those proofs break.

**Measured** (the 715-element extremal list at `n = 16`, `p = 1153`): `F₁ = 1` (no two errors
projectively collinear — 715 distinct classes); the full span is the trivial affine `k+1 = 9`;
and **`F₂ = 9`**: the fullest 2-flat holds 9 of 715 — the Bézout scale `O(n)` (a pencil meets the
"9-roots-in-`μ₁₆`" locus in `≤ deg` points), about 3× the generic 3–4, far from violent. So:

> **`μ_n` is flat-generic at low dimensions.** Its genericity failure is concentrated at
> *mid-dimensional* flats: the crystal is one `~n/4`-dimensional flat packed to its induced
> sub-code's own capacity — and that induced sub-code is the folded RS one level down. The flat
> hierarchy closes into the fold recursion (R139); the self-similarity is not an obstacle to this
> view, it *is* the view: **the prize's domain is the unique fixed point where flat-degeneracy,
> the fold, and the code coincide at every scale.**

## 4. Reflection positivity: the physics identification

The lattice-field-theory reading (R134) now identifies the inequality toolbox:

| LFT principle | this programme |
|---|---|
| Gaussian domination (`Z[h] ≤ Z[0]`, FSS) | **Banaszczyk** `ρ(L+t) ≤ ρ(L)` — the same statement |
| OS/RP Cauchy–Schwarz across the reflection plane | **the coprime inequality** (R119 / SD thesis 1.3.1): `ρ_σ(𝔭)² ≤ ρ_{σ√2}(ℤ^h)·ρ_{σ/√2}(𝔭𝔭̄)`, the reflection being `ζ ↦ ζ̄` and `𝔭̄` the mirror defect |
| chessboard estimates (iterated reflections) | **the fold telescope** — already computed (R132 §5): loses to one reflection, `2^{148.8}` vs `2^{102.5}`; the nome degradation is the chessboard's price here |
| **infrared bounds** (FSS: `⟨\|φ̂_k\|²⟩ ≤ 1/2βε(k)`) | **unused.** The analog: a bound on the *variance of the class-thetas over `Pic⁰`* — mode-wise control of `c_χ` (R138 §1). Well-posed new question: does OS positivity on the Arakelov torus give an infrared bound on class-theta Fourier modes? This is the one RP tool not yet cashed, and it targets exactly the variance route (needed `≲ 2^{5}`, corpus's crude second moment `2^{36}`). |

## 5. The one-loop framing

The availability law's deficit `√(πn/4) = 2^{3.83}` is the Gaussian normalisation of the central
binomial — in field-theory language, **the one-loop determinant of fluctuations around the
antipodal saddle**. The crystal is the classical solution; `C(128,65)` is saddle × one-loop; the
residual `ρ_σ(𝔭)` is the higher-loop/instanton series; other words are the nonperturbative
sector. The prize, in one sentence:

> **determine whether the semiclassical expansion of the fold instanton is one-loop exact** —
> `ε*` was set exactly at the one-loop value, and both remaining residues are the two ways the
> expansion could fail (arithmetic instantons upstairs; nonperturbative words downstairs).

## 6. Fences

§1's ideal-theoretic statement is elementary and exact (spectral intervals are convolution
ideals); the GHW/HN identification cites Randriambololona's framework by name from memory of the
literature — the subagent should verify the exact slope conventions when next permitted. §2 cites
Laurent/ESS/Aliev–Smyth from standard knowledge, not read at source this session; the *shape* of
the two gaps is derived, the constants quoted as orders only. §3's measurement is one word, one
prime, 4000 sampled pairs (F₂ could be slightly larger over all pairs); "crystal = mid-dim flat"
is derived from its antipodal structure, not measured at the prize. §4's identifications are
exact for rows 1–2 (the proofs are literally the same); the chessboard row is the R132
computation; the infrared question is posed, not solved. §5 is framing. **No bound moved; the
round's value is the map. The prize is not proved.**
