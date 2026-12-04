# The mechanism: Riemann–Roch on the polygon, priced by the torus (2026-12-04)

One statement of what the repository now knows about the MCA answer point of Reed–Solomon codes on smooth domains:
the mechanism, the theorem it gives, what is proved, and the hypothesis that remains. It consolidates round note
§§347–365 and supersedes `CONDITIONAL_SAFETY_20261202.md` (retracted in its §9) and the answer-point reading of
`NYQUIST_LEMMA_20261202.md`. Tags as in `AGENTS.md`. **The prize is not proved.**

## 0. Setting

`C = RS[F, G, k]`, where the domain `G` is a finite subgroup of a torus over `F`: `μ_n ⊂ F^*` (multiplicative), or an
additive `F_2`-subspace. `n = |G|`. A line `(u, v)` is bad at `γ` on a support `T ⊂ G`, `|T| = k + a` (rung `a`), when
`u + γv` agrees with a codeword on `T` and `v` does not. Safety at rung `a` means at most `B = ε*|F|` distinct bad
challenges on every line. A fibration is a surjective group map `π: G → G/H` with kernel `H` of order `M`, written
`x ↦ x^M` multiplicatively or `x ↦ L_H(x)` (subspace polynomial) additively. Its labels are `G/H`, of size `L = n/M`.

## 1. The theorem

**(A) Attack `[P]`.** For every fibration with `M | k` there is a line with more than `B` distinct bad challenges at
rung `3M − 1`, provided one class of `N = k/M + 2` labels with fixed group law holds more than `B` subsets, i.e.
`C(L − 1, N)/L > B`. Prescribing `t` further coefficients, at `log₂ |F_coef|` bits each, raises the rung to
`M(t + 3) − 1`.

- BLS12-381, rates `1/2, 1/4, 1/8`: rung 12287, so `δ* ≤ 1/2 − 12287/2^{20} = 0.488282` (§349). Rate `1/16`: 6143.
- better.codes `koalaIRS12`: rung 8703, their Lean-checked record (§361).
- better.codes binary profile: rung 49151 predicted, 119.54 bits against the current 128.00 (§361). The additive
  construction is checked exactly in `GF(2^{20})`.

**(B) Safety, conditional.** Assume (G) and (I) of §4. Then every line has at most `B` bad challenges at rung `3M_c`,
where `M_c` is the largest fibre size admitted by (A). For BLS12-381 at rates `1/2, 1/4, 1/8` the answer point is

> **`a* = 12288`, `δ* = 1/2 − 3/256 = 0.48828125`.**

## 2. The mechanism

1. **Badness is too many zeros.** `T` is bad at `γ` iff a member of the linear system `\{u + γv − c : c ∈ C\}`
   vanishes on `T`. By the residue formula (§351) the conditions are residues of the line's rational functions at
   their poles. Only the values of the locator `V_T` at those poles, and its jets there, enter.
2. **Zeros come from three sources** (dimension counting on `ℙ¹`): the dimension of the system, its base points,
   and zeros bought by conditions.
3. **Symmetry multiplies.** On a fibration every zero becomes an `H`-coset, so everything is scaled by `M`. The
   core (base points, `M − 1` points of degree slack) and the challenge's own root (the pole `α`) are free.
4. **The torus prices.** A condition costs `log₂` of the smallest coset of a subgroup of the torus that holds its
   values (§364). The group law of the domain is cheap: the product of labels on `μ_n`, the sum on subspaces.
   Its values lie in `G/H`, costing `log₂ L` (§361). A generic condition costs `log₂ |F|`. So the rung is
   `M·(\text{blocks}) − 1`, with blocks = core + pole + group law + paid coefficients, and the answer point is the
   optimum of this economy against the budget `log₂(ε|F|)`.

The prime enters only through the subgroup lattice of its torus (the factors of `|F| − 1`, or `|F| + 1` for circle
domains): its 2-part carries the domain and the one cheap block, and its odd part is where every other condition
pays full price.

## 3. What is proved

| step | statement | tag | where |
|---|---|---|---|
| orbit pencil | the multiplicative attack at rung `3M − 1`, distinctness by averaging over `α` | `[P]` | §349 |
| additive pencil | the same with equal sums, degree drop at `∞` | `[P]`+`[T]` | §361 |
| residue formula | `D_j(U, F)` is a sum of residues; poles give fixed (confluent) Vandermonde columns | `[P]` | §351 |
| core reduction | for orbit-type lines `u = R·F_1(x^M)`, full rung `M(b′+1) − 1` equals label rung `b′` | `[P]` | §351 |
| pricing, all pole orders | with `Q` poles counted with multiplicity (including `∞` beyond the code): `Q ≤ b′` gives at most one challenge; otherwise bad `U` pay `≥ b′ − 2` field-valued conditions per group-law class, for non-degenerate lines | `[P]`+`[T]` | §§351, 365 |
| curve shape | with minimal poles the bad pole values lie on a Möbius graph through the origin; the half-turn hyperbola never does | `[P]` | §360 |
| symmetric census | dihedral dependencies are exact; above rung 12287 the largest symmetric family is `2^{123.1}`, 3.73 bits under the BLS budget | `[P]` | §360 |
| characteristic-0 structure | sporadic configurations are arc-permutation identities fixed at a small horizon (Poonen–Rubinstein, descent through the fold) | `[P]`+`[T]` | §§347–349 of this round, `SPORADICS_AS_LOCAL_SYMMETRY_20261203.md` |
| the prime at low level | no accidents up to level 128 (norm); at most one per Galois orbit at 256 | `[P]` | §§347–348 |
| measured | no fourth block at the label horizon; generic pole energy exactly `#U` at `L ≤ 64`; butterfly-loss accidents at chance rate at levels 128 and 256; coherence only for the group law and degenerate configurations | `[T]`+`[M]` | §§350, 360, 363, 364 |

