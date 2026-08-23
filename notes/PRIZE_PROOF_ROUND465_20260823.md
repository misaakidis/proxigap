# PRIZE ROUND 465 — the spectral reformulation: power sums are the indicator's Fourier coefficients, frequency shells are tree levels, and Strassmann is systematic rigidity

**2026-08-23. Analytical + confirming checks.** Surveys the techniques the ultrametric / antichain /
QFT setting offers that the chain has *not* yet used, keeps the three that pay, and records one
that provably cannot.

---

## 1. The spectral reformulation `[P + M]`

Power sums are the indicator's Fourier coefficients:

> ### `p_r(T) = Σ_{c∈T} x^{rc} = \widehat{1_T}(r)`,

so by Newton's identities (`r·e_r = Σ_{i=1}^{r}(−1)^{i−1}e_{r−i}p_i`, `[M]` confirmed in the ring)
**the family condition and the certificate are polynomials in the low spectrum of the indicator**:

> condition `P(\hat 1(1),…,\hat 1(j)) = 0`, certificate `= ±\hat 1(j+1)/(j+1) + (\text{function of the lower spectrum})`,

the new coefficient entering **linearly**. Three immediate consequences.

- **The fold is frequency doubling** (`r ↦ 2r`), so the tree's levels are the **2-adic frequency
  shells** `\{r : v₂(r) = i\}` — and those shells are exactly the Galois orbits. Hence
  **shell rigidity (item 32) reads: an integer vector's spectrum vanishes on whole frequency
  shells.** That is the cleanest form the statement has had.
- **The `j = 1` case is the ladder in one line** `[M` 14876/14876`]`: the family is
  `\hat{1_T}(1) = 0`, then `p_2` is automatically even and
  `cert = −p_2/2 = −(\text{folded subset sum})`. So the rung-2 census at the first pencil *is* a
  level-down spectrum evaluation — the fold, immediately, with no symmetric-function algebra.
- **Newton degenerates exactly at the digits.** The factor `r` in `r·e_r` is where
  characteristic 2 bites: for even `r` the identity loses its leading term, which is precisely the
  digital structure (items 23, 15′). *The QFT and the digit calculus are the same statement read at
  two places.*

## 2. Strassmann/Weierstrass: rigidity, systematically `[route]`

The chain's movability lemma (item 53: `α` is movable iff `e_{j−1}(T∖α) = 0`, and then it moves
anywhere) is the **one-parameter case of Strassmann's theorem**: a nonzero `𝔮`-adic power series has
at most `N` zeros in the unit ball, `N` the Newton-polygon index. The general statement — *along any
`d`-parameter family of configurations, the number of solutions of the family condition is bounded
by the polygon index* — is a systematic rigidity tool the chain has not used, and it is
polygon-based, hence admissible under items 15–15′ (it bounds *conditions*, never the output).

## 3. What provably cannot help `[P]`

- **The uncertainty principle.** On `ℤ/2^k`, `|supp f|·|supp \hat f| ≥ n` gives, for
  `|supp 1_T| = m ≈ n/2`, only `|supp \hat 1| ≥ 2`. And the *reason* it is weak here is the
  subgroup structure: sparse–sparse pairs are exactly the antipodal/cell configurations. **The
  weakness of the uncertainty principle on a 2-group is the same fact as the existence of the
  census** — so no Fourier-sparsity bound can substitute for the structural analysis. (Tao's sharp
  prime-order version needs `ℤ/p`, and the domain is a 2-group by axiom.)
- **Depth/norm/volume**: excluded already by item 15′ (the certificate is a `𝔮`-unit).
- **Archimedean convexity**: excluded by item 15 (thin set in a huge ball).

## 4. The two transforms, and where the fold lives

Two character groups act:
| transform | group | diagonalizes | in the chain |
|---|---|---|---|
| cyclic QFT | `ℤ/2^k` (the domain's own characters) | rotation/convolution | power sums, grain, equivariance |
| Walsh–Hadamard | `(ℤ/2)^k` (the tree's characters) | the level structure | the carry butterfly (item 47b) |

The **fold is the butterfly between them**: frequency doubling in the first, level descent in the
second. The chain's "frequency shells = tree levels" (§1) is precisely the dictionary, and it
explains why both transforms appear and neither alone suffices.

## 5. Net effect on the chain

Kept, as simplifications: §1's spectral form (it replaces symmetric-function manipulation by "a
polynomial in the low spectrum", and gives shell rigidity its clearest statement); §2 as a named
tool. Recorded as excluded: §3. Nothing here closes the open term — the wide-stratum weight, now
bounded to a factor `2^{7.0}` at the instance by R464 — but §1 restates it spectrally:

> **how many values can `\hat 1(j+1)` take, given a polynomial relation among `\hat 1(1..j)` and
> that `1_T` is a 0/1 vector of weight `m`?**

The 0/1 constraint is the entire content (for arbitrary vectors the answer is unbounded), which is
the same "admissibility is everything" conclusion as R460 §3 — now in Fourier language, where the
constraint is the classical **flat-spectrum/0-1 tension** that also governs the flatness membrane
(item 64). *The two open items of the chain meet again, and in the same language.*

## Fences

§1 is proved and confirmed. §2 is a classical theorem named for a use the chain has not made. §3's
uncertainty-principle limitation is elementary and stated as an exclusion. §4–§5 are organization.
**The prize is not proved.**
