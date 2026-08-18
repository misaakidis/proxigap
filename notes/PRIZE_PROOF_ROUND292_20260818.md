# THE PRIZE — ROUND 292 (analytic): S2 attacked head-on — **the rung-1 memory lemma becomes, exactly, "fixed points pay for incidences at rate `1/n`"** (`Q = \sum_B \mathrm{fix}(σ_B)` and `(m{-}1)P = \sum_B κ(σ_B)`, both identities), and three structural results follow: **(292-A) the equality mechanism is the Legendre symbol summing to zero** — the phase functional is *forced* onto the inversion line `β = 0`, its centre `c(B) = \mathrm{const}/\prod B` equidistributes over `μ_n`, and the half-of-`μ_n`-are-squares split pays the fixed-point bill exactly (nonsquare inversions, `\mathrm{fix} = 0`, are paid by square inversions, `\mathrm{fix} = 2`); **(292-B) two matched incidence-pairs pin the involution** — involutions live in a `ℙ^2`, each matched pair is one condition, so `κ ≥ 3` demands an *accidental* third coincidence: over `ℂ` these are vanishing-sum-classifiable, over `𝔽_p` they are the seam; and **(292-C) the honest architecture: S2 is not independent of S3** — the rung-1 lemma at level `m` recurses into two-condition (rung-2-shaped) fibre bounds at level `m−2`, so **the tower is triangular, not a ladder**, exactly matching the fold's halving — and the adversary's only cheat, loading the nonsquare inversions, is blocked precisely by a **Legendre-twisted fibre sum** `\sum_B χ(c(B))` over a zero locus: a new named object, the **chirality sum**, which is the seam wearing a quadratic character

**2026-08-18.** Analytic. Continuing the program: S2 first. This round converts it into exact
identities, finds the equality mechanism, and maps its remaining content.

---

## 1. S2 as an exact statement about a family of involutions

For `(m{-}2)`-sets `B` put `(α,β,γ) = (Λ(P_B), Λ(zP_B), Λ(z^2P_B))` and `σ_B ∈ PGL_2` the trace-zero
(involutive) map `y \mapsto \frac{βy-γ}{αy-β}` (R279). Write, counting only `y ∈ μ_n∖B` away from the
pole `y = β/α`:

> `κ(B) := \#\{y : σ_B(y) ∈ μ_n\}`, `\qquad \mathrm{fix}(B) := \#\{y : σ_B(y) = y\}` (roots of `αy^2-2βy+γ` in `μ_n∖B`).

**Lemma 292-0 (identities).** For every presentation `A = B∪\{y\}`: `φ(A) = σ_B(y)`. Hence
`(m-1)P = \sum_B κ(B)` and `Q = \sum_B \mathrm{fix}(B)` — each `A` counted by `Q` has the unique
presentation `B = A∖\{φ(A)\}`. So Inequality 279-B is, **verbatim**:

> ### `\displaystyle \sum_B \mathrm{fix}(σ_B) \;\;≥\;\; \frac1n\sum_B κ(σ_B).` **Fixed points must pay for incidences at rate `1/n`, on average over the family `\{σ_B\}`.**

## 2. Theorem 292-A: the equality mechanism is the Legendre symbol

Suppose the adversary tries the obvious cheat: make every `σ_B` a **nonsquare inversion**
(`y \mapsto c/y`, `c` a nonsquare in `μ_n`): then `κ = n-(m-2)` and `\mathrm{fix} = 0` — pointwise
catastrophic for the inequality. But:

- All-inversions means `β_B = 0` for **all** `B`, i.e. `Λ(z\,P_B) = 0` for all `(m{-}2)`-sets. The
  `P_B` span `V_{m-2}` (any `m-1` of the `n` points give a nonvanishing Vandermonde), so
  `Λ(z\,V_{m-2}) = 0`: `Λ` kills `z, z^2, \dots, z^{m-1}` — **`Λ` is forced into the two-dimensional
  phase family** `Λ(f) = a\,[1]f + b\,[z^m]f`. The cheat *constructs the extremal*.
- For the phase family, compute: `β_B = 0` identically (degrees), `α_B = a(-1)^m\prod B`,
  `γ_B = b`. So `σ_B` is the inversion with centre `c(B) = -b/α_B = \mathrm{const}\cdot\prod B^{-1}`,
  and since `\gcd(m-2, n) = 1`, **`\prod B` equidistributes over `μ_n`** — the centre is uniform.
- An inversion `y \mapsto c/y` has its fixed pair `\pm\sqrt c` inside `μ_n` **iff `c` is a square in
  `μ_n`** — exactly half the centres — giving `\mathrm{fix}` average `\tfrac12\cdot 2 = 1` against
  `κ ≈ n`: ratio `1/n`, **equality**.

> ### **Theorem 292-A.** The all-inversion cheat forces the phase family; the phase family's centres equidistribute; and the Legendre split (`\sum_{c∈μ_n}χ(c) = 0`) is precisely what pays the fixed-point bill. **The equality case of the memory lemma is the vanishing of a character sum** — the "borrowing" in the average is the Legendre symbol summing to zero over one multiplicative orbit. *(This is why the inequality must be an average and can never be pointwise: R279 §2(a)'s pointwise counterexamples are the nonsquare half of the extremal's own support.)*

Corollary, for any future attack on S2: the adversary's only route to violating the inequality is a
functional whose `Ψ`-fibres load the nonsquare inversions **more than the square ones** — and the
obstruction is the

