# CONTACT GEOMETRY: the bad-slope set is a Legendrian front, and the problem relocates to incidence geometry
**2026-08-14.** Instruction: contact geometry. It fits — not as a metaphor but as an exact
algebraic dictionary — and it moves the problem into a **different toolbox**. Using the standard
1-jet contact form `α = dz − Σy_i dx_i` (Wikipedia, *Contact geometry*, fetched today):

> The selector `γ ↦ c_γ` lifts to `J¹(𝔽,𝒞)` with `α = dc − d·dγ`; the **secant identity is the
> contact condition**; a **clique is a Legendrian segment**; the **front** is the point set
> `P_γ = (γ, c_γ) ∈ 𝔽×𝒞`; and cliques are exactly its **maximal collinear subsets**.

So the prize's combinatorial core is a **point-line incidence problem**, of Sylvester–Gallai /
Green–Tao shape, and last round's Theorem VI is recognisable as the standard "many collinear
triples ⟹ structure" argument. Measured in `experiments/legendrian_front_20260814.py`: the
identification is exact against an independent predicate, and the fronts are **483×–1116× more
collinear than random**. Two new findings below. **The prize is not proved.** HANDOFF untouched.

---

## 1. The dictionary

| contact geometry | this problem |
|---|---|
| 1-jet space `J¹(M,ℝ)`, `α = dz − Σy_i dx_i` | `J¹(𝔽,𝒞)`, coordinates `(γ, c, d)`, `α = dc − d·dγ` |
| fibre coordinate `y` = the derivative | `d` = the divided difference `(c_γ−c_{γ'})/(γ−γ')` |
| Legendrian: maximal integral submanifold of `ξ = ker α` | a **clique**: `c_γ = a + γd` with `d` constant |
| Reeb field `R = ∂_z` (`α(R)=1`, `dα(R,·)=0`) | `R = ∂_c`; a **Reeb chord** = two witnesses over one `γ` |
| front = projection killing `y` | the point set `P_γ = (γ, c_γ)` in `𝔽×𝒞 ≅ 𝔽^{1+k}` |
| front vertices / non-smooth points | slopes where the divided difference jumps |
| Legendre transform (swap value ↔ slope) | the clique's data `(a,d)` = an element of the **mutual list** |

The dictionary is exact where it is algebraic. Being Legendrian is the condition `dc/dγ = d`,
which over a finite field is just the statement that `d` is the divided difference — precisely
`AFFINE_SELECTOR`'s Lemma 3. Nothing is being borrowed on credit here; the contact form is doing
the same bookkeeping the secant identity already did, and the value is that it **names** the
structure: the bad-slope set is a front, cliques are its segments, and the covering dichotomy of
`AFFINE_COLLAPSE` says **vertices of the front are expensive** — each one costs a full
minimum-distance covering `|T∪T∪T| ≥ n−k+1`.

> **CORRECTION (same day, `GREEN_TAO_CHECK_20260814.md`).** The Green–Tao hypotheses were checked
> over `𝔽_q` and **fail on three grounds**: Sylvester–Gallai has no finite-field analogue (any
> `𝔽_p`-subspace has zero ordinary lines, so SG configurations have unbounded dimension); even
> granting the field, our measured fronts give `K/B ≈ 1/3`, making the conclusion vacuous; and the
> full-line front (`q` points, all triples collinear, zero ordinary lines, a graph over `𝔽`) shows
> **"many collinear triples ⟹ few points" is false over `𝔽_q`**. So §2's "genuinely new direction"
> is **retracted in its strong form** and §3's "Green–Tao picture" is a simile for the histogram
> shape, not an invocation of the theorem. Theorem VI is unaffected (it never used Green–Tao), and
> the check confirms its `M`-dependence is essential rather than an artifact.

## 2. The relocation: this is now an incidence problem

Projecting to the front turns everything into a question about `B` points in `𝔽^{1+k}`:

> **`B` = number of points; cliques = maximal collinear subsets; Theorem VI = "if almost all
> triples are collinear then the points are few".**

That is the Sylvester–Gallai / Green–Tao family of statements, and it is a **toolbox the program
has not used**: point-line incidence over finite fields (Szemerédi–Trotter and its `𝔽_q` forms,
Bourgain–Katz–Tao, Helfgott–Rudnev), rather than coding-theoretic distance calculus. One structural
fact is favourable: **the prize field is prime**, so the usual subfield/subplane degeneracy that
blocks incidence bounds over `𝔽_q` is simply absent.

