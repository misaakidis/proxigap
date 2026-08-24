# PELL · CONTINUED FRACTIONS · SMOOTH NUMBERS · HARMONIC ARITHMETIC — the four together

**2026-08-24. Consolidation + two new identifications.** Four classical topics, checked against the
sources, and read against the chain. They fit together as one picture: **the fold tower is a
generalized continued fraction whose partial numerators are the folded carry-word locators, its
residues are automatically smooth, and the 2-adic cost of moving between its multiplicative and
additive descriptions is the harmonic number's valuation.**

Sources checked: Wikipedia *Continued fraction* (convergent recurrence and determinant identity),
*Pell's equation*, *Smooth number* (B-smooth, `Ψ(x,y) = xρ(u)`), *Harmonic number → Arithmetic
properties*.

---

## 1. The tower **is** a generalized continued fraction `[P, easy]`

The classical determinant identity for a generalized continued fraction is

> `A_{n−1}B_n − A_nB_{n−1} = (−1)^n·a_1a_2⋯a_n` — the determinant of the convergent matrix is the
> **product of the partial numerators**.

Ours (B61, R473): one level's transfer is `M_{U_b} = [[A_b, yB_b],[B_b, A_b]]` with
`\det M_{U_b} = A_b² − yB_b² = V_{\bar U_b}`, and the tower is `∏_b M_{U_b}`. Hence

> ### `\det ∏_b M_{U_b} = ∏_b V_{\bar U_b}` — **the partial numerators of our continued fraction are the folded carry-word locators.**

Two consequences worth naming:

- A **simple** continued fraction has all `a_i = 1`, hence unimodular convergents. Ours is simple
  exactly when every `V_{\bar U_b}` is a unit — i.e. **when there is no half-used cell at that
  level.** So: *unimodular ⟺ rigid ⟺ carry-free.*
- **Every half-used cell inserts a non-unit partial numerator, and that is exactly a pole** (R473).
  The pole count `Σ_b(t_b − 1)` is the number of non-trivial steps of the expansion.

This makes R468's slogan ("the rungs are the steps of a continued fraction") into an identity rather
than an analogy, and it says the census's difficulty is measured by *how far the expansion is from
simple*.

## 2. The CFRAC template — and why ours is the inverted problem `[analysis]`

Continued-fraction factorisation (CFRAC) runs: expand `√N`; the convergents give residues
`Q_i = A_i² − NB_i²` with `|Q_i| < 2√N`; keep the `B`-**smooth** ones; combine enough of them over
`𝔽₂` so the product is a **perfect square**; conclude from `x² ≡ y²`. Every ingredient has an exact
counterpart here:

| CFRAC | here |
|---|---|
| Pell form `A² − NB²` | `A² − yB² = V_{\bar U}` (B49) |
| residue `Q_i`, small | `V_{\bar U_b}`, degree `2t_b ≪ m` |
| `Q_i` must be **smooth** over a factor base | `V_{\bar U_b} = ∏(y − u²)` **always splits completely** over the domain |
| combine over `𝔽₂` to a square | at each pole, `V_{\bar U}(y_0) = A(y_0)²` — **a square, automatically** (R475 §1) |
| `𝔽₂` linear algebra on exponent vectors | the digital theorem / Lucas |

> ### The pieces are the same; the difficulty is **inverted**. In CFRAC smooth relations are scarce and each one is precious. Here every residue is smooth by construction — the domain's FRI-smoothness *is* number-theoretic smoothness — so relations are free and abundant, and that abundance is exactly why no counting bound survives.

That is the same statement as the RD note's marginal stability, reached from arithmetic: a system in
which every relation splits has no scarce resource to exploit.

## 3. Harmonic arithmetic — the 2-adic price of moving between the two descriptions `[P]`

The source facts: `H_n = 2^{−⌊\log_2 n⌋}(a_n/b_n)` with `a_n, b_n` odd — i.e.

> ### `v_2(H_n) = −⌊\log_2 n⌋` exactly (equivalently, the 2-part of `\mathrm{lcm}(1,…,n)` is `2^{⌊\log_2 n⌋}`),

and `H_n = Σ_{k=1}^n \binom nk(−1)^{k−1}/k`.

Our two descriptions are the **multiplicative** one (elementary symmetric functions — where the
conditions `e_j = 0` live) and the **additive** one (power sums = the indicator's Fourier
coefficients, where the fold acts diagonally — R465). Their costs are *asymmetric*:

- `e → p` (Newton's identities) is **integral** — free.
- `p → e` costs `v_2(r!) = r − s_2(r)` powers of 2 — **linear** in `r`.
- `\log` of the generating function has coefficients `p_r/r`, so through degree `m` its total
  2-adic denominator is `\mathrm{lcm}(1,…,m)`, i.e. **`⌊\log_2 m⌋` powers of 2** — the harmonic
  bound, *bounded and independent of the number of levels*.

> ### Taking logarithms turns the tower's **product** `∏_bD_{U_b}(X^{2^b})` into a **sum over levels**, at a total cost of `⌊\log_2 m⌋` powers of 2 — the one transform whose price does not grow with depth.

And the same arithmetic prices the cascade: the `k`-th digit of the exponential costs
`v_2(k!) = k − s_2(k)` powers of 2, which is `0` at `k = 1` and `1` at `k = 2`. **That is the
quantitative form of "the first digit is free (Lucas), separation begins at the second"** (R476 §3,
R478).

*Caveat, stated plainly:* one "power of 2" is `h = n/2` units of `v_𝔮`, so `⌊\log_2 m⌋ = 6` at the
prize band is `768` in `𝔮`-valuation. Whether the logarithm is affordable therefore depends on the
scale of the valuations it is applied to, and I have **not** checked that it is. The statement above
is a price, not a licence.

## 4. What is actionable

1. **§1 is immediately usable bookkeeping**: "distance from a simple continued fraction" = pole
   count = `Σ_b(t_b−1)`, already the chain's exception budget (R473 §4). It gives the census a
   classical name and, with Lagrange's periodicity for quadratic irrationals, a reason to expect the
   expansion to be *eventually periodic* — worth testing against the tower.
2. **§3's log-linearisation** is the one genuinely new lever: it converts the level-coupling — which
   the RD note identified as the entire source of difficulty — into a sum, at a cost that is
   *bounded in the depth*. Subject to the caveat above, this is the most promising untried move.
3. **§2 is explanatory, not operational.** It says our relations are free where CFRAC's are scarce,
   which is a reason the counting route fails, not a method.

## Fences

§1's identification is a one-line consequence of B61 and the classical determinant identity. §3's
valuations are the cited source facts plus Newton/Legendre, and its *caveat* is real: no claim is
made that the logarithm is affordable at the prize band. §2 is analogy. **Nothing here changes a
status in `CHAIN.md`, and the prize is not proved.**
