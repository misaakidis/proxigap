# PRIZE ROUND 459 — the boolean layer: the tree is a ripple-carry adder, and the certificate is the fold of a boolean up/down operator

**2026-08-23. Analytical + confirming checks.** Adds the boolean-lattice layer to R458's ring-free
census. Two exact structures, both machine-confirmed, both replacing algebra with boolean
operations; and the open term restated in boolean terms.

---

## 1. The carry grading is a half-adder `[P + M]`

Let `1_T ∈ 𝔽₂^{ℤ/n}` be the configuration's indicator and `σ_h` the antipodal shift. Then

> ### `U = 1_T ⊕ σ_h 1_T` (**XOR** — the sum bit — the carry word)   `P = 1_T ∧ σ_h 1_T` (**AND** — the carry bit — the paired part)

and iterating (`A_{b+1} = A_b ∧ σA_b`, `U_b = A_b ⊕ σA_b`, folding the length each time) gives
**exactly the tree factorization**: the configuration's Merkle tree *is* the carry-propagation
chain of the binary addition `1_T + σ_h 1_T`. `[M]` confirmed on 500 random configurations at
`n = 32` against the direct cell decomposition.

*So the tree is not an analogy to a ripple-carry adder — it is one, on the indicator vector and
its own antipodal shift.* (This makes precise the corpus's "the fold is a half-adder".)

## 2. The boolean lattice of the imbalance `[P]`

Per cell, a subset takes a multiplicity in `{0,1,2}`; the pairing lemma (R458) kills every `1`,
so only the **boolean sublattice** `{0,2\}^{cells} ≅ 2^{cells}` survives, each chosen cell
contributing the doubled address `2c` **and the carry `h`** — i.e. a sign. Hence

> the level-`j` imbalance is a **signed sum over the boolean lattice of cell-subsets**,
> `Σ_{S ⊆ cells} (−1)^{|S|}\,x^{2σ(S)}` convolved with the carry-word subsets — a Möbius-type
> alternating sum, graded by `|S|`.

Vanishing at level `j` is therefore a **Möbius-zero condition on a graded boolean lattice**, and
the generating function `∏_c(1 − x^{2c}y)` is its transform. (Recovers `G(z²)D_U(z)` again, now
as inclusion–exclusion.)

## 3. The certificate from boolean up/down operators `[P + M]`

The boolean lattice's up-operator, graded by address sums, gives the classical identity
`Σ_{c∈T} x^c·e_j(T∖c) = (j+1)·e_{j+1}(T)` `[M` confirmed, 400 random cases`]`. On the family
(`e_j(T) = 0`) the deletion identity gives `e_j(T∖c) = −x^c e_{j−1}(T∖c)`, whence

> ### `(j+1)·\mathrm{cert} = −Σ_{c∈T} x^{2c}·e_{j−1}(T∖c)`

`[M]` confirmed: 484/484 on antipodal family members and 25/25 on genuine `t = 1` members at
`n = 32`, `j = 7`. **The certificate is a folded-address weighted sum of second-order deletions:
the fold appears from the boolean up/down operators alone**, with no polyphase algebra — and the
weights `x^{2c}` are exactly the doubled addresses of §1–§2. (Caveat: `j+1` is even by the parity
law, so dividing by it costs `v₂(j+1)·h` in valuation; the identity is structural, not a division
formula.)

## 4. The open term in boolean language

The wide strata are those with **large XOR weight** — many sum bits, few carry bits. In that
regime the certificate's dependence on the carry word is genuine, and by R458 the vanishing
condition is a perfect *antipodal matching* on the graded boolean lattice. So the last open
quantity is:

> **how many distinct level-`(j+1)` alternating sums arise from boolean cell-subset families whose
> level-`j` alternating sum vanishes?**

Three boolean tools are now in position and untried: (i) **Möbius/Reed–Muller** — the vanishing is
an order-`j` Reed–Muller condition on the cell indicator (item 41's jet hierarchy, one level up);
(ii) **compression/shifting** — the level-`j` and level-`(j+1)` families are shadow-related, so
Kruskal–Katona-type monotonicity may bound the second by the first; (iii) **the `sl₂`/Terwilliger
structure** of the boolean lattice, in which §3's up/down identity is the raising operator and the
grading by address sums is a twist. Any of the three would give an identity-grade bound, which is
what items 15–18 demand.

## 5. Owed

(i) Try (i)–(iii) of §4 on the wide-stratum count — the last open term of the safety half;
(ii) the parity law from Lucas; (iii) fold §1–§3 into the chain's Part IV opening (they are more
elementary than the machinery they replace).

## Fences

§1 and §3 are proved and machine-confirmed exactly (§3 on genuine family members, not just random
configurations). §2 is the pairing lemma restated. §4 is a restatement of the open item plus three
named untried tools. **The prize is not proved.**
