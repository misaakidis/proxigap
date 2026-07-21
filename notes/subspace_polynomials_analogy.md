# Ben-Sasson–Kopparty subspace polynomials: an exact analogy that maps onto explored ground

*2026-07-21. Assessment of *Affine Dispersers from Subspace Polynomials* (Ben-Sasson & Kopparty,
SIAM J. Comput. 41(4), 2012, DOI 10.1137/110826254). The structural analogy to our blocks is
**exact and independently confirms our identification**; the methodological precedent is the right
kind of move; but the multiplicative image of their key tool is the fold, which we closed
negatively. Honest verdict: confirming, not enabling.*

---

## 1. The analogy is exact

A **subspace polynomial** over `𝔽_q` is a linearized (Ore) polynomial `L(X) = Σ a_i X^{q^i}` whose
root set is an `𝔽_q`-**subspace**; equivalently `L(X) = ∏_{v∈V}(X − v)` for a subspace `V`, and `L`
is additive. That additivity is the whole engine.

Our blocks are the **multiplicative** counterpart, verified exactly
(`what_the_blocks_are.md`):

```
    ∏_{a ∈ c·μ_{d₀}} (X − a)  =  X^{d₀} − c^{d₀}
```

so the product over a multiplicative coset is a **binomial**, exactly as the product over an
additive subspace is a **linearized polynomial**. The dictionary:

| Ben-Sasson–Kopparty | ours |
|---|---|
| additive subspace `V ≤ 𝔽_q^m` | multiplicative coset `c·μ_{d₀} ≤ μ_n` |
| subspace polynomial `L`, additive | binomial `X^{d₀} − c`, multiplicative |
| `L` is a homomorphism (`L(x+y)=L(x)+L(y)`) | `x ↦ x^{d₀}` is a homomorphism |
| `L` maps affine sources to lower-dimensional affine sources | `x ↦ x^{d₀}` maps `μ_n`-cosets to `μ_{n/d₀}`-cosets |

**This independently confirms our block identification.** We arrived at "blocks = binomial factors
of `X^n − 1`" from core-invisibility; BSK's framework says that is precisely the multiplicative
instance of the object their field already found worth building a theory around.

## 2. The reframing it supplies

BSK build **dispersers**: functions guaranteed non-constant on every affine source of dimension
`≥ d`. In that vocabulary, core-invisibility reads:

> `E_w` is **identically zero** on every full `μ_{d₀}`-coset. So `E_w` is not merely a poor
> disperser for coset sources — it is **maximally non-dispersing** on exactly them.

and the residue reads:

> **Is `E_w` a disperser (indeed a condenser) for *block-free* sources?**

That is a clean restatement, consistent with the lossless-condenser framing
(`LOSSLESS_CONDENSER_LENS.md`) and with the sharpened residue
(`seed_size_at_the_maximum.md` §3). It adds vocabulary, not leverage.

## 3. Why it does not transfer — two reasons, stated plainly

**(a) The multiplicative image of their engine is the fold, which is closed.** Their technique
turns on `L` being a homomorphism that reduces source dimension. The multiplicative analogue is
`x ↦ x^{d₀}`, i.e. `log₂ d₀` iterations of our fold `a ↦ a²`. We proved the fold is a bijection
`M ↔ (M², d)` **[THM]** and then proved the fold **descent does not contract**
(`fold_descent_contraction.md`): the lift multiplicity matches its pigeonhole bound to within a
percent, and the loss factor equals the number of rungs. So the analogous machinery is not
unexplored — it is explored and negative.

**(b) The hardness profiles are opposite.** BSK's difficulty is **low-dimensional** sources —
structured and small, where entropy is scarce. Our difficulty is the **block-free** stratum —
unstructured and large (`99.7%` of configurations), where entropy is abundant but the map's
injectivity is unproven. Their advance (sublinear dimension `d = O(m^{4/5})`) pushes into
*less* entropy; our problem does not sit on that axis at all.

## 4. What is worth keeping

- **The methodological precedent is real and in our favour.** BSK's contribution was replacing
  sum-product / additive-combinatorial arguments with **algebraic** ones. That is exactly the
  transition our campaign concluded is necessary (`PROOF_STRATEGY.md` §3: only the polynomial
  method survives). A successful precedent for "abandon the combinatorics, use the polynomial
  structure" in an adjacent problem is encouraging about the shape of a solution, even though the
  specific tool does not port.
- **Person-level note:** Ben-Sasson is also a BCIKS author (the proximity-gaps line, TR25-169).
  The subspace-polynomial technique and the proximity-gap programme share an author, which makes
  it more likely, not less, that the multiplicative analogue has been considered and found
  wanting.

## 5. Net

| item | verdict |
|---|---|
| blocks ↔ subspace polynomials (multiplicative ↔ additive) | **exact analogy**, independently confirms our identification |
| residue = "is `E_w` a disperser for block-free sources?" | clean **restatement**, no leverage |
| their engine (`L` homomorphism) ported to our setting | **= the fold**, already proved non-contracting |
| hardness profile | **opposite** (theirs: low-entropy structured; ours: high-entropy unstructured) |
| methodological precedent (algebra over additive combinatorics) | **encouraging**, and matches our own conclusion |
