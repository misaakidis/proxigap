# THE PRIZE — ROUND 277 (brainstorm): eight routes built out of rounds 273–276, ranked — with one new mechanism that looks like an actual proof engine (**the rung is a quadrature order**: `a` orthogonality conditions make `T` the node set of a degree-`a` Szegő quadrature, so the list is the set of `μ_n`-rational points on an explicit `(m−a)`-dimensional *quadrature variety*, and the two known attacks are exactly its two torsion cosets), one route that is now merely *technical* rather than conceptual (**Hankel-rank stratification**: the `a` conditions are `a` shifts of one sequence, so "one word" = a Hankel window, its rank is the Prony/border rank, and Theorem 151-A already owns the low-rank strata while R275 measured the rung-2 maximiser *in* the rank-1 stratum), and a proposed skeleton for a complete downstairs proof

**2026-08-18.** Instruction: brainstorm how to prove the prize from the last rounds. What follows is
generation, not verification — every route is labelled with what it needs and what would kill it.

---

## 0. What rounds 273–276 actually handed us

| asset | where | why it matters for a proof |
|---|---|---|
| **≥108.62 bits must be arithmetic**; ≤8.04 is combinatorics | R274 | tells us *not* to spend effort on packing/LP/SDP for the main term |
| **273-A′ holds at rung 1**: max = `C(n,n−k−1)/n` exactly, every maximiser a product class | R275 (exhaustive, 3 instances × 7 primes) | a *classification* to prove, not a bound to guess |
| the conditions are `a` **consecutive shifts** of one sequence `W` | R275 §3 | "one word" has a matrix form: a Hankel window |
| `P_T` is **self-inversive with phase `∏T ∈ μ_n`**; the list is divisors of `z^n−1` **orthogonal to one measure on `S¹`** | R275 §4 | puts the problem inside OPUC/Szegő |
| the cliff is **pancake → ridge**, 120.49 bits, allowance 3.83 up the face | R275 §2 | the target is "is the face empty?", a classification |
| free ops = **turn + fold** = a Clifford group; `τ(BW_{2^m})` = # real stabilizer states | R276 | the attacks are *free objects*; the question is whether magic exists |
| `τ(𝔭̃) = τ(ℤ^{128}) = 256` **exactly** | R182 + R275 | upstairs, the first shells cancel — the gate is a shell-≥2 statement |

---

# DOWNSTAIRS (G1)

## Route E — Hankel-rank stratification  ★ most tractable

R275's experiment made the shift structure explicit: the rung-`a` conditions are
`Σ_j c_j(T)\,W_{j+1+l} = 0`, `l = 0…a−1` — the rows of an `a × (m+1)` **Hankel window** of the
syndrome sequence. So:

> **"the sets are the interpolation family of one word" = "the `a` normals are a Hankel window".**
> That is the exact, finite, matrix-level form of the *realizability* that R274 proved is worth
> `≥108.62` bits.

Stratify by `r := \mathrm{rank}` of that window (equivalently, the **Prony/border rank** of R147).

- `r = 1` ⟺ `W_s = λμ^s` geometric ⟺ the single surviving condition is `μ·P_T(μ) = 0` ⟺ `μ ∈ T`.
  R275 *measured* the rung-2 maximiser in this stratum at all three instances, and its `n−1`
  agreement sets pairwise share `≥ k` points, so they collapse to **one codeword**.
- `r ≤ a`: **Theorem 151-A already closes this** (genuine Prony rank `≤ a` ⟹ list `≤ 1`).
- The crystal lives at a *specific* higher stratum: `W_{2i+2} = y_0 W_{2i+1}` is a rank/structure
  condition on the same window.

> ### **Target 277-E.** Show the rung-`a` maximum is attained at low Hankel rank, or bound each rank stratum separately. Two campaign theorems (151-A low-rank, R275's measured rank-1 maximiser) already sit at the two ends; what is missing is the middle, and the middle is a **finite list of matrix strata**, not an infinite search.
>
> *Needs*: a per-stratum count. *Kills it*: if the crystal's stratum turns out to be generic-rank,
> the stratification buys nothing. *Why it is the best bet*: it converts "all words" into "all
> Hankel windows of rank `r`", a determinantal variety with its own dimension count.

## Route B — the rung **is** a quadrature order  ★ highest novelty, new engine