It also gives barrier 3 a second derivation. For a random point set with distinct `γ`, a triple is
collinear with probability `q^{−k}`. At prize parameters (`ρ=1/2`, `n=2²⁰`, `k=2¹⁹`) that is
`2^{−133,693,440}`. **Every clique of size ≥ 3 is an astronomical coincidence**, so the front of a
generic line is in general position and no averaging argument can see the structured ones — which
is exactly the union-bound barrier, arrived at from the incidence side.

## 3. What was measured

`q=97, n=32, k=2`, so the front lives in `𝔽³`.

**L1 — the identification is exact.** A direct collinearity predicate in `𝔽^{1+k}` (`2×2` minors of
the difference vectors, sharing no code path with the divided-difference colouring) reproduces the
collinear-triple count exactly on every line: `3660 = 3660`, `280 = 280`, and so on.

**L2 — the fronts are enormously non-generic.**

| line | `B` | collinear triples | null model | excess |
|---|---|---|---|---|
| census witness (`B=58`) | 58 | 3660 / 30856 | 3.28 | **1116×** |
| monomial pencil `(17,8)` | 33 | 280 / 5456 | 0.58 | **483×** |
| extremizer `t=15` | 16 | 560 / 560 | 0.06 | **9409× = q^k** |

The extremizers hit `q^k` exactly because *every* triple is collinear — confirming **L3: the
extremizer's front is a single straight segment, a perfect Legendrian line with zero vertices.**

**The segment-length histogram is the real result.** For the `B=58` adversarial witness:

> **`{25: 1, 17: 2, 2: 1081}`** — one line of 25 points, two of 17, and 1081 trivial pairs.

and for the monomial pencil `{9: 2, 8: 2, 2: 400}`. That is exactly the Green–Tao picture: **a few
long lines plus points in general position.** It also reproduces the counting exactly —
`C(25,3) + 2·C(17,3) = 2300 + 1360 = 3660` and `2·C(9,3) + 2·C(8,3) = 168 + 112 = 280` — matching
the measured collinear-triple counts to the unit, which is a strong consistency check on the whole
clique formalism.

**L4, new — Reeb chords separate structured from adversarial lines.** A Reeb chord is two distinct
MCA witnesses over one slope. Counting them:

| line | bad slopes | slopes with >1 witness | chords |
|---|---|---|---|
| monomial pencil `(17,8)` | 33 | **33** | 33 |
| census witness (`B=58`) | 58 | 4 | 4 |
| extremizers `t=8,12,15` | 9, 13, 16 | **0** | 0 |

**Torsion-aligned lines are chord-saturated — every single bad slope carries a second witness —
while the localized extremizers are entirely chord-free and the adversarial witness nearly so.**
This is a new observable, and it is a cleaner structure detector than anything the census used
before: it distinguishes the two extremal families by an intrinsic count rather than by how they
were constructed. Registered for use as a discriminant.

## 4. What does not transfer

Contact geometry's power is analytic and topological, and none of that machinery survives the move
to `𝔽_q`. Stated plainly so it is not silently assumed later:

- **No Darboux, no Gray stability.** There is no deformation theory or isotopy here; "all contact
  structures are locally equivalent" has no finite-field content.
- **No tight vs overtwisted, no h-principle**, no Legendrian contact homology / Chekanov–Eliashberg
  DGA — these need pseudo-holomorphic curves.
- **The Reeb "flow" is not a flow.** `R = ∂_c` is algebraic translation, not a dynamical system with
  periodic orbits, so **Arnold's chord conjecture has no content here** — our chord count is a
  static multiplicity, and I am using the name only as a label.
- Legendrian dimension counting (`dim = n` in a `(2n+1)`-manifold) matches trivially in our case
  because the base is a line; it is not evidence of anything.

**So contact geometry supplies vocabulary and a relocation, not free theorems.** Its real value
this round is that it identified which *other* field's theorems might apply — incidence geometry —
and that is a genuinely new direction for the program rather than a rephrasing of an old one.

## 5. Fences

The front depends on the canonical witness choice (largest agreement, then least codeword index);
with a different choice the point set moves, so "the front" is well-defined only relative to that
convention, and every measurement above uses it. The `J¹` dictionary is an algebraic identification,
not an application of any contact-geometric theorem. The Green–Tao / Sylvester–Gallai reading is an
observation about the measured histograms at one small instance (`q=97, n=32, k=2`), **not** an
imported theorem — those results are stated over `ℝ` or under non-degeneracy hypotheses that have
not been checked here, and doing so is the obvious next step, not a completed one. The Reeb-chord
counts use a witness cap of 64 codewords per slope. Nothing here proves WEAK-BC or the prize.
HANDOFF untouched per instruction.
