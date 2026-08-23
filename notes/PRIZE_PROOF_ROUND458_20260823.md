# PRIZE ROUND 458 — the census with no ring: antipodal balance, the pairing lemma, and the carry as an address shift

**2026-08-23. Analytical + confirming checks.** Applying the reminder — *smooth domain, strong
antichain* — to the census. Result: the whole apparatus (carry grading, parity decoupling, the
`G(z²)D_U(z)` factorization, the level-down certificate) follows from **one combinatorial pairing
argument on subset sums**, with no cyclotomic ring, no valuations, and no polynomial algebra. This
is a simplification of the chain, not a new result: several items become corollaries.

---

## 1. The census, ring-free `[P + M]`

For `T ⊆ ℤ/n` (addresses) let `N^{(j)}_σ(T) = #\{B ⊆ T : |B| = j, σ(B) ≡ σ \bmod n\}`, `σ(B)` the
address sum. Because `ker(ℤ[x]/(x^n−1) ↠ ℤ[ζ_n]) = (x^h+1)`:

> ### family: `N^{(j)}_σ = N^{(j)}_{σ+h}` for every `σ` (**antipodal balance**)
> ### certificate: the imbalance vector `M^{(j+1)}_σ = N^{(j+1)}_σ − N^{(j+1)}_{σ+h}`, `σ < h`.

`[M]` verified against the exact ring computation at `n = 32` (120 configuration/index pairs).
**The strong antichain in its sharpest form: the only available relation is antipodal** —
`x^h + 1` is precisely the antipodal-difference operator, so a vanishing sum of domain monomials
is a *perfect antipodal matching* of subsets and nothing else.

## 2. The pairing lemma `[P + M]` — one argument, four items

> **Lemma.** If `B` uses exactly one point of some full cell of `T`, pair it with the subset `B′`
> obtained by swapping that point (in the smallest such cell) for its antipode. Then
> `|B′| = |B|` and `σ(B′) = σ(B) + h`. The map is an involution, so **all such subsets cancel in
> the imbalance.**

Hence only subsets whose paired part is **cell-closed** survive, and a full cell contributes
> `σ(\{c, c+h\}) = 2c + h` — *a doubled address plus the carry `h`.*

`[M]` confirmed exactly: 320/320 configuration/index pairs at `n = 32`.

**What this replaces.** The lemma alone yields, combinatorially:
- the **carry grading** (only the unpaired points and the cell-closed part matter);
- the **parity decoupling** — doubled addresses live on the even sublattice, the carry word on
  the rest, so the imbalance is the convolution *(cell-closed part at doubled addresses)* ⊛
  *(subsets of the carry word)*: this is `G(z²)·D_U(z)` with no algebra;
- the **antipodal stratum**: with no unpaired points, every subset of odd size is half-used
  somewhere, so all odd imbalances vanish identically;
- the **level-down certificate**: the surviving part is indexed by *folded* addresses `2c`, i.e. by
  a configuration on `μ_{n/2}`.

And it identifies the `+h` carry with the sign in the polynomial world: a full cell gives
`(1+x^cz)(1−x^cz) = 1 − x^{2c}z²`, whose `−` is exactly the `+h` address shift. *The carry is a
shift, and the sign is the carry.*

## 3. The last gap, in the ring-free language

The conditions and the certificate are consecutive coefficients of one convolution:

> `(\text{cell-closed part})_{2ℤ} ⊛ (\text{carry word})`, with the level-`j` coefficient vanishing
> and the level-`(j+1)` coefficient being the census's variable.

So the remaining question — the wide-stratum spread of R457 — reads: **how many level-`(j+1)`
convolutions arise from vanishing level-`j` convolutions?** Since the only relation available is
antipodal (§1), a vanishing convolution is a perfect antipodal matching between the two factors'
supports, and the antichain says such a matching can only pair terms whose addresses agree deeply
in the tree. **The wide-stratum bound is therefore a matching count on the tree, not an estimate**
— which is the form items 15–18 demand.

## 4. Chain simplification (what to delete)

With §2 in hand these become corollaries of one lemma rather than separate developments: the
carry grading, the parity decoupling and its polyphase algebra, the antipodal-stratum
identification, and the level-down certificate. The polynomial machinery remains the efficient
*calculus*, but the *foundations* are one involution on subset sums. Recommended for the paper:
state §1–§2 first, derive the rest, and keep the generating-function form as a computational
device.

## 5. Owed

(i) The wide-stratum matching count (§3) — the one open term of the safety half; (ii) the parity
law from Lucas; (iii) rewrite the chain's Part III/IV opening around §1–§2 when drafting.

## Fences

§1 and §2 are proved and machine-confirmed exactly (the first test of §2 failed until the carry
`+h` was included — the term is not decorative). §3 is a restatement of the open item in the
ring-free language, not a solution. **The prize is not proved.**
