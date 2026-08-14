# THE PROOF CHAIN: the elegant route to the prize, link by link, with the load-bearing gaps named
**2026-08-14.** Requested: write the elegant prize proof chain from the underlying geometry,
structures, identities and mechanisms. This is the program's master architecture document: nine
links, each stated as a self-contained mathematical claim with its mechanism, its status
(PROVED / CLASSICAL / VERIFIED / OPEN), and its source in the repo. **The chain is not a proof —
three links are open, and they are marked in place** — but every link is now a statement about an
identified classical object rather than about our own measurements, no link uses a pigeonhole,
and the open links are stated as standalone lemmas an outsider could attack without reading the
season. HANDOFF untouched.

---

## 0. The chain in one sentence

> Badness of a Reed–Solomon line on a smooth 2-power domain is a coincidence of values at
> torsion points; coincidences are **classified in characteristic zero** (Lam–Leung, Mann,
> Laurent: coset plus bounded exceptions), **survive reduction mod p only below an explicit
> height** (Liouville, sharpened by the flatness theorem to the square root of the naive bound),
> **descend the fold to a bounded base** (exact quotient descent with dimension halving), and
> what remains per line is **an explicit tangent set** (mutual = correlated agreement up to half
> the distance) **plus a mechanically generated residue** (the deep-point conversion of
> universal small lists) — all polynomial in `n` and uniform in the field, so the 128-bit budget
> `ε_mca ≤ poly(n)/q ≤ 2^{−128}` closes with more than eighty bits to spare at every prize
> field, and Cho26's unconditional near-capacity cap closes the sandwich from above.

The aesthetic constraint the chain satisfies, by construction: **structure from one theorem,
finiteness from one inequality, symmetry from one integrality, geometry from one classification
— and counting only at the very end, as bookkeeping of exact objects.**

## 1. The links

**Link 0 — the object is a torsion-coincidence count.** *(PROVED, exact identity.)*
`W(M,D) = p^{−D} Σ_{deg f<D} Π_c 2cos(2π f(z_c)x_c/p)`: the dual count is a sum over the primal
code, one term per codeword — badness is literally a coincidence of character values at the
2-power torsion packet on the moment curve. Every later link is a statement about such
coincidences. *(Season identity (F); `FROM_SCRATCH_GEOMETRY`.)*

**Link 1 — structure: characteristic zero classifies the coincidences.** *(PROVED for the D=1
comb; CLASSICAL for the general shape.)* Vanishing signed sums of `M`-th roots of unity are
classified (Lam–Leung); for `M = 2^a` the minimal relations are exactly antipodal pairs, and the
pair vectors are a **lattice basis** of the vanishing lattice — zero relations, chain
intersection poset, Möbius-trivial. This is simultaneously: `char0(M) = T(m)^{2^{a−1}}` with the
comb minimal iff `M` is a 2-power; "the floor is the fold"; and the topological meaning of the
prize's smoothness condition — **smoothness = contractibility of the periodic sector's poset**,
which is why every 2-power ledger in the program closed exactly with no inclusion–exclusion.
*(`CHAR0_CLOSED_FORM`, `EXACT_SHAPE` §5, `MECHANISMS_NOT_PIGEONHOLE` Pillar I.)*

**Link 2 — finiteness: height polices the reduction.** *(PROVED + exhaustively verified.)*
A coincidence that exists mod `p` but not in characteristic zero is a nonzero algebraic integer
that is `𝔭`-adically zero and archimedean-bounded — impossible above its norm. The **flatness
theorem** sharpens the bound to `|Norm| ≤ s^{φ(M)/2}` (`s` = support; Parseval + AM-GM; equality
iff the spectrum is flat), the square root of the naive bound, nearly attained at `M = 32`.
Hence: the exception set of Link 1 is a **finite, listed, closed spectrum per cell** — empty at
`M = 8`, eleven primes at `(16,1)` with `P_max = 881`, closed at `(32,1)` with
`P_max = 1,568,247,649`; the spectrum is the `ℓ∞`-minimum-1 locus of split ideals, its primes
are (with one cofactor-2 exception) the prime values of the cyclotomic ternary norm form, and
its witnesses are odd-sector-borne (even-support exclusion) and free under the holomorph
(integrality). *(`EXACT_SHAPE_II` §1–2, `orbit_census`, `deviation_m8`, the closed spectra.)*

**Link 3 — symmetry: the counts are quantized before they are counted.** *(PROVED.)*
The signed-shift/holomorph action is free on nonzero ideal-cube vectors by integrality
(`ζ^k − 1 ≠ 0` in a domain), so every witness family is a union of size-`M` necklaces and every
`A(p)` is `M`-quantized with the antisymmetric bookkeeping exact (`A = 2Mf + Mt`). Nothing in
later links ever counts individual witnesses — only orbits. *(`EXACT_SHAPE` §3,
`orbit_census`.)*

