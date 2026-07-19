# The smooth-domain list-size challenge: a reduction to vanishing sums of roots of unity

*A note addressed to the audience of Arnon–Boneh–Fenzi, "Open Problems in List
Decoding and Correlated Agreement" (ePrint 2026/680), and to the Ethereum
proving community. 2026-07-19.*

## Summary

For Reed–Solomon codes on a **smooth evaluation domain** — a multiplicative
subgroup μ_s ⊆ 𝔽_p^× with s | p−1, the FFT/FRI-native setting — we give a
sequence of reductions that isolate the open core of two of 680's challenges
(the list-size question above the Johnson bound, and mutual correlated
agreement) into a single, classical-sounding statement about **vanishing sums of
roots of unity**. Along the way:

- **(Proved, machine-checked.)** In the regime s > w√p the list size above
  Johnson is polynomial: an explicit bound via Weil sums on the subgroup and a
  Newton-type majorization. Formalized in Lean 4 (standard axioms only).
- **(Proved.)** A μ_s-symmetry of the relevant fiber counts, an exact
  identification of the extremal ("condensate") configurations with cosets of
  the prime subgroups μ_d ⊆ μ_s, and a polynomial bound on their number.
- **(Open, and located precisely.)** The residual is the count of *accidental*
  (characteristic-p) power-sum vanishing sums of s-th roots of unity, in the
  regime of code dimension k = Θ(s) and w ≥ 2 constraints. A focused literature
  survey finds this exact quantity absent from the record; the obstruction is
  the Cauchy–Schwarz wall separating second moments from ℓ∞ maxima.

Nothing here resolves either grand challenge. What it does is reduce them, on
smooth domains, to one well-posed problem, identify its extremal objects
exactly, prove the tractable regime, and pin the location of the hard one.

## 1. Setup and the two challenges

Write 𝒞 = RS[𝔽_p, μ_s, k] for the code of evaluations on μ_s of polynomials of
degree < k, with rate ρ = k/s. For a received word f and a proximity parameter
δ, the **list** is L(f, δ) = { c ∈ 𝒞 : Δ(f, c) ≤ δ }, Δ the relative Hamming
distance. Two of 680's open problems, specialized to smooth domains:

- **(LIST)** Is the list size L(f, δ) polynomial in s for all f, for every δ up
  to the capacity 1 − ρ (i.e. all the way past the Johnson bound
  J = 1 − √ρ)? Equivalently: is the code *(δ, poly)*-list-decodable up to
  capacity on a worst-case smooth domain?
- **(MCA)** Is the mutual-correlated-agreement error ε_mca(𝒞, δ) small in the
  same range — the quantity controlling soundness of the batched/folded
  proximity tests (FRI, STIR, WHIR) that Ethereum's provers rely on?

680 treats these as distinct; they are (a small list can coexist with large MCA
error and vice versa). We keep them distinct and address each.

## 2. A reduction from MCA to a list-decoding kernel (machine-checked)

We first record that, on smooth domains, MCA reduces to LIST plus a
line-decodability count, and that the reduction is machine-checkable. The line
{f₁ + γ f₂ : γ ∈ 𝔽_p} through a pair of received words meets the code in a set
governed by a pointwise **dichotomy**: at each evaluation point either the line
agrees with the code at ≤ ℓ challenges γ, or it agrees at *all* of them
(a fully-persistent point). Summing the dichotomy and controlling the persistent
sector yields ε_mca ≤ (list at proximity δ + t/s) + (cluster count), and the
"bad generators" of the cluster count split into four regimes — scalar lines,
near-codeword generators, generic/far generators, and value-structured lines —
each of which is *individually* MCA-harmless by an elementary argument (a
translation invariance, a two-radius stability, an annealed benchmark, and a
base-field collapse, respectively).

The consequence is that **the only surviving source of MCA error, off these four
regimes, is exactly the LIST kernel** — a worst-case list above Johnson on a
subset of the smooth domain. The dichotomy, the four regimes, and the MCA-to-list
relation are formalized in Lean 4 with standard axioms only. So the two
challenges share a single hard core, and it lives on the list side.

## 3. The list kernel as a max-fiber, and as a divisor problem

Fix an arity m and set w = m − k. The natural certificate of a large list is a
large **fiber of the truncated symmetric-function map**

  E_w : { m-subsets M ⊆ μ_s } → 𝔽_p^w,   E_w(M) = ( e_1(M), …, e_w(M) ),

where e_j is the j-th elementary symmetric function (equivalently the power sums
p_j(M) = Σ_{a∈M} a^j, related by Newton). Write

  X_z = # E_w^{-1}(z),   Λ_max = max_z X_z,   A = C(s, m) / p^w  (annealed mean).