## 4. The two hypotheses

**(G) Geometric completeness.** The pricing lemma is proved for orbit-type lines (`u, v` of the form `R·F(x^M)`).
It remains to show:

- ~~that lines of polyphase rank above 1, which hear more rows (§312), pay at least as much~~ — **proved in §366**:
  after normalising on the defect, any line is dominated per defect by a rank-1 label line;
- that supports not built from fibres (spread supports, the births of the old (H1)) pay the full price. A spread
  support has no coset structure, so the dimension count gives one zero per condition and the census is the
  counting threshold, about `n/log₂ |F|`. What is missing is the proof that no hidden cheap condition exists there.
- **Reformulated in §§375–376.** Around one witness, the colours of neighbours with few lost fibres are bounded
  (§375: a root budget of `M − 1`, at most `2^{58.35}` colours per pivot). Globally, every line is a Hankel pencil
  `H_u + γH_v` whose bad set is the split locators on its Kronecker scroll inside a flat `Π` (§376, `[P]`). The attack
  is flat (`D = 1`): every split locator in `Π` is bad, and the group law is one linear condition on locators. (G2)
  becomes the scroll conjecture, *curvature never helps*. After it, safety is a line-free count of split locators in
  a linear space, which is what the block economy and (I) price.
- **Corrected in §377 `[X]`.** Curvature of the whole pencil is the wrong invariant. A curved line can be flat on a
  fold flat, and there it carries the whole Nyquist family. The target is now *restricted flatness*: apart from
  `poly(n)` local colours, every colour lies on a flat restriction to a cheap flat (fold flats, dihedral quotients,
  group-law hyperplanes), where all split locators are bad.
- **Proved in §378 for every line.** Witnesses split into heard-row classes. A class with two or more colours needs
  `⌊a/M⌋ − 1` linear conditions on its locators inside every fold hull. Rich classes of minimal codimension are
  unique per core. The conditions are pole-value relations, with the group law as the poles `{0, ∞}`. What is left
  of (G) is the births (split locators on the generic witness scroll) and the local families.
- **§379.** `r − 1` is fully smooth, and two-label (cyclotomic) pole conditions have no torus coherence at `r`. So
  (I) reduces to its energy form: no excess collisions of pole-value subset products in the full torus.
- **§380, the mechanism in one line.** A family costs (its rung measured in its Lüroth hull `F(g)`) − 1 linear
  conditions. Lüroth guarantees that every intermediate field is `F(g)`, and the domain admits only those `g` whose
  fibres lie in it: powers, dihedral twists, subspace polynomials. The torus waives only the group law, and
  collisions are roots of swap polynomials. Tight on every family tested.

**(I) Incoherence.** For every pole `α ∈ F`, the shifted labels `α − y` (`y ∈ G/H`) have no unexpectedly short
multiplicative relations modulo small subgroups of the torus, beyond those forced by the dihedral symmetry. The
equivalent forms are:

- energy: the subset-product map has energy about `#U`;
- coherence: no condition other than the group law has values in a small torus coset;
- Conjecture B of §360.

Under (I), Parseval bounds the generic bad subsets by about `√#U = 2^{121.3}`, 5.5 bits under the BLS budget at
rung 12288.

**Why (I) is the irreducible arithmetic input `[D]`.** The budget `ε|F| ≈ √|F|` is the size of the Weil error term,
so no Riemann-hypothesis or positivity argument over `F` can decide it. The relation lattice depends on the
adversary's pole `α`, so per-prime enumeration (which certified (★′)) does not apply. (I) is of the same type as O3
and (★′): a short-vector statement in a relation lattice. The evidence is exact up to level 128 (norms), averaged
at 256 (§348), and measured at chance rate beyond (§§360, 363).

## 5. What this replaces

- The answer point 8193, the conditional safety theorem built on it, and the Nyquist answer-point reading are
  retracted (§349). The Nyquist lemma itself stands, as a statement about full comb families.
- (H2) on the layer-one doubles (§347) stays true, but it is a bound on one family, not on the census.
- The prime-side work (§§347–348, 363–364) is now the evidence for (I).

## 6. Next steps

1. ~~Prove (G) for polyphase rank above 1~~ — done (§366). Remaining in (G): the sum over different defects and
   supports with fewer than `a/M` full fibres.
2. Prove (G) for spread supports: no hidden cheap condition without coset structure. Since §376 the target is the
   scroll conjecture: a curved Kronecker pencil (`D ≥ 2`) keeps at most an `r^{−(D−1)}` share of the split locators
   in its flat, up to `poly(n)` and the dimension count. Since §377 (which retracts that form) the target is restricted
   flatness: classify the flats `Φ` on which a line's restricted Hankel pencil can be flat, and count their split
   locators.
3. Attack (I) through the Stickelberger factorisation of `𝔭` (Jacobi sums, already in the repo). Coherent
   conditions should be exactly those whose residue symbols are products of Jacobi sums trivial on the labels.
4. Optionally, turn the binary prediction into a Lean upper certificate (the KoalaBear `OrbitPencil.lean` is the
   template).

The prize is not proved.