**Link 4 — geometry of a single line: torsion cosets plus bounded exceptions.** *(CLASSICAL in
char 0; measured exactly mod p; the transfer is OPEN LEMMA A.)* The agreement set of a sparse
word with a codeword at torsion points is governed by the degenerate/non-degenerate dichotomy of
vanishing sums: degenerate solutions fill a **coset of `μ_g`** (`g` an exponent gcd), and
non-degenerate ones are Mann-bounded (order dividing 6 for four terms) — the measured CAT law
"one coset + one point" (116/116) and the `γ`-coset law are the two coordinate projections of
this Laurent-type structure on the incidence surface in `G_m²`. The laptop trichotomy census
measured this layer *as* the classifier's residual (the `a = 5` skeleton "R" slopes are exactly
the coset-plus-one-point witnesses) and reproduced the 17→1 band collapse identically at three
fields. *(`EXACT_SHAPE` §1, `COSET_AGREEMENT_ROUTE`, `ADJUDICATION_LAPTOP_RUN2` §2.)*

**Link 5 — the tangent layer: mutual = correlated up to half the distance.** *(PROVED (Cho26
Thm 10.1); verified exact at our cells, zero violations.)* Below half the minimum distance,
every MCA-bad slope of a column-close pair is one of `≤ ⌊δn⌋` explicit tangent ratios
`−e₁ⱼ/e₂ⱼ`, and every other MCA-bad slope is CA-bad with the same witness. The support-mismatch
layer of the problem is an explicit finite list. *(`DIGEST_cho26_universal_caps` §5, exp6.)*

**Link 6 — descent: the fold telescopes the coset layer to a bounded base.** *(PROVED for
fibre-constant lines (Cho26 Thm 9.4, dimension halving `k ↦ ⌈k/2⌉`); bijection verified exactly
in all 36 tested rows; the rich-rung stress is OPEN LEMMA B.)* Coset-witnessed badness at level
`n` is *equal* — bijectively, as sets of slopes — to badness at level `n/2`, one rung down the
octave ladder; iterating lands in a bounded base cell. The coset part of Link 4 therefore never
needs counting at scale: it is inherited. *(exp7; `MECHANISMS_NOT_PIGEONHOLE` §4.)*

**Link 7 — the residue: mechanically generated, hence countable.** *(Mechanism identified and
measured (≤ 1–2 per line at Johnson-and-above, field-robust); the uniform bound is OPEN LEMMA
C.)* The bad slopes that are neither tangent nor coset-descended are produced by one identified
mechanism — the deep-point (simple-pole) conversion of the universal small lists every word owns
(level sets, constant codewords) — the same mechanism at accident fields and control fields
alike. Because the mechanism is a conversion of *lists*, the natural counting tool is the
pair-interleaved Johnson double count (Cho26 Thm 9.14 / Thm 10.4 machinery): each residual slope
rides a list element, and Johnson bounds the lists polynomially at these radii. *(exp5 panel B,
`ADJUDICATION_LAPTOP_RUN2` §1, §4.)*

**Link 8 — assembly: the budget closes.** *(Arithmetic, conditional on Links 4/6/7.)* Per line,
per field, at radius `δ`: `#bad ≤ ⌊δn⌋ (tangents) + base(telescope) + C·L_J (residue)` —
polynomial in `n`, **uniform in `q`**, which is exactly the shape Open Problem 9.11 demands.
Then `ε_mca ≤ poly(n)/q`: at the prize instance (`n = 2^{20}`, `q` just under `2^{256}`),
`poly(n) ≲ 2^{45}` against a budget of `2^{128}` — the safe side closes with ≈ 83 bits to spare,
which is the budget identity `s·b ≥ n·H₂(δ) + 128` seen from the counting end.

**Link 9 — the sandwich.** *(Upper side PROVED (external); the pin is conditional on the reach
of Links 4–7.)* Cho26's universal cap gives `δ*(2^{−128}) ≤ 1 − ρ − 2^{−9}` unconditionally at
every prize field. If Links 4–7 close at radii up to `δ_comb = 1 − ρ − 1/log₂p` (which survived
the KKH constants check at ρ = 1/2, 1/4, 1/8), the prize threshold is pinned two-sidedly in the
strip `[1 − ρ − 2^{−7.99}, 1 − ρ − 2^{−9}]` — width under `0.002`, at three of the four rates.
Rate 1/16 remains KKH-limited independently of this chain.

