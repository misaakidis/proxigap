# The Runge–Lenz caution, answered structurally

*2026-07-21. Sweep #33 raised the strongest objection to our central diagnosis: physics
"accidental degeneracy" has repeatedly turned out to be **hidden symmetry** (Coulomb `n²` →
Runge–Lenz → `SO(4)`), so our claim that the gas is structureless has a poor historical pedigree.
I gave that a one-line hedge. It deserves better. **There is a structural disanalogy that largely
answers it — and a residual gap where it still bites.***

---

## 1. The disanalogy: our symmetry classification is provably complete

In the Coulomb problem the *apparent* symmetry group (`SO(3)`, giving `2l+1`) was **smaller than
the actual one** (`SO(4)`, giving `n²`). The "accident" was a failure to see the full group.

Our situation is structurally different:

> **The characteristic-zero classification is complete and Lean-verified.** Collisions in char 0
> are *exactly* the `μ_{d₀}`-coset exchanges (`Proxigap/CharZeroGeneral.lean`, general `(m,w)`,
> 0 sorry). There is no larger group to discover in char 0 — the classification is not "the best
> we could find", it is a theorem.

So all symmetry-explicable collisions are **already accounted for**, and the gas is *defined* as
the residue after a provably complete symmetry classification. That is the opposite of the Coulomb
situation, where the classification was incomplete and the residue was the unexplained part of an
unfinished job.

## 2. Reduction mod `p` cannot *create* symmetry

The remaining possibility is a symmetry existing mod `p` but not in char 0. Enumerate what could
act:

| candidate | status mod `p` |
|---|---|
| `μ_n` dilation `M ↦ cM` | exists — **and exists in char 0 too**, already used (orbits) |
| complement duality `m ↔ n−m`, `z ↔ −z` | exists — **char 0 too**, already used **[THM]** |
| Galois `(ℤ/n)^×`, `a ↦ a^k` | acts on `μ_n` but permutes constraint indices `j ↦ kj`, so it does **not preserve `{1,…,w}`** — not a symmetry of *our* problem |
| field automorphisms `Aut(𝔽_p)` | **trivial** — `𝔽_p` is prime |
| Frobenius `x ↦ x^p` | **trivial on `𝔽_p`** |

> **The symmetry group mod `p` is the same as in char 0.** Specialisation can create *coincidences*
> — two distinct characteristic-zero objects becoming equal — but it cannot enlarge the
> automorphism group. And a coincidence with no group behind it is precisely what we have been
> calling an **accident**.

Note this is `THE_ROOT.md` read in the other direction: reduction mod `p` **loses** symmetry
(Frobenius trivial, rank `φ(n) → 1`). Losing symmetry is what *permits* extra degeneracy; it does
not supply a new group to explain it.

## 3. The measurement that discriminates

Hidden symmetry characteristically produces **structured multiplicity** — degenerate levels, tower
structure, higher-order vanishing. Measured, on `1046` accidents across `7` primes, exactly:

```
    v_𝔭(F₁) = 1,   v_p(N F₁) = 1,   #vanish = 1     for ALL accidents
```

**every accident is a simple, Galois-isolated zero**, flat, with **zero jumps down the tower**
(`accident_valuation_profiles.md`). The corpus also records the sporadics' **multiplier group is
trivial** (`difference_set_nonexistence.md`, `n=128`, three primes).

> Simple isolated zeros with trivial multiplier group and no tower structure is close to the
> *cleanest possible* signature of "no hidden symmetry". A Runge–Lenz-type conserved quantity would
> be expected to show up as multiplicity or as a tower, and there is none — `1046/1046`.

## 4. Where the objection still bites

One gap, and it is real. **Runge–Lenz is a symmetry of the *dynamics*, not of space.** It acts on
trajectories, not on the configuration manifold. Our problem has no dynamics, so the analogue
would be:

> a bijection of a fibre to itself **not induced by any map of the domain `μ_n`**.

Sections 2–3 rule out symmetries *of the domain*. They do **not** rule out such a fibre-intrinsic
structure, and I cannot exclude it abstractly. We already possess one non-domain bijection — the
fold `M ↔ (M², d)` **[THM]** — which is a genuine structural map that is not a domain symmetry, so
objects of that type demonstrably exist here.

**What would settle it:** find any bijection acting on fibres, not induced by `μ_n`, that
preserves the syndrome. The fold does not (it changes the level). Nothing else in the corpus does.

> **⚠ CLOSED EMPIRICALLY (`no_fibre_structure.md`).** Measured at `n=32`: collision partners are
> statistically **indistinguishable from random pairs** — mean distance `4.90` vs `4.88`,
> at-minimum fraction `5.7%` vs `5.73%`, and `0/800` related by dilation or by a group
> automorphism. So the accidents are structureless not merely individually but **pairwise**. Every
> natural candidate for a fibre-intrinsic relation is negative; only the unfalsifiable remainder
> (some *other* kind of structure) survives.

## 5. Net

- **The Coulomb analogy largely fails**, for a specific reason: there the symmetry group was
  *larger than apparent*; here the char-0 classification is **provably complete** (Lean), so the
  symmetry explanation is exhausted before the gas is even defined.
- **Reduction mod `p` cannot enlarge the symmetry group** — dilation and complement duality exist
  in both characteristics, Galois does not preserve the constraint set, and `Aut(𝔽_p)` is trivial.
  Specialisation makes coincidences, not symmetries; a coincidence without a group *is* an
  accident.
- **[MEASURED, 1046/1046]** every accident is a simple, Galois-isolated zero with no tower
  structure, and the multiplier group is trivial — the cleanest available negative signature.
- **Residual gap:** a fibre-intrinsic structure not induced by a domain map is not excluded, and
  the fold proves such objects exist in this problem. That is the honest form of the caution, and
  it is narrower than "accidents usually turn out to be symmetry".
