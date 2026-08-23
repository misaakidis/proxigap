# PRIZE ROUND 462 — the moment ladder, and antipodal annihilation: the certificate cannot see a cell

**2026-08-23. Analytical + confirming checks.** Follows R460's handle (i) — induction on the
moment index rather than on the level of the tower. Two proved results, and the second is the
abundance mechanism in its most elementary form yet.

---

## 1. The moment ladder `[P + M]`

Iterating the balance identity — equivalently, pure double counting (each `j`-subset of `T`
contains `C(j,r)` sub-`r`-sets):

> ### `C(j,r)·e_j(T) = Σ_{|S| = r} x^{σ(S)}·e_{j−r}(T∖S)` for every `r ≥ 0`.

`[M]` confirmed at `r = 1,2,3` over random configurations. So the family condition and the
certificate are the **`r`-th order moments of one family of deleted invariants**, at two adjacent
indices:
> condition: `Σ_{|S|=r}x^{σ(S)}e_{j−r}(T∖S) = 0`, certificate: `C(j+1,r)·cert = Σ_{|S|=r}x^{σ(S)}e_{j+1−r}(T∖S)`.

The ladder runs in the *index*, not the level — a second induction axis, independent of the tower.

## 2. Antipodal annihilation `[P + M]` — the certificate cannot see a cell

At `r = 2`, writing `v_{cc'} = e_{j−2}(T∖\{c,c'\})` (symmetric), substitution gives

> condition: `Σ_{c<c'} x^{c+c'}·v_{cc'} = 0`
> ### `(j²−1)·\mathrm{cert} = −Σ_{c<c'} x^{c+c'}(x^c + x^{c'})·v_{cc'}`

and `x^c + x^{c'} = x^c(1 + x^{c'−c})` **vanishes exactly when `c' = c + h`**, i.e. on antipodal
pairs. Therefore:

> ### **The certificate is a sum over cross-cell pairs only: antipodal pairs — the cells — contribute exactly zero.** The condition sees all pairs; the certificate sees only pairs from *different* cells.

`[M]` 317/317 on genuine family members, with the antipodal contribution measured as exactly zero
in every case.

**Why this matters.** This is the *abundance* mechanism (R453: safety needs collision abundance) in
its most elementary form: **whatever the configuration does inside its cells is invisible to the
certificate at second order.** Configurations differing only in their cell-internal structure
collide. It is also, in one line, the reason the certificate factors through the fold on the
antipodal stratum (R455) — there *every* pair is either antipodal (invisible) or cross-cell, and
the cross-cell weights depend only on folded data.

And the weight `x^c + x^{c'}` is the same object as the determinant of R456
(`e_1e_2 − e_3 = ∏(u_i+u_j)`) and as the non-degeneracy criterion: **pairwise sums are the chain's
recurring invariant — vanishing exactly on cells — and they appear here as the certificate's own
weights.**

## 3. The condition/certificate split at second order `[P]`

Splitting the condition's pairs into antipodal and cross:
- antipodal part: `x^{c+(c+h)} = −x^{2c}`, so it contributes `−Σ_{cells} x^{2c}·v_{c,c+h}` — a
  **folded** (level-down) sum;
- cross part: `Σ_{\text{cross}} x^{c+c'}v_{cc'}`.

So the condition reads **(level-down antipodal sum) = (cross sum)**, while the certificate is a
*reweighted* cross sum. Hence:

> the certificate is determined by the cross-pair data, and the condition ties that data to a
> level-down object — the recursion, now at the level of **pairs** rather than points.

## 4. What this gives the open term

The wide strata (R457's open term) are exactly the configurations with many cross-cell pairs. §2
says their certificates are built solely from cross pairs weighted by pairwise sums, and §3 ties
those to a level-down sum. So the wide-stratum count becomes:

> **how many reweighted cross-pair sums arise, given that the unweighted cross-pair sum equals a
> prescribed level-down value?**

This is again a two-row question (unweighted row vs pairwise-sum-weighted row) — the same shape as
item 9, now on the *pair* index set. The ladder therefore reproduces itself at every order, which
is the strongest indication yet that the induction should close on `r` (the moment index) with the
level fixed.

## 5. Owed

(i) Run the §4 two-row question at order 2 explicitly — the pair-index Vandermonde has an extra
structure (`σ(S)` is a sum of two addresses) that the point-index one lacks; (ii) the parity law
from Lucas; (iii) record §1–§2 in the chain (they are more elementary than the polyphase
derivation of the same facts).

## Fences

§1 and §2 are proved and machine-confirmed exactly. §3 is bookkeeping on §2. §4 is a restatement
of the open term at second order, not a bound. **The prize is not proved.**