## 2. Where the accident spectrum lives now — and the two closing routes

Three independent negatives (richness, list profiles, witness transplantation) place the D=1
spectrum **outside the per-line chain**: Links 4–7 never mention it. It powers the chain in
exactly two places, both proven machinery: the **height bound of Link 2** (which is what makes
Open Lemma A's failure set finite and auditable), and the **averaging route** below.

The chain forks at Link 4's mod-p transfer, and the fork is the season's field-averaging
boundary (T3 wall), now stated exactly:

- **Route (a), per-field (the elegant route).** Mann/Laurent apply verbatim to lines defined
  over `ℤ` (field-independent families): their coefficients have height, so the char-0
  classification reduces mod `p` with a Liouville-controlled failure set. For such families the
  chain is complete once Lemmas B and C close. *The gap:* generic prize lines have arbitrary
  `F_p` coefficients with no canonical small-height lift — Mann does not apply to them directly.
  This is the precise content of the old wall, no longer a metaphor.
- **Route (b), almost-all-fields + audits (the proven-machinery route).** For generic
  coefficients, replace the per-field transfer by the averaging leg: parity (comb floor) + norm
  mass (`Σ_p A(p) log p`, now with the flatness theorem's factor-2 sharper exponent) + Markov
  gives the count for **all but finitely many explicitly listed fields**, and the finite audits
  (T5; the closed spectra) close the listed ones one at a time. This route is weaker in form
  ("all fields, via a finite audit" rather than "every field, by one argument") but every one of
  its components is already proved at the audited cells.

## 3. The three open lemmas, stated for an outsider

> **LEMMA A (torsion transfer).** Let `u, c` be words over `F_p` whose difference on `μ_n` is
> `t`-sparse *with coefficients admitting a lift to a fixed number field of bounded height* (in
> particular: any family defined over `ℤ`, any monomial pencil). Then the agreement set
> `{x ∈ μ_n : u(x) = c(x)}` is a union of at most `C(t)` cosets of subgroups `μ_g` plus at most
> `E(t)` points, **for every `p` outside an explicit finite set determined by the height** —
> with `C, E` the char-0 Mann/Conway–Jones constants, independent of `n` and `p`. *(Char-0 case:
> derivable now from Mann; the content is the uniform reduction with its Liouville failure set.
> The bounded-height hypothesis is essential — dropping it is Route (b)'s job, not Lemma A's.)*

> **LEMMA B (telescope at a rich rung).** For the rung `(n, k) → (n/2, ⌈k/2⌉)` with `k ≥ 4`:
> the descent bijection of coset-witnessed bad slopes holds, and the non-coset residual at the
> top is bounded by the bottom residual plus a constant, uniformly in `q`. *(Proved machinery
> covers the bijection; the residual comparison needs a `k ≥ 4` list decoder — 4-point
> interpolation, not brute enumeration — and is a computation away from being measured, then a
> double count away from being proved.)*

> **LEMMA C (residue count).** At agreement `a` with `a² > kn` (Johnson-safe), the number of
> MCA-bad slopes of any line whose every witness is aperiodic is at most `C·L_J(a)` with
> `L_J` the Johnson list bound — via the pair-interleaved double count: every such slope rides a
> list element of some received word in the pencil, and distinct slopes ride distinct elements.
> *(The mechanism identification (exp5/exp6) says this is the right statement; the double count
> is Cho26's own Thm 9.14/10.4 technique pointed at slopes instead of pairs.)*

Lemma A is the hard one and the only one touching deep arithmetic; B and C are within reach of
the existing toolkit. **A + B + C ⟹ Link 8 ⟹ Route (a) for bounded-height families; Route (b)
covers the rest with proven machinery; Link 9 pins the threshold.**

## 4. Fences

This document is an architecture, not a proof: Lemmas A, B, C are open, and Route (b)'s
almost-all-fields leg, while built from proved components at audited cells, has not been
assembled end-to-end at prize scale. The verified evidence base is toy-scale (`n ≤ 32`,
`k ≤ 2`, `D = 1` for the spectrum) — the chain's claim to scale is that its links are *uniform
statements* (Lam–Leung, Liouville, Mann, Thm 9.4, Thm 10.1 carry no `n`-asymptotics), not that
large cells were computed. Classical citations (Mann, Conway–Jones, Laurent, `h(ℚ(ζ₁₆)) = 1`)
remain flagged for source verification. Rate 1/16 is outside the chain's reach regardless
(KKH-limited). The prize is not proved; this is the shortest honest path the season's mathematics
supports, with every gap named as a lemma someone can attack on its own terms. HANDOFF untouched
per instruction.