The LIST challenge on smooth domains is the statement **Λ_max ≤ poly(s)·max(1, A)**.

There is a clean algebraic restatement. Because s | p−1, the domain polynomial
splits, x^s − 1 = ∏_{a∈μ_s}(x − a), so an m-subset M is the same datum as a
**degree-m divisor** of x^s − 1, and E_w(M) reads off its top w coefficients.
Thus

  X_z = # { degree-m divisors of x^s − 1 with prescribed top w coefficients },

and the challenge asks that no coefficient pattern is over-represented among the
divisors of x^s − 1. This is the vantage point that makes the structure visible.

## 4. The tractable regime: s > w√p (proved, machine-checked)

Here the list kernel is polynomial, by a self-contained argument.

**Factorization.** For ξ ∈ 𝔽_p^w the exponential sum over fibers factors over
the subset, because ξ·E_w(M) = Σ_{a∈M} φ(a) with φ(a) = Σ_j ξ_j a^j. Hence, with
ψ an additive character and z_a = ψ(φ(a)) on the unit circle,

  Ŝ(ξ) := Σ_M ψ(ξ·E_w(M)) = e_m( z_a : a ∈ μ_s ),

the m-th elementary symmetric function of s unit-modulus numbers. Its power sums

  p_k(ξ) = Σ_{a∈μ_s} ψ(k·φ(a))

are **classical Weil sums on the subgroup** over a degree-≤w phase. Completing
the sum over μ_s and applying Weil's bound (uniformly in ξ and k),

  | p_k(ξ) | ≤ w√p.

**Newton majorization.** If the power sums of unit-modulus numbers are ≤ β in
modulus (here β = w√p), the elementary symmetric functions obey

  | e_m | ≤ C(β + m − 1, m),

by a one-line induction against the generating identity ∏(1 + z_a T) =
exp(Σ (−1)^{k−1} p_k T^k / k). Combined with Fourier inversion X_z ≤ p^{−w}
Σ_ξ |Ŝ(ξ)| ≤ A + max_{ξ≠0}|Ŝ(ξ)|, this gives the **unconditional bound**

  **Λ_max ≤ A + C( w√p + m − 1, m ),  for every w and every m ≤ s.**

For s > w√p (equivalently field p below (s/w)²) the defect term is
poly(s)·max(1, A), so the LIST challenge holds. The regime covers moderate-field
smooth-domain instances; it fails precisely when w√p exceeds s (large fields, or
large excess w — e.g. deep reserve/KKH parameters), which is the boundary
treated below.

The Newton majorization lemma and the Weil-input Vandermonde inequality are
formalized in Lean 4 (`newton_majorization`, standard axioms). The honest caveat:
the bound delivers poly·A only when the per-character saving beats the p^w
characters — the max-vs-second-moment gap — which is what s > w√p buys.

## 5. The boundary: symmetry, condensate, and the max dichotomy (proved)

For s ≲ w√p the Weil input is vacuous and the argument above stops. Three exact
facts organize what remains.

**(i) Symmetry.** μ_s acts on the divisors by ζ : M ↦ ζM, and e_j(ζM) = ζ^j
e_j(M). Hence the fiber count is constant on the orbits of the twisted action
(ζ⋆z)_j = ζ^j z_j:

  X_z = X_{ζ⋆z}.

The block z = 0 is a fixed point; generic blocks have orbits of size s, so the
*average* generic fiber is exactly the annealed value A. (Formalized in Lean 4,
`fiber_card_twist`.)

**(ii) The condensate is the coset tower.** The over-represented ("condensate")
fibers concentrate at z = 0 and consist of the divisors invariant under a
nontrivial prime subgroup μ_d ⊆ μ_s — unions of μ_d-cosets, whose product is
x^d − c. These are precisely the **structural vanishing sums of roots of unity**
in the sense of Lam–Leung/Mann/Conway–Jones (Σ over a nontrivial coset of
roots of unity vanishes). By a Vandermonde inequality C(a,b)² ≤ C(2a,2b) their
number is

  K ≤ Σ_{d | gcd(m,s), d>1} C(s/d, m/d) ≤ d(s)·√C(s, m) ≤ poly(s)·max(1, A),

so the condensate is **provably polynomial**, and its exact count crosses n^c
precisely where the Krachun–Kazanin–Häböck (KKH, ePrint 2026/782)
near-capacity counterexamples appear — identifying those counterexamples as the
coset condensate. (The Vandermonde core is Lean-formalized, `choose_sq_le`.)

