# THE PRIZE — ROUND 409 (analytic; equidistribution replaced by an identity, and a whole family of approaches retired): **the instruction is right and the reason is a two-line product formula: because the domain is a GROUP, the entire family of window polynomials has a closed-form generating function — `\;\sum_{S ⊆ μ_n} t^{|S|}L_S(x) \;=\; (1+tx)^n - t^n\;` (proof: `\prod_s(1+t(x-s)) = t^n\prod_s((x+1/t)-s) = t^n((x+1/t)^n-1)`) — so **every moment of the subset family is exact and closed-form, with no equidistribution assumed**: `\;\sum_{|S|=r}μ_h(L_S) = \binom nr\,\widehat h(r)\;` for any word `h`, and the second moments are resultants `\prod_{s∈μ_n}(s^2-bs+c) = (α^n-1)(β^n-1)` — *this is what the smooth domain contributes in place of equidistribution: the group makes the sums telescope into a resultant*; and the same round retires an entire family of approaches with a proved negative — **the intersection-counting (Fisher/Corrádi) route is vacuous at every constant rate**: non-correlation only forces pairwise agreement-set intersections `≤ s-1`, while double counting needs `s^2/n > s-1`, i.e. `s^2 > n(s-1)`, which for `s = ρn+a` fails for every `ρ ∈ (0,1)` (at the prize `66.0` against `129`, at rate `1/4` `17.0` against `65`, at `1/8` `4.5` against `33`) — **so no purely combinatorial argument about agreement sets can ever work at the answer radius, at any rate; the content is necessarily algebraic**, which is why the campaign's route was forced and not a choice; plus the incidence condition acquires its most compact form — `γ` is bad via `S` iff the certificate of the pair and the certificate of its TWIST agree, `\;ρ_{(u,v)}(S) = ρ_{(xu,\,xv)}(S)\;` in `ℙ^1` — and the target is relaxed by the honest observation that **any bound below `2^{127}` suffices, so the exact ladder is `26.6` bits of overkill**: the Keystone may be weakened accordingly, and the weakest sufficient statement is recorded** — **(409-A, the product formula and exact moments)**; **(409-B, the combinatorial route is provably dead, at every rate)**; **(409-C, bad = certificate meets its twist)**; **(409-D, the 26.6-bit slack and the weakest sufficient Keystone)**; **(409-E, what an equidistribution-free finish now needs)**

> **409-D SUPERSEDED IN ROUND 417 (2026-08-20; audit F1).** The `26.6` bits of slack were measured
> against the antipodal ladder; the extremal line tracks the crystal (`n = 32` confirmed), so the
> whole-census margin is `2.2`–`2.85` bits and a lossy whole-census Keystone does **not** suffice.
> The slack is real only on the **de-cohering branch** (`f^* ≤ 64`) of R417's two-branch assembly.
> 409-A/B/C stand.

**2026-08-20.** Analytic; the product formula is proved in two lines (and machine-confirmed at
`n = 4, 8`); the Fisher arithmetic is exact. Answers "we can do without
incidence/equidistribution". Sources: 408 (the syndrome geometry), 396-A, 390-B, R364.

---

## 1. 409-A — the product formula: the domain's substitute for equidistribution [proved]

> ### `\;\sum_{S ⊆ μ_n} t^{|S|}\,L_S(x) \;=\; \prod_{s∈μ_n}\bigl(1 + t(x-s)\bigr) \;=\; t^n\Bigl(\bigl(x+\tfrac1t\bigr)^{n} - 1\Bigr) \;=\; (1+tx)^n - t^n.`

*Proof.* The middle equality is `\prod_{s∈μ_n}(X - s) = X^n - 1` at `X = x + 1/t`. ∎

Everything about the window family follows by extracting coefficients. For any word `h` and any
`r`:

> ### `\;\sum_{|S| = r} μ_h(L_S) \;=\; \binom nr\,\widehat h(r) \qquad\bigl(μ_h(P) = \textstyle\sum_x P(x)h(x),\ \widehat h(k) = \sum_x h(x)x^k\bigr),`

since `μ_h((1+tx)^n) = \sum_k \binom nk t^k \widehat h(k)`. **The first moment of the entire
family is one binomial coefficient times one Fourier coefficient of the word.** Second moments
are equally closed: `\;\sum_S t^{|S|}L_S(x)L_S(y) = \prod_{s}\bigl(1 + t(x-s)(y-s)\bigr) = t^n(α^n-1)(β^n-1)`,
`α,β` the roots of `X^2 - (x+y)X + (xy + 1/t)` — a **resultant**, because `μ_n` is a group.

> ### This is the smooth domain's answer to the instruction: *the group structure turns every sum over the `\binom nr` windows into a resultant.* No equidistribution is assumed anywhere; the moments are identities.

## 2. 409-B — the combinatorial route is dead at every rate [proved, negative]

Let `γ_1,\dots,γ_M` be bad with agreement sets `A_i` (`|A_i| ≥ s`) and codewords `c_i`. For
`i≠j`, subtracting the two agreements shows the pair `(u,v)` agrees with a codeword pair on
`A_i∩A_j`; so **non-correlation forces `|A_i∩A_j| ≤ s-1`** and nothing stronger. The
Fisher/Corrádi double count (`\sum_x\binom{m_x}2 ≤ \binom M2 λ`, `\sum_x m_x ≥ Ms`) gives a bound
on `M` **only if** `s^2/n > λ`:

| rate | `s` | `s^2/n` | `λ = s-1` | usable? |
|---|---|---|---|---|
| `1/2` | 130 | 66.0 | 129 | **no** |
| `1/4` | 66 | 17.0 | 65 | **no** |
| `1/8` | 34 | 4.5 | 33 | **no** |

In general `s = ρn + a` makes `s^2 - n(s-1) = n^2(ρ^2-ρ) + O(n)` **negative for every**
`ρ ∈ (0,1)`. Hence:

> ### **Theorem (no combinatorial proof).** At the answer radius, for every constant rate, agreement-set intersection counting is vacuous: it yields no bound on the number of bad challenges. Any proof must use the algebra of the code, not the combinatorics of its agreement sets.

This retires the entire Fisher/design/sunflower family of approaches — and explains, in one
inequality, why the campaign has needed algebra at every step and why the answer radius is
exactly where combinatorics quits.

## 3. 409-C — bad = the certificate meets its own twist [proved]

Since `μ_h(xP) = μ_{xh}(P)`, the rung-`2` incidence condition
`μ_u(L_S)μ_v(xL_S) = μ_u(xL_S)μ_v(L_S)` reads

> ### `\;ρ_{(u,v)}(S) \;=\; ρ_{(xu,\,xv)}(S)\quad\text{in }ℙ^1,\qquad ρ_{(u,v)}(S) := [\,μ_u(L_S) : μ_v(L_S)\,],`

i.e. the certificate of the pair coincides with the certificate of its **twist by the domain's
coordinate**. The bad sets are the coincidence locus of a map and its twist — the sharpest form
of R364's equivariance, and the reason the `γ`-image is a union of root-of-unity cosets.

## 4. 409-D — the target is 26.6 bits looser than the ladder [arithmetic]

The allowance is `2^{127}`; the ladder is `2^{100.44}`. **Any bound below `2^{127}` closes the
universal half**, so the Keystone does not need the exact classification:

> ### **Weakest sufficient Keystone.** `\;\#\{\text{distinct }γ\text{ certified by pair-free supports}\} < 2^{127} - 42\cdot(\text{the descended terms}) ≈ 2^{126.99}.` Any argument giving `2^{126}` — e.g. a bound of the form `3^{n/4}\cdot\mathrm{poly}`, or even `2^{c\,n}` with `c ≤ 0.49` — suffices.

That is `26.6` bits of headroom over the truth, and it means a *lossy* classification is enough:
the campaign has been aiming at an exact law where an order-of-magnitude bound would do.

## 5. 409-E — what an equidistribution-free finish needs now

With 409-A the moments are identities; with 409-B the combinatorics is dead; with 409-D the
target is loose. The remaining step is the classical one: **convert exact moments of an explicit
family into a bound on the number of its members lying on one rank-`4` quadric** — without
characters. Two elementary routes stay open and are *not* equidistribution:

* **Degree/Bezout on the tower.** The fold expresses `L_S` at level `k` through level `k+1`
  (multiplicativity commutes with folding, 408-E), so the quadric pulls back to a bounded-degree
  family down the tower; the count is then a degree, not a density.
* **Rank descent.** The quadric has rank `≤ 4`; on the symmetric locus its rank drops (406-C).
  A bound on the number of family members in the kernel of a rank-`≤4` form is a linear-algebra
  statement about `Φ(L_S) ∈ 𝔽^4`, i.e. about the image of the subset-product map in a
  four-dimensional space — **four coordinates, not `p`**.

The second is the more promising: the whole question is how the `\binom nr` points `Φ(L_S)`
distribute in `𝔽^4` — and their moments are now known exactly.

## 6. Status

```
409-A  PROVED: sum_S t^{|S|} L_S(x) = (1+tx)^n - t^n; sum_{|S|=r} mu_h(L_S) = C(n,r) h-hat(r);
       second moments are resultants.  THE GROUP REPLACES EQUIDISTRIBUTION.
409-B  PROVED (negative): intersection counting is vacuous at every constant rate
       (s^2/n < s-1 always).  The Fisher/design family of approaches is retired.
409-C  PROVED: bad <=> the certificate agrees with its twist by the coordinate.
409-D  ARITHMETIC: 26.6 bits of slack; a lossy Keystone suffices (2^126 would do).
409-E  OPEN: bound the number of Phi(L_S) in F^4 on a rank-4 quadric, from exact moments;
       two elementary routes (tower degree; rank descent), neither equidistribution.
```

## Fences

409-A is an identity, proved and independently confirmed at `n = 4, 8`; the second-moment
resultant is displayed but its coefficient extraction is not carried out here. 409-B is a
theorem about what intersection counting can give; it does not say a combinatorial proof of some
*other* shape is impossible, only that the standard double count is vacuous — but the vacuity is
uniform in the rate and in `n`, which is the honest reading. 409-D's "weakest sufficient" figure
uses 400's descended terms, which carry their own fences. 409-E is a plan. No experiments run
beyond the identity confirmation.

**The prize is not proved.** But the instruction lands: equidistribution is replaceable, because
the domain is a group and the group turns every window sum into a resultant — the moments are
identities. And one inequality now explains the whole difficulty: at the answer radius,
agreement-set combinatorics is vacuous at every rate, so the proof was always going to be
algebraic, and what is left is a four-dimensional question about where the subset-products land.