From R275 §4c the conditions read `∫ z^l P_T\,dν_w = 0`, `l = 0…a−1`, with
`dν_w = Σ_x w(x)\,x\,δ_x` on the circle. On the real line the same conditions say `P` is
*quasi-orthogonal of order `a`*; on the circle they say `P_T` is **paraorthogonal to order `a`** —
and paraorthogonal polynomials are exactly the ones with all zeros on `S¹`, whose zeros are the
**nodes of Szegő (Gauss-type) quadrature**. Hence:

> ### **The rung is the quadrature order.** `T` is admissible iff `T` is the node set of an `m`-point rule that is exact to degree `a` against `dν_w`. Full orthogonality (`a = m`) gives a *unique* node set per phase — an `n`-point family. Order `a < m` gives an **`(m−a)`-dimensional variety of node sets**, and the list is its set of `μ_n`-rational points.

This reproduces the naive count `C(n,m)/p^a` as the generic point count of that variety — and, more
usefully, it says where excess lives: **the list is large exactly when the quadrature variety
contains a positive-dimensional torsion coset.** Which is precisely Laurent's theorem
(GEOMETRIC_PRIZE §3.10), but now applied to an **explicit variety with explicit equations in the
`e_j`**, instead of to an unknown one.

> ### **Target 277-B.** Classify the torsion cosets of the degree-`a` quadrature variety. Rung 1: the variety is a hyperplane and the coset is the phase class (R275 proves this is *the* maximiser). Rung 2: two conditions; the crystal should appear as the half-turn-invariant coset. Effective Manin–Mumford on an explicit low-degree variety is enormously easier than the uniform statement the campaign has been quoting.
>
> *Needs*: the equations of the variety, written out; then degree bounds (Bombieri–Zannier style)
> instead of qualitative Laurent. *Kills it*: if the variety's degree grows with `p`. *Why it is
> exciting*: it is the first frame in which the campaign's two attack mechanisms are **the two
> torsion cosets of one named variety**, rather than two constructions found by hand.

## Route A — prove the rung-1 classification, then descend

R275 verified the statement; now prove it.

> **Target 277-A.** `|Λ_{\text{rung }1}| ≤ C(n, n−k−1)/n`, with equality **iff** the syndrome
> hyperplane is a phase class.

Available structure: two `T`'s in the list never differ by a single swap (else the codewords agree
on `k` points and coincide), so the family is an independent set in the Johnson graph — worth
`C(n,m)/(n−m+1)`, exactly **one bit** too weak (R274). The missing bit must come from linearity:
`P_{A∪\{x\}} − P_{A∪\{y\}} = (y−x)P_A`, so a hyperplane containing two swap-adjacent divisors
contains the lower divisor `P_A` too. Turning that closure property into the missing factor `2` is
a concrete, self-contained problem.

Then **descend**: the fold is rung-preserving (192-A), so a rung-2 family pushes to a rung-1 family
one level down, hence into a classified phase class. *Kills it*: the descent losing the constant —
the same joint that broke R149 and was repaired in R150.

## Route D — deep-hole classification, CPS-style

R273 proposed this and R274 refuted its hypothesis (there is no exact saturation:
`A(8,4,5) = 8 > 7`). **R275 supplies a better hypothesis**: not *saturation ⟹ structure* but
*maximum ⟹ structure*, and that is now verified. Conway–Parker–Sloane's shape — "the deep holes are
exactly this finite list" — becomes S3, with R177-B (`1+n` Möbius pullbacks) as the
holy-constructions half already proved. **This is Route A stated in Leech's vocabulary; keep one of
them, not both.**

## Route C — "the adversary has no magic"

R276's reformulation: free operations (turn, fold) generate a Clifford group; every attack ever
found is a free object (Gottesman–Knill); the safety half says nothing outside the free polytope
does better. The attached literature — stabilizer fidelity, rank, extent, robustness of magic — is
a *max-overlap-with-a-free-polytope* literature, i.e. **our shape**, unlike every combinatorial
relaxation R274 priced dead.

*Needs*: a dictionary from list size to overlap. *Kills it*: R276 §7's metric mismatch — Hamming is
not Hilbert, and the campaign already established the right norm is `ℓ¹`. **Do not import `ℓ²`
inequalities through this route.** Value today: it is the sharpest *statement* of the open question,
and it names a community that studies exactly it.

## Route F — principal angles / two projectors

`‖Π_B Π_T‖ = \cos θ_{\min}`; a list element is a coincidence of angles. Donoho–Stark is vacuous
(`8 > 1`) and the cause is the subgroup flag, not unbiasedness (R276 §2). **Probably dead as
stated** — recorded so nobody re-derives it. The one live variant: restrict `T` to the *free*
structures (unions of antipodal pairs, phase classes) where the flag helps rather than hurts, and
ask for an angle bound there only.

