# THE PRIZE — ROUND 293 (analytic): the owed items of R292, delivered — **S2 is the quantitative unavoidability of the discriminant** (`Q` counts exactly the *non-reduced* members of the zero locus — divisors with one doubled node — so the memory lemma reads: *a hyperplane section of the divisor variety must meet the discriminant at rate `(m{-}1)/n` of its determination mass*); the zero locus is **conic-ruled from every face** (through each `(m{-}2)`-set `B`, the completions of `B` in `Z` trace exactly the `μ_n`-points of one `(1,1)`-conic — the graph of `σ_B`; the incidence condition `γ-β(y{+}y')+αyy' = 0` *is* `Λ(P_{B+y+y'}) = 0`); **293-A: the chirality tolerance is `(m{-}2)/n ≈ 48.8\%`** — the dihedral sector survives up to *half* the inversion mass being loaded on nonsquare centres, so the chirality sub-lemma is soft; the **deficit ledger** — the three unpaid sectors (nonsquare-beyond-tolerance, accidents, diffuse) named with what each needs, the full-loading case closed by 292-A's rigidity and the *stability* of that rigidity identified as the real open sub-problem; and the **joint induction `J(\ell, r)` written as one scheme**, descending two degrees per step on the fold's schedule, **with R275's exhaustive results as its verified base floors**

**2026-08-18.** Analytic. Delivering R292's three owed items, plus one reading that upgrades the
statement's geometry.

---

## 1. S2 is a discriminant statement

An `A` counted by `Q` is `A = B∪\{x\}` with `Λ\big((z-x)^2P_B\big) = 0`: the degree-`m` divisor
`(z-x)^2P_B` — **supported on `μ_n`, with exactly one doubled node** — lies in the zero locus. So:

> `Q \;=\; \#\big\{\text{non-reduced degree-}m\text{ divisors on } μ_n \text{ in } Z_m(Λ)\text{ with one double point}\big\}` — **`Q` is the zero locus's intersection with the discriminant** (the confluent boundary of the divisor variety, the Veronese-tangent locus of R279's degenerate conic).

> ### **S2, geometrically: a hyperplane section of `\mathrm{Sym}^m(μ_n)` must meet the discriminant at rate `(m{-}1)/n` of its determination mass.** Over `ℂ`, a hyperplane in `ℙ^m` *must* meet the discriminant hypersurface (ampleness); S2 is the finite, quantitative form — the boundary cannot be avoided in proportion. The memory lemma, the tap collision, the LARS tie and the double point were always this one sentence.

## 2. The zero locus is conic-ruled from every face

The incidence condition of R292 (`γ - β(y+y') + αyy' = 0`) is *identically*
`Λ(P_{B+y+y'}) = 0`. So for **every** `(m{-}2)`-set `B`:

> the completions of `B` inside `Z_m(Λ)` are exactly the `(μ_n{\times}μ_n)`-points of **one
> `(1,1)`-conic**, the graph of `σ_B`. **`Z_m(Λ)` is conic-ruled from every codimension-2 face**,
> for every `Λ` — this is automatic structure, and all the information sits in *how the conic
> varies with the face*, i.e. in the map `Ψ_Λ : B \mapsto (α{:}β{:}γ)`. (The finite-geometry rhyme —
> Segre's "every oval is a conic" — is a rhyme only: here the sections are conics for free.)

## 3. Theorem 293-A: the chirality tolerance is `(m-2)/n`

For the dihedral sector (fibres of `Ψ` over the `n` inversion points), write `S` and `N` for the
fibre mass over square and nonsquare centres, `t := \frac{n-m+2}{n}` (the incidence rate per
inversion). The sector's deficit is non-negative iff `2S ≥ t(S+N)` (idealised fix `= 2` per square
centre), i.e.

> ### `\dfrac{N-S}{N+S} \;≤\; 1-t \;=\; \dfrac{m-2}{n}` — at the prize, **bias up to `48.8\%` of the inversion mass is tolerable.** The chirality sum does not need to vanish; it needs to not be *catastrophically* biased. The sub-lemma is soft — half the strength of a cancellation statement suffices.

*(Fence inside the fence: "fix `= 2`" ignores roots landing inside `B`; 291-B showed that
correction is size-`\tfrac12` and that the exact ledger still lands on equality for the phase
family — the tolerance above is the idealised shape, and the exact version must carry the
root-membership term, which tightens `t` but not the softness conclusion.)*

## 4. The deficit ledger

Write `\Delta := \sum_B\mathrm{fix} - \frac1n\sum_Bκ` (S2 ⟺ `\Delta ≥ 0`) and split `B`-space by
where `Ψ(B)` lands:

| sector | its κ-mass | its fix | deficit status |
|---|---|---|---|
| square inversions | `t` per `B` | up to 2 | **surplus** — the only paying sector |
| nonsquare inversions | `t` per `B` | 0 | paid by the squares iff bias `≤ (m{-}2)/n` (293-A) |
| accidents (`κ ≥ 3`, non-dihedral) | up to `t` per `B` | generically 0 | needs **smallness**: fibre bounds over `≤ n^4` indexed points — rung-2-shaped, the seam in degree 2 |
| diffuse (`κ ∈ \{1,2\}`) | `≤ 2/n` per `B` | generically 0 | needs **smallness**: each diffuse incidence is a `T ∈ Z` whose pair-involutions are generic |
| inactive (`κ = 0`) | 0 | ≥ 0 | free |

Two structural facts anchor the ledger:

- **Full loading is closed.** Loading *all* fibres on the `β = 0` line forces the phase family
  (292-A, rigidity), where the ledger balances exactly. What is open is **stability**: partial
  loading — `Λ` near-but-not-in the phase family — must not create unpaid κ-mass faster than it
  destroys paid mass. *This is the real open sub-problem of S2*, and it is the third appearance of
  the campaign's one wall (an exact mechanism at the extremal, an averaging question near it).
- **The ledger is the R268 ledger's twin.** Same species: an exactly-balanced extremal, a deficit
  functional, sectors with owners, smallness demands on exotic sectors. The downstairs `+3.32` and
  the S2 deficit are two instances of one accounting scheme — worth stating because machinery built
  for one should be tried on the other.

## 5. The joint induction, written once

> **Scheme `J(\ell, r)`** — "at level `\ell` (divisor degree) and rung `r` (conditions), the
> zero-locus/fibre count is at most the free-structure value times `1+o(1)`":
>
> `J(\ell, 1)` ⟸ `\big[`293-A chirality at level `\ell{-}2\big]` + `\big[`accident-fibre bounds =
> `J(\ell{-}2, 2)`-shaped`\big]` + `\big[`diffuse smallness at `\ell\big]`;
> `J(\ell, 2)` ⟸ (the analogous decomposition one rung up, via 290-A's recursion) — descending
> **two degrees per step**, the fold's schedule (192-A), with rungs and levels trading against each
> other down the triangle.
>
> **Base floors: verified.** R275's exhaustive sweeps are exactly the small-level floors of this
> induction — every word, every rung, at `(8,4)`, `(16,12)`, `(32,28)` across seven primes. The
> triangle stands on measured ground.

Per step, the two analytic inputs are: the chirality tolerance (soft, §3) and the accident-fibre
bound (hard — the seam in degree 2). The scheme is now *writable*; it is not yet *runnable*, and
the honest blocker is stability of 292-A plus the accident fibres — both seam-shaped, both now in
their smallest known form.

## 6. Status

```
S2 = discriminant unavoidability     Q counts the non-reduced members of Z exactly; the lemma
                                     reads "hyperplane sections meet the discriminant at rate
                                     (m-1)/n of their determination mass"     [IDENTITY + reading]
conic-ruling                         Z is conic-ruled from every codim-2 face; all information is
                                     in the variation B -> sigma_B            [IDENTITY]
293-A chirality tolerance            bias <= (m-2)/n ~ 48.8% suffices for the dihedral sector --
                                     the chirality sub-lemma is SOFT          [ARITHMETIC, idealised]
deficit ledger                       five sectors; squares are the only payers; full loading closed
                                     by 292-A; STABILITY of that rigidity = the open core; the
                                     ledger is R268's twin                    [ARCHITECTURE]
J(level, rung)                       written; descends 2 degrees/step on the fold's schedule;
                                     R275 = the verified base floors          [SCHEME]
open, in order                       (i) stability of 292-A under partial loading; (ii) the
                                     accident fibres (seam in degree 2); (iii) diffuse smallness
```

## Fences

§1's identity is displayed (`Q`'s members are exactly the one-double-point divisors in `Z`); the
"quantitative ampleness" reading is a reading. §2 is a displayed identity. 293-A is idealised
arithmetic (fix `= 2` per square centre); the root-membership correction is real, size-`\tfrac12`,
and verified to balance exactly on the phase family (291-B) — the *softness* conclusion survives
it, the displayed constant does not claim to. §4's ledger is bookkeeping, not bounds; "stability of
292-A" is named, not attacked. §5's scheme asserts nothing beyond its two inputs; R275's fences
(all base instances have `n-k = 4`; none can see the crystal) apply to the base floors verbatim.
No computation was run.

**The prize is not proved.** But S2 now has a geometry (the discriminant cannot be dodged), a
mechanism (the Legendre split), a tolerance (half), a ledger (five sectors, one payer), and a
scheme standing on measured floors — and the whole of what remains of it is the stability of one
rigidity and the size of one accident class.
