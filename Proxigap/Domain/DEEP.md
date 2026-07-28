# DEEP — the deepest structure: five zero-slack coincidences, three candidate laws

*2026-07-28, orchestrator synthesis at the close of the rung arc. Companion to
`OBJECT.md` (what the object is) and `ROUTES.md` (what was tried). This note
asks: why does everything land exactly on the boundary?*

## The evidence: five independent zero-slack instances

1. **The 4.83-bit sliver.** The best coset family misses the budget by
   `½log₂(64π) + 1` — the Stirling prefactor of the central binomial, not an
   exponent (`UMIN.NOGO.COSET.CLASS`).
2. **The triple point.** `q = 4096` is simultaneously one grid step below
   q-ary capacity, the first-moment crossing below one, and the class-theorem
   step (`QUANTIZATION.PROTECTS.WINDOW`).
3. **Budget zero at every level.** The pure-coset syzygy stratum has cofactor
   budget exactly 0 — never −1 — at every 2-power scale; largest gap, smallest
   budget, cancelling (`SYZYGY.GAP.INVARIANT`).
4. **The rung-2 family has no slack.** Degree `k−1` exactly; the radius count
   at equality; one point removed from the fourth coset is *essential*
   (`RUNG2.FALSE.PRIZE.SCALE`, machine-checked tight).
5. **The parameter slivers.** The divisor lattice overshoots the optimal
   block by 3.76 %; the field cap sits 4.83 bits above where the window
   closes. The problem exists only inside two near-misses.

One phenomenon, five costumes: **the lattice's best object always lands
exactly on the critical surface, and the open question is always a
prefactor, never an exponent.**

## Law candidate 1 — the prize sits at its own birthday point

The identity nobody wrote down: **the budget is the square root of the
field.** `ε*·|F| = 2^{−128}·|F| ≤ 2^{128} = √(2^{256})`, with equality
exactly at the field cap. The grand challenge asks: *can a Hamming ball hold
the birthday number of the field?* Every mechanism the program killed
renormalizes to square-root cancellation — purity, Johnson's quadratic
pairing, universality, the fold's chance law — and the √-wall IS the
birthday scale. So all leading-order tools land exactly on the question and
die there, by construction: **the prize is poised at the critical point
where annealed counting, birthday pairing, and metric geometry coincide to
leading order, and it asks about the sub-leading term.** Even the GCXK25
bridge's death is birthday arithmetic: `L²n/|F|` at the budget is exactly
`n` at the cap — the bridge overdrafts by precisely the domain size.

Consequence, stated harshly: **every tool that sees only exponents is
structurally blind to the prize.** Moments, purity bounds, parameter counts,
union bounds — all exponent-level, all dead, all *necessarily* dead. What
sees prefactors: saddle-point/local-CLT asymptotics, Poisson summation,
theta identities. None has been tried. The μ_n structure makes every
counting function an exponential sum whose Poisson dual lives on the divisor
lattice; the fold `x ↦ x²` is a degree-2 isogeny, exactly what theta
transformation laws govern; the 2-adic tower is a modular-flavored
structure. **The falsifiable form**: the sub-leading correction to exact
fibre counts at small `n` should match a theta/local-CLT prediction — a
computation, not a hope (dispatched).

## Law candidate 2 — splitting types of syzygy bundles (the reframe with theorems behind it)

R2.11's Hilbert–Burch fact has a geometric name: the syzygy module of three
coprime locators is the **splitting type of a vector bundle on P¹** —
`O(−δ₁) ⊕ O(−δ₂)`, `δ₁+δ₂ = Σa`. Generic point configurations give the
*balanced* splitting (gap ≤ 1 — Grauert–Mülich is exactly the statement that
generic data cannot jump); violations are **jumping loci**. In this
language, the whole rung arc says:

> **μ_n sits on the jumping locus, with the minimal nonzero jump, at every
> scale.** The rung-2 family = a jump of exactly the allowed size (gap
> `E+2`, tight); the crystal's budget-zero = the balanced/jumping boundary;
> the 540 non-lattice witnesses = the jumping locus is bigger than the
> lattice but never deeper.