---

# UPSTAIRS (G2)

## Route H — the second-shell reduction  ★ smallest concrete win

`τ(𝔭̃) = τ(ℤ^{128}) = 256` **exactly** (one free Galois orbit versus the coordinate cross), while
`λ₁²(𝔭̃) ≈ 1.78 > 1 = λ₁²(ℤ^{128})`. So the first shells have equal *multiplicity* and the prize's
lattice is strictly colder there: the first-shell ratio is `e^{−πt(λ₁²−1)} < 1`, a **credit** before
the gate is even opened.

> ### **Target 277-H.** Rewrite Conjecture 181-A (`Θ_{𝔭̃}(t_0) ≤ 7.18·Θ_{ℤ^{128}}(t_0)`) as a statement about **shells 2 and beyond only**, carrying the first-shell credit explicitly. The kissing numbers cancel by construction; the target strictly shrinks.
>
> *Needs*: the shell decomposition and the credit, both arithmetic. *Kills it*: nothing obvious —
> this is bookkeeping the campaign has simply never done. **Do this one first; it is cheap.**

## Route G — the Clifford sandwich

R276 upgraded R273's idea: BW minimal vectors *are* the real stabilizer states, and Nebe–Rains–Sloane
put BW theta series in the Clifford group's invariant ring — the 2-power analogue of
`Θ_{Λ_{24}} = E_{12} − \frac{65520}{691}Δ` being a closed form. If `𝔭̃` can be **sandwiched** between
two Clifford-invariant lattices of the tower with controlled index, one theta value becomes a finite
computation, and (G2) is schema 226-E with a named ambient ring.

*Needs*: the sandwich. *Kills it*: `Aut(𝔭̃)` is only dihedral-of-order-512-grade, vastly smaller
than the Clifford group, so the invariant-ring theorem does not apply directly — the whole route
rests on finding the sandwich.

---

## A skeleton for a complete downstairs proof

Assembling the above into the shape a referee would want:

```
1. Rung-1 classification            (Route A / 277-A)   max = phase class, uniquely
2. Hankel-rank stratification       (Route E / 277-E)   split all words by rank r of the window
   2a. r <= a                       Theorem 151-A       list <= 1                       [PROVED]
   2b. r = 1 at rung 2              R275 mechanism      collapses to one codeword       [MEASURED]
   2c. middle strata                277-E               determinantal count             [OPEN]
3. The crystal's stratum            174-A' / 277-B      the half-turn torsion coset     [OPEN]
4. Everything else                  R268 ledger         the +3.32 bits at zeta = 41     [OPEN]
```

Steps 1 and 2 are *finite, explicit, and verified at small scale*. Step 3 is the classification the
campaign has called S3/174-A′ for a hundred rounds — and Route B is the first proposal to attack it
with a named variety rather than by hand. Step 4 is the residual, whose design half (`≤0.65` bits)
is the only place any SDP could help (R274).

## Priority order (my recommendation)

1. **277-H** — cheap, arithmetic, strictly shrinks (G2). Do it first.
2. **277-E** — write out the Hankel strata and their dimensions; two campaign theorems already
   bracket it.
3. **277-B** — write the quadrature variety's equations at `a = 1, 2` and look for its torsion
   cosets; if the crystal appears as one, the frame is right.
4. **277-A** — the missing factor 2 at rung 1, a self-contained problem with a verified answer.
5. Routes C, D, G — keep as framing and as literature pointers; not near-term engines.
6. Route F — recorded as closed, with its reason.

## Fences

Everything above is **generation**. 277-A's statement is verified only at `(8,4)`, `(16,12)`,
`(32,28)` — all with `n−k = 4`, none able to see the crystal (R275 fences). Route B's identification
of the rung with a quadrature order is a reading of the conditions `∫ z^l P_T dν = 0`, correct as
stated; the claim that paraorthogonal polynomials have all zeros on the circle and are the Szegő
quadrature nodes is standard OPUC and is **flagged for citation**, as is Nebe–Rains–Sloane in Route
G. No route here is a proof, none has been checked past the level of detail shown, and Route B's
"variety" has not been written down — writing it down is the first task it names.

**The prize is not proved.** But the last four rounds changed what a proof would have to look like:
the combinatorics is priced and dead, the arithmetic has a matrix form (a Hankel window) and a
geometric form (a quadrature variety), the two known attacks are the two free operations on a
circle, and the question is now a classification with a verified first case rather than a bound with
an unknown constant.
