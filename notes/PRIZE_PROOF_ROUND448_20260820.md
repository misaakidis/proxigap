# PRIZE ROUND 448 — O1 without combinatorics: binding by the product formula, and O1 merges with O2 at Kronecker

**2026-08-20. Analytical** (user directive: rethink O1 non-combinatorially; everything
elementary). O1 restated as three mechanism-statements — separation, Kronecker, recursion — with
no lists, no casework, no transfer matrices; and the rethink merges O1 with O2.

---

## 1. The elementary engine

A fake opening of a commitment is an object *small everywhere*; the elementary impossibility is
the **product formula** (Liouville) and its unit form, **Kronecker's theorem**: an algebraic
integer whose conjugates all have absolute value 1 is a root of unity. Heights and periodicity —
no combinatorial content.

## 2. O1 in three statements

**E1 — Separation `[route; 𝔮-side from B3/B21/B42]`.** The certificate's Newton polygon
separates tree levels strictly — a level's discrepancy has a leading 𝔮-term no deeper level can
reach — except on the **valuation-neutral locus**. Where E1 holds, binding is pure ultrametric
arithmetic: the first discrepancy survives to the root; no collision. One polygon, no lists.

**E2 — Kronecker `[P]`.** The 2-move costs a 2-layer; the ε-move costs `u^{h/2}`; cell surgery
costs at its window scale; **only rotations cost nothing anywhere**, because the only units of
`ℤ[ζ]` flat at every archimedean place are the roots of unity (Kronecker):
> **symmetries are exactly the valuation-neutral moves; binding is the product formula.**

**E3 — Recursion, not lists `[route]`.** On the tie locus (where separation fails), the tie *is*
a smaller instance — descent (B54b), quotient (B44), surgery (B57) all renormalize. The census
obeys a **closed recursion** `census(n) = orbit-count(n) + f(census(n/2))`, evaluated exactly to
a trivial base: the "dual-numeral list" is generated, never enumerated.

## 3. The bridge, and the merger of O1 and O2

E2 is proved; E1's 𝔮-side is the antichain in polygon form. The remaining content is the
**bridge**: a collision forces its intermediate ratios to be neutral **at the archimedean places
too** — flatness at ∞. That statement is C4's equality case — the spectral-flatness /
perfect-sequence regime — i.e. **K3's boundary**. Hence:

> **O1 and O2 converge on one elementary question**: *a bounded algebraic object,
> valuation-neutral at every place, is torsion.* Kronecker is the proved core; the open content
> — for the collision law and the clean-prime question alike — is that the hypotheses (a
> collision; an accident at the floor) force full neutrality. One question, two doors.

This also explains, at last, why the same flatness object kept surfacing (R404's weight-floor
equality, R405's circulant-Hadamard, C4's fence): it is the single membrane between the proved
chain and the prize.

## 4. Status ledger for the E-form

```
E2 (Kronecker)                                    [P — classical]
E1, 𝔮-side (polygon separation off ties)          [route; ingredients B3/B21/B42 proved]
E1, ∞-side (the bridge: collisions force
             archimedean neutrality)              [O — THE open content, = C4-equality/K3
                                                   boundary; the flatness problem]
E3 (the census recursion)                         [route; every tie mechanism renormalizes —
                                                   B44/B54/B57 proved individually]
```

The combinatorial form of O1 (lists, casework, matrices) remains valid as a fallback and as the
machine-check harness; the E-form is the paper-grade formulation.

## 5. Owed

(i) Write E1's polygon once, precisely (the certificate's Newton polygon in the bigrading
`(r, u)` of B53 — finite data); (ii) state the flatness problem as a standalone conjecture with
both doors (collision / accident) as corollaries; (iii) E3's recursion written as one displayed
equation; (iv) standing machine queue (all prior tests double as E-form tests: fibres = orbits ⟺
E1+E2; multiplicities = recursion terms ⟺ E3).

## Fences

E2 is classical and proved. E1/E3 are routes assembled from proved parts; the ∞-side bridge is
the single open membrane, honestly the same one C4 already fenced. Nothing combinatorial is
*needed* in the E-form; nothing is *closed* by it either. **The prize is not proved.**