The prize's counting question becomes: *how large is the jumping locus of
the rank-`L` analogue at the budget radius?* — jumping loci of syzygy
bundles for **group-orbit supports**. This is a real, unworked mathematical
subject with existing technology on the generic side (Grauert–Mülich,
unstable-bundle stratifications) and nothing on the orbit side. It is the
sharpest known name for the missing theory R2.11 diagnosed ("the balance of
syzygy degrees for structured supports"). Lean-adjacent: the gap invariant
is already the repo's object; the bundle language adds the theorems to aim
for.

## Law candidate 3 — a conserved index along the tower

The "two razors cancelling" pattern smells like adjointness: lift
(`powDescend`) and project (`fold`) are two faces of one map, and every
quantity that grows under one shrinks under the other at matched rates —
measured five times, never explained. Conjecture-shape: there is an index
`χ` (Euler characteristic of the syzygy/Hilbert–Burch complex) that is (a)
invariant along the 2-adic tower, (b) **zero exactly on the lattice
strata** — the crystal is the kernel of the index — and (c) positive iff a
budget-violating family exists. All five coincidences would then be one
theorem ("the lattice is index-flat, by self-duality at rate 1/2") and the
prize would ask whether anything indexed strictly positive exists at the
budget radius — an existence-of-instantons question. Self-duality is
plausibly the mechanism: at `k = n/2` the code is isodual, the fold
exchanges code and dual, and the rung-2 family lives at `m = n/4` — the
fixed locus of duality composed with the fold. Speculative; but it is the
only candidate that would *explain* rather than *name* the zero-slack
pattern.

## Law candidate 3, explored (2026-07-28, follow-up session)

Two questions were posed — *why would our domain/fold be self-dual?* and
*why m = n/4?* — with three pointers (Hilbert-space self-duality, Banach
non-self-duality, Stirling via the local CLT). Both questions now have exact
answers, in three layers.

**Layer (a): the code is isodual via the fold character — exactly.** Under
the standard pairing on `F^{μ_n}`, orthogonality of monomial words is
`Σ_{x∈μ_n} x^{i+j} = 0` unless `n | i+j` — Vanishing's own identity. Hence
`RS[μ_n, k]^⊥ = x^k · RS[μ_n, n−k]`, and at the prize rate `k = n/2`:

    RS[μ_n, n/2]^⊥ = χ · RS[μ_n, n/2],     χ(x) = x^{n/2} = the FOLD character.

The unique nontrivial ℚ-rational character of `μ_{2^v}` (Seeds A1), the
even/odd split of the fold, and the isoduality twist of the rate-1/2 code
are **one object**. "Why is the fold self-dual": because the fold *is* the
duality, at exactly the prize rate. (Lean target: a finite-Fourier lemma,
dispatched.)

**Layer (b): the group is Pontryagin-self-dual with annihilator pairing
`m ↔ n/m`.** The annihilator of `μ_m ⊂ μ_n` in the dual group is
`μ_{n/m}` — the divisor lattice is self-dual under `m ↔ n/m`. The rung-2
family is literally an **annihilator-dual pair**: cosets of `μ_{n/4}`
labelled by `μ_4`. The construction's data lives half in the group, half in
its dual, glued by the annihilator pairing.

**Layer (c): why m = n/4 — the metric–algebra squeeze, now a theorem.**
Derived at exploration time, verifiable in four lines. The pairwise
difference of two family codewords is `Q_ij` of degree `2m−1`, so pairwise
agreement `≤ 2m−1`, i.e. pairwise distance `≥ n−2m+1`. But two codewords
within Hamming distance `m+1` of a common `f` are within `2(m+1)` of each
other (triangle inequality — the ℓ¹/Hilbert side). Squeeze:

    n − 2m + 1 ≤ 2m + 2   ⟹   m ≥ (n−1)/4        (metric/packing side)
    deg Q = 2m − 1 ≤ k − 1 = n/2 − 1  ⟹  m ≤ n/4  (algebraic/Singleton side)

For 2-power `n` the unique integer solution is `m = n/4`. **The rung-2
family sits at the one lattice point where the triangle inequality and the
degree bound meet** — the zero-slack of instance #4 is not a coincidence but
the intersection of two independent walls, one metric, one algebraic. This
is Law 3's "two razors" made mechanical: the razors are the metric dual and
the algebraic dual, and they meet where the annihilator pairing puts them.
Note also the label count is forced the same way: three distinct labels plus
a spare coset for `W` needs `n/m ≥ 4`; the squeeze delivers exactly 4.

**Layer (d): the Stirling pointer closes the loop with candidate 1.** The
Gaussian is the unique self-dual state of the Fourier transform, and
Stirling's `√(2πn)` prefactor is exactly the local-CLT normalization of that
Gaussian (the linked derivation). So at the self-dual point — rate 1/2,
isodual code, fold-as-duality — the counting functions are pulled toward the
Fourier-fixed Gaussian, and **the 4.83-bit sliver is the gap between the
discrete lattice theta and its self-dual Gaussian limit**. The index
conjecture sharpens to: *the crystal is Fourier-self-dual up to the sign
character, which pins its counting theta to the critical normalization; the
prize asks whether anything escapes the self-dual class.* Hilbert vs Banach
is the right dichotomy name: the ℓ² (self-dual) structure is where all our
walls live; a proof mechanism that breaks the square must be genuinely
non-ℓ² — which is exactly what "beyond purity/second-moment" always meant.

## Honest ranking

Candidate 1 is **true as stated** (the identities are checked) and its
consequence — exponent-blindness of every dead tool — is the best
unification of the session's death certificate; its theta program has a
cheap falsifier. Candidate 2 is the best **research direction**: a real
subject, real theorems on the generic side, and the repo already owns the
key invariant. Candidate 3 is the only candidate that would explain the
pattern, and the least developed. They compose: the index (3) would be the
theta-constant (1) of the bundle stratification (2).

*corpus: `DEEP.BIRTHDAY.PREFACTOR` — the structure note.*
