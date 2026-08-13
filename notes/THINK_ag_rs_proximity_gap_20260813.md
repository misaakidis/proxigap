# Thoughts: an algebraic-geometry solution of the RS proximity-gap problem

**2026-08-13.** After the fetch (`notes/LITREVIEW_20260813_stepanov_novelty.md`) and the
identification (`notes/AG_KNOTS_GRIDS_ULTRAMETRIC_20260813.md` §1). Not a theorem. The
question is whether the AG language names a *proof*, or only a *problem*.

---

## 0. Two AG layers that should not be mixed

Reed–Solomon codes are AG codes in the textbook sense: `L((k−1)∞)` on `ℙ¹`, Singleton =
Bézout, dual = residues, Guruswami–Sudan = a curve of bidegree `(1, k)` on the ruled
surface `ℙ¹ × ℙ¹`. That layer is **settled mathematics** and it already explains everything
the literature *proves* about proximity gaps: unique decoding, Johnson, the
Berlekamp–Welch / GS analysis over `𝔽_q(Z)` in BCI⁺20 and BCH⁺25. It does **not** explain
the open strip. Past Johnson, BCH⁺25 Theorem 1.9 is explicit: proximity-gap progress
*requires* list-decoding progress, and list-decoding past Johnson is a point-count on an
explicit complete intersection, not a Riemann–Roch computation.

The layer that matters for the prize is different:

> counting `n`-torsion configurations of `𝔾_m` on the gap variety
> `V^{gap} ⊂ 𝔾_m^j` (equivalently `Sym^j 𝔸¹`) cut out by the top `h` power-sum / Vieta
> coordinates.

That is a **finite-field unlikely-intersections** problem, not a Goppa-code problem. The
two share a curve (`ℙ¹`) and a torus (`𝔾_m`), and that is almost all they share. A solution
that quotes Riemann–Roch or the Weil bound on a high-genus cover is working in the first
layer, and will hit the same `√p` wall the Fourier mechanism already hit.

---

## 1. What the fetch changed about the identification

The identification itself survived. Three things that were remembered as theorems did not.

- The two-variable `h = 1` case is Garcia–Voloch / Heath-Brown–Konyagin, **Stepanov**,
  pointwise, unconditional, valid at `|H| = p^{0.078}`. That is a real third mechanism: no
  additive floor, no archimedean budget. The name “Vyugin–Shkredov” was one paper too late.
- The energy exponent `5/2` is HBK and is **sharp at `|H| ∼ p^{2/3}`**, not at our `ε`. The
  Shkredov-school improvement (`49/20` at `|H| ≤ √p`) is incidence geometry on top of
  Stepanov, still `h = 1` in the additive-energy sense, still a polynomial gap to annealed.
- **Nobody has a theorem past curves.** Corvaja–Zannier is the correct `H × H` on a curve
  result (hyper-Wronskian, not Stepanov). Konyagin–Shparlinski–Vyugin’s “systems” are
  scalings of *one* bivariate polynomial. Leitner’s char-`p` Zilber–Pink is a *conjecture*
  for curves in `𝔾_m^n`, proved for `n = 3`, and the naive Manin–Mumford statement is
  **false** in char `p` (`x + y = 1` has infinitely many torsion solutions).

So: the AG language is the right language, the third mechanism is real, and the theorem we
would need — a pointwise bound for `H^j ∩ V` at `codim V = h > 1` in the small-subgroup
regime — **does not exist**. An “AG solution” of the proximity-gap problem is a *new*
theorem in that family, not a citation.

That is the honest status. It is also the most useful status: it tells us exactly which
hypotheses a proof has to manufacture, and which ones the literature already knows how to
fail.

---

## 2. The degree wall, and why a generic AG attack dies at our parameters

Every published Stepanov / CZ bound for `H × H` on a curve `X` of degree `D` has the shape

```text
    # (H × H ∩ X)  ≪  D^{O(1)} |H|^{2/3}   or   D^{O(1)} |H|^2 / p.
```

The `|H|^{2/3}` saving is the whole content of the third mechanism. The `D^{O(1)}` is
lethal. Our gap equations, written in elementary symmetric (or power-sum) coordinates, are
of degree `j = Θ(n) = Θ(|H|)` once one eliminates. Substituting `D ∼ |H|` makes the bound
worse than trivial. This is the same coincidence that killed Cochrane–Pinner, Weil, and
Deligne/Katz at `n ∼ √p`, now appearing as a **degree explosion** rather than as a
square-root cancellation.