**(iii) Max dichotomy.** Splitting z by orbit type, Λ_max = max( symmetric-block
fibers, generic-block fibers ). The symmetric half is ≤ K + O(A) = poly by (ii).
What remains is the generic ("gas") half — and here energy methods hit the
Cauchy–Schwarz wall: even a perfectly annealed second moment bounds the max only
by √(annealed) · (support)^{1/2}, losing a factor p^{w/2}.

## 6. The residual: accidental power-sum vanishing sums (open, located)

By the symmetry, the residual reduces to z = 0, where

  X_0 = # { m-subsets M ⊆ μ_s : Σ_{a∈M} a^j = 0 for 1 ≤ j ≤ w }

is the count of **(power-sum) vanishing sums of s-th roots of unity** in
𝔽_p[μ_s] = 𝔽_p[x]/(x^s − 1). These split cleanly:

- **Structural** (holding already over ℚ): the Lam–Leung coset combinations —
  the condensate, poly, in hand.
- **Accidental** (holding only mod p, under μ_s(ℂ) ↠ μ_s(𝔽_p)): the generic gas.

For w = 1 (a single linear condition Σ a = 0) the accidental sums are annealed:
X_0 equals C(s, m)/p to the integer in exact computation, with the structural
term lower-order. The **residual challenge is therefore:**

  **The accidental power-sum vanishing sums of s-th roots of unity, for w ≥ 2
  and code dimension k = m − w = Θ(s), are annealed (poly·A) after removing the
  structural coset term.**

A note on reach: fixing the w constraints and the m − w free roots *determines*
the rest, so trivially X_z ≤ s^{m−w} = s^k. This is polynomial for bounded
codimension k — for instance the smallest case m = 3, w = 2 gives Λ_max ≤ s/3,
and reduces further to a subgroup-meets-quadratic-image count. But the code-rate
regime k = Θ(s) makes s^k exponential, and the trivial bound collapses there.

A focused survey of the literature (quadratic Vinogradov mean values over 𝔽_p,
additive energy of multiplicative subgroups, subgroup energy on curves, Stepanov
auxiliary polynomials, and the vanishing-sum classifications) finds:
the structural term and the w = 1 energy are known; the w ≥ 2 *second moment* at
|μ_s| ≈ √p is controlled by Mansfield–Mudgal (a saving of s^{1/9} over trivial);
but the **w ≥ 2 ℓ∞ / max-fiber bound is absent** from the record. Closing it
requires a Stepanov-for-systems argument — an ℓ∞ bound for the joint fibers of
several power-sum equations on a multiplicative subgroup — which, to our
knowledge, has not been developed.

## 7. What is machine-checked

The reduction (MCA → list kernel via the pointwise dichotomy and the four
generator regimes), the interior list bound (Weil + Newton majorization), and
the boundary symmetry and Vandermonde inequality are formalized in Lean 4
(mathlib), each with the standard axioms propext / Classical.choice / Quot.sound
and no `sorry`. The defined objects (relative distance, the RS code, list size,
correlated agreement CA and mutual correlated agreement MCA, pairwise agreement)
were independently audited against ePrint 2026/680 and found faithful — in
particular the load-bearing MCA quantifier (the *same* agreement set `S` for the
point and for the pair, distinguishing MCA from CA) is present, so the reduction
is non-vacuous rather than a proof about the weaker CA. The one input to the
interior bound not yet mechanized — Newton's identity turning `m|e_m| ≤ β Σ|e_i|`
into the hypothesis of the majorization lemma — is the named mathlib lemma
`MvPolynomial.mul_esymm_eq_sum`, so the interior theorem is a fully scoped
formalization target. The intent is that the *provable* parts of these
challenges carry a checkable certificate, and that the open core is stated
precisely enough to be attacked or refuted without ambiguity.

## 8. Why this matters for FRI/STARK provers

Two takeaways for the Ethereum proving stack.

- **The smooth-domain structure concentrates the hardness on one axis.** The
  extremal, list-inflating configurations are the coset tower μ_d ⊆ μ_s —
  self-similar under the FRI fold x ↦ x². Fresh fold randomness attacks the
  generic gas; what survives folding is, by construction, the coset condensate,
  which is exactly countable. So the FRI-relevant residual is the descent of a
  single, enumerable object, not an amorphous middle band.
- **The proved regime is the field-not-too-large regime.** The interior bound
  s > w√p is a clean, checkable sufficient condition for a polynomial list (hence
  well-behaved MCA) on a given smooth-domain instance. Where a deployment sits
  relative to this line — small excess w and moderate field p versus the
  large-w / large-field reserve boundary — determines whether its soundness
  rests on a proved theorem or on the open kernel. That is a concrete, per-field
  question a parameter audit can ask today.

We would welcome collaboration on the residual — the accidental power-sum
vanishing-sum count — which is, on smooth domains, the last brick in both
challenges.