> **chirality sum** `\displaystyle \sum_{B\,:\,β_B = 0} χ\big(c(B)\big)`, `χ` the quadratic character
> of `μ_n` — a Legendre-twisted sum over the zero locus of `Λ∘M_z` at level `m-2`. Bias here is the
> only cheat; and this object is the seam wearing a quadratic character.

## 3. Theorem 292-B: two pairs pin the involution; the third incidence is an accident

Involutions form the `ℙ^2` of `(α:β:γ)`. A **matched incidence pair** `\{y, σ(y)\} ⊂ μ_n` imposes one
linear condition on `(α:β:γ)` (namely `γ - β(y+y') + αyy' = 0` — note it depends only on
`y+y'` and `yy'`: the pair's centre of gravity and phase, R280 again). Hence:

> ### **Theorem 292-B.** Two matched pairs determine `σ` up to finitely many; so the involutions with `κ ≥ 2` lie in an explicit `≤ n^4`-indexed family, and **`κ ≥ 3` requires a third, *accidental*, coincidence** — one equation among six `μ_n`-torsion points. Over `ℂ` such accidents are vanishing-sum/torsion-coset material (the 281-A toolkit applies: the classified outcome is the dihedral family, i.e. `σ ∈ \mathrm{Stab}(μ_n)`); over `𝔽_p` an accident is a sparse `𝔭`-divisibility — **the seam, again, now in degree 2.**

*(Char-0 remark, for contrast: over `ℂ`, three incidences on the unit circle force `σ(S^1) = S^1` by
three-point rigidity of Möbius maps — the archimedean shadow of 292-B is a one-line theorem. The
finite field has no ambient circle, and that deficit is precisely what the accident bookkeeping
replaces.)*

Consequently the incidence mass splits into three parts, each with an owner:

| part of `\sum_B κ(B)` | owner | status |
|---|---|---|
| fibres over **dihedral** points (`1+n` points of `ℙ^2`) | 292-A's Legendre mechanism (equality) | **understood exactly** |
| fibres over the `≤ n^4` **two-pair** points with an accidental third | rung-2-shaped fibre bounds + vanishing sums | char 0 classifiable; char `p` = seam |
| `κ ≤ 2` diffuse mass | pays `≤ 2/n` per `B`; needs only the crude count | bookkeeping (owed) |

## 4. Theorem-shape 292-C: the tower is triangular

The two hard parts of §3 are **fibre bounds for `Ψ_Λ : B \mapsto (α:β:γ)` at level `m-2`** — i.e.
*two-condition* zero-set counts: rung-2-shaped problems, one level (two degrees) down. So:

> ### **The rung-1 memory lemma at level `m` recurses into rung-2-shaped counts at level `m-2`.** S2 and S3 are not parallel open atoms; they are one **triangular tower** — (rung 1, level `m`) needs (rung 2, level `m-2`) needs (rung 3, level `m-4`)… — descending two degrees per step, which is exactly the fold's halving schedule (192-A) seen from the unfolded side. The base cases are small levels, where everything is finite and the campaign's exhaustive checks already live.

This corrects R290 §6's "S2 first, self-contained": **S2 is elementary in its objects but not
independent in its logic.** The honest program is a *joint* induction on (level, rung) — the shape
the fold recursion has been advertising since R139 — with 292-A supplying the equality mechanism at
every level and 292-B confining the danger to explicitly-indexed accident points.

## 5. Status

```
292-0   Q = sum fix,  (m-1)P = sum kappa           IDENTITIES (proved)
S2      == "fix pays kappa at rate 1/n on average" (verbatim restatement)
292-A   the cheat forces the phase family; centres equidistribute; the Legendre
        half-split pays exactly                     PROVED (the equality mechanism)
        -> the only cheat is BIAS in the chirality sum sum chi(c(B)) -- the seam
           wearing a quadratic character            NEW OBJECT, named
292-B   two matched pairs pin sigma; kappa >= 3 needs an accident; char-0
        accidents are vanishing-sum material, char-p accidents are the seam
                                                    PROVED (the confinement)
292-C   rung-1 at level m needs rung-2-shaped fibres at level m-2: the tower is
        TRIANGULAR, matching the fold's halving      ARCHITECTURE (corrects R290's
                                                    "S2 self-contained")
owed    the kappa <= 2 diffuse bookkeeping; the joint (level, rung) induction
        written as a single scheme; the chirality sum priced
```

## Fences

292-0 is displayed (`φ(A) = σ_B(y)` checked; the pole and `y ∉ B` conventions carried in the
definitions of `κ, \mathrm{fix}`; the `Q`-side uniqueness is the single-valuedness of `φ`).
292-A's spanning step needs any `m-1` points of `μ_n` to give an invertible Vandermonde — true;
`\gcd(m-2,n) = 1` holds at the prize (`m-2 = 125`, `n = 256`) and at every odd-`m` instance, and the
equidistribution of `\prod B` is the free `μ_n`-translation argument of 291-B. The theorem proves
the *mechanism at the extremal*, not the inequality. 292-B's counting is coarse (`≤ n^4` indexing,
finitely-many per index not pinned to a constant) and deliberately so; the char-0 remark uses
three-point rigidity and is not needed by the char-`p` statement. 292-C is architecture: it
identifies the recursion, it does not yet run it — the per-step loss budget of the joint induction
is the next thing to write, and nothing here bounds the chirality sum. No computation was run.

**The prize is not proved.** But S2 now has its anatomy: two identities, one equality mechanism
(a character sum vanishing over one orbit), one confinement theorem (all danger sits at explicitly
indexed accident points), and one honest correction — the ladder of rungs was always a triangle,
and the triangle is the fold.