Two ways the literature avoids this, neither of which we have for free:

1. **Bounded degree.** CZ and Makarychev–Vyugin are theorems about a *fixed* curve, or a
   bounded-degree family. Our `V^{gap}` depends on `h` and `j` and grows with `n`.
2. **One variable, several conditions.** Vyugin’s `{x : f_i(x) ∈ H for all i}` is a
   0-dimensional complete intersection in `𝔸¹`. The degree still sits in the range
   restriction `|H| < p^{1 − 1/(2n−1)}`, and the output is a bound on a single `x`, not on
   a `j`-set.

The AG solution therefore cannot be “run Stepanov on `V^{gap}`.” It has to *reduce the
degree* before Stepanov is applied, or replace the ambient `𝔾_m^j` by something whose
degree does not grow with `j`.

---

## 3. What we have that a generic variety does not

Three structural facts, all already in the corpus, none used by the subgroup-curve papers:

**Fold self-similarity.** The evaluation domain is `μ_{2^b}`, the 2-adic tree. Squaring
`μ_{2^v} → μ_{2^{v−1}}` is a group homomorphism with kernel `{±1}`, and it sends solutions
of `Φ_h` to solutions of a folded `Φ_{h'}`. This is an **endomorphism of the ambient torus
compatible with the equations**. Generic `V ⊂ 𝔾_m^j` has no such map. A Stepanov argument
that used `x ↦ x^2` to cut degree in half each time would be using the one handle the
literature does not have. The missing analysis is exactly the fold-balance lemma named in
`TRANSVERSALITY_attack` §2: without control of how mass splits under the fold, descent
does not move the height bite, and it will not move a Stepanov degree either.

**The equations are symmetric.** `V^{gap}` is `S_j`-invariant (Newton / Vieta). The object
is a point of `Sym^j H`, not of `H^j`. Working on the quotient does not by itself drop
degree — the power-sum map `Φ_h : Sym^j 𝔾_m → 𝔸^h` still has fibres of degree exponential
in `j` — but it does mean that an auxiliary polynomial can be taken symmetric, which is
the Stepanov analogue of “average over Galois.” Worth building in from the start; the
published arguments work with ordered pairs `(x, y) ∈ H × H`.

**The crystal is a subtorus, computed exactly.** Theorem A is Laurent for this specific
`V`, with an explicit list of components. Every CZ / Leitner hypothesis of the form “not a
torsion-coset translate” is, for us, a **proved complement**: we know the degenerate locus,
we can delete it, and the remainder is the variety to which a transversality statement
should apply. That is a better setup than the generic “assume multiplicative independence
of `u, v`.” It does not produce a bound; it produces a well-posed remainder.

The ultrametric restatement (crystal = clopen) is the same fact in the other language.
Stepanov, written ultrametrically, is: an auxiliary function with high-order vanishing on
the non-clopen locus. I do not know a published argument that uses the ball filtration of
`μ_{2^b}` as the vanishing order. That would be the natural hybrid of Stepanov with the
fold.

---

## 4. Shapes of a proof that could actually work

I see four, in decreasing order of how much I believe them.

### 4.1 Folded Stepanov (the one I would try)

Run the auxiliary-polynomial construction not on `H = μ_n` but on a single fold-level
`μ_M` with `M` small enough that the effective degree is `≪ |μ_M|^{c}`. The gap condition
`Φ_h(A) = 0` for `h < M` is *identically* the crystal at that level; the open strip is
about `h` just below the capacity-scale, which after `ℓ` folds is a small-`h'` problem on a
small subgroup — and **small subgroup is where Stepanov is strongest**.

The obstruction is quantitative: after `ℓ` folds one has a subgroup of size `n / 2^ℓ` and
a residual degree that depends on how balanced the folded coefficients are. If the
fold-balance lemma holds, degree drops with `ℓ` and at some depth Stepanov’s `|G|^{2/3}`
beats the remaining trivial bound. If it fails, one is doing Stepanov on an unbalanced
polynomial of degree still `Θ(|G|)`, which is the degree wall again.

This is the same interlocking as the Fourier/height hybrid, with Stepanov in place of
height at small depth. I would rather have Stepanov at the bottom than height: height is
scale-invariant under the fold (already computed), Stepanov is not — its saving is a power
of `|G|`, and `|G|` shrinks.

### 4.2 Slice to a curve, then CZ

Fix `j − 2` coordinates in `H` and view `V^{gap}` as a curve in the remaining `𝔾_m^2`.
Corvaja–Zannier applies, *if* the slice is irreducible and not a subtorus translate, and
*if* the bidegree stays bounded. For a generic slice the bidegree is still `Θ(j)`, so this
fails for the same reason as §2. It could work for a **special** slice that the fold or the
crystal recommends — e.g. pairing antipodes, or restricting to a coset of `μ_M`. That is a
finite check at small `M`, not a proof, unless the special slice can be shown to capture
the excess.

I do not expect a generic-slice argument to close the strip. I do expect it to give a
second proof of the two-variable `h = 1` case we already have, which is useful only as a
sanity check that CZ and GV/HBK agree on our variety.

### 4.3 A char-`p` Laurent theorem for this `V`, effective

Leitner’s conjecture, specialised to `V^{gap}` and to the subgroup `μ_n ⊂ 𝔽_p^×` rather
than to all of `𝔽̄_p^×`, *is* the transversality principle. Proving it for this `V` would
be a genuine AG solution of the qualitative half (no excess components). It would **not**
by itself give the quantitative large-deviation bound the prize needs: “finitely many
unexplained points” over `𝔽̄_p` can still be `exp(c n)` points over `𝔽_p`. The prize is a
count, not a finiteness theorem.

The value of this route is as a **structure theorem** on the strip: if one can prove that
every 𝔽_p-point of `V^{gap} ∩ H^j` lies in a crystal component or in a Galois orbit of
size `≥ p^c`, the height mechanism (resultant) finishes the count. That is a hybrid
Stepanov-does-structure / height-does-count, and it is closer to how CZ is actually used
in the Markoff-mod-`p` papers (Konyagin–Shparlinski–Vyugin) than to a pure point-count.

### 4.4 Incidence geometry in the moment space

`Φ_h : H^j → 𝔽_p^h` is an incidence problem between `j`-tuples and a point. Rudnev-type
bounds already improve energy (`h` corresponding to 1). Extending them to `h > 1` is the
finite-field Vinogradov problem with variables in `H`. Mansfield–Mudgal do `h = 2` for
*arbitrary* sparse `A` and lose to the subgroup-specific records. I do not think incidence
geometry, as currently packaged, respects the fold or the torus structure; it would treat
`μ_n` as a generic set of size `n`. That is the wrong axiom. Listed for completeness; I
would not start here.

---

## 5. What this is *not*

It is not a proximity-gap theorem in the BCI⁺20 sense. Those theorems are about affine
lines in `𝔽_q^n` and decoding over `𝔽_q(Z)`. An AG solution of the kind above would bound
the number of smooth-domain RS words at a given distance from a received word — i.e. the
**list-size / fibre** side — which by BCH⁺25 Theorem 1.9 is the prerequisite for moving
proximity gaps past Johnson, and which is exactly the object KKH and CS25 attack from the
other direction.

It is also not a disproof of CS25’s modified conjectures. Those conjectures live below
`r_E` with error `poly(n)/q`. A successful count of `V^{gap} ∩ H^j` at the crystal scale
would *support* a form of those conjectures on smooth domains, or produce an explicit
counterexample of type (a) if the count is larger than crystal. The literature does not
contain that counterexample; novelty of (a)/(b) survived the fetch. The AG route is how
one would *decide* (a), not a substitute for writing (a) down.

---

## 6. Verdict

The algebraic geometry of the problem is the right geometry. The third mechanism is real
and already nontrivial at our smallest cell. There is no published theorem that turns
that mechanism into a bound on the open strip, and the obstruction is named: **degree**.
The one feature of our variety that could break the obstruction is the fold, which is
also the named missing lemma of the Fourier/height hybrid. I would treat “AG solution”
and “fold-balance lemma” as the same research project written in two dictionaries — Stepanov
on a small folded subgroup versus height on a balanced folded coefficient vector — and I
would not spend a round trying to cite our way past `h = 1`.
